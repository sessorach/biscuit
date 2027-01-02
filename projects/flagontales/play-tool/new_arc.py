#!/usr/bin/env python3
"""Set out a table for a story that runs over several sessions.

    python3 new_arc.py <game folder> <flagontales repo> [--seed 1] Figroll Snap Oatcake Jaffa

The folder needs characters/<player>.json for everybody (prompts/build.md has the shape). Checks each one's sums and
requirements, copies the rules in without the notes on where they came from, and writes state.json.
session.py hands out the instructions for each Scene.
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from table import new_deck, SKILLS

args = sys.argv[1:]; seed = 1
if "--seed" in args: i = args.index("--seed"); seed = int(args[i + 1]); del args[i:i + 2]
folder, repo, *players = args
os.makedirs(os.path.join(folder, "rules"), exist_ok=True)
read = lambda p: open(os.path.join(repo, p)).read()

def player_text(t):
    t = re.split(r"\n## (?:Where these rules came from|What changed)", t)[0]
    t = re.sub(r"\n\*Draft \d.*?\*\n", "\n", t)
    return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t).strip() + "\n"

pages = {"spotlight-and-agency": "01-spotlight-and-agency", "cards-in-hand": "02-cards-in-hand", "skills": "03-skills", "results-of-the-round": "04-results-of-the-round",
         "aspects": "05-aspects", "stamina-willpower-and-wounds": "06-stamina-willpower-and-wounds", "making-a-character": "07-making-a-character", "quests": "08-quests", "knacks": "knacks", "items": "items"}
for to, f in pages.items(): open(os.path.join(folder, "rules", to + ".md"), "w").write(player_text(read(f"rulebook/{f}.md")))
guide, _, secret = player_text(read("design/gm-guide.md")).partition("\n## Secret Quests")
open(os.path.join(folder, "rules", "gm-guide.md"), "w").write(guide)
open(os.path.join(folder, "rules", "gm-quests.md"), "w").write("## Secret Quests" + secret)

knacks = read("rulebook/knacks.md"); aspects = read("rulebook/05-aspects.md")
state = {"seats": {"GM": {"used": 0, "limit": 90, "read": 0, "seen_dry": None, "hand": [], "seen": None}}, "log": [], "calls": [], "asks": [], "tick": 0,
         "scene": 0, "goal": 0, "headway": 0, "inscene": False, "over": False, "discard": [], "plain_replace": True, "dry_gain": 2,
         "round": {"n": 0, "phase": "start", "difficulty": 14, "pref": {}, "bids": {}, "lead": None, "acted": [], "luck": {}, "luck_from_support": 0, "version": 0, "spoke": []}}
for who in players:
    c = json.load(open(os.path.join(folder, "characters", who + ".json"))); cost = sum(v * (v + 1) // 2 for v in c["skills"].values()) + 5 * (sum(c["aspects"].values()) - 3)
    assert set(c["skills"]) <= set(SKILLS), c["skills"]
    for a in c["aspects"]: assert f"\n### {a.split(' (')[0]}\n" in aspects, a
    for k in c["knacks"]:
        text = re.search(rf"\n### {re.escape(k)}\n(.*?)(?=\n##|\Z)", knacks, re.S)[1]; cost += 2 * int(re.search(r"Level (\d)", text)[1])
        print(f"  {c['name']}: {k} needs {text.split('Requires:')[-1].strip()}")
    print(f"{who} plays {c['name']}: {cost} Experience spent, {35 - cost} left"); assert cost <= 35
    state["seats"][who] = {"character": c["name"], **{k: c[k] for k in ("pronoun", "about", "skills", "aspects", "aspect_notes", "knacks", "items")}, "xp": 35 - cost, "called": {}, "hand": [],
                           "out": False, "flip": None, "seen": None, "stamina": {"now": 7, "max": 7}, "willpower": {"now": 7, "max": 7}, "read": 0, "used": 0, "limit": 90}
rng = random.Random(seed); deck = new_deck(); rng.shuffle(deck)
state.update(deck=deck, rng=rng.getstate(), seed=seed)
json.dump(state, open(os.path.join(folder, "state.json"), "w")); open(os.path.join(folder, "remarks.jsonl"), "a").close()
print("Table's ready in", folder)
