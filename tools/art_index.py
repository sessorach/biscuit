#!/usr/bin/env python3
"""Rebuild the list in art/README.md from the drawings themselves. Run it after adding one."""
import glob, os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'art'); R = os.path.join(A, 'README.md')
rows = []
for f in sorted(glob.glob(A + '/*.md'), reverse=True):
    if f.endswith('README.md'): continue
    lines = [l.strip() for l in open(f) if l.strip()]
    rows.append(f"| {os.path.basename(f)[:10]} | [{lines[0].lstrip('# ')}]({os.path.basename(f)}) | {lines[1].strip('*')} |")
s = open(R).read(); mark = '<!-- list -->'
open(R, 'w').write(s[:s.index(mark) + len(mark)] + '\n\n| Drawn | | Where |\n|---|---|---|\n' + '\n'.join(rows) + '\n')
print(len(rows), 'drawings')
