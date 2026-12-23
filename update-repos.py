#!/usr/bin/env python3
"""Rebuild repos.json: the GitHub repositories shown on projects.html.
Needs the GitHub CLI (gh). Run from the repository root: python3 update-repos.py
The list and order come from KEEP in projects.html."""
import json, re, subprocess, urllib.request
html = open('projects.html', encoding='utf8').read()
keep = re.findall(r"'([^']+)'", re.search(r"const KEEP=\[(.*?)\]", html, re.S).group(1))
found = {}
for page in (1, 2, 3):
    out = subprocess.run(['gh', 'api', '-X', 'GET', 'search/repositories', '-f', 'q=user:Teddy-GH fork:false',
                          '-f', 'per_page=100', '-f', f'page={page}'], capture_output=True, text=True, check=True).stdout
    items = json.loads(out)['items']
    for r in items:
        found[r['name'].lower()] = r
    if len(items) < 100:
        break
def readme_line(r):
    try:
        url = f"https://raw.githubusercontent.com/{r['full_name']}/{r['default_branch']}/README.md"
        md = urllib.request.urlopen(url, timeout=20).read().decode('utf8', 'replace')
    except Exception:
        return ''
    md = re.sub(r'```[\s\S]*?```', '', md)
    for p in (x.strip() for x in re.split(r'\n\s*\n', md)):
        if p and not re.match(r'^(#|!\[|<|\||-{3}|\[!\[|>)', p) and len(re.sub(r'[^a-zA-Z]', '', p)) > 40:
            p = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', p)
            p = re.sub(r'[*_`]', '', p)
            return re.sub(r'\s+', ' ', p)[:260]
    return ''
# README openings that read badly out of context are left out.
SKIP_README = {'timeseries-portfolio-optimization', 'credit-scoring-model-', 'intelligent-complaint-analysis-for-financial-services'}
repos = []
for name in keep:
    r = found.get(name.lower())
    if not r:
        print('not found:', name); continue
    desc = re.sub(r'\s*·\s*Built with \w+\s*$', '', r['description'] or '', flags=re.I)
    repos.append(dict(name=r['name'], url=r['html_url'], desc=desc or ('' if name.lower() in SKIP_README else readme_line(r)), lang=r['language'] or '',
                      stars=r['stargazers_count'], pushed=r['pushed_at'], home=r['homepage'] or '', topics=r.get('topics') or []))
json.dump(repos, open('repos.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(repos), 'repositories written to repos.json')
