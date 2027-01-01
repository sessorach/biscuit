#!/usr/bin/env python3
"""A whole Chapter with the test party, played the way the Biscuits have been playing.

    python3 chapter_sim.py            prints how well it matches the games so far, then the options

It's for choosing what to try next, because a game with five Biscuits is slow and one game proves
nothing. Unlike the game's own simulation, a Scene stops when it has enough Headway, the characters
have their real Skills and Knacks, and people Burn and swap cards on their Supports.
"""
import random, statistics as st, sys
DECK = [(v, s) for v in range(1, 14) for s in "CHDS"] + [(14, "*")] * 2
#          name       ranks: best, others   suit of best   Aspects (Level, pays all at once, only when leading / Supporting)
PARTY = [("Browndog", 5, 3, "C", [(2, True, "lead"), (1, False, None)]),
         ("Jackal", 5, 3, "S", [(2, True, None), (1, False, None)]),
         ("Beornhard", 5, 3, "S", [(2, True, None), (1, True, None)]),
         ("Ashley", 5, 3, "D", [(2, False, None), (1, False, "support")])]


def chapter(rng, difficulty=14, headway=(6, 6, 6, 6), excel=3, cap=9, refill=2, best=.87, aspects=.55, burns=.5, swaps=.5,
            loss=(3, 2, 1), fail_cost=0, moral=.5, longest=12, swap_plain=False, dry_gain=1, dry_hurts=99):
    deck, used = DECK[:], []; rng.shuffle(deck)
    def draw():
        nonlocal deck, used
        if not deck: deck, used = used, []; rng.shuffle(deck)
        return deck.pop()
    hands = [[] for _ in PARTY]; top = [[7, 7] for _ in PARTY]; leads = [0] * 4
    out = {"rounds": [], "dry": 0, "dryscenes": 0, "again": 0, "levels": [], "wounds": 0, "outs": 0, "agency": [], "canlead": [], "leads": leads, "slow": 0}
    def flip(who, ranks, luck):
        cards = []
        while len(cards) < 1 + abs(luck):
            c = draw()
            if c[0] == 14: hands[who].append(c)
            else: cards.append(c)
        used.extend(cards); return (max if luck >= 0 else min)(c[0] for c in cards) + ranks
    def swap(who, ranks, need, total, best_card):
        """Replace a flip that failed. The Spotlight saves a big card for it, which is why a swap nearly always Excels."""
        fits = [c for c in hands[who] if min(13, c[0]) + ranks >= need]
        if total < need and fits:
            c = (max if best_card else min)(fits); hands[who].remove(c); used.append(c); t = min(13, c[0]) + ranks
            return min(t, need + excel - 1) if swap_plain else t
        return total
    hard = difficulty if isinstance(difficulty, tuple) else (difficulty,) * len(headway)
    for n, goal in enumerate(headway):
        difficulty = hard[n]
        now = [t[:] for t in top]; gone = [False] * 4; called = [[0] * 2 for _ in PARTY]; move = True; made = 0; dry = 0; r = 0
        for h in hands: h.extend(draw() for _ in range(3 if n == 0 else refill))
        def lose(w, amount):
            k = rng.randrange(2); now[w][k] = max(0, now[w][k] - amount)
            while top[w][k] - now[w][k] >= 3 and top[w][k] > 1: top[w][k] -= 3; out["wounds"] += 1
            if now[w][k] == 0 and not gone[w]: gone[w] = True; out["outs"] += 1
        def call(w, role):
            for i, (lv, lump, only) in enumerate(PARTY[w][4]):
                if only in (None, role) and called[w][i] < lv and rng.random() < (aspects if only is None else .75):
                    got = lv if lump else 1; called[w][i] += got; hands[w].extend(draw() for _ in range(got))
        while made < goal and r < longest and not all(gone):
            r += 1; here = [w for w in range(4) if not gone[w]]
            out["agency"].append(sum(map(len, hands)))
            able = [w for w in here if len(hands[w]) >= 3 or (w == 0 and len(hands[w]) >= 1 and not called[0][0])]
            out["canlead"].append(len(able))
            if not able:
                out["dry"] += 1; dry += 1
                for w in here:
                    hands[w].extend(draw() for _ in range(dry_gain))
                    if dry <= dry_hurts: lose(w, 1)
                if max((len(hands[w]) for w in here), default=3) < 3:
                    w = max(here, key=lambda w: len(hands[w])); hands[w].extend(draw() for _ in range(3 - len(hands[w])))
                continue
            lead = min(able, key=lambda w: (leads[w] + rng.random() * 1.6)); leads[lead] += 1
            if lead == 0 and not called[0][0]: called[0][0] = 2; hands[0].extend([draw(), draw()])
            luck = 0; plus = 0
            suit = PARTY[lead][3]; main = rng.random() < best; ranks = PARTY[lead][1 if main else 2]
            if not main: suit = rng.choice("CHDS")
            pay = sorted(hands[lead], key=lambda c: (c[1] not in (suit, "*"), c[0]))[:3]
            for c in pay: hands[lead].remove(c)
            used.extend(pay); match = sum(c[1] in (suit, "*") for c in pay)
            for w in here:
                if w == lead: continue
                rk = PARTY[w][1 if rng.random() < best else 2]; l = 1 if w == 1 else 0
                if w == 0 and move and rng.random() < .25: l += 1; move = False
                if hands[w] and rng.random() < burns and len(hands[w]) != 3: c = min(hands[w]); hands[w].remove(c); used.append(c); l += 1
                t = flip(w, rk, l)
                if rng.random() < swaps: t = swap(w, rk, difficulty, t, False)
                g = (t >= difficulty) + (t >= difficulty + 3); luck += min(cap, g)
                if g == 0 and w == 2 and rng.random() < moral: plus += 1
                if g == 0 and fail_cost: lose(w, fail_cost)
                call(w, "support")
            while hands[lead] and rng.random() < .35: c = min(hands[lead]); hands[lead].remove(c); used.append(c); luck += 1
            t = flip(lead, ranks + match + plus, luck)
            t = swap(lead, ranks + match + plus, difficulty, t, True)
            lv = (t >= difficulty) + (t >= difficulty + excel); made += lv; out["levels"].append(lv); call(lead, "lead"); lose(lead, loss[lv])
        out["rounds"].append(r); out["dryscenes"] += dry > 0; out["again"] += dry > 1; out["slow"] += r > 5
    return out


def table(name, n=3000, show=True, **o):
    rng = random.Random(1); all_ = [chapter(rng, **o) for _ in range(n)]
    lv = [x for c in all_ for x in c["levels"]]; rounds = [x for c in all_ for x in c["rounds"]]; k = len(rounds) / n
    res = dict(fail=lv.count(0) / len(lv), ok=lv.count(1) / len(lv), excel=lv.count(2) / len(lv), rounds=st.mean(rounds), slow=sum(c["slow"] for c in all_) / len(rounds),
               dry=sum(c["dryscenes"] for c in all_) / len(rounds), wounds=st.mean(c["wounds"] for c in all_), out=sum(c["outs"] > 0 for c in all_) / n,
               agency=st.mean(x for c in all_ for x in c["agency"]), can=st.mean(x for c in all_ for x in c["canlead"]), least=st.mean(min(c["leads"]) for c in all_))
    res['by'] = ' '.join(f"{st.mean(c['rounds'][i] for c in all_ if len(c['rounds']) > i):.1f}" for i in range(len(all_[0]['rounds']))); res['again'] = sum(c['again'] for c in all_) / len(rounds); res['long'] = sum(x > 7 for x in rounds) / len(rounds)
    if show: print(f"{name:40} fails {res['fail']:4.0%} succeeds {res['ok']:4.0%} Excels {res['excel']:4.0%} | Rounds {res['rounds']:.1f}, over 5 {res['slow']:4.0%} each {res['by']}, over 7 {res['long']:3.0%} | dry Scenes {res['dry']:4.0%}, more than once {res['again']:4.0%} | Wounds {res['wounds']:4.1f}, somebody out {res['out']:4.0%} | Agency {res['agency']:4.1f}, can lead {res['can']:.1f}")
    return res


if __name__ == "__main__":
    print("The Barn, 2 Scenes. Played: Difficulty 12, 3.0 Rounds, Agency 15.8, 3.5 can lead, 84% to Excel. Difficulty 13, 3.5 Rounds, Agency 11.3, 2.4 can lead, 78% to Excel")
    for d in (12, 13): table(f"  Difficulty {d}", difficulty=d, headway=(6, 6))
    print("\nA Chapter of 4 Scenes")
    for d in (12, 13, 14, 15, 16): table(f"  Difficulty {d}", difficulty=d)
    for d in (13, 14): table(f"  Difficulty {d}, Excel at 5 over", difficulty=d, excel=5)
    for d in (13, 14): table(f"  Difficulty {d}, 7 Headway", difficulty=d, headway=(7,) * 4)
    for d in (13, 14): table(f"  Difficulty {d}, a Support is 1 Good Luck", difficulty=d, cap=1)
    table("  Difficulty 14, a failed Support costs 1", difficulty=14, fail_cost=1)
    table("  Difficulty 14, gain 3 each Scene", difficulty=14, refill=3)
