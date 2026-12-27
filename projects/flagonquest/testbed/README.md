# A dozen test fights

Made on December 26, 2026 at the user's request, so that one party can be tried in different places and not in the same fight over and over. The first five have been played: see [what came of them](played/README.md). [All the maps on one page](index.html).

| Run | Fight | What it asks | Slots |
|---|---|---|---|
| 1 | [The plank](encounters/plank.json) | Will enemies ignore a Taunter who's stuck on the wrong side of a chasm? | 5 |
| 2 | [Three levers](encounters/foundry.json) | Does a Taunt stop somebody who has a job to do? | 5 |
| 3 | [Steam and stepping stones](encounters/volcano.json) | Will a Taunted enemy walk through fire to get to the tank? | 5 |
| 4 | [The noisy barn](encounters/barn.json) | Can a Taunt keep one big enemy off a bystander? | 4 |
| 5 | [Dogs in the snow castle](encounters/bear.json) | Can a Taunt pull a pack off people it's already holding? | 5 |
| 6 | [Get to the ford](encounters/retreat.json) | Can the tank hold a crowd while everybody else runs? | 5 |
| 7 | [The temple that walks](encounters/temple.json) | Can you Taunt somebody you can't catch? | 5 |
| 8 | [Both ends of the corridor](encounters/crypt.json) | What does one tank do when the enemy comes from both sides? | 5 |
| 9 | [The yellow light](encounters/flame.json) | Do Frights and Taunts get in each other's way? | 5 |
| 10 | [The other party](encounters/rivals.json) | What happens when they've got a tank too? | 5 |
| 11 | [The emperor and the hole](encounters/golem.json) | What's a Taunt worth against one boss? | 4 |
| 12 | [Kelp](encounters/whale.json) | Does a Taunt still work when the tank can't move? | 5 |

**To deal one,** follow [TESTING.md](../TESTING.md) with `testbed/encounters/<name>.json`. The special rule is on everybody's map. The GM should read it out before `start`, and check it at the end of each round.

- **Numbers** are the FlagonQuest monster manual's at Level 3, with 1.5 times the Health, like the ford and the quarry. The hazards' numbers are ours: +6 (3 + Level) and about one weapon hit. They're suggestions.
- **Strength:** [sim.json](sim.json) has the simulator's results on open ground, 150 fights each. The yellow light is much the hardest (84% wins, somebody Down in 69%). The rest win 95% or more. It doesn't know about the terrain or the special rules, so treat it as a rough guide.
- **Checked:** a bot dealt each one and played two rounds of plain attacks through the table. Only the first five's special rules have been played.
- **Quicker:** `python3 deal.py <name> <new table folder> <flagonquest repo> [seed]` deals the table and writes everybody's instructions into `played/<name>/prompts`. Add `--double` to try Bad Luck twice for ignoring a Taunt or a Fright.
- **To change one,** edit [fights.py](fights.py), then run `python3 build.py <flagonquest repo> --sim` and `python3 page.py`.

**Where they're from:** each starts from an entry in the 2022 One Page Dungeon Contest, by way of [our summaries](../table/one-page-dungeons/README.md). The fights and wording are ours. Each one names its author and license, and is shared under that license, which is always CC BY-SA.
