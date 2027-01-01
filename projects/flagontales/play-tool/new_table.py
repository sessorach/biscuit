#!/usr/bin/env python3
"""Set out a Flagon Tales table.

    python3 new_table.py <new folder> <flagontales repo> <party.json> <adventure.md> [--seed 1] [--difficulty 14] [--headway 7] Figroll=Browndog ...

Copies the rules in (without the notes on where each one came from), and writes a sheet for everybody
with the rulebook's own text for their Aspects and Knacks.
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from table import new_deck, SKILLS, SUITS

args = sys.argv[1:]
seed = 1
numbers = {"DIFFICULTY": "14", "HEADWAY": "7"}
for flag in numbers:
    if "--" + flag.lower() in args: i = args.index("--" + flag.lower()); numbers[flag] = args[i + 1]; del args[i:i + 2]
if "--seed" in args: i = args.index("--seed"); seed = int(args[i + 1]); del args[i:i + 2]
folder, repo, party_file, adventure, *seats = args
if os.path.exists(folder): sys.exit("that folder's already there")
for d in ("rules", "sheets"): os.makedirs(os.path.join(folder, d))
read = lambda p: open(os.path.join(repo, p)).read()
party = json.load(open(party_file))

def player_text(t):
    t = re.split(r"\n## (?:Where these rules came from|What changed)", t)[0]
    t = re.sub(r"\n\*Draft \d.*?\*\n", "\n", t)
    return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t).strip() + "\n"

def entry(text, name):
    m = re.search(rf"\n### {re.escape(name)}\n(.*?)(?=\n##|\Z)", text, re.S)
    if not m: sys.exit(f"{name} isn't in the rulebook")
    return f"### {name}\n{m[1].strip()}\n"

for f in ("01-spotlight-and-agency", "02-cards-in-hand", "03-skills", "04-results-of-the-round", "06-stamina-willpower-and-wounds"):
    open(os.path.join(folder, "rules", f[3:] + ".md"), "w").write(player_text(read(f"rulebook/{f}.md")))
aspects, knacks = player_text(read("rulebook/05-aspects.md")), player_text(read("rulebook/knacks.md"))
open(os.path.join(folder, "rules", "aspects.md"), "w").write(aspects)
guide = player_text(read("design/gm-guide.md"))
guide = "\n## ".join(p for p in guide.split("\n## ") if p.split("\n")[0] in ("What the game expects", "Setting up a Scene", "Running Rounds", "Aspects", "Stamina, Willpower and Wounds"))
open(os.path.join(folder, "rules", "gm-guide.md"), "w").write("## " + guide)
open(os.path.join(folder, "rules", "adventure.md"), "w").write(re.sub("DIFFICULTY|HEADWAY", lambda m: numbers[m[0]], open(adventure).read()))

limit = {"GM": 60}
state = {"seats": {"GM": {"used": 0, "limit": 110, "read": 0, "seen_dry": None, "hand": [], "seen": None}}, "log": [], "calls": [], "asks": [], "tick": 0,
         "scene": 0, "goal": 0, "headway": 0, "inscene": False, "over": False, "discard": [],
         "round": {"n": 0, "phase": "start", "difficulty": 12, "pref": {}, "bids": {}, "lead": None, "acted": [], "luck": {}, "luck_from_support": 0, "version": 0, "spoke": []}}
for s in seats:
    who, name = s.split("="); c = party[name]
    state["seats"][who] = {"character": name, "skills": c["skills"], "aspects": c["aspects"], "called": {}, "hand": [], "out": False, "flip": None, "seen": None,
                           "stamina": {"now": 7, "max": 7}, "willpower": {"now": 7, "max": 7}, "read": 0, "used": 0, "limit": 110}
    sheet = [f"# {name} ({c['pronoun']})", c["about"], "**Skills:** " + ", ".join(f"{k} {v} ({SUITS[SKILLS[k]]})" for k, v in c["skills"].items()) + ". Everything else is 0.",
             f"**Item:** {c['item']}", "**Aspects** (X is your Level, and that's also the most Agency it can give you each Scene)"]
    sheet += [entry(aspects, a) + f"\nYour Level: {n}" for a, n in c["aspects"].items()]
    sheet += ["**Knacks**"] + [entry(knacks, k) + (f"\nYours: {note}" if note else "") for k, note in c["knacks"].items()]
    open(os.path.join(folder, "sheets", name + ".md"), "w").write("\n\n".join(sheet) + "\n")
rng = random.Random(seed); deck = new_deck(); rng.shuffle(deck)
state.update(deck=deck, rng=rng.getstate(), seed=seed)
json.dump(state, open(os.path.join(folder, "state.json"), "w"))
print("Table's ready in", folder)
