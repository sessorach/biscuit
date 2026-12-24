#!/usr/bin/env python3
"""Look for private details before pushing. This repo is public.

    python3 tools/check_private.py [folder] [extra words to look for...]

Prints each kind of thing it found and where. Exits 1 if there's anything.
Give it names, emails or project names that shouldn't be in here as extra words.
"""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else '.'
PATTERNS = {
    'email': r'[\w.+-]+@[\w-]+\.[a-z]{2,}\b',
    'key or token': r'gh[pousr]_\w{20,}|github_pat_\w+|sk-[a-z]+-[\w-]{12,}|AKIA[0-9A-Z]{16}|xox[baprs]-[\w-]+|-----BEGIN [A-Z ]*PRIVATE KEY',
    'account id': r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b',
    'session link': r'claude\.ai/code/session_\w+|\bsession_01\w+',
    'phone or card': r'\b\+?1?[ -]?\(?\d{3}\)?[ -]\d{3}-\d{4}\b',
}
for w in sys.argv[2:]: PATTERNS['"' + w + '"'] = re.escape(w)
ALLOWED = {'noreply@anthropic.com'}
found = {}
for d, dirs, files in os.walk(root):
    dirs[:] = [x for x in dirs if x != '.git']
    for f in files:
        p = os.path.join(d, f)
        if os.path.basename(p) == 'check_private.py': continue
        t = open(p, errors='replace').read()
        for k, r in PATTERNS.items():
            for m in set(re.findall(r, t, re.I if k[0] == '"' else 0)):
                if m not in ALLOWED: found.setdefault((k, m), []).append(os.path.relpath(p, root))
for (k, m), ps in sorted(found.items()): print(f'{k}: {m}  in {len(ps)} file(s), first {ps[0]}')
print('nothing found' if not found else f'{len(found)} to look at')
sys.exit(bool(found))
