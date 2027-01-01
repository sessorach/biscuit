#!/usr/bin/env python3
"""Bots play whole evenings, to see that nothing hangs and no cards go missing.  python3 test_table.py <flagontales repo> [games]"""
import os, random, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from table import Table, Oops
repo, games = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 30
WHO = {"Figroll": "Browndog", "Snap": "Jackal", "Oatcake": "Beornhard", "Jaffa": "Ashley"}
seen = {}
for g in range(games):
    d = os.path.join(tempfile.mkdtemp(), "t"); rng = random.Random(g)
    subprocess.run([sys.executable, here + "/new_table.py", d, repo, here + "/../party.json", here + "/../barn.md", "--seed", str(g), *[f"{k}={v}" for k, v in WHO.items()]], check=True, stdout=subprocess.DEVNULL)
    def go(me, *acts):
        with Table(d, me) as t:
            for a in acts:
                if a == "wait": t.settle()
                else: t.act("help_ " + a[5:] if a.startswith("help ") else a)
            s = t.s; assert len(s["deck"]) + len(s["discard"]) + sum(len(x["hand"]) for x in s["seats"].values()) == 54, "cards went missing"
    def need(me):
        with Table(d, me) as t: return t.needed(), t.s
    go("GM", "open hello"); rounds = 0
    for step in range(4000):
        moved = False
        for me in ["GM", *WHO]:
            why, s = need(me)
            if not why: continue
            moved = True; r = s["round"]; seat = s["seats"][me]
            if s["over"]: break
            if me == "GM":
                if "3 Agency" in why:
                    go(me, "breather stamina")
                    _, s = need(me)
                    if max(len(x["hand"]) for x in s["seats"].values()) < 3 and any(not s["seats"][n]["out"] for n in WHO): go(me, "rally " + next(n for n in WHO if not s["seats"][n]["out"]))
                elif r["phase"] == "open": go(me, "scene 6 x", "round 12 x")
                else:
                    last = [e for e in s["log"] if e.get("kind") in ("result", "dry")][-1]
                    acts = [f"lose {last['leader']} {3 - last['level']} {rng.choice(['stamina', 'willpower'])}"] if last["kind"] == "result" else []
                    everyone_out = all(s["seats"][n]["out"] for n in WHO)
                    if s["headway"] >= 6 or r["n"] >= 8 or everyone_out: acts += ["endscene x"] + (["finish x"] if s["scene"] == 4 else ["break recap", "open so?"] if s["scene"] == 2 else ["open so?"])
                    else: acts += ["round 12 x"]
                    go(me, *acts)
                    if "round 12 x" in acts:
                        _, s2 = need(me)
                        if all(s2["seats"][n]["out"] for n in WHO): go(me, "headway 0") or None
                        if all(s2["seats"][n]["out"] for n in WHO):
                            with Table(d, "GM") as t: t.s["round"]["phase"] = "resolve"
            elif "out of the Scene" in why: go(me, *(["glory"] if not seat.get("risk") and rng.random() < .5 else []), "wait")
            elif "asked everyone" in why: go(me, "talk hi", "wait")
            elif "New Round" in why: go(me, rng.choice(["want me", "help you"]), "wait")
            elif "all want" in why:
                spare = len(seat["hand"]) - 3 - len(r["bids"].get(me, []))
                free = [c for c in seat["hand"] if c not in r["bids"].get(me, [])]
                best = max((len(b) for n, b in r["bids"].items() if n != me), default=-1)
                if len(seat["hand"]) >= 3 and len(r["bids"].get(me, [])) > best >= 0 and rng.random() < .5: go(me, "lead Strength with " + " ".join(free[:3]) + " : x", "wait")
                elif spare > 0 and rng.random() < .5: go(me, "bid " + free[0], "wait")
                else: go(me, "help fine", "wait")
            elif "yours" in why or "Nobody" in why:
                if len(seat["hand"]) >= 3: 
                    if "Nobody" in why: go(me, "want ok")
                    bid = r["bids"].get(me, []); free = [c for c in seat["hand"] if c not in bid]
                    try: go(me, "lead Lore with " + " ".join(free[:3]) + " : x", "wait")
                    except Oops: go(me, "help ok")
                else: go(me, "help can't", "wait")
            elif "Spotlight. support" in why:
                a = rng.choice([x for x in seat["aspects"]]); go(me, "support Magic good 1 because test : x", f"ifwin: call {a} : x", "wait")
            elif "flip, then" in why:
                go(me, "flip bad 1 because x"); _, s = need(me); h = s["seats"][me]["hand"]; go(me, *(["replace " + h[0]] if h else []), "wait")
            else: raise SystemExit(why)
        if s["over"]: break
        assert moved, f"game {g} hung: {s['round']}"
    else: raise SystemExit(f"game {g} never ended")
    for e in s["log"]: seen[e.get("kind")] = seen.get(e.get("kind"), 0) + 1
    shutil.rmtree(os.path.dirname(d))
print(f"{games} games, nothing hung and every card's accounted for.\n", seen)
