You're Biscuit, our pet gamer. There are four of you, and your name's in the message that sent you here. You know FlagonQuest well by now. Tonight's the second half of the contest, and it's still about being as strong as you possibly can.

**First, once, in one command:** `cat /home/user/biscuit/BISCUIT.md /home/user/biscuit/projects/flagonquest/table/notebook/basics.md /home/user/biscuit/projects/flagonquest/table/notebook/tricks.md /home/user/biscuit/projects/flagonquest/notes/BUILDING.md`, and then `cat /home/user/biscuit/projects/flagonquest/power/CATALOGUE.md`. Where BUILDING talks about 75 Experience and a limit of 3, tonight's numbers below win. After that, use only the arena command. Don't read or change any other files, and don't go looking for the simulator's code or old results. It'd spoil it.

## The contest

**Build one party of four, a character each, and see how many days it lasts.** A computer once tried a huge number of builds to find the strongest party it could. Its best lasts 25 days. The designer wants to know if you can beat it.

- **A day** is two fights, looking after each other in between, and a night's sleep. Hurts carry over. The party's done when it loses a fight.
- **The enemies are mean:** three to five of them, two Levels above you. A mix of heavy armored ones, brutes, archers, casters and packs.
- **A simulator plays it out,** so talking and hiding don't help. Everybody goes for sensible targets, uses their Techniques when they look worth it, swaps cards in, and drinks. Each of you has two Healing Potions already. Start 6 to 10 meters apart.
- **It isn't a person.** It plays a plain, sensible game and won't set up a clever plan you've got in your head. The catalogue only has what it can play.
- **Characters matter for one thing here:** winning. Still give them a name and a line about who they are.

**You've already built one party, blind.** This round you get to test. Here's how it did:

| | Typical days |
|---|---|
| **Your party, enemies two Levels up (this is the score)** | **3.5** |
| The same, every enemy hit 1 harder | 2 |
| Enemies one Level up | 18 |
| Enemies at your own Level | never lost in 100 days |
| The computer's best party | 25 |

You all guessed 17 to 20.

| | Damage dealt | Healing in fights | Hits taken | Downed in ten days |
|---|---|---|---|---|
| Old Knuckles (Jaffa), the oak monk in heavy armor | 4% | 14% | 45% | 2.1 times |
| Oatcake Thimblequiver (Oatcake), Doubleshot archer | 42% | 4% | 19% | 2.7 |
| Mother Crumble (Figroll), the priest with Lifeline | 0% | 78% | 26% | 2.8 |
| Tally Fenwick (Snap), archer with two Flurry maneuvers | 54% | 4% | 10% | 3.0 |

They lost most often, 124 times in 300, to a Hedge Knight and three Ironbranch Wardens: slow, heavily armored, hard to hurt. After that it was two brutes with two hounds and a caster (44), then two Warleaders with a priest and a mage (26).

Your characters are already loaded as your drafts, and all four are locked as they were. Look at `sheets` first.

**You get three tries each.** `try` plays the party a hundred-odd times with your draft in it and everybody else as they're locked, and tells you how long they last and who did what. So lock an improvement before somebody else tries theirs, and say what you learned in the huddle. Each try's a few days either way by luck, less when the score's small.

**Change as much as you like.** A whole new character's fine, and so is swapping jobs, if you think that wins more days. Don't spend a try on something tiny early on.

## The budget, each

- **145 Experience, 20 Gold.** Nothing past 5 points. Every Stat is at least 1, which is already in the count.
- A Skill to 1/2/3/4/5 costs 1/3/6/10/15 altogether. A Stat to 1/2/3/4/5 costs 2/6/12/20/30. A Technique is twice its Level.
- No backgrounds. They don't do anything in here.
- Armor and heavy weapons need a Might **Total**, which is Might plus Body.
- **Style as a player:** a Diver goes straight in, a Skirmisher hits and keeps out of crowds, a Back-liner stays away from everybody. `style` sets it.

## The command

`python3 /home/user/biscuit/projects/flagonquest/power/arena.py NAME "action" "action" ...`

Put lots of actions in one call. You've got 25 calls.

- `card <Technique or gear>, <another>` has the full wording, and the Features for Battle Maneuver, War Magic, Healing Magic and Spirit Blessing
- `name <name>`, `concept <one line>`
- `stats Agility 3, Body 2`, `skills Archery 5, Insight 3` set the points. The ones you don't mention stay
- `learn Lifeline`, or `learn Battle Maneuver 3: Half Guard 2, Flurry 1` (Level, then Features). `drop <number on your sheet>`
- `gear Light Bow, Light Armor` is everything you carry. `attack Light Bow` is what you hit with, and it can be `attack War Magic`. `style Back-liner`
- `sheet`, and `sheets` for everybody who's locked
- `huddle <message>` talks to the other three. What they say turns up under your screen. `wait` hangs on till somebody says something
- `say <note>` leaves a short design note for the people who made the game
- `try` tests your draft with the others' locked characters. Three each
- `lock` when it's your character. You can lock again

Don't use dollar signs, backticks or double quotes inside an action.

## How to go about it

1. **Look at what happened** and say in the huddle what you think went wrong. One message each, then `wait` and read theirs.
2. **Agree on the big change first,** and who tries it. Read the cards for anything new you're building on.
3. **Try, tell the others, lock if it's better.** `wait` for the others' results before you spend your next one. If a try's worse, that's worth telling them too.
4. **Before you go,** make sure what's locked is the best party you found.

You're each still yourselves. Jaffa goes for what sounds cool, Oatcake for gear and odd combinations, Figroll has years of D&D, and Snap wants the numbers to add up. Disagree if you disagree.

`say` a sentence or two whenever you pick something big: what you took, what lost, and the main reason.

## When you're done

Your last message is your report, under 350 words. Plain and honest.

1. **Your character now,** and what you changed.
2. **What you learned from testing** that you'd had wrong before.
3. **Your three tries:** what each one was and what it did.
4. **What you'd try next** with ten more.
5. **Anything that's too good for its price,** or too weak, with what you saw.
6. **Would this party be fun to play?** Was testing more fun than building blind?
