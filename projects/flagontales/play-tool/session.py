#!/usr/bin/env python3
"""Write everybody's instructions for the next Scene.  python3 session.py <game folder> <session> <scene> [house rules file]"""
import json, os, shutil, sys
here = os.path.dirname(os.path.abspath(__file__)); folder, ses, sc = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
house = open(sys.argv[4]).read() if len(sys.argv) > 4 else ""
arc = os.path.join(here, "..", "arc")
shutil.copy(os.path.join(arc, "README.md"), os.path.join(folder, "rules", "arc.md")); shutil.copy(os.path.join(arc, f"session-{ses}.md"), os.path.join(folder, "rules", "adventure.md"))
first, last = (ses, sc) == ("1", "1"), sc == "4"
for who in ("gm", "player"):
    t = open(os.path.join(here, "..", "prompts", f"arc-{who}.md")).read()
    for tag, keep in (("FIRST", first), ("LATER", not first), ("OPENER", sc == "1"), ("CLOSER", last and ses != "4"), ("MIDDLE", not last), ("END", (ses, sc) == ("4", "4"))):
        out = []; on = True
        for line in t.split("\n"):
            if line == f"<{tag}>": on = keep
            elif line == f"</{tag}>": on = True
            elif on: out.append(line)
        t = "\n".join(out)
    t = t.replace("HOUSE", house.strip()).replace("TABLE", folder).replace("SESSIONNUMBER", ses).replace("SCENENUMBER", sc)
    open(os.path.join(folder, who + ".md"), "w").write(t)

p = os.path.join(folder, "state.json"); s = json.load(open(p))
for x in s["seats"].values(): x["noted"] = "fresh"
json.dump(s, open(p, "w"))
