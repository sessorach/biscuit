# Simulator cases, played by the squad, December 26, 2026

FlagonQuest's balance notes price a lot of Techniques with a combat simulator. The user asked for some of those to be played by a GM and four Biscuits, to see where the two disagree.

**The main find: the simulator's enemies always obey a Taunt, and the GM's never did.** The Gatekeeper is still worth having, but as Bad Luck on every enemy and not as a way to choose who gets hit.

**Read that with this in mind.** The designer expects a Taunted enemy to go for its Taunter, all else equal, unless the Taunter's hard to get to. They also say that enemies go by position and what they can see. This GM was told to do whatever a sensible enemy would, and the table showed exact Health and Protected. So the Taunt numbers here are for enemies who pick whoever they'd rather hit, and they don't show that the simulator has it wrong. [How we test](../TESTING.md) has the rules for next time.

**[The replay of Ford A](replays/ford-A.html)** goes through one of these fights turn by turn, with what everybody was thinking. GitHub shows it as code, so download it to open it.

## What was tested

The cases where the simulator's notes doubt their own answer, or where it depends on how somebody chooses to play. All four were measured on the same Level 3 party, so the squad played that one: Browndog (Figroll), Ashleigh (Jaffa), Sable (Snap) and Beornhard (Oatcake).

There are two fights, [the ford](ford.json) and [the quarry](quarry.json), each played twice with the same decks. Enemies had 1.5 times their Health, one attacker more than usual, and orders not to give up.

| | Browndog | Ashleigh | Sable |
|---|---|---|---|
| **Set A** | The Gatekeeper, Challenge, Exert Pressure | Raise Spirits | Doubleshot |
| **Set B** | no Taunts | Commander's Gambit | Suppressing Fire |

## How the fights went

| | At the table | The simulator, 1,200 fights each |
|---|---|---|
| **Ford, A** | Won in round 5, 34 Health left, 1 Down | Wins 99%, 34.8 Health left, 4.1 rounds |
| **Quarry, A** | Won in round 6, 35 left, nobody Down | Wins 100%, 36.9 left, 5.0 rounds |
| **Ford, B** | **Stopped after round 9 with only Browndog standing** and two enemies unhurt | Wins 99%, 31.6 left, 5.0 rounds |
| **Quarry, B** | Won in round 6, 28 left, two characters Down twice each | Wins 99%, 33.6 left, 6.7 rounds |

Set A landed where the simulator said. Ford B didn't: under 2% of its fights go that badly. Beornhard got one turn all night, and the archers shot and stepped back behind his own shadow wall, which the simulator's enemies don't do. It's one fight, so some of that is cards.

## Card by card

Table numbers are worked out from the odds of each flip, so a lucky card doesn't count. Four fights can't measure a Technique by who won. Simulator numbers are the party's Health left with the Technique, less without it, in these same two fights (ford / quarry).

| | Simulator | Table | Do they agree? |
|---|---|---|---|
| **The Gatekeeper** | +3.6 / +2.8. If enemies ignore Taunts: +1.9 / +1.7 | Of 20 attacks by Taunted enemies, 15 went at somebody else and 5 at Browndog, who they'd have picked anyway. The Bad Luck saved about 0.6 Health each time, 4.7 a fight | **No, on how it works** |
| **Raise Spirits** | -1.1 / -0.2, used 13 to 17 times a fight | 16 uses in two fights, each worth about 1.2 Health off an enemy for 1 AP | **No** |
| **Doubleshot** | +1.1 / +0.7, and +0.8 / +0.2 over Suppressing Fire | 9 Repeats, each worth about 1.3 Health for 1 AP | Yes, it's the better Style |
| **Suppressing Fire** | +0.5 / +1.1 | Only about two enemy attacks in two fights were Crippled by it alone. Sable's Wing Clip had usually done it already | Roughly. Weaker on her |
| **Commander's Gambit** | +0.7 / +0.5, about once a fight | 3 free swings in two fights: a miss, a finishing blow that needed a Queen, and one the GM took back over a cover mistake | Yes, it's small and rare |

**Why nobody obeyed the Taunt.** Browndog has Parry 19 and Physical Resist 6. For four of the five kinds of enemy that were or could have been Taunted, shooting Ashleigh with the Bad Luck is still worth more than hitting Browndog without it. Vesper is the exception, because she attacks Mental, but that's before Protected. In Ford A Browndog had 6 to 8 of it every time, so going for her was worth nothing to anybody. So the better the tank, the less a Taunt moves anybody.

**Raise Spirits.** Ashleigh's other choice was a knife with 4 damage against Resist 5 to 7. She threw six in four fights and took no Health off anybody. Jaffa called it "the best one" both nights. We don't know why the simulator has it costing the party, but it spends it more freely than Jaffa did.

## Worth a look in the game

These came up without our testing for them, so they're leads.

- **Warmage's Reserves.** 0 AP, no limit but cards, and junk ones will do. Oatcake counted 7 recasts for 8 cards in one fight, and flagged it as maybe too strong or too cheap in all three fights where he used it.
- **Challenge and Exert Pressure** are "dead buttons" after The Gatekeeper, in Figroll's words.
- **Wall of Shadows** helped the enemy in all four fights. They stood in it or behind it, and its caster can't take it down.
- **Inexhaustible Guardian** says "you may gain Protected" and not how much. Figroll was in it for all four fights and never claimed any.
- **Cry of Victory** never went off. The bard who has it can't Down anybody.
- **Interrupts on the GM's turn** are easy to lose. Gainsay was asked for and missed in the first fight.

## Don't trust it too far

- Four fights, one GM who thinks like one GM, and a party we didn't pick. A GM who likes Taunts to work would play them differently.
- The GM was told that Taunted enemies may choose, which is what the rule says. That's a nudge, compared with a GM who assumes they have to obey.
- Set A and set B swap three things at once, so the fights as a whole don't say which one mattered.
- The table's slips: it doesn't give Sable the Good Luck on Reflex from One Eye Behind You, two of Beornhard's casts in quarry B weren't paid for, and two or three Raise Spirits had their Luck undercounted.

**If ignoring a Taunt gave Bad Luck twice,** which the designer has wondered about, the 15 attacks that went elsewhere would've averaged 1.1 Health and not 1.6. Without the Taunt it's 2.2. Going for Browndog averaged 0.3, so by the odds alone they'd still have ignored it 14 times out of 15, the same as now. It makes ignoring a Taunt cost nearly twice as much, but it doesn't make a tank with that much Protected worth hitting.

## Files

- [replays/](replays): Ford A as a page to step through, and the host's notes it's made from. Rebuild it with `python3 ../table/replay.py fights/ford-A ford.json replays/ford-A.json replays/ford-A.html`
- [fights/](fights): each one as a story, with the log and the private remarks. Their final reports weren't kept, only what's quoted here
- [count_uses.py](count_uses.py) and [what it printed](count_uses.txt): every use, with its odds
- [compare_sim.py](compare_sim.py), [its results](sim.txt), and [the results if Taunts are ignored](sim_taunts_ignored.txt)
- [prompts/](prompts): what they were told. [party/](party): the sheets

**To test another case,** start from [TESTING.md](../TESTING.md). To compare two versions, put the two versions of a sheet in `party/A` and `party/B`, deal both tables with the same `--seed`, and give the GM a line to `say` for whatever you need to count.
