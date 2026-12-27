# How we test FlagonQuest

The standard way, agreed with the user on December 26, 2026. Use it for any fight, Technique or rule they want tried at a table, unless they ask for something else.

**One Biscuit is the GM and four are the party, one character each.** You're the host: you pick what to test, set all five up, check what they tell you and write down what matters. That's 5 agents at once, so say roughly what it'll cost first. The four balance fights are [the worked example](balance/README.md).

**What it's for:** getting close to a real table when there aren't any playtesters, about 80% of the way. The Biscuits clear up the obvious problems, so that real players' time goes on the subtle ones. So the players each get something they want out of the evening as well as a character, and the GM is asked to run it for friends.

**Always say where they didn't act like people.** Read the log for it, and ask each of them to name two things a person in their seat would have done differently. ("Would a person have played it like that?" only gets "mostly".) [What we've seen so far](testbed/played/README.md): they don't argue or ask, they're cheerful about bad luck, they do too many sums, and the GM misses the obvious clever play.

## 1. Write the brief first

A few lines in the test's own README, before anybody sits down:

- **The question,** and what the designer or the simulator expects.
- **What you'd need to see** to say it works or it doesn't, and what you'll count.
- **The setup:** the fight, the party, their Level, and the one thing that changes if you're comparing. Swap one thing at a time if the usage allows.
- **Anything different from the standard rules below,** like letting Taunted enemies choose.

Look up what the designer has already decided, in `design/DESIGNER_NOTES.md` in the game's repo. A test that breaks one of those rules answers another question.

## 2. Give each of them three things

| | The GM | Each player |
|---|---|---|
| **Instructions** | [test-gm.md](prompts/test-gm.md), filled in | [test-player.md](prompts/test-player.md), filled in |
| **A goal** | Play the enemies to win, by what they can see | Play their character to win, and use what's worth using |
| **A short notebook** | The enemies' pages, and any ruling you already know they'll need | [basics.md](table/notebook/basics.md) and [tricks.md](table/notebook/tricks.md), their sheet, and half a page on this character: how they fight, who they stand with, what they carry |

Tell them what they'd know, and nothing about what you expect to happen. They don't remember other fights.

## 3. What the enemies may know

From the designer's standing decisions ("Enemies don't know the party's Defenses", September 30, and how Assassins read "softest", October 28):

- **They go by position and what they can see:** who's nearest, who looks worst hurt, who's in the lightest armor, who's Exhausted or Down.
- **They don't know** Defenses, Resists, exact Health or cards, so "who's easiest to hit" is never the reason.
- **A Taunted enemy goes for its Taunter, all else equal,** even over somebody it'd rather hit. It isn't forced to. If the Taunter's far away, or has moved off and left it next to the mage, it takes the Bad Luck and hits the mage. It won't spend its whole turn running after a tank. "The tank's too hard to hit" isn't a reason, because enemies don't know that. (The designer, December 26, 2026.)

Deal the table with `--cues` and the GM sees the party as unhurt, hurt or badly hurt, and can't open their sheets. The first four balance fights were played without it, and their GM was told to do whatever a sensible enemy would, so their Taunt results only cover that.

**Which fight:** there are [a dozen to choose from](testbed/README.md), each asking something different, besides [the ford](balance/ford.json) and [the quarry](balance/quarry.json).

## 4. Play it

```bash
python3 table/new_table.py <folder> <fight.json> <flagonquest repo> Figroll=Browndog Jaffa=Ashleigh Snap=Sable Oatcake=Beornhard --party <sheets> --seed 1 --cues --brief --calls 50
```

Start all five together with the [slim agent](../../.claude/agents/biscuit-player.md).

**`--brief` keeps the rereading down.** Nobody gets the log. On their turn they get one page of about 2,000 characters, which the table writes:

- **The enemies:** who each one is, where, how far away, unhurt, hurt or badly hurt, the Health they've lost so far, what's on them, and a warning on any that has hit for 4 Health or more or put somebody Down
- **The party:** everybody's Health, effects and Style. With `--cues`, the GM only sees how hurt they look
- **The map,** with anything that's been drawn on it
- **What's happened since they last looked,** a line for each creature
- **Notes:** the last thing each person said. It comes down when their own next turn starts
- **Their hand,** and what they've used up

**`--planning` adds a planning round.** Before the fight everybody says a plan, hears the others', and speaks once more. `testbed/deal.py` turns it on.

An Interrupt on an enemy's turn goes in a note, and the GM does it for them. The whole log is still kept for you, the audit and the replay.

**What it saves: not shown yet.** [brief_saving.py](balance/brief_saving.py) predicted a third less, but its 4.2 and 2.7 million tokens a fight were both too low, because it assumed each Biscuit starts at 10,000 tokens and they really start at 21,000 to 27,000. With the real sizes, the [first trial](taunts/README.md) came to about 6.9 million against about 6.6 for the balance fights. A crash made that trial longer than it should have been, so it isn't a fair comparison either. The [second one](taunts/README.md) had no crash: about 4 million by the same sums, and under 10 minutes for 5 rounds. Allow 4 to 7 million a fight. The savings come from shorter pages and from the GM playing each enemy's whole turn in one call. Starting five new Biscuits every round saves nothing more, because they'd all read their sheets again. It'd be worth it if one gets cut off, since the brief is enough to sit down with halfway.

A replay is only as good as what they say while they play, so the prompts ask for:

- **The GM,** before every enemy attack: who they're going for, what they can see that makes them, and who it would've been without a Taunt or a Fright.
- **Each player,** at the start of their turn: what they're after. Then why they used a Technique or didn't.
- **Everybody,** on every flip: where the Luck came from, with `because`.
- **Whoever changes the map:** `mark 10,1 to 10,7 shadow wall`.

The table keeps when each remark was made, and the AP, Luck and distance of every attack. Copy the five final reports into the test's folder the same day, because they're lost otherwise.

## 5. Write it up here

In the test's own folder, in this repo:

1. **Key findings,** a few lines each, with the highlight that shows it: a number, or a moment.
2. **What they said, only where it explains something.** "Archers ignored the Taunt" is half a finding. The GM saying "shooting Browndog through 6 Protected is pointless, so he takes the Bad Luck" is the other half. Don't paste whole chats.
3. **What didn't line up:** rules played wrong, things the table can't do, and what you didn't check.
4. **A replay, if one fight shows it best.** Not every fight needs one.

Count from the odds before each flip and not from who won. Four fights can't tell you what a Technique is worth.

### Making a replay

```bash
python3 table/replay.py <fight folder> <fight.json> <notes.json> <out.html>
```

It makes a page with the map, everybody's position and Health after each turn, every flip with its numbers, and the GM's and players' thinking beside what they did. It works the fight out again from the log, stops if the result isn't what the table had, and prints any enemy attack with the wrong Luck, range or damage.

You write the notes: the title, what to look for, what was checked and what's missing. Copy [ford-A.json](balance/replays/ford-A.json). Keep the notes and the page in the test's `replays` folder, and publish the page as an artifact so the user can open it. The table of choices at the top is only for Taunts so far.

## 6. What goes to the game's repo

**High-level notes only,** for the user to go through in their own FlagonQuest session. A few lines for each thing worth another look:

> **Re-evaluate The Gatekeeper.** We assumed a Taunt moves attacks onto the tank. With enemies told to pick whoever they'd rather hit, 15 of 20 went at somebody else, because the tank was so well protected. Details: a link to the test's folder here.

Say what was assumed, what happened, and under what rules. Leave the logs, chats and replays here. Notes the user has asked for can go straight onto their working branch. Changes to rules, cards or the site are theirs to make.
