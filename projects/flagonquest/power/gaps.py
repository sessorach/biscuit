"""gaps.py <case> [runs]: one change to the Biscuits' final party (or the old best), averaged over the healer's four seats. No case: lists them."""
import copy, multiprocessing as mp, statistics as st, sys
import arena as a, checks as c
from arena import day_sim  # noqa: F401  (loads the simulator)
import hooks, techniques_more_a as ta
HG = {'name': 'Half Guard'}


def swap(cs, gone, instead=0):
    """Take Features off the Level 4 Maneuvers, with `instead` Half Guards in their place."""
    cs = copy.deepcopy(cs)
    for t in (t for x in cs for t in x['techniques'] if t['name'] == 'Battle Maneuver' and t['level'] == 4):
        t['features'] = [f for f in t['features'] if f['name'] not in gone] + ([dict(HG, count=instead)] if instead else [])
    return cs


SAVES = mp.Value('i', 0)


def unbroken(limit):
    """Count Mind and Body Unbroken's saves; `limit` of them an encounter."""
    L = hooks._REG['pc_would_drop']
    i = next(i for i, h in enumerate(L) if h[2] == 'Mind and Body Unbroken')

    def fn(pc, ctx, was=ta._unbroken):
        if pc.get('unbroken', 0) >= limit or not was(pc, ctx):
            return 0
        with SAVES.get_lock():
            SAVES.value += 1
        return 1
    L[i] = (*L[i][:3], fn)
    hooks._SHARED.clear()


def resolve(x):
    """A second Toughened Resolve where Unbroken was: the same 10 XP."""
    x = copy.deepcopy(x)
    for i, t in enumerate(x['techniques']):
        if t['name'] == 'Mind and Body Unbroken': x['techniques'][i] = copy.deepcopy(next(q for q in x['techniques'] if q['name'] == 'Toughened Resolve'))
    return x


def old_best(who, n):
    """The old best party, `who` given Mind and Body Unbroken for nothing (None: as it was), over the same four rotations."""
    names, swaps, rows = c.rec()
    if who:
        k = next(x for x in names if x.startswith(who))
        swaps[k] = (copy.deepcopy(swaps[k][0]), swaps[k][1])
        swaps[k][0]['build']['techniques'].append(next(copy.deepcopy(t) for x in c.cs for t in x['techniques'] if t['name'] == 'Mind and Body Unbroken'))
    return [a.play(names[s:] + names[:s], swaps, rows, n, 0, 1_700_000) for s in range(4)]


CASES = {
    'whole': lambda x: x,
    'no Ascended Blade': lambda x: swap(x, ['Ascended Blade']),
    'Half Guard 2 for Ascended Blade': lambda x: swap(x, ['Ascended Blade'], 2),
    'no Flurry': lambda x: swap(x, ['Flurry']),
    "no Viper's Sting on Level 4": lambda x: swap(x, ["Viper's Sting"]),
    "Half Guard 3 for Viper's Sting on Level 4": lambda x: swap(x, ["Viper's Sting"], 3),
    "no Flurry or Viper's Sting on Level 4": lambda x: swap(x, ['Flurry', "Viper's Sting"]),
    'no Level 1 Maneuvers': lambda x: [c.cut(y, small=True) for y in x],
    'Unbroken once an encounter': lambda x: x,
    'no Unbroken': lambda x: [c.cut(y, tech='Mind and Body Unbroken') for y in x],
    'no Lifeline': lambda x: [c.cut(y, tech='Lifeline') for y in x],
    'no Toughened Resolve': lambda x: [c.cut(y, tech='Toughened Resolve') for y in x],
    'no Lifeline or Toughened Resolve': lambda x: [c.cut(c.cut(y, tech='Lifeline'), tech='Toughened Resolve') for y in x],
    "no Viper's Sting anywhere": lambda x: [c.cut(y, feat="Viper's Sting") for y in x],
    'Toughened Resolve for Unbroken': lambda x: [resolve(y) for y in x],
    'no Flurry or Doubleshot': lambda x: [c.cut(y, tech='Doubleshot') for y in swap(x, ['Flurry'])],
    "no Viper's Sting on Level 4 or Doubleshot": lambda x: [c.cut(y, tech='Doubleshot') for y in swap(x, ["Viper's Sting"])],
    'no Doubleshot': lambda x: [c.cut(y, tech='Doubleshot') for y in x],
}
if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(print('\n'.join(CASES)))
    case, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 60
    if case.startswith('old best'):
        unbroken(99)
        r = old_best(case[9:] or None, n)
        sys.exit(print(f"{case}: {st.mean(x['mean'] for x in r):.1f} days; rotations: {[x['mean'] for x in r]}; {SAVES.value / sum(2 * (sum(x['days']) + n) for x in r):.2f} saves a fight"))
    unbroken(1 if 'once' in case else 99)
    cs = CASES[case](c.cs)
    h = next(i for i, x in enumerate(cs) if 'Crumble' in x['charName']); rest = [i for i in range(4) if i != h]
    means, fights = [], 0
    for s in range(4):
        r = a.play_party([cs[i] for i in rest[:s] + [h] + rest[s:]], n, 0, 1_700_000)
        means.append(r['mean']); fights += 2 * (sum(r['days']) + n)
    print(f"{case}: {st.mean(means):.1f} days; healer's seat 1-4: {means}; Unbroken {SAVES.value / fights:.2f} saves a fight", flush=True)
