#!/usr/bin/env python3
"""Turn a finished game into a page to read.  python3 story.py <game folder> "<title>" "<line under it>" """
import json, os, sys
G = sys.argv[1]; s = json.load(open(os.path.join(G, "state.json"))); said = {}
for l in open(os.path.join(G, "remarks.jsonl")): e = json.loads(l); said.setdefault(e["log"], []).append(e)
barn = "barn" in G
credit = ("From [an adventure by SDGibson](../../barn.md), CC BY-SA 3.0," if barn else "From [The Lennox Family Amazing Circus](../../circus.md) by Michael Solander, CC BY-SA 4.0,") + " and this is shared under the same license."
out = [f"# {sys.argv[2]}\n\n*{sys.argv[3]} Every line from the table, in order. What they said in private is indented. {credit}*\n"]
private = lambda i: [f"> *{r['who']}, privately:* {r['text']}\n" for r in said.get(i, [])]
for i, e in enumerate(s["log"]):
    out += private(i); t, k = e["text"], e.get("kind")
    if k == "scene": t = "## " + t.strip("= ")
    elif k == "round": head, _, rest = t[4:].partition(":"); t = f"### {head}\n\n{rest.strip()}"
    elif k in ("flip", "result", "lose"): t = f"*{t}*"
    out.append(t + "\n")
for i in sorted(said):
    if i >= len(s["log"]): out += private(i)
open(os.path.join(G, "STORY.md"), "w").write("\n".join(out))
