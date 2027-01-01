#!/usr/bin/env python3
"""Count what happened in a finished game.  python3 count.py <game folder> [flagontales repo]

With the repo, it also runs the game's own simulation next to it, with characters who use their best
Skill as often as these ones did.
"""
import collections, json, os, random, re, sys
s = json.load(open(os.path.join(sys.argv[1], "state.json"))); log = s["log"]
name = lambda n: s["seats"][n].get("character", n)
print("Aspects: gained each Scene, and what each character could have")
for scene in range(1, s["scene"] + 1):
    got = collections.Counter(); which = collections.defaultdict(list)
    for e in log:
        if e.get("kind") == "call" and e["scene"] == scene: got[name(e["who"])] += e["gained"]; which[name(e["who"])].append(f"{e['aspect']} {e['gained']}")
    for n in s["seats"]:
        if n != "GM": print(f"  Scene {scene} {name(n):10} {got[name(n)]} of {sum(s['seats'][n]['aspects'].values())}: {', '.join(which[name(n)])}")
print("\nAgency at the start of each Round, and how the Spotlight went")
def chance(cards, need): return 1 - (min(13, max(0, need - 1)) / 13) ** cards
flips = {}; both = 1
what_if = []; best = {n: max(x["skills"].values()) for n, x in s["seats"].items() if n != "GM"}
uses = []; spent = collections.Counter(); hands = None; sup = collections.Counter(); calls = 0
for e in log:
    k = e.get("kind")
    if k == "round": hands = e["hands"]; goal = int(re.search(r"Difficulty (\d+)", e["text"])[1])
    if k in ("lead", "support"): uses.append(s["seats"][e["who"]]["skills"].get(e["skill"], 0) == best[e["who"]])
    if k == "lead": lead = e; first = None
    if k == "flip": flips[e["who"]] = {**flips.get(e["who"], {}), **e, "text": e["text"]} if e.get("replaced") else e
    if k == "result":
        for w, f in flips.items():
            if w != e["leader"]: sup[f["level"]] += 1
        what_if.append((e["leader"], dict(flips)))
        f = flips[e["leader"]]; cards = 1 + f["good"] - f["bad"]; text = f["text"]
        bonus = int(text.split(" + ")[1].split(" =")[0]); x = chance(cards, goal + 3 - bonus); w = chance(cards, goal - bonus); both *= x
        print(f"  {e['scene']}.{e['round']} {hands} total {sum(hands.values())}. {name(e['leader'])}: {cards} cards + {bonus}, {w:.0%} to succeed, {x:.0%} to Excel"); flips = {}
print(f"  All of them Excelling, given the Luck they had: {both:.0%}")
print(f"\nBest Skill used {sum(uses)} of {len(uses)} times. Supports: {sup[0]} failed, {sup[1]} succeeded, {sup[2]} Excelled")
print("\nThe same flips at other Difficulties: Supports as they fell, and the odds for the Spotlight")
for d in (12, 13, 14, 15):
    odds = []
    for leader, fl in what_if:
        f = fl[leader]; was = sum(x["level"] for w, x in fl.items() if w != leader)
        now = sum((x["total"] >= d) + (x["total"] >= d + 3) for w, x in fl.items() if w != leader)
        bonus = int(f["text"].split(" + ")[1].split(" =")[0]); net = f["good"] - f["bad"] - was + now
        up = lambda need: chance(1 + net, need - bonus) if net >= 0 else ((14 - max(1, need - bonus)) / 13) ** (1 - net)
        odds.append((up(d), up(d + 3)))
    print(f"  {d}: fails {1 - sum(a for a, _ in odds) / len(odds):.0%}, succeeds {sum(a - b for a, b in odds) / len(odds):.0%}, Excels {sum(b for _, b in odds) / len(odds):.0%}")
if len(sys.argv) > 2:
    sys.path.insert(0, os.path.join(sys.argv[2], "scripts")); import agency_sim, inspect
    src = inspect.getsource(agency_sim.scene_stats)
    for share in (0.6, 0.83):
        new = src.replace("rng.random() < 0.6 else", f"rng.random() < {share} else"); assert share == 0.6 or new != src
        exec(new, agency_sim.__dict__)
        for d in (12, 13, 14, 15):
            r = agency_sim.scene_stats(chapter=2, difficulty=d, scenes=6000)
            lv = [x for l in r["logs"] for _, x in l]; done3 = sum(sum(x for _, x in l[:3]) >= 6 for l in r["logs"]) / 6000
            led = [x for l in r["logs"] for w, x in l if w is not None]
            print(f"  simulation, best Skill {share:.0%}, Difficulty {d}: succeeds {r['success']:.0%}, Excels {sum(x == 2 for x in led) / len(led):.0%}, 6 Headway in 3 Rounds {done3:.0%}, in 5 {r['headway'][6]:.0%}, dry {r['dry']:.0%}")
print("\nThe whole game")
lv = [e["level"] for e in log if e.get("kind") == "result"]; per = collections.Counter(e["scene"] for e in log if e.get("kind") == "round")
print(f"  Spotlights: {lv.count(0)} failed, {lv.count(1)} succeeded, {lv.count(2)} Excelled. Rounds: {list(per.values())}. Dry Rounds: {[(e['scene'], e['round']) for e in log if e.get('kind') == 'dry']}")
print(f"  Wounds: {[(name(e['target']), e['scene'], e['round']) for e in log if e.get('wounds')]}. Out: {[(name(e['target']), e['scene']) for e in log if e.get('kind') == 'lose' and 'OUT OF' in e['text']]}")
print("  Led:", dict(collections.Counter(name(e["leader"]) for e in log if e.get("kind") == "result")), " Bids:", sum(e.get("kind") == "bid" for e in log), " Breathers:", sum(e.get("kind") == "breathe" for e in log))
