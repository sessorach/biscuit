#!/usr/bin/env python3
"""The game's simulation with players who use their best Skill as often as the Biscuits do (83%), for a few
ways to make a Scene harder.  python3 options.py <flagontales repo>"""
import inspect, os, sys
sys.path.insert(0, os.path.join(sys.argv[1], "scripts")); import agency_sim
N = 4000
base = inspect.getsource(agency_sim.scene_stats)
def patch(src, a, b): assert a in src, a; return src.replace(a, b)
src = patch(base, "rng.random() < 0.6 else", "rng.random() < 0.83 else")
one = patch(src, "good_luck += (total >= difficulty) + (total >= difficulty + EXCEL)", "good_luck += total >= difficulty")
excel5 = patch(src, "log.append((lead, (total >= difficulty) + (total >= difficulty + EXCEL)))", "log.append((lead, (total >= difficulty) + (total >= difficulty + 5)))")
def run(name, code, goal, **o):
    exec(code, agency_sim.__dict__); r = agency_sim.scene_stats(chapter=2, scenes=N, **o)
    led = [x for l in r["logs"] for w, x in l if w is not None]; by = lambda n: sum(sum(x for _, x in l[:n]) >= goal for l in r["logs"]) / N
    print(f"{name:52} fails {led.count(0)/len(led):4.0%} succeeds {led.count(1)/len(led):4.0%} Excels {led.count(2)/len(led):4.0%} | done by Round 3 {by(3):4.0%}, 4 {by(4):4.0%}, 5 {by(5):4.0%} | dry {r['dry']:.0%}")
for d in (12, 13, 14): run(f"Difficulty {d}", src, 6, difficulty=d)
for d in (12, 13): run(f"Difficulty {d}, 7 Headway", src, 7, difficulty=d); run(f"Difficulty {d}, 8 Headway", src, 8, difficulty=d)
for d in (12, 13, 14): run(f"Difficulty {d}, a Support is 1 Good Luck at most", one, 6, difficulty=d)
for d in (12, 13, 14): run(f"Difficulty {d}, Excel the Spotlight at 5 over", excel5, 6, difficulty=d)
