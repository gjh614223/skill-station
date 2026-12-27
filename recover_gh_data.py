# -*- coding: utf-8 -*-
"""Recover github_skills.json from verified local tarballs + cached tree paths (no API needed)."""
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import update_board as u

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, 'data')
GH = os.path.join(DATA, 'github_skills.json')
TREES = os.path.join(DATA, 'gh_trees.json')

gh = json.load(open(GH, encoding='utf-8'))
tar_cache = u.harvest_tar_descriptions()
trees = json.load(open(TREES, encoding='utf-8')) if os.path.isfile(TREES) else {}

for repo, entry in gh.items():
    found = tar_cache.get(repo, {})
    # Use full tree paths when cached, otherwise paths discovered in tarballs.
    paths = trees.get(repo, [])
    if not paths:
        paths = sorted(found.keys())
    skills = []
    seen_names = set()
    for p in sorted(set(paths) | set(found.keys())):
        hit = found.get(p)
        if not hit:
            continue  # Only verified descriptions enter the catalog.
        name = hit['name'] or (p.split('/')[-2] if '/' in p else p)
        # Deduplicate harness copies (.agents/skills vs .claude/skills).
        key = name.lower()
        if key in seen_names:
            continue
        seen_names.add(key)
        skills.append({'path': p, 'name': name, 'description': hit['description'], 'lines': hit['lines']})
    entry['skills'] = skills
    entry['full_tree'] = False
    print(repo, 'recovered', len(skills), 'verified skills')

u.atomic_write(GH, json.dumps(gh, ensure_ascii=False, indent=1))
print('TOTAL RECOVERED', sum(len(v['skills']) for v in gh.values()))
