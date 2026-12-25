#!/usr/bin/env python3
"""After a fight: what the chips said each attack's Luck should've been, next to what people claimed.

    python3 audit.py <table folder>

A difference isn't always a mistake. Cover, a Technique or an item can give Luck the chips don't know about.
"""
import json, sys
rows = [json.loads(l) for l in open(f'{sys.argv[1]}/audit.jsonl')]
luck = [r for r in rows if r['kind'] == 'luck']; off = [r for r in luck if r['net_expected'] != r['net_claimed']]
print(f'{len(luck)} attacks, {len(off)} where the Luck claimed isn\'t what the chips say')
for r in off: print(f"  round {r['round']}, {r['by']} on {r['target']} ({r['defense']}, {r['distance']} m): chips say good {r['good_from_chips']} bad {r['bad_from_chips']}, claimed good {r['claimed'][0]} bad {r['claimed'][1]}")
for r in rows:
    if r['kind'] == 'too far': print(f"  round {r['round']}, {r['name']} moved {r['moved']} m on Speed {r['speed']}")
s = json.load(open(f'{sys.argv[1]}/state.json')); print('calls:', s['calls'], '| rounds:', s['round'])
for n, c in s['creatures'].items(): print(f"  {n}: " + ('down' if c['down'] else f"Shallow {c['shallow']} Deep {c['deep']}, {len(c['hand'])} cards left" if c['side'] == 'pc' else f"Health {c['health']}/{c['max']}"))
