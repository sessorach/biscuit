#!/usr/bin/env python3
"""catalogue.py <flagonquest repo>: every Technique a new character could learn, background and price, a line each.

For players who already know the game. The full wording is on the site, or `card <name>` in the play tool."""
import json, re, sys
load = lambda n: json.load(open(f'{sys.argv[1]}/data/{n}.json'))
base = lambda xs: [x for x in xs if x['supplement'] == 'Base Game']
flat = lambda s: re.sub(r'\s+', ' ', s or '').strip()
clip = lambda s, n: s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + '...'
level = lambda t: str(t['level_min']) if t['level_min'] == t['level_max'] else f"{t['level_min']}-{t['level_max']}"

techs = sorted(base(load('techniques')), key=lambda t: (t['level_min'], t['name']))
too_high = [t for t in techs if re.search(r'[45]', re.sub(r'\[.*?\]', '', t['prereqs'] or ''))]
print('# Techniques a new character can reach\n\nName (Level; tags; needs): action. The start of what it does, cut short. `card <name>` has all of it.\n')
for t in techs:
    if t not in too_high:
        print(f"- **{t['name']}** ({level(t)}; {t['tags']}; {flat(t['prereqs'])}): {clip(flat(t['action']), 40)}. {clip(flat(t['effects']), 125)}")
print('\n# Techniques for later\n\nThese need more than 3 points in something: ' + '; '.join(f"{t['name']} ({level(t)}: {flat(t['prereqs'])})" for t in too_high))
print('\n# Backgrounds\n')
for b in base(load('backgrounds')):
    print(f"- **{b['name']}** ({b['category']}): {clip(flat(b['effects']), 150)}")
print('\n# What things cost\n\nWeapons: Accuracy is added to the attack, Defense to your Parry.\n')
named = {'1H Light Melee': 'Light One-Handed Melee Weapon', '1H Heavy Melee': 'Heavy One-Handed Melee Weapon', '2H Light Melee': 'Light Two-Handed Melee Weapon',
         '2H Heavy Melee': 'Heavy Two-Handed Melee Weapon', 'Light Thrown*': 'Light Thrown Weapon', 'Heavy Thrown*': 'Heavy Thrown Weapon'}
items = {i['name']: i for i in load('items')}  # what the site shows. The category table can be out of date
for w in load('weapon_categories'):
    w['might_str'] = items.get(named.get(w['name'], w['name']), {}).get('might_requirement') or w['might_str']
    print(f"- {w['name']}: Accuracy {w['accuracy']}, Damage {w['damage']}, Defense {w['defense']}, range {w['range']}, {w['skill']}, Might needed {w['might_str']}")
for a in load('armor_categories'):
    print(f"- {a['name']}: Physical Resist {a['physical_resist']}, Dodge {a['dodge_penalty']}, Speed {a['speed_penalty']}, Might needed {a['might_str']}")
kinds = {}
for i in base(load('items')):
    if i['category'] not in ('Masterwork', 'Material') and (g := re.match(r'(\d+) Gold', i['cost'] or '')) and int(g[1]) <= 20:
        kinds.setdefault(i['category'], []).append(f"{i['name']} {g[1]}")
print('\nIn Gold:\n' + '\n'.join(f"- {k}: {', '.join(v)}" for k, v in kinds.items()))
