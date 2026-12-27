#!/usr/bin/env python3
"""Set up a table: deal the party in, put the enemies on the map, copy the rules over.

    python3 new_table.py <out folder> encounters/cellar.json <flagonquest repo> Figroll=Aldric,Bramble Snap=Wren,Tansy [--calls 60] [--gm-calls 90]

Characters come from party/<name>.md, the printed sheets (sheets.cjs makes those).
"""
import argparse, json, os, random, re, shutil

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('out'); ap.add_argument('encounter'); ap.add_argument('repo'); ap.add_argument('seats', nargs='+')
ap.add_argument('--calls', type=int, default=60); ap.add_argument('--gm-calls', type=int, default=90)
ap.add_argument('--after', help='an earlier table: Health, cards and what they used up carry over, for a second fight the same day')
ap.add_argument('--party', help='a folder of printed sheets to use instead of party/')
ap.add_argument('--seed', type=int, help='deal the same decks every time, for playing one fight twice')
ap.add_argument('--cues', action='store_true', help="the GM sees who's hurt and who's Exhausted, and not the party's exact Health, Resists or sheets")
ap.add_argument('--brief', action='store_true', help='everybody gets a short page on their turn in place of the whole log, and what they say stays up for a round')
ap.add_argument('--planning', action='store_true', help='before the fight everybody says a plan, hears the others, and speaks once more')
ap.add_argument('--adventure', help='a page from adventures/, for a night with more than a fight in it. The encounter is then only used if it says so')
a = ap.parse_args(); PARTY = a.party
HERE = os.path.dirname(os.path.abspath(__file__)); e = json.load(open(a.encounter)); PARTY = PARTY or f'{HERE}/party'
if os.path.exists(f'{a.out}/state.json'): raise SystemExit(f"There's already a table at {a.out}.")
os.makedirs(f'{a.out}/sheets', exist_ok=True); os.makedirs(f'{a.out}/rules', exist_ok=True)
for f in ('rulebook', 'glossary'): shutil.copy(f'{a.repo}/scripts/{f}.md', f'{a.out}/rules/')
shutil.copy(f'{HERE}/rulings.md', f'{a.out}/rules/')
old = json.load(open(f'{a.after}/state.json'))['creatures'] if a.after else {}
for f in ('techniques', 'items'): shutil.copy(f'{a.repo}/data/{f}.json', f'{a.out}/rules/')


looks = json.load(open(f'{PARTY}/looks.json')) if os.path.exists(f'{PARTY}/looks.json') else {}  # what anybody can see: armor and weapons, for the GM's brief
ITEMS = {i['name'].lower() for i in json.load(open(f'{a.repo}/data/items.json'))}


def deck(who):
    d = [[v, s] for v in range(1, 14) for s in 'SHDC']; (random.Random(f'{a.seed} {who}') if a.seed is not None else random).shuffle(d); return d


def foe(f):
    return {'side': 'foe', 'owner': 'GM', 'mark': f['mark'], 'pos': f['pos'], 'max': f['health'], 'health': f['health'], 'speed': f['speed'], 'reflex': f.get('reflex', 3), 'aimed': f.get('aimed'), 'omniguard': f.get('omniguard'), 'starts': f.get('starts'),
                 'resist': {k: f['physical' if k == 'physical' else 'other'] for k in ('physical', 'fire', 'frost', 'brilliant', 'shadow')} | f.get('resist', {}),
                 **{k: f[k] for k in ('parry', 'dodge', 'vital', 'mental', 'vigilant')}, 'defend': f.get('defend') or ('parry' if f['parry'] >= f['dodge'] else 'dodge'), 'ap': 4, 'fx': {}, 'used': [], 'down': False}


def page(n, f):
    return (f"{n}: Parry {f['parry']}, Dodge {f['dodge']}, Vital {f['vital']}, Mental {f['mental']}, Vigilant {f['vigilant']}. "
            f"Resist {f['physical']} Physical, {f['other']} everything else. Health {f['health']}. Speed {f['speed']}.\n{f['sheet']}\n")


if a.adventure:
    shutil.copy(a.adventure, f'{a.out}/adventure.md'); os.makedirs(f'{a.out}/fights')
    for name in re.findall(r'`fight (\w+)`', open(a.adventure).read()):
        x = json.load(open(f'{HERE}/encounters/{name}.json'))
        json.dump({**x, 'people': {n: foe(f) for n, f in x['foes'].items()}, 'sheets': {n: page(n, f) for n, f in x['foes'].items()}}, open(f'{a.out}/fights/{name}.json', 'w'))
    e = {'name': 'An adventure', 'map': None, 'foes': {}, 'read_aloud': 'Good evening, everybody. Sheets out.'}

people, log = {}, [{'who': 'GM', 'text': e['read_aloud'], 'only': None, 'ping': None, 'at': ''}]
for seat in a.seats:
    who, names = seat.split('=')
    for n in names.split(','):
        t = open(f'{PARTY}/{n}.md').read(); shutil.copy(f'{PARTY}/{n}.md', f'{a.out}/sheets/')
        num = lambda label: int(re.search(rf'^{label}: (-?\d+)', t, re.M)[1])
        top = [int(x) for x in re.findall(r'^(?:Shallow|Deep) Health\n\d+/(\d+)', t, re.M)]
        d = deck(n); extra = 2 if re.search('^Forethought$', t, re.M) and n not in old else 0
        hand = [d.pop() for _ in range(num('Cards Per Day') + extra)]
        if extra: log.append({'who': 'the table', 'text': f'{n} drew two extra cards this morning for Forethought, so {who} should discard any two now.', 'only': [who], 'ping': None, 'at': ''})
        c = {'side': 'pc', 'owner': who, 'mark': next(x for x in n.upper() + 'XYZ' if x not in [p['mark'] for p in people.values()]), 'pos': e.get('party_at', {}).get(n, [0, 0]), 'max': top, 'shallow': top[0], 'deep': top[1], 'hand': hand, 'deck': d, 'discard': [],
             'speed': num('Speed'), 'cards': num('Cards Per Day'), 'body': num('Resting Health'), 'reflex': num('Reflex'), 'resist': {k: num(f'{k.title()} Resist') for k in ('physical', 'fire', 'frost', 'brilliant', 'shadow')},
             **{k: num(f'{k.title()} Defense') for k in ('parry', 'dodge', 'vital', 'mental', 'vigilant')}}
        if n in old:
            c.update({k: old[n][k] for k in ('shallow', 'deep', 'hand', 'deck', 'discard')})
            log.append({'who': 'the table', 'text': f"{n} has already been in a fight today. Health and cards are as they were. Techniques are back. Gone for good: {', '.join(u for u in old[n]['used'] if u.lower() in ITEMS) or 'nothing'}.", 'only': None, 'ping': None, 'at': ''})
        if w := [k for k in ('ice', 'fire') if re.search(rf'^Wall of {k.title()}$', t, re.M)]:  # a wall is Sorcery Total spaces, and Mind is how hard its ice is and how hot its fire
            skill = int(re.search(r'Sorcery: .*Total (\d+)', t)[1]); mind = int(re.search(r'^Mind: (\d+)', t, re.M)[1]); c['walls'] = {**{k: True for k in w}, 'spaces': skill, 'mind': mind}
        c['defend'] = 'parry' if c['parry'] >= c['dodge'] else 'dodge'; c['looks'] = looks.get(n, ''); people[n] = c

for n, f in e['foes'].items():
    people[n] = foe(f); open(f'{a.out}/sheets/{n}.md', 'w').write(page(n, f))
for c in people.values(): c.update(ap=4, fx={}, used=[], down=False)
who = ['GM'] + [s.split('=')[0] for s in a.seats]
json.dump({'map': e['map'], 'creatures': people, 'gm': {'deck': deck('GM'), 'discard': []}, 'order': [], 'turn': 0, 'round': 0, 'over': False, 'adventure': bool(a.adventure), 'cues': a.cues, 'brief': a.brief, 'planning': a.planning, 'track': {}, 'items': sorted(ITEMS), 'flips': {}, 'last': {}, 'log': log,
           'heard': {w: 0 for w in who}, 'calls': {w: 0 for w in who}, 'limit': {w: a.gm_calls if w == 'GM' else a.calls for w in who}}, open(f'{a.out}/state.json', 'w'))
print(f"{e['name']}: {', '.join(people)} at {a.out}")
