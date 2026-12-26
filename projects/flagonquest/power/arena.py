#!/usr/bin/env python3
"""arena.py: Biscuits build Level 3 characters in text, and flagonquest's simulator says how many days they last.

    arena.py NAME "action" "action" ...     what a player uses (`help` lists the actions)
    arena.py --catalogue                    every Technique the simulator can play, a line each
    arena.py --round 1|2 [tries each]       host: 1 is blind, 2 opens `try`
    arena.py --score [runs]                 host: the locked party, normal and harder-hitting enemies
    arena.py --record [runs]                host: the old search's best party, as built and with its Might fixed

A day is day_sim's: two fights, care after each, a night's rest. Enemies are two Levels up. The score is days won
before the first lost fight. FQ is the flagonquest clone (rules-overhaul branch), PB the game's folder."""
import copy, fcntl, json, multiprocessing as mp, os, re, statistics as st, sys, time
FQ = os.environ.get('FQ', '/home/user/sessorach/flagonquest'); PB = os.environ.get('PB', '/tmp/pb')
SIM = FQ + '/design/enemy_sim'
sys.path[:0] = [SIM, SIM + '/tools']
import build_optimizer as bo, day_sim, game_data, party, sample_enemies as se, techniques as tq, tunables as T  # noqa: E402

XP, GOLD, UP, CAPD = 145, 20, 2, 100
bo.BUDGET[3], bo.SLACK = XP, XP
D = {n: json.load(open(f'{FQ}/data/{n}.json')) for n in ('techniques', 'features', 'items')}
TECH = {t['id']: t for t in D['techniques']}
EXTRA = {'T014', 'T023', 'T036', 'T106'}  # Health, or only used between fights
PLAYED = {i for i in TECH if i in EXTRA or i in tq.REGISTRY and i not in bo.NEEDS_CHOICE}
PLAYED = {i for i in PLAYED if i in EXTRA or i not in tq.OUT_OF_COMBAT}
GEAR = {i['name']: i for i in D['items'] if i['id'] in {f'I{n}' for n in range(117, 130) if n != 124}}  # the simulator has no Heavy Bow
WEAPON = {'Light One-Handed Melee Weapon': '1H Light Melee', 'Heavy One-Handed Melee Weapon': '1H Heavy Melee', 'Light Two-Handed Melee Weapon': '2H Light Melee',
          'Heavy Two-Handed Melee Weapon': '2H Heavy Melee', 'Light Thrown Weapon': 'Light Thrown', 'Heavy Thrown Weapon': 'Heavy Thrown', 'Light Bow': 'Light Bow', 'Shield': 'Shield',
          'Unarmed': 'Unarmed'}
STYLES = ('Diver', 'Skirmisher', 'Back-liner')
STATS = party.STATS
SKILLS = list(T.PC_SKILL_STAT)
flat = lambda s: re.sub(r'\s+', ' ', str(s or '')).strip()
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
levels = lambda t: str(t['level_min']) if t['level_min'] == t['level_max'] else f"{t['level_min']}-{t['level_max']}"


def find(name, names):
    n = norm(name)
    hit = [x for x in names if norm(x) == n] or [x for x in names if n and n in norm(x)]
    if len(hit) != 1:
        raise ValueError(f"'{name}' matches " + (', '.join(sorted(hit)[:8]) if hit else 'nothing'))
    return hit[0]


# ---- A character ----

def blank(name):
    return dict(player=name, charName='', concept='', statPoints={s: 1 for s in STATS}, skillPoints={k: 0 for k in SKILLS}, techniques=[],
                gear=['Unarmed'], attack='Unarmed', style='Skirmisher')


def total(c, k):
    return c['skillPoints'][k] + c['statPoints'][T.PC_SKILL_STAT[k]]


def problems(c):
    out = list(party.check_budget(c['charName'] or c['player'], build(c)))
    b = build(c)
    s = sum(party.xp_spent(b))
    out = [o for o in out if 'XP' not in o]
    if s > XP:
        out.append(f'{s} Experience, {s - XP} over')
    out += [f'{what}' for _, _, what in party.prereq_needs(b) + bo.feature_prereqs(b)]
    ids = [t['id'] for t in b['techniques']]
    out += [f"{TECH[i]['name']}: only once" for i in sorted(set(ids)) if ids.count(i) > 1 and not bo.stackable(i)]
    if sum(bo.is_style(i) for i in ids) > 1:
        out.append('the arena only plays one Style')
    for g in c['gear']:
        need = GEAR[g].get('might_requirement') or 0
        if need > total(c, 'Might'):
            out.append(f"{g} needs Might {need} and yours is {total(c, 'Might')}")
    gold = sum(cost(g) for g in c['gear'])
    if gold > GOLD:
        out.append(f'{gold} Gold, {gold - GOLD} over')
    if sum('Armor' in g for g in c['gear']) > 1:
        out.append('one armor')
    hands = sum(2 if 'Two-Handed' in g or 'Bow' in g else 1 for g in c['gear'] if 'Armor' not in g and g != 'Unarmed')
    if hands > 2:
        out.append(f'{hands} hands of gear')
    if c['attack'] == 'War Magic (Lance)':
        if 'T120' not in ids:
            out.append('attacking with War Magic needs War Magic')
    elif c['attack'] not in [WEAPON.get(g) for g in c['gear']]:
        out.append(f"attack {c['attack']} isn't in the gear")
    for t in b['techniques']:
        fs = {f['name'] for f in t.get('features', ())}
        if fs & bo.CHOICE_FEATURES:
            out.append(f"the arena can't play {', '.join(fs & bo.CHOICE_FEATURES)}")
    return out


def cost(g):
    m = re.match(r'\d+', GEAR[g]['cost'] or '')
    return int(m[0]) if m else 0


def build(c):
    b = party.read_build('hilde_l3.json')
    b = {k: copy.deepcopy(v) for k, v in b.items()}
    b.update(charName=c['charName'], xpBudget=XP, statPoints=dict(c['statPoints']), skillPoints=dict(c['skillPoints']), backgrounds=[], customItems=[],
             customMaterials=[], techniques=copy.deepcopy(c['techniques']), inventory=[{'id': GEAR[g]['id'], 'qty': 1} for g in c['gear']])
    b.pop('simNotes', None)
    return b


def row(c):
    base = {k: '' for k in party._rows()['Hilde']}
    un = [TECH[t['id']]['name'] for t in c['techniques'] if t['id'] == 'T106']
    return dict(base, Name=c['player'], Tier='3', Roster='FALSE', Build='hilde_l3.json', Weapon=c['attack'], Unmodeled=', '.join(un), **{'Play Style': c['style']})


def tech_line(t):
    f = ', '.join(f"{x['name']} {x['count']}" for x in t.get('features', ()))
    return f"{TECH[t['id']]['name']} (Level {party.tech_level(t)}, {2 * party.tech_level(t)} XP)" + (f': {f}' if f else '')


def points(t):
    """Feature points spent and allowed, for a Technique built from Features."""
    b = game_data.feature_budget(t['id'])
    if t['id'] not in bo.BUILDABLES or not b:
        return ''
    rows = {r['Feature Name']: r for r in bo.feature_rows(t['id'])}
    used = sum(int(rows[f['name']]['Point Cost'] or 0) * f['count'] for f in t.get('features', ()))
    return f"  [{used} of {b[party.tech_level(t)][0]} Feature points]"


def sheet(c):
    a, b, d = party.xp_spent(build(c))
    S = lambda k: total(c, k)
    L = [f"{c['charName'] or '(no name)'}, {c['player']}'s. {c['concept']}", f"Experience {a + b + d} of {XP}: Stats {a}, Skills {b}, Techniques {d}. Gold {sum(cost(g) for g in c['gear'])} of {GOLD}",
         'Stats: ' + ', '.join(f'{k} {v}' for k, v in c['statPoints'].items()), 'Skills: ' + (', '.join(f'{k} {v} (Total {S(k)})' for k, v in c['skillPoints'].items() if v) or 'none')]
    L += [f'  {n}. {tech_line(t)}{points(t)}' for n, t in enumerate(c['techniques'], 1)]
    L.append(f"Gear: {', '.join(c['gear'])}. Attacks with {c['attack']}. Plays as a {c['style']}")
    bad = problems(c)
    if not bad:
        p = fighter(c)
        L.append(f"Health {p['max_health']}, cards a day {2 * (c['statPoints']['Cunning'] + c['statPoints']['Mind'])}, Speed {1 + c['statPoints']['Agility']} before armor. "
                 + f"Dodge {8 + max(S('Acrobatics'), S('Brawl'))} before armor, Vital {8 + S('Resilience')}, Mental {8 + S('Composure')}, Vigilant {8 + S('Insight')}")
    L.append('NOT LEGAL YET: ' + '; '.join(bad) if bad else 'Legal.')
    return '\n'.join(L)


def fighter(c):
    return party.make_pc(c['player'], 1, 0, rows={c['player']: row(c)}, edits={'build': build(c)})


# ---- The arena ----

def _run(a):
    names, swaps, rows, seed, k, dmg, up = a
    T.ENEMY_LEVEL_UP, T.ENEMY_DAMAGE_ADJ, T.TRACK_SHARES = up, dmg, True
    day_sim.set_mult(1.0)
    start, won, slots, lost = None, 0, [dict(dmg_out=0, heal_out=0, hits_in=0, downed=0) for _ in names], None
    n = len(se.CURRENT_MIXES)
    for d in range(CAPD):
        rec, start = day_sim.play_day(names, swaps, 3, day_sim.day_mixes((k + d) % n, k + d), seed + k + 10_000_000 * d, rows, start)
        for s, r in zip(slots, rec.get('slots') or ()):
            for q in s:
                s[q] += r[q]
        if rec['lost']:
            lost = '+'.join(x.split('@')[0] for x in se.ENCOUNTERS[3][day_sim.day_mixes((k + d) % n, k + d)[rec['lost'] - 1]])
            break
        won += 1
    return won, slots, lost


def play(names, swaps, rows, n, dmg=0, seed=0, up=UP):
    with mp.Pool() as p:
        r = p.map(_run, [(names, swaps, rows, seed, k, dmg, up) for k in range(n)], chunksize=4)
    d = [x[0] for x in r]
    days = sum(d) + n
    tot = {q: max(1, sum(s[q] for x in r for s in x[1])) for q in ('dmg_out', 'heal_out', 'hits_in')}
    who = [{**{q: round(100 * sum(x[1][i][q] for x in r) / tot[q]) for q in tot}, 'downs': round(10 * sum(x[1][i]['downed'] for x in r) / days, 1)} for i in range(len(names))]
    lost = {}
    for x in r:
        lost[x[2]] = lost.get(x[2], 0) + 1
    return dict(median=st.median(d), mean=round(st.mean(d), 1), se=round(st.stdev(d) / n ** .5, 1), cap=sum(x == CAPD for x in d), days=d,
                who=dict(zip(names, who)), lost=sorted(lost.items(), key=lambda z: -z[1])[:3])


def play_party(cs, n, dmg=0, seed=0, up=UP):
    return play([c['player'] for c in cs], {c['player']: ({'build': build(c)}, None) for c in cs}, {c['player']: row(c) for c in cs}, n, dmg, seed, up)


def say_result(r):
    return (f"Typical party lasts {r['median']:g} days (average {r['mean']}, give or take {2 * r['se']:.1f})\n" + '\n'.join(
        f"  {k}: {w['dmg_out']}% of the damage, {w['heal_out']}% of the healing in fights, takes {w['hits_in']}% of the hits, Downed {w['downs']} times in ten days" for k, w in r['who'].items())
        + '\nLost most often to: ' + '; '.join(f'{k} ({v})' for k, v in r['lost'] if k))


def record(n):
    B = json.load(open(SIM + '/hall_of_fame/runs_levelup/scorecard_l3_run1.json'))['builds']
    R = party._rows()
    bo.START = 'best'
    for label, fix in (('as built', {}), ('Might fixed', {'Beornhard': {'Might': 2, 'Archery': 0}, 'Felix': {'Might': 1}, 'Sable': {'Might': 2}})):
        names, swaps = [], {}
        for a in ('Beornhard', 'Felix', 'Jackal', 'Sable'):
            b = copy.deepcopy(B[a]['optimized'])
            b['skillPoints'].update(fix.get(a, {}))
            r = B[a]['row']
            names.append(r)
            swaps[r] = ({'build': b}, bo.choices_for(R[r], b))
            m = int(b['skillPoints']['Might']) + int(b['statPoints']['Body'])
            print(f"  {a}: {sum(party.xp_spent(b))} XP, Might {m}" + ('' if m >= 3 else ' (Light Armor needs 3)'))
        for dmg in (0, 1):
            print(label, f'enemy hits +{dmg}\n' + say_result(play(names, swaps, R, n, dmg, 500_000)), flush=True)


# ---- The players' command ----

HELP = """name <name> | concept <one line>
stats Agility 3, Body 2, ...      skills Archery 5, Insight 3, ...   (sets the points; the rest stay)
learn <Technique>                 learn Battle Maneuver 3: Half Guard 2, Flurry 1   (Level, then Features)
drop <number on your sheet>       gear Light Bow, Light Armor        (all of it, replaces the last)
attack <weapon>                   (what you hit with, or War Magic)  style Diver | Skirmisher | Back-liner
sheet | card <Technique or gear>, <another> | sheets (everybody's locked characters)
huddle <message> | wait | say <design note>
lock (this is my character)       try (round 2: the party's days with your draft in it)"""


def path(*p):
    return os.path.join(PB, *p)


def load(p, default):
    try:
        return json.load(open(p))
    except FileNotFoundError:
        return default


def save(p, x):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(x, open(p + '.new', 'w'), indent=1)
    os.replace(p + '.new', p)


def post(line):
    with open(path('HUDDLE.md'), 'a') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.write(line.replace('\n', ' ') + '\n')


def card(q):
    pool = {t['name']: t for t in D['techniques']}
    n = find(q, list(pool) + list(GEAR))
    if n in GEAR:
        w = T.WEAPON.get(WEAPON.get(n), {})
        return f"{n}: {GEAR[n]['cost'] or 'free'}, Might {GEAR[n].get('might_requirement') or 0}. {w or flat(GEAR[n]['effects'])}"
    t = pool[n]
    out = f"{n} (Level {levels(t)}; {t['tags']}; needs {flat(t['prereqs'])}). Action {flat(t['action'])}. Cost {flat(t['cost'])}. Target {flat(t['target'])}. {flat(t['effects'])} {flat(t['special'])} {flat(t['builder_notes'])}"
    if t['id'] not in PLAYED:
        out += "\n  THE ARENA CAN'T PLAY THIS ONE."
    for f in D['features']:
        if f['technique_id'] == t['id'] and f['feature_name'] not in bo.CHOICE_FEATURES:
            out += f"\n  - {f['feature_name']} ({f['tier']}, {f['point_cost']} points" + (f", at most {f['max_copies']}" if f['max_copies'] else '') + (f", needs {f['prereq']}" if f['prereq'] else '') + f"): {flat(f['effects'])}"
    return out


def ranks(text, box):
    for part in text.split(','):
        m = re.match(r'\s*([A-Za-z ]+?)\s*(\d+)\s*$', part)
        if not m:
            raise ValueError(f"can't read '{part.strip()}'. Like this: Agility 3, Body 2")
        k = find(m[1], list(box))
        lo = 1 if k in STATS else 0
        if not lo <= int(m[2]) <= 5:
            raise ValueError(f'{k} goes from {lo} to 5')
        box[k] = int(m[2])


def learn(c, text):
    head, _, feats = text.partition(':')
    m = re.match(r'(.+?)\s+(\d)$', head.strip())
    name, lv = (m[1], int(m[2])) if m else (head.strip(), None)
    t = {x['name']: x for x in D['techniques']}
    t = t[find(name, [n for n, x in t.items() if x['id'] in PLAYED or norm(n) == norm(name)])]
    if t['id'] not in PLAYED:
        raise ValueError(f"the arena can't play {t['name']}")
    lv = lv or t['level_min']
    if not t['level_min'] <= lv <= t['level_max']:
        raise ValueError(f"{t['name']} is Level {levels(t)}")
    e = dict(id=t['id'], name=t['name'], level=lv)
    if feats.strip():
        rows = [f['feature_name'] for f in D['features'] if f['technique_id'] == t['id']]
        e['features'] = []
        for p in feats.split(','):
            q = re.match(r'\s*(.+?)\s*(\d*)\s*$', p)
            e['features'].append(dict(name=find(q[1], rows), count=int(q[2] or 1)))
    c['techniques'].append(e)


def act(me, c, a, S):
    v, _, x = a.strip().partition(' ')
    x = x.strip()
    if v == 'help': return HELP
    if v == 'name': c['charName'] = x
    elif v == 'concept': c['concept'] = x
    elif v == 'stats': ranks(x, c['statPoints'])
    elif v == 'skills': ranks(x, c['skillPoints'])
    elif v == 'learn': learn(c, x)
    elif v == 'drop':
        n = int(x)
        if not 1 <= n <= len(c['techniques']):
            raise ValueError(f'no number {n}')
        return 'Dropped ' + tech_line(c['techniques'].pop(n - 1)) + '. The numbers have moved up'
    elif v == 'gear': c['gear'] = [find(g, list(GEAR)) for g in x.split(',')]
    elif v == 'attack': c['attack'] = 'War Magic (Lance)' if 'war' in x.lower() else WEAPON[find(x, list(WEAPON))]
    elif v == 'style': c['style'] = find(x, STYLES)
    elif v == 'sheet': return sheet(c)
    elif v == 'card': return '\n'.join(card(q) for q in x.split(','))
    elif v == 'sheets': return '\n\n'.join(sheet(z) for z in locked().values()) or 'Nobody has locked anybody yet'
    elif v == 'huddle': post(f'**{me}:** {x}')
    elif v == 'say':
        with open(path(me, 'remarks.md'), 'a') as f: f.write(f'- {x}\n')
    elif v == 'wait':
        t = time.time()
        while time.time() - t < 75 and not unread(me): time.sleep(2)
    elif v == 'lock':
        if problems(c): raise ValueError('not legal yet: ' + '; '.join(problems(c)))
        if not c['charName']: raise ValueError('they need a name')
        fighter(c)  # stops here if the simulator can't build them
        save(path('locked', me + '.json'), c)
        post(f"*{me} locked {c['charName']}: {c['concept']}*")
        return 'Locked. You can change your mind and lock again until the round ends'
    elif v == 'try': return attempt(me, c, S)
    else: raise ValueError(f"no such action '{v}'. " + HELP)
    return ''


def locked():
    return {n: json.load(open(path('locked', n + '.json'))) for n in S0()['players'] if os.path.exists(path('locked', n + '.json'))}


def S0():
    return load(path('round.json'), dict(round=1, tries=0, players=['Jaffa', 'Oatcake', 'Figroll', 'Snap']))


def attempt(me, c, S):
    if S['round'] != 2: raise ValueError("the arena's shut. This round's blind")
    used = load(path(me, 'tries.json'), [])
    if len(used) >= S['tries']: raise ValueError('no tries left')
    if problems(c): raise ValueError('not legal yet, so that did not cost a try: ' + '; '.join(problems(c)))
    others = locked()
    party_ = [c if n == me else others[n] for n in S['players']]
    with open(path('arena.lock'), 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        r = play_party(party_, 120)
        easy, own = play_party(party_, 40, up=1), play_party(party_, 40, up=0)
    save(path(me, 'tries.json'), used + [dict(character=copy.deepcopy(c), party={n: z['charName'] for n, z in others.items()}, others=others, easy=[easy['median'], easy['mean']], own=[own['median'], own['mean']], **r)])
    post(f"*{me} tried {c['charName']} with everybody's locked characters: {r['median']:g} days (average {r['mean']})*")
    return say_result(r) + f"\nWith enemies one Level up and not two: {easy['median']:g} days (average {easy['mean']}). At your own Level: {own['median']:g} days (average {own['mean']})" + f"\n{S['tries'] - len(used) - 1} of your tries left. Lock it if you want to keep it"


def unread(me):
    seen = load(path(me, 'seen.json'), 0)
    lines = open(path('HUDDLE.md')).read().splitlines() if os.path.exists(path('HUDDLE.md')) else []
    return [x for x in lines[seen:] if x and not x.startswith((f'**{me}:', f'*{me} '))]


def main():
    me, acts = sys.argv[1], sys.argv[2:]
    S = S0()
    if me not in S['players']: sys.exit(f"who's {me}?")
    os.makedirs(path(me), exist_ok=True)
    c = load(path(me, 'draft.json'), blank(me))
    n = load(path(me, f"calls{S['round']}.json"), 0) + 1
    save(path(me, f"calls{S['round']}.json"), n)
    out, bad = [], False
    if n > S.get('calls', 40): out, acts = ["That's all your calls. Write your report"], []
    for a in acts:
        if bad: out.append(f'(skipped: {a})'); continue
        keep = copy.deepcopy(c)
        try:
            got = act(me, c, a, S)
            if got: out.append(got)
        except Exception as e:
            c, bad = keep, True
            out.append(f'!! {a}: {e}')
    save(path(me, 'draft.json'), c)
    if acts and any(a.split()[0] in ('stats', 'skills', 'learn', 'drop', 'gear', 'attack', 'style') for a in acts if a.split()) and 'sheet' not in acts: out.append(sheet(c))
    new = unread(me)
    if new:
        out.append('--- the huddle ---\n' + '\n'.join(new))
        save(path(me, 'seen.json'), len(open(path('HUDDLE.md')).read().splitlines()))
    out.append(f"(call {n} of {S.get('calls', 40)})")
    text = '\n'.join(out)
    with open(path(me, 'log.txt'), 'a') as f: f.write(f"\n=== round {S['round']}, call {n}: {sys.argv[2:]}\n{text}\n")
    print(text)


def catalogue():
    print('# Techniques the arena can play\n\nName (Level; tags; needs): action. What it does, cut short. `card <name>` has all of it, and the Features.\n')
    for t in sorted((TECH[i] for i in PLAYED), key=lambda t: (t['level_min'], t['name'])):
        e = flat(t['effects'])
        print(f"- **{t['name']}** ({levels(t)}; {t['tags']}; {flat(t['prereqs'])}): {flat(t['action'])[:45]}. {e if len(e) < 190 else e[:180].rsplit(' ', 1)[0] + '...'}")
    print('\n# Gear\n')
    for g in GEAR:
        w = T.WEAPON.get(WEAPON.get(g))
        i = GEAR[g]
        print(f"- {g}: {i['cost'] or 'free'}, Might Total {i.get('might_requirement') or 0}" + (f". {w['skill']}, Accuracy {w['accuracy']}, damage {w['damage_base']} + {w['damage_stat']}, Defense {w['defense']}" if w else ''))


if __name__ == '__main__':
    a = sys.argv
    if a[1] == '--catalogue': catalogue()
    elif a[1] == '--record': record(int(a[2]) if len(a) > 2 else 300)
    elif a[1] == '--round': save(path('round.json'), dict(S0(), round=int(a[2]), tries=int(a[3]) if len(a) > 3 else 0, calls=40 if a[2] == '1' else 25))
    elif a[1] == '--score':
        cs = list(locked().values())
        n = int(a[2]) if len(a) > 2 else 300
        for dmg, up in ((0, 2), (1, 2), (0, 1), (0, 0)): print(f'enemies +{up} Levels, hits +{dmg}\n' + say_result(play_party(cs, n, dmg, 500_000, up)), flush=True)
    else: main()
