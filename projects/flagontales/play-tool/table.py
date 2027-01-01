#!/usr/bin/env python3
"""A table for Flagon Tales: one shared deck, private hands, and a log everybody sees.

    python3 table.py <game folder> <your name> "action" "action" ...

It deals, adds up, and keeps track of Agency, Headway, Stamina, Willpower and each Aspect's limit.
It never reminds anybody about an Aspect or a Knack they forgot. See README.md.
"""
import fcntl, json, os, random, re, sys, time

HELP = """EVERYBODY
  look                       the table and your hand
  talk <words>               say something to everyone, in or out of character
  say <remark>               private, for the people who made this
  rules [chapter]            the rulebook. No chapter lists them
  sheet [name]               a character sheet
  ask <name> <question>      interrupts them. GM works too. Then wait
  answer <name> <words>      answers their question
  note <words>               a note to yourself for the second half. story reads it back, with the GM's recap
  wait                       ends your bit and hangs on till you're needed

PLAYERS, each Round
  want <why>                 you'd like the Spotlight
  help <what you think>      you'd rather Support. You can switch between want and help
  bid 4D 9H                  offer extra cards for the Spotlight if somebody else wants it too
  lead Strength with 4D 9H 2C : what you do
  support Magic burn 2H : how you help                 flips straight away
  flip burn 2H good 1 because Signature Move           the Spotlight's flip, once everyone else has gone
  replace KS                 swap a card from your hand in for the one you just flipped
  call Rage : how it fits    Call an Aspect. ifwin: or ifexcel: in front only does it if your flip did
  breathe <how>              Catch Your Breath and gain 1 Agency
  spend 4D because <why>     a Knack or item that costs Agency
  takeback 6D because On a Roll
  prevent 1 stamina because Tough It Out               takes that much off your last loss, even if the next Round's started
  glory                      Death or Glory!
Both support and flip also take: good 1, bad 1, plus 1

GM
  open <words>               set something up, and let everybody say one thing before you carry on
  scene 6 <name>             a new Scene that takes 6 Headway. Cards are dealt
  round 12 <what's happening>    a new Round at Difficulty 12
  lose Snap 2 stamina        or willpower. Use player or character names
  luck Snap bad 1 because <why>     on their next flip this Round
  deny Snap Rage because <why>      takes back what that Call just gained
  breather stamina           nobody can Spotlight: everybody gains 1 Agency and loses 1 stamina or willpower
  rally Snap                 up to 3 Agency, if still nobody can
  headway 1                  change it by hand (or -1)
  endscene <how it ended>
  break <the story so far>   half time, between Scenes. Everybody leaves themselves a note
  finish <how it ended>"""

WINDFALL = {"Gambler", "Distaste", "Inquisitive", "Kind Heart", "Perfectionist", "Higher Purpose", "Bravado", "Heroism"}
SUITS = {"C": "Clubs", "H": "Hearts", "D": "Diamonds", "S": "Spades"}
SKILLS = {s: k for k, names in {"C": "Strength Agility Grit Daring", "H": "Persuasion Charm Presence Intuition",
          "D": "Stealth Cunning Tinkering Trickery", "S": "Lore Magic Survival Profession"}.items() for s in names.split()}
FACES = {"A": 1, "J": 11, "Q": 12, "K": 13}


class Oops(Exception): pass


def value(card): return 13 if card.startswith("JK") else FACES.get(card[:-1]) or int(card[:-1])
def suit(card): return None if card.startswith("JK") else card[-1]
def new_deck(): return [r + s for s in "CHDS" for r in ["A", *map(str, range(2, 11)), "J", "Q", "K"]] + ["JK1", "JK2"]


class Table:
    def __init__(self, folder, me):
        self.dir, self.me = folder, me
        self.lock = open(os.path.join(folder, "lock"), "w")

    def __enter__(self):
        fcntl.flock(self.lock, fcntl.LOCK_EX)
        self.s = json.load(open(os.path.join(self.dir, "state.json")))
        self.rng = random.Random(); st = self.s["rng"]; self.rng.setstate((st[0], tuple(st[1]), st[2]))
        return self

    def __exit__(self, *_):
        self.s["rng"] = self.rng.getstate()
        tmp = os.path.join(self.dir, "state.tmp")
        json.dump(self.s, open(tmp, "w")); os.replace(tmp, os.path.join(self.dir, "state.json"))
        fcntl.flock(self.lock, fcntl.LOCK_UN)

    # --- basics
    def players(self): return [n for n in self.s["seats"] if n != "GM"]
    def here(self): return [n for n in self.players() if not self.s["seats"][n]["out"]]
    def seat(self, n=None): return self.s["seats"][n or self.me]
    def char(self, n): return self.seat(n)["character"] if n != "GM" else "GM"

    def find(self, word):
        for n in self.s["seats"]:
            if word.lower() in (n.lower(), self.char(n).lower()): return n
        raise Oops(f"nobody here called {word}")

    def log(self, text, **data):
        r = self.s["round"]
        self.s["log"].append({"t": round(time.time()), "who": self.me, "scene": self.s["scene"], "round": r["n"], "text": text, **data})

    def remark(self, text):
        with open(os.path.join(self.dir, "remarks.jsonl"), "a") as f:
            f.write(json.dumps({"who": self.me, "character": self.char(self.me), "scene": self.s["scene"],
                                "round": self.s["round"]["n"], "log": len(self.s["log"]), "text": text}) + "\n")

    def draw(self):
        if not self.s["deck"]:
            self.s["deck"], self.s["discard"] = self.s["discard"], []
            self.rng.shuffle(self.s["deck"]); self.log("(The deck ran out, so the discards get shuffled.)")
        return self.s["deck"].pop()

    def gain(self, n, count):
        got = [self.draw() for _ in range(count)]
        self.seat(n)["hand"] += got
        return got

    def take(self, n, words):
        hand, out = self.seat(n)["hand"], []
        for w in words:
            w = w.upper().strip(",")
            match = next((c for c in hand if c == w or (w in ("JK", "JOKER") and c.startswith("JK"))), None)
            if not match:
                hand += out; raise Oops(f"you don't have {w}. Your hand: {' '.join(hand) or 'empty'}")
            hand.remove(match); out.append(match)
        return out

    def need(self, ok, why):
        if not ok: raise Oops(why)

    # --- parsing "Magic burn 2H good 1 : text"
    def options(self, text):
        head, _, story = text.partition(":")
        head, _, why = head.partition(" because ")
        if head.startswith("because "): head, why = "", head[8:]
        o = {"cards": [], "with": [], "good": 0, "bad": 0, "plus": 0, "story": story.strip(), "why": why.strip(), "name": []}
        words, mode = head.split(), "name"
        i = 0
        while i < len(words):
            w = words[i].lower()
            if w in ("good", "bad", "plus"):
                self.need(i + 1 < len(words) and words[i + 1].isdigit(), f"{w} needs a number, like {w} 1")
                o[w] += int(words[i + 1]); i += 2; continue
            if w == "burn": mode = "cards"
            elif w == "with": mode = "with"
            else: o[mode].append(words[i])
            i += 1
        return o

    def flip(self, ranks, plus, good, bad, notes):
        seat, r = self.seat(), self.s["round"]
        gm = r["luck"].pop(self.me, [])
        for kind, count, why in gm:
            if kind == "good": good += count
            else: bad += count
            notes.append(f"{kind} {count} from the GM: {why}")
        net, cards = good - bad, []
        while len(cards) < 1 + abs(net):
            c = self.draw()
            if c.startswith("JK"):
                seat["hand"].append(c); self.log(f"{self.char(self.me)} flips a Joker, and keeps it.")
            else: cards.append(c)
        self.s["discard"] += cards
        best = (max if net >= 0 else min)(cards, key=value)
        seat["flip"] = {"card": best, "bonus": ranks + plus, "ranks": ranks, "replaced": False, "done": False, "lead": r["lead"] == self.me}
        luck = f"Good Luck {net}" if net > 0 else f"Bad Luck {-net}" if net < 0 else "no Luck"
        self.show_flip(f"flips {' '.join(cards)} ({luck}{'; ' + '; '.join(notes) if notes else ''})", good=good, bad=bad)

    def total(self, n):
        f = self.seat(n)["flip"]; return value(f["card"]) + f["bonus"]

    def level(self, n):
        t, d = self.total(n), self.s["round"]["difficulty"]
        best = 1 if self.s.get("plain_replace") and self.seat(n)["flip"]["replaced"] else 2  # a test rule: a card from your hand can't Excel
        return min(best, 2 if t >= d + 3 else 1 if t >= d else 0)

    def show_flip(self, what, **data):
        f = self.seat()["flip"]
        self.log(f"{self.char(self.me)} {what}: {value(f['card'])} + {f['bonus']} = {self.total(self.me)} against {self.s['round']['difficulty']}. "
                 f"{['Fails', 'Succeeds', 'EXCELS'][self.level(self.me)]}.", kind="flip", level=self.level(self.me), total=self.total(self.me), **data)

    def settle(self):
        """Your flip stands."""
        f = self.seat().get("flip") if self.me != "GM" else None
        if not f or f["done"]: return
        f["done"] = True
        r, lv = self.s["round"], self.level(self.me)
        if f["lead"]:
            self.s["headway"] += lv; r["phase"] = "resolve"
            self.log(f"The Spotlight {['fails', 'succeeds', 'EXCELS'][lv]}. Headway {self.s['headway']} of {self.s['goal']}.", kind="result", level=lv, leader=self.me)
        else:
            r["luck_from_support"] += lv
            if lv == 0 and self.char(self.me) == "Beornhard": r["moral"] = 1; self.log("Moral Support: the Spotlight gets +1.", kind="moral")

    # --- actions
    def act(self, text):
        m = re.match(r"(ifwin|ifexcel)\s*:\s*(.*)", text, re.S)
        if m:
            f = self.seat().get("flip")
            self.need(f, "you haven't flipped yet")
            if self.level(self.me) < (1 if m[1] == "ifwin" else 2): return f"({m[1]} didn't happen, so skipped: {m[2][:40]})"
            return self.act(m[2])
        verb, _, rest = text.strip().partition(" ")
        fn = getattr(self, "do_" + verb.lower(), None)
        self.need(fn, f"no action called '{verb}'. Try help")
        self.s["calls"].append([self.me, verb])
        return fn(rest.strip())

    def gm_only(self): self.need(self.me == "GM", "only the GM does that")
    def player_only(self): self.need(self.me != "GM", "that's for the players")

    def do_help(self, _): return HELP
    def do_look(self, _): return self.page()
    def do_say(self, text): self.remark(text); return "(noted)"

    def do_rules(self, name):
        d = os.path.join(self.dir, "rules"); files = sorted(os.listdir(d))
        if not name: return "Chapters: " + ", ".join(f[:-3] for f in files)
        hit = next((f for f in files if name.lower() in f.lower()), None)
        self.need(hit, "no such chapter. " + ", ".join(f[:-3] for f in files))
        return open(os.path.join(d, hit)).read()

    def do_sheet(self, name):
        return open(os.path.join(self.dir, "sheets", self.char(self.find(name or self.me)) + ".md")).read()

    def do_talk(self, text):
        self.log(f"{self.char(self.me)}: {text}", kind="talk")
        r = self.s["round"]
        if self.me != "GM":
            if r["phase"] == "open": r["spoke"].append(self.me)
            if r["phase"] == "plan": r["version"] += 1
        else: self.answered()

    def answered(self):
        """Whatever the GM says to everybody counts as an answer, so nobody's left hanging."""
        for q in [q for q in self.s["asks"] if q["to"] == "GM"]:
            self.s["asks"].remove(q); self.seat(q["from"]).update(awaiting=None, asked=True)

    def do_ask(self, text):
        who, _, q = text.partition(" "); who = self.find(who)
        self.log(f"{self.char(self.me)} asks {self.char(who)}: {q}", kind="ask")
        self.s["asks"].append({"from": self.me, "to": who}); self.seat()["awaiting"] = who

    def do_answer(self, text):
        who, _, a = text.partition(" "); who = self.find(who)
        self.s["asks"] = [q for q in self.s["asks"] if not (q["from"] == who and q["to"] == self.me)]
        if self.seat(who).get("awaiting") == self.me: self.seat(who).update(awaiting=None, asked=True)
        self.log(f"{self.char(self.me)} answers {self.char(who)}: {a}", kind="talk")

    def prefer(self, pref, text):
        self.player_only(); r = self.s["round"]
        self.need(r["phase"] == "plan", "the party isn't choosing a Spotlight right now")
        r["pref"][self.me] = pref; r["version"] += 1
        if pref == "help": r["bids"].pop(self.me, None)
        self.log(f"{self.char(self.me)} {'wants the Spotlight' if pref == 'want' else 'would rather Support'}: {text}", kind=pref)
    def do_want(self, text): self.prefer("want", text)
    def do_help_(self, text): self.prefer("help", text)

    def do_bid(self, text):
        self.player_only(); r = self.s["round"]
        self.need(r["phase"] == "plan", "nothing to bid on right now")
        cards = self.take(self.me, text.split()); self.seat()["hand"] += cards
        self.need(len(self.seat()["hand"]) - len(cards) - len(r["bids"].get(self.me, [])) >= 3, "you'd need 3 left over to Spotlight")
        had = r["bids"].setdefault(self.me, [])
        self.need(not set(cards) & set(had), "those are already in your bid"); had += cards
        r["pref"][self.me] = "want"; r["version"] += 1
        self.log(f"{self.char(self.me)} bids {len(had)} Agency for the Spotlight.", kind="bid", amount=len(had))

    def rank(self, o):
        name = " ".join(o["name"]).title(); skills = self.seat()["skills"]
        self.need(name in SKILLS, f"'{name}' isn't a Skill. " + ", ".join(SKILLS))
        return name, skills.get(name, 0)

    def do_lead(self, text):
        self.player_only(); r = self.s["round"]
        self.need(r["phase"] == "plan", "somebody's already leading" if r["lead"] else "not now")
        waiting = [self.char(n) for n in self.here() if n not in r["pref"]]
        self.need(not waiting, f"hear everybody out first. Still waiting on {', '.join(waiting)}")
        self.need(not self.seat()["out"], "you're out of the Scene")
        rivals = [n for n in self.here() if n != self.me and r["pref"][n] == "want"]
        mine = r["bids"].get(self.me, [])
        for n in rivals:
            self.need(len(mine) > len(r["bids"].get(n, [])) and r["bids"].get(n) is not None,
                      f"{self.char(n)} still wants it too. Talk it over, or bid. Somebody has to say help to back down")
        o = self.options(text); name, ranks = self.rank(o)
        self.need(len(o["with"]) == 3, "say which 3 cards: lead Strength with 4D 9H 2C : what you do")
        self.need(not {w.upper() for w in o["with"]} & set(mine), "those cards are in your bid")
        before = len(self.seat()["hand"])
        paid = self.take(self.me, o["with"]); burned = self.take(self.me, mine)
        self.s["discard"] += paid + burned
        match = sum(suit(c) in (None, SKILLS[name]) for c in paid)
        for n, c in list(r.get("declared", {}).items()):
            if n != self.me:
                back = [x for x in c["cards"] if x in self.seat(n)["hand"]]
                for x in back: self.seat(n)["hand"].remove(x)
                self.s["discard"] += back; self.seat(n)["called"][c["name"]] -= len(c["cards"])
                self.log(f"{self.char(n)} didn't get the Spotlight, so {c['name']} doesn't count, and its Agency goes back.", kind="undeclare", target=n)
        r.update(lead=self.me, phase="support", leadskill=name, leadranks=ranks, match=match, bidluck=len(burned))
        self.log(f"{self.char(self.me)} takes the SPOTLIGHT with {name} {ranks}, paying {' '.join(paid)} (+{match} for matching {SUITS[SKILLS[name]]})"
                 f"{', and Burns a bid of ' + str(len(burned)) if burned else ''}: {o['story']}", kind="lead", skill=name, match=match, had=before)

    def do_support(self, text):
        self.player_only(); r = self.s["round"]
        self.need(r["phase"] == "support", "nobody's leading yet" if r["phase"] == "plan" else "not now")
        self.need(r["lead"] != self.me, "you're the Spotlight"); self.need(self.me not in r["acted"], "you've already gone this Round")
        self.need(not self.seat()["out"], "you're out of the Scene")
        o = self.options(text); name, ranks = self.rank(o); burned = self.take(self.me, o["cards"]); self.s["discard"] += burned
        r["acted"].append(self.me)
        self.log(f"{self.char(self.me)} Supports with {name} {ranks}: {o['story']}", kind="support", skill=name)
        notes = ([f"Burned {' '.join(burned)}"] if burned else []) + ([o["why"]] if o["why"] else [])
        self.flip(ranks, o["plus"], len(burned) + o["good"], o["bad"], notes)

    def do_flip(self, text):
        self.player_only(); r = self.s["round"]
        self.need(r["lead"] == self.me and r["phase"] == "support", "only the Spotlight flips like that. Use support")
        left = self.still_to_go()
        self.need(not left, f"Supports go first. Still waiting on {', '.join(map(self.char, left))}")
        self.need(not self.seat().get("flip"), "you've flipped already. replace, or wait")
        o = self.options(text); burned = self.take(self.me, o["cards"]); self.s["discard"] += burned
        notes = [f"{r['luck_from_support']} from Supports"] + ([f"bid {r['bidluck']}"] if r["bidluck"] else []) \
            + ([f"Burned {' '.join(burned)}"] if burned else []) + ([o["why"]] if o["why"] else [])
        notes += ["+1 from Moral Support"] if r.get("moral") else []
        self.flip(r["leadranks"], r["match"] + r.get("moral", 0) + o["plus"], r["luck_from_support"] + r["bidluck"] + len(burned) + o["good"], o["bad"], notes)

    def still_to_go(self):
        r = self.s["round"]
        return [n for n in self.here() if n != r["lead"] and (n not in r["acted"] or (self.seat(n).get("flip") and not self.seat(n)["flip"]["done"]))]

    def do_replace(self, text):
        f = self.seat().get("flip"); self.need(f and not f["done"], "no flip of yours to change"); self.need(not f["replaced"], "once per flip")
        card = self.take(self.me, [text.split()[0]])[0]; self.s["discard"].append(card)
        f["card"], f["replaced"] = card, True; self.show_flip(f"plays {card} in its place", replaced=True)

    def do_call(self, text):
        self.player_only(); name, _, why = text.partition(":")
        mine = self.seat()["aspects"]; name = next((a for a in mine if a.lower() == name.strip().lower()), None)
        self.need(name, f"your Aspects are {', '.join(mine)}")
        used = self.seat()["called"].get(name, 0); room = mine[name] - used
        got = self.gain(self.me, min(room, mine[name] if name in WINDFALL else 1))
        self.seat()["called"][name] = used + len(got)
        self.seat()["lastcall"] = [name, got]
        if name in ("Heroism", "Higher Purpose") and self.s["round"]["phase"] == "plan" and got: self.s["round"].setdefault("declared", {})[self.me] = {"name": name, "cards": got}
        self.log(f"{self.char(self.me)} CALLS {name}: {why.strip()} (+{len(got)} Agency{'' if got else ', already at the limit this Scene'})", kind="call", aspect=name, gained=len(got))
        return f"(you drew {' '.join(got)})" if got else "(that one's used up for this Scene)"

    def do_breathe(self, text):
        self.player_only(); r = self.s["round"]
        self.need(r["phase"] in ("plan", "support") and r["lead"] != self.me and self.me not in r["acted"], "not now")
        r["acted"].append(self.me); r["pref"].setdefault(self.me, "help"); r["version"] += 1
        got = self.gain(self.me, 1)
        self.log(f"{self.char(self.me)} Catches Their Breath: {text} (+1 Agency)", kind="breathe"); return f"(you drew {got[0]})"

    def do_spend(self, text):
        cards, _, why = text.partition(" because "); cards = self.take(self.me, cards.split()); self.s["discard"] += cards
        self.log(f"{self.char(self.me)} spends {' '.join(cards)}: {why}", kind="spend", amount=len(cards))

    def do_takeback(self, text):
        card, _, why = text.partition(" because "); card = card.strip().upper()
        self.need(card in self.s["discard"], "that isn't in the discard pile")
        self.s["discard"].remove(card); self.seat()["hand"].append(card); self.log(f"{self.char(self.me)} takes back {card}: {why}", kind="knack")

    # --- Stamina and Willpower
    def hurt(self, n, kind, count):
        p = self.seat(n)[kind]; p["now"] = max(0, p["now"] - count); wounds = 0
        while p["max"] - p["now"] >= 3 and p["max"] > 1: p["max"] -= 3; wounds += 1
        if p["now"] == 0:
            self.seat(n)["out"] = True
            if self.seat(n).get("risk"): self.seat(n)["dead"] = True; self.log(f"{self.char(n)} HAS LOST DEATH OR GLORY. Work out how they go.", kind="dead", target=n)
        return wounds

    def report(self, n, kind, count, wounds, why=""):
        p = self.seat(n)[kind]
        self.log(f"{self.char(n)} loses {count} {kind.title()}{why}: {p['now']} of {p['max']}{f', and gains {wounds} Wound' if wounds else ''}"
                 f"{'. OUT OF THE SCENE' if p['now'] == 0 else ''}", kind="lose", target=n, amount=count, wounds=wounds)

    def do_lose(self, text):
        self.gm_only(); m = re.match(r"(\w+) (\d+) (stamina|willpower)", text, re.I); self.need(m, "like: lose Snap 2 stamina")
        n, c, kind = self.find(m[1]), int(m[2]), m[3].lower(); self.need(n != "GM", "players only")
        self.seat(n)["before"] = [kind, dict(self.seat(n)[kind]), c, self.seat(n)["out"]]
        self.report(n, kind, c, self.hurt(n, kind, c))

    def do_prevent(self, text):
        m = re.match(r"(\d+) (stamina|willpower)\s*(.*)", text, re.I); self.need(m, "like: prevent 1 stamina because Tough It Out")
        b = self.seat().get("before"); self.need(b and b[0] == m[2].lower(), "you haven't just lost any of that")
        self.seat()[b[0]] = b[1]; self.seat()["out"] = b[3]; left = max(0, b[2] - int(m[1])); self.seat()["before"] = None
        self.report(self.me, b[0], left, self.hurt(self.me, b[0], left), f" instead, {m[3]}")

    def do_glory(self, _):
        self.player_only(); s = self.seat(); self.need(s["out"] and not s.get("risk"), "only if you'd be out of the Scene, and only once"); s["risk"] = True
        for _ in range(2):
            k = min(("stamina", "willpower"), key=lambda k: s[k]["max"]); s[k]["max"] = min(7, s[k]["max"] + 3)
        for k in ("stamina", "willpower"): s[k]["now"] = s[k]["max"]
        s["out"] = False; self.gain(self.me, 3); self.log(f"{self.char(self.me)}: DEATH OR GLORY!", kind="glory")

    # --- the GM
    def fresh(self, phase, **more):
        self.s["round"] = {"n": self.s["round"]["n"], "phase": phase, "difficulty": self.s["round"]["difficulty"], "pref": {}, "bids": {}, "lead": None, "acted": [],
                           "luck": {}, "luck_from_support": 0, "version": 0, "spoke": [], **more}
        for n in self.players(): self.seat(n)["flip"] = None
        self.s["tick"] += 1; self.answered()

    def do_open(self, text): self.gm_only(); self.fresh("open"); self.log(f"GM: {text}", kind="open")

    def do_scene(self, text):
        self.gm_only(); goal, _, name = text.partition(" "); self.need(goal.isdigit(), "like: scene 6 What's in there?")
        self.need(not self.s["inscene"], "endscene first")
        self.s["scene"] += 1; self.s.update(goal=int(goal), headway=0, inscene=True); self.s["round"]["n"] = 0
        for n in self.players(): self.seat(n)["called"] = {}; self.gain(n, 3 if self.s["scene"] == 1 else 2)
        self.log(f"=== SCENE {self.s['scene']}: {name} ({goal} Headway). Everybody gains {3 if self.s['scene'] == 1 else 2} Agency.", kind="scene")

    def do_round(self, text):
        self.gm_only(); d, _, story = text.partition(" "); self.need(d.isdigit(), "like: round 12 The hay's on fire")
        self.need(self.s["inscene"], "start a scene first"); self.need(self.s["round"]["phase"] in ("open", "resolve", "start", "break"), "this Round isn't over")
        self.s["round"]["n"] += 1; self.s["round"]["difficulty"] = int(d); self.fresh("plan")
        hands = {self.char(n): len(self.seat(n)["hand"]) for n in self.players()}
        self.log(f"--- Round {self.s['round']['n']}, Difficulty {d}: {story}", kind="round", hands=hands)

    def do_luck(self, text):
        self.gm_only(); m = re.match(r"(\w+) (good|bad) (\d+)(?: because)?\s*(.*)", text); self.need(m, "like: luck Snap bad 1 because it's dark")
        self.s["round"]["luck"].setdefault(self.find(m[1]), []).append([m[2], int(m[3]), m[4]]); self.log(f"GM gives {m[1]} {m[2].title()} Luck {m[3]}: {m[4]}", kind="luck")

    def do_deny(self, text):
        self.gm_only(); who, _, rest = text.partition(" "); n = self.find(who); last = self.seat(n).get("lastcall")
        self.need(last and last[0].lower() in rest.lower(), "that isn't the last thing they Called")
        back = [c for c in last[1] if c in self.seat(n)["hand"]]
        for c in back: self.seat(n)["hand"].remove(c)
        self.s["discard"] += back; self.seat(n)["called"][last[0]] -= len(last[1]); self.seat(n)["lastcall"] = None
        self.log(f"GM says no to that Call of {last[0]}: {rest}", kind="deny", target=n)

    def do_breather(self, kind):
        self.gm_only(); kind = kind.lower(); self.need(kind in ("stamina", "willpower"), "breather stamina, or breather willpower")
        self.need(self.s["round"]["phase"] == "plan", "only when nobody can Spotlight")
        rested = self.s["round"]["acted"]; pay = self.s.get("dry_gain", 1)  # the book says 1. Anything else is a test rule
        self.need(not [n for n in self.here() if len(self.seat(n)["hand"]) >= 3] or set(self.here()) <= set(rested), "somebody still has 3 Agency")
        self.log("NOBODY CAN SPOTLIGHT. Everybody Catches Their Breath, and there's no Headway.", kind="dry")
        for n in self.here():
            self.gain(n, pay - (n in rested))
            self.report(n, kind, 1, self.hurt(n, kind, 1))
        self.s["round"]["phase"] = "resolve"

    def do_rally(self, who):
        self.gm_only(); n = self.find(who); self.need(not [x for x in self.here() if len(self.seat(x)["hand"]) >= 3], "somebody has 3 Agency")
        self.gain(n, 3 - len(self.seat(n)["hand"])); self.log(f"The party rallies round {self.char(n)}, who goes up to 3 Agency.", kind="rally")

    def do_headway(self, text): self.gm_only(); self.s["headway"] += int(text); self.log(f"Headway {self.s['headway']} of {self.s['goal']}.", kind="headway")

    def do_endscene(self, text):
        self.gm_only(); self.need(self.s["inscene"], "no Scene going"); self.s["inscene"] = False
        for n in self.players():
            s = self.seat(n); s["out"] = bool(s.get("dead")); s["told"] = False; s["before"] = None
            for k in ("stamina", "willpower"): s[k]["now"] = s[k]["max"]
        self.log(f"=== The Scene ends. {text} (Stamina and Willpower go back up to their maximums.)", kind="endscene"); self.fresh("open", spoke=self.players())

    def do_break(self, text):
        self.gm_only(); self.need(not self.s["inscene"], "endscene first"); self.fresh("break"); self.s["recap"] = text; self.log(f"=== HALF TIME. {text}", kind="break")

    def do_note(self, text): self.seat()["note"] = text; return "(kept for the second half)"

    def do_story(self, _):
        notes = self.seat().get("note")
        return f"THE STORY SO FAR: {self.s.get('recap', 'nothing yet')}\n\nYOUR NOTE TO YOURSELF: {notes or 'none'}"

    def do_finish(self, text): self.gm_only(); self.s["over"] = True; self.log(f"=== THE END. {text}", kind="finish")

    # --- waiting
    def needed(self):
        s, r, me = self.s, self.s["round"], self.me
        if s["over"]: return "It's over. Write your report."
        if any(q["to"] == me for q in s["asks"]): return "Somebody's asked you something. answer them."
        if me == "GM":
            if r["phase"] == "open" and {n for n in self.players() if not self.seat(n).get("dead")} <= set(r["spoke"]) and r["version"] == 0 and s["log"][-1]["who"] != "GM": return "Everybody's spoken. Carry on."
            if r["phase"] == "break": return "Half time. note <what you'll need to remember>, then you're done for now."
            if r["phase"] == "resolve": return "The Round's done. Say what happens, take the Stamina or Willpower off, and start the next one."
            if r["phase"] == "plan" and self.here() and set(self.here()) <= set(r["acted"]): return "Everybody Caught Their Breath, so nobody's leading. breather stamina (or willpower) finishes the Round."
            if r["phase"] == "plan" and all(n in r["pref"] for n in self.here()) and all(len(self.seat(n)["hand"]) < 3 for n in self.here()) and self.seat()["seen_dry"] != s["tick"]:
                self.seat()["seen_dry"] = s["tick"]; return "Everybody's spoken, and nobody has 3 Agency."
            return None
        seat = self.seat()
        if seat.get("awaiting"): return None
        if seat.get("asked"): seat["asked"] = False; return "You've got your answer."
        if r["phase"] == "break": return "Half time. note <what you'll need to remember>, then you're done for now."
        if seat["out"]:
            if seat.get("told") or seat.get("dead"): return None
            seat["told"] = True; return "You're out of the Scene. You can glory if you want to (rules stamina), or just wait till it's over."
        if r["phase"] == "open": return None if me in r["spoke"] else "The GM's asked everyone. talk, then wait."
        if r["phase"] == "plan":
            if me in r["acted"]: return None
            if me not in r["pref"]: return "New Round. want or help, then wait."
            if all(n in r["pref"] for n in self.here()):
                wants = [n for n in self.here() if r["pref"][n] == "want"]
                mark = [s["tick"], r["version"]]
                if seat["seen"] != mark and (me in wants or not wants):
                    seat["seen"] = mark
                    if not wants: return "Nobody's offered to take the Spotlight. Somebody has to, if anybody can."
                    if len(wants) == 1: return "The Spotlight's yours. lead with it, then wait for the Supports."
                    return f"{' and '.join(self.char(n) for n in wants)} all want the Spotlight. Talk it over, bid, or say help to back down."
        if r["phase"] == "support":
            if r["lead"] == me and not self.still_to_go() and not seat.get("flip"): return "Everyone's gone. flip, then wait if you're happy with it."
            if r["lead"] != me and me not in r["acted"]: return f"{self.char(r['lead'])} has the Spotlight. support, then wait."
        return None

    def page(self, new=False):
        s, r, seat = self.s, self.s["round"], self.seat()
        out = []
        lines = s["log"][seat["read"]:] if new else s["log"][-12:]
        out += [e["text"] for e in lines if not (new and e["who"] == self.me and e.get("kind") in ("talk", "want", "help", "open", "round"))]
        seat["read"] = len(s["log"])
        if s["inscene"]: out.append(f"\n[Scene {s['scene']}, Round {r['n']}. Headway {s['headway']} of {s['goal']}. Difficulty {r['difficulty']}]")
        who = []
        for n in self.players():
            p = self.seat(n); st, w = p["stamina"], p["willpower"]
            who.append(f"{p['character']} {len(p['hand'])} Agency, St {st['now']}/{st['max']}, Wi {w['now']}/{w['max']}" + (" OUT" if p["out"] else " *" if r["lead"] == n else "") + (" LIFE ON THE LINE" if p.get("risk") else ""))
        out.append(" | ".join(who))
        if self.me != "GM": out.append(f"Your hand: {' '.join(sorted(seat['hand'], key=lambda c: (c[-1], value(c)))) or 'empty'}")
        return "\n".join(out)


def main():
    folder, me, actions = sys.argv[1], sys.argv[2], sys.argv[3:]
    me = next((n for n in json.load(open(os.path.join(folder, "state.json")))["seats"] if n.lower() == me.lower()), None)
    if not me: sys.exit("no seat with that name")
    waited = False
    with Table(folder, me) as t:
        t.seat()["used"] += 1
        for i, a in enumerate(actions or ["look"]):
            if a.strip() == "wait": t.settle(); waited = True; break
            if a.strip().startswith("help ") : a = "help_ " + a.strip()[5:]
            try: out = t.act(a)
            except Oops as e:
                print(f"! {a[:60]} -- {e}")
                if actions[i + 1:]: print("  Skipped after that: " + " | ".join(x[:40] for x in actions[i + 1:]))
                print(t.page(new=True)); return
            except (ValueError, IndexError, KeyError) as e: print(f"! couldn't read: {a[:60]} ({e!r}). Try help"); return
            if out: print(out)
        if not waited: print(t.page(new=True))
    if waited:
        end = time.time() + float(os.environ.get("WAIT", 540))
        while True:
            with Table(folder, me) as t:
                why = t.needed()
                if why or time.time() > end:
                    print(t.page(new=True)); print(f"\n>> {why or 'Still waiting on the others. wait again.'}   (call {t.seat()['used']} of {t.seat()['limit']})"); return
            time.sleep(1)


if __name__ == "__main__": main()
