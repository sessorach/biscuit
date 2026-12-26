#!/usr/bin/env python3
"""How much rereading a running brief would have saved in the four balance fights. An estimate from their transcripts, not a measurement.

    python3 brief_saving.py

It takes the calls they really made and works out what each person's chat would have reread:
  as played    everything they saw, on every call
  briefs       no log, one brief in place of each full table, and no calls that only waited
  one call     the same, and the GM plays each enemy's whole turn in one call
  new chats    the same again, with five new Biscuits every round, who read their instructions and sheet again
The first trial (../taunts) showed that 10,000 to start is too low: it's 21,000 to 27,000. So the totals here are too low and the saving too big.
Guesses: 3.3 characters a token, 10,000 tokens before the first call (the slim agent, its instructions and notebook),
400 written a call, 2,000 characters a brief, and 60,000 for the host each time it starts a round's worth of new Biscuits.
"""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); BASE, SAID, BRIEF, HOST = 10000, 400, 2000, 60000
WHO = 'GM|Figroll|Jaffa|Snap|Oatcake'; NAMES = ['as played', 'briefs', 'one call', 'new chats']; total = [0] * 4


def reread(calls):
    size, sum_ = BASE, 0
    for c in calls: sum_ += size; size += c
    return sum_


for f in ('ford-A', 'ford-B', 'quarry-A', 'quarry-B'):
    t = open(f'{H}/fights/{f}/transcript.txt').read(); seen = {}
    for b in re.split(rf'^(?====== (?:{WHO}):)', t, flags=re.M):
        m = re.match(r'===== (\w+): (.*)', b)
        if not m: continue
        turn = re.search(r"^\[\w+, call \d+ of \d+(?:, (.+)'s turn, round (\d+))?", b, re.M)
        s = re.sub(r'--- while you were busy ---.*?\n---\n', '', b, flags=re.S)
        s, boards = re.subn(r"^== Round.*?(?=^[A-Z]\w+'s hand:|\Z)", '', s, flags=re.S | re.M)
        seen.setdefault(m[1], []).append({'old': len(b) / 3.3 + SAID, 'text': len(s) / 3.3, 'board': boards, 'turn': turn[1] if turn else None, 'round': int(turn[2] or 0) if turn else 0,
                                         'idle': "nobody's needed you yet" in b and 'flip' not in m[2], 'docs': bool(re.search(r'\b(sheet|help)\b', m[2])), 'ends': bool(re.search(r'\|\| end |: end ', b.split('\n')[0]))})
    r = [0] * 4; n = [0] * 4; rounds = max(c['round'] for cs in seen.values() for c in cs)
    for w, cs in seen.items():
        r[0] += reread([c['old'] for c in cs]); n[0] += len(cs)
        new = [{**c, 'size': c['text'] + SAID + (BRIEF / 3.3 if c['board'] else 0)} for c in cs if not c['idle']]
        r[1] += reread([c['size'] for c in new]); n[1] += len(new)
        one = []
        for c in new:  # the GM's calls between one "end" and the next become one, with one brief
            if w == 'GM' and one and one[-1]['round'] and not one[-1]['ends']: one[-1] = {**c, 'size': one[-1]['size'] + c['text']}
            else: one.append(dict(c))
        r[2] += reread([c['size'] for c in one]); n[2] += len(one)
        docs = sum(c['text'] for c in one if c['docs'])
        for k in range(rounds + 1):
            mine = [c['size'] for c in one if c['round'] == k]
            if mine: extra = [docs, 0] if k else [0]; r[3] += reread(extra + mine); n[3] += len(extra + mine)
    r[3] += HOST * rounds; n[3] += rounds
    total = [a + b for a, b in zip(total, r)]
    print(f'{f:9} {rounds} rounds  ' + '   '.join(f'{x}: {k} calls, {v / 1e6:.1f}M' for x, k, v in zip(NAMES, n, r)))
print('on average ' + ', '.join(f'{x} {v / 4e6:.1f}M ({1 - v / total[0]:.0%} less)' for x, v in zip(NAMES, total)))
