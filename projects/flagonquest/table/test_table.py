#!/usr/bin/env python3
"""A dumb bot plays whole fights through table.py to see that nothing breaks. python3 test_table.py <flagonquest repo> [fights or names] [--brief]"""
import json, random, subprocess, sys, tempfile
H = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
run = lambda *a: subprocess.run([sys.executable, *a], capture_output=True, text=True)
args = [x for x in sys.argv[2:] if x != '--brief']; count = args and args[0].isdigit()
fights = int(args[0]) if count else 4
ALL = ['cellar', 'bridge', 'shrine', 'kennels', 'icehouse', 'lecturehall', 'ambushbridge', 'ambushstream', 'grove', 'grovewitch', 'backlot', 'bigtop', 'sortingfloor', 'loadingdoors', 'baggagecar', 'diningcar']
for enc in (args[1:] if count and args[1:] else args if args and not count else ALL[:fights]):
    T = tempfile.mkdtemp() + '/t'; r = run(f'{H}/new_table.py', T, f'{H}/encounters/{enc}.json', sys.argv[1], 'P=Aldric,Bramble', 'Q=Wren,Tansy', '--calls', '999', '--gm-calls', '999', *(['--brief', '--cues'] if '--brief' in sys.argv else [])); assert not r.returncode, r.stderr
    def go(who, *acts):
        r = run(f'{H}/table.py', T, who, *acts); assert not r.returncode, r.stderr[-900:]; return r.stdout
    S = lambda: json.load(open(f'{T}/state.json')); sizes = []
    if '--brief' in sys.argv:
        go('P', 'talk stay behind me'); go('Q', 'talk PRIVATE JOKE'); assert 'stay behind me' in go('GM', 'wait')
    go('GM', 'start')
    BOW = {'Wren': (7, 5, 19, 'spades'), 'Fenn': (6, 6, 10, 'hearts')}; HIT = {'Aldric': (6, 7), 'Bramble': (2, 5), 'Tansy': (4, 4), 'Hodge': (5, 8), 'Quill': (7, 5), 'Nettle': (6, 6), 'Spit': (6, 6)}
    if '--brief' in sys.argv:  # nothing before a heal, a gift or a Down since they last looked: this used to crash
        first = S()['order'][0]; w = S()['creatures'][first]['owner']; other = next(x for x in ('P', 'Q', 'GM') if x != w)
        for act in ('heal Wren 1 shallow', 'give Wren protected 1', 'damage Wren 1 physical', 'take Wren protected all'):
            go(other, 'look'); go(w, act); assert 'THE PARTY' in go(other, 'look'), act
        assert 'brief broke' not in open(f'{T}/audit.jsonl').read() if __import__('os').path.exists(f'{T}/audit.jsonl') else True
    for turn in range(150):
        s = S(); n = s['order'][s['turn']]; c = s['creatures']; me = c[n]; who = me['owner']
        if '--brief' in sys.argv:
            o = go(who, 'wait'); sizes.append(len(o)); note = s['notes'].get(who); assert 'ENEMIES' in o, o
            assert not note or note['till'] != n, f"{who}'s note should have come down by now"
            for x in ('Shallow', 'Resist ') if who == 'GM' else ('/14, ', ' Mental '): assert x not in o.split('NOTES')[0], o
            if turn % 3 == 0: go(who, f'talk round {s["round"]} from {n}')
        foes = [k for k, v in c.items() if v['side'] != me['side'] and not v['down']]
        if not foes or s['over']: break
        far = lambda k: max(abs(c[k]['pos'][0] - me['pos'][0]), abs(c[k]['pos'][1] - me['pos'][1]))
        t = min(foes, key=far); acts = []; bow = BOW.get(n)
        while not bow and far(t) > 1 and me['ap'] > 2:
            o = go(who, f"move {n} {me['pos'][0] + max(-me['speed'], min(me['speed'], c[t]['pos'][0] - me['pos'][0] - (1 if c[t]['pos'][0] > me['pos'][0] else -1)))},{random.randint(1, 7)}")
            s = S(); c = s['creatures']; me = c[n]
            if '!!' in o: break
        acc, dmg, *_, = bow or HIT.get(n, (6, 6))
        if bow or far(t) <= 1: acts = [f'flip {n} {acc} vs {t} parry suit spades good {random.randint(0, 2)} gamble {random.randint(0, 1)} ap 2', f'hit: damage {t} {dmg}+es physical', f'hit: give {t} {random.choice(["crippled", "bleeding", "taunted", "protected", "slowed"])} 1+clubs']
        o = go(who, *acts, f'end {n}'); assert "couldn't make sense" not in o, o
        if '!!' in o: go(who, f'end {n}')
    if '--brief' in sys.argv:
        assert len(sizes) > 4 and max(sizes) < 4500, sizes; print(f'   briefs: {len(sizes)}, {sum(sizes) // len(sizes)} characters on average, {max(sizes)} at most')
    if '--brief' in sys.argv and any(all(c['down'] for c in S()['creatures'].values() if c['side'] == x) for x in ('foe', 'pc')):
        assert 'ENEMIES' in go('GM', 'wait'), 'the GM should hear that one side is all Down'
    s = S(); up = [k for k, v in s['creatures'].items() if not v['down']]; cards = [len(v['hand']) + len(v['deck']) + len(v['discard']) for v in s['creatures'].values() if v['side'] == 'pc']
    assert set(cards) == {52}, cards; assert len(s['gm']['deck']) + len(s['gm']['discard']) == 52
    print(f"{enc}: round {s['round']}, still up: {', '.join(up)}")
