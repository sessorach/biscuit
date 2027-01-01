# Flagon Tales

A light, narrative tabletop game where you pay Agency to take the lead, and Agency is the cards in your hand. The rules are at [sessorach/flagontales](https://github.com/sessorach/flagontales). It's a different game from [FlagonQuest](../flagonquest), with no map, no fighting Skill and a lot fewer rules.

| | |
|---|---|
| [The Noisy Barn, as it was played](games/2027-01-01-noisy-barn/STORY.md) | The whole evening, with what they said in private. [Their reports](games/2027-01-01-noisy-barn/reports.md) too |
| [barn.md](barn.md) | The Noisy Barn, converted. Two Scenes, for the GM |
| [party.md](party.md) | Four characters, 35 Experience each |
| [play-tool/](play-tool) | The table. `new_table.py` sets one out, `test_table.py` has bots play on it, and `count.py` adds up a finished game |
| [prompts/](prompts) | What the GM and the players were told |

## What happened, January 1, 2027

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

### Next time

Play it again at Difficulty 13 and change nothing else, or put the danger in from the first Round. Fix the table first, so there's a moment to answer a loss.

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
