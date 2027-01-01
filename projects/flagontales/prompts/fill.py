#!/usr/bin/env python3
"""Fill in what everybody's told for one game.  python3 fill.py <game folder> <difficulty> <headway> ["- a house rule" ...]"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); folder, d, h, *rules = sys.argv[1:]
house = ("## House rules tonight\n\nThese win if the book says something else.\n\n" + "\n".join(rules) + "\n\n") if rules else ""
for f in ("gm.md", "player.md"):
    t = open(os.path.join(here, f)).read().replace("HOUSE\n", house).replace("DIFF", d).replace("HEAD", h).replace("TABLE", os.path.abspath(folder))
    open(os.path.join(folder, f), "w").write(t)
