#!/usr/bin/env python3
"""One Scene at a glance, for the host.  python3 digest.py <game folder> <scene, counting from 1 over the whole story>"""
import collections, json, os, sys
g, n = sys.argv[1], int(sys.argv[2]); s = json.load(open(os.path.join(g, "state.json"))); L = [e for e in s["log"] if e["scene"] == n]
name = lambda w: s["seats"][w].get("character", w).split()[-1]
for e in L:
    k = e.get("kind")
    if k == "round": print(f"R{e['round']}", dict(zip([x.split()[-1] for x in e["hands"]], e["hands"].values())), end=" ")
    if k == "lead": print("LEAD", name(e["who"]), e["skill"], "match", e["match"], end=" ")
    if k == "flip" and not e.get("replaced"): print(f"| {name(e['who'])} good {e['good']} bad {e['bad']} -> {e['level']}", end=" ")
    if k == "flip" and e.get("replaced"): print(f"(swap -> {e['level']})", end=" ")
    if k == "result": print("=> ", ["FAIL", "ok", "EXCEL"][e["level"]])
    if k == "dry": print("DRY")
    if k in ("lose", "progress", "questdone", "handin", "deal", "friend", "xp", "buy", "swap", "item", "knack", "draw", "heal", "deny", "unprogress", "glory", "rally", "luck", "undeclare", "spend", "chapter"): print("   ", e["text"][:230])
got = collections.Counter()
for e in L:
    if e.get("kind") == "call": got[name(e["who"]), e["aspect"]] += e["gained"]
print("Calls:", ", ".join(f"{a} {b} {c}" for (a, b), c in got.items())); print("\nREMARKS")
for l in open(os.path.join(g, "remarks.jsonl")):
    e = json.loads(l)
    if e["scene"] == n: print(f"{e['who']} R{e['round']}: {e['text']}")
print("\nNOTES"); [print(f"{w}: {t}") for sc, w, t in s["notes"] if sc == n]; print("RECAP:", s["recap"])
