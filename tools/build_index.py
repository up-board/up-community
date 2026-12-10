#!/usr/bin/env python3
"""Build docs/search.json (full-text index input for the wiki viewer) from docs/*.md.

Run from the repository root:   python3 tools/build_index.py [docs-dir]
The GitHub Action .github/workflows/wiki-search-index.yml runs this on every change to docs/*.md.
"""
import json, os, re, sys

docs = sys.argv[1] if len(sys.argv) > 1 else 'docs'
out = []
for fn in sorted(os.listdir(docs)):
    if not fn.endswith('.md') or fn == 'SUMMARY.md':
        continue
    t = open(os.path.join(docs, fn), encoding='utf-8').read()
    archived = t.lstrip().startswith('> **Archived page.**')
    m = re.search(r'^#\s+(.+?)\s*$', t, re.M)
    title = m.group(1).strip() if m else fn[:-3].replace('_', ' ').replace('-', ' ')
    s = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    s = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', s)                 # images
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)               # links -> label
    s = re.sub(r'<[^>]+>', ' ', s)                               # html tags
    s = re.sub(r'^```.*$', ' ', s, flags=re.M)                   # fence markers (code text stays searchable)
    s = re.sub(r'^\s{0,3}(#{1,6}|>|[*+-]|\d+\.)\s+', '', s, flags=re.M)
    s = re.sub(r'[*_`|~]+', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    out.append({'id': fn[:-3], 'title': title, 'archived': archived, 'text': s})
path = os.path.join(docs, 'search.json')
new = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
if old != new:
    open(path, 'w', encoding='utf-8').write(new)
print('%s: %d pages, %d KB%s' % (path, len(out), len(new.encode()) // 1024, '' if old != new else ' (unchanged)'))
