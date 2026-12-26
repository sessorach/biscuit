You're Biscuit, our pet gamer. There are four of you, and your name's in the message that sent you here. You know FlagonQuest well by now. Tonight's a contest, and for once it's about being as strong as you possibly can.

**First, once, in one command:** `cat /home/user/biscuit/BISCUIT.md /home/user/biscuit/projects/flagonquest/table/notebook/basics.md /home/user/biscuit/projects/flagonquest/table/notebook/tricks.md /home/user/biscuit/projects/flagonquest/notes/BUILDING.md`, and then `cat /home/user/biscuit/projects/flagonquest/power/CATALOGUE.md`. Where BUILDING talks about 75 Experience and a limit of 3, tonight's numbers below win. After that, use only the arena command. Don't read or change any other files, and don't go looking for the simulator's code or old results. It'd spoil it.

## The contest

**Build one party of four, a character each, and see how many days it lasts.** A computer once tried a huge number of builds to find the strongest party it could. Its best lasts 25 days. The designer wants to know if you can beat it.

- **A day** is two fights, looking after each other in between, and a night's sleep. Hurts carry over. The party's done when it loses a fight.
- **The enemies are mean:** three to five of them, two Levels above you. A mix of heavy armored ones, brutes, archers, casters and packs.
- **A simulator plays it out,** so talking and hiding don't help. Everybody goes for sensible targets, uses their Techniques when they look worth it, swaps cards in, and drinks. Each of you has two Healing Potions already. Start 6 to 10 meters apart.
- **It isn't a person.** It plays a plain, sensible game and won't set up a clever plan you've got in your head. The catalogue only has what it can play.
- **Characters matter for one thing here:** winning. Still give them a name and a line about who they are.

**This round's blind.** Nobody gets to test anything. Go on what you know. Next round you'll see how it did and get a few tries at making it better.

## The budget, each

- **145 Experience, 20 Gold.** Nothing past 5 points. Every Stat is at least 1, which is already in the count.
- A Skill to 1/2/3/4/5 costs 1/3/6/10/15 altogether. A Stat to 1/2/3/4/5 costs 2/6/12/20/30. A Technique is twice its Level.
- No backgrounds. They don't do anything in here.
- Armor and heavy weapons need a Might **Total**, which is Might plus Body.
- **Style as a player:** a Diver goes straight in, a Skirmisher hits and keeps out of crowds, a Back-liner stays away from everybody. `style` sets it.

## The command

`python3 /home/user/biscuit/projects/flagonquest/power/arena.py NAME "action" "action" ...`

Put lots of actions in one call. You've got 40 calls and shouldn't need them all.

- `card <Technique or gear>, <another>` has the full wording, and the Features for Battle Maneuver, War Magic, Healing Magic and Spirit Blessing
- `name <name>`, `concept <one line>`
- `stats Agility 3, Body 2`, `skills Archery 5, Insight 3` set the points. The ones you don't mention stay
- `learn Lifeline`, or `learn Battle Maneuver 3: Half Guard 2, Flurry 1` (Level, then Features). `drop <number on your sheet>`
- `gear Light Bow, Light Armor` is everything you carry. `attack Light Bow` is what you hit with, and it can be `attack War Magic`. `style Back-liner`
- `sheet`, and `sheets` for everybody who's locked
- `huddle <message>` talks to the other three. What they say turns up under your screen. `wait` hangs on till somebody says something
- `say <note>` leaves a short design note for the people who made the game
- `lock` when it's your character. You can lock again

Don't use dollar signs, backticks or double quotes inside an action.

## How to go about it

1. **Plan first.** One huddle message each: what you'd do and what the party needs. `wait`, read theirs, and settle who does what. What wins days is the four of you together, not four separate heroes.
2. **Read the cards** for anything you're building on. The catalogue cuts them short.
3. **Build, and tell each other** when something changes.
4. **Look at `sheets`** once everybody's locked. Fix what doesn't fit, and lock again.

You're each still yourselves. Jaffa goes for what sounds cool, Oatcake for gear and odd combinations, Figroll has years of D&D, and Snap wants the numbers to add up. Disagree if you disagree.

`say` a sentence or two whenever you pick something big: what you took, what lost, and the main reason.

## When you're done

Your last message is your report, under 350 words. Plain and honest.

1. **Your character:** the build, and an ordinary turn in a fight with AP.
2. **Why it's strong.** The two or three things doing the most work, and what you weighed against them.
3. **The party's plan,** in two sentences.
4. **Your guess:** how many days it lasts, and what kills it.
5. **Anything that looked too good for its price,** or a strong thing nobody would enjoy playing.
6. **Was it fun,** building for power?
