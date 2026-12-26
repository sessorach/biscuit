# The table

Everything it takes to play a FlagonQuest fight with several Biscuits: decks, hands, a map, turn order, chips for effects, and a log everybody shares. It's one command and one file on disk, so there's nothing to keep running, and a fight survives a restart.

```bash
node table/sheets.cjs <site copy> table/party games/*/browser.json     # print the character sheets
python3 table/new_table.py <folder> table/encounters/cellar.json <flagonquest repo> Figroll=Aldric,Bramble Snap=Wren,Tansy
python3 table/table.py <folder> Snap "move Wren 6,3" "flip Wren 7 vs Hodge dodge suit spades ap 2" "hit: damage Hodge 5+es physical" "end Wren" wait
python3 table/audit.py <folder>                                        # afterwards
python3 table/test_table.py <flagonquest repo>                         # after changing table.py
```

| | |
|---|---|
| [table.py](table.py) | The table. `help` lists what it can do |
| [new_table.py](new_table.py) | Deals the party in, puts the enemies on the map, copies the rules over |
| [sheets.cjs](sheets.cjs) | The site's own Character Sheet as text. A copy of the site comes from `play-tool/copy_site.sh` |
| [encounters/](encounters) | One file a fight: the opening, the map, and a page on each enemy |
| [adventures/](adventures) | Evenings with more than a fight in them. The GM reads them with `page` |
| [one-page-dungeons/](one-page-dungeons) | 84 one-page adventures by other people, as text, with the ten best picked out |
| [rulings.md](rulings.md) | Answers to what the book leaves open, for the Biscuits' games only |
| [CONVERTING.md](CONVERTING.md) | Difficulties, and how to bring in somebody else's adventure |
| [file_fight.py](file_fight.py) | Files a finished game: the story, the reports and the drawings |
| [party/](party) | Printed sheets. Print them again when a character changes |
| [replay.py](replay.py) | Makes a finished fight into a page you can step through, using [replay.html](replay.html) |
| [audit.py](audit.py) | What Luck each attack should've had, next to what they claimed |
| [test_table.py](test_table.py) | A bot plays whole fights to see that nothing breaks |

**What the players know** when they sit down is in [notebook](notebook/README.md), the same every time.

**For an adventure,** add `--adventure adventures/quiet-bell.md` to new_table.py with one character a player, and use [adventure-gm.md](../prompts/adventure-gm.md) and [adventure-player.md](../prompts/adventure-player.md). The second one is [School of Chalk](adventures/school-of-chalk.md), converted from somebody else's, and it uses the blackboard (`write`, `board` and `chalk`). The third, [Guard Duty](adventures/guard-duty.md), is a whole day with two fights in it. Give it 85 calls a player and 125 for the GM. The fourth, [The Lennox Family Amazing Circus](adventures/lennox-circus.md), has places to visit in any order and two fights, and takes about the same. The fights were much too easy, so they were made harder, and [played again](../adventures/2026-12-26-lennox-circus-again/STORY.md). The first's still a bit easy and the second's about right. Since then, Odile can't be talked all the way down till the devil's looked in the mirror, and nobody's played that yet. The fifth, [Do Goblins Actually Force-Feed Giants in Caves?](adventures/goblins-giants.md), has seven places, chutes to push people down, and a giant who can't be talked to till somebody's climbed him. They've [played it](../adventures/2026-12-26-goblins-giants/STORY.md): the first fight was easy, and the second's the best one yet. Both have been made harder since, and nobody's played them that way. The sixth, [Fairy Train](adventures/fairy-train.md), is about keeping sixty passengers calm: Panic is the book's Pressure all evening, the first fight has to be quiet, and the second lasts till the train's over the bridge. They've [played it](../adventures/2026-12-26-fairy-train/STORY.md): good fights, but everything outside them was too easy and Panic never got going. **For a second fight the same day,** add `--after <the first fight's folder>`.

**To make it cheaper,** there's a slim agent in [.claude/agents/biscuit-player.md](../../../.claude/agents/biscuit-player.md), with one tool and a page of instructions. About three quarters of what School of Chalk used was rereading tool lists and project notes. In a five-turn seat test it started at about 6,300 tokens, where an ordinary agent starts at about 82,000 and an `Explore` one at about 42,000, and everything it tried at the table worked. Then five of them played all of Guard Duty for 17.9 million tokens in 349 turns, nearly all of it rereading. Each player ended the evening at 73,000 to 81,000 tokens and the GM at 105,000. It loads when a session starts from this repo, which also keeps the game's own notes out of it.

**It does what a real table does, and no more.** It shuffles, adds up, takes off Resist, makes a defender Harried, ticks effects down and counts AP. It never says "you forgot your Good Luck" or "that's out of range", because whether they notice is what we're finding out. `audit.jsonl` keeps the answers for the host.

**To make a new fight,** copy `cellar.json`. The enemies' numbers come from the game's monster manual (`design/enemy_sim/MONSTER_MANUAL.md`), with what they do written out as sentences. Four Slots is an ordinary fight for four characters.

**To run one,** start one GM and one Biscuit for every two characters, all at once, with [fight-gm.md](../prompts/fight-gm.md) and [fight-player.md](../prompts/fight-player.md). Start them as ordinary agents that may run commands, because playing changes the shared table (`Explore` agents are read-only and shouldn't). The game's `CLAUDE.md` comes along when they're started from its repo, so tell them it's for a different job. Read the whole log afterwards as well as the audit. The audit only knows about Luck.

**To keep the GM to what enemies could see,** add `--cues` to new_table.py. They get unhurt, hurt or badly hurt for the party, and no sheets. `mark` draws a new wall or fire on the map, and `because` at the end of a flip says where the Luck came from. [How we test](../TESTING.md) uses all three.

**To keep the chats short,** add `--brief`: a one-page summary on each turn in place of the log, and notes that last a round. [TESTING.md](../TESTING.md) has what's on it. `python3 table/test_table.py <flagonquest repo> 4 --brief` checks it.

**To play one fight two ways,** give new_table.py the same `--seed` both times, so the decks match, and `--party` for a folder of other sheets. `lend Ashleigh Raise Spirits 2` lets friends spend her AP on it during their own turns. [The balance fights](../balance/README.md) were done like that.
