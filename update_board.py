# -*- coding: utf-8 -*-
"""One-click content refresh for the Skill Station board.

Usage:
    python update_board.py          # full refresh: local skills + GitHub API + tarballs + rebuild
    python update_board.py --quick  # local skills only, no network, then rebuild
"""
import os, sys, json, re, io, tarfile, urllib.request, subprocess, time, datetime, concurrent.futures

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, 'data')
LOCAL = os.path.join(DATA, 'local_skills.json')
GITHUB = os.path.join(DATA, 'github_skills.json')
STATUS = os.path.join(DATA, 'update_status.json')
TARDIR = os.path.join(DATA, 'tar')
BUILD = os.path.join(BASE, 'build_board.py')
SKILL_ROOT = r'C:/Users/cingo/.workbuddy/skills'
UA = {'User-Agent': 'skill-station-updater'}
QUICK = '--quick' in sys.argv


def get_bytes(url, timeout=12):
    """Hard wall-clock cap via curl --max-time (urllib timeouts can stall on slow-drip reads)."""
    res = subprocess.run(['curl', '-sL', '--max-time', str(timeout), '-A', UA['User-Agent'], url],
                         capture_output=True, timeout=timeout + 3)
    if res.returncode != 0 or not res.stdout:
        raise OSError(f'curl rc={res.returncode}')
    return res.stdout


def get_json(url, timeout=12):
    obj = json.loads(get_bytes(url, timeout).decode('utf-8', 'replace'))
    # GitHub API returns HTTP 200-shaped JSON bodies with a "message" field on rate limit / errors;
    # curl exit code is 0, so validate the payload before trusting it.
    if isinstance(obj, dict) and 'message' in obj and 'tree' not in obj and 'stargazers_count' not in obj:
        raise OSError('github_api:' + str(obj.get('message', ''))[:80])
    return obj


def parse_fm(text):
    """Parse YAML frontmatter fields name/description, including folded scalars > and |."""
    m = re.match(r'^---\s*\n(.*?)\n---', text, re.S)
    if not m:
        return {}
    lines = m.group(1).splitlines()
    fm = {}
    i = 0
    while i < len(lines):
        mm = re.match(r'^([A-Za-z0-9_-]+):\s*(.*)$', lines[i])
        if not mm:
            i += 1
            continue
        k, v = mm.group(1), mm.group(2).strip()
        if v in ('|', '>', '|-', '>-', '|+', '>+'):
            block = []
            i += 1
            while i < len(lines) and (lines[i].startswith(' ') or lines[i].startswith('\t')):
                block.append(lines[i].strip())
                i += 1
            fm[k] = ' '.join(block).strip()
            continue
        fm[k] = v.strip('"').strip("'")
        i += 1
    return fm


def atomic_write(path, text):
    tmp = path + '.tmp'
    open(tmp, 'w', encoding='utf-8').write(text)
    os.replace(tmp, path)


def scan_local():
    out = []
    if not os.path.isdir(SKILL_ROOT):
        return out
    for folder in sorted(os.listdir(SKILL_ROOT)):
        p = os.path.join(SKILL_ROOT, folder)
        if not os.path.isdir(p):
            continue
        sk = os.path.join(p, 'SKILL.md')
        if not os.path.isfile(sk):
            cands = [os.path.join(p, s, 'SKILL.md') for s in os.listdir(p)
                     if os.path.isfile(os.path.join(p, s, 'SKILL.md'))]
            if not cands:
                continue
            sk = cands[0]
        txt = open(sk, encoding='utf-8', errors='replace').read()
        fm = parse_fm(txt)
        out.append({
            'folder': folder,
            'name': fm.get('name', folder),
            'description': fm.get('description', ''),
            'lines': len(txt.splitlines()),
            'bytes': os.path.getsize(sk),
        })
    atomic_write(LOCAL, json.dumps(out, ensure_ascii=False, indent=1))
    return out


def harvest_tar_descriptions():
    """Harvest verified frontmatter descriptions from cached tarballs (best effort)."""
    cache = {}
    if not os.path.isdir(TARDIR):
        return cache
    for fn in sorted(os.listdir(TARDIR)):
        if not fn.endswith('.tar.gz'):
            continue
        repo = fn[:-7].replace('_', '/', 1)
        try:
            tf = tarfile.open(os.path.join(TARDIR, fn), 'r:gz')
        except Exception:
            continue
        found = {}
        try:
            for member in tf:
                if not member.isfile() or not member.name.endswith('SKILL.md'):
                    continue
                rel = '/'.join(member.name.split('/')[1:])
                try:
                    txt = tf.extractfile(member).read().decode('utf-8', 'replace')
                except Exception:
                    continue
                fm = parse_fm(txt)
                desc = (fm.get('description') or '').strip()
                if desc:
                    found[rel] = {'name': fm.get('name', ''), 'description': desc[:800],
                                  'lines': len(txt.splitlines())}
        except (EOFError, OSError, tarfile.ReadError):
            pass
        cache.setdefault(repo, {}).update(found)
    return cache


def fetch_repo(repo, old_entry, tar_cache):
    """Refresh one repo's metadata + full SKILL.md path tree; merge cached descriptions."""
    meta = dict(old_entry.get('meta', {}))
    old_skills = old_entry.get('skills', [])
    cached = {s['path']: s for s in old_skills
              if s.get('description') and not s['description'].startswith('FETCH_ERR')}
    cached.update(tar_cache.get(repo, {}))
    errors = []

    try:
        meta_new = get_json(f'https://api.github.com/repos/{repo}', timeout=10)
        meta = {
            'stars': meta_new.get('stargazers_count', meta.get('stars')),
            'description': meta_new.get('description', meta.get('description')),
            'pushed_at': meta_new.get('pushed_at', meta.get('pushed_at')),
            'license': (meta_new.get('license') or {}).get('spdx_id', meta.get('license')),
            'url': meta_new.get('html_url', meta.get('url') or f'https://github.com/{repo}'),
        }
    except Exception as e:
        errors.append('meta:' + type(e).__name__)

    paths = None
    try:
        tree = get_json(f'https://api.github.com/repos/{repo}/git/trees/HEAD?recursive=1', timeout=12)
        paths = [t['path'] for t in tree.get('tree', []) if t['path'].endswith('SKILL.md')]
    except Exception as e:
        errors.append('tree:' + type(e).__name__)
    if not paths:
        # Never wipe a non-empty cache on an empty/failed tree response.
        cached_paths = [s['path'] for s in old_skills]
        if cached_paths:
            paths = cached_paths
            errors.append('tree:used-cached-paths')
        else:
            paths = []
            errors.append('tree:empty-response')

    missing = [p for p in paths if p not in cached]
    # Only fetch tarballs for compact repos with a small number of unverified SKILL.md files;
    # large catalogs keep their cached verified descriptions to avoid slow one-click updates.
    if missing and len(missing) <= 20 and len(paths) <= 45:
        try:
            blob = get_bytes(f'https://codeload.github.com/{repo}/tar.gz/HEAD', timeout=12)
            tf = tarfile.open(fileobj=io.BytesIO(blob), mode='r:gz')
            for member in tf:
                if not member.isfile() or not member.name.endswith('SKILL.md'):
                    continue
                rel = '/'.join(member.name.split('/')[1:])
                if rel in cached:
                    continue
                try:
                    txt = tf.extractfile(member).read().decode('utf-8', 'replace')
                except Exception:
                    continue
                fm = parse_fm(txt)
                desc = (fm.get('description') or '').strip()
                if desc:
                    cached[rel] = {'name': fm.get('name', ''), 'description': desc[:800],
                                   'lines': len(txt.splitlines())}
        except (EOFError, OSError, tarfile.ReadError, Exception) as e:
            errors.append('tar:' + type(e).__name__)

    skills = []
    for p in paths:
        hit = cached.get(p)
        skills.append({
            'path': p,
            'name': hit.get('name', '') if hit else (p.split('/')[-2] if '/' in p else p),
            'description': hit.get('description', '') if hit else '',
            'lines': hit.get('lines', 0) if hit else 0,
        })
    verified = sum(1 for s in skills if s['description'])
    return {'meta': meta, 'skills': skills, 'full_tree': paths is not None}, verified, len(skills), errors


def main():
    started = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    status = {'started_at': started, 'mode': 'quick' if QUICK else 'full', 'ok': True,
              'errors': [], 'repos': {}}
    try:
        local = scan_local()
        status['local_skills'] = len(local)
        if not QUICK:
            old = json.load(open(GITHUB, encoding='utf-8')) if os.path.isfile(GITHUB) else {}
            tar_cache = harvest_tar_descriptions()
            new_gh = {}
            total_verified = 0
            total_paths = 0
            with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
                futures = {ex.submit(fetch_repo, repo, old_entry, tar_cache): repo
                           for repo, old_entry in old.items()}
                for fut in concurrent.futures.as_completed(futures):
                    repo = futures[fut]
                    entry, verified, total, errs = fut.result()
                    new_gh[repo] = entry
                    total_verified += verified
                    total_paths += total
                    status['repos'][repo] = {'paths': total, 'verified': verified, 'errors': errs}
                    if errs:
                        status['errors'].append(f'{repo}: {", ".join(errs)}')
            old_total = sum(len(v.get('skills', [])) for v in old.values())
            if old_total > 0 and total_paths == 0:
                status['ok'] = False
                status['errors'].append('safety:refused-to-overwrite-nonempty-cache-with-empty-tree')
            else:
                atomic_write(GITHUB, json.dumps(new_gh, ensure_ascii=False, indent=1))
            status['github_paths'] = total_paths
            status['github_verified'] = total_verified

        res = subprocess.run([sys.executable, BUILD], capture_output=True, text=True)
        status['build_rc'] = res.returncode
        if res.returncode != 0:
            status['ok'] = False
            status['errors'].append('build:' + (res.stderr.strip()[:300] or res.stdout.strip()[:300]))
        else:
            status['build_output'] = res.stdout.strip()
    except Exception as e:
        status['ok'] = False
        status['errors'].append('fatal:' + str(e)[:300])
    status['warnings'] = status.pop('errors', [])
    status['finished_at'] = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    atomic_write(STATUS, json.dumps(status, ensure_ascii=False, indent=1))
    print(json.dumps({k: status[k] for k in ('started_at','finished_at','mode','ok','local_skills','github_paths','github_verified','build_output','warnings') if k in status}, ensure_ascii=False, indent=1))
    return 0 if status['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
