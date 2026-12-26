#!/usr/bin/env python3
"""Deal one of the dozen fights, and fill in everybody's instructions for it.

    python3 deal.py <fight, like plank> <new table folder> <flagonquest repo> [seed, 1]

The instructions come from ../prompts/test-gm.md and test-player.md and go in played/<fight>/prompts/.
"""
import os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.dirname(H); fight, table, repo = sys.argv[1:4]; seed = sys.argv[4] if len(sys.argv) > 4 else '1'
SEATS = {'Figroll': ('Browndog', "What you like is being the one everybody has to deal with, so the others can get on with it."), 'Jaffa': ('Ashleigh', "What you like is making somebody else's turn brilliant, and nobody getting left behind."),
         'Snap': ('Sable', "What you like is a big hit and finishing somebody off."), 'Oatcake': ('Beornhard', "What you like is a clever spell at the right moment, and you hate wasting one.")}
r = subprocess.run([sys.executable, f'{F}/table/new_table.py', table, f'{H}/encounters/{fight}.json', repo, *(f'{p}={c}' for p, (c, _) in SEATS.items()), '--party', f'{F}/balance/party/A', '--seed', seed, '--cues', '--brief', '--calls', '50'], capture_output=True, text=True)
if r.returncode: raise SystemExit(r.stderr)
print(r.stdout.strip()); out = f'{H}/played/{fight}/prompts'; os.makedirs(out, exist_ok=True)
gm = open(f'{F}/prompts/test-gm.md').read().replace('GOAL (one or two sentences: what we want to find out, without saying what we expect).', "The person who makes the game wants to see how a fight like this goes when real people play it.").replace('TABLE', table)
open(f'{out}/gm.md', 'w').write(gm)
for p, (c, likes) in SEATS.items():
    t = open(f'{F}/prompts/test-player.md').read().replace('NOTEBOOK', f'{F}/taunts/notebook/{c}.md').replace('CHARACTERS (whose they are, and what Level).', "You haven't made these characters: they're Level 3, and they belong to the person who makes the game.")
    t = t.replace('GOAL (one or two sentences: what we want to find out, without saying what we expect).', "They'd like to see how a fight like this goes when real people play it.").replace('MOTIVE', likes).replace('TABLE NAME', f'{table} {p}')
    open(f'{out}/{p.lower()}.md', 'w').write(t)
left = [w for f in os.listdir(out) for w in re.findall(r'\b(?:GOAL|MOTIVE|TABLE|NOTEBOOK|CHARACTERS)\b', open(f'{out}/{f}').read())]; assert not left, left
