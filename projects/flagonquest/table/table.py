#!/usr/bin/env python3
"""A FlagonQuest table: decks, hands, a map, chips and a log that everybody shares.

    table.py <table folder> <who> "action" ["action" ...]

<who> is GM or a player. The folder comes from new_table.py. There's no server: everything's in
state.json, so a table survives restarts, and any number of agents can sit at it.

It does what the things on a real table do (shuffle, count, keep chips) and leaves the rules to
the people. It never says "you forgot your Good Luck". It writes that in audit.jsonl for the host.
"""
import fcntl, json, os, random, re, sys, time, heapq

HERE = os.path.dirname(os.path.abspath(__file__))
SUITS = {'S': 'spades', 'H': 'hearts', 'D': 'diamonds', 'C': 'clubs'}
RANKS = {1: 'A', 11: 'J', 12: 'Q', 13: 'K'}
EFFECTS = ['bleeding', 'crippled', 'frightened', 'harried', 'hasted', 'necrotic', 'protected', 'slowed', 'taunted', 'vulnerable', 'grappled'] \
    + [f'{e} {w}' for e in ('fire', 'frost', 'brilliant', 'shadow') for w in ('ward', 'weakness')]
HELP = """look (the whole table) | sheet <name> | rules <heading or words> | hand <name>
talk <what you say out loud> | ask <GM or player> <question> | say <a remark for the people who made this, private> | wait
move <name> <x,y>   one move action, 1 AP. "move <name> <x,y> free" if it costs nothing, "place <name> <x,y>" for a Push or Shift
spend <name> <AP> <on what>   for anything that isn't a move. On a flip you can write "ap 2" instead
flip <name> <bonus> vs <target> <defense> suit <suit> [ap N] [good N] [bad N] [gamble N] [because <where the Luck comes from>]   (the table doesn't add Luck for you, so count Harried and the rest yourself)   or "vs <number>" for a plain check
    Weapons are against Parry or Dodge, and the defender picks. Grenades and some Spells are Dodge only: write "dodge only"
play <name> <card> [over <card>]   play a card from hand on the flip that just happened
hit: <action> / miss: <action>   only happens if the last flip hit or missed
damage <target> <amount> <type>   e.g. "damage Brute 6+es physical". es is your Extra Successes. Resist comes off by itself
give <target> <effect> <stacks> from <name> | take <target> <effect> <stacks or all>   stacks can count suits: "3+clubs". "give Wren grappled 1 from Fang" (and Fang from Wren) keeps track of a hold
heal <name> <amount> <shallow or deep>
lend <name> <Technique> <times>   lets friends spend your AP on it, for something you'd do on their turn. "lend <name> <Technique> 0" stops
hold <name> <the attack> when <what sets it off>   only if tonight's rules have it, for the AP they say. "spring <name>" when it's set off, by whoever did that, then "wait". The holder flips it with "ap 2", or "pass <name>". "unsprung <name> <why>" if it isn't set off
mark <x,y> to <x,y> <what>   draws something new on the map as %, like "mark 10,1 to 10,7 shadow wall". "unmark <what>" when it's gone
wall <caster> <ice or fire> <x,y> to <x,y> [and <x,y> to <x,y>]   casts Wall of Ice or Wall of Fire there, 2 AP. The table burns people, and keeps count of the ice
hack <name> <x,y> <damage> <type>   attacks one space of an ice wall, 2 AP. No flip: it can't dodge
use <name> <Technique or item>   says you've used it up | style <name> <Style or none>
draw <name> <N> | discard <name> <card> [card...] | sift <name> <N> [pool], then keep <name> <cards to put back>
defend <name> <parry or dodge>   what they'll use when attacked, till you change it
board   what's written up, if there's a blackboard | chalk <name>: <the whole new sentence>   adds marks to it. You can't rub anything out
order <name> <up or down> <N> | end <name>   end finishes their turn: effects tick down and AP refills to 4"""
GM_HELP = """start   everybody flips Reflex and round 1 begins. "start warned" gives the party Good Luck on it
finish <how it ended>   the fight's over. In an adventure, use it again when the whole evening is
In an adventure: page <heading> (your notes; "page" lists them) | scene <what they see> | track <name> <+1 or a number>, like "track Pressure +1"
fight <name> (puts that fight on the table, then "start") | write <name>: <SENTENCE> (puts it on the blackboard, and "write <name>:" with nothing after it wipes it) | out <enemy> <how>, for one who leaves a fight without being hurt | clear <x,y> (takes something off the map, like a pot that's been moved) | breather (ten quiet minutes: effects wear off, Techniques come back) | rest (a full night)"""


# What one more stroke of chalk can turn a letter into.
STROKES = {'C': 'GOQ', 'F': 'EPR', 'I': 'BDEFHKLMNPRTJ', 'L': 'EBUD', 'N': 'MW', 'O': 'Q', 'P': 'RB', 'R': 'B', 'V': 'NWY', 'U': 'O', 'J': 'U', 'E': 'B', '.': ':!,', ',': ';'}


def marks(old, new):
    """The fewest marks that turn one sentence into the other, or None if something would have to go. Spaces are free."""
    a, b = (re.sub(r'\s', '', x.upper().replace('\u2019', "'")) for x in (old, new))
    row = list(range(len(b) + 1))
    for x in a:
        nxt = [None]
        for j, y in enumerate(b):
            ways = [nxt[j] + 1] if nxt[j] is not None else []
            if row[j] is not None and (x == y or y in STROKES.get(x, '')): ways.append(row[j] + (x != y))
            nxt.append(min(ways) if ways else None)
        row = nxt
    return row[-1]


class Oops(Exception): pass


def name_of(c): return f"{RANKS.get(c[0], c[0])}{c[1]}"
def parse_card(t):
    m = re.fullmatch(r'(10|[1-9]|[AJQK])([SHDC])', t.upper())
    if not m: raise Oops(f'"{t}" isn\'t a card. Write them like 10S or QH.')
    return [{'A': 1, 'J': 11, 'Q': 12, 'K': 13}.get(m[1]) or int(m[1]), m[2]]


class Table:
    def __init__(self, folder, who):
        self.dir, self.who = folder, who
        self.s = json.load(open(f'{folder}/state.json'))
        self.c = self.s['creatures']; self.out = []
        if who not in self.s['calls']: raise SystemExit(f"Nobody called {who} is at this table. There's {', '.join(self.s['calls'])}.")

    # ---- small things
    # Everybody's last flip stays on the table till they flip again, so two people flipping at once don't get in each other's way.
    def mine(self): return self.s.setdefault('flips', {}).get(self.s.setdefault('last', {}).get(self.who))
    def save(self):
        json.dump(self.s, open(f'{self.dir}/state.tmp', 'w')); os.replace(f'{self.dir}/state.tmp', f'{self.dir}/state.json')

    def log(self, text, only=None, ping=None):
        self.s['log'].append({'who': self.who, 'text': text, 'only': only, 'ping': ping, 'at': time.strftime('%H:%M:%S')})

    def audit(self, **k): open(f'{self.dir}/audit.jsonl', 'a').write(json.dumps({'round': self.s['round'], 'who': self.who, **k}) + '\n')

    def find(self, text, own=False):
        """The creature a phrase starts with, and the rest of the phrase."""
        for n in sorted(self.c, key=len, reverse=True):
            if re.match(re.escape(n) + r'\b', text, re.I):
                if own and self.who != 'GM' and self.c[n]['owner'] != self.who: raise Oops(f"{n} isn't yours.")
                return n, text[len(n):].strip()
        raise Oops(f'Who? "{text}" doesn\'t start with anybody here: {", ".join(self.c)}.')

    def deck(self, n): return self.s['gm'] if self.c[n]['side'] == 'foe' else self.c[n]

    def top(self, n):
        d = self.deck(n)
        if not d['deck']:
            if not d['discard']: raise Oops('No cards left anywhere.')
            d['deck'], d['discard'] = d['discard'], []; random.shuffle(d['deck'])
        return d['deck'].pop()

    def amount(self, text):
        """'6+es', '3+clubs', '4': es and suits come from the last flip."""
        f = self.mine() or {}; total = 0
        for part in text.lower().replace(' ', '').split('+'):
            if part.isdigit(): total += int(part)
            elif part == 'es': total += f.get('es', 0)
            elif part in SUITS.values(): total += [SUITS[x] for x in f.get('pool', [])].count(part)
            else: raise Oops(f'I can\'t count "{part}".')
        return total

    def dist(self, a, b): (x, y), (u, v) = self.c[a]['pos'], self.c[b]['pos']; return max(abs(x - u), abs(y - v))

    def chips(self, n): return ', '.join(f"{k.title()} {v['n']}" + (f" (by {v['by']})" if k in ('taunted', 'frightened', 'grappled') else '') for k, v in self.c[n]['fx'].items())

    # ---- what a chair can see
    # With new_table.py --cues, the GM sees the party the way an enemy would: who's hurt, not how much Health they've got.
    def veiled(self): return self.who == 'GM' and self.s.get('cues')
    def veil(self, text):
        if not self.veiled(): return text
        for n in (n for n, c in self.c.items() if c['side'] == 'pc'):
            text = re.sub(rf'\b{n}\b[^\n]*', lambda m: self.vague(m[0]), text)
        return re.sub(r'Protected( \d+( \(now \d+\))?| \(now \d+\)| down to \d+)', 'Protected', text)
    @staticmethod
    def vague(t):
        t = re.sub(r': Shallow \d+, Deep \d+(, EXHAUSTED)?', lambda m: ', and is Exhausted' if m[1] else '', t)
        t = re.sub(r'loses (\d+) Health', lambda m: 'loses some Health' if m[1] != '0' else 'loses no Health', t)
        return re.sub(r'\d+ stopped by', 'some stopped by', re.sub(r' \(Resist \d+\)', '', t))
    def state_of(self, n):
        c = self.c[n]
        if c['side'] == 'pc' and self.veiled():
            w = (c['shallow'] + c['deep']) / sum(c['max']); h = 'DOWNED' if c['down'] else ('unhurt' if w == 1 else 'hurt' if w > .5 else 'badly hurt') + (', EXHAUSTED' if c['shallow'] <= 0 else '')
            return self.veil(f"{h}, defends with {c['defend']}" + (f"; {self.chips(n)}" if c['fx'] else ''))
        if c['side'] == 'pc':
            h = f"Shallow {c['shallow']}/{c['max'][0]}, Deep {c['deep']}/{c['max'][1]}" + (' DOWNED' if c['down'] else ' EXHAUSTED' if c['shallow'] <= 0 else '')
            return f"{h}, {c['ap']} AP, {len(c['hand'])} cards in hand, defends with {c['defend']}" + (f", in {c['style']}" if c.get('style') else '') + (f"; {self.chips(n)}" if c['fx'] else '')
        w = c['health'] / c['max']
        h = 'DOWN' if c['down'] else f"Health {c['health']}/{c['max']}, {c['ap']} AP" if self.who == 'GM' else 'unhurt' if w == 1 else 'hurt' if w > .5 else 'badly hurt'
        return h + (f"; {self.chips(n)}" if c['fx'] else '')

    # ---- the brief
    # With new_table.py --brief, everybody gets a short page on their turn in place of the whole log: who the enemies are,
    # how hurt they are, the map, what's happened since, and the notes that still count. A new player could sit down with it.
    def tally(self, foe): return self.s.setdefault('tally', {}).setdefault(foe, {'worst': 0, 'did': '', 'downed': []})
    def drama(self, n, k, gone):
        """Remember the worst thing each enemy has done, for the brief."""
        f = self.mine()
        if getattr(self, 'quiet', False) or not f or f['target'] != n or self.c[f['by']]['side'] != 'foe' or self.c[n]['side'] != 'pc': return
        d = self.tally(f['by'])
        if k > d['worst']: d.update(worst=k, did=f'hit {n} for {k} Health')
        if gone and n not in d['downed']: d['downed'].append(n)
    def note(self, text):
        """What somebody's said out loud. It stays up till their own next turn, and a new one replaces it."""
        c = self.now() if self.who == 'GM' else next((n for n, c in self.c.items() if c['owner'] == self.who), None)
        self.s.setdefault('notes', {})[self.who] = {'text': text[:240], 'till': c, 'round': self.s['round']}
    def wipe(self):
        """Take down the notes of whoever's turn it is now. A note from somebody who's Down goes after a full round."""
        for w, x in list(self.s.get('notes', {}).items()):
            if x['till'] == self.now() or (self.s['round'] > x['round'] + 1): del self.s['notes'][w]
    def since(self):
        """What's happened since you last looked, one short line for each creature that did something."""
        out, cur = [], None
        def add(who, what):
            nonlocal cur
            if not out or cur != who: out.append([who, []]); cur = who
            out[-1][1].append(what)
        for l in self.s['log'][self.s['heard'][self.who]:]:
            t = l['text']
            if l['who'] == self.who or t[0] in '"(' or l['only']: continue
            if m := re.match(r'(.+?) flips .*?(?: against (.+?))?: -?\d+[+-]\d+ = -?\d+, (\w+)', t): add(m[1], f"{m[3]} {m[2]}" if m[2] else m[3])
            elif m := re.match(r"(.+?) plays \w+.* on (.+?)'s flip: .*?= -?\d+, (\w+)", t): add(m[2], f'{m[3]} after a card')
            elif m := re.match(r'(.+?) attacks (.+?): .*, (hits|misses)\.$', t): add(cur or m[2], f'{m[1][0].lower() + m[1][1:]} {m[3]} {m[2]}')
            elif m := re.match(r'(.+?) (casts Wall of \w+|hacks at the ice at \S+)', t): add(m[1], m[2] + (', and breaks it' if 'is gone' in t else ''))
            elif m := re.match(r'(.+?) moves .* (through the fire)', t): add(m[1], 'goes ' + m[2])
            elif m := re.match(r'(.+?) takes \d+ \w+ damage, loses (\d+) Health', t): add(cur, f"{m[1]} loses {m[2]} Health{' and IS DOWN' if 'IS DOWN' in t else ''}")
            elif m := re.match(r'(.+?) gets (\w+(?: \w+)?) \d+', t): add(cur, f'{m[1]} {m[2]}')
            elif m := re.match(r'(.+?) heals ', t): add(cur, f'{m[1]} heals' if self.veiled() else t.split(':')[0])
            elif m := re.match(r'(.+?) (uses|enters|leaves) ', t): add(m[1], t[len(m[1]) + 1:])
            elif (m := re.match(r'(.+?) spends \d+ AP on (.+?) \(', t)) and self.c.get(m[1], {}).get('owner') != l['who']: add(cur, f"with {m[1]}'s {re.sub(' for .*', '', m[2])}")  # somebody used what a friend lent
            elif m := re.match(r"(.+?) holds an attack |(.+?)'s held attack is set off", t): add(m[1] or cur, 'holds an attack' if m[1] else f"{m[2]}'s held attack goes off")
            elif 'IS DOWN' in t: add(cur, re.split(r"'s turn ends", t)[0] + ' IS DOWN')
            elif re.match(r'.+ on the map at |.+ is off the map', t): add(cur, t)
        return [f"  {w + ': ' if w else ''}{'; '.join(x)}" for w, x in out]
    def about(self, n):
        """The first sentence of an enemy's page, which is what anybody can see. The rest is the GM's."""
        try: t = open(f'{self.dir}/sheets/{n}.md').read().split('\n')[1]
        except (OSError, IndexError): return ''
        return re.split(r'(?<=[.!?])\s', t)[0]
    def draw(self, rows):
        for x, y in self.s.get('fire', []): rows[y][x] = 'f'
        for k in self.s.get('ice', {}): x, y = map(int, k.split(',')); rows[y][x] = 'i'
    def walled(self): return (' f Wall of Fire: it attacks whoever goes into a space of it or ends their turn in one.' if self.s.get('fire') else '') + (' i Wall of Ice: solid, nobody can pass, see or attack through it.' + ''.join(f' {k} has {v} Health left.' for k, v in self.s['ice'].items() if v < 4) if self.s.get('ice') else '')
    def brief(self):
        g = self.s['map']; rows = [list(r) for r in g['rows']]
        for x, y in (p for ps in self.s.get('marks', {}).values() for p in ps):
            if rows[y][x] in '.l': rows[y][x] = '%'
        self.draw(rows)
        for c in self.c.values():
            if not c['down']: rows[c['pos'][1]][c['pos'][0]] = c['mark']
        mine = [n for n, c in self.c.items() if c['owner'] == self.who and not c['down']]; now = self.now()
        near = [now] if now in mine else mine if self.who != 'GM' else []
        o = [f"== Round {self.s['round']}{f', {now} to go' if now else ''} == {g['key']}" + ''.join(f' % {w}.' for w in self.s.get('marks', {})) + self.walled(), '    ' + ''.join(str(x % 10) for x in range(len(rows[0])))]
        o += [f'{y:>3} ' + ''.join(r) for y, r in enumerate(rows)]
        for side, title in (('foe', 'ENEMIES'), ('pc', 'THE PARTY')):
            o.append(title); down = []
            for n in (self.s['order'] or self.c):
                c = self.c[n]
                if c['side'] != side: continue
                if c['down']: down.append(n); continue
                far = ', ' + ', '.join(f'{self.dist(m, n)} m from {m}' for m in near if m != n) if [m for m in near if m != n] else ''
                t = f"  [{c['mark']}] {n} at {c['pos'][0]},{c['pos'][1]}{far}: {self.state_of(n)}"
                if h := c.get('held'): t += f". HOLDING AN ATTACK: {h['what']}, when {h['when']}" if c['owner'] == self.who or side == 'pc' else '. HOLDING AN ATTACK, waiting for something'
                if (c.get('lent') or {}).get('n'): t += f". {c['lent']['what']} lent, {c['lent']['n']} left"
                if side == 'pc' and self.who == 'GM' and c.get('looks'): t += f". {c['looks']}"
                if side == 'foe':
                    d = self.s.get('tally', {}).get(n, {}); lost = c['max'] - c['health']; w = self.about(n)
                    if lost and self.who != 'GM': t += f' (lost {lost} Health so far)'
                    t += f". {w}" if w else ''
                    if self.who == 'GM': pass
                    elif d.get('downed'): t += f" WATCH OUT: has put {' and '.join(d['downed'])} Down."
                    elif d.get('worst', 0) >= 4: t += ' WATCH OUT: ' + d['did'] + '.'
                o.append(t)
            if down: o.append('  Down: ' + ', '.join(f"{n} at {self.c[n]['pos'][0]},{self.c[n]['pos'][1]}" for n in down))
        if x := self.since(): o += ['SINCE YOU LAST LOOKED', *(self.veil(y) for y in x)]
        if x := [f'  {w}: "{v["text"]}"' for w, v in self.s.get('notes', {}).items() if w != self.who]: o += ['NOTES', *x]
        if x := [f"  {l['who']} asks you: {l['text'].partition(') ')[2]}" for l in self.s['log'][self.s['heard'][self.who]:] if l['text'].startswith(f'(to {self.who})')]: o += x
        for n in mine:
            c = self.c[n]
            if (c.get('held') or {}).get('sprung') == 'now': o.append(f"NOW: {self.now()} has set off {n}'s held attack ({c['held']['what']}). {n} goes first. Flip it with ap 2, do its damage, and wait. Or: pass {n}")
            if c['side'] == 'pc': o.append(f"{n}'s hand: {' '.join(name_of(x) for x in c['hand']) or 'empty'}" + (f". Used so far: {', '.join(f'{u} x{c["used"].count(u)}' if c['used'].count(u) > 1 else u for u in dict.fromkeys(c['used']))}" if c['used'] else ''))
        self.s['heard'][self.who] = len(self.s['log'])
        return '\n'.join(o)

    def board(self):
        if self.s.get('brief') and self.s.get('map'):
            try: return self.brief()
            except Exception as e: self.audit(kind='brief broke', error=repr(e))  # the whole table is better than nothing
        if not self.s.get('map'):
            o = [f"== {self.s.get('scene') or 'Between scenes'} =="] + ([', '.join(f'{k} {v}' for k, v in self.s['track'].items())] if self.s.get('track') else [])
            for n, c in self.c.items():
                o.append(f'  {n}: {self.state_of(n)}')
                if c['owner'] == self.who: o.append(f"  {n}'s hand: {' '.join(name_of(x) for x in c['hand']) or 'empty'}" + (f". Used so far: {', '.join(c['used'])}" if c['used'] else ''))
            return '\n'.join(o)
        g = self.s['map']; rows = [list(r) for r in g['rows']]
        for x, y in (p for ps in self.s.get('marks', {}).values() for p in ps):
            if rows[y][x] in '.l': rows[y][x] = '%'
        self.draw(rows)
        for n, c in self.c.items():
            if not c['down']: rows[c['pos'][1]][c['pos'][0]] = c['mark']
        o = [f"== Round {self.s['round']} == {g['name']}. " + g['key'] + ''.join(f' % {w}.' for w in self.s.get('marks', {})) + self.walled(), '    ' + ''.join(str(x % 10) for x in range(len(rows[0])))]
        o += [f'{y:>3} ' + ''.join(r) for y, r in enumerate(rows)]
        mine = [n for n, c in self.c.items() if (c['owner'] == self.who) and not c['down']]
        for n in (self.s['order'] or self.c):
            c = self.c[n]; far = ''
            if not c['down'] and mine and self.who != 'GM' and c['side'] == 'foe': far = ' | ' + ', '.join(f"{self.dist(m, n)} m from {m}" for m in mine)
            if self.who == 'GM' and c['side'] == 'foe' and not c['down']: far = ' | ' + ', '.join(f"{p} {self.dist(n, p)} m" for p, q in self.c.items() if q['side'] == 'pc' and not q['down'])
            o.append(f"{'>>' if n == self.now() else '  '} [{c['mark']}] {n} at {c['pos'][0]},{c['pos'][1]}: {self.state_of(n)}{far}")
        for n in mine:
            if self.c[n]['side'] == 'pc': o.append(f"{n}'s hand: {' '.join(name_of(x) for x in self.c[n]['hand']) or 'empty'}" + (f". Used so far: {', '.join(f'{u} x{self.c[n]["used"].count(u)}' if self.c[n]['used'].count(u) > 1 else u for u in dict.fromkeys(self.c[n]['used']))}" if self.c[n]['used'] else ''))
        return '\n'.join(o)

    def now(self): return self.s['order'][self.s['turn']] if self.s['order'] and not self.s['over'] else None

    def needed(self):
        n = self.now(); new = self.s['log'][self.s['heard'][self.who]:]
        if (up := [c for c in self.c.values() if (c.get('held') or {}).get('sprung')]) and not self.s['over']: return any(c['owner'] == self.who and c['held']['sprung'] == 'now' for c in up)
        if self.s.get('planning') and not n and not self.s['over']:  # everybody says a plan, hears the others', and says it again
            said = self.s.get('plans', {}); least = min(said.get(w, 0) for w in self.s['calls'] if w != 'GM')
            return least >= 2 if self.who == 'GM' else least >= 1 and said.get(self.who, 0) < 2 or any(self.who in (l['ping'] or []) for l in new)
        if self.s.get('brief') and not n and not self.s['over'] and self.who == 'GM': return all(w in self.s.get('notes', {}) for w in self.s['calls'] if w != 'GM')
        if not n and self.s.get('adventure') and any(l['text'].startswith('"') and l['who'] != self.who and (self.who == 'GM' or l['who'] == 'GM') for l in new): return True
        if self.s.get('brief') and n and self.who == 'GM' and not self.s.get('adventure') and any(all(c['down'] for c in self.c.values() if c['side'] == x) for x in ('foe', 'pc')): return True  # one side's all Down, so it's time to finish
        return self.s['over'] or (n and self.c[n]['owner'] == self.who) or any(self.who in (l['ping'] or []) for l in self.s['log'][self.s['heard'][self.who]:])

    def news(self):
        if self.s.get('brief') and not self.s['over']: return ''  # the brief says it shorter
        new = [l for l in self.s['log'][self.s['heard'][self.who]:] if l['who'] != self.who and (not l['only'] or self.who in l['only'])]
        self.s['heard'][self.who] = len(self.s['log'])
        return '\n'.join(f"{l['who']}: {l['text']}" for l in new)

    # ---- actions
    def do(self, line):
        verb, _, arg = line.strip().partition(' '); verb = verb.lower(); arg = arg.strip()
        if verb in ('hit:', 'miss:'):
            f = self.mine()
            if not f: raise Oops('There\'s no flip for that to follow.')
            return self.do(arg) if f['hit'] == (verb == 'hit:') else None
        fn = getattr(self, 'do_' + verb, None)
        if not fn: raise Oops(f'I don\'t know "{verb}".\n{HELP}' + ('\n' + GM_HELP if self.who == 'GM' else ''))
        return fn(arg)

    def tell(self, text, **k): self.log(text, **k); return text

    def do_help(self, a): return HELP + ('\n' + GM_HELP if self.who == 'GM' else '')
    def do_look(self, a): return self.board()
    def do_talk(self, a):
        if self.s.get('planning') and not self.s['order']: self.s.setdefault('plans', {})[self.who] = self.s.get('plans', {}).get(self.who, 0) + 1
        if self.s.get('brief'): self.note(a); self.log(f'"{a}"'); return '(said. It stays up till your next turn)'
        return self.tell(f'"{a}"', ping=[r for r in self.s['calls'] if re.search(rf'\b{r}\b', a, re.I) and r != self.who]) and '(said)'
    def do_ask(self, a):
        to, _, q = a.partition(' '); to = next((r for r in self.s['calls'] if r.lower() == to.lower().strip(',:')), None)
        if not to: to = next((c['owner'] for n, c in self.c.items() if c['side'] == 'pc' and n.lower() == a.partition(' ')[0].lower().strip(',:')), None)  # "ask Aldric" goes to whoever plays Aldric
        if not to: raise Oops(f"Ask who? {', '.join(self.s['calls'])}")
        self.log(f'(to {to}) "{q}"', ping=[to]); return '(asked)'
    def do_say(self, a): open(f'{self.dir}/remarks.md', 'a').write(f"- **{self.who}**, call {self.s['calls'][self.who]}, round {self.s['round']}: {a}\n"); self.think(a); return '(noted)'
    def think(self, a):
        """The same remark with its place in the log, so a replay can put it on the right turn."""
        open(f'{self.dir}/thoughts.jsonl', 'a').write(json.dumps({'at': len(self.s['log']), 'round': self.s['round'], 'turn': self.now(), 'who': self.who, 'text': a}) + '\n')
    def do_mark(self, a):
        m = re.fullmatch(r'(\d+)\s*,\s*(\d+)(?:\s+to\s+(\d+)\s*,\s*(\d+))?\s+(.+)', a); rows = (self.s.get('map') or {}).get('rows')
        if not m or not rows: raise Oops('Like this, with a map on the table: mark 10,1 to 10,7 shadow wall')
        x, y = int(m[1]), int(m[2]); u, v = int(m[3] or x), int(m[4] or y)
        if max(y, v) >= len(rows) or max(x, u) >= len(rows[0]): raise Oops("That's off the map.")
        spots = [[i, j] for j in range(min(y, v), max(y, v) + 1) for i in range(min(x, u), max(x, u) + 1)]
        self.s.setdefault('marks', {}).setdefault(m[5], []).extend(spots); return self.tell(f"{m[5]} on the map at {x},{y}" + (f' to {u},{v}' if m[3] else ''))
    # Wall of Ice and Wall of Fire. s['ice'] is Health by space, s['fire'] is a list of spaces, and s['walls'] who cast each and how strong it is.
    def cells(self, text):
        out = []
        for part in re.split(r'\s+and\s+|;', text):
            m = re.fullmatch(r'\s*(\d+)\s*,\s*(\d+)(?:\s+to\s+(\d+)\s*,\s*(\d+))?\s*', part)
            if not m: raise Oops('Say where, like "wall Beornhard ice 12,2 to 12,4".')
            x, y = int(m[1]), int(m[2]); u, v = int(m[3] or x), int(m[4] or y)
            out += [[i, j] for j in range(min(y, v), max(y, v) + 1) for i in range(min(x, u), max(x, u) + 1) if [i, j] not in out]
        return out
    def do_wall(self, a):
        n, r = self.find(a, own=True); kind, _, r = r.partition(' '); kind = kind.lower(); c = self.c[n]; can = c.get('walls') or {}
        if kind not in can: raise Oops(f"{n} doesn't know a Wall of {kind.title() or 'anything'}.")
        name = f'Wall of {kind.title()}'
        if name in c['used']: raise Oops(f"{n} has already used {name} this fight.")
        rows = self.s['map']['rows']; spots = self.cells(r); most = can['spaces']; ice = self.s.setdefault('ice', {}); fire = self.s.setdefault('fire', [])
        for x, y in spots:
            if not (0 <= y < len(rows) and 0 <= x < len(rows[0])) or rows[y][x] in '#~XEP': raise Oops(f"There's no room for it at {x},{y}.")
            if [x, y] in fire or f'{x},{y}' in ice: raise Oops(f"There's already a wall at {x},{y}.")
            if max(abs(x - c['pos'][0]), abs(y - c['pos'][1])) > most: raise Oops(f"{x},{y} is more than {most} meters from {n}.")
        if len(spots) > most: raise Oops(f"That's {len(spots)} spaces, and {n} can do {most}.")
        seen, todo = [spots[0]], [spots[0]]
        while todo:
            x, y = todo.pop()
            for q in spots:
                if q not in seen and max(abs(q[0] - x), abs(q[1] - y)) == 1: seen.append(q); todo.append(q)
        if len(seen) < len(spots): raise Oops('All its spaces have to connect.')
        inside = [m for m, k in self.c.items() if not k['down'] and k['pos'] in spots]
        self.pay(n, 2); c['used'].append(name); self.s.setdefault('walls', {})[kind] = {'by': n, 'mind': can['mind']}
        t = f"{n} casts {name} on {' '.join(f'{x},{y}' for x, y in spots)} (2 AP, {c['ap']} left)"
        if kind == 'ice':
            ice.update({f'{x},{y}': 4 for x, y in spots})
            if inside: t += f". {' and '.join(inside)} can't stay there: {n} picks the side, and \"place <name> <x,y>\" puts them in the nearest empty space on it"
            return self.tell(t)
        fire += spots; self.tell(t); return '\n'.join([t] + [self.burn(m) for m in inside])
    def hazard(self, n, what, acc, dfn, dmg, kind, deck):
        """Something on the map attacks somebody. Nobody's flip, so the table does it."""
        luck = int(dfn == 'vital' and 'vulnerable' in self.c[n]['fx']) + (dfn in ('dodge', 'parry')) * self.c[n]['fx'].get('harried', {}).get('n', 0) + int(self.c[n]['side'] == 'pc' and self.c[n]['shallow'] <= 0)
        cards = [self.top(deck) for _ in range(1 + luck)]; self.deck(deck)['discard'] += cards; best = max(c[0] for c in cards); hit = best + acc >= self.c[n][dfn]
        self.audit(kind='hazard', what=what, target=n, defense=dfn, accuracy=acc, luck=luck, hit=hit, at=len(self.s['log']), protected=self.c[n]['fx'].get('protected', {}).get('n', 0))
        t = self.tell(f"{what} attacks {n}: {' '.join(map(name_of, cards))}, {best}+{acc} = {best + acc} against {dfn.title()}, {'hits' if hit else 'misses'}.")
        if dfn == 'dodge' and not self.c[n].get('omniguard'): self.chip(n, 'harried', 1, n)
        if not hit: return t
        lost = max(0, dmg - self.c[n]['resist'][kind] - (2 if f'{kind} ward' in self.c[n]['fx'] else 0) + (2 if f'{kind} weakness' in self.c[n]['fx'] else 0)); self.quiet = True
        t2 = self.tell(f"{n} takes {dmg} {kind} damage, " + self.lose(n, lost) + (f" (Resist {self.c[n]['resist'][kind]})" if self.c[n]['side'] == 'pc' or self.who == 'GM' else '')); self.quiet = False
        return t + ' ' + t2
    def burn(self, n): w = self.s['walls']['fire']; return self.hazard(n, 'The Wall of Fire', 7, 'vital', 3 + w['mind'], 'fire', w['by'])
    def do_hack(self, a):
        n, r = self.find(a, own=True); m = re.fullmatch(r'(\d+)\s*,\s*(\d+)\s+(\d+)\s+(\w+)', r); ice = self.s.get('ice', {})
        if not m: raise Oops('Like this: hack Tobble 12,3 9 physical')
        k = f'{m[1]},{m[2]}'; w = self.s.get('walls', {}).get('ice')
        if k not in ice: raise Oops(f"There's no ice at {k}. It's at {' '.join(ice) or 'nowhere'}.")
        self.pay(n, 2); left = max(0, int(m[3]) - (0 if m[4].lower() == 'fire' else w['mind'])); ice[k] -= left; gone = ice[k] <= 0
        if gone: del ice[k]
        self.audit(kind='hack', by=n, at=len(self.s['log']), space=k, gone=gone)
        return self.tell(f"{n} hacks at the ice at {k} (2 AP, {self.c[n]['ap']} left): {left} gets through, " + ("and that space is gone" if gone else f"{ice[k]} Health left"))
    def iced(self, a, b):
        """Whether solid ice stands right between two spaces."""
        (x, y), (u, v) = a, b; ice = self.s.get('ice', {}); k = 40 * max(abs(x - u), abs(y - v), 1)
        for i in range(k + 1):
            p, q = x + (u - x) * i / k, y + (v - y) * i / k
            if abs(p - round(p)) < .45 and abs(q - round(q)) < .45 and f'{round(p)},{round(q)}' in ice: return f'{round(p)},{round(q)}'
        rows = self.s['map']['rows']  # stone blocks everything as well, on maps that say so
        if self.s['map'].get('solid'):
            for i in range(k + 1):
                p, q = x + (u - x) * i / k, y + (v - y) * i / k
                if abs(p - round(p)) < .45 and abs(q - round(q)) < .45 and rows[round(q)][round(p)] == '#': return f'{round(p)},{round(q)}'

    # Holding an attack, a rule being tried out: 2 AP to set it, and its normal cost when it goes off. s['hold'] is that price, and there's no holding without it.
    def do_hold(self, a):
        n, r = self.find(a, own=True); what, _, when = r.partition(' when '); c = self.c[n]
        if not self.s.get('hold'): raise Oops("There's no holding attacks tonight.")
        if n != self.now(): raise Oops('You set it on your own turn.')
        if not when: raise Oops('Say the attack and what sets it off, like "hold Sable a plain arrow at Hatch when Hatch comes out from behind the cart".')
        if c.get('held'): raise Oops(f'{n} is already holding one.')
        self.pay(n, self.s['hold']); c['held'] = {'what': what.strip(), 'when': when.strip(), 'sprung': None}; self.audit(kind='hold', by=n, at=len(self.s['log']), what=what, when=when)
        return self.tell(f"{n} holds an attack ({self.s['hold']} AP, {c['ap']} left): {what.strip()}, when {when.strip()}")
    def holding(self, n):
        """Whoever's holding an attack on the other side from n, and hasn't been told yet whether n sets it off this turn."""
        return [m for m, c in self.c.items() if c.get('held') and c['side'] != self.c[n]['side'] and not c['down'] and c['held'].get('asked') != [self.s['round'], n]]
    def held_up(self, n):
        for m in self.holding(n) if n == self.now() else []:
            h = self.c[m]['held']; raise Oops(f"{m} is holding an attack: {h['what']}, when {h['when']}. Nothing's been flipped, spent or ended. If {n} has set that off, or is about to, \"spring {m}\" and \"wait\", then carry on after. If not, \"unsprung {m} <why>\" and carry on.")
    def do_spring(self, a):
        n, r = self.find(a); h = self.c[n].get('held')
        if not h: raise Oops(f"{n} isn't holding an attack.")
        h.update(sprung='now', asked=[self.s['round'], self.now()]); self.audit(kind='spring', by=n, at=len(self.s['log']), turn=self.now())
        return self.tell(f"{n}'s held attack is set off by {self.now()}: {h['what']}, when {h['when']}", ping=[self.c[n]['owner']])
    def do_unsprung(self, a):
        n, r = self.find(a); h = self.c[n].get('held')
        if not h: raise Oops(f"{n} isn't holding an attack.")
        h['asked'] = [self.s['round'], self.now()]; self.audit(kind='unsprung', by=n, at=len(self.s['log']), turn=self.now(), why=r); return '(noted, carry on)'
    def do_pass(self, a):
        n, r = self.find(a, own=True); h = self.c[n].get('held')
        if not h or not h['sprung']: raise Oops(f'Nothing has set off a held attack of {n}\'s.')
        h['sprung'] = None; self.audit(kind='pass', by=n, at=len(self.s['log']), why=r); return self.tell(f'{n} lets it go by, and is still holding')
    def let_go(self):
        """Once the holder has flipped it and waits, the turn it interrupted goes on."""
        for n, c in self.c.items():
            if c['owner'] == self.who and (c.get('held') or {}).get('sprung') == 'flipped': c['held'] = None
    def do_unmark(self, a):
        if not self.s.get('marks', {}).pop(a, None): raise Oops(f"There's no \"{a}\" marked. There's: {', '.join(self.s.get('marks', {})) or 'nothing'}.")
        return self.tell(f'{a} is off the map')
    def do_hand(self, a):
        n, _ = self.find(a, own=True); return f"{n}: {' '.join(name_of(x) for x in self.c[n]['hand']) or 'no cards'}"
    def do_sheet(self, a):
        n, _ = self.find(a)
        if self.c[n]['side'] == 'foe' and self.who != 'GM': raise Oops("That's the GM's.")
        if self.c[n]['side'] == 'pc' and self.veiled(): raise Oops("That's the player's. Go by what an enemy could see, or ask them if you need a rule off it.")
        return open(f"{self.dir}/sheets/{n}.md").read()

    def do_rules(self, a):
        """Sections of the rulebook and glossary: by heading first, then anything that mentions it."""
        secs = []
        for f in ('rulings', 'rulebook', 'glossary'):
            cur = None
            for l in open(f'{self.dir}/rules/{f}.md'):
                m = re.match(r'(#+) (.*)', l)
                if m: cur = [len(m[1]), re.sub(r'[\[\]]|\{.*\}', '', m[2]).strip(), '', f]; secs.append(cur)
                elif cur: cur[2] += l
        q = a.lower().strip('[]')
        for i, x in enumerate(secs):
            if x[1].lower() == q or (len(q) > 3 and x[1].lower().startswith(q)):
                t = f'# {x[1]}\n{x[2].strip()}'
                for y in secs[i + 1:]:
                    if y[0] <= x[0] or y[3] != x[3]: break
                    t += f'\n\n## {y[1]}\n{y[2].strip()}'
                return t
        for f in ('techniques', 'items'):
            for t in json.load(open(f'{self.dir}/rules/{f}.json')) if os.path.exists(f'{self.dir}/rules/{f}.json') else ():
                if t['name'].lower() == q: return '\n'.join([f"# {t['name']}"] + [f'{k.title()}: {t[k]}' for k in ('tags', 'category', 'condition', 'action', 'cost', 'target', 'damage', 'range') if t.get(k)] + [t.get('effects') or ''])
        hits = [(x[1], p) for x in secs for p in x[2].split('\n') if q in p.lower()]
        return '\n'.join(f'[{h}] {p}' for h, p in hits[:6])[:3500] if hits else f'Nothing about "{a}" in the book.'

    def do_move(self, a):
        n, r = self.find(a, own=True); m = re.fullmatch(r'(\d+)\s*,\s*(\d+)(\s+free)?', r)
        if not m: raise Oops('Say where, like "move Wren 4,6".')
        if not m[3]: self.pay(n, 0 if self.c[n]['ap'] else 1)  # a move that can't happen doesn't cost anything
        speed = max(0, self.c[n]['speed'] - self.c[n]['fx'].get('slowed', {}).get('n', 0)); way = ''
        if self.s['map'].get('paths') and not m[3]:
            far, steam = self.walk(n, int(m[1]), int(m[2]), speed)
            if far > max(speed, 1): raise Oops(f"{n} can't get to {m[1]},{m[2]} in one move. " + ('There\'s no way through on foot.' if far > 900 else f"It's {far} meters the way you'd have to walk, and they can go {speed}. Stop part of the way."))
            if steam: way = ' through the steam'
            burnt = self.route[1] if self.route else []
        else: burnt = [[int(m[1]), int(m[2])]] if [int(m[1]), int(m[2])] in self.s.get('fire', []) else []
        d = self.put(n, int(m[1]), int(m[2]))
        if d > speed: self.audit(kind='too far', name=n, moved=d, speed=speed)
        if not m[3]: self.pay(n, 1)
        t = [self.tell(f"{n} moves {d} m to {m[1]},{m[2]}{way or (' through the fire' if burnt else '')}" + ('' if m[3] else f" (1 AP, {self.c[n]['ap']} left)"))]
        for spot in burnt:
            t.append(self.burn(n))
            if self.c[n]['down']:
                if spot != self.c[n]['pos']: self.c[n]['pos'] = list(spot); t.append(self.tell(f'{n} ends up at {spot[0]},{spot[1]}, in the fire'))
                break
        return '\n'.join(t)
    def walk(self, n, x, y, speed):
        """Meters on foot, round walls, drops and enemies, and whether it goes through a steam vent. Only where the map says paths."""
        rows = self.s['map']['rows']; side = self.c[n]['side']; shut = {tuple(c['pos']) for c in self.c.values() if not c['down'] and c['side'] != side} | {tuple(map(int, k.split(','))) for k in self.s.get('ice', {})}; best = {}
        fire = {tuple(p) for p in self.s.get('fire', [])}; self.route = None; ways = []
        for vents in (False, True):
            heap = [(0, 0, tuple(self.c[n]['pos']), ())]; seen = {}; far = 999  # fewest burns first among the ways that are short enough
            while heap:
                d, hot, (i, j), burnt = heapq.heappop(heap)
                if any(x <= hot for x in seen.get((i, j), [])): continue
                seen.setdefault((i, j), []).append(hot)
                if (i, j) == (x, y): far = min(far, d); ways.append((vents, hot, d, burnt))
                for u in (i - 1, i, i + 1):
                    for v in (j - 1, j, j + 1):
                        if not (0 <= v < len(rows) and 0 <= u < len(rows[0])) or (u, v) == (i, j) or (u, v) in shut or rows[v][u] in '#~XEP' or rows[v][u] == 'v' and not vents: continue
                        on = (u, v) in fire; heapq.heappush(heap, (d + (2 if rows[v][u] == ',' and side == 'pc' else 1), hot + on, (u, v), burnt + (((u, v),) if on else ())))
            best[vents] = far
        short = sorted(w for w in ways if w[2] <= max(speed, 1))
        if short: self.route = short[0][2], short[0][3]; return short[0][2], short[0][0]
        return min(best.values()), False
    def do_place(self, a):
        n, r = self.find(a); m = re.match(r'(\d+)\s*,\s*(\d+)', r)
        if not m: raise Oops('Say where, like "place Brute 4,6".')
        t = self.tell(f"{n} ends up at {m[1]},{m[2]}, {self.put(n, int(m[1]), int(m[2]))} m away")
        return t + ('\n' + self.burn(n) if self.c[n]['pos'] in self.s.get('fire', []) else '')
    def put(self, n, x, y):
        rows = self.s['map']['rows']
        if not (0 <= y < len(rows) and 0 <= x < len(rows[0])) or rows[y][x] in '#~XEP' or f'{x},{y}' in self.s.get('ice', {}): raise Oops(f'Nobody can stand at {x},{y}.')
        who = next((m for m, c in self.c.items() if c['pos'] == [x, y] and m != n and not c['down']), None)
        if who: raise Oops(f'{who} is standing there.')
        p = self.c[n]['pos']; self.c[n]['pos'] = [x, y]; return max(abs(p[0] - x), abs(p[1] - y))

    def pay(self, n, k):
        if self.c[n]['ap'] < k: raise Oops(f"{n} only has {self.c[n]['ap']} AP.")
        self.c[n]['ap'] -= k
    def do_lend(self, a):
        n, r = self.find(a, own=True); m = re.fullmatch(r'(.+?)\s+(\d+)', r)
        if not m: raise Oops('Say what and how many times, like "lend Ashleigh Raise Spirits 2".')
        self.c[n]['lent'] = {'what': m[1], 'n': int(m[2])}
        return self.tell(f"{n} lends out {m[1]}, up to {m[2]} times. Friends: \"spend {n} 1 {m[1]}\" just before your flip")
    def do_spend(self, a):
        n, r = self.find(a); lent = self.c[n].get('lent') or {}
        if self.who not in ('GM', self.c[n]['owner']):
            if not lent.get('n') or lent['what'].lower() not in r.lower(): raise Oops(f"{n} isn't yours, and hasn't lent that out.")
            lent['n'] -= 1
        m = re.match(r'(\d+)\s*(?:AP)?\s*(?:on\s+)?(.*)', r, re.I)
        if not m: raise Oops('Say how much, like "spend Wren 2 attack".')
        self.pay(n, int(m[1])); return self.tell(f"{n} spends {m[1]} AP{f' on {m[2]}' if m[2] else ''} ({self.c[n]['ap']} left)")
    def do_use(self, a):
        n, r = self.find(a, own=True); self.c[n]['used'].append(r); return self.tell(f'{n} uses {r}')
    def do_style(self, a):
        n, r = self.find(a, own=True); self.c[n]['style'] = '' if r.lower() == 'none' else r
        return self.tell(f'{n} enters {r}' if self.c[n]['style'] else f'{n} leaves their Style')
    def do_defend(self, a):
        n, r = self.find(a, own=True)
        if r.lower() not in ('parry', 'dodge'): raise Oops('parry or dodge')
        self.c[n]['defend'] = r.lower(); return self.tell(f'{n} will {r.lower()}')

    def do_flip(self, a):
        n, r = self.find(a, own=True)
        if self.c[n]['down']: raise Oops(f'{n} is down.')
        self.held_up(n); h = self.c[n].get('held') or {}
        if h and n != self.now() and h['sprung'] != 'now' and not (h['sprung'] == 'flipped' and re.search(r'\bap 1\b', r)): raise Oops(f"{n}'s held attack hasn't been set off." if not h['sprung'] else f'{n} has already made that attack.')
        m = re.match(r'\+?(-?\d+)\s+vs\.?\s+(.*)', r, re.I)
        if not m: raise Oops('Like this: flip Wren 7 vs Brute dodge suit spades good 1 gamble 1. For a plain check: flip Wren 5 vs 11 suit diamonds')
        rest, _, why = m[2].partition(' because '); opt = {k: int(v) for k, v in re.findall(r'\b(good|bad|gamble|ap)\s+(\d+)', rest, re.I)}
        opt = {k.lower(): v for k, v in opt.items()}
        suit = (re.search(r'\bsuit\s+(spade|heart|diamond|club)', rest, re.I) or [None, ''])[1].lower()
        target = dfn = None; num = re.match(r'(\d+)\b', rest)
        if num and self.s['order'] and re.match(r'\d+\s+(parry|dodge|vital|mental|vigilant)\b', rest, re.I): raise Oops('In a fight, say who and not a number: "vs Brute parry". The table knows their Defense, and it gives them Harried for defending.')
        if num: need = int(num[1])
        else:
            target, tail = self.find(rest); dfn = (re.match(r'(parry|dodge|vital|mental|vigilant|none)', tail, re.I) or [None, None])[1]; only = re.match(r'(parry|dodge) only', tail, re.I)
            if not dfn and self.c[target]['side'] == 'pc': dfn = self.c[target]['defend']
            if not dfn: raise Oops('Against which Defense? parry, dodge, vital, mental, vigilant or none. For parry or dodge, the defender picks, so either word will do.')
            dfn = dfn.lower()
            if dfn in ('parry', 'dodge') and not only: dfn = self.c[target]['defend']
            if self.c[target]['down'] and self.c[target]['side'] != self.c[n]['side']: raise Oops(f'{target} is already Down.')
            need = 8 if dfn == 'none' else self.c[target][dfn]
        if target and not re.search(r'\bshouted\b', rest, re.I) and (k := self.iced(self.c[n]['pos'], self.c[target]['pos'])): raise Oops(f"There's something solid between {n} and {target}, at {k}. Nothing's been flipped or spent. If it only needs them to hear you, write \"shouted\" after the Defense.")
        if target and dfn in ('parry', 'dodge') and (m2 := re.search(r'(?:^|[,;] ?|\band )harried(?: x?(\d+))?', why.strip().lower())):
            have = self.c[target]['fx'].get('harried', {}).get('n', 0)  # an old brief is easy to count from
            if int(m2[1] or 1) > have: raise Oops(f"{target} has {have} Harried right now, not {m2[1] or 1}. It clears when their turn ends. Nothing's been flipped or spent, so take that Luck off and flip again.")
        if h.get('sprung') == 'now' and target and not opt.get('ap'): raise Oops('A held attack still has its normal cost, so write "ap 2".')
        if opt.get('ap'): self.pay(n, opt['ap'])
        if h.get('sprung') == 'now' and target: h['sprung'] = 'flipped'; self.audit(kind='held flip', by=n, target=target, at=len(self.s['log']), turn=self.now())
        if target: self.check(n, target, dfn, opt, why)
        good, bad = opt.get('good', 0), opt.get('bad', 0); net = good - bad
        cards = [self.top(n) for _ in range(1 + abs(net))]; self.deck(n)['discard'] += cards
        self.s['last'][self.who] = n; f = self.s['flips'][n] = {'by': n, 'at': len(self.s['log']), 'bonus': int(m[1]) - 2 * opt.get('gamble', 0), 'gamble': opt.get('gamble', 0), 'net': net, 'need': need, 'suit': suit,
                          'cards': cards, 'pool': [c[1] for c in cards] + self.c[n].pop('sifted', []), 'target': target, 'dfn': dfn}
        t = self.settle(f)
        if target and dfn in ('parry', 'dodge') and not self.c[target].get('omniguard'): self.chip(target, 'harried', 1, n); t += f' {target} is Harried once for defending.'
        return self.tell(f"{n} flips {' '.join(name_of(c) for c in cards)}{f' (Luck {net:+d})' if net else ''}" + (f" against {target}" if target else '') + f': {t}')

    def settle(self, f):
        v = [c[0] for c in f['cards']]; best = min(v) if f['net'] < 0 else max(v) if f['net'] > 0 else v[0]
        f['total'] = best + f['bonus']; f['hit'] = f['total'] >= f['need']
        f['es'] = (f['gamble'] + sum(SUITS[x].startswith(f['suit']) for x in f['pool'] if f['suit'])) if f['hit'] else 0
        word = ('hits' if f['hit'] else 'misses') if f['target'] else ('succeeds' if f['hit'] else 'fails')
        return f"{best}{f['bonus']:+d} = {f['total']}, {word}" + (f" with {f['es']} Extra Success{'es' if f['es'] > 1 else ''}" if f['es'] else '') + f". Suits: {' '.join(f['pool'])}."
    def do_play(self, a):
        n, r = self.find(a, own=True); w = r.split(); self.mine()
        recent = sorted(self.s['flips'].values(), key=lambda f: (f['by'] == n, f['at']), reverse=True)
        if not recent: raise Oops('There\'s no flip to play it on.')
        f = recent[0]
        if len(w) > 2 and w[-2].lower() == 'for':  # "play Beornhard 10S for Sable" adds its suit to her flip
            to, _ = self.find(w[-1]); f = next((x for x in recent if x['by'] == to), None); w = w[:1]
            if not f: raise Oops(f"{to} hasn't flipped anything.")
        card = parse_card(w[0]); h = self.c[n]['hand']
        if card not in h: raise Oops(f"{n} doesn't have {w[0]}.")
        if len(w) > 2:
            old = parse_card(w[-1]); f = next((x for x in recent if old in x['cards']), None)
            if not f: raise Oops(f"{w[-1]} isn't one of the cards in anybody's last flip.")
            f['cards'][f['cards'].index(old)] = card
        h.remove(card); self.c[n]['discard'].append(card); f['pool'].append(card[1])
        return self.tell(f"{n} plays {name_of(card)}{f' over {w[-1].upper()}' if len(w) > 2 else ''} on {f['by']}'s flip: {self.settle(f)}")

    def check(self, n, t, dfn, opt, why=''):
        """What Luck the chips say this attack should've had, for the host to compare."""
        a, b = self.c[n], self.c[t]; g, d = [], []
        if dfn in ('parry', 'dodge') and 'harried' in b['fx']: g += ['harried'] * b['fx']['harried']['n']
        if dfn in ('vital', 'mental', 'vigilant') and 'vulnerable' in b['fx']: g.append('vulnerable')
        if dfn in ('parry', 'dodge') and 'grappled' in b['fx']: g.append('target grappled')
        if b['side'] == 'pc' and b['shallow'] <= 0: g.append('target exhausted')
        if a.get('aimed'): g.append('aimed shot')
        if a['side'] == 'pc' and a['shallow'] <= 0: d.append('exhausted')
        if 'crippled' in a['fx']: d.append('crippled')
        if 'taunted' in a['fx'] and a['fx']['taunted']['by'] != t: d += ['taunted by somebody else'] * (2 if self.s.get('double') else 1)  # double: trying out Bad Luck twice
        if 'frightened' in a['fx'] and a['fx']['frightened']['by'] == t: d += ['frightened'] * (2 if self.s.get('double') else 1)
        self.audit(kind='luck', by=n, target=t, defense=dfn, good_from_chips=g, bad_from_chips=d, claimed=[opt.get('good', 0), opt.get('bad', 0)],
                   net_expected=len(g) - len(d), net_claimed=opt.get('good', 0) - opt.get('bad', 0), distance=self.dist(n, t),
                   at=len(self.s['log']), ap=opt.get('ap', 0), gamble=opt.get('gamble', 0), why=why.strip())

    def do_damage(self, a):
        n, r = self.find(a); w = r.split(); kind = w[-1].lower()
        if kind not in ('physical', 'fire', 'frost', 'brilliant', 'shadow'): raise Oops('What type? physical, fire, frost, brilliant or shadow')
        raw = self.amount(''.join(w[:-1])); fx = self.c[n]['fx']
        res = self.c[n]['resist'][kind] + (2 if f'{kind} ward' in fx else 0) - (2 if f'{kind} weakness' in fx else 0)
        left = max(0, raw - res); note = []
        for chip in (f'{kind} ward',):
            if chip in fx and left: k = min(left, fx[chip]['n']); left -= k; self.unchip(n, chip, k); note.append(f'{k} stopped by {chip.title()}')
        return self.tell(f"{n} takes {raw} {kind} damage, " + self.lose(n, left, note) + (f' (Resist {res})' if self.c[n]['side'] == 'pc' or self.who == 'GM' else ''))
    def lose(self, n, k, note=()):
        c = self.c[n]; note = list(note)
        if k and 'protected' in c['fx']: p = min(k, c['fx']['protected']['n']); k -= p; self.unchip(n, 'protected', p); note.append(f'{p} stopped by Protected')
        if c['side'] == 'pc':
            s = min(k, c['shallow']); c['shallow'] -= s; d = min(k - s, c['deep']); c['deep'] -= d; gone = c['deep'] <= 0
        else: c['health'] = max(0, c['health'] - k); gone = c['health'] <= 0
        self.drama(n, k, gone); t = f'loses {k} Health' + (f" ({', '.join(note)})" if note else '')
        if gone and not c['down']:
            c['down'] = True; t += f". {n} IS DOWN"
            for m in self.c.values(): m['fx'] = {e: v for e, v in m['fx'].items() if not (e in ('taunted', 'frightened', 'grappled') and v['by'] == n)}
            c['fx'].pop('grappled', None)
        elif c['side'] == 'pc': t += f": Shallow {c['shallow']}, Deep {c['deep']}" + (', EXHAUSTED' if c['shallow'] <= 0 else '')
        return t
    def do_heal(self, a):
        n, r = self.find(a); m = re.match(r'(\S+)\s*(shallow|deep)?', r, re.I); c = self.c[n]
        if c['side'] == 'foe': k = self.amount(m[1]); c['health'] = min(c['max'], c['health'] + k); up = c['down'] and c['health'] > 0; c['down'] = c['health'] <= 0; return self.tell(f'{n} heals {k}' + (' and is back up' if up else ''))
        if not m or not m[2]: raise Oops('How much, and shallow or deep?')
        k = self.amount(m[1]); i = m[2].lower(); eaten = min(k, c['fx'].get('necrotic', {}).get('n', 0)); note = ''
        if eaten:  # Necrotic takes healing first, a stack a point
            k -= eaten; self.unchip(n, 'necrotic', eaten); note = self.tell(f'{n} loses Necrotic {eaten}') + ', which ate that much of the healing\n'
            if not k: return note + f'Nothing left to heal {n} with.'
        first = i == 'shallow' and c['down'] and k > 0  # the first point gets a Downed friend up
        if first: c['deep'] += 1; k -= 1
        c[i] = min(c['max'][i == 'deep'], c[i] + k); c['down'] = c['deep'] <= 0
        return note + self.tell(f"{n} heals {'1 Deep and ' if first else ''}{k} {i.title()}: Shallow {c['shallow']}, Deep {c['deep']}")

    def chip(self, n, e, k, by):
        fx = self.c[n]['fx']
        if e in fx: fx[e]['n'] += k; fx[e]['by'] = by
        else: fx[e] = {'n': k, 'by': by, 'fresh': n == self.now()}
        for x, y in (('taunted', 'frightened'), ('frightened', 'taunted')):
            if e == x and y in fx and fx[y]['by'] == by: del fx[y]
    def unchip(self, n, e, k):
        fx = self.c[n]['fx']; fx[e]['n'] -= k
        if fx[e]['n'] <= 0: del fx[e]
    def effect(self, r):
        e = next((e for e in EFFECTS if r.lower().startswith(e)), None)
        if not e: raise Oops(f"Which effect? {', '.join(EFFECTS)}")
        return e, r[len(e):].strip()
    def do_give(self, a):
        n, r = self.find(a); e, r = self.effect(r); m = re.match(r'(\S+)(?:\s+(?:from|by)\s+(.*))?', r)
        if not m: raise Oops('How many stacks?')
        k = self.amount(m[1]); by = self.find(m[2])[0] if m[2] else self.now()
        if k: self.chip(n, e, k, by)
        t = self.tell(f"{n} gets {e.title()} {k}" + (f" (now {self.c[n]['fx'][e]['n']})" if e in self.c[n]['fx'] else '')); fx = self.c[n]['fx']
        if 'necrotic' in fx and 'protected' in fx:  # they cancel, one for one
            k = min(fx['necrotic']['n'], fx['protected']['n'])
            for e in ('necrotic', 'protected'): self.unchip(n, e, k); t += '\n' + self.tell(f'{n} loses {e.title()} {k}')
        return t
    def do_take(self, a):
        n, r = self.find(a); e, r = self.effect(r)
        if e not in self.c[n]['fx']: raise Oops(f"{n} hasn't got any {e}.")
        self.unchip(n, e, 99 if r.lower() == 'all' or not r else self.amount(r)); return self.tell(f"{n} loses {e.title()} {r or 'all'}")

    def do_draw(self, a):
        n, r = self.find(a, own=True); got = [self.top(n) for _ in range(int(r or 1))]; self.c[n]['hand'] += got
        self.log(f'{n} draws {len(got)}'); return f"{n} draws {' '.join(map(name_of, got))}"
    def do_discard(self, a):
        n, r = self.find(a, own=True); cards = [parse_card(x) for x in re.split(r'[\s,]+', r) if x]; c = self.c[n]
        for x in cards:
            if x not in c['hand']: raise Oops(f"{n} doesn't have {name_of(x)}.")
        for x in cards: c['hand'].remove(x); c['discard'].append(x)
        return self.tell(f"{n} discards {' '.join(map(name_of, cards))}")
    def do_sift(self, a):
        n, r = self.find(a, own=True); m = re.match(r'(\d+)(\s+pool)?', r); c = self.c[n]
        got = [self.top(n) for _ in range(int(m[1]))]; c['discard'] += got; c['sift'] = got
        if m[2]: c['sifted'] = [x[1] for x in got]
        self.log(f"{n} Sifts {m[1]}"); return f"{n} looks at {' '.join(map(name_of, got))}. They're discarded unless you \"keep {n} <cards>\"." + (' Their suits go in the pool for your next flip, so Sift before you flip.' if m[2] else '')
    def do_keep(self, a):
        n, r = self.find(a, own=True); c = self.c[n]
        for x in [parse_card(x) for x in re.split(r'[\s,]+', r) if x]:
            if x not in c.get('sift', []): raise Oops(f"{name_of(x)} isn't one you Sifted.")
            if x in c['discard']: c['discard'].remove(x); c['deck'].append(x)  # if the deck's been shuffled since, it's back in already
        c['sift'] = []; random.shuffle(c['deck']); return f'{n} shuffles those back in'

    def do_start(self, a):
        if self.who != 'GM': raise Oops('The GM starts it.')
        r = {}
        for n, c in self.c.items():  # "start warned": the party saw it coming, so Good Luck on Reflex
            k = [self.top(n) for _ in range(2 if a.strip().lower() == 'warned' and c['side'] == 'pc' else 1)]
            self.deck(n)['discard'] += k; r[n] = (c['reflex'] + max(k)[0], random.random())
        self.s['order'] = sorted(self.c, key=lambda n: r[n][:2], reverse=True); self.s['round'], self.s['turn'], self.s['acted'] = 1, 0, False
        for c in self.c.values(): c['ap'] = 4
        self.wipe()
        return self.tell('Reflex: ' + ', '.join(f'{n} {r[n][0]}' for n in self.s['order']) + f'. {self.now()} goes first.') + self.wake()
    def wake(self):
        """What some enemies do at the start of every turn, by their page: shake off 1 of each bad effect, and be Protected once more."""
        n = self.now(); s = self.c[n].get('starts') or {}; fx = self.c[n]['fx']; t = []
        for e in [e for e in fx if s.get('shed') and e not in ('protected', 'hasted', 'grappled') and not e.endswith('ward')]: self.unchip(n, e, 1); t.append(self.tell(f'{n} loses {e.title()} 1'))
        if fx.get('protected', {}).get('n', 0) < s.get('protected', 0): self.chip(n, 'protected', 1, n); t.append(self.tell(f"{n} gets Protected 1 (now {fx['protected']['n']})"))
        return ''.join('\n' + x for x in t)
    def do_order(self, a):
        n, r = self.find(a); m = re.match(r'(up|down)\s+(\d+)', r, re.I); o = self.s['order']; cur = self.now(); i = o.index(n)
        j = max(0, min(len(o) - 1, i + (-1 if m[1].lower() == 'up' else 1) * int(m[2]))); o.insert(j, o.pop(i)); self.s['turn'] = o.index(cur) if self.s.get('acted', True) else 0  # before anybody's finished a turn, whoever's on top starts
        return self.tell(f"{n} is now {j + 1} of {len(o)} in turn order" + ('' if self.s.get('acted', True) else f'. {self.now()} goes first.'))
    def do_end(self, a):
        n, _ = self.find(a, own=True)
        if n != self.now(): raise Oops(f"It's {self.now()}'s turn.")
        if self.c[n]['side'] == 'foe': self.held_up(n)
        self.s['acted'] = True; c = self.c[n]; t = []; hurt = []
        if not c['down'] and c['pos'] in self.s.get('fire', []): hurt.append(self.burn(n))
        if not c['down'] and (j := (self.s.get('map') or {}).get('jab')) and any(self.s['map']['rows'][y][x] == j['from'] for x in range(max(0, c['pos'][0] - 1), c['pos'][0] + 2) for y in range(max(0, c['pos'][1] - 1), c['pos'][1] + 2) if y < len(self.s['map']['rows']) and x < len(self.s['map']['rows'][0])):
            hurt.append(self.hazard(n, j['name'], j['accuracy'], j['defense'], j['damage'], j['type'], next(k for k, v in self.c.items() if v['side'] == 'foe')))
        for e in list(c['fx']):
            if e not in c['fx'] or e == 'grappled': continue  # Bleeding can use up the last of your Protected
            v = c['fx'][e]
            if e == 'harried': del c['fx'][e]; t.append('Harried clears')
            elif e == 'bleeding': k = -(-v['n'] // 2); self.unchip(n, e, k); t.append(f'bleeds, {self.lose(n, k)}')
            elif v['fresh']: v['fresh'] = False
            else: self.unchip(n, e, 1); t.append(f"{e.title()} {'ends' if e not in c['fx'] else 'down to ' + str(v['n'])}")
            if e in c['fx']: c['fx'][e]['fresh'] = False
        c['ap'] = 4; o = self.s['order']; c.pop('sifted', None)
        for _ in o:
            self.s['turn'] = (self.s['turn'] + 1) % len(o)
            if self.s['turn'] == 0: self.s['round'] += 1
            if not self.c[self.now()]['down']: break
        self.wipe(); k = self.c[self.now()]
        for m, x in self.c.items():
            if x.get('held') and (x['down'] or m == self.now()): self.audit(kind='lapse', by=m, at=len(self.s['log'])); t.append(f"{m}'s held attack is lost"); x['held'] = None
        return '\n'.join(hurt + [''])[bool(not hurt):] + self.tell(f"{n}'s turn ends{': ' + ', '.join(t) if t else ''}. Now {self.now()} (round {self.s['round']}).") + self.wake()
    # ---- between fights
    def gm(self):
        if self.who != 'GM': raise Oops("That's for the GM.")
    def do_page(self, a):
        self.gm()
        if not self.s.get('adventure'): raise Oops("There's no adventure tonight, only the fight. The enemies' pages are `sheet <name>`.")
        secs = re.split(r'^## ', open(f'{self.dir}/adventure.md').read(), flags=re.M)
        if not a: return secs[0].strip() + '\nPages: ' + ', '.join(x.split('\n')[0] for x in secs[1:])
        hit = next((x for x in secs[1:] if x.lower().startswith(a.lower())), None)
        return hit.strip() if hit else 'Pages: ' + ', '.join(x.split('\n')[0] for x in secs[1:])
    def fighting(self): return self.s.get('adventure') and any(c['side'] == 'foe' for c in self.c.values())
    def do_scene(self, a): self.gm(); self.s['scene'] = a[:70]; self.s.update({} if self.fighting() else {'map': None, 'order': []}); self.log(f'"{a}"'); return '(said)'
    def do_write(self, a):
        self.gm(); k, _, t = a.partition(':'); k, t = k.strip(), t.strip().upper(); b = self.s.setdefault('board', {})
        if not t: b.pop(k, None); return self.tell(f'{k} is wiped off the board.')
        b[k] = t; self.s['chalked'] = [x for x in self.s.get('chalked', []) if x != k]; return self.tell(f'On the board, {k}: {t}')
    def do_board(self, a): return '\n'.join(f'{k}: {t}' for k, t in self.s.get('board', {}).items()) or 'Nothing written up.'
    def do_chalk(self, a):
        k, _, t = a.partition(':'); t = ' '.join(t.upper().split()); b = self.s.get('board', {})
        k = next((x for x in b if x.lower() == k.strip().lower()), None)
        if not k or not t: raise Oops('Write it like: chalk Door One: THE WHOLE NEW SENTENCE. ' + self.do_board(''))
        if k in self.s.get('chalked', []): raise Oops(f'Somebody has already changed that one. It says: {b[k]}')
        n = marks(b[k], t)
        if n is None: raise Oops(f"That would mean rubbing something out, and you can only add. It says: {b[k]}")
        if not n: raise Oops("That's what it says already.")
        if n > 5: raise Oops(f"That's {n} marks, and the chalk's only good for 5 at a time.")
        old, b[k] = b[k], t; self.s.setdefault('chalked', []).append(k); return self.tell(f'{self.who} chalks {k} ({n} mark{"s" * (n > 1)}): {old} is now {t}', ping=['GM'])
    def do_track(self, a):
        self.gm(); k, v = a.rsplit(' ', 1); t = self.s.setdefault('track', {}); t[k] = t.get(k, 0) + int(v) if v[0] in '+-' else int(v)
        return self.tell(f'{k}: {t[k]}')
    def do_clear(self, a):
        self.gm(); m = re.match(r'(\d+)\s*,\s*(\d+)', a); rows = (self.s.get('map') or {}).get('rows')
        if not m or not rows: raise Oops('Say where, like "clear 8,2", with a map on the table.')
        x, y = int(m[1]), int(m[2])
        if not (0 <= y < len(rows) and 0 <= x < len(rows[0])) or rows[y][x] in '#.': raise Oops(f"There's nothing to clear at {x},{y}.")
        rows[y] = rows[y][:x] + '.' + rows[y][x + 1:]; return self.tell(f'{x},{y} is clear now')
    def do_out(self, a):
        self.gm(); n, r = self.find(a); c = self.c[n]
        if c['side'] != 'foe': raise Oops(f"{n} isn't one of yours.")
        c['down'] = True; c['fx'] = {}
        for m in self.c.values(): m['fx'] = {e: v for e, v in m['fx'].items() if not (e in ('taunted', 'frightened', 'grappled') and v['by'] == n)}
        return self.tell(f"{n} is out of the fight{', ' + r if r else ''}, and not hurt")
    def ready(self):
        for n in [n for n, c in self.c.items() if c['side'] == 'foe']: del self.c[n]
        for c in self.c.values(): c.update(fx={}, used=[u for u in c['used'] if u.lower() in self.s.get('items', [])], ap=4, style='')
        self.s.update(order=[], map=None, marks={}, flips={}, last={}, over=False)
    def do_breather(self, a): self.gm(); self.ready(); return self.tell('Ten quiet minutes. Effects have worn off and Techniques are back. Health and cards are as they were.')
    def do_rest(self, a):
        self.gm(); self.ready(); t = []
        for n, c in self.c.items():
            c['discard'] += c['hand']; c['hand'] = []; c['hand'] = [self.top(n) for _ in range(c['cards'])]; k = c['body']
            d = min(k, c['max'][1] - c['deep']); c['deep'] += d; s = min(k - d, c['max'][0] - c['shallow']); c['shallow'] += s; c['down'] = False
            t.append(f'{n} heals {d + s} and draws {c["cards"]}')
        return self.tell("A full night's rest. " + '. '.join(t) + '.')
    def do_fight(self, a):
        self.gm(); f = f'{self.dir}/fights/{a.lower().strip()}.json'
        if not os.path.exists(f): raise Oops('Which fight? ' + ', '.join(x[:-5] for x in os.listdir(f'{self.dir}/fights')))
        e = json.load(open(f)); pcs = {n: c for n, c in self.c.items() if c['side'] == 'pc'}
        for n, c in pcs.items(): c.update(pos=e['party_at'][n], ap=4)
        for n, x in e['people'].items(): self.c[n] = x; open(f'{self.dir}/sheets/{n}.md', 'w').write(e['sheets'][n])
        self.s.update(map=e['map'], marks={}, order=[], round=0, flips={}, last={}, over=False); self.log(f'"{e["read_aloud"]}"'); return self.board()
    def do_finish(self, a):
        if self.who != 'GM': raise Oops('The GM ends it.')
        if self.fighting():  # in an adventure the evening goes on, so only the enemies and the map go
            for n in [n for n, c in self.c.items() if c['side'] == 'foe']: del self.c[n]
            self.s.update(map=None, marks={}, order=[], turn=0); return self.tell(f'THE FIGHT IS OVER, and the evening goes on. {a}')
        self.s['over'] = True; return self.tell(f"THE {'EVENING' if self.s.get('adventure') else 'FIGHT'} IS OVER. {a}")


def main():
    if len(sys.argv) < 4: print(__doc__, HELP); return
    folder, who, actions = sys.argv[1], sys.argv[2], sys.argv[3:]
    lock = open(f'{folder}/lock', 'w')
    fcntl.flock(lock, fcntl.LOCK_EX)
    t = Table(folder, who); s = t.s
    if s['calls'][who] >= s['limit'][who]: print(f"That was your last call ({s['limit'][who]}). Write your report now."); return
    s['calls'][who] += 1; out = []; board = False
    for a in actions:
        if a.strip().lower() == 'wait':
            t.let_go(); t.save(); end = time.time() + (570 if s.get('brief') else 95)
            while not t.needed() and time.time() < end:
                fcntl.flock(lock, fcntl.LOCK_UN); time.sleep(1); fcntl.flock(lock, fcntl.LOCK_EX)
                t.__init__(folder, who); s = t.s
            board = bool(t.now() and t.c[t.now()]['owner'] == who) or bool(s.get('brief') and s.get('map') and t.needed() and not s['over'])
            if not t.needed(): out.append('(nobody\'s needed you yet, so "wait" again)')
            continue
        try: o = t.do(a)
        except Oops as e: out.append(f'> {a[:80]}\n!! {e}'); out.append('(the rest of that call was skipped)') if a != actions[-1] else None; break
        except (ValueError, TypeError, AttributeError, IndexError) as e: out.append(f'> {a[:80]}\n!! I couldn\'t make sense of that.'); break
        if o: out.append(o)
    news = t.news()
    if s['over'] and news: out.append('It\'s all over. Say your last remarks, then write your report.')
    head = f"[{who}, call {s['calls'][who]} of {s['limit'][who]}" + (f", {t.now()}'s turn, round {s['round']}]" if t.now() else ']')
    news, out = t.veil(news), [t.veil(x) for x in out]
    text = '\n'.join(x for x in [head, news and '--- while you were busy ---\n' + news + '\n---', *out, board and t.board()] if x)
    t.save()
    open(f'{folder}/transcript.txt', 'a').write(f"\n===== {who}: {' || '.join(actions)}\n{text}\n")
    print(text)


if __name__ == '__main__': main()
