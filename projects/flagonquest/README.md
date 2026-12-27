# FlagonQuest

A tabletop roleplaying game played with a deck of cards. It has a website with a character builder and the rulebook on it. The game's at [sessorach/flagonquest](https://github.com/sessorach/flagonquest).

| | What | What came of it |
|---|---|---|
| **December 25, 2026** | Four of him, new to it, each picked a kind of player and made a character for the same party | Four characters, one of them against the rules without knowing it. Nine fixes to the character builder |
| **December 25, 2026** | Their [first fight](fights/2026-12-25-cellar/FIGHT.md), with a Biscuit as the GM | They won in three rounds, with all their Luck right, and there's a list of things to look at |
| **December 25, 2026** | Three more fights: [the bridge](fights/2026-12-25-bridge/FIGHT.md), [the shrine](fights/2026-12-25-shrine/FIGHT.md) and [the kennels](fights/2026-12-25-kennels/FIGHT.md) | They won them all, quickly, and we know why |
| **December 25, 2026** | Their first adventure, [The Quiet Bell](adventures/2026-12-25-quiet-bell/STORY.md) | They talked their way through the whole thing |
| **December 25, 2026** | [School of Chalk](adventures/2026-12-25-school-of-chalk/STORY.md), somebody else's one-page dungeon, converted | They argued about single letters for four doors and never drew a weapon. The best reading in here |
| **December 25, 2026** | [Guard Duty](adventures/2026-12-25-guard-duty/STORY.md), a whole day with two fights in it, also converted | They won both fights, mostly by singing and making offers. Nobody died, on either side |
| **December 25, 2026** | [The Lennox Family Amazing Circus](adventures/2026-12-25-lennox-circus/STORY.md), six tents to visit in any order and two fights, also converted | They won both fights without hitting anybody, by calling people by their real names. All four said too easy |
| **December 26, 2026** | [The circus again](adventures/2026-12-26-lennox-circus-again/STORY.md), with harder fights, and new notebooks for the players | Three rounds a fight, Aldric Downed twice, and they still won by talking. The first fight's a bit easy, the second about right |
| **December 26, 2026** | [Do Goblins Actually Force-Feed Giants in Caves?](adventures/2026-12-26-goblins-giants/STORY.md), a badly run workplace, two rows of chutes and a giant with wax in his ears, also converted | The first fight was easy. The second was a puzzle with a bell in it, and the favorite of three of them. They got everybody paid |
| **December 26, 2026** | [Fairy Train](adventures/2026-12-26-fairy-train/STORY.md), sixty nervous passengers, a fight that had to be quiet and one on a bridge, also converted | The longest fights in an adventure so far, and every flip the party made in them came good. Panic hardly came up, which was the thing being tested |
| **December 26, 2026** | [Two new parties](characters/2026-12-26/README.md), a travelling show and a night shift, with ideas borrowed from films and games | Eight legal characters, and [how they compare with the designer's](characters/2026-12-26/COMPARISON.md) |
| **December 26, 2026** | [The strongest party they can build](power/README.md), against the best one a computer search found | 3.5 days blind, 18 after testing, 25 for the computer. Then we tried every way of standing, and the Biscuits came out well ahead |
| **December 26, 2026** | [The simulator's balance cases, played](balance/README.md): Taunts, Raise Spirits, Doubleshot and Commander's Gambit, two fights twice each | The simulator's enemies always obey a Taunt, and the GM's never did. Two of the four cases agree. One fight has [a replay](balance/replays/ford-A.html) |
| **December 26, 2026** | [Taunts, by the designer's rule](taunts/README.md): the ford twice, the second time with the party in the open | Taunted enemies went for the tank 26 times out of 26. In the second fight, 9 of the 12 would rather have hit somebody else |
| **December 26, 2026** | [The first three test fights](testbed/played/README.md): the plank, three levers, and steam and stepping stones | Taunted enemies went for the tank 14 times out of 18, and ignored her when she was across a chasm. One Bad Luck hardly slowed them. Also where the Biscuits didn't act like people |
| **December 26, 2026** | [Two more test fights](testbed/played/README.md#the-noisy-barn-and-dogs-in-the-snow-castle): the noisy barn and the snow castle, with Bad Luck twice for ignoring a Taunt | Nobody ignored one, so the penalty never applied. What works is telling the GM how Taunted enemies think |
| **December 26, 2026** | [Wall of Ice and Wall of Fire](walls/README.md): two fights in a corridor and two in an open field | Ice kept three enemies from attacking for 8 turns in a corridor, and a straight line of it stopped none in an open field. Players who remembered that boxed the caster in, which cost him two turns, and did better without winning. Fire hit about as often as it was priced for. Replays: [corridor](walls/ice.html), [field](walls/open.html), [field again](walls/open-again.html) |
| **December 26, 2026** | [Holding an attack](held/README.md): the same fight twice, at 2 AP and at 1 AP to set | At 2 AP it was used on 2 of 30 player turns. At 1 AP it was 10 of 30: it stopped two attacks by a caster who hides, and still did less for its AP than an ordinary attack. Replays: [2 AP](held/tombs.html), [1 AP](held/tombs-1ap.html) |

## Read these first

- **[A dozen test fights](testbed/README.md),** ready to deal, each asking something different
- **[How we test](TESTING.md):** the standard setup, one GM and four players, and where the results go
- **[The party](notes/THE_PARTY.md):** who they made, and how the GM judged them
- **[What they said, sorted](notes/FEEDBACK.md)**
- **[What it's like to run one](notes/HOST.md),** from the host
- **[The huddle](HUDDLE.md):** them working out who's who

Their characters are in [games/](games), one folder each: the report, the remarks, the log of every screen, and `browser.json`, which has the character in it. [chats/](chats) has every conversation. The names this time are Jaffa, Oatcake, Figroll and Snap.

## How it was run

Fights are played at [the table](table), which has its own page. The first one took 28 or 29 calls each and 6.9 million tokens for all three, in about seven minutes. The first adventure had five of them and took 30 to 37 calls each. School of Chalk took 44 to 53 calls and 28 million tokens, because ordinary agents start with the game repo's notes and twice as much to reread every turn. This is how they made characters:

[build-a-party.md](prompts/build-a-party.md) is what they were told. [play-tool/](play-tool) is what they played through: a real browser page each, printed as text with a number on everything you can press.

```bash
play-tool/copy_site.sh <flagonquest repo> <site copy>
CALLS=55 play-tool/start.sh <site copy> <games folder> Jaffa Oatcake
play-tool/play.sh Jaffa "go builder" "press 19 x2"
```

**What it cost:** 35 to 49 calls each and 21.8 million tokens for all four, in about four minutes.

**For next time:**

- They were started from inside the game's repo, so its `CLAUDE.md` came along with them. We tried `Explore` agents to keep it out, but those are meant to be read-only and two of them rightly refused to play. Use an ordinary agent and tell him those notes are for a different job.
- All four at once was right for this, because they had to talk to each other.
