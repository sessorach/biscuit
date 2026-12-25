#!/usr/bin/env python3
"""Set up a table: deal the party in, put the enemies on the map, copy the rules over.

    python3 new_table.py <out folder> encounters/cellar.json <flagonquest repo> Figroll=Aldric,Bramble Snap=Wren,Tansy [--calls 60] [--gm-calls 90]

Characters come from party/<name>.md, the printed sheets (sheets.cjs makes those).
"""
import argparse, json, os, random, re, shutil

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('out'); ap.add_argument('encounter'); ap.add_argument('repo'); ap.add_argument('seats', nargs='+')
ap.add_argument('--calls', type=int, default=60); ap.add_argument('--gm-calls', type=int, default=90)
a = ap.parse_args()
HERE = os.path.dirname(os.path.abspath(__file__)); e = json.load(open(a.encounter))
if os.path.exists(f'{a.out}/state.json'): raise SystemExit(f"There's already a table at {a.out}.")
os.makedirs(f'{a.out}/sheets', exist_ok=True); os.makedirs(f'{a.out}/rules', exist_ok=True)
for f in ('rulebook', 'glossary'): shutil.copy(f'{a.repo}/scripts/{f}.md', f'{a.out}/rules/')
for f in ('techniques', 'items'): shutil.copy(f'{a.repo}/data/{f}.json', f'{a.out}/rules/')


def deck():
    d = [[v, s] for v in range(1, 14) for s in 'SHDC']; random.shuffle(d); return d


people, log = {}, [{'who': 'GM', 'text': e['read_aloud'], 'only': None, 'ping': None, 'at': ''}]
for seat in a.seats:
    who, names = seat.split('=')
    for n in names.split(','):
        t = open(f'{HERE}/party/{n}.md').read(); shutil.copy(f'{HERE}/party/{n}.md', f'{a.out}/sheets/')
        num = lambda label: int(re.search(rf'^{label}: (-?\d+)', t, re.M)[1])
        top = [int(x) for x in re.findall(r'^(?:Shallow|Deep) Health\n\d+/(\d+)', t, re.M)]
        d = deck(); extra = 2 if re.search('^Forethought$', t, re.M) else 0
        hand = [d.pop() for _ in range(num('Cards Per Day') + extra)]
        if extra: log.append({'who': 'the table', 'text': f'{n} drew two extra cards this morning for Forethought, and has to discard two before the fight.', 'only': [who], 'ping': None, 'at': ''})
        c = {'side': 'pc', 'owner': who, 'mark': n[0], 'pos': e['party_at'][n], 'max': top, 'shallow': top[0], 'deep': top[1], 'hand': hand, 'deck': d, 'discard': [],
             'speed': num('Speed'), 'reflex': num('Reflex'), 'resist': {k: num(f'{k.title()} Resist') for k in ('physical', 'fire', 'frost', 'brilliant', 'shadow')},
             **{k: num(f'{k.title()} Defense') for k in ('parry', 'dodge', 'vital', 'mental', 'vigilant')}}
        c['defend'] = 'parry' if c['parry'] >= c['dodge'] else 'dodge'; people[n] = c
for n, f in e['foes'].items():
    people[n] = {'side': 'foe', 'owner': 'GM', 'mark': f['mark'], 'pos': f['pos'], 'max': f['health'], 'health': f['health'], 'speed': f['speed'], 'reflex': 3, 'aimed': f.get('aimed'),
                 'resist': {k: f['physical' if k == 'physical' else 'other'] for k in ('physical', 'fire', 'frost', 'brilliant', 'shadow')},
                 **{k: f[k] for k in ('parry', 'dodge', 'vital', 'mental', 'vigilant')}, 'defend': f.get('defend') or ('parry' if f['parry'] >= f['dodge'] else 'dodge')}
    open(f'{a.out}/sheets/{n}.md', 'w').write(f"{n}: Parry {f['parry']}, Dodge {f['dodge']}, Vital {f['vital']}, Mental {f['mental']}, Vigilant {f['vigilant']}. Resist {f['physical']} Physical, {f['other']} everything else. Health {f['health']}. Speed {f['speed']}.\n{f['sheet']}\n")
for c in people.values(): c.update(ap=4, fx={}, used=[], down=False)
who = ['GM'] + [s.split('=')[0] for s in a.seats]
json.dump({'map': e['map'], 'creatures': people, 'gm': {'deck': deck(), 'discard': []}, 'order': [], 'turn': 0, 'round': 0, 'over': False, 'flip': None, 'log': log,
           'heard': {w: 0 for w in who}, 'calls': {w: 0 for w in who}, 'limit': {w: a.gm_calls if w == 'GM' else a.calls for w in who}}, open(f'{a.out}/state.json', 'w'))
print(f"{e['name']}: {', '.join(people)} at {a.out}")
