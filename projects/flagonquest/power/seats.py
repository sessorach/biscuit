"""seats.py <biscuits|record|round1> [runs]: every seating of a party (front pair first), then the best and worst again on fresh days."""
import itertools, statistics as st, sys, json, glob
import arena as a, checks as c
which, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 40
if which == 'record': names, swaps, rows = c.rec(); go = lambda o, k, s, d=0: a.play([names[i] for i in o], swaps, rows, k, d, s)
else:
    cs = c.cs if which == 'biscuits' else [json.load(open(a.path('round1', x + '.json'))) for x in ('Jaffa', 'Oatcake', 'Figroll', 'Snap')]
    names = [x['charName'] for x in cs]; go = lambda o, k, s, d=0: a.play_party([cs[i] for i in o], k, d, s)
r = sorted(((go(o, n, 900_000)['mean'], o) for o in itertools.permutations(range(4))), reverse=True)
for m, o in r: print(m, ' / '.join(names[i].split()[0] for i in o))
print('all seatings, average', round(st.mean(m for m, _ in r), 1))
for l, o in (('best', r[0][1]), ('worst', r[-1][1])):
    for d in (0, 1): x = go(o, 150, 1_300_000, d); print(l, f'hits +{d}', x['median'], x['mean'], '+/-', round(2 * x['se'], 1), 'lasted 100:', x['cap'], x['who'])
