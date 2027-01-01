#!/usr/bin/env python3
"""Every circus game side by side.  python3 all_games.py"""
import collections, glob, json, os
here = os.path.dirname(os.path.abspath(__file__)); by = collections.defaultdict(lambda: collections.defaultdict(list)); tot = collections.Counter()
for g in sorted(glob.glob(os.path.join(here, "..", "games", "*circus*", "state.json"))):
    log = json.load(open(g))["log"]; rows = []; spot = None; first = None
    scenes = sorted({e["scene"] for e in log if e["scene"]}); over = any(e.get("kind") == "finish" for e in log)
    for s in scenes:
        L = [e for e in log if e["scene"] == s]; rounds = [e for e in L if e.get("kind") == "round"]
        if not rounds: continue
        d = int(rounds[0]["text"].split("Difficulty ")[1].split(":")[0]); goal = int(next(e["text"] for e in L if e.get("kind") == "scene").split("(")[1].split()[0])
        lv = [e["level"] for e in L if e.get("kind") == "result"]
        w = sum(bool(e.get("wounds")) for e in L); dry = sum(e.get("kind") == "dry" for e in L)
        rows.append((d, goal, len(rounds), dry, w, lv)); by[d, goal]["rounds"].append(len(rounds)); by[d, goal]["dry"].append(dry); by[d, goal]["wounds"].append(w); by[d, goal]["lv"] += lv
    print(os.path.basename(os.path.dirname(g)), "" if over else "(not finished)")
    for i, (d, h, r, dry, w, lv) in enumerate(rows, 1): print(f"   Scene {i}: Difficulty {d}, {h} Headway. {r} Rounds, {dry} dry, {w} Wounds. Spotlights {''.join('fSE'[x] for x in lv)}")
print()
for (d, h), v in sorted(by.items()):
    n = len(v["rounds"]); lv = v["lv"]
    print(f"Difficulty {d}, {h} Headway: {n} Scenes, {sum(v['rounds'])/n:.1f} Rounds, {sum(x > 0 for x in v['dry'])} with a dry Round, {sum(v['wounds'])/n:.1f} Wounds. Spotlights fail {lv.count(0)/len(lv):.0%}, succeed {lv.count(1)/len(lv):.0%}, Excel {lv.count(2)/len(lv):.0%}")
