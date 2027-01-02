# Flagon Tales

A light, narrative tabletop game where you pay Agency to take the lead, and Agency is the cards in your hand. The rules are at [sessorach/flagontales](https://github.com/sessorach/flagontales). It's a different game from [FlagonQuest](../flagonquest), with no map, no fighting Skill and a lot fewer rules.

| | |
|---|---|
| [The Noisy Barn, as it was played](games/2027-01-01-noisy-barn/STORY.md) | The whole evening, with what they said in private. [Their reports](games/2027-01-01-noisy-barn/reports.md) too |
| [The same again at Difficulty 13](games/2027-01-01-noisy-barn-13/STORY.md) | Five new ones who didn't know about the first game. [Their reports](games/2027-01-01-noisy-barn-13/reports.md) too |
| **[The Small Print](games/2027-01-02-the-small-print/README.md)** | Four new characters and a whole story in four sessions, with Quests and Experience. [The adventure](arc/README.md) is there to run too |
| **[A whole Chapter, nine times](CHAPTER.md)** | Four Scenes at a circus, adjusted till it felt balanced. Start here for the numbers |
| [Making characters](sessions/2027-01-01-making-characters/README.md) | What they thought of building somebody from the rulebook |
| [Making characters, second go](sessions/2027-01-01-making-characters-2/README.md) | The same with six new ones. All of them finished, and one built for strength |
| [circus.md](circus.md) | The Lennox Family Amazing Circus, converted. Four Scenes, for the GM |
| [barn.md](barn.md) | The Noisy Barn, converted. Two Scenes, for the GM |
| [party.md](party.md) | Four characters, 35 Experience each |
| [play-tool/](play-tool) | The table. `new_table.py` sets one out, `test_table.py` has bots play on it, `count.py` adds up a finished game, `story.py` makes it into a page, `options.py` tries changes in the game's simulation, `chapter_sim.py` does a whole Chapter the way the Biscuits play, and `all_games.py` lines up every circus game |
| [prompts/](prompts) | What the GM and the players were told |

## The second time, at Difficulty 13

Same dungeon, same characters, same rules (`7faa191` in the game's repo), five new Biscuits. Three things were different: the Difficulty, three answers from the designer (below), and the table now gives people time to use Tough It Out.

**It's still too easy, and one step of Difficulty hardly showed.**

| | Difficulty 12 | Difficulty 13 |
|---|---|---|
| **Spotlights** | 6 Excelled | 6 Excelled, 1 succeeded |
| **Rounds in each Scene** | 3 and 3 | 4 and 3 |
| **Chance of Excelling,** with the Luck they had | 84% | 78% |
| **What the simulation says** (best Skill 83% of the time) | 73% | 58% |
| **Most lost in a Scene** | 1 | 2 Stamina. It'd have been 3, and a Wound, without Tough It Out |
| **Wounds** | 0 | 0 |
| **Agency at the start of a Round,** whole party | 12 to 20 | 7 to 16 |
| **Who led** | 2, 2, 1, 1 | 3, 2, 1, 1 |

**They do better than the simulation.** They nearly always Burn a card on a Support or swap one in, they use their best Skill, and Jackal has Good Luck from Grenadier every time. So a Difficulty feels about one step easier at the table than it does on paper.

**What Difficulty 14 would've done:** taking every flip from both games and only changing the Difficulty, the Spotlight Excels 57 to 60% of the time and fails 14 to 21%. That works out to about 4 Rounds for 6 Headway. At 15 it'd be closer to 6. People would spend their cards differently, so it's a rough guess.

### What's new

- **You can get Heroism's Agency and not lead.** Browndog Called it while she was asking for the Spotlight, gained 2, backed down and kept them. She and Ashley both said it looked wrong. Letting it pay for a bid is what makes this possible. **Claude's suggestion:** you can bid with it, but if you don't end up leading, you give it back. Higher Purpose works the same way.
- **You can't bid with exactly 3 Agency.** So nobody can outbid anybody in the first Round of a Chapter, and that's when 3 of the 4 of them wanted to lead. They settled it by talking, which took a while.
- **Agency did run low this time.** From the last Round of Scene 1 on, only 1 or 2 of them could pay to lead each Round. Browndog wanted the beam and couldn't afford it: "A bit of a pang, but it forces someone else in, which is probably the point." One more Round in either Scene and they might have run dry.
- **Being polite took longer than being pushy.** In Scene 2 Round 2 everybody offered the lead to everybody else while the loft burned. Oatcake and Jaffa both picked it as the dullest part, and the GM said it dragged. Part of it is that they type and can't look at each other.
- **Moral Support is easy to forget.** Beornhard never used it once, and his Support failed 4 times. It lands on somebody else's flip, so there's nothing on your own turn to remind you.
- **Inquisitive when you fail.** The first line says "successfully", and the next one says it counts if the GM told you something new. The GM allowed it on a failed Support.

### The designer's answers, January 1, 2027

- Heroism can pay for a bid.
- Moral Support doesn't give +1 when your Support succeeds.
- Enhancement Magic just lets you Support, the same as usual.

**Cost:** 137 commands and about 5 minutes. Roughly 5 to 6 million tokens, worked out the same way as before.

## The first time, at Difficulty 12

They got the horse out, talked the widow round, found a baby dragon and named it Gravy. Jackal's stew grenade made it sneeze, so the barn caught fire, and they led it out through a dragon-shaped hole. Everybody said they'd play again, which they always say.

### Obvious issues

1. **It was too easy.** All 6 Spotlights Excelled, both Scenes were done in 3 Rounds and not 5, and nobody lost more than 1 Stamina or Willpower in a Scene. Nobody came near a Wound. All five said so in one way or another. They were a little lucky: with the Good Luck they had, 6 out of 6 happens about 28% of the time.
2. **Excelling is the normal result.** That isn't only luck. In the game's own simulation the Spotlight Excels 66% of the time at Difficulty 12, and a plain success is about 1 in 5. These players found a way to use their best Skill 20 times out of 24, where the simulation assumes 60%. With that fixed it's 73%.
3. **Headway can argue with the story.** In Scene 2 Browndog picked the dragon up, Excelled, and had 2 Headway out of 6. The GM had it slide off her back. The GM guide doesn't say what to do when a plan would obviously finish the job.

| Simulation, best Skill 83% of the time | Excels | 6 Headway in 3 Rounds | In 5 Rounds |
|---|---|---|---|
| **Difficulty 12** | 73% | 41% | 91% |
| **Difficulty 13** | 58% | 21% | 74% |
| **Difficulty 14** | 40% | 6% | 43% |

That leaves the Knacks out, so the real ones are a bit easier than this.

### Rules that weren't clear

- **Can Heroism pay for a bid?** Browndog Called it during the bidding, and won with the cards it gave her. The rule says you gain it when you declare the Spotlight and can use it to pay, and doesn't mention bids. Higher Purpose has the same question.
- **Moral Support.** Beornhard added the +1 every time, including when he succeeded. It's priced as if it only counts when the Support fails. It didn't change any result.
- **Grenadier.** "Handling such devices" gave Jackal Good Luck on all 5 of her Supports, tea included. The going rate for a Level 3 Knack is about one Good Luck per Scene.
- **Enhancement Magic.** The Support rules already let you use any Skill you can explain. Beornhard Supported Stealth with Magic and nobody blinked, and Stealth isn't a Clubs Skill. So it isn't clear what the Knack adds.
- **On a Roll with a Joker.** She paid 9, 10 and a Joker, took the Joker back, and still got +1 for its suit. It's probably fine, but it's the best card in the deck.
- **Who gives the Bad Luck for Rage,** the player or the GM?

### What worked

- **The Aspects.** 21 of a possible 24 Agency came in, in only 6 Rounds, and everybody had one they loved. Cynicism and Gambler got the most praise.
- **Everybody led:** twice for Browndog and Beornhard, once for Jackal and Ashley.
- **Bidding,** the one time two people really wanted it. Snap called it "a proper staring match".
- **Asking the quiet one.** All three of them talked Ashley into going up the ladder, and it was Ashley's favorite part.

### What this doesn't show

- **Agency never ran short,** because the Scenes ended too early to find out. The party had between 12 and 20 cards at the start of every Round.
- **They shared because they're polite.** At least three of them could pay to lead in every Round, and they gave way because it was somebody's turn. That isn't the rules doing it.
- **Wounds, Tough It Out, Bodyguard, Catching Your Breath and Death or Glory! didn't get tested.** Tough It Out failed twice because of our table: the GM took the Stamina and started the next Round in one go. At a real table you'd just say it.
- **Supports nearly always used the same Skill.** Jackal threw something 5 times out of 5. It was funny every time, but it's also her highest number.

**Cost:** 133 commands between the five, and about 5 minutes. Roughly 5 million tokens, worked out from how long each chat got and not measured. The chats themselves couldn't be saved this time.

## The plan

*Written before they played.*

One Biscuit is the GM and four play a character each. They play The Noisy Barn, which is two Scenes of about 5 Rounds.

**Why two Scenes:** in one, everybody leads about once whatever happens. The second shows whether people saved anything, what the 2 Agency at the start of a Scene does, and whether Wounds matter.

**What we want to know:**

1. **Does the lead move around?** In the game's simulation (3,000 two-Scene runs), everybody leads at least once every time. A table where somebody never does would be news.
2. **Does Agency run low without running out?** The simulation has a Round where nobody can lead in 44% of first Scenes and 21% of second ones.
3. **How often does each Aspect come up?** Those rates are all guesses so far, so this is the most useful thing to count.
4. **Is it fun, and what dragged?**

**What we count, from the log:** who led each Round and who else wanted to, everybody's Agency at the start of each Round, every Call and whether the GM allowed it, how many Calls people forgot, and cards spent to lead, Burn, replace a flip or bid.

**What would worry us:** the same person leading three times in a Scene, somebody going a whole Scene without an Aspect coming up, Support turns that all sound the same, or the GM having to stop and invent a rule more than a couple of times.

## Who's playing

The simulation has a pushy player and a quiet one, so the table does too. Otherwise four polite Biscuits would share the lead nicely and we'd learn nothing about the rules.

| Player | Character | What they're like |
|---|---|---|
| Figroll | Browndog | Likes to lead, and says so |
| Snap | Jackal | Here for the explosions |
| Oatcake | Beornhard | Reads the rules, and asks when something's unclear |
| Jaffa | Ashley | Quiet. Happy to help, and won't volunteer to lead |

None of them, the GM included, gets told what we're counting.

## What carries over from FlagonQuest

- **Carries over:** the slim agent, one shared table that everybody types at, short pages and not the whole log, remarks made in the moment, and asking each of them for two things a person would have done differently.
- **Doesn't:** the table itself. That one's maps, AP, attacks and Luck chips. This needs a small one that deals the shared deck, keeps hands private, and tracks Headway, Stamina, Willpower and each Aspect's limit. It should add up flips, and never remind anybody about an Aspect or a Knack they forgot.
- **Left out on purpose:** Personal Quests, and Experience. They're made for a whole session, and they'd give people another reason to lead.

## What it can't tell us

- **Whether people really share.** Biscuits don't argue, and nobody's ever fought over a turn. Outbidding may never come up.
- **Whether it's fun for people.** They're cheerful about nearly everything, so what they'd cut is worth more than whether they liked it.
- **Any number.** One game is about ten Spotlights. It can show that something's broken, and not that it's balanced.

## Cost

A FlagonQuest fight with the same five seats and about 5 rounds came to 4 to 7 million tokens. Two Scenes here are about 10 Rounds with shorter turns, so **allow 5 to 8 million**, or 3 to 4 million for the first Scene alone. It's an estimate until one's been run. The two-Scene version should take around 15 minutes to play.
