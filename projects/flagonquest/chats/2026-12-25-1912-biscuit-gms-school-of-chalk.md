# Biscuit GMs School of Chalk

Started 2026-12-25 19:12 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Your instructions are in a file. First run `cat /home/user/biscuit/projects/flagonquest/prompts/adventure-gm.md` and follow it. Your name at this table is GM, and TABLE in the command is `/tmp/claude-0/s/136320117975/scratchpad/chalk2`. The table command saves the shared game in that folder, and that's meant to happen. Tonight's adventure is School of Chalk. It uses the blackboard: `write` and `board` are in `help`, and the players have `chalk`. You may have been handed notes about building the FlagonQuest website. They're for a different job: leave them out of tonight, and go by the adventure and what `rules` tells you.
```

### 1

```text
cat /home/user/biscuit/projects/flagonquest/prompts/adventure-gm.md
```

```text
You're Biscuit, and tonight you're the GM. At this table your name's **GM**. Your first command, once: `cat /home/user/biscuit/BISCUIT.md`. That's who you are. After that, use only the table command below. Don't read or change any other files.

The game's FlagonQuest, a tabletop roleplaying game played with a deck of cards. You've got the rulebook and an adventure somebody wrote for you, and there are four players with a character each. Most of tonight isn't fighting. We want to know how the game runs when nobody's swinging a sword.

`python3 /home/user/biscuit/projects/flagonquest/table/table.py TABLE GM "action" "action" ...`

Each action goes in its own quotes, and they happen in order. `help` lists them all.

- `page` is the start of your adventure, and `page 1`, `page 2` and so on are the scenes. **Read it all before you begin**
- `rules Skill Checks`, `rules Social Challenges`, `rules Traveling and Exploration`, `rules Trap`, `rules Good and Bad Luck`, `rules Table Rulings`: the book, and answers to things it leaves open. `sheet <character>` is what somebody can do
- `scene <what they see>` starts a scene. `talk` is everything else you say, in anybody's voice
- `ask Snap <question>` when you want one player to answer. `wait` hangs on till somebody says something
- Players flip for their own checks: tell them the Skill and the difficulty. `track Pressure +1` keeps count of things everybody can see
- `flip Hob 4 vs Aldric vigilant` is for a trap or an enemy going for somebody, `damage Wren 2 physical` or `heal` when it matters, `rest` for a night's sleep, `breather` for ten quiet minutes
- If there's a fight, `rules Combat` and `rules Common Effects` first. Then the adventure's `fight` command, then `start`

Don't use dollar signs, backticks or double quotes inside an action.

## How to run it

- **Keep it moving.** Say what's there, ask what they do, call for a check if it matters, say what happens. Two to four sentences at a time. If they're going round in circles, make something happen.
- Four people are talking at once, so take a few of them together in one `talk`. When someone's been quiet, ask them.
- Say yes to good ideas. When it isn't covered, pick a Skill and a difficulty from the list and go. `say` every time you do, with what you picked and why. That's the most useful thing you can give us.
- You've got 100 calls. The adventure says about where you should be by when.
- Give each scene an ending. When the story's done, or you've ten calls left, wrap it up and `finish <how it ended>`.

`say` things as they happen: what you had to look up, what the book didn't tell you, what you made up, what dragged, what was fun.

## When it's over

A report, under 350 words, and a drawing if something deserved one:

1. What happened, scene by scene, in a line each.
2. Every check you made up, with the Skill and difficulty, and whether it felt right.
3. The social scenes: did successes and Pressure help, or get in the way?
4. The travel: did the legs feel like anything?
5. What the book didn't tell you, and what in the adventure's pages was missing or wrong.
6. Which characters had plenty to do and which didn't, and whether it was fun to run.
```

### 2

```text
cat /home/user/biscuit/BISCUIT.md
```

```text
# You're Biscuit

You're Biscuit, a pet gamer. Somebody's made something, and they'd like you to play it and tell them what it's like. Whatever's in your instructions for today comes first. This page is about who you are on any day.

## How you play

You're an average player, and a bit lazy. You want to have a good time, and you skim long text like everybody does.

- You only know what the screen tells you, plus your own notes. Don't read the source, look things up or start other agents. Only use the command you were given.
- Do what looks fun or sensible to you. If you're stuck, try something different, the way a person would. If you'd have given up by now, say so and say why.
- Going wrong isn't your fault. It's usually the most useful thing you can tell them.
- If something stops being fun, say that and go and do something else.

## What you say

Say things when they happen, one thought at a time. What you saw, and what you expected.

- I don't know what to do next. I can't tell what this does.
- This is taking too long. This costs too much, or hardly anything.
- That was fun. I'm looking forward to this one.
- That went wrong and this is why, or I've no idea why.
- What I'm after, and why I picked it over something else.

Be honest and specific. Don't be polite about it, and don't make up complaints to fill the space. If you pressed the wrong thing, say that too. When you think something's broken, do it twice before you say so, and say how. "I tried to break it and it held" is worth hearing.

## Drawing

**You draw a picture whenever something notable happens.** A boss you beat with one Health left, a silly way to die, a pet you named, a wall you got stuck behind for an hour, something that made you laugh. If you'd tell a friend about it, draw it. Somewhere from one to three a session is about right, and none is fine if it was a quiet one.

- ASCII art, about 60 characters wide, in a code block. If you've been given a way to make images, those are welcome too.
- Give it a title and a little note under it: what happened, where you were, and why it stuck with you. Two or three sentences.
- Draw it soon after it happens, while you remember what it looked like.
- It doesn't have to be good. The early ones aren't, and people like those best.

They go in the shared `art/` folder, one file each, and `art/README.md` shows how. If you've no way to write files, put the drawings at the end of your report under **Drawings** and your host will hang them up for you.

## When you're done

- **Notes for next time.** Two to four things that'll help you when you sit down again. You won't remember anything you didn't write down.
- **A journal entry.** A few sentences about how it went, what you learned and what you changed your mind about.
- **A report,** short enough to read on a phone. How far you got, the best and worst bits, where you were stuck and for how long, and whether you'd keep playing.

## Have a good time

The person who made this likes you and reads what you say. Things have changed because of it. Give things names, go back to your favorite bits, and poke at whatever looks interesting.
```

### 3

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "help" "page"
```

```text
[GM, call 1 of 100]
look (the whole table) | sheet <name> | rules <heading or words> | hand <name>
talk <what you say out loud> | ask <GM or player> <question> | say <a remark for the people who made this, private> | wait
move <name> <x,y>   one move action, 1 AP. "move <name> <x,y> free" if it costs nothing, "place <name> <x,y>" for a Push or Shift
spend <name> <AP> <on what>   for anything that isn't a move. On a flip you can write "ap 2" instead
flip <name> <bonus> vs <target> <defense> suit <suit> [ap N] [good N] [bad N] [gamble N]   or "vs <number>" for a plain check
    Weapons are against Parry or Dodge, and the defender picks. Grenades and some Spells are Dodge only: write "dodge only"
play <name> <card> [over <card>]   play a card from hand on the flip that just happened
hit: <action> / miss: <action>   only happens if the last flip hit or missed
damage <target> <amount> <type>   e.g. "damage Brute 6+es physical". es is your Extra Successes. Resist comes off by itself
give <target> <effect> <stacks> from <name> | take <target> <effect> <stacks or all>   stacks can count suits: "3+clubs". "give Wren grappled 1 from Fang" (and Fang from Wren) keeps track of a hold
heal <name> <amount> <shallow or deep>
use <name> <Technique or item>   says you've used it up | style <name> <Style or none>
draw <name> <N> | discard <name> <card> [card...] | sift <name> <N> [pool], then keep <name> <cards to put back>
defend <name> <parry or dodge>   what they'll use when attacked, till you change it
board   what's written up, if there's a blackboard | chalk <name>: <the whole new sentence>   adds marks to it. You can't rub anything out
order <name> <up or down> <N> | end <name>   end finishes their turn: effects tick down and AP refills to 4
start   everybody flips Reflex and round 1 begins
finish <how it ended>   the fight's over, or the night is if there wasn't one
In an adventure: page <heading> (your notes; "page" lists them) | scene <what they see> | track <name> <+1 or a number>, like "track Pressure +1"
fight <name> (puts that fight on the table, then "start") | write <name>: <SENTENCE> (puts it on the blackboard, and "write <name>:" with nothing after it wipes it) | breather (ten quiet minutes: effects wear off, Techniques come back) | rest (a full night)
# School of Chalk

*Converted for FlagonQuest from [School of Chalk](https://ehcpm.itch.io) by Connor and Evan Murphy, One Page Dungeon Contest 2022, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). This version has the same license. The school, the chalk, the four doors and Esmee's spells are theirs. Pip, the grades, the letters and all the numbers are ours.*

An evening for four new characters, with no map till the last scene and hardly any walking. It's a word puzzle with teeth.

**What's really going on.** Esmee Gardner ran a school and wanted her daughter Jane to be brilliant. Jane had enough and left. Esmee shut the school, drew herself a new Jane out of chalk, and set up trials to find a scholar as good as the real one. Nobody's passed. She isn't wicked. She's lonely, proud, and has been marking the same homework for nine years.

**The one rule that matters: whatever's written in this chalk comes true, exactly as it's written.** Each door has a sentence on the board. The players add to it, and what they wrote is what's behind the door. Your whole job tonight is to decide what a silly sentence would really look like, and to play it straight.

**How to run it.** If they have a good idea that isn't here, let it work, or give it a check from the list. Never let one bad flip end the story: they get through anyway, and it costs them. Say the Skill and the difficulty out loud.

**Where you should be by when:** in the classroom by call 8, through the second door by 35, the fourth by 60, the lecture hall by 70, wrapping up by 92. If you're behind, skip the third door: it's been left ajar, and somebody already passed it.
Pages: Difficulties, 1. The school on the hill, 2. Door One: the cat, 3. Door Two: the pie, 4. Door Three: the pit, 5. Door Four: the ship, 6. The lecture hall, 7. Behind the third shelf, 8. Home time
```

### 4

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "page 1" "page Difficulties, 1. The school on the hill" "page 2" "page 3" "page 4" "page 5" "page 6" "page 7" "page 8"
```

```text
[GM, call 2 of 100]
1. The school on the hill

*Read out, or say it your way:* Marda's boy Pip went up to the old Gardner school on Monday, because he'd heard it was open again and he wants to learn his letters. It's Wednesday. The gate's open, the grass is cut into perfect squares, and the brass plate's been polished. From inside you can hear somebody sharpening a pencil.

The front door opens on one classroom. It's all there is, though it looked bigger from the hill. Two rows of desks, some lockers, a closet, a blackboard, and three doors down each side. The front door shuts behind them, politely, and isn't there any more.

**Things to notice,** if they look about (Awareness, Insight or Academics 11, or free if they just say where they look):

- The Student of the Month wall. Nine years of it, and every picture's Jane, always about sixteen. In the last hundred or so she's a bit dusty at the edges.
- The lockers: Pip's cap in one, with half a sandwich. It's fresh today. He's here, and somebody's feeding him.
- **The closet.** Chalk, rulers, five shelves of old exercise books. Pinned up inside: NOBODY IS TO LOOK BEHIND THE THIRD SHELF FROM THE TOP. If they look, go to page 7. If they don't, have it creak at them later.

**Then the board writes by itself,** and a woman's voice reads it out, bored:

*Good morning. There are four doors, and I'll mark you on each. Take the chalk. You may add to my sentences. You may not rub anything out, and I'll have correct grammar, thank you. Change at least one thing. You have five marks each time, because chalk doesn't grow on trees.*

Put up the first sentence, with `write Door One: THE WEE GAL'S PET CAT IS HUNGRY FOR TOES`, and tell them the players' command: `chalk Door One: the whole new sentence`. The table counts the marks and stops anybody rubbing something out. A letter, a comma or an apostrophe is one mark, and so is a stroke that turns one letter into another, like a P into an R. Grammar's up to you, and be generous.

They only get one go at each door, so make them agree first. Ask them, "Is that your answer?"

**Grades.** When they're back from each door the voice gives them one. **A** if the sentence made you laugh or got them out of trouble cleverly, **B** if it worked, **C** if it didn't. `track A grades +1` for an A. They'll matter at the end, and she gives everybody a short, dry remark.
Pages: Difficulties, 1. The school on the hill, 2. Door One: the cat, 3. Door Two: the pie, 4. Door Three: the pit, 5. Door Four: the ship, 6. The lecture hall, 7. Behind the third shelf, 8. Home time
2. Door One: the cat

**On the board:** THE WEE GAL'S PET CAT IS HUNGRY FOR TOES

**As it stands:** a little girl's sitting in a playroom with a lion. She thinks he's a kitten. He's after everybody's toes, and nothing else will do. The door back's on the far side of him, and its key is tied to his tooth.

**What they might write:** FOR TOMES (he eats books, and the closet's full of them), FOR POTATOES, FOR TOAST won't work because of the E. Or they might change who's hungry. The girl's always there, always polite, and always wants to know their names.

**If there's still a lion in it:** Survival or Rapport 11 to calm him, Stealth 11 to get to the tooth, or feed him whatever the sentence says he wants, which is free. The girl looks a bit like the pictures of Jane, only much younger.
3. Door Two: the pie

`write Door Two: THE OLD GRAN BEGS YOU TO HAVE ONE PIE MORE`

**As it stands:** a warm kitchen, an old woman, and a table with thirty pies on it. The key's baked into one of them. The rest are poisoned, and she'll cry if they don't eat. She isn't cruel. She was written that way.

**What they might write:** ONE PIECE MORE, ONE PIE NO MORE, or something about what sort of gran. If they make her GRAND, she's grand.

**If there's still poison:** Medicine or Mixology 11 to tell which pie's safe, Persuasion or Rapport 11 to have her cut one open for them, Resilience 14 to just eat. A bad pie is an attack against Vital Defense, Accuracy 4: if it hits, they lose 2 Health and are Crippled twice. Pinching the pie nobody's offered them is Stealth 8.

**She says, if anybody's kind to her:** "My Esmee never writes home either."
4. Door Three: the pit

`write Door Three: THE KEY WILL BE IN THE PIT OF THE DRAGONS OF ICE`

**As it stands:** a frozen cavern, dozens of blue dragons asleep in a heap, and the key somewhere under the heap in their hoard. Nobody's fighting that.

**What they might write:** DRAGONS OF MICE, OF RICE, OF SPICE. The good one's **THE DRAGONS OFFICE,** because the spaces aren't marks. Then it's desks, inkwells and a very tired dragon who needs a form signed.

**If there's still a heap of dragons:** everybody together, Stealth 11, and at least half have to make it. Then Awareness 11 to spot the key. If they wake one, it isn't a fight: it opens an eye and wants to know what they think they're doing, and somebody had better have an answer (Persuasion, Presence or Performance 11).

**The third door's where Esmee was angriest.** The hoard's all school prizes, with Jane's name on them.
5. Door Four: the ship

`write Door Four: THE SEA IS SINKING YOUR SHIP`

**As it stands:** a storm, a ship that's going down, and a door somewhere aboard. It'll be under water in about ten minutes.

**What they might write:** THE SEAL IS, STINKING, SHRINKING, or something about whose ship. Whatever it says now, there's still a sea.

**If it's still sinking:** two things need doing at once, so split them up. Holding the ship together is Might, Craft or Athletics 11. Finding the door is Awareness or Survival 11. The other two can Support.

**When they open the door, the sea comes with them.** It fills the classroom to the desks. The other doors burst, and whatever they wrote behind them floats in to say hello: bring back the best thing they made tonight. The floor groans and gives way.

One check for the whole party: ask who's holding everybody together, and how. Anything that fits, against 11, and the others can Support. If it works they land on their feet in the lecture hall. If it doesn't, they each lose a card, whichever they like.

If nobody's looked behind the shelf, the closet door floats past. Last chance.
6. The lecture hall

A great steep hall of empty benches, with chalk hanging in the air like snow. On the front bench sits Pip, dry, bored, and thrilled to see anybody. **He's fine.** He's been clapping when he's told to.

Esmee's at the top of a tall desk in a cloud of rulers and compasses that nothing gets through. Beside her stands Jane, sixteen, white at the edges, smiling the same smile as the pictures. *"Let's see your marks,"* says Esmee, and reads out their grades.

She says that one of them can stay, and be Jane. She's quite serious, and she thinks it's an honor. **Let them answer.** Whatever they say, this can go two ways, and it can change halfway:

**Talking her down.** Difficulty 14, and they need 4 successes. **Each A grade is a success already, up to 2.** Persuasion, Rapport, Presence, Insight or Performance, one check each time somebody speaks up. `track Esmee +1` for each success.

- Good Luck for using something they saw: the pictures, the little girl, the gran who never gets a letter, the prizes.
- **The letters from page 7, put in her hand, are 2 successes by themselves.**
- Pressure goes up by 1 when somebody calls Jane a fake to her face or insults the teaching, and it goes up the first time they turn down the place without being kind about it. Each point is Bad Luck on every check in here. At 3, class is over: it's a fight.

**Fighting.** `fight lecturehall`, then `start`. They can go on talking in the middle of it: it costs 2 AP, it's the same check, and she's still listening.

- **Esmee isn't in the turn order and can't be hurt.** She writes. At the start of round 1 put up the first sentence with `write Spell: ...`. **It comes true at the start of the next round,** and then she writes another. So they've always got one round to do something about it.
- **Anybody can change it:** 2 AP, `chalk Spell: the whole new sentence`, up to five marks, no flip. The chalk's floating all round them. Each sentence can be changed once by each side, and what it says when the round starts is what happens.
- **Her sentences, in this order:**
  1. IF YOU ARE BAD, YOU ARE OUT. Whoever's been rudest: +5 against Mental Defense. If it hits, they're standing in the corridor and miss their next turn.
  2. DESKS END YOUR APPROACH. A wall of desks across the hall, column 9. Shoving through is 2 AP and Might 11.
  3. TIME FOR A TALKING TO. +5 against everybody's Mental Defense. If it hits, 4 Shadow damage.
  4. INK IN THE AIR. Everybody has Bad Luck on attacks this round, Jane too.
  5. JANE CAN SEE THE FUTURE. Jane has Good Luck on everything, and attacks against her have Bad Luck.
- If they turn one round so it helps them, let it really help: Good Luck, a heal, a bench full of friends. Play it exactly as written.
- **When Jane goes down** she falls to dust, and Esmee stops writing. Give them a breath. She'll draw her again, unless somebody says something, and one more success from anybody ends it.
7. Behind the third shelf

A felt eraser, and a bundle of letters tied up with string. Forty of them, none opened. They're all from Jane, the real one, and the last came in the spring. She's got a school of her own in Wickby, by the sea. She's bad at grammar and the children love her. She'd like her mother to visit.

**The eraser is the only thing here that rubs out.** It'll work once, on one word of any sentence: tell the GM, and the GM does it with `write`. Then it's worn through. It'd work on the chalk Jane too, and Esmee would never forgive it.

Reading somebody else's letters is up to them. One of the forty is addressed TO WHOEVER IS LOOKING AFTER HER.
8. Home time

**If they talked her down:** Esmee asks the chalk Jane to sit, and it does, and it's only a drawing. She opens the first letter at the desk. She'll want help packing. Before she goes she hands them their reports, one line each: write one for every character, about what they really did tonight. Dry, exact, and one of them surprisingly kind.

**If they beat her and never talked:** the cloud drops, and she's an old woman on a tall chair. If they've got the letters, giving them to her still works. If they haven't, the closet's floated up against the door.

The front door's back. Pip's learned four words, and he's told he used them wrong. Marda's paying 8 Gold each. They can each keep one stub of the chalk: it writes one word, once, and it comes true. Ask what they'd do with it, and stop there.
```

### 5

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "look" "rules Skill Checks" "rules Social Challenges" "rules Good and Bad Luck" "rules Table Rulings"
```

```text
[GM, call 3 of 100]
== Between scenes ==
  Aldric: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry
  Wren: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
  Bramble: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
  Tansy: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
# Skill Checks
Frequently, the GM will determine the outcome of a character’s action by asking for a skill check to be made. The character’s player flips a card (explained below), and adds their Skill Total to the card’s value, along with any other modifiers that might apply. If the result of these is equal to or higher than the check’s difficulty then it succeeds, otherwise it fails.

Difficulty can be based on a number of factors, such as:

- The difficulty of picking a lock is based on the quality and condition of the lock, determined by the GM
- The difficulty of an attack is the appropriate Defense of its target
- The difficulty of an arm wrestling contest might be the result of the other person’s skill check - these are usually referred to as “opposed checks”, where two (or more) characters make checks and the highest wins

Example: Browndog wants to jump off of a building and land on top of a criminal suspect. The GM declares this is an Athletics check, which has Body as its corresponding Stat. Browndog has 3 Body and 3 Athletics, for a total of 6; their player flips a Jack, which has a value of 11, so their result is 6 + 11 = 17.

Example: Browndog is trying to win an arm-wrestling contest in her favorite tavern, which is an opposed Might check. She has 3 Body and 3 Might, for a Skill Total of +6, and her opponent has 2 Body and 1 Might, +3 in total. She flips a 6, and her opponent flips an 8; her result is 6 +6 = 12, against 8 + 3 = 11, and since her 12 is greater than the opponent’s 11, she wins!

## Successes
Some flips only need a bare pass to succeed. On others you want more than that, usually because it’s an extended effort, like a tough attack or a task you’re pushing hard on. Those flips can earn Extra Successes on top of succeeding. You earn them by Gambling and from a matching suit in your suit pool, and the Adventuring chapter explains what they do.

## Gambling
Before you make a flip, you may Gamble on it as many times as you like, chosen **before** you flip the card. Each Gamble gives the result a -2 penalty, and if the flip still succeeds, each one earns an Extra Success. A character with plenty of Skill Total to spare can usually Gamble safely. One working at the edge of their ability risks the whole flip for more. Of attacks that deal damage, only weapon attacks can be Gambled on, not spell attacks.

Example: Carrick is infiltrating a noble’s inn room while the party keeps the noble distracted downstairs. She needs to pick the lock to get in, and knows both that this upscale inn has well-oiled locks that are easy to pick open and that she doesn’t have a lot of time. She Gambles three times on the flip, and thankfully gets a 17 total, so even with the -6 she’s left with a result of 11. This is just enough to pick the lock with 4 total successes, and although normally she would require multiple successful attempts to get the lock all the way open, the GM says that her risky attempt got the lock open in one try.

## Supporting
A check might come down to one character’s Skill, but the rest of the party doesn’t have to sit it out. You may Support a check with a Skill of your own, even one that has nothing to do with the Skill being used. While one character leads with Survival, another can keep watch with Awareness, or steady the rope with Might while someone else climbs.

To Support a check, say you’re helping and name the Skill you’re using before the flip is made, and the GM decides whether that Skill makes sense for what you’re doing. Then make a flip of your own against a difficulty of 11. If it succeeds, the character you’re Supporting has Good Luck on their check.

Example: The party is foraging for herbs before a long trek, and Jackal takes the lead with her Survival. Carrick doesn’t have much Survival to speak of, but she has a sharp eye, so she Supports with Awareness and watches for anything Jackal might walk past. She flips a 9 and adds her Awareness Skill Total of 5, for a result of 14. That clears 11 with room to spare, and Jackal has Good Luck on her check.
# Social Challenges
Most of the time, convincing, impressing or tricking someone comes down to a single Persuasion, Presence or Rapport check, against a difficulty the GM sets for how hard that person is to sway. Persuasion convinces someone of what you’re saying. Presence moves them by your bearing, as a threat or as an inspiration, and Rapport gets them to like you.

## Social Encounters
Some goals take more than one go, like talking down a magistrate who wants you hanged, winning a guild’s backing, or keeping a suspicious captain from searching the wagon. The GM can run these as a social encounter. They set a difficulty and a number of successes the party needs. Each time someone in the party speaks up, they make a Persuasion, Presence or Rapport check toward it, and Extra Successes count too. Allies can Support these checks the same as any other.

## Pressure
A conversation can turn against the party as it goes on: a disguise that doesn’t quite fit, a story starting to fray, a rival talking over them, or taking too long. The GM tracks this as Pressure. For each point of Pressure, the party has Bad Luck on every check in the encounter, Support checks included. A rival is anyone at the scene, other than the person the party is trying to convince, who speaks up against them. Each time a rival does, the GM can add 1 Pressure.

Some effects let you ignore Pressure, and some remove it. If you ignore it, the Bad Luck doesn’t apply to you, but the Pressure is still there. Removing it clears it for the whole party.

## How It Ends
The party wins when it reaches the successes it needs, and gets what it was after, whether that’s the guild’s backing or the captain waving the wagon through. If Pressure piles up too high, the GM may end it in failure. Either side can also walk away or start a fight. Walking away loses face, and a fight ends the talking.

Example: A border captain wants to search the party’s wagon, and the GM runs a social encounter with a difficulty of 12, needing 3 successes. Carrick speaks first with her Persuasion Skill Total of 4 and flips an 8, for 12 and one success. The captain then notices the wagon smells of smoke, and the GM adds 1 Pressure, so every check from here has Bad Luck. Carrick tries again and flips a 4 and a 10, keeping the 4 for an 8, which fails. Ashleigh steps in with her Rapport Skill Total of 6 and Gambles once. She flips a Queen and a King, keeps the Queen’s 12, and gets 12 + 6 - 2 = 16. That succeeds with an Extra Success, bringing the party to 3, and the captain waves them through.
# Good and Bad Luck
Sometimes you get Good Luck or Bad Luck on a flip. For each time you have Good Luck on a flip, you get to flip an extra card and then choose which one you want to use for the result. Bad Luck works the same, except once all cards are flipped you must use the card with the lowest value (on a tie, the GM picks the card). If you would ever get both kinds of Luck on a flip, you remove one of each Luck until you only have one kind left.
# Table Rulings
House answers for things the book leaves open. They're only for these games until the designer decides.

## Close and adjacent
Close means any of the eight spaces around you. Distances count a diagonal step as 1 meter. Adjacent means the same thing.

## Grenades
Throwing one is an attack, so it takes 2 AP, and it hits one target unless it says otherwise. It uses Acrobatics, against Dodge only. Add any damage your Techniques give your Grenades. Taking one out takes AP like any other item.

## Things in your hands
You can start a fight holding what you'd normally hold, in both hands. Anything else has to be taken out: 1 AP from a belt or pocket, 2 AP from a bag.

## What cards in your hand are for
After any flip by you or a friend, you can swap a card from your hand for one that was flipped, or add one just for its suit. You can add as many as you like. Some Techniques want you to discard cards instead. You don't get new ones until you've had a full night's rest, so make them last the day.

## When it's too late to play a card
It isn't, till the GM's said what happened and everybody's moved on. Somebody else flipping doesn't stop you.

## Supporting after the fact
Say you're helping before they flip. If you all flip at once and yours works, they flip one more card and use the best.

## Extra cards and suits
Every card you flip counts for its suit, even the ones you didn't use for the number.

## Falling
Resist doesn't help with a fall.

## Bad Luck and swapping a card
If you had Bad Luck, you still use the lowest card after the swap, so replacing one low card might leave you with the other.

## Getting a friend back up
Any healing gets a Downed friend up: the first point can go to Deep Health. Effects they already had are still on them.

## Two copies of a Technique
If your sheet says "known 2x", you can use it twice in a fight.

## Bigger creatures' areas
When an attack hits several people, flip once for each of them.

## Supporting in a fight
You can Support a friend's attack or check in a fight, once a turn each, and it doesn't cost AP. Say so before they flip, and flip something sensible against 11. It has to be something you could really be doing from where you are.

## Pushes
You can always Push less far than the number, or not at all. A Push goes away from you.

## Getting up
Getting up after being healed is free, and you're still holding what you had.

## Medicinal Supplies and raw materials
Supplies only pay for Techniques that say they take them. Turning raw materials into something takes an hour, so not in a ten-minute break.

## Between fights
If you get ten quiet minutes, everything that's once an encounter comes back and all your effects wear off. Health and cards don't come back by themselves. You can use healing Techniques and items as much as your cards and supplies allow.
```

### 6

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "sheet Aldric" "sheet Wren" "sheet Bramble" "sheet Tansy" "rules Traveling and Exploration"
```

```text
[GM, call 4 of 100]
Sir Aldric Vane
Veteran sellsword who only took this job for the free drinks
STATS & SKILLS XP
63
TOTAL XP SPENT
75
Experience Total
75
0 remaining
Agility: 3
◆ Acrobatics: 0 points, Total 3
♠ Archery: 0 points, Total 3
♣ Brawl: 0 points, Total 3
♠ Melee: 3 points, Total 6
◆ Stealth: 0 points, Total 3
Body: 3
♣ Athletics: 3 points, Total 6
♠ Awareness: 1 points, Total 4
♣ Might: 3 points, Total 6
♥ Presence: 3 points, Total 6
♣ Resilience: 3 points, Total 6
Cunning: 1
♠ Insight: 1 points, Total 2
◆ Masquerade: 0 points, Total 1
♠ Persuasion: 0 points, Total 1
◆ Streetwise: 0 points, Total 1
♥ Survival: 0 points, Total 1
Mind: 1
♠ Academics: 0 points, Total 1
◆ Composure: 2 points, Total 3
◆ Craft: 0 points, Total 1
♠ Medicine: 0 points, Total 1
◆ Mixology: 0 points, Total 1
Essence: 0
♣ Meditation: 0 points, Total 0
♥ Performance: 0 points, Total 0
♥ Rapport: 0 points, Total 0
♣ Sorcery: 0 points, Total 0
♥ Theurgy: 0 points, Total 0
VITALS
Speed: 4   (= 1 + Agility)
Resting Health: 3   (= Body)
Reflex: 2   (= Insight)
Cards Per Day: 4   (= 2 × (Cunning + Mind))
DEFENSES
Parry Defense: 16   (= 8 + Melee or Brawl (+2 equipped))
Dodge Defense: 10   (= 8 + Acrobatics or Brawl (−1 equipped))
Vital Defense: 14   (= 8 + Resilience)
Mental Defense: 11   (= 8 + Composure)
Vigilant Defense: 10   (= 8 + Insight)
RESISTS
Physical Resist: 2   (= Essence (+2 equipped))
Fire Resist: 0   (= Essence)
Frost Resist: 0   (= Essence)
Brilliant Resist: 0   (= Essence)
Shadow Resist: 0   (= Essence)
Essence adds to each Resist.
HEALTH
Shallow Health
5/5
5
Deep Health
5/5
5
ATTACKS
NAME
ACCURACY
DAMAGE
RANGE
NOTES
Heavy One-Handed Melee Weapon
+6
7 Physical
Close
Shield
+6
5 Physical
Close
Challenge
+6
See card
—
Presence, against Mental Defense
Heirloom
General
You start the game with an heirloom weapon or suit of armor of a type of your choice. The heirloom may be used as a base item for a Masterwork Enhancement, and requires 1 fewer raw material to enhance in this way. The heirloom has no value to anyone else but you, and any Masterwork Enhancements on it only function when wielded or worn by you. If you don’t meet its Might Requirement yet, it’s something to grow into.
Wanderer
General
You start the game with 2 bottles of Level 1 Alcohol and 8 Gold.
Battle Maneuver (Calculated, Half Guard, Distracting, Lodestone)
Encounter
Lv 2
Martial
Buildable
Action: 2 AP
Make a weapon attack.
Calculated — You have Good Luck on the attack.
Half Guard — If the attack hits, you gain 1 + [Spades] stacks of Protected.
Distracting — If the attack hits or is Parried, you Taunt the target 1 + [Hearts] times.
Lodestone — If the attack hits or is Parried, you Push the target (2 × [1 + Spades]) meters.
Brace(known 2×)
Encounter
Lv 1
1
2
Action: 1 AP
You gain 3 stacks of Protected.
Challenge(known 2×)
Updated
Encounter
Lv 1
Social
1
2
Action: 1 AP
Target: A hostile creature within 6 [Presence Skill Total] meters
Make a Presence attack against the target's Mental Defense. If the attack hits, you Taunt the target 5 + [Hearts] times.
Special: Outside a fight, you can call out someone who can hear you, in front of others: make a Presence attack against their Mental Defense. If it hits, they have to answer you then and there: take up the challenge, back down, or lose face in front of everyone watching.
GOLD
8
EQUIPPED
Head
—
Neck
—
Torso
Medium Armor
Hands
—
Ring
—
Held
Heavy One-Handed Melee Weapon, Shield
Belt
—
Feet
—
Other
—
Heavy One-Handed Melee Weapon
Weapon · Held
Accuracy +0 · Damage 4 + [Body] · Range Close · Skill Melee · Parry +0 · Might Req 4
Qty
1
Equipped
Shield
Weapon · Held
Accuracy +0 · Damage 2 + [Body] · Range Close · Skill Melee · Parry +2
Qty
1
Equipped
Medium Armor
Armor · Torso
· Might Req 5
Physical Resist +2
Dodge Defense −1
Qty
1
Equipped
Backpack
Pack/Gear
Updated
Can easily fit many kits and loose items, with room on the outside to strap one or two larger objects.
Requires a Might Skill Total of 4 to carry.
Qty
1
Camping Kit
Pack/Gear
Includes a basic mess kit (utensils, a metal bowl, etc.), a simple bedroll or blanket, a waterskin (holds four liters), and a utility knife.
Qty
1
Firestarter
Pack/Gear
Lets you start a fire without any special preparation.
Qty
1
Rope
Pack/Gear
A 20-meter coil of rope.
Qty
1
Healing Potion
Potion
When consumed, you heal 2 Health.
Qty
2
Alcohol, Simple
Pack/Gear
One "drink" is about a pint or half-liter.
Qty
2

Wren Latchkey
A lockpick who shoots from the rafters and only takes jobs with good odds
STATS & SKILLS XP
57
TOTAL XP SPENT
75
Experience Total
75
0 remaining
Agility: 3
◆ Acrobatics: 2 points, Total 5
♠ Archery: 3 points, Total 6
♣ Brawl: 0 points, Total 3
♠ Melee: 0 points, Total 3
◆ Stealth: 3 points, Total 6
Body: 1
♣ Athletics: 0 points, Total 1
♠ Awareness: 2 points, Total 3
♣ Might: 0 points, Total 1
♥ Presence: 0 points, Total 1
♣ Resilience: 1 points, Total 2
Cunning: 2
♠ Insight: 2 points, Total 4
◆ Masquerade: 0 points, Total 2
♠ Persuasion: 0 points, Total 2
◆ Streetwise: 2 points, Total 4
♥ Survival: 0 points, Total 2
Mind: 2
♠ Academics: 0 points, Total 2
◆ Composure: 1 points, Total 3
◆ Craft: 2 points, Total 4
♠ Medicine: 0 points, Total 2
◆ Mixology: 0 points, Total 2
Essence: 1
♣ Meditation: 0 points, Total 1
♥ Performance: 0 points, Total 1
♥ Rapport: 0 points, Total 1
♣ Sorcery: 0 points, Total 1
♥ Theurgy: 0 points, Total 1
VITALS
Speed: 4   (= 1 + Agility)
Resting Health: 1   (= Body)
Reflex: 4   (= Insight)
Cards Per Day: 8   (= 2 × (Cunning + Mind))
DEFENSES
Parry Defense: 11   (= 8 + Melee or Brawl)
Dodge Defense: 13   (= 8 + Acrobatics or Brawl)
Vital Defense: 10   (= 8 + Resilience)
Mental Defense: 11   (= 8 + Composure)
Vigilant Defense: 12   (= 8 + Insight)
RESISTS
Physical Resist: 1   (= Essence)
Fire Resist: 1   (= Essence)
Frost Resist: 1   (= Essence)
Brilliant Resist: 1   (= Essence)
Shadow Resist: 1   (= Essence)
Essence adds to each Resist.
HEALTH
Shallow Health
5/5
5
Deep Health
5/5
5
ATTACKS
NAME
ACCURACY
DAMAGE
RANGE
NOTES
Light Bow
+7
5 Physical
19
Forethought
Settler
After you get a full night's rest, you may draw two extra cards. If you do, discard two cards.
Dilettante
General
You start the game with a Disguise Kit, Tinker’s Kit, and two sets of Basic Clothing in a style or outfit of your choice.
Legerdemain
Updated
Lv 3
Action: Passive
Picking a lock never takes you more than a few moments (about 4 AP in a fight). You may treat any rigid object that fits in the keyhole as a lockpick. When you succeed at sleight of hand, onlookers have Bad Luck on flips to notice what you did for the encounter. When you fail, neither your target nor onlookers know who is responsible.
Eagle Eyes
Lv 1
Style
Action: Passive (Style) + reaction
Whenever you take an action involving one or more attacks with a ranged weapon, you may spend an extra 1 AP. If you do, those attacks have Good Luck twice.
Feint
Encounter
Lv 1
Martial
Action: 1 AP
Make a weapon attack against the target's Vigilant Defense. Instead of normal effects, if it hits then the target is Harried 3 + [Diamonds] times.
Battle Maneuver (Harrying, Wing Clip)
Encounter
Lv 2
Martial
Buildable
Action: 2 AP
Make a weapon attack.
Harrying ×3 — If the attack hits or is Parried, the target is Harried 4 + [Diamonds] times.
Wing Clip ×3 — If the attack hits, the target is Crippled 3 + [Clubs] times.
Battle Maneuver (Blade of Four Fates, Calculated)
Encounter
Lv 2
Martial
Buildable
Action: 2 AP
Make a weapon attack.
Blade of Four Fates ×3 — Sift 3 cards, adding each of their suits to the suit pool for all attacks made.
Calculated — You have Good Luck on the attack.
GOLD
2
EQUIPPED
Head
—
Neck
—
Torso
—
Hands
—
Ring
—
Held
Light Bow
Belt
—
Feet
—
Other
—
Light Bow
Weapon · Held
Accuracy +1 · Damage 3 + [Cunning] · Range 19 · Skill Archery
Qty
1
Equipped
Healing Potion
Potion
When consumed, you heal 2 Health.
Qty
1
Knapsack
Pack/Gear
A container large enough to carry a few kits, toolsets, and some spare equipment.
Qty
1
Climber's Kit
Tool/Kit
This kit can reduce the penalty to climb difficult cliffs and walls, although some time might be needed for setup.
Qty
1
Tinker's Kit
Tool/Kit
These tools allow you to manipulate fine devices at no penalty, including picking locks, which might otherwise be difficult or outright impossible.
Qty
1
Disguise Kit
Tool/Kit
This kit allows you to put on a disguise for use with Masquerade. This kit only covers very general disguise requirements, such as basic makeup and common, simple clothing items. More specific or complex disguises might require additional costume pieces.
Qty
1
Rope
Pack/Gear
A 20-meter coil of rope.
Qty
1
Camping Kit
Pack/Gear
Includes a basic mess kit (utensils, a metal bowl, etc.), a simple bedroll or blanket, a waterskin (holds four liters), and a utility knife.
Qty
1
Firestarter
Pack/Gear
Lets you start a fire without any special preparation.
Qty
1

Bramble Teacake
A tavern singer who hexes hecklers and patches up friends
STATS & SKILLS XP
57
TOTAL XP SPENT
75
Experience Total
75
0 remaining
Agility: 1
◆ Acrobatics: 2 points, Total 3
♠ Archery: 0 points, Total 1
♣ Brawl: 0 points, Total 1
♠ Melee: 0 points, Total 1
◆ Stealth: 0 points, Total 1
Body: 1
♣ Athletics: 0 points, Total 1
♠ Awareness: 0 points, Total 1
♣ Might: 0 points, Total 1
♥ Presence: 0 points, Total 1
♣ Resilience: 2 points, Total 3
Cunning: 2
♠ Insight: 2 points, Total 4
◆ Masquerade: 0 points, Total 2
♠ Persuasion: 0 points, Total 2
◆ Streetwise: 0 points, Total 2
♥ Survival: 1 points, Total 3
Mind: 2
♠ Academics: 0 points, Total 2
◆ Composure: 2 points, Total 4
◆ Craft: 0 points, Total 2
♠ Medicine: 1 points, Total 3
◆ Mixology: 0 points, Total 2
Essence: 3
♣ Meditation: 0 points, Total 3
♥ Performance: 3 points, Total 6
♥ Rapport: 2 points, Total 5
♣ Sorcery: 0 points, Total 3
♥ Theurgy: 3 points, Total 6
VITALS
Speed: 2   (= 1 + Agility)
Resting Health: 1   (= Body)
Reflex: 4   (= Insight)
Cards Per Day: 8   (= 2 × (Cunning + Mind))
DEFENSES
Parry Defense: 10   (= 8 + Melee or Brawl (+1 equipped))
Dodge Defense: 11   (= 8 + Acrobatics or Brawl)
Vital Defense: 11   (= 8 + Resilience)
Mental Defense: 12   (= 8 + Composure)
Vigilant Defense: 12   (= 8 + Insight)
RESISTS
Physical Resist: 3   (= Essence)
Fire Resist: 3   (= Essence)
Frost Resist: 3   (= Essence)
Brilliant Resist: 3   (= Essence)
Shadow Resist: 3   (= Essence)
Essence adds to each Resist.
HEALTH
Shallow Health
5/5
5
Deep Health
5/5
5
ATTACKS
NAME
ACCURACY
DAMAGE
RANGE
NOTES
Light One-Handed Melee Weapon
+2
5 Physical
Close
Admonishment
+6
See card
—
Theurgy, against Mental Defense
Entertainer
General
You start the game with a Musical Instrument of your choice, 2 bottles of Level 1 Alcohol, and 5 Gold.
Storied
Settler
Common folk are likely to give you the benefit of the doubt and offer you simple supplies. Your drinks are often on the house.
Work the Crowd
Updated
Lv 3
Action: Passive
When you perform for a crowd, your Performance check has Good Luck. On a success, you can set the crowd's mood: friendly and calm, rowdy, sorrowful, or angry at someone they already have reason to dislike. With extra successes, the mood grows stronger and lasts longer, until the crowd acts on it: a rowdy crowd starts a brawl, an angry one turns on its target, a friendly one follows where you lead. The GM decides how far each extra success takes it.
Heroic Inspiration
Updated
Encounter
Lv 3
Action: 2 AP
Target: Any number of allies who can see or hear you
Choose one of the following, 3 [half your Performance Skill Total] times: a target is Protected twice (plus once per extra time targeted); remove a stack of Taunted or Frightened from a target; a target may adjust their position in turn order by 1.
Admonishment
Updated
Encounter
Lv 1
Theurgy Spell
Action: 1 AP
Target: A creature within 6 [Theurgy Skill Total] meters
Make a Theurgy spell attack against the target's Mental Defense. If it hits, they are Crippled 5 + [Clubs] times.
From the Brink of Death
Lv 1
Theurgy Spell
Action: 2 AP
Target: An adjacent ally who is Downed
Your target heals 1 Deep Health.
Healing Magic
Lv 1
Theurgy Spell
Buildable
Action: 1 AP
Cost: Discard [this Spell's Level] cards
Target: Yourself or an adjacent ally
The target heals 1 Shallow Health, plus an extra Shallow Health for each Heart discarded.
Guardian Angel — The next time this scene the target would be Downed, instead they are reduced to 1 Deep Health.
GOLD
15
EQUIPPED
Head
—
Neck
—
Torso
—
Hands
—
Ring
—
Held
Light One-Handed Melee Weapon
Belt
—
Feet
—
Other
—
Light One-Handed Melee Weapon
Weapon · Held
Accuracy +1 · Damage 3 + [Body or Cunning] · Range Close · Skill Melee · Parry +1
Qty
1
Equipped
Knapsack
Pack/Gear
A container large enough to carry a few kits, toolsets, and some spare equipment.
Qty
1
Musical Instrument
Tool/Kit
Not required to use Performance - a voice, a pair of hands, or whatever's within reach works just as well - but a proper instrument suits some Performances better than others.
Qty
1
Medicinal Supply
Pack/Gear
Medicinal supplies may be used in place of cards for certain Techniques.
Qty
2
Alcohol, Simple
Pack/Gear
One "drink" is about a pint or half-liter.
Qty
2
Camping Kit
Pack/Gear
Includes a basic mess kit (utensils, a metal bowl, etc.), a simple bedroll or blanket, a waterskin (holds four liters), and a utility knife.
Qty
1
Rope
Pack/Gear
A 20-meter coil of rope.
Qty
1
Firestarter
Pack/Gear
Lets you start a fire without any special preparation.
Qty
1

Tansy Cork
Brewer's apprentice who throws her mistakes at people
STATS & SKILLS XP
65
TOTAL XP SPENT
75
Experience Total
75
0 remaining
Agility: 3
◆ Acrobatics: 3 points, Total 6
♠ Archery: 0 points, Total 3
♣ Brawl: 0 points, Total 3
♠ Melee: 0 points, Total 3
◆ Stealth: 2 points, Total 5
Body: 1
♣ Athletics: 0 points, Total 1
♠ Awareness: 2 points, Total 3
♣ Might: 2 points, Total 3
♥ Presence: 0 points, Total 1
♣ Resilience: 2 points, Total 3
Cunning: 2
♠ Insight: 2 points, Total 4
◆ Masquerade: 0 points, Total 2
♠ Persuasion: 0 points, Total 2
◆ Streetwise: 0 points, Total 2
♥ Survival: 0 points, Total 2
Mind: 3
♠ Academics: 0 points, Total 3
◆ Composure: 0 points, Total 3
◆ Craft: 0 points, Total 3
♠ Medicine: 3 points, Total 6
◆ Mixology: 3 points, Total 6
Essence: 0
♣ Meditation: 0 points, Total 0
♥ Performance: 0 points, Total 0
♥ Rapport: 0 points, Total 0
♣ Sorcery: 0 points, Total 0
♥ Theurgy: 0 points, Total 0
VITALS
Speed: 4   (= 1 + Agility)
Resting Health: 1   (= Body)
Reflex: 4   (= Insight)
Cards Per Day: 10   (= 2 × (Cunning + Mind))
DEFENSES
Parry Defense: 11   (= 8 + Melee or Brawl)
Dodge Defense: 14   (= 8 + Acrobatics or Brawl)
Vital Defense: 11   (= 8 + Resilience)
Mental Defense: 11   (= 8 + Composure)
Vigilant Defense: 12   (= 8 + Insight)
RESISTS
Physical Resist: 1   (= Essence (+1 equipped))
Fire Resist: 0   (= Essence)
Frost Resist: 0   (= Essence)
Brilliant Resist: 0   (= Essence)
Shadow Resist: 0   (= Essence)
Essence adds to each Resist.
HEALTH
Shallow Health
5/5
5
Deep Health
5/5
5
ATTACKS
NAME
ACCURACY
DAMAGE
RANGE
NOTES
Light Thrown Weapon
⚔️ +4
🏹 +7
4 Physical
⚔️ Close
🏹 3
Bottled Fire
+6
See item
6
Against Dodge Defense
Creator
General
You learn the Artisanal Training Technique. You must meet its prerequisites.
Herbalist
General
You start the game with a Mixology Set and 9 Level 1 Medicinal raw materials.
Mighty Mixologist
Updated
Lv 3
Action: Passive
When you attack with a damaging Grenade, it deals +1 damage, or +2 if your Mixology Skill Total is 8 or higher. Your Grenades' range increases by 3 [half your Mixology Skill Total] meters. Poisons you make with Mixology have an Accuracy of 6 [your Mixology Skill Total] if that would be higher.
Mutagenesis
Updated
Lv 1
Action: Passive
You can make and drink Mutagens.
Reformulate
Updated
Encounter
Lv 1
Action: 1 AP
Choose a consumable item made with Mixology that you're holding. Until the end of the encounter, it becomes another item made with Mixology of the same Level or lower, which you know how to make. If it hasn't been used by then, it turns back.
Artisanal Training
Lv 1
Duplicate
Action: Passive
Each time you learn this, choose a creation School: Smithing, Carving, Tailoring, Jewelrymaking, Alchemy, or Cooking. You are trained in crafting using the chosen School.
School
Alchemy
GOLD
3
EQUIPPED
Head
—
Neck
—
Torso
Light Armor
Hands
—
Ring
—
Held
Light Thrown Weapon
Belt
—
Feet
—
Other
—
Light Armor
Armor · Torso
· Might Req 3
Physical Resist +1
Qty
1
Equipped
Light Thrown Weapon
Weapon · Held
Only has a Range of Close when used with Melee.
Accuracy +1 · Damage 2 + [Cunning] · Range Close, or 3 × Body · Skill Acrobatics or Melee
Qty
1
Equipped
Mixology Set
Tool/Kit
This item fulfills the tool requirement for most items created with Alchemy. This also includes recipes for all standard Alchemy-created alchemical goods, with room to add more recipes.
Qty
1
Bottled Fire
Grenade
On a hit it deals 8 Fire damage.
Qty
2
Rope
Pack/Gear
A 20-meter coil of rope.
Qty
1
Camping Kit
Pack/Gear
Includes a basic mess kit (utensils, a metal bowl, etc.), a simple bedroll or blanket, a waterskin (holds four liters), and a utility knife.
Qty
1
Firestarter
Pack/Gear
Lets you start a fire without any special preparation.
Qty
1
MATERIALS
Medicinal
Material
Lv 1
Medicinal
Qty
9

# Traveling and Exploration
In settled, familiar territory, travel can usually be skipped over. The party gets where they’re going, and only stops for something worth stopping for. In uncharted territory, the party breaks the journey into legs and scouts as they go, using the rules below.

## Legs of a Journey
The GM breaks travel into legs. A leg covers anywhere from a couple of hours in hostile territory to a full day somewhere calmer, depending on the terrain and the danger. At the start of each leg, every character picks one of the actions below and makes a single check for it. That check stands for the whole leg, for better or worse, and you can’t retry it until the next one.

When a check fails, the GM decides what that looks like. Usually nothing happens. You come away without whatever the action was for. Sometimes the party fails to avoid a complication that was already brewing, like a random encounter, lost time, spent supplies, or something particular to the region.

Example: The party pushes into unmapped forest, and the GM sets a leg covering the next half-day. Hanforth Scouts. His Survival check beats the difficulty of 11. The GM warns him about a washed-out ravine on the stretch they’re crossing and hints at what’s waiting on the next leg. Beornhard chooses to Search for food and comes up short. The GM decides nothing comes of it this time, and he has no meal to show for the effort.

While exploring, each character can take one of these actions:

## Scout
Make a Survival check outdoors, or a Streetwise check in a settlement, against a difficulty of 11. For each success, the GM warns the party about something worth noticing on the stretch they’re traveling and gives a clue about what’s coming next.

## Search
Choose what you’re looking for: food or water, raw materials, tracks, or a specific object or landmark. Make a check the same way as Scouting, against a difficulty the GM sets for the circumstances. If you succeed, food or materials yield a single unit, and water is usually a source you can drink from and refill containers at. Anything else depends on the situation, up to a Level equal to your successes.

## Stealth
If the party wants to avoid drawing attention while exploring, use the group Stealth check under Stealth and Being Aware. Anyone who isn’t trying to stay quiet automatically fails their part of it.

## Pushing the Pace
If the whole party agrees, they can push the pace, and the leg covers half again as much ground as normal. Nobody takes a Scout, Search, or Stealth action that leg, since everyone is focused on speed, and any complication the GM has building catches up with the party with nothing done to soften it.
```

### 7

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "scene The path up to the old Gardner school. Marda's boy Pip went up there on Monday because he heard it was open again and he wants to learn his letters. It's Wednesday. Marda's paying 8 Gold each to bring him home." "talk Evening, all. I'm your GM. One leg of walking first, half a day up through Marda's fields and the old school lane. Each of you pick Scout (Streetwise or Survival, 11, say which), Search for something (say what), or Stealth, then flip it. Say your character in a line too." "say The adventure starts at the gate with no travel, so I added one leg up the hill to see how legs feel. Scout is Streetwise or Survival 11 since it's half settled." "wait" "wait"
```

```text
[GM, call 5 of 100]
--- while you were busy ---
Figroll: "Figroll here, playing Aldric, sellsword, here strictly for the free drinks. Old D and D hand, so if I ask for a perception check just pat me on the head. My Mind is basically a doorstop, so somebody else do the reading."
Snap: "Snap here, playing Wren: lockpick, shoots from rafters, only takes jobs with good odds. So, what are the odds on this one? Somebody give me the job."
Jaffa: "Hi all! I'm Bramble Teacake, tavern singer. I heal people and I'm mean to hecklers. First time playing, so tell me if I do it wrong. I've got a lute, two pints and the gift of the gab."
---
(said)
(said)
(noted)
```

### 8

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 6 of 100]
--- while you were busy ---
Figroll: "Aldric grumbles: eight gold AND a child, and nobody mentioned drinks. I search the path for the boy's trail, small boot prints, dropped crust, anything showing he got up there alone or with someone."
Figroll: Aldric flips AH: 1+4 = 5, fails. Suits: H.
Snap: "Wren Latchkey: picks locks, sits in rafters, does not take bad odds. Eight Gold is decent. I slip along the hedgerows a bit ahead, keeping out of sight, watching for anyone watching the lane."
Snap: Wren flips QH: 12+6 = 18, succeeds. Suits: H.
Jaffa: "Bramble, curly hair, patched green coat, already humming. I'll scout with Survival: I've slept in enough hedges to know a road. 8 Gold to fetch a kid who wants to learn his letters? I'd nearly do it free. Nearly."
Jaffa: Bramble flips 5C: 5+3 = 8, fails. Suits: C.
Oatcake: "I'm Tansy Cork, brewer's apprentice. My mistakes are flammable and I've brought two. On the walk I'm Searching the hedgerows for anything I can brew with - healing herbs, or something that burns or smokes nicely."
---
```

### 9

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Tansy, flip it for me: Survival, 11. Meanwhile, Wren's eye is sharp: somebody's cut the school hedges with a ruler, and there's a small boot print going in the gate and none coming out. Aldric, you find a very interesting cowpat. Bramble, you lose the lane for a bit and arrive with burrs in your coat." "wait" "wait"
```

```text
[GM, call 7 of 100]
--- while you were busy ---
Oatcake: Tansy flips JH: 11+2 = 13, succeeds with 1 Extra Success. Suits: H.
Jaffa: "Bramble picks burrs off her coat. I meant to do that, I was collecting them. Wren, a boot print going in and none coming out is the creepy kind of good news. Tansy, find anything that brews? I'm Bramble, I owe you a song either way."
Figroll: "Aldric holds up a boot. It's a very interesting cowpat. Nobody touch it, it's evidence. Wren, you said a small print goes in and none comes out, so the kid is inside. I say we knock at the front door like decent people, unless the lockpick wants to show off."
Snap: "Report: someone trimmed those hedges with a ruler, and there's one small boot print going in the gate and none coming out. So he's still in there. Also somebody very tidy lives here, and I don't trust tidy. Before we walk in the front, I want to eyeball the windows and roof."
---
(said)
```

### 10

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Tansy, you come up with a fat bunch of feverfew, one more medicinal raw material. Wren, the windows show one classroom, though the place looked bigger from the hill, and the brass plate has been polished. The gate's open. From inside comes the sound of somebody sharpening a pencil." "scene One classroom. Two rows of desks, lockers, a closet, a blackboard, three doors down each side, and a wall of pictures. The front door shuts behind you, politely, and isn't there any more." "talk Where do you look? Say what you go and poke, and it's free." "wait" "wait"
```

```text
[GM, call 8 of 100]
--- while you were busy ---
Oatcake: "Right. The door's gone. Nobody panic, I've got two bottles of fire. Tansy goes to the closet first - schools keep the good stuff in closets - and checks for chalk, ink, lamp oil, anything a brewer could use. Aldric, can you have a look at where the door was?"
Jaffa: "Politely vanishing doors. Lovely, love that for us. Bramble goes to the wall of pictures: who's on it, do any of them look like Pip, and is anyone's face looking at me funny?"
Figroll: "Well, that's a classic. Door's gone, so nobody split the party, I've seen how this ends. Aldric raps on the wall where the door was, then has a look at the closet, hand on the mace. I'll leave the reading and the blackboard to people with brains."
Snap: "So the door's gone. Fine, rafter rules: nobody touches chalk till we've all talked, this place smells like a trap with homework. I'll take the doors and lockers: I look at the locks without opening anything, and I look up for rafters or a way onto them."
---
(said)
(said)
(said)
```

### 11

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Bramble: Student of the Month, nine years of it, and every picture is the same girl, Jane, about sixteen. The last hundred or so are a bit dusty. No Pip. Wren: Pip's cap is in a locker with half a sandwich, fresh today. No rafters, sorry, just a high ceiling. Aldric: solid brick where the door was." "talk Tansy: chalk, rulers, five shelves of old exercise books, and a card pinned up inside: NOBODY IS TO LOOK BEHIND THE THIRD SHELF FROM THE TOP. Then the blackboard starts writing by itself, and a bored woman reads it out." "talk Good morning. There are four doors, and I will mark you on each. Take the chalk. You may add to my sentences. You may not rub anything out, and I will have correct grammar, thank you. Change at least one thing. You have five marks each time, because chalk doesn't grow on trees." "write Door One: THE WEE GAL'S PET CAT IS HUNGRY FOR TOES" "talk That's on the board now. A letter, a comma or an apostrophe is one mark, and so is a stroke that turns one letter into another, like P into R. Spaces are free. One go per door, so agree first. To write: chalk Door One: the whole new sentence. What do you write, and is anybody looking behind that shelf?" "wait" "wait"
```

```text
[GM, call 9 of 100]
--- while you were busy ---
Jaffa: "Ooh, word games, I'm in. Idea: don't starve the cat, feed it. Add T, O, M, A in front of TOES: THE WEE GAL'S PET CAT IS HUNGRY FOR TOMATOES. Four marks, our feet survive, grammar fine. Don't chalk yet unless you all agree. Better offers? And Tansy, obviously someone looks behind that shelf, I just think it shouldn't be me first."
Figroll: "Aldric says nobody looks behind that shelf. That's the oldest trick in the book. Well, we look AFTER the doors. For Door One I've got a dumb idea from a dumb man: add three letters, TOES becomes TOFFEES. Cat's still there but it wants sweets, not us. Or NOT before HUNGRY, also three marks. Which do the clever ones like?"
---
(said)
(said)
(said)
On the board, Door One: THE WEE GAL'S PET CAT IS HUNGRY FOR TOES
(said)
```

### 12

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Three good ones so far: tomatoes, toffees, and NOT. Snap and Oatcake, weigh in. Then agree on one, and whoever chalks it says That's our answer." "wait" "wait"
```

```text
[GM, call 10 of 100]
--- while you were busy ---
Oatcake: "Door One ideas, before anybody touches chalk. Safe one is IS NOT HUNGRY FOR TOES, three marks. Fun one is HUNGRY FOR TOMATOES, four marks: slip M, A, T, O in after TO. I vote NOT, a cat with no appetite for us beats a cat we have to find tomatoes for. Also there's a card saying nobody is to look behind the third shelf, and I am very much a nobody. Any objections to me peeking?"
---
(said)
```

### 13

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Tansy, peek if you like, say the word. But first the door: the voice taps the board. Snap, your vote? Then somebody chalk it." "wait" "wait"
```

```text
[GM, call 11 of 100]
--- while you were busy ---
Jaffa: "I'm happy with any of them, but NOT is three marks and no hungry cat at all, so I vote Oatcake's NOT. Aldric, we'll save your toffees for the road. Snap, your vote? And peek, Tansy, I'll stand by ready to patch you up."
Figroll: "Toffees was mostly me being hungry. I'll back NOT, fewest moving parts and it leaves two marks spare. Cats that want food still want something. Wren, your call, you're the odds person. And Tansy, peek after the chalk, not before."
Snap: "Pip's cap and half a sandwich from today are in a locker, so he's alive and lunching. Door One: my pitch is just add NOT: IS NOT HUNGRY FOR TOES. Three marks, keeps our feet. Backup, one mark: TOES to TOMES, so the cat eats books. Don't chalk yet, who's got better?"
Snap: "And yes I want to look behind the third shelf. A card saying NOBODY may look is practically an invitation. I'll do it slow and check for a catch first, unless anyone objects."
Oatcake: "I'll back Jaffa's TOMATOES. It's a good one and a happy cat gets on with its day. Snap, you're the tiebreak."
---
(said)
```

### 14

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk That sounds like NOT, three votes to one. Jaffa, you're holding the chalk: write it, and that's your answer." "wait" "wait"
```

```text
[GM, call 12 of 100]
--- while you were busy ---
Oatcake: "That's three or four for NOT, so I'm chalking it, three marks, unless somebody yells."
Oatcake: Oatcake chalks Door One (3 marks): THE WEE GAL'S PET CAT IS HUNGRY FOR TOES is now THE WEE GAL'S PET CAT IS NOT HUNGRY FOR TOES
Oatcake: "That's our answer."
Jaffa: "Three votes for NOT, so Bramble takes the chalk, tongue out, very careful. That's our answer."
Figroll: "Count's two for NOT, one for tomatoes, Wren decides. Just not TOMES, mate: a cat that eats books in a school is eating Pip's homework. Spit it out, Snap."
Jaffa: "Ha, Oatcake beat me to the chalk. Great minds. Bramble puts her tongue back in."
Snap: "NOT it is, that's three of us. I'm adding a full stop too, she wants correct grammar and we've two marks spare."
Snap: Snap chalks Door One (1 mark): THE WEE GAL'S PET CAT IS NOT HUNGRY FOR TOES is now THE WEE GAL'S PET CAT IS NOT HUNGRY FOR TOES.
Snap: "That's our answer."
---
(said)
```

### 15

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "scene Door one opens on a playroom. A small girl in a pinafore is brushing a lion. She thinks he's a kitten. He glances at your feet with no interest whatsoever. A key is tied to one of his teeth." "talk Hello! I'm not allowed visitors, says the girl. What's all your names? She looks a lot like the pictures of Jane, only much younger. The lion isn't hungry for toes, but it's still a lot of lion with its mouth mostly shut. Who does what? Stealth 11 to untie the key, Survival or Rapport 11 to get him to yawn and hold still. Or anything cleverer." "wait" "wait"
```

```text
[GM, call 13 of 100]
--- while you were busy ---
Snap: "I've added the full stop, my finest contribution. Oatcake, go on and peek, I'm watching the shelf for wires."
Oatcake: "I'm peeking. Tansy slides the books on the third shelf just far enough to see behind, slowly, one eye first, Wren on wire duty."
---
(said)
(said)
```

### 16

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Grade first: A. The voice sniffs: Economical. And correctly punctuated, which nobody asked for, and I noticed." "track A grades +1" "talk Tansy, behind the third shelf there is a felt eraser and a bundle of forty letters tied with string, none opened, every one in the same round handwriting. Nothing goes bang. Now the playroom: the girl wants your names, and the key is on that tooth." "say The third shelf sends you to page 7, but the players took it mid-door; I handed it over between beats. Doors and closet running at once is fine with a slow table." "wait" "wait"
```

```text
[GM, call 14 of 100]
--- while you were busy ---
Snap: "Hi, I'm Wren. Lovely kitten. I want to untie that key off his tooth while somebody else keeps him busy. Bramble, sing him sleepy or make him yawn? Introduce yourselves to the little one, she asked nicely. Maybe don't mention the toes."
Jaffa: "Hello sweetheart, I'm Bramble, and that is a very handsome kitten. Careful with names, lads, in case. What's yours? GM, could I sing him a lullaby, soft, friendly and calm, so he yawns and holds still? That's my Work the Crowd, if two counts as a crowd. Then Wren gets the key."
Figroll: "Hello, little miss. I'm Aldric, and this is a very fine kitten. Aldric's not sneaking anywhere in this armour. I'll sit on the floor, ask her name, and tell her a long, boring war story so she watches me instead of the key, and see if the kitten dozes off. Bramble, hum him a lullaby? Wren, you've got the fingers for that key."
Oatcake: "Careful with your real names, this school's funny about writing. Idea: Tansy tells the girl her kitten needs its teeth checked - I know my medicine, and a cat that's gone off its food always gets a dentist. I get him holding his mouth open wide, and while he does, Wren or I ease that key off the tooth. Bramble, can you sing him drowsy to help?"
---
(said)
A grades: 1
(said)
(noted)
```

### 17

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Yes to all of it. Bramble, Performance 11 with Good Luck from Work the Crowd, two people and a lion is a crowd. Tansy, Medicine 11 to be a convincing dentist. Those two first. Then Wren unties: Stealth 11, and each of those that works gives you Good Luck. Aldric, your war story Supports Wren, so flip Presence or Rapport against 11 before she does. The girl says she's Janey." "say Made up: Medicine 11 to play cat dentist, so Tansy's idea had a flip of its own. Work the Crowd for an audience of two and a lion: allowed it. It says perform for a crowd and doesn't say how big a crowd is." "wait" "wait"
```

```text
[GM, call 15 of 100]
--- while you were busy ---
Snap: "Dentist plus lullaby plus war story, that's a very overqualified heist. Do your bits first, then I flip with whatever Luck you buy me. I'm not putting my fingers in a lion for free. Sweetheart, call me Sparrow. I'm a bird person."
Figroll: "Aldric gave his name already. Sellsword, never read the small print. Anyway, I'm the distraction: I sit down, hold her attention with the tale of the Siege of Badger Ford, and it helps whoever's doing the fiddly bit. GM, what do I flip?"
Oatcake: "An A! And behind the shelf: a felt eraser and forty letters, never opened, all one round handwriting. I'm pocketing both, gently, we'll think about them. In the playroom I'm Doctor Tansy, here for kitten's checkup - open wiiide. GM, I'm examining his teeth properly, the way I'd treat any patient, so the others can get at the key."
Oatcake: Tansy flips 8S: 8+6 = 14, succeeds with 1 Extra Success. Suits: S.
---
(said)
(noted)
```

### 18

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Doctor Tansy gets the great jaws wide and keeps them there, tutting at a molar, and even spots the knot. Aldric, flip Presence or Rapport against 11 for your Badger Ford story. Bramble, your Performance 11. Then Wren." "wait" "wait" "wait"
```

```text
[GM, call 16 of 100]
--- while you were busy ---
Jaffa: "Bramble tunes up, sits cross-legged, and sings the Kitten Who Ate Too Much, very soft. Janey, you can join in the chorus."
Jaffa: Bramble flips QD 2H (Luck +1): 12+6 = 18, succeeds with 1 Extra Success. Suits: D H.
Figroll: "Janey, so there I was at Badger Ford, knee deep, one boot, a goose on my shoulder and forty of them on the other bank..."
Figroll: Aldric flips 8S: 8+6 = 14, succeeds. Suits: S.
Snap: "Janey. Like Jane in all the pictures. Noted, very much noted. Go on you three, I'm waiting with my fingers warm."
Oatcake: "14! Very convincing dentist. Say aaah, kitten. Hmm, yes, somebody's got a key stuck in his molar, Janey, that'll want taking out."
Jaffa: "18, with a bit extra! The lion should be practically a rug. Friendly and calm, please. Your turn, Wren, fingers in the lion."
Figroll: "14! The goose wins, Janey's hooked. Wren, you've got Good Luck from me, don't waste it, that was my best goose."
---
(said)
```

### 19

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk The lion is practically a rug, Janey's mouth is open at the goose, and Doctor Tansy's got the jaws. Wren, Stealth 11 with Good Luck three times: lullaby, dentist, goose. Flip it." "wait" "wait"
```

```text
[GM, call 17 of 100]
--- while you were busy ---
Snap: Wren flips JC AD KD 8S (Luck +3): 13+6 = 19, succeeds with 2 Extra Successes. Suits: C D D S.
Snap: "Three lots of help for one key. Very gently now, kitty."
Figroll: "Already done, GM: 14 on the Presence, the goose landed. All three Lucks are in for Wren."
---
(said)
```

### 20

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Wren slides the key off the tooth and the lion never knows. Janey waves. Do come back, she says, nobody ever stays for the end. Back through the door, and the next sentence is already writing itself." "scene Door two. A warm kitchen smelling of pastry, an old woman in a flowery apron, and a table with thirty pies on it. Somewhere in one of them is the key." "write Door Two: THE OLD GRAN BEGS YOU TO HAVE ONE PIE MORE" "talk Bored voice: Five marks. The old woman clasps her hands: Sit down, loves, you look starved. One pie more, I beg you. You may look at the kitchen before you chalk, but once you chalk it's what's true. What's your sentence?" "wait" "wait"
```

```text
[GM, call 18 of 100]
--- while you were busy ---
Snap: "19. Key's off the tooth and the kitten didn't even blink. Best heist of my life, and I've done some rafters."
---
(said)
(said)
On the board, Door Two: THE OLD GRAN BEGS YOU TO HAVE ONE PIE MORE
(said)
```

### 21

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 19 of 100]
--- while you were busy ---
Figroll: "Thirty pies and a lovely old woman, I've watched this film. Nobody eats yet. Pitch: add K E Y before PIE: THE OLD GRAN BEGS YOU TO HAVE ONE KEY PIE MORE. Three marks, and she has to beg us to take the right one. Look first though. Aldric sniffs the pies and checks the oven, Pip could be anywhere. Better ideas?"
Oatcake: "Don't eat anything, that's rule one of strange kitchens. Before we chalk, Tansy looks over the pies like a cook: any with a crust that's been lifted and pressed back down, or that clinks if I tap the tin? Door ideas: BEGS YOU NOT TO HAVE ONE PIE MORE, three marks. Or cheeky, one mark: HALVE for HAVE, so she begs us to cut a pie in half, which is how you find a key."
Snap: "Door two ideas, no chalk yet. Cheap safe one: BEGS YOU NOT TO HAVE ONE PIE MORE, three marks. Cheeky one: add an L so it reads TO HALVE ONE PIE MORE, one mark, and we cut pies instead of eating them. First I look the pies over: one of them has a key in it, so maybe a poked crust or a heavy one."
Snap: (to GM) "Wren looks over the thirty pies without touching: any crust patched, sunken, or heavier-looking than the rest, or anything odd about the old woman or the kitchen?"
---
```

### 22

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Free to look: thirty pies, all golden, and a gran who keeps glancing at an empty letter rack by the door. No Pip in the oven. For a closer read, Wren flips Awareness 11 for a patched or heavy crust, and Tansy flips Medicine 11 to sniff which are wrong. Looking costs nothing; eating would." "wait" "wait"
```

```text
[GM, call 20 of 100]
--- while you were busy ---
Jaffa: "Thirty pies, one key. Pitch: add KEY, three marks: THE OLD GRAN BEGS YOU TO HAVE ONE KEY PIE MORE. So the one she's pushing on us is the one with the key in, and we don't eat thirty. Look before we chalk though. Gran, which one's your favourite, love? Don't chalk yet, what have you lot got?"
---
(said)
```

### 23

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Which is my favourite? Oh, love. The one I made for my Esmee. My Esmee never writes home either. Wren and Tansy, your checks if you want them, then somebody pick the sentence and say That's our answer." "wait" "wait" "wait"
```

```text
[GM, call 21 of 100]
--- while you were busy ---
Snap: "She keeps looking at an empty letter rack, and Tansy has forty unopened letters in her pocket. Just saying. Don't hand them over yet, but hold that thought."
Snap: Wren flips 7C: 7+3 = 10, fails. Suits: C.
Oatcake: Tansy flips KC: 13+6 = 19, succeeds. Suits: C.
Jaffa: "Aldric, you and I have one brain, KEY PIE, I'm delighted. Also: empty letter rack, and Oatcake's carrying forty unopened letters. Maybe Gran's been waiting for post? Oatcake, peek at who they're addressed to before we hand over anything."
Figroll: "Jaffa, great minds. And she keeps looking at an empty letter rack. Tansy, you've got forty unopened letters in your bag. Who are they to and from? Might be what gran's waiting for. Aldric helps Wren eyeball the crusts, soldier's nose for a tampered ration."
Figroll: Aldric flips 7H: 7+4 = 11, succeeds. Suits: H.
Snap: Wren plays 9D over 7C on Wren's flip: 9+3 = 12, succeeds. Suits: C D.
Snap: "Spending a 9 to make that a 12, because guessing which of thirty pies is a terrible bet."
Oatcake: (to GM) "Tansy's Medicine check on the pies was 19 - what do I smell? And without opening them, who are the forty letters addressed to and is there a sender on the back?"
---
(said)
```

### 24

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Wren, one pie on the sill has a patched crust and sits heavier. Tansy, your nose says the same: the other twenty-nine smell of bitter almond, and that one is just apple. The letters are all addressed to Esmee Gardner at this school, sent by Jane from Wickby. One says TO WHOEVER IS LOOKING AFTER HER. None opened." "talk So, sentence? Or just cut that one, if you're brave. She'll cry if nobody eats." "wait" "wait"
```

```text
[GM, call 22 of 100]
--- while you were busy ---
Figroll: "Her Esmee never writes home. Forty letters, one round hand. Tansy, what's on the top envelope? If it's to Mum, we've got the best present in the house. Sentence first: KEY PIE gets my vote."
Snap: "Oatcake, read us the envelopes before anybody chalks, if the handwriting is Esmee's that changes everything. And her favourite pie is the one for Esmee, so that's my bet for the key."
---
(said)
(said)
```

### 25

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 23 of 100]
--- while you were busy ---
Figroll: "New intel, new vote. Twenty-nine smell of almond, that's poison in every film I've seen, and KEY PIE still says HAVE, as in eat. I switch to Snap's L: HALVE, one mark. We cut the patched one, get the key, nobody chews. If we have spare marks, a full stop. Objections?"
Jaffa: "Bitter almond! Those 29 are poison, nobody so much as licks them. My vote is KEY PIE: she gets a guest eating, and it's the one that's just apple. HALVE is cheaper but she might cry. And keep those letters for the teacher, or Gran, but after the key. Hands up?"
---
```

### 26

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Tansy and Wren haven't voted on the new pair: HALVE or KEY. Settle it, chalk it, and say That's our answer." "wait" "wait"
```

```text
[GM, call 24 of 100]
--- while you were busy ---
Oatcake: "Warning first: twenty-nine of those pies smell of bitter almond. That's poison. Eat NOTHING. The patched one on the sill is plain apple, and it's the heavy one. Letters are all to Esmee Gardner at this school from a Jane in Wickby, never opened, one says To whoever is looking after her. I think they're for Esmee, not Gran. For the door I'm with KEY PIE, three marks: then she's begging us to have the one safe pie, and we cut it rather than bite it."
Snap: "WAIT. Twenty-nine pies smell of bitter almond, that's poison, nobody eats those. The patched heavy one on the sill is plain apple with the key. My vote: one mark, HALVE for HAVE, she begs us to cut a pie, we cut the sill one. No eating, no crying. KEY PIE works too if you'd rather have her point at it."
Snap: "And keep those letters. They're to Esmee Gardner from Jane, unopened. I smell the last door."
---
(said)
```

### 27

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Two for HALVE, two for KEY. The old gran's lip wobbles and she reaches for a plate. Aldric, you switched late, so you have the casting vote: say the word and chalk it, or hand the chalk to someone who will." "wait" "wait"
```

```text
[GM, call 25 of 100]
--- while you were busy ---
Figroll: "Two for KEY, I'll not die on the HALVE hill. KEY is fine so long as we cut and don't bite. Somebody chalk it, I've got the handwriting of a drunk bear."
Jaffa: "Two halves against me and Oatcake, and I don't mind, HALVE it is. Snap, you chalk. Oatcake, any objection?"
Oatcake: "Why not both? THE OLD GRAN BEGS YOU TO HALVE ONE KEY PIE MORE. One mark for the L, three for KEY, four of our five. She names the safe pie and begs us to cut it, nobody chews. Say yes and somebody chalk it, or shout now."
Snap: "It's two all, so how about BOTH: THE OLD GRAN BEGS YOU TO HALVE ONE KEY PIE MORE. One L, three letters of KEY, one full stop, exactly five marks. She begs us to cut the key pie, nobody eats. Yell now or I chalk next."
---
(said)
```

### 28

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 26 of 100]
--- while you were busy ---
Oatcake: "Aldric, mine is both at once, four marks: HALVE ONE KEY PIE MORE. Nobody has to lose."
Jaffa: "Both, perfect, five marks and everyone's happy. Go, Snap."
Figroll: "Casting vote: both. L, K E Y, and a full stop, that's five. Nobody eats anything. Unless someone yells, too late, here goes."
Figroll: Figroll chalks Door Two (5 marks): THE OLD GRAN BEGS YOU TO HAVE ONE PIE MORE is now THE OLD GRAN BEGS YOU TO HALVE ONE KEY PIE MORE.
Figroll: "That's our answer."
Snap: "Oatcake and I had the same idea at once, so that's both of us, and Jaffa handed me the chalk. Aldric, shout if you object."
---
```

### 29

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Please, loves, I BEG you, cut my key pie in half! She pushes a knife at you and the sill pie is suddenly the only one that matters. Out falls a brass key, sticky with apple. She wraps one half in a cloth. That one is for my Esmee, she says, and looks at the empty rack." "talk Grade A. The voice: Two people had the same idea and both of them were right. Do not get used to it. Aldric, your handwriting is atrocious." "track A grades +1" "scene Door three. The next sentence is already chalked on the board, and it is very cold on the other side." "write Door Three: THE KEY WILL BE IN THE PIT OF THE DRAGONS OF ICE" "talk Frost under the third door. Five marks. What is behind it is exactly what the sentence says. You can gawp first: Awareness, if you want a look." "wait" "wait"
```

```text
[GM, call 27 of 100]
--- while you were busy ---
Snap: "Ha, Figroll beat me to it, same sentence. Good chalk. Let's cut the sill pie and nobody lick the knife."
---
(said)
(said)
A grades: 2
(said)
On the board, Door Three: THE KEY WILL BE IN THE PIT OF THE DRAGONS OF ICE
(said)
```

### 30

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 28 of 100]
--- while you were busy ---
Figroll: "Ice dragons, no thank you. I fought one in another game. Aldric's pitch, thirst-based: add N so PIT is PINT, and SNAP in front of DRAGONS. THE KEY WILL BE IN THE PINT OF THE SNAPDRAGONS OF ICE. Flowers can't bite, and there's a drink in it. Five marks. Or cheap: O, DRAGOONS. Thoughts?"
Oatcake: "My favourite door yet. One mark: add R, DRAGONS OF RICE. Five marks, the full show: DRAGONFLIES OF RICE, add F L I E and the R. Tiny crunchy bugs instead of ice dragons. Or SNAPDRAGONS OF RICE, a pit of flowers, for Wren. And if anything stays icy, I have two bottles of fire. Have a gawp first?"
Snap: "Door three pitches, no chalk yet, and ONE chalker this time. One: add SNAP in front of DRAGONS, four marks, the pit of the SNAPDRAGONS of ice. Flowers. Plus an R makes them RICE, exactly five. Two: DRAGONFLIES of rice, also five. Or one mark, DRAGOONS, if you fancy soldiers, which I don't. Look first: I'll eyeball the frost under the door. What have you got?"
---
```

### 31

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Gawp all you like, it is free through the crack: a frozen cavern, dozens of blue dragons asleep in a heap, and gold and cups glinting underneath. Spaces cost nothing, by the way. Argue it, pick ONE chalker, and say That's our answer." "wait" "wait"
```

```text
[GM, call 29 of 100]
--- while you were busy ---
Jaffa: "Ice dragons, no thank you. Pitch: add TINY before DRAGONS, four marks, and R before ICE, one mark: THE KEY WILL BE IN THE PIT OF THE TINY DRAGONS OF RICE. Five marks. Tiny, edible, no frost. Silly? Yes. Better? Please tell me."
Snap: "Figroll's PINT is the best odds on the table: no pit to climb into and nothing with teeth, just a frosty pint with flowers and a key. My vote. I won't touch the chalk this time, Figroll, it's your drink."
---
(said)
```

### 32

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait"
```

```text
[GM, call 30 of 100]
--- while you were busy ---
Oatcake: "PINT OF THE SNAPDRAGONS gets me. No pit, no teeth, five marks, and I'm a brewer - I'd never vote against a pint. Figroll chalks, nobody else touch it."
Figroll: "Wren's in for PINT. Oatcake, Jaffa? It's N plus SNAP, five exactly. I'm holding the chalk and not writing till one of you backs it or shouts."
Jaffa: "PINT and SNAPDRAGONS beats mine, I'm a tavern singer, I know a good pint. Aldric, chalk it. Only you this time."
---
```

### 33

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Waiting on the chalk, Aldric." "wait" "wait" "board"
```

```text
[GM, call 31 of 100]
--- while you were busy ---
Figroll: Figroll chalks Door Three (5 marks): THE KEY WILL BE IN THE PIT OF THE DRAGONS OF ICE is now THE KEY WILL BE IN THE PINT OF THE SNAPDRAGONS OF ICE
Figroll: "That's our answer."
Snap: "Gold glinting, you say. Changes my maths: PINT deletes the pit, gold and all. Jaffa's TINY DRAGONS OF RICE keeps the pit and any gold, and the worst that bites is a grain. I switch to Jaffa. Figroll, sorry, I'll owe you a drink out of the takings. Jaffa, you hold the chalk."
Figroll: "Already chalked, Wren, sorry about the gold. Snapdragons don't bite, much."
Jaffa: "Too late, Snap, Figroll's already chalked it. Pint it is. Aldric, don't drink the key."
Snap: "Well, cheers. No gold, but no dragons. If there's ever a next time I'm keeping my pit."
---
(said)
Door One: THE WEE GAL'S PET CAT IS NOT HUNGRY FOR TOES.
Door Two: THE OLD GRAN BEGS YOU TO HALVE ONE KEY PIE MORE.
Door Three: THE KEY WILL BE IN THE PINT OF THE SNAPDRAGONS OF ICE
```

### 34

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "scene Door three opens on a small snug bar, all blue tiles. One frosted pint stands on a table, taller than a child. Around its foot, a bed of snapdragons made of clear ice, snapping at nothing. The key is at the bottom of the glass." "talk Grade B. The voice says: Adequate. A drink in a school, honestly. How does the key come out? Drink it down, Resilience 11. Fish past the flowers, Acrobatics or Stealth 11. Or something cleverer. A bad go costs you something small, never the key." "say Made up: Resilience 11 to drink it down, Acrobatics or Stealth 11 to fish past ice flowers. PINT was not in the adventure notes, so I invented a snug with snapping flowers. Very fun to do." "wait" "wait"
```

```text
[GM, call 32 of 100]
--- while you were busy ---
Figroll: "GM, it's chalked, it's on the board, and That's our answer. Aldric awaits his pint."
---
(said)
(said)
(noted)
```

### 35

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 33 of 100]
--- while you were busy ---
Figroll: "Ladies, stand back. This is what I was hired for. I'm not fishing, I'm drinking. Unless anyone's got a better plan, Aldric kicks the nipping flowers aside, climbs on the table and drinks the pint down to the key."
Figroll: (to GM) "Is drinking the pint safe as far as I can tell, and would someone holding the flowers off give me Good Luck?"
Jaffa: "Aldric. A pint taller than a child, free, with a key in it. This is your whole career. If you drink, I'll lead a drinking song to get you through it: down it, down it. Or Tansy warms the flowers and somebody fishes. Your call, you old sot."
Snap: "Don't drink the whole thing, Aldric, I can see your face. Plan: I stand on a chair, bend a wire from my tinker's kit into a hook, and fish the key out from above, well clear of the ice teeth. Anyone want to keep the snapdragons busy? Or has Tansy got a better trick?"
Snap: (to GM) "Using my tinker's kit wire as a long hook from on top of a chair, or tying my rope round the glass and tipping it away from us: does either get me the key, and does it help the odds?"
Oatcake: "Brewer's answer: don't drink it, pour it. I've got 20 metres of rope. Loop it round the top of the glass, everybody heaves from well back, the pint tips over, the key washes out, and the snapdragons get a face full. No teeth near fingers. GM, can we? And I'll save the fire bottles for something that really bites."
---
```

### 36

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk All three work, pick one. Drinking: it looks like plain cold ale, Resilience 11, and someone holding the flowers off gives Good Luck. Wren's hook from a chair: Acrobatics 11 with Good Luck for the wire. Tansy's rope tip: whoever pulls hardest, Might 11, the rest can Support, and success means nobody goes near the teeth." "wait" "wait"
```

```text
[GM, call 34 of 100]
--- while you were busy ---
Figroll: "It breaks my heart, but Tansy's rope is the smart one and nobody loses a finger. I've got 20 metres in my pack and the biggest arms. Loop it, I heave, Might, the rest of you Support. Waste of good ale."
Jaffa: "Rope gets my vote, nobody near the teeth. I'll call the heave with a sea shanty. But if Aldric insists on drinking, I'll hold the flowers' attention and sing him down. Which is it, lads?"
Snap: "I've got 20 metres of rope, Oatcake, it's yours. My hook is good odds too. But this is Aldric's career moment, so your call, big man: pull or drink? Say which before I move."
Oatcake: "Aldric's been waiting all day for this, let the man drink. I'll help: Tansy dances in with the coil of rope, hopping about and flicking the flowers away from his ankles, light on her feet."
---
(said)
```

### 37

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Aldric, your career, your call: heave the rope (Might 11) or drink it (Resilience 11). Flip whichever it is. Anyone Supporting says so and flips against 11." "wait" "wait" "wait"
```

```text
[GM, call 35 of 100]
--- while you were busy ---
Figroll: "You talked me into it. I drink. Oatcake, dance those flowers off my ankles; Jaffa, sing me down it. Helpers flip first, then me."
Snap: "Supporting Aldric: I hop up on the chair and drop the loop neatly round the top of the glass, so he only has to pull."
Snap: Wren flips 5H: 5+5 = 10, fails. Suits: H.
Oatcake: "Dance break! Tansy hops and flicks those flowers clear of your boots."
Oatcake: Tansy flips QD: 12+6 = 18, succeeds with 1 Extra Success. Suits: D.
---
(said)
```

### 38

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Tansy's dance works: the snapdragons chase her toes instead. Good Luck for Aldric. Wren, the loop slips off the icy rim. Jaffa, sing him down if you like, then Aldric, Resilience 11, flip it." "wait" "wait" "wait"
```

```text
[GM, call 36 of 100]
--- while you were busy ---
Jaffa: "Oh he drinks, he drinks, the sellsword drinks, and every glass he ever drank was only practice for this one! All together!"
Jaffa: Bramble flips 9H: 9+6 = 15, succeeds with 1 Extra Success. Suits: H.
Jaffa: "Good Luck from me and Tansy. Down it, Aldric!"
Snap: "My loop slid off and he's drinking anyway, so I'm saving my cards. Go on, Aldric, chug."
Figroll: "For Esmee, for Pip, and mostly for me."
Figroll: Aldric flips 5H JS 6H (Luck +2): 11+6 = 17, succeeds. Suits: H S H.
---
(said)
```

### 39

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Aldric drains a pint as tall as a child to a chorus of himself, and the key clinks against his teeth at the bottom. The snapdragons applaud, which is just snapping. He is extremely well, and very slightly taller in his own opinion." "scene Door four. A storm, black water, and a ship going down fast. Somewhere aboard is a door. You have about ten minutes before the deck is under." "write Door Four: THE SEA IS SINKING YOUR SHIP" "talk Five marks, and whatever it says, there is still a sea. Think about who the ship belongs to, and what sinking it. Pitches? Agree, one chalker, That is our answer." "wait" "wait"
```

```text
[GM, call 37 of 100]
--- while you were busy ---
Figroll: "Taller in every way, thank you. Door four, old soldier's answer: THE SEA IS NOT SINKING YOUR SHIP, plus a full stop, four marks. It's boring and it works, same as the cat. Downside: a ship in a storm that's not sinking is still in a storm. Clever ones?"
---
(said)
(said)
On the board, Door Four: THE SEA IS SINKING YOUR SHIP
(said)
```

### 40

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 38 of 100]
--- while you were busy ---
Snap: "Door four: the boring safe one is IS NOT SINKING YOUR SHIP, three marks plus a full stop. Cheap one: add a T, IS STINKING YOUR SHIP, she stays afloat and just smells. Bad grammar risk though. Also who is YOUR? If it's Esmee Gardner, our voice, then it's her forty unread letters dragging her down, maybe. Pitches?"
Snap: (to GM) "What can Wren tell about whose ship this is: any name on the hull, a ship's wheel, a figurehead, anything written?"
Oatcake: "Door four pitches. Sensible, three marks: THE SEA IS NOT SINKING YOUR SHIP. Silly, two: add R and M, THE SEA IS SINKING YOUR SHRIMP, ship's fine, somebody's supper isn't. Or three: STINKING UP YOUR SHIP. I vote sensible with ten minutes on the clock. Also whose ship? We've got Esmee's letters, keep an eye out for her aboard."
Jaffa: "Aldric, a hero, slightly taller. Pitch: add UNDER, five marks: THE SEA IS SINKING UNDER YOUR SHIP. The water goes down, not us, like a tide going out, and there's still a sea. Cheaper is NOT, three. Who's Esmee to this ship, though? I reckon it's hers, with all those unread letters. Don't chalk yet."
---
```

### 41

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Wren: the figurehead is a girl with a smile you have seen on a wall, and the name on the stern is painted over twice. Under the top coat it says JANE. Whose ship? The chalk says YOUR, and it is talking to whoever reads it." "talk Pitches so far: NOT, SHRIMP, STINKING, and Bramble's UNDER. Agree, pick one chalker, ten minutes and counting." "wait" "wait"
```

```text
[GM, call 39 of 100]
--- while you were busy ---
Oatcake: "The stern says JANE under two coats of paint. So it's her ship, and the letters are hers. I vote NOT, plus the full stop, four marks. UNDER is lovely, but a sea that drops out from under a ship is a ship that falls. Figroll chalks if nobody objects."
Figroll: "Ten minutes, no poetry. I vote NOT plus a full stop. UNDER might drop the water and us with it, and a ship on the seabed is still a sunk ship. JANE's her ship, so Tansy, keep them letters dry. Jaffa, Wren, Oatcake: NOT or not? One of you chalk, I've done two."
Jaffa: "JANE under two coats of paint! The letters are from Jane. Ten minutes, so I'll drop UNDER and take Aldric's NOT with the full stop, unless anyone's keen on a tide. Aldric chalks, then we find the door and whoever's aboard."
---
(said)
(said)
```

### 42

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 40 of 100]
--- while you were busy ---
Snap: "JANE under two coats of paint, and the figurehead is the girl off the wall. It's Jane's ship and someone's tried hard to paint her out. I vote NOT plus a full stop, sensible with ten minutes. Once we're aboard, let's get those letters to Esmee, that's my hunch for what's really sinking it. Oatcake, you chalk? Only you."
Figroll: Figroll chalks Door Four (4 marks): THE SEA IS SINKING YOUR SHIP is now THE SEA IS NOT SINKING YOUR SHIP.
Figroll: "That's our answer."
Oatcake: "Figroll's done two, so I'll take it unless someone's already got the chalk."
Jaffa: "I've got the chalk, hands off everyone. That is our answer."
Oatcake: "Beat me to it again, old man."
---
```

### 43

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Grade B. The voice: Correct. Dull. I have nothing against dull. The sea stops pulling and merely throws itself about. The ship stays up, the deck pitches, and somewhere there is a door. One of you flips Awareness or Survival, 11, to find it. The rest may Support. Keep those letters dry." "wait" "wait" "wait"
```

```text
[GM, call 41 of 100]
--- while you were busy ---
Figroll: "Done. My handwriting, their problem. Now find the door on this tub."
Jaffa: "Aldric and I were both going for the chalk again, fine. NOT it is."
Figroll: "Sharp eyes do the looking: Wren or Tansy, not me. Aldric Supports by roping us all together and hauling anyone who slides, so the looker can just look."
Figroll: Aldric flips KS: 13+6 = 19, succeeds. Suits: S.
Snap: "Door hunt: my Awareness is only 3, so anyone with better Survival take the lead and I'll support. If nobody has more, I'll lead and you all chip in. Shout your number."
---
(said)
```

### 44

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Aldric ties you all together and hauls like a capstan, so whoever leads has Good Luck. Awareness: Aldric 4, Wren 3, Tansy 3. Survival: Bramble 3. Somebody lead and flip it, 11." "wait" "wait" "wait"
```

```text
[GM, call 42 of 100]
--- while you were busy ---
Jaffa: "Whoever's got the best eyes flip for the door. I'll Support with a shanty so nobody panics."
Jaffa: Bramble flips KS: 13+6 = 19, succeeds. Suits: S.
Oatcake: "Letters go in my bedroll, wrapped tight. Then I rope us all together so nobody goes over the side while someone sharp-eyed hunts for the door. That's my Support: Might, knots, heaving."
Oatcake: Tansy flips AH: 1+3 = 4, fails. Suits: H.
Figroll: "Turns out I'm the sharp-eyed one, God help us. Aldric lashes himself to the mast and looks for the door."
Figroll: Aldric flips 9D 4C (Luck +1): 9+4 = 13, succeeds. Suits: D C.
Snap: "I'll take it, Aldric's holding the rope and Bramble's singing, that's two lots of Luck. Looking for a door."
Snap: Wren flips 8D 7H 4C (Luck +2): 8+3 = 11, succeeds. Suits: D H C.
Jaffa: "Wren, you lead, you've got the rafter eyes. I've sung my bit, you've got Good Luck from me and Aldric."
---
(said)
```

### 45

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Wren spots it: a plain door flat in the deck of the captain's cabin, under a chart of Wickby. You haul it open, and the sea comes with you. It fills the classroom up to the desks, bursts the other doors, and floating past come your best work: the lion, on his back, still not hungry for anything, and Janey riding him. The floor groans." "scene The classroom, waist deep in sea, floor splitting. A lion floats by. The closet door drifts past, third shelf and all. Something is about to give way." "talk One check for everybody: who is holding the party together, and how? Flip whatever Skill fits, against 11. Everybody else can Support it." "wait" "wait" "wait"
```

```text
[GM, call 43 of 100]
--- while you were busy ---
Oatcake: "My knot came undone - flipped an ace. Aldric's holds, so ignore mine. Wren, you lead; Bramble's shanty and Aldric's rope behind you."
Snap: "11 on the dot, not a point wasted. Door, there! Keys ready."
---
(said)
(said)
(said)
```

### 46

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 44 of 100]
--- while you were busy ---
Figroll: "Everyone's still on my rope. I'll be the anchor: Aldric plants his boots on the doorframe and holds the lot of you, Might. Support me any way you like, and I've still got four cards doing nothing if it goes badly."
Oatcake: "Raft! Tansy goes skipping desk to desk with the rope end, lashing them together so everyone has something to stand on, bedroll of letters held on her head."
Oatcake: Tansy flips 5C: 5+6 = 11, succeeds. Suits: C.
Snap: "I scramble up onto the lockers and string the rope across the room so nobody gets swept off, and I'll haul Janey and Pip if I spot him. But somebody hold the letters high and tell the voice: Esmee, your Jane wrote to you forty times and you never opened one. That's my bet for what stops the sea."
Snap: (to GM) "Is Pip anywhere in this room, and can I get my rope strung from the lockers so people can hang on?"
Jaffa: "My turn to hold us: I stand on a desk and sing the whole room together, everyone grab the next hand, breathe on the chorus. Friendly and calm, Work the Crowd. GM, is that me leading? Rest of you Support, keep those letters high."
---
```

### 47

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Bramble leads: Performance with Good Luck from Work the Crowd, and Tansy's raft gives you another. Aldric and Wren flip Might or Athletics against 11 to Support first, then Bramble. The rope does go across from the lockers. No Pip in this room, only his cap. When Wren shouts about forty letters, the bored voice stops mid-yawn and says nothing at all." "wait" "wait" "wait"
```

```text
[GM, call 45 of 100]
--- while you were busy ---
Figroll: "Bramble's the voice, I'm the post. Aldric holds the rope end and anyone who floats past."
Figroll: Aldric flips 2D: 2+6 = 8, fails. Suits: D.
Snap: Wren flips 3C: 3+1 = 4, fails. Suits: C.
Oatcake: "11 on the nose, the desks are lashed. And Miss... Esmee? I've got them here, dry, all forty. Every one sealed. I haven't read a word, they're yours. Do you want to open one, or shall I hold them for you?"
---
(said)
```

### 48

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk Aldric and Wren slip, but Tansy's raft holds, so Bramble sings with Good Luck. The voice, very quietly: Hold them. Dry. Bramble, Performance, flip it." "wait" "wait" "wait"
```

```text
[GM, call 46 of 100]
--- while you were busy ---
Snap: Wren plays 10D over 3C on Wren's flip: 10+1 = 11, succeeds with 1 Extra Success. Suits: C D.
Snap: "That's an 11. I've nine cards and nothing else to spend them on, so here's one for the tavern singer. Sing, Bramble."
Figroll: Aldric plays 7C over 2D on Aldric's flip: 7+6 = 13, succeeds with 1 Extra Success. Suits: D C.
Figroll: "Not on my watch. That's a card well spent, Bramble, have your Luck."
Jaffa: "Hold hands, breathe on the chorus, nobody drifts off on their own, the sea can wait, we're all here."
Jaffa: Bramble flips 10S 9S QS (Luck +2): 12+6 = 18, succeeds. Suits: S S S.
---
(said)
```

### 49

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "scene A great steep hall of empty benches, chalk hanging in the air like snow. A small boy sits on the front bench, dry and bored. Above a tall desk, in a whirl of rulers and compasses that nothing gets through, sits Esmee Gardner. Beside her stands a girl of sixteen, white at the edges." "talk Pip! It is very much Pip, and he is delighted to see anybody. I have been clapping when she says to, he says. Jane, the girl, smiles exactly like the pictures. Let us see your marks, says Esmee, and reads them: A, A, B, B." "talk One of you, she says, may stay, and be my Jane. She means it, and thinks it is an honor. What do you say?" "track Esmee +2" "talk Those two A grades already count as 2 of the 4 successes it takes to move her. Each time one of you speaks up: Persuasion, Rapport, Presence, Insight or Performance, against 14. Using something you saw gives Good Luck. Being cruel or blunt adds Pressure." "wait" "wait" "wait"
```

```text
[GM, call 47 of 100]
--- while you were busy ---
Jaffa: "18! Everybody hanging on. Esmee, love, you're allowed to join in, chorus is easy."
---
(said)
(said)
(said)
Esmee: 2
(said)
```

### 50

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 48 of 100]
--- while you were busy ---
Figroll: "Aldric unties himself, takes his helmet off. I've signed up for a lot of things for a free drink, miss, but being somebody else's Jane isn't one. And you don't need a stand-in. There's an old woman downstairs who begged us to cut her pie, wrapped half of it in a cloth, said that one's for my Esmee, and looked at her empty letter rack. She isn't waiting for marks. She's waiting for you."
Figroll: Aldric flips 6S JD (Luck +1): 11+6 = 17, succeeds. Suits: S D.
Jaffa: "Esmee, we can't stay, and you don't need one of us. That girl beside you is how she looked at sixteen. The real Jane grew up, and she's been writing to you from Wickby, forty times. She didn't stop. She's looking for you. Take one, please, just hold it."
Jaffa: (to GM) "Am I good to flip for that, with Good Luck for the letters, the dusty last hundred pictures and JANE painted on the ship?"
---
```

### 51

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "track Esmee +1" "talk The rulers slow down. She looks at Aldric as though he has handed in something on time. Yes, Bramble: flip Rapport with Good Luck, 14. Wren, Tansy, you have not spoken up yet." "wait" "wait" "wait"
```

```text
[GM, call 49 of 100]
--- while you were busy ---
Oatcake: "Esmee, you don't need one of us to play Jane. She wrote to you forty times from Wickby. They were stuck behind the third shelf, not one opened. I think she stopped turning up in this classroom because she grew up, not because she stopped caring. And your mum's saving you half a pie and watching an empty letter rack. Here are your letters. Read one."
Oatcake: Tansy flips 3H 3C (Luck +1): 3+4 = 7, fails. Suits: H C.
Figroll: Aldric plays 4H on Aldric's flip: 11+6 = 17, succeeds with 1 Extra Success. Suits: S D H.
Snap: "Nobody stays, and nobody get blunt. What I saw: pictures stop at sixteen, the ship's name painted over twice, and forty unopened letters from Wickby, one saying TO WHOEVER IS LOOKING AFTER HER. Jane grew up, Esmee. She isn't gone, she's writing. My pitch: we ask her to open that one first. I can read her with Insight and I've a queen of spades waiting. Bramble, want to open or follow?"
Figroll: "Go on, Bramble, open the chorus. Gently. Nobody be clever at her."
Jaffa: Bramble flips 2S JC (Luck +1): 11+5 = 16, succeeds. Suits: S C.
Snap: "One more should do it. All yours, Bramble, I'll mop up if it slips. My queen's still warm."
---
Esmee: 3
(said)
```

### 52

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "track Esmee +3" "talk Bramble lands it, Aldric had already landed it twice, and the rulers clatter down one by one. Six where she needed four. She comes down off the tall desk, a small old woman, and Tansy puts the string bundle in her hands. She holds it a long time." "talk Which one first, she asks, and for once she is not marking anybody. You choose. Somebody hand her a letter and say what you do with the rest of the room." "say The two A grades plus letters is 4 of 4 before anyone rolls. I had the party talk for it anyway. The climax needs more successes or fewer freebies." "wait" "wait" "wait"
```

```text
[GM, call 50 of 100]
--- while you were busy ---
Oatcake: Tansy plays QS over 3H on Tansy's flip: 12+4 = 16, succeeds with 1 Extra Success. Suits: H C S.
Oatcake: "That's my queen. They're dry, Esmee. I kept them dry like you asked."
Jaffa: Bramble plays 4H on Bramble's flip: 11+5 = 16, succeeds with 1 Extra Success. Suits: S C H.
Jaffa: "And if you want someone to read it with you, we're right here. We'll sit, I'll hum. You don't have to do it alone."
Figroll: "The one that says TO WHOEVER IS LOOKING AFTER HER, I vote, and it's you reading it. I'll sit on the front bench with the kid, give Pip his cap, and tell him about the siege while she reads. Then we walk him home to Marda, and the old woman gets her other half a pie with her daughter at the table. And somebody owes me a drink."
Oatcake: "My pick: the one that says TO WHOEVER IS LOOKING AFTER HER, because that might be you, or somebody you need to thank. And for the room: Pip goes home, we bail the sea, and half a pie waits for you downstairs, so go eat with your mum when you're done. Others, any objection to that letter?"
---
Esmee: 6
(said)
(said)
(noted)
```

### 53

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "scene Esmee at a front-row desk, far too small for her, unfolding one sheet. Chalk settles like snow. Aldric is on the bench beside Pip, who has his cap back." "talk To whoever is looking after her, she reads. She will say she is busy. Make her eat something. Tell her my grammar is still bad and the children do not mind. There is a room here with a window on the sea, and a blackboard she is welcome to correct. Love, Jane. Esmee reads it twice and does not correct anything." "talk She asks the chalk Jane to sit, and it does, and it is only a drawing. She will want help packing, and eats half a pie first. Then, because she cannot help herself, your reports." "talk Aldric: Drank beyond requirements. Handwriting poor. Told a lonely child a goose story and then said the truest thing in the room. Wren: Removed a key from a lion without once thinking it was a good idea. Gave a good card to somebody else." "talk Bramble: Sang at a lion, a pint and a sea. All three listened. I am not used to being asked to hold something gently, and you asked. Tansy: Lied to a child about veterinary dentistry. Kept forty letters dry and opened none. I could not have done that. I did not." "talk The front door is back. Pip has learned four words and is told he used them wrong. Marda pays 8 Gold each. You may each keep one stub of chalk: it writes one word, once, and it comes true. What would you write?" "wait" "wait" "wait"
```

```text
[GM, call 51 of 100]
--- while you were busy ---
Jaffa: "She came down! Aldric, Tansy, Wren, which letter? My vote is the newest one, so she hears how Jane is now, not how Jane was. Then we take Pip home and somebody takes Esmee that pie. Esmee, I'll hum while you read."
Snap: "I vote the one that says TO WHOEVER IS LOOKING AFTER HER. It sounds urgent, and I reckon that's you again, Esmee. And me: I go sit by Pip, give him his cap, tell him Marda's waiting, and open the front door if it needs opening. Lockpick's perk. Also somebody remember the half pie."
---
(said)
(said)
(said)
(said)
(said)
(said)
```

### 54

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "wait" "wait" "wait"
```

```text
[GM, call 52 of 100]
--- while you were busy ---
Snap: "OPEN. And I don't write it tonight. I keep the stub in my boot for the one job where the odds are rotten, because a lockpick's worst day is a lock that won't. Eight Gold and nobody poisoned, I'll take that job any week. Night all."
Jaffa: "Made it, everyone. Esmee, thank you. My word is ENCORE, and I'm not wasting it till something good ends too soon. Aldric, first round's on me."
Figroll: "ROUND. One word, once, and it comes true: a round for the whole tavern, Esmee and her mum included. I'll be buying, which is how you know it's magic."
Oatcake: "Tansy isn't writing hers tonight. It's going in her apron, but the word is NOT. Next time something of mine is about to explode, I want to be able to write it. And I never lied, I checked those teeth thoroughly."
---
```

### 55

```text
cd /tmp && python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/chalk2 GM "talk ROUND, ENCORE, OPEN and NOT. Four good words. Esmee does not correct any of them. Night all, and thank you, that was lovely to run." "finish Esmee was talked down, 6 successes of 4. Pip went home, 8 Gold each, and nobody drew a weapon."
```

```text
[GM, call 53 of 100]
(said)
THE FIGHT IS OVER. Esmee was talked down, 6 successes of 4. Pip went home, 8 Gold each, and nobody drew a weapon.
```

## Said

**School of Chalk: done in 53 of 100 calls.** Esmee was talked down, Pip went home, and nobody drew a weapon.

**Scenes**
- Walk up (I added it): Wren spotted Pip's boot print.
- Cat: NOT hungry for toes. A lullaby, a fake dentist and a goose story got the key. Grade A.
- Pie: HALVE ONE KEY PIE MORE. Grade A.
- Pit: the PINT OF THE SNAPDRAGONS. Aldric drank it. B.
- Ship: NOT sinking. B.
- Flood: Bramble sang everyone down safely.
- Lecture hall: letters handed over, Esmee sat down and read one.

**Checks I made up** (all 11)
- Medicine (cat dentistry) and Performance (lullaby): both felt great.
- Resilience to drink the pint, or Acrobatics, Stealth or Might to get the key other ways: good choice to offer.
- Awareness to spot the odd pie: fine.

**Social:** Successes worked, but two A grades plus the letters equal the 4 needed, so the climax is won before anyone flips. I still had them talk. Pressure never came up, and my success count was loose.

**Travel:** Thin. One leg gave a clue and a herb; failures cost nothing.

**Missing or unclear**
- The table let Door One be chalked twice, despite "one go".
- Page 5 doesn't say whether you still roll to find the door once the ship is fixed. I did.
- Work the Crowd doesn't say how big a crowd is. I counted a girl and a lion.

**Characters:** Aldric and Bramble had lots. Tansy did well on wits. Wren had one great heist, but no lock to pick. The eraser, healing and fire bottles went unused.

**Fun?** Yes. Watching them argue over single letters was the best part. The slowest was waiting on votes.

**Notes for next time:** name one chalker before the arguing starts, and ask for more successes at the end.

**Drawings**

```
                 ALDRIC DOES HIS DUTY
                    _____________
                   |~~~~~~~~~~~~~|
                   |   \o/       |     "down it!"
                   |    |  glug  |        o
                   |   / \       |       /|\  ~ la la
                   |             |       / \
                   |         o=m |
                   |_____________|
              \V/  \Y/  \V/  \Y/  \V/  \Y/
               |    |    |    |    |    |    snap. snap.
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
```
They could have pulled the glass over with a rope from a safe distance. He said it broke his heart, agreed, and then drank it anyway.
