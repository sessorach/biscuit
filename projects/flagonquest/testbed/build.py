#!/usr/bin/env python3
"""Give the dozen fights their numbers and write an encounter for each, ready for new_table.py.

    python3 build.py <flagonquest repo>          write encounters/*.json
    python3 build.py <flagonquest repo> --sim    also ask the simulator how hard each one is (no terrain, about a minute)

Numbers are the monster manual's at Level 3, with 1.5 times the Health, the same as the ford and the quarry.
"""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(sys.argv[1]); sys.path[:0] = [HERE, REPO + '/design/enemy_sim']
import sample_enemies as se
from fights import FAR, FIGHTS, NEAR, PLAIN, SOFT

PARTY = {'B': 'Browndog', 'A': 'Ashleigh', 'S': 'Sable', 'E': 'Beornhard'}
RIDERS = {'Strike (Crippling)': 'Crippled', 'Strike (Vulnerable)': 'Vulnerable', 'Strike (Slowing)': 'Slowed', 'Strike (Frightening)': 'Frightened', 'Strike (Taunting)': 'Taunted', 'Strike (Necrotic)': 'Necrotic', 'Poison (Slowing)': 'Slowed', 'Poison (Bleeding)': 'Bleeding'}
EXTRA = {
    'Strike (Grappling)': 'If it hits, {n} is also grappling them (rules Grapple).',
    'Strike (Devastating)': 'The Health it would take off becomes that much Bleeding instead.',
    'Strike (Cleaving)': 'The attack also hits one other creature next to the target.',
    'Area Attack': 'Everybody next to the target is attacked as well, friends included.',
    'Action (Parting Shot)': "Parting Shot (once a round, free): when a creature moves out of {n}'s reach, make the attack against them.",
    'Action (Intimidating)': 'Once a turn, free: Frighten the nearest creature within 8 meters once. No flip.',
    'Action (Taunting)': 'Once a turn, free: Taunt one creature within 8 meters once. No flip. Picks whoever hits hardest.',
    'Retribution Aura': 'Brambles: whoever hits {n} from next to them is Bleeding once.',
    'Resilient': 'At the start of its turn, {n} loses 1 of each bad effect. The table does it.',
    'Durable': 'At the start of its turn, {n} is Protected once more, up to 4. The table does it.',
    'Sturdy': 'Sturdy: anybody trying to grapple {n} has Bad Luck, and Pushes only move it half as far.',
    'Shadow Jaunt': 'Shadow Jaunt (1 AP, once a fight): teleport up to 8 meters.',
    'Omniguard': 'Omniguard: Harried does nothing to {n}.',
}


def foe(mark, name, entry, looks, goes=None, kind=None):
    e = se.get_enemy(entry + '@3'); have = collections.Counter(e['abilities']); a = e.get('backup') or e; reach = a.get('attack_range') or 0
    vs = {'Parry/Dodge': 'Parry or Dodge', 'Dodge': 'Dodge only', 'Bodily': 'Vital', 'Mental': 'Mental'}[a['opp_def']]
    got = collections.Counter()
    for r, fx in RIDERS.items(): got[fx] += have[r]
    if have['Poison (Bleeding)']: got['Bleeding'] = 2 * have['Poison (Bleeding)']
    riders = [f'{fx} {k} time{"s" * (k > 1)}' for fx, k in got.items() if k]
    goes = goes or {'Assassin': SOFT, 'Kiting': FAR}.get(e['battle_tactic'], NEAR)
    t = [f'{looks} {goes}', f"Attack (2 AP): +{a['accuracy']} vs {vs}, {f'range {reach}. Takes aim, so it always has Good Luck' if reach else 'Close'}. If it hits, it deals {a['attack_damage']} {kind or a['dmg_type']} damage" + (f", and the target is {' and '.join(riders)}." if riders else '.')]
    if e.get('main_effect'): t.append(f"Or, for 2 AP: {'give ' + str(e['effect_stacks']) + ' Protected to' if e['main_effect'] == 'Protected' else 'heal ' + str(e['effect_stacks']) + ' Health on'} a friend within {e['attack_range']} meters. No flip. Does this when a friend's hurt or in trouble, and attacks when nobody is.")
    if have['Strike (Harrying)']: t.append(f"The target's Harried {have['Strike (Harrying)']} more, whether it hits or is Parried.")
    if have['Strike (Shoving)']: t.append(f"Each hit also Pushes the target {2 * have['Strike (Shoving)']} meters.")
    t += [x.format(n=name) for k, x in EXTRA.items() if have[k]]
    if e['parry'] < 0: t.append("Can't Parry.")
    o = {'reflex': e['reflex'], 'mark': mark, 'pos': None, 'parry': max(8, e['parry']), 'dodge': e['dodge'], 'vital': e['bodily'], 'mental': e['mental'], 'vigilant': e['vigilant'], 'physical': e['physres'], 'other': e['elemres'],
         'health': round(1.5 * e['max_health']), 'speed': e['speed'], 'defend': 'parry' if e['parry'] >= e['dodge'] else 'dodge'}
    if e.get('resist_by_type'): o['resist'] = {k.lower(): e['elemres'] + v for k, v in e['resist_by_type'].items()}
    if reach: o['aimed'] = True
    if have['Omniguard']: o['omniguard'] = True
    if have['Durable'] or have['Resilient']: o['starts'] = {'protected': 4 * bool(have['Durable']), 'shed': bool(have['Resilient'])}
    if kind and kind != 'Physical': o['resist'] = {**o.get('resist', {}), kind.lower(): e['elemres'] + 4}
    return o | {'manual': entry, 'slots': e['slots'], 'sheet': '\n'.join(t)}


def build(f):
    rows = [list(r) for r in f['rows']]; assert len({len(r) for r in rows}) == 1, f['id']
    foes = {x[1]: foe(*x) for x in f['foes']}; by = {x[0]: x[1] for x in f['foes']}; at = {}
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch in PARTY or ch in by:
                at[PARTY.get(ch) or by[ch]] = [x, y]; near = [rows[y][i] for i in (x - 1, x + 1) if 0 <= i < len(r) and rows[y][i] in '.,=lv']
                r[x] = near[0] if len(set(near)) == 1 else '.'
    for n, p in f.get('place', {}).items(): at[n] = list(p)
    assert set(at) == set(foes) | set(PARTY.values()), (f['id'], set(at) ^ (set(foes) | set(PARTY.values())))
    marks = [x['mark'] for x in foes.values()] + list(PARTY); assert len(set(marks)) == len(marks), (f['id'], marks)
    assert not set(marks) & set('XP'), f['id']; assert len({tuple(p) for p in at.values()}) == len(at), f['id']
    for n, p in at.items(): assert rows[p[1]][p[0]] not in '#~XEP', (f['id'], n)
    for n in foes: foes[n]['pos'] = at[n]
    if f.get('secret'): first = next(iter(foes.values())); first['sheet'] += '\nAbout the place, for you only: ' + f['secret']
    return {'name': f['name'], 'level': 3, 'slots': sum(x['slots'] for x in foes.values()), 'read_aloud': f['aloud'],
            'asks': f['asks'], 'from': f"{f['of']}, by {f['by']}, One Page Dungeon Contest 2022, CC {f['lic']}. The fight is ours, shared under the same license.",
            'map': {'name': f['name'], 'key': f"One square is 1 m. {PLAIN.split('. ')[0]}. {f['key']} Nobody can stand on ~, and it's {f.get('cover', 'Light Cover')} if one is right between you and the attacker. {f['rule']}", 'paths': True, **({'jab': f['jab']} if 'jab' in f else {}), 'rows': [''.join(r) for r in rows]},
            'party_at': {n: at[n] for n in PARTY.values()}, 'foes': foes}


def sim(f, n=150):
    """How the simulator's own party and enemies do with the same line-up, on open ground."""
    import combat_sim as cs, party, tunables as T
    T.ENEMY_HEALTH_MULT = 1.5; names = ['Browndog (L3)', 'Ashleigh (L3, proposed)', 'Sable (L3, proposed)', 'Beornhard (L3)']; rows = dict(party._rows()); last = []
    rows[names[2]] = dict(rows[names[2]], Unmodeled='')
    edits = {names[0]: {'skills': {'Presence': 5, 'Composure': 4}, 'add': [{'id': 'T071', 'level': 5}]}, names[1]: {'skills': {'Rapport': 4}}, names[2]: {'skills': {'Acrobatics': 4}, 'remove': [{'id': 'T131'}, {'id': 'T205'}], 'add': [{'id': 'T177', 'level': 5}]}}  # set A, as in balance/compare_sim.py
    def party_(tier, good_luck=0): last[:] = [party.make_pc(x, i + 1, good_luck, rows=rows, edits=edits.get(x)) for i, x in enumerate(names)]; return last
    cs.make_party = party_; won = down = hp = rounds = 0
    for k in range(n):
        r = cs.run_fight(1, 3, movement=True, seed=k, day_fight=1, enemies=se.build_encounter([x[2] + '@3' for x in f['foes']])); w = r['winner'] == 'party'
        won += w; down += bool(r['pc_downed']); hp += sum(max(0, p['health']) for p in last) if w else 0; rounds += r['rounds']
    return f['id'], {'wins': round(100 * won / n), 'someone_down': round(100 * down / n), 'health_left': round(hp / n, 1), 'rounds': round(rounds / n, 1)}


if __name__ == '__main__':
    os.makedirs(f'{HERE}/encounters', exist_ok=True)
    for f in FIGHTS:
        e = build(f); json.dump(e, open(f"{HERE}/encounters/{f['id']}.json", 'w'), indent=1); print(f"{f['id']:9} {e['slots']:g} Slots, {sum(x['health'] for x in e['foes'].values())} Health")
    if '--sim' in sys.argv:
        from multiprocessing import Pool
        with Pool(3) as p: res = dict(p.map(sim, FIGHTS, chunksize=1))
        json.dump(res, open(f'{HERE}/sim.json', 'w'), indent=1)
        for k, v in res.items(): print(k, v)
