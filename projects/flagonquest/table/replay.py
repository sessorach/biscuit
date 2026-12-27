#!/usr/bin/env python3
"""Turn a finished fight into a page you can step through: the map, every flip with its numbers, and what each seat was thinking.

    python3 replay.py <fight folder> <encounter.json> <notes.json> <out.html>

The fight folder is what file_fight.py leaves (state.json, audit.jsonl, transcript.txt, and thoughts.jsonl or remarks.md).
notes.json is the host's part: the title, what to look for, and anything the log didn't keep. balance/replays/ has one to copy.
It works everything out again from the log and stops if it doesn't end up where the table did.
"""
import html, json, os, re, sys
from math import comb

F, ENC, NOTES, OUT = sys.argv[1:]
load = lambda f: json.load(open(f)); lines = lambda f: [json.loads(x) for x in open(f)] if os.path.exists(f) else []
s, enc, notes = load(f'{F}/state.json'), load(ENC), load(NOTES); end = s['creatures']; log = s['log']; esc = html.escape
audit = [a for a in lines(f'{F}/audit.jsonl') if a['kind'] == 'luck']; toofar = [a for a in lines(f'{F}/audit.jsonl') if a['kind'] == 'too far']
FOES = enc['foes']; PCS = [n for n in end if end[n]['side'] == 'pc']; owner = {end[n]['owner']: n for n in PCS}
hits = {n: re.search(r'\+(\d+) vs.*?deals (\d+) (\w+) damage', f['sheet'], re.S) for n, f in FOES.items()}
reach = {n: int((re.search(r'range (\d+)', f['sheet']) or [0, 1])[1]) for n, f in FOES.items()}

# ---- what each flip cost, from the commands people typed. A line that starts with !! is where the table stopped a call.
typed = {}
for block in open(f'{F}/transcript.txt').read().split('\n===== ')[1:]:
    head, _, body = block.partition('\n'); acts = head.partition(': ')[2].split(' || '); bad = re.search(r'^> (.*)\n!! ', body, re.M)
    for a in acts:
        if bad and a[:80] == bad[1]: break
        m = re.match(r'flip (\w+) .*?vs [A-Za-z]', a)
        if m: o = {k: int(v) for k, v in re.findall(r'\b(gamble|ap) (\d+)', a.partition(' because ')[0])}; typed.setdefault(m[1], []).append(o)

# ---- play the log again
now = {n: {'pos': (enc['party_at'][n] if n in PCS else FOES[n]['pos']), 'hp': sum(end[n]['max']) if n in PCS else end[n]['max'], 'sh': end[n]['max'][0] if n in PCS else 0, 'fx': {}, 'by': {}, 'down': False} for n in end}
top = {n: now[n]['hp'] for n in end}
snap = lambda: {n: [*c['pos'], c['hp'], ', '.join(f'{k} {v}' if v < 900 else k for k, v in c['fx'].items()), c['down'], n in PCS and c['sh'] <= 0] for n, c in now.items()}
marks = {}; turns = [{'who': None, 'round': 0, 'items': [], 'before': snap()}]; ai = 0; last = None; choices = []; checks = {'flips': 0, 'foe': 0, 'luck': [], 'far': [], 'over': [], 'dmg': []}


def odds(need, luck, dmg, res, prot):
    """Chance to hit, and the Health it takes off on average: a suit in four adds 1 damage a card."""
    p = max(0, min(13, 14 - max(1, need))) / 13; k = 1 + abs(luck); h = 1 - (1 - p) ** k if luck >= 0 else p ** k
    return h, h * sum(comb(k, j) * .25 ** j * .75 ** (k - j) * max(0, dmg + j - res - prot) for j in range(k + 1))


def aim(foe, t, dfn, extra=0):
    """The odds of this enemy's attack on somebody, with the chips as they are right now."""
    m = hits[foe]; c, fx = end[t], now[t]['fx']; dfn = dfn if dfn in ('mental', 'vital', 'vigilant') else c['defend']
    luck = bool(FOES[foe].get('aimed')) + (now[t]['sh'] <= 0) + (fx.get('Harried', 0) if dfn in ('parry', 'dodge') else 'Vulnerable' in fx) - ('Crippled' in now[foe]['fx']) - (now[foe]['by'].get('Frightened') == t) + extra
    return odds(c[dfn] - int(m[1]), luck, int(m[2]), c['resist'][m[3].lower()], fx.get('Protected', 0))


def add(kind, **k): turns[-1]['items'].append({'kind': kind, **k}); return turns[-1]['items'][-1]


wants = [x for x in lines(f'{F}/thoughts.jsonl') if x['who'] == 'GM']
for i, l in enumerate(log):
    t = l['text']; T = turns[-1]; T['to'] = i
    for w in notes.get('scenery', []):
        if w['after'] in t and w['name'] not in marks: marks[w['name']] = w['spots']
    if t.startswith('Reflex: '):
        T['after'] = snap(); add('note', text=t); turns.append({'who': s['order'][0], 'round': 1, 'items': [], 'before': snap()}); continue
    if t[0] in '"(' or i == 0: add('talk', who=l['who'], text=t); continue
    if m := re.match(r"(\w+)'s turn ends(.*)\. Now (\w+) \(round (\d+)\)", t):
        c = now[m[1]]
        for e, n in re.findall(r'(\w+) down to (\d+)', m[2]): c['fx'][e] = int(n)
        for e in re.findall(r'(\w+) (?:ends|clears)', m[2]): c['fx'].pop(e, None)
        if b := re.search(r'bleeds, loses (\d+) Health(?: \((\d+) stopped by Protected\))?', m[2]):
            lost, kept = int(b[1]), int(b[2] or 0); c['hp'] -= lost; c['sh'] = max(0, c['sh'] - lost); add('note', text=f"{m[1]} bleeds and loses {lost} Health" + (f' ({kept} stopped by Protected)' if kept else '') + (f'. {m[1]} is Down' if 'IS DOWN' in m[2] else ''))
            for e, k in (('Protected', kept), ('Bleeding', lost + kept)):
                if e in c['fx'] and f'{e} down to' not in m[2][b.end():]: c['fx'][e] -= k  # a count given after the bleed already has it taken off
                if c['fx'].get(e, 1) <= 0: c['fx'].pop(e)
            if 'IS DOWN' in m[2]: c['down'] = True
        T['after'] = snap(); T['marks'] = dict(marks); turns.append({'who': m[3], 'round': int(m[4]), 'items': [], 'before': snap()}); last = None; continue
    if m := re.match(r'(\w+) (?:moves (\d+) m to|ends up at) (\d+),(\d+)', t): now[m[1]]['pos'] = [int(m[3]), int(m[4])]; add('move', text=t.replace(',', ', ', 1)); T['ap'] = T.get('ap', 0) + ('(1 AP' in t); last = None; continue
    if m := re.match(r'(\w+) flips (.*?)(?: \(Luck ([+-]\d+)\))? against (\w+): (\d+)([+-]\d+) = (\d+), (hits|misses)(?: with (\d+) Extra)?', t):
        a = audit[ai]; ai += 1; assert (a['by'], a['target']) == (m[1], m[4]), (i, t, a)
        o = typed[m[1]].pop(0); T['ap'] = T.get('ap', 0) + o.get('ap', 0) * (m[1] == T['who']); checks['flips'] += 1
        last = add('flip', by=m[1], at=m[4], cards=m[2], luck=int(m[3] or 0), best=int(m[5]), bonus=int(m[6]), total=int(m[7]), hit=m[8] == 'hits', es=int(m[9] or 0), dfn=a['defense'], need=end[m[4]][a['defense']],
                   good=a['good_from_chips'], bad=a['bad_from_chips'], gap=a['net_claimed'] - a['net_expected'], claimed=a['claimed'], why=a.get('why', ''), gamble=o.get('gamble', 0), then=[], plays=[], frm=[*now[m[1]]['pos']], to=[*now[m[4]]['pos']])
        if m[1] != T['who']: last['owed'] = o.get('ap', 0)  # a held attack
        if m[1] in FOES:
            checks['foe'] += 1
            if a['net_claimed'] != a['net_expected']: checks['luck'].append(t)
            if a['distance'] > reach[m[1]]: checks['far'].append(t)
            taunter = now[m[1]]['by'].get('Taunted') if 'Taunted' in now[m[1]]['fx'] else None
            if taunter:
                b = a['defense']; miss = m[4] != taunter
                hurt = [(now[p]['hp'] / top[p], end[p]['resist']['physical'], p) for p in PCS if not now[p]['down']]; worst = min(h[0] for h in hurt)
                choices.append({'n': len(choices) + 1, 'turn': len(turns) - 1, 'round': T['round'], 'foe': m[1], 'at': m[4], 'taunter': taunter, 'with': aim(m[1], m[4], b, -1 if miss else 0), 'without': aim(m[1], m[4], b), 'double': aim(m[1], m[4], b, -2), 'obey': aim(m[1], taunter, b), 'hit': m[8] == 'hits', 'lost': 0, 'frm': [*now[m[1]]['pos']], 'to': [*now[m[4]]['pos']], 'tpos': [*now[taunter]['pos']], 'worst': now[m[4]]['hp'] / top[m[4]] == worst})
                said = next((x['text'] for x in reversed(wants) if x['round'] == T['round'] and x['text'].startswith(m[1] + ' goes for')), ''); other = re.search('|'.join(PCS), said.lower().partition('without the taunt')[2].title())
                if notes.get('rather') and other and other[0] != m[4]: choices[-1]['other'] = (other[0], aim(m[1], other[0], b, -1), aim(m[1], other[0], b, -2))
                last['choice'] = choices[-1]
        if 'is Harried once' in t: now[m[4]]['fx']['Harried'] = now[m[4]]['fx'].get('Harried', 0) + 1
        continue
    if m := re.match(r'(\w+) plays (\w+)(?: over (\w+))? on (\w+)\'s flip: (\d+)([+-]\d+) = (\d+), (hits|misses)(?: with (\d+) Extra)?', t):
        last['plays'].append(f'{m[1]} plays {m[2]}' + (f' over {m[3]}' if m[3] else ' for its suit')); last.update(best=int(m[5]), total=int(m[7]), hit=m[8] == 'hits', es=int(m[9] or 0)); continue
    if m := re.match(r'(\w+) takes (\d+) (\w+) damage, loses (\d+) Health', t):
        n, raw, kind, lost = m[1], int(m[2]), m[3], int(m[4]); c = now[n]; res = end[n]['resist'][kind]; p = re.search(r'(\d+) stopped by Protected', t); p = int(p[1]) if p else 0
        if p: c['fx']['Protected'] -= p; c['fx'] = {k: v for k, v in c['fx'].items() if v}
        if max(0, raw - res) - p > lost and c['hp'] - lost > 0: checks['dmg'].append(t)
        if last and last['by'] in FOES and raw != int(hits[last['by']][2]) + last['es']: checks['dmg'].append(t)
        c['hp'] = max(0, c['hp'] - lost); c['sh'] = max(0, c['sh'] - lost); tail = ''
        if 'IS DOWN' in t:
            c['down'] = True; tail = f' <b>{n} is Down.</b>'
            for o in now.values():
                for e in ('Taunted', 'Grappled') + (() if notes.get('fright_stays') else ('Frightened',)):  # it stayed in the fights before December 26's ruling
                    if o['by'].get(e) == n: o['fx'].pop(e, None)
            c['fx'].pop('Grappled', None)
        sum_ = f'{raw} {kind} damage, less {min(res, raw)} Resist' + (f', less {p} Protected' if p else '') + f': <b>{n} loses {lost} Health</b> ({c["hp"]} of {top[n]} left).' + tail
        (last['then'] if last and last['at'] == n else T['items']).append(sum_ if last and last['at'] == n else {'kind': 'note', 'text': re.sub('<.*?>', '', sum_)})
        if last and last.get('choice'): last['choice']['lost'] = lost
        continue
    if m := re.match(r'(\w+) gets (\w+) (\d+)(?: \(now (\d+)\))?', t):
        now[m[1]]['fx'][m[2]] = int(m[4] or m[3]); now[m[1]]['by'][m[2]] = last['by'] if last else l['who'] if l['who'] in now else notes.get('taunter', l['who']); w = f'{m[1]} is {m[2]}' + (' for the rest of the fight.' if int(m[3]) > 900 else f' {m[3]} more, {m[4]} in all.' if m[4] and m[4] != m[3] else f' {m[3]}.')
        (last['then'].append(w) if last else add('note', text=w)); continue
    if m := re.match(r'(\w+) heals .*Shallow (\d+), Deep (\d+)', t): now[m[1]].update(hp=int(m[2]) + int(m[3]), sh=int(m[2]), down=False); add('note', text=t.split(':')[0] + f' ({now[m[1]]["hp"]} of {top[m[1]]}).'); continue
    if m := re.match(r'(\w+) heals (\d+)( and is back up)?$', t):  # an enemy
        c = now[m[1]]; c['hp'] = min(top[m[1]], c['hp'] + int(m[2])); c['down'] = False; add('note', text=f'{t} ({c["hp"]} of {top[m[1]]}).'); continue
    if m := re.match(r'(\w+) loses (\w+) (all|\d+)$', t):
        fx = now[m[1]]['fx']; fx[m[2]] = 0 if m[3] == 'all' else fx.get(m[2], 0) - int(m[3]); now[m[1]]['fx'] = {k: v for k, v in fx.items() if v > 0}; add('note', text=t); continue
    if m := re.match(r'(.+) on the map at (\d+),(\d+)(?: to (\d+),(\d+))?$', t): x, y = int(m[2]), int(m[3]); marks[m[1]] = [x, y, int(m[4] or x), int(m[5] or y)]; add('note', text=t); continue
    if m := re.match(r'(\w+) casts Wall of (\w+) on ([\d, ]+?) \(', t):
        for k in m[3].split(): x, y = map(int, k.split(',')); marks[f'{m[2].lower()} {k}'] = [x, y, x, y]
        T['ap'] = T.get('ap', 0) + 2; add('note', text=re.sub(r' \(2 AP.*?\)', '', t)); last = None; continue
    if m := re.match(r'(\w+) hacks at the ice at (\S+) ', t):
        if 'is gone' in t: marks.pop(f'ice {m[2]}')
        T['ap'] = T.get('ap', 0) + 2; add('note', text=re.sub(r' \(2 AP.*?\)', '', t)); last = None; continue
    if m := re.match(r'(The Wall of Fire|A statue) attacks (\w+): .* against (\w+), (hits|misses)', t):
        if m[3] == 'Dodge' and not FOES.get(m[2], {}).get('omniguard'): now[m[2]]['fx']['Harried'] = now[m[2]]['fx'].get('Harried', 0) + 1
        last = None; add('note', text=t); continue
    if m := re.match(r'(.+) is off the map$', t): marks.pop(m[1], None); add('note', text=t); continue
    if re.match(r'\w+ holds an attack \(', t): T['ap'] = T.get('ap', 0) + int(re.search(r'\((\d+) AP', t)[1])
    if m := re.match(r'(\w+) spends (\d+) AP', t):
        if m[1] == T['who']: T['ap'] = T.get('ap', 0) + int(m[2])
    add('note', text=t)
turns[-1]['after'] = snap(); turns[-1]['marks'] = dict(marks)
if notes.get('no_taunts'): choices.clear()  # the fight's about something else, so leave the table of Taunts out

# ---- does it end where the table did?
for n, c in end.items():
    hp = c['shallow'] + c['deep'] if n in PCS else c['health']; fx = {k.title(): v['n'] for k, v in c['fx'].items()}
    assert now[n]['hp'] == hp and list(now[n]['pos']) == c['pos'] and now[n]['down'] == c['down'], (n, now[n], c['pos'], hp)
    assert c['down'] or now[n]['fx'] == fx, (n, now[n]['fx'], fx)
assert ai == len(audit), (ai, len(audit))
debt = {}  # what friends spent of yours comes out of your next turn
for T in turns:
    for it in T['items']:
        m = it['kind'] == 'note' and re.match(r'(\w+) spends (\d+) AP', it['text'])
        if it.get('owed'): debt[it['by']] = debt.get(it['by'], 0) + it['owed']
        if m and m[1] != T['who']: debt[m[1]] = debt.get(m[1], 0) + int(m[2])
    if T['who'] and T.get('ap', 0) + debt.pop(T['who'], 0) > 4: checks['over'].append((T['round'], T['who']))

# ---- put each remark on a turn
th = lines(f'{F}/thoughts.jsonl')
if not th:
    for m in re.finditer(r'^- \*\*(\w+)\*\*, call \d+, round (\d+): (.*)$', open(f'{F}/remarks.md').read(), re.M): th.append({'who': m[1], 'round': int(m[2]), 'text': m[3]})
for x in th:
    who = re.match(r'(\w+) goes for', x['text']); who = who[1] if x['who'] == 'GM' and who and who[1] in FOES else owner.get(x['who'])
    at = next((T for T in turns if T['who'] == who and T['round'] == x['round']), None)
    if 'at' in x: at = next((T for T in turns if T.get('to', 1e9) >= x['at']), turns[-1])
    (at or turns[0 if x['round'] == 0 else -1]).setdefault('think', []).append(x)

# ---- the page
LOOK = notes.get('look')  # colours for a map that isn't the river: floor, wall, solid, and one for each other letter
W, H = len(enc['map']['rows'][0]), len(enc['map']['rows']); mark = {n: end[n]['mark'] for n in end}
def field(box, extra='', tokens=True, names=()):
    if LOOK:
        o = [f'<svg viewBox="{box}" role="img" aria-label="Battle map">', f'<rect width="{W}" height="{H}" fill="{LOOK["floor"]}"/>']
        for y, r in enumerate(enc['map']['rows']):
            for m in re.finditer(r'([^.~])\1*', r): o.append(f'<rect x="{m.start()}" y="{y}" width="{len(m[0])}" height="1.02" fill="{LOOK[m[1]]}"/>')
            o += [f'<rect x="{x + .1}" y="{y + .1}" width=".8" height=".8" rx=".18" fill="{LOOK["~"]}"/>' for x, c in enumerate(r) if c == '~']
        return ''.join(o) + f'<path class="grid" d="{"".join(f"M{x} 0V{H}" for x in range(1, W))}{"".join(f"M0 {y}H{W}" for y in range(1, H))}"/>' + extra + '</svg>'
    o = [f'<svg viewBox="{box}" role="img" aria-label="Battle map">', f'<rect class="water" x="0" y="0" width="{W}" height="{H}"/>']
    o += [f'<path class="ripple" d="M{x} {y}q.5-.18 1 0t1 0"/>' for x, y in [(4, 1.9), (9, 3.2), (16, 1.7), (13, 7.3), (5, 7.5), (18.5, 4.6), (2, 4.4), (8, 5.6), (15, 5.1)]]
    for y, r in enumerate(enc['map']['rows']):
        for x, ch in enumerate(r):
            if ch == '#': o.append(f'<circle class="tree{(x * 7 + y * 3) % 2}" cx="{x + .5}" cy="{y + .5}" r=".62"/>')
            if ch == '~': o.append(f'<path class="rock" d="M{x + .08} {y + .82}q-.05-.5.3-.66t.52.12q.12.3.06.54z"/>')
    o.append(f'<path class="grid" d="{"".join(f"M{x} 1V{H - 1}" for x in range(1, W))}{"".join(f"M1 {y}H{W - 1}" for y in range(1, H))}"/>')
    return ''.join(o) + extra + '</svg>'
def token(n, x, y, cls='', sub=''): return f'<g class="tok {"pc" if n in PCS else "foe"} {cls}" data-n="{n}" style="transform:translate({x + .5}px,{y + .5}px)"><circle r=".46"/><text y=".2">{mark[n]}</text>{sub}</g>'

def picture():
    """Every attack a Taunted enemy made, drawn from where it stood to who it hit."""
    x0 = min(min(c['frm'][0], c['to'][0], c['tpos'][0] - 2 * (c['tpos'][0] >= 4)) for c in choices); x1 = max(max(c['frm'][0], c['to'][0]) for c in choices); o = []; seen = {}
    for c in choices:
        (a, b), (u, v) = c['frm'], c['to']; k = seen.setdefault((a, b, u, v), 0); seen[a, b, u, v] += 1; d = ((u - a) ** 2 + (v - b) ** 2) ** .5 or 1; f = (d - .62) / d; bend = .35 + .5 * k + .12 * (c['n'] % 3)
        mx, my = (a + u) / 2 + .5 + bend * (v - b) / d, (b + v) / 2 + .5 - bend * (u - a) / d
        o.append(f'<path class="shot {"obey" if c["at"] == c["taunter"] else ""}" marker-end="url(#{"h2" if c["at"] == c["taunter"] else "h1"})" d="M{a + .5} {b + .5}Q{mx:.2f} {my:.2f} {a + .5 + (u - a) * f:.2f} {b + .5 + (v - b) * f:.2f}"/>')
    spots = {}
    for c in choices:
        for n, p in ((c['foe'], c['frm']), (c['at'], c['to']), (c['taunter'], c['tpos'])): spots.setdefault(n, []).append(tuple(p))
    for n, ps in spots.items():
        for j, p in enumerate(list(dict.fromkeys(ps))[:1 if n == choices[0]['taunter'] else None]): o.append(token(n, *p, '' if j == 0 else 'ghost', f'<text class="nm" style="text-anchor:{"start" if n in FOES else "middle" if p[0] < 4 else "end"}" x="{.56 if n in FOES else 0 if p[0] < 4 else -.56}" y="{.17 if n in FOES or p[0] >= 4 else .98}">{n}</text>' if j == 0 and notes.get('names', True) else ''))
    defs = ''.join(f'<marker id="{i}" viewBox="0 0 6 6" refX="4" refY="3" markerWidth="4.2" markerHeight="4.2" orient="auto"><path class="{c}" d="M0 0L6 3L0 6z"/></marker>' for i, c in (('h1', 'm1'), ('h2', 'm2')))
    if notes.get('whole'): return field(f'0 0 {W} {H}', f'<defs>{defs}</defs>' + ''.join(o))
    return field(f'{max(0, x0 - 1)} 0 {min(W, x1 + 3) - max(0, x0 - 1)} {H}', f'<defs>{defs}</defs>' + ''.join(o))

SUIT = {'S': '♠', 'H': '♥', 'D': '♦', 'C': '♣'}; cards = lambda t: re.sub(r'\b(10|[2-9AJQK])([SHDC])\b', lambda m: f'<span class="{"red" if m[2] in "HD" else ""}">{m[1]}{SUIT[m[2]]}</span>', t)
plural = lambda n, w: f'{n} {w}' + ('' if n == 1 else 'es' if w.endswith('s') else 's')
def flip(f):
    luck = []
    count = lambda xs: ', '.join(f'{x[0].upper() + x[1:]}' + (f' ×{xs.count(x)}' if xs.count(x) > 1 else '') for x in dict.fromkeys(xs))
    if f['good']: luck.append('Good Luck from ' + count(f['good']))
    if f['bad']: luck.append('Bad Luck from ' + count(f['bad']))
    if f['why']: luck.append('they gave as the reason: ' + f['why'])
    elif f['gap']: luck.append(f'{"Good" if f["gap"] > 0 else "Bad"} Luck {abs(f["gap"])} more that {f["by"]} claimed for a Technique or cover')
    use = '' if not f['luck'] else f' ({"best" if f["luck"] > 0 else "worst"} of {len(f["cards"].split())}, Luck {f["luck"]:+d})'
    o = f'<div class="flip {"hit" if f["hit"] else "miss"}"><p><b>{f["by"]}</b> attacks <b>{f["at"]}</b>. <span class="res">{"Hit" if f["hit"] else "Miss"}{", " + plural(f["es"], "Extra Success") if f["es"] else ""}</span></p>'
    o += f'<p class="num">{cards(f["cards"])}{use}{"; " + "; ".join(cards(p) for p in f["plays"]) if f["plays"] else ""}. {f["best"]} {"+" if f["bonus"] >= 0 else "−"} {abs(f["bonus"])} = <b>{f["total"]}</b> against {f["dfn"].title()} {f["need"]}{", Gambling " + str(f["gamble"]) if f["gamble"] else ""}.{" " + "; ".join(luck)[0].upper() + "; ".join(luck)[1:] + "." if luck else ""}</p>'
    return o + ''.join(f'<p class="then">{x}</p>' for x in f['then']) + '</div>'
def block(i, T):
    think = lambda: ''.join(f'<blockquote><b>{"The GM" if x["who"] == "GM" else x["who"]}</b> {cards(esc(x["text"]))}</blockquote>' for x in T.get('think', [])); body = []; run = []
    def flush():
        if run: body.append('<p class="acts">' + ' '.join(run) + '</p>'); run.clear()
    for it in T['items']:
        if it['kind'] == 'talk': flush(); body.append(f'<p class="talk"><b>{"The GM" if it["who"] == "GM" else it["who"]}</b> {esc(it["text"])}</p>')
        elif it['kind'] == 'flip': flush(); body.append(flip(it))
        else: run.append(cards(esc(it['text'])).rstrip('.') + '.')
    flush(); foe = T['who'] in FOES; ch = next((f['choice'] for f in T['items'] if f.get('choice')), None); host = notes.get('turns', {}).get(f"{T['round']} {T['who']}")
    tag = f'<span class="tag">{"Taunted, went past " + ch["taunter"] if ch["at"] != ch["taunter"] else "Taunted, went for " + ch["taunter"]}</span>' if ch else ''
    who = T['who'] or 'Before the fight'; seat = '' if not T['who'] else ' <small>the GM</small>' if foe else f' <small>{end[who]["owner"]}</small>'
    return f'<article id="t{i}" data-i="{i}" class="{"foe" if foe else "pc"}"><h4><button type="button" data-go="{i}">{who}</button>{seat}{tag}</h4>' + (think() if foe else '') + ''.join(body) + ('' if foe else think()) + (f'<p class="host"><b>Host</b> {host}</p>' if host else '') + '</article>'
rounds = {}
for i, T in enumerate(turns): rounds.setdefault(T['round'], []).append(block(i, T))
play = ''.join((f'<h3 id="round-{r}">Round {r}</h3>' if r else '') + ''.join(b) for r, b in rounds.items())

past = [c for c in choices if c['at'] != c['taunter']]; pct = lambda x: f'{x * 100:.0f}%'
rows = ''.join(f'<tr class="{"" if c in past else "obey"}"><td>{c["round"]}</td><td><a href="#t{c["turn"]}">{c["foe"]}</a> at {c["at"]}</td><td class="bar"><i style="width:{c["without"][0] * 100:.0f}%"></i><b style="width:{c["with"][0] * 100:.0f}%"></b><span>{pct(c["with"][0]) + (", from " + pct(c["without"][0]) if c in past else "")}</span></td><td>{c["with"][1]:.1f}</td>{f'<td>{c["obey"][1]:.1f}</td>' if c in past else "<td>Did</td>" if past else ""}{(f'<td>{c["other"][0]}, {c["other"][1][1]:.1f}, or {c["other"][2][1]:.1f} with Bad Luck twice</td>' if c.get("other") else "<td>The same</td>") if notes.get("rather") else ""}<td>{"Missed" if not c["hit"] else "Hit, " + str(c["lost"]) + " Health"}</td></tr>' for c in choices)
def fill(t):
    v = {'attacks': len(choices), 'past': len(past), 'saved': f'{sum(c["without"][1] - c["with"][1] for c in past):.1f}', 'worst': sum(c['worst'] for c in past), 'better': sum(c['with'][1] > c['obey'][1] for c in past), 'flips': checks['flips'], 'foeflips': checks['foe'], 'obeyhp': f'{sum(c["obey"][1] for c in past):.1f}', 'pasthp': f'{sum(c["with"][1] for c in past):.1f}'}
    return re.sub(r'\{(\w+)\}', lambda m: str(v[m[1]]), t)
print({k: v for k, v in checks.items()}, fill('past {past}/{attacks}, saved {saved}, worst hurt {worst}, better by odds {better}, expected {pasthp} against {obeyhp}'))
for c in choices: print(f"round {c['round']}, {c['foe']} at {c['at']}: average Health with no Taunt {c['without'][1]:.2f}, with it {c['with'][1]:.2f}, if it gave Bad Luck twice {c['double'][1]:.2f}, going for {c['taunter']} {c['obey'][1]:.2f}")
for c in choices:
    if c.get('other'): print(f"round {c['round']}, {c['foe']} would rather {c['other'][0]}: {c['other'][1][1]:.2f}, or {c['other'][2][1]:.2f} with Bad Luck twice, against {c['with'][1]:.2f}")
sec = lambda k: ''.join(f'<li>{fill(x)}</li>' for x in notes[k])
data = {'turns': [{'who': T['who'], 'round': T['round'], 's': T['after'], 'b': T['before'], 'm': list(T.get('marks', {}).items()), 'a': [[f['frm'], f['to'], f['hit']] for f in T['items'] if f['kind'] == 'flip']} for T in turns], 'top': top, 'pcs': PCS, 'start': next((c['turn'] for c in past), 1)}
first = turns[0]['before']
page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'replay.html')).read()
for k, v in {'TITLE': esc(notes['title']), 'SEARCH': esc(notes['about']), 'LEAD': fill(notes['lead']), 'WARN': fill(notes['warning']), 'PICTURE': picture() if choices else '', 'CAPTION': fill(notes['caption']), 'ROWS': rows, 'HIDE': '' if choices else 'hidden', 'TAUNTER': choices[0]['taunter'] if choices else '', 'FOUND': sec('found'), 'CHECKED': sec('checked'), 'MISSING': sec('missing'), 'BOARD': field(f'0 0 {W} {H}', '<g id="marks"></g><g id="shots"></g>' + ''.join(token(n, first[n][0], first[n][1]) for n in end)),
             'ROSTER': ''.join(f'<li data-r="{n}" class="{"pc" if n in PCS else "foe"}"><i>{mark[n]}</i><b>{n}</b><span class="hp"><u></u></span><em></em><small></small></li>' for n in end), 'PLAY': play, 'JUMPS': ''.join(f'<a href="#round-{r}">Round {r}</a>' for r in rounds if r), 'DATA': json.dumps(data, separators=(',', ':')).replace('</', '<\\/')}.items(): page = page.replace(f'[[{k}]]', v)
if notes.get('rather'): page = page.replace('<th>What happened</th>', "<th>Who they'd rather have hit</th><th>What happened</th>")
if not past: page = re.sub(r"<th>If they'd gone for .*?</th>", '', page).replace('The bar is the chance to hit, and the paler part is what it would\'ve been without the Taunt. Average damage is the Health each choice takes off', 'The bar is the chance to hit. Average damage is the Health each attack takes off').replace('What the Taunt did to each attack', 'Every attack by a Taunted enemy')  # nobody ignored a Taunt, so there's nothing to compare
assert not re.findall(r'\[\[[A-Z]+\]\]', page)
open(OUT, 'w').write(page)
