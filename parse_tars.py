# -*- coding: utf-8 -*-
"""Merge SKILL.md frontmatter descriptions from downloaded repo tarballs into github_skills.json."""
import os, json, tarfile, re

BASE = r'C:/Users/cingo/WorkBuddy/spaces/2026_12_27_10-02-56/data'
GH = os.path.join(BASE, 'github_skills.json')
TARDIR = os.path.join(BASE, 'tar')

def parse_fm(text):
    m = re.match(r'^---\s*\n(.*?)\n---', text, re.S)
    if not m: return {}
    lines = m.group(1).splitlines(); fm = {}; i = 0
    while i < len(lines):
        mm = re.match(r'^([A-Za-z0-9_-]+):\s*(.*)$', lines[i])
        if not mm: i += 1; continue
        k, v = mm.group(1), mm.group(2).strip()
        if v in ('|','>','|-','>-','|+','>+'):
            block = []; i += 1
            while i < len(lines) and (lines[i].startswith(' ') or lines[i].startswith('\t')):
                block.append(lines[i].strip()); i += 1
            fm[k] = ' '.join(block).strip(); continue
        fm[k] = v.strip('"').strip("'"); i += 1
    return fm

gh = json.load(open(GH, encoding='utf-8'))
updated = 0
for fn in sorted(os.listdir(TARDIR)):
    if not fn.endswith('.tar.gz'): continue
    repo = fn[:-7].replace('_', '/', 1)
    if repo not in gh:
        print('SKIP unknown repo', repo); continue
    try:
        tf = tarfile.open(os.path.join(TARDIR, fn), 'r:gz')
    except Exception as e:
        print('ERR opening', fn, str(e)[:80]); continue
    parsed = {}
    try:
        for member in tf:
            if not member.isfile() or not member.name.endswith('SKILL.md'): continue
            rel = '/'.join(member.name.split('/')[1:])
            try:
                txt = tf.extractfile(member).read().decode('utf-8', 'replace')
            except Exception:
                continue
            fm = parse_fm(txt)
            parsed[rel] = {'name': fm.get('name', ''), 'description': (fm.get('description') or '')[:800], 'lines': len(txt.splitlines())}
    except (EOFError, OSError, tarfile.ReadError) as e:
        print('  partial tar', fn, type(e).__name__, 'parsed so far:', len(parsed))
    cnt = 0
    for s in gh[repo]['skills']:
        p = s.get('path', '')
        if p in parsed:
            s.update(parsed[p]); cnt += 1
        elif p in parsed and s.get('description', '').startswith('FETCH_ERR'):
            pass
    updated += cnt
    print('MERGED', repo, cnt, 'of', len(gh[repo]['skills']))

open(GH, 'w', encoding='utf-8').write(json.dumps(gh, ensure_ascii=False, indent=1))
errs = sum(1 for v in gh.values() for s in v['skills'] if s.get('description','').startswith('FETCH_ERR'))
print('TOTAL UPDATED', updated, 'REMAINING FETCH_ERR', errs)
