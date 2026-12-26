"""checks.py <seats|parts>: what the host looked at afterwards. Seats: does it matter who sits where? Parts: the final party with one trick taken away."""
import copy, json, sys
import arena as a
from arena import bo, party, SIM
cs = list(a.locked().values())
def rec():
    B = json.load(open(SIM + '/hall_of_fame/runs_levelup/scorecard_l3_run1.json'))['builds']; R = party._rows(); bo.START = 'best'; n, s = [], {}
    for x in ('Beornhard', 'Felix', 'Jackal', 'Sable'):
        r = B[x]['row']; n.append(r); s[r] = ({'build': B[x]['optimized']}, bo.choices_for(R[r], B[x]['optimized']))
    return n, s, R
def show(l, r): print(f"{l}: {r['median']:g} days (average {r['mean']} +/- {2*r['se']:.1f}); hits " + ', '.join(f"{k.split()[0]} {w['hits_in']}%" for k, w in r['who'].items()), flush=True)
def cut(c, feat=None, tech=None, small=False):
    c = copy.deepcopy(c)
    c['techniques'] = [t for t in c['techniques'] if t['name'] != tech and not (small and t['name'] == 'Battle Maneuver' and t['level'] == 1)]
    for t in c['techniques']: t['features'] = [f for f in t.get('features', ()) if f['name'] != feat]
    return c
if __name__ == '__main__':
    if sys.argv[1] == 'seats':
        n, s, R = rec()
        for i in range(4):
            o = [x for x in range(4) if x != i]; o = [o[0], i] + o[1:]
            show('Biscuits, second seat ' + cs[i]['charName'], a.play_party([cs[x] for x in o], 120, 0, 700_000))
            show('Record, second seat ' + n[i], a.play([n[x] for x in o], s, R, 120, 0, 700_000))
    else:
        for l, k in (('as locked', {}), ('no Ascended Blade', dict(feat='Ascended Blade')), ('no quick shots', dict(small=True)), ('no Spiderwebs', dict(tech='Spectral Spiderwebs')),
                     ('no Lifeline', dict(tech='Lifeline')), ('no Mind and Body Unbroken', dict(tech='Mind and Body Unbroken')), ('no Doubleshot', dict(tech='Doubleshot'))):
            show(l, a.play_party([cut(c, **k) for c in cs], 120, 0, 700_000))
