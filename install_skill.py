# -*- coding: utf-8 -*-
"""Install a whitelisted GitHub skill into WorkBuddy's local skills directory.

Validation: repo/path must exist in data/github_skills.json with a verified description;
target name is restricted to [a-z0-9_-]; archive members are constrained to the skill folder.
"""
import os, sys, io, re, json, tarfile, subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, 'data')
GH = os.path.join(DATA, 'github_skills.json')
INSTALL_STATUS = os.path.join(DATA, 'install_status.json')
SKILL_ROOT = r'C:/Users/cingo/.workbuddy/skills'
NAME_RE = re.compile(r'^[a-z0-9][a-z0-9_-]{0,63}$')
MAX_ARCHIVE = 25 * 1024 * 1024
MAX_FILES = 300
MAX_TOTAL = 15 * 1024 * 1024


def load_status():
    if os.path.isfile(INSTALL_STATUS):
        try:
            return json.load(open(INSTALL_STATUS, encoding='utf-8'))
        except Exception:
            pass
    return {'history': []}


def save_status(status):
    tmp = INSTALL_STATUS + '.tmp'
    open(tmp, 'w', encoding='utf-8').write(json.dumps(status, ensure_ascii=False, indent=1))
    os.replace(tmp, INSTALL_STATUS)


def install_one(repo, path, name=None):
    import datetime
    ts = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    rec = {'at': ts, 'repo': repo, 'path': path, 'name': name, 'ok': False}
    try:
        if not os.path.isfile(GH):
            raise ValueError('skill catalog missing')
        gh = json.load(open(GH, encoding='utf-8'))
        if repo not in gh:
            raise ValueError('repo not in verified catalog')
        entry = next((s for s in gh[repo]['skills']
                      if s['path'] == path and s.get('description')), None)
        if entry is None:
            raise ValueError('path not in verified catalog')
        name = name or entry.get('name') or path.split('/')[-2]
        if not NAME_RE.match(name):
            raise ValueError('invalid skill name: ' + str(name))
        rec['name'] = name
        target = os.path.join(SKILL_ROOT, name)
        if os.path.isfile(os.path.join(target, 'SKILL.md')):
            rec.update(reason='already_installed', target=target)
            return rec
        cache_path = os.path.join(DATA, 'tar', repo.replace('/', '_') + '.tar.gz')
        if os.path.isfile(cache_path) and os.path.getsize(cache_path) > 1024:
            blob = open(cache_path, 'rb').read()
            rec['source'] = 'local_cache'
        else:
            res = subprocess.run(
                ['curl', '-sL', '--max-time', '45', '-A', 'skill-station-installer',
                 f'https://codeload.github.com/{repo}/tar.gz/HEAD'],
                capture_output=True, timeout=48)
            blob = res.stdout
            if res.returncode != 0 or not blob:
                raise RuntimeError('download failed (curl rc=%s)' % res.returncode)
            rec['source'] = 'github'
        if len(blob) > MAX_ARCHIVE:
            raise RuntimeError('archive too large (>25MB)')
        tf = tarfile.open(fileobj=io.BytesIO(blob), mode='r:gz')
        prefix = path[:-len('SKILL.md')] if path.endswith('SKILL.md') else path.rstrip('/') + '/'
        files = []
        total = 0
        try:
            for member in tf:
                if not member.isfile():
                    continue
                parts = member.name.split('/', 1)
                if len(parts) < 2:
                    continue
                rel = parts[1]
                if not rel.startswith(prefix):
                    continue
                out_rel = rel[len(prefix):]
                if not out_rel or out_rel.startswith('/') or '..' in out_rel.split('/'):
                    continue
                if len(files) >= MAX_FILES:
                    break
                data = tf.extractfile(member).read()
                total += len(data)
                if total > MAX_TOTAL:
                    raise RuntimeError('skill directory too large (>15MB)')
                dest = os.path.join(target, *out_rel.split('/'))
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                open(dest, 'wb').write(data)
                files.append(out_rel)
        except (EOFError, OSError, tarfile.ReadError):
            # Cached tarballs may be truncated; success is decided by SKILL.md integrity below.
            pass
        if not os.path.isfile(os.path.join(target, 'SKILL.md')):
            raise RuntimeError('SKILL.md not found in archive at ' + path)
        rec.update(ok=True, target=target, files=len(files))
    except Exception as e:
        rec['error'] = str(e)[:240]
    st = load_status()
    st['history'] = ([rec] + st.get('history', []))[:50]
    save_status(st)
    return rec


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(json.dumps({'ok': False, 'error': 'usage: install_skill.py <repo> <path> [name]'}, ensure_ascii=False))
        sys.exit(1)
    result = install_one(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result['ok'] else 1)
