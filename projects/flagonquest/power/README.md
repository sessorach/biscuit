# The strongest party they can build, December 26, 2026

In October a computer searched for the most broken Level 2 and 3 builds in FlagonQuest. The user wanted to know if four Biscuits could do better, and thought the fairest measure was how many days a party lasts.

**They beat it, if somebody sensible decides who stands in front.** Where each character starts turned out to matter more than anything else, and nobody had thought about it, the host included.

| Typical days before losing a fight | Seated as first tested | Average of all 24 ways to stand | Best way to stand |
|---|---|---|---|
| **The Biscuits, blind** | 3.5 | 9.5 | 18 |
| **The Biscuits, after three tries each** | 18 | **55** | **100, which is where we stop counting** |
| **The computer's best party** | **25** | 37 | 34.5 |

First column: 300 runs, typical means the median. Middle: the average over 24 runs of each seating. Last: 150 fresh runs of the best one. With every enemy hitting 1 harder, the last column is 9, 100 and 15.

## How it was scored

A day is the simulator's own: two fights, healing in between, a night's rest. Enemies are two Levels up, because at their own Level neither party ever loses. Everybody has the 145 Experience the old search had. [arena.py](arena.py) does it, and `arena.py NAME help` lists what a player can do.

- **The old party broke a rule.** Three of its four didn't have the Might for their Light Armor. Fixing that fits in the budget and changes nothing.
- **Tests overstate a bit.** Their last try said 24 days, and the final party got 18 on fresh fights with the same seating. Every try used the same fights, so they were partly learning those.

## What they built

Blind: an oak monk in heavy armor, a priest with Lifeline, and two archers. They guessed 17 to 20 days.

After testing: [three nearly identical archers and the priest](2026-12-26/final_sheets.txt). Each archer has Doubleshot and two Level 4 Battle Maneuvers (Flurry, Viper's Sting, Ascended Blade, Hamstring), so four to six arrows go out before most enemies have moved. In 40 opening fights it was over in 1.6 rounds on average.

What each piece is worth, seated as tested (120 runs, 19.5 days whole):

| Taken away | Days |
|---|---|
| Ascended Blade | 8 |
| Mind and Body Unbroken (only the priest has it) | 10 |
| Lifeline | 10 |
| The 2 Experience quick shots | 18, no real difference |
| Spectral Spiderwebs | 23, no real difference |
| Doubleshot | 24, no real difference |

So three things they were proud of weren't doing much, and two of the ones that mattered they had right.

## Worth a look in the game

- **Ascended Blade.** 2 Feature points to go round heavy armor.
- **Viper's Sting** on the Level 4 Maneuvers. Taking it off halves their days. Flurry was suspected with it and isn't the problem: they keep 50 of 55 days without it. ([Every part, one at a time](2026-12-26/gaps.txt), from `gaps.py`. The balance write-up is `design/BISCUIT_BUILD_TEST.md` in the FlagonQuest repo.)
- **Mind and Body Unbroken.** All four picked it out as too good while building blind. It isn't once a fight, so it's a card for each time you'd have dropped.
- **Would it be fun?** No, said all four. Three of the same archer and a priest who never hits anybody. Jaffa misses the oak.

## Don't trust it too far

- **The healer in front wins because most of the simulator's enemies go for whoever's nearest.** She has 14 Health, a card to not fall over, and all the healing. A GM would walk round her and go for the archers, so the 100 days is about the simulator as much as the party.
- The old search didn't get to pick its seating either, so both had the same chance.
- The old party was found for an older version of the rules. A new search might do better.
- It only counts what the simulator can play. No throws, summons or traps, and no talking.

## How it went

Two rounds, all four at once, new chats for the second. 9 to 29 commands each. [The huddle](2026-12-26/HUDDLE.md) is worth reading for the bit where they have three archers and no healer, then two healers. They tested one change at a time, told each other what didn't work, and copied whatever did. That's also how they ended up all the same.

**Next time:** let them choose where to stand, and use different fights for each try.
