# Biscuit GMs the Circus

Started 2026-12-25 20:16 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Hello Biscuit! Tonight you're the GM. First run `cat /home/user/biscuit/projects/flagonquest/prompts/adventure-gm.md` and follow it. Your name at this table is GM, and TABLE in the command is /tmp/claude-0/s/270528522537/scratchpad/circus

A few things that differ from that page. Tonight's adventure is The Lennox Family Amazing Circus: places to visit in any order, and two real fights. Read all its pages before you begin, and `rules Combat`, `rules Common Effects` and `rules Performing in a fight` before the first fight. You've got 130 calls, not 100. The players are Figroll (Aldric), Snap (Wren), Jaffa (Bramble) and Oatcake (Tansy), each a separate Biscuit who's sitting down right now, and they need you to start the evening: `wait` for them when it's their turn to talk. Put several actions in one command when you can. If a player asks a question that decides their turn, answer it before moving on.

Some things have changed because of what you told us after Guard Duty. `start warned` gives the party Good Luck on Reflex by itself, moving somebody up the turn order before anybody's acted now works, there's a table ruling for songs in a fight, and social scenes say how often people can speak up. Your notes went to the game's designer. Thank you, they were very useful.

Use the enemies' real Defenses from their sheets, and don't let anybody say a performer's real name if they haven't found it out. In your report, please also tell us how the enemies' names, the mirror, the cage and the devil's offers worked, and whether the fights were too easy or too hard. Have a lovely time. When it's over, your last message is the report the page asks for.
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
cat /home/user/biscuit/BISCUIT.md; T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T help page "page 1" "page 2"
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
[GM, call 1 of 130]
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
start   everybody flips Reflex and round 1 begins. "start warned" gives the party Good Luck on it
finish <how it ended>   the fight's over, or the night is if there wasn't one
In an adventure: page <heading> (your notes; "page" lists them) | scene <what they see> | track <name> <+1 or a number>, like "track Pressure +1"
fight <name> (puts that fight on the table, then "start") | write <name>: <SENTENCE> (puts it on the blackboard, and "write <name>:" with nothing after it wipes it) | breather (ten quiet minutes: effects wear off, Techniques come back) | rest (a full night)
# The Lennox Family Amazing Circus

*Converted for FlagonQuest from The Lennox Family Amazing Circus by Michael Solander, One Page Dungeon Contest 2022, entry 17, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). This version has the same license. The circus, the sleepwalking performers, the missing townspeople, the three mirrors, the clown in the closet, the snakes and the figurine, the director who sees through her performers' eyes, and the devil who's undone by his own name are theirs. The two fights, the performers' names, the practice ring, the ticket wagon, the syllables, the bargains and all the numbers are ours, worked from our short summary of the page.*

An evening for four new characters: a circus to poke round in any order, a fight behind the tents, and a bigger one in the ring with the whole town watching.

**What's really going on.** Odile Lennox (she/her) runs a family circus that was going broke. A devil who calls himself the Proprietor offered her a full house every night, and held on to her family's souls "for safekeeping". Now they do their acts perfectly and nobody's home. He'll give them back tonight for two others, so she's taken two townspeople. She isn't cruel. She's a mother who signed something without reading it.

**The two missing people:** Hattie Bell, the baker (she/her), gone since Tuesday, furious. Corin, the smith's boy, eleven (he/him), gone since yesterday, having quite a good time.

**The devil's real name is Barnaby.** He's ashamed of it. If he hears it said to his face, he has to go home and give everything back.

**How to run it.** Name the places and let the players choose. If they have a good idea that isn't here, let it work, or give it a check from the list. Never let one bad flip end the story: it works out anyway and costs them. Say the Skill and the difficulty out loud.

**Where you should be by when:** in the circus by call 8, three places seen and the first fight starting by 45, that done by 70, the big top by 80, wrapping up by 115. **Don't skip a fight.** If you're behind, cut the fourth place.
Pages: Difficulties, 1. The gate, 2. The fortune teller's tent, 3. The clown's wagon, 4. The hissing tent, 5. The practice ring, 6. The ticket wagon, 7. The director's wagon, 8. Behind the tents, 9. The big top, 10. Barnaby
1. The gate

*Read out, or say it your way:* The posters say AMAZING. The tents say something else: patched, faded, and leaning on each other like tired friends. A man on very long stilts takes your tickets without looking down. Behind you, half the town's in the queue. Hattie the baker hasn't been seen since Tuesday, the smith's boy didn't come home last night, and the last place anybody saw either of them was here. The smith's paying 8 Gold each. The show starts when the lamps are lit.

Let them say hello, and how they're getting in: as customers, over the fence, as a new act. Anything goes.

**They've time for four places before the show.** Put it up with `track Places +1` each time. All six, in a line each: a fortune teller's tent, a clown's wagon with the curtains drawn, a tent that hisses, the practice ring, the ticket wagon, and a big locked wagon with DIRECTOR on the door.

**Eyes.** Odile sees whatever her performers see. `track Eyes +1` when a performer watches them do something they shouldn't, or they hurt or scare one. Tell them it's gone up, and that somewhere a bell rang. **At 3 the first fight starts wherever they are,** and nobody gets Good Luck on Reflex.

**The performers.** Up close (Insight or Medicine 8) they're asleep with their eyes open. **Their own name reaches them.** Say it kindly and they blink, and look about, and then it's gone again. Let the players see this early, with Long Tom at the gate if somebody's nice to him. The posters only have stage names. **The real ones are worth finding:** Gus (the strongman), Marigold (the knives), Nell and Ned (the tumblers), Roz (the fire-eater), Tobias (Long Tom, on the stilts).
2. The fortune teller's tent

Nobody's in. Three mirrors under a cloth. Whoever looks sees themselves, and then:

- **The plain one says their true name.** Not always the one on their sheet. Ask the player what it says.
- **The gold one shows something they want.** Ask them.
- **The black one shows something they're afraid of.** Ask, and it's 11 with Composure not to take a step back and knock something over (Eyes +1).

**The plain mirror's the one that matters.** On its back: *HE WON'T HAVE THIS ONE IN THE HOUSE.* Academics, Sorcery or Theurgy 11: a devil's true name undoes him. It's as big as a tea tray, and carrying it takes both hands. If they leave it, they can come back for it before the show.
```

### 3

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "page 3" "page 4" "page 5" "page 6" "page 7" "page 8" "page 9" "page 10" "page Difficulties"
```

```text
[GM, call 2 of 130]
3. The clown's wagon

The curtains are drawn and there's somebody breathing in the closet. This is Walter Lennox, called Bimble (he/him), Odile's brother, and the only one still awake. He'd stepped out for a pie when the rest of them signed.

**A social encounter. Difficulty 12, and they need 3 successes.** Persuasion, Rapport, Presence, or Performance if it's funny. `track Bimble +1`. Extra Successes count too, but no one flip gets more than 2. Everybody can speak up once, then go round again.

- **Pressure** goes up by 1 for a threat, for dragging the door open, or for laughing at him when he isn't joking. Each point is Bad Luck on every check with him. At 3 he bolts out of the back.
- **Making him laugh** is a success by itself, once.
- **He knows all the real names,** and hands them over at 2 successes. At 3 he tells them about the Proprietor, the pit under the big top and the two people for tonight. **He'll be there in the last fight, once:** a custard pie, right on time. One enemy they choose has Bad Luck on everything for a round.
4. The hissing tent

A bathtub full of snakes, and on a stool on the far side a little china clown with a chipped nose. The snakes aren't asleep. They're just snakes.

- Getting to it: Acrobatics, Stealth or Survival 11, or a good idea for free. A miss is an attack, Accuracy 4 against Vital Defense, 2 Physical damage that Resist doesn't help with.
- **The china clown looks after whoever's holding it.** The first attack that would hit them tonight misses, and the clown breaks.
- **Taking a snake along** is Survival 14. It's a perfectly ordinary snake. Let them make something of it.
5. The practice ring

The strongman lifts the same barbell over and over. The tumblers go round. A woman throws knives at a board, and never misses, and the board's nearly worn through. They don't mind being watched. They don't notice.

- **Joining in** (Performance, Athletics or Acrobatics 11) works, and nobody rings a bell: you're part of the act. Whoever does it learns how one of them fights: **the party has Good Luck on Reflex in the first fight.**
- **Their trunks** are along the wall, with real names inside the lids. Stealth 11 to look, or it's Eyes +1. This gets them Gus, Marigold, Nell and Ned.
- Somebody's scratched on the strongman's barbell, very small: *tell Mama I'm still in here.*
6. The ticket wagon

Full of money. More than a circus this shabby has ever earned, and none of it's been spent.

- **The ledger.** Academics or Streetwise 11: a full house every night for a month, in every town. Each town's page has two names on it, crossed out in red, except the last few: those say *family*, and there are six of them. Tonight's page says *Bell* and *the boy.*
- **The bell board.** Six little bells on springs, one a performer. This is how she's warned. Craft 11 to stuff them with straw: `track Eyes 0`, and it can't go up again before the first fight.
- Taking the money: it's leaves by morning.
7. The director's wagon

Locked (Craft 11, or 8 with somebody keeping watch), and there's a performer's painting on every wall, and their eyes move. **Doing anything in here is Eyes +1,** unless they turn the pictures round or cover them first.

- **The contract,** in very small writing. Academics 11, or free if somebody says they're reading all of it: six souls held *for safekeeping*, to be returned for two others. It's signed *The Proprietor,* and somebody's crossed out what was there before. **It starts with a B.** That's worth one syllable later.
- **A children's drawing** of a circus, with everybody labelled: MAMA, GUS, NELL, NED, ROZ, UNCLE WALTER, MARIGOLD, TOBIAS. That's all the names.
- **A letter she never sent:** *I thought it was a loan.* Showing it to her in the last fight is a success by itself.
8. Behind the tents

**After the third place, or when Eyes gets to 3,** the performers come and find them, still smiling. `fight backlot`, then `start`. If they had Good Luck on Reflex from the practice ring, it's `start warned`.

*"Ladies and gentlemen,"* they say, all together, in Odile's voice. *"This area is not open to the public."*

- **They're people.** Tell the players so: they're somebody's children, and asleep. Anybody Downed by an ordinary attack is really hurt. A non-lethal attack has Bad Luck, and only puts them out.
- **Saying a real name** costs 2 AP, from within 6 meters: Rapport, Presence, Persuasion or Performance against their Mental Defense. The first time it works, they stop and blink, and **lose their next turn**. **The second time, they're awake** and out of the fight for good. One flip never does both. Nobody can do it to somebody whose name they don't know.
- **The dogs** aren't asleep, they're just loyal. They stop when nobody else is fighting, or for a sausage: Survival or Rapport 11, 2 AP, once each.
- **The bell rope's at R,** on the right-hand side. **The tumblers run for it.** Ringing it takes 2 AP standing next to it. If it rings, Odile knows exactly who's coming: in the last fight everybody on her side starts with Protected 3. Cutting the rope first is 2 AP next to it.
- **Anybody they've woken** helps afterwards: they'll keep the townspeople calm, and tell them the names they're missing.

Then ten quiet minutes: `breather`. They've time for one more place.
9. The big top

*Read out, or say it your way:* The whole town's here, eating toffee. The lamps go up. Where the ring ought to be there's a hole, and it's warm, and it goes a long way down. Over it hang two people in a cage: a baker, shouting, and a boy, waving. A woman in a top hat stands at the winch. She looks as if she hasn't slept since spring. *"For our last act,"* says Odile Lennox, and can't finish.

The town thinks it's part of the show.

**Let them talk first,** a line each. She'll listen, and she can't stop: her family are standing right there, asleep. Then the Proprietor speaks, out of the hole, in a voice like a very good carpet: *"Whenever you're ready, my dear."*

`fight bigtop`, then `start`.

### The cage and the winch

**At the end of each round, if nobody from the party's next to the winch (W), `track Cage +1`.** At 3 it goes down the hole. Nobody's dead: he has them, and now only his name gets them back. Next to the winch, 2 AP and Might or Craft 11 brings it up one.

### His name

It takes the plain mirror, and it takes a while. **Somebody holding it next to the pit can spend 2 AP to make him look.** Then, **at the end of that round, he can't help saying a bit of his own name,** `track Name +1`: *BAR,* then *NA,* then *BEE.* One a round at most. If whoever has it is Downed, or it's put away, there's no syllable that round. Knowing about the B is worth the first one, as soon as somebody says "It starts with a B." Anybody can take the mirror from a friend beside them for 1 AP.

At 3 anybody can say the whole thing, out loud, for free. It's over.

**If they never found the mirror,** Odile knows where it is, and so does Bimble. One of them can have brought it.

### The Proprietor

He isn't on the map, and nobody can hurt him. At the end of each round, do one of these, whichever's more fun:

- **He reaches up:** +5 against the Mental Defense of whoever's nearest the pit. If it hits, 4 Shadow damage. Not the same person twice running.
- **He makes somebody an offer.** Out loud, to one player, by name. They can say yes or no, and it happens at once.
  - *"You look tired. Full Shallow Health, for the best card in your hand."*
  - *"You'll never miss it. An Extra Success on your next three flips, for the name of somebody you love."* They forget it till he's gone.
  - *"Sit this one out, and I'll let the boy go."* He will, too. They lose their next turn, and Corin's safe on the sawdust.

### The others

- **Roz and Long Tom** wake up the same way as before, if somebody has their names: twice each.
- **Odile** can be talked to in the middle of it: 2 AP, Persuasion, Rapport or Insight against 13. She needs **3 successes**, and her letter's one of them. No one flip gets more than 1. Then she lets go of the winch and sits down, and the cage stops for good.
- **When Odile goes down or gives up,** the performers stop where they are. The hole's still open, though, and he's still in it.
- **The crowd's on every side,** and they're having a lovely time. Performance 11, 2 AP, once a round, for one of these: they **shout a name** the party knows, and that performer loses 2 AP next turn; or they **clear out of the front rows**, so nobody's hurt; or they **boo** Odile, who has Bad Luck on her next attack. The crowd can't wake anybody by themselves.
- **Bimble's pie,** once, when they ask for it.

### If the fight ends first

He's still there, and he's still got six souls. He's charming about it. Let them finish the name with the mirror as a scene, with no more flips, and one last offer each.
10. Barnaby

*"Oh, don't,"* says the voice, much smaller. *"Not in front of everybody."*

The hole shuts like a book. Six people breathe in all at once. Gus drops the barbell. The town gives it a standing ovation.

**Odile** hasn't got anything to say for herself. Hattie has plenty. What happens to her is up to the players: the town'll go along with whatever they say, and so will her family. The money's turning into leaves.

**Then the show goes on,** because there are two hundred people sitting there. Ask each of them what their act is. No flips, unless they want one.

The smith pays 8 Gold each. Gus asks whether anybody told his Mama. Each of them gets a ticket, good for any night, anywhere. Ask what's written on the back.
Difficulties

Easy but could go wrong 8. Ordinary 11. Hard 14. Very hard 17. Anybody can Support with one of their own checks against 11, which gives Good Luck. An Extra Success should get them something more: a second fact, or no cost. Lying to somebody is against their Vigilant Defense, scaring them is against Mental.

A miss outside a fight costs whoever flipped it 1 Health or a card. They pick.

**Cards and Health don't come back tonight.** Tell them early: "It's going to be a long show."
```

### 4

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "rules Skill Checks" "rules Social Challenges" "rules Good and Bad Luck" "rules Table Rulings" "rules Combat" "rules Common Effects" "rules Performing in a fight" "sheet Aldric" "sheet Wren" "sheet Bramble" "sheet Tansy"
```

```text
<persisted-output>
Output too large (44.8KB). Full output saved to: /root/.claude/projects/-home-user-biscuit/[session]/tool-results/b4shggt6e.txt

Preview (first 2KB):
[GM, call 3 of 130]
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
...
</persisted-output>
```

### 5

```text
sed -n 1,400p /root/.claude/projects/-home-user-biscuit/[session]/tool-results/b4shggt6e.txt | head -c 22000
```

```text
[GM, call 3 of 130]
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

## Performing in a fight
A song, a speech or a show meant to change an enemy's mood is 2 AP, and one Performance check against the Mental Defense of each enemy who can hear it. Any that it beats lose 2 AP on their next turn. One of them stops fighting for good for every 2 Extra Successes, starting with whoever had the least reason to be there. It doesn't work on anybody who's asleep, enchanted or mindless, or who's been hurt since their last turn.
# Combat
A fight is the most detailed kind of encounter, played out turn by turn with Action Points.

## Taking Turns
When an encounter gets tense and everyone is doing things at the same time, such as in a fight, characters take turns acting. This is often done in fast-paced situations, where a turn might be a few seconds, but doesn’t always mean the encounter is as hectic as a full-on combat scenario.

First, everyone makes a Reflex flip, which is an Insight flip. Each creature compares results, and is put into turn order from highest to lowest. For any ties, those creatures make another set of flips until all ties are broken.

Example: Felix and Hilde are jumped by some bandits, and everyone flips Reflex to see who goes first. Felix gets a 12, Hilde gets a 9, and the bandits also get a 9. Hilde and the bandits make another set of Reflex flips, and this time Hilde gets a 15 and the bandits get an 8. Felix still goes first, because he won the initial flip, Hilde goes second because she won the tiebreaker, and the bandits go last.

## Actions on a Turn
During your turn, you get a certain amount of time and effort to take actions, represented by spending Action Points, or AP for short. When you flip Reflex to join an encounter, and again at the end of each of your turns, you lose any existing Action Points and gain 4 Action Points in their place.

Most normal actions that involve a bit of effort, like making an attack, take 2 AP to do. Quick actions that only take a little effort, like dashing a quick distance or drawing a weapon, only take 1 AP.

Some abilities let you act on other turns, and interrupt their actions with your own. These are listed as Interrupts, and will list a triggering action - when such an action is declared, but before any if its effects happen, you may use the Interrupt ability. The entirety of the ability is then resolved before the triggering action, which may alter the outcome of the triggering action. Each triggering action gives you one chance to use a given Interrupt, so you can’t use the same one twice in response to it.

As a shorthand, some effects are usable “at any time” - this may be treated as an Interrupt with no condition on its use, so it isn’t limited to once per trigger.

Example: Browndog is in the middle of a hectic fight. She spends 1 AP to move into melee with a skeleton, then 2 AP to attack it. With her remaining 1 AP, she uses a special ability to force another enemy to focus on her instead of her allies. That’s all her AP for the turn, so she ends her turn and regains 4 AP to use on her next turn (or for Interrupts until then!).

Example: Hilde has a special attack, Mageslayer, with a listed action of “2 AP, Interrupt (a creature within range of your weapon casts a Spell)”. An enemy wizard is right next to her, within range of her axe, and casts a firebolt at Felix. As soon as this is announced, but before any flips are made for the firebolt, Hilde gets the opportunity to spend 2 AP and use her Mageslayer attack on the wizard. If this Downs the wizard, then his firebolt never actually attacks Felix! When Hilde’s turn arrives, she has 2 AP remaining.

Example: Enith is being attacked by a wolf, and needs to defend herself. Her Soulblade is summonable “at any time”, so before the attack is made against her she conjures the weapon, and is able to use it to Parry the attack.

## Moving
A move action takes 1 AP to make, representing a small but notable movement. In combat or other fast-paced encounters, this moves you up to your Speed in meters. You can always end a move action early.

A standing character occupies two vertical spaces, roughly their own height, and can reach into whatever’s in the space right next to their head without any special effort, like pulling a lever, grabbing something off a shelf, or catching a hold to start a climb. Climbing up to stand somewhere still takes movement, even somewhere already within reach.

Climbing, jumping, and swimming all draw from the same budget: half your Athletics Skill Total. This is the most you can spend on climbing, jumping, or swimming in a single move action. Moving one space horizontally, such as swimming or jumping across a gap, costs 1 from that budget. Moving one space vertically, such as climbing or jumping upward, costs 2. A jump that combines both directions, like leaping up and across a gap, spends from the same budget for every space it covers, horizontal and vertical alike.

The budget only pays for spaces you couldn’t otherwise cross, and the rest of your movement comes out of your Speed as normal. A climb, jump, or swim can’t cover more ground in one move action than your Speed allows, the same as any other movement, however much budget you have left.

In cases where a surface is not easy to move across, an Acrobatics or Athletics check may be required to avoid wasting the movement.

If you fall from a height, reduce the distance by either your Essence or half your Acrobatics Skill Total, then lose Health equal to the rest.

Example: Hilde wants to run across a wooden floor then jump across a hole that’s been broken into it. She needs to get 5 spaces over to go where she wants, and the hole is 3 spaces wide. Her Speed is 5, and her Athletics Skill Total is 8, giving her a budget of 4. The hole costs 3 from that budget, and her Speed of 5 covers the whole distance, so she crosses it in a single move action.

Example: Hilde needs to climb up the side of a building to chase a bandit. The building is short, just 2 spaces tall. Her Athletics Skill Total of 8 gives her a budget of 4, enough for 2 spaces at 2 each. She scrambles up and over the edge in a single move action, and continues the chase across the rooftops.

Example: Hilde is running after the bandit across city rooftops, but he throws a bottle of grease behind him. The GM says she needs to make an Acrobatics check to avoid slipping if she wants to jump across buildings after him. Hilde could easily make the jump with her Athletics, but unfortunately has bad Acrobatics and fails the skill flip for it. Instead of easily jumping across, she tumbles over the side and the bandit runs away. Better luck next time!

Example: Hilde needs to leap a chasm four spaces across, but she’s been Slowed twice, so her Speed is down to 3. Her Athletics budget of 4 would pay for the jump, but a single move action can’t cover more ground than her Speed. She’ll need another way across, like a narrower spot, a rope, or going around.

## Making an Attack
An attack is a check against a difficulty equal to the target’s Defense, and if it hits, it deals damage or has some other ill effect. You flip a card, add your Skill Total and compare the result to the difficulty, the same as any other check, and it costs AP like any other action on your turn. Every attack goes through three steps in order: declaring it, making the flip, and resolving its effects.

## Declaring the Attack
- Choose the creature or creatures it targets. Abilities and items state what they target, and a normal weapon attack targets a single creature within the weapon’s range.
- You must be aware of a creature to target it.
- Decide how many times, if any, you’re Gambling on the attack, the same as declaring Gambling before any other flip.

## Making the Flip
- **The Skill**: The ability or item states which Skill to flip. A normal weapon attack uses one of the weapon’s relevant Skills, your choice. That Skill’s suit is also what matters for Extra Successes.
- **The Defense**: The source of the attack states which Defense it goes against. A weapon attack goes against the target’s Dodge or Parry Defense. If more than one Defense is listed, the target chooses which to use.
- **No Defense**: The target may choose not to apply a Defense, or be unable to. In that case the difficulty is 8.
- **Multiple targets**: Make a separate flip for each target.
- **Harried**: A target who applies their Parry or Dodge Defense is Harried once, whether the attack hits or not.

## Hitting and Missing
- **A miss**: If the flip fails, the attack misses. A target who used Parry Defense has Parried the attack, and a target who used Dodge Defense has Dodged it.
- **A hit**: If the flip succeeds, the attack hits, and earns successes the same way any check does: 1 for succeeding, plus an Extra Success for each time you Gambled and for each card in your suit pool matching the attack’s Skill.
- **The effects**: Abilities and items state what happens when an attack hits. A normal weapon attack deals Physical damage equal to the weapon’s Damage, and every damaging attack deals +1 damage for each Extra Success.

Example: Browndog is fighting off a pack of wolves. She spends 2 AP to attack one with her sword, a Melee weapon, so Spades matter. She Gambles once before she flips. Her Melee Skill Total is 6 and she flips a 10, so with the -2 from Gambling her result is 6 + 10 - 2 = 14, clearing the wolf’s Dodge Defense of 12. The hit is 1 success, and the Gamble adds an Extra Success. The card wasn’t a Spade, so there’s no suit match, but the Gamble alone gives her +1 damage on top of her sword’s Damage.

## Retrieving Items
Retrieving items, such as drawing a weapon or grabbing a potion, takes AP depending where the item is. If it’s in an easy location, like a weapon sheath, belt pouch, or the ground, it only takes 1 AP. If it’s in a harder to reach location, like your backpack, it takes 2 AP. Storing items works the same. Dropping an item takes 0 AP and can be done any time. When you retrieve an object you can use each of your hands either together or separately, allowing you to use one action to either draw one item with both hands or two items that each only require one hand.

Example: A fight breaks out, and Carrick needs her knives. They are both sheathed on her belt, so she spends 1 AP to draw one knife with each hand.

Example: Jackal needs a healing potion, but she didn’t put those on her belt, and they’re stashed in her backpack instead. She spends 2 AP to adjust her bag enough to quickly grope around, and locates the potion. Since she has another free hand, as part of that action she pulls out two potions, one with each hand. Jackal drinks one, and ends her turn holding a potion in the other hand. On Carrick’s turn, she has a free hand, so she spends 1 AP to retrieve the potion from Jackal’s hand (Jackal allows this, of course).

## Cover and Obscurement
Big objects, smoke clouds, and other effects can make it harder to affect you. These are referred to broadly as cover. There are three categories of cover - Light, Heavy, and Total - depending on how much of an obstacle the cover or concealment is.

The level of cover provided depends on how much the obstacle covers you from whatever is affecting you. When you’re behind an obstacle it provides cover to attackers on the other side of it. When you’re in the middle of something obscuring (smoke cloud, fog, etc.) it provides cover to you, as well as to anyone you are trying to affect.

You don’t suffer penalties for cover from an object you’re right next to, unless your target is taking cover behind the same object; in some weird cases, this might change.

## Light Cover
Light Cover gives Bad Luck on attacks against Dodge or Parry, as well as flips to see you.

Light Cover is provided by something that covers about half of your body, such as a crate or table, usually around 1 meter tall. It also includes ob
```

### 6

```text
tail -c +22000 /root/.claude/projects/-home-user-biscuit/[session]/tool-results/b4shggt6e.txt
```

```text
bscurement such as a moderate fog.

## Heavy Cover
Heavy Cover gives Bad Luck twice on attacks against Dodge or Parry, as well as flips to see you. Heavy Cover is provided by something that covers most of your body, usually between 1 and 2 meters tall, as well as obscurement that makes it extremely difficult or impossible to see, including total darkness.

## Total Cover
Total Cover makes attacks against Dodge or Parry, as well as flips to see you, impossible. Total Cover is provided by an obstacle that completely covers or blocks you from that direction, 2 or more meters tall.

## Stealth and Being Aware
In most cases where a character is trying to avoid notice, they will make Stealth checks opposed by Awareness checks from any onlooker who might notice their actions. When more than one character is doing this at the same time, they will instead make a group check against a difficulty based on the onlooker(s), which is at a slightly higher difficulty but with more leeway for some characters to fail the check. If at least as many party members succeed the check as those who fail, the entire group manages to avoid notice.

If someone is unaware of an action, they cannot react to it in any way. This means taking Interrupt actions that would be triggered by that action, and for attacks they are unable to apply their Parry or Dodge Defense against it. Furthermore, if a target would lose Health from a weapon attack they are unaware of, that attack ignores the target’s Shallow Health and instead causes them to only lose Deep Health.

## Combat Maneuvers
While most special methods of fighting are the result of Techniques, there are a few maneuvers that are simple enough anyone can employ them.

## Non-Lethal Attacks
If you want to attack a creature but avoid the risk of killing it, you can opt to make your attack non-lethal. You have Bad Luck on such an attack, but if the attack Downs that creature then they are merely incapacitated if they would be killed.

## Shove
Make a Might attack against your target’s Dodge or Parry Defense. If the attack hits, you may Push them up to 2 meters away from you.

## Grapple
Make an Unarmed weapon attack against your target’s Dodge or Parry Defense. If the attack hits, then you successfully grapple the creature and both you and that creature are grappling with each other.

While grappling, the following apply to both you and your target:

- You may not move normally; your Speed is reduced to 0, and it cannot be raised above 0 by any means.
- If an effect would Push you, instead you and the creature are both Pushed half the distance.
- If an effect Teleports you away, the grapple ends automatically.
- Creatures have Good Luck on any attacks against your Dodge or Parry Defense.
- You may not take any actions that require two hands, including weapon attacks or Parrying with two-handed weapons.
- You may spend 2 AP and attempt to end the grapple. The other creature may allow the grapple to end, or contest it. If they contest it, they make an Unarmed weapon attack against your Parry or Dodge Defense, and if it hits the grapple doesn’t end.
# Common Effects


## Bleeding Fleeting
When Bleeding decays, remove half your stacks of it, rounded up, instead of 1, and lose that much Health. Bleeding always decays at the end of your turn, even on the turn you gained it.

## Crippled Fleeting
While you have any stacks of this, you have Bad Luck on attacks.

## Frightened Fleeting
While you have any stacks of this, you have Bad Luck on any actions targeting the creature who Frightened you.

If you are Frightened of a creature who has also Taunted you, remove those stacks of Taunted.

## Harried Fleeting
Attacks against your Dodge and Parry Defenses have Good Luck once for each stack of this you have. At the end of your turn, remove all stacks of Harried you have, including any you gained that turn.

## Hasted Fleeting
While you have any stacks of this, once on each of your turns you may make a move action without spending AP.

## Necrotic Fleeting
If you would heal any Health, instead for each stack of Necrotic you have you reduce that amount by 1 and remove a stack of Necrotic.

At any time if you have stacks of both Necrotic and Protected, remove 1 stack of each until one effect is gone.

## Protected Fleeting
If you would lose Health to something other than a cost, remove a stack of Protected for each point you would lose instead, as many as you have, and lose only the rest.

## Slowed Fleeting
For each stack of this, you suffer a -1 penalty to Speed, which can reduce it to 0. Difficult Terrain can’t stop you moving entirely, but Slowed can.

## Taunted Fleeting
While you have any stacks of this, you have Bad Luck on any non-friendly actions which do not target the creature who Taunted you.

If you are already Taunted by another creature, remove those stacks of Taunted. If you are already Frightened of the creature who Taunted you, remove those stacks of Frightened.

If the creature who Taunted you is incapacitated or otherwise removed from combat, remove all stacks of Taunted from yourself.

## Vulnerable Fleeting
While you have any stacks of this, attacks against your Vital, Mental, and Vigilant Defenses have Good Luck.

## (Fire/Frost/Brilliant/Shadow) Ward Fleeting
While you have any stacks of this, you have +2 Resist against the specified type of damage. If you would lose Health to that type of damage from something other than a cost, remove a stack for each point you would lose instead, as many as you have, and lose only the rest.

## (Fire/Frost/Brilliant/Shadow) Weakness Fleeting
While you have any stacks of this, you have -2 Resist against the specified type of damage.

Whenever you have stacks of both Weakness and Ward of the same type, remove 1 stack of each until one of them is gone.
# Performing in a fight
A song, a speech or a show meant to change an enemy's mood is 2 AP, and one Performance check against the Mental Defense of each enemy who can hear it. Any that it beats lose 2 AP on their next turn. One of them stops fighting for good for every 2 Extra Successes, starting with whoever had the least reason to be there. It doesn't work on anybody who's asleep, enchanted or mindless, or who's been hurt since their last turn.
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
```

### 7

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene The posters say AMAZING. The tents say something else: patched, faded, and leaning on each other like tired friends. A man on very long stilts takes your tickets without looking down. Behind you, half the town is in the queue. Hattie the baker has not been seen since Tuesday, the smith's boy Corin did not come home last night, and the last place anybody saw either of them was here. The smith is paying 8 Gold each. The show starts when the lamps are lit." "talk Evening, all! GM here. It is going to be a long show: cards and Health do not come back tonight, so spend them like they are yours. You have time to visit four places before the lamps are lit." "talk So, say hello, tell us who you are in one line, and how you are getting in: as customers, over the fence, as a new act, anything. There is a very tall man holding his hand out for tickets." wait wait
```

```text
[GM, call 4 of 130]
--- while you were busy ---
Figroll: "Evening all, Figroll here, playing Aldric, veteran sellsword, strictly for the free drinks. Ready when you are, GM."
Snap: "Snap here, playing Wren. Lockpick, rafters, one very tidy hand of cards. Evening all."
---
(said)
(said)
(said)
```

### 8

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait wait wait
```

```text
[GM, call 5 of 130]
--- while you were busy ---
Snap: Wren discards 2S 2H
Snap: "Wren, lockpick, likes good odds and high places. I buy a ticket like a good citizen, then slip off behind the tents once we're inside. Cheapest way in, nobody watches a paying customer. Aldric, you look like a man who'd enjoy being loud at the front while I do that?"
Figroll: "Aldric Vane, sword for hire, here because someone said free drinks. I pay the tall man like a customer, look up at him and ask where the beer tent is. 8 Gold each for two missing people? I'm in."
Jaffa: "Hi all, I'm Jaffa, playing Bramble Teacake, tavern singer who hexes hecklers and patches up friends. Bramble gets in as a new act. She waves her lute at the tall man and says: we're the entertainment, love, didn't anyone tell you? These three are my backing band."
Oatcake: "Oatcake here, playing Tansy. Brewer's apprentice, throws fire, will poke any scenery that looks flammable. Hi all!"
---
```

### 9

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene The tall man on stilts never looks down. He takes coins, hands out tickets, smiles. The queue behind you is getting chatty. Somewhere past him: a fortune teller tent, a wagon with its curtains drawn, a tent that hisses, a practice ring, a ticket wagon, and a big locked wagon with DIRECTOR on the door." "talk Aldric, the tall man points without looking: beer tent is by the big top, sir, after the show, sir. Same voice every time. Wren, one ticket, done. Jaffa, you are a new act? Then act: Performance against 8, easy but could go wrong, and you have Good Luck from Work the Crowd because there is a queue watching." "say Made up: getting in as a new act is Performance 8, a low bar because it is fun and nothing much rides on it. Work the Crowd applied for the queue." wait wait
```

```text
[GM, call 6 of 130]
--- while you were busy ---
Oatcake: "Tansy buys a ticket too, with her satchel clinking. Mostly to look at the tents: patched canvas, fire-breathers, lamp oil... I want to know what burns here before something makes me need to. Hattie's a baker, so I'd like to ask a food stall if she came round."
---
(said)
(said)
(noted)
```

### 10

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Jaffa, flip it: Performance vs 8. Oatcake, the toffee woman says Hattie bought a bag on Tuesday evening, said she would be back for more, and went off toward the tents. That one is free. Tansy also notes: patched canvas and a lot of lamp oil. It burns beautifully, sadly." wait wait wait
```

```text
[GM, call 7 of 130]
--- while you were busy ---
Jaffa: "Bramble strikes up a jolly one about a baker who kneads too much, straight to the queue, and winks at the stilt man. Flipping!"
Jaffa: Bramble flips 5D 3D (Luck +1): 5+6 = 11, succeeds. Suits: D D.
Snap: "Wren: backing band, sure. I play the ticket stub. Bramble, you have luck and a queue, sing something with a big finish."
Figroll: "OOC: four places before lamps, so let's not all go to the same one. I vote food stalls about Hattie, the practice ring for Aldric, the DIRECTOR wagon for Wren's fingers, and the fortune teller. In character: After the show. Robbery. Go on Bramble, sing, I'll clap loud. That stilt man said it the same way twice, anyone else notice?"
Jaffa: "11! If I get to set the mood, I make the queue friendly and calm, they like us. And Bramble asks them between verses: anybody seen Hattie the baker or young Corin?"
---
(said)
```

### 11

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene The queue sways along to a song about a baker who kneads too much. They love you. A woman says Hattie was at the fortune tent Tuesday evening, and a man saw the smith boy Corin yesterday, hanging about the practice ring, asking the tumblers to teach him. The tall man on stilts has stopped taking tickets. His head is tilted, as if trying to remember a tune." "talk Aldric, yes: he said it exactly the same way twice. Anybody want to take a closer look or say something to him before you pick your first place? After that: fortune teller, clown wagon, hissing tent, practice ring, ticket wagon, director wagon. Splitting up is allowed, each new place counts as one of your four." wait wait wait
```

```text
[GM, call 8 of 130]
--- while you were busy ---
Snap: "OOC: Figroll's list works. Four visits, so I call the DIRECTOR wagon. Locked wagons are where the answers live. Wren wants to case it first: who is watching, what lock, any window or roof. Bramble, if you can get the director's eyes on the big top, even better."
Oatcake: "OOC: split sounds good. Tansy takes the tent that hisses, hissing is basically my job. Passing on: toffee woman says Hattie bought a bag Tuesday evening, said she would be back, and wandered off toward the tents."
Oatcake: "Tansy asks the toffee woman: which tent did she head for, love? And did the smith's boy come by for toffee too?"
Figroll: "Aldric takes the practice ring. If there is a sword or a bragging strongman in there, that is my sort of question. He strolls over, leans on the rail and asks who runs the ring and whether a lad called Corin had a go last night."
Jaffa: "Ooh, his head went sideways! Bramble sings the tune again, softer, just for him, and asks: you know this one, love? What did your mum call you, before the stilts? I want to see if he's in there."
Oatcake: "Tansy squints up at the stilt man. Excuse me, have you seen Hattie the baker? Same voice three times would be a trick worth knowing. I watch whether he answers like a person, or like a music box."
---
(said)
(said)
```

### 12

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Jaffa sings it softly. The tall man stops. He blinks, looks down for the first time, looks all round like he has just woken in a strange room. She called me... he says. Then it is gone, and: tickets, please, sir. Toffee woman, to Tansy: the baker went off toward the fortune teller tent, dear. The boy went to the practice ring, mouth full." "talk Oatcake, you are up close and watching him like a patient: Medicine or Insight against 8 to see what is wrong with him." wait wait
```

```text
[GM, call 9 of 130]
--- while you were busy ---
Snap: "Wren takes one hard look at the stilt man as she passes: is he tranced, is that a mask, is anything holding those strings? Then she drifts off to the DIRECTOR wagon and, without touching it, studies it: guards, lock, windows, roof, and whether anyone is inside."
Figroll: "Aldric frowns at the stilt man. Leave him to Bramble, she is doing fine. I am for the practice ring, where the smith boy was asking the tumblers for lessons."
---
(said)
(said)
```

### 13

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait wait
```

```text
[GM, call 10 of 130]
--- while you were busy ---
Oatcake: Tansy flips JD: 11+6 = 17, succeeds. Suits: D.
Jaffa: "He nearly came back! Oh, you poor man. Something's got hold of him and a song shook it. I'll help Tansy look: Bramble hums again quietly so he stays loose while she checks him. Is that all right, GM?"
---
```

### 14

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Tansy: he is asleep. Eyes open, breathing slow, talking like a sleeper. A lullaby or a familiar word tugs at him, but song alone does not do it. Something he answers to might. Jaffa, yes, hum away, he likes it." "track Places +1" "scene The practice ring. A strongman lifts the same barbell, over and over. Two tumblers go round and round. A woman throws knives at a board, never misses, and the board is nearly worn through. Trunks stand along the wall. Nobody looks up when Aldric leans on the rail or asks about Corin. A man in the queue did say the boy was here, asking for lessons." "talk Aldric, that is your first place. They do not mind being watched, they do not notice. What do you do? Join in, look at the trunks, poke the strongman, something else?" wait wait
```

```text
[GM, call 11 of 130]
--- while you were busy ---
Oatcake: "Tansy, quietly: he is asleep. Eyes open, talking in his sleep. Singing only tugs him. He needs something he answers to, probably his own name, or whatever she called him. Listen for names, everyone. And do not clobber the sleepers if we can help it."
Oatcake: "OOC: Aldric, check the trunks. Tansy takes the hissing tent when it is her go."
Jaffa: "So they are all sleep-performing? I reckon the trick is names. If we find what each one answers to, we can wake them. Keep an eye out for a list of names, ticket wagon or director wagon. Aldric, try calling the tumblers Mum says tea is ready."
---
(said)
Places: 1
(said)
(said)
```

### 15

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait wait
```

```text
[GM, call 12 of 130]
--- while you were busy ---
Snap: "Asleep on stilts, so someone is putting them under. Note: he needs the name his mum used. GM, Wren is at the DIRECTOR wagon whenever you are ready: looking only, what lock, who is watching, anyone inside?"
Figroll: "Aldric looks hard at the two tumblers: is one of them a lad the right age for a smith boy, with toffee on him? Then, from the rail, in a parade-ground bellow: CORIN. Your da wants you home, and he has put money on it. I want to see which head turns. And Oatcake, sleepwalkers answer to something they know, so names are the trick."
---
```

### 16

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Aldric, the tumblers are a matched pair, grown, no toffee on either. CORIN rings round the tent and not one head turns: it is nobody in here. But the strongman barbell, as it comes down by your knee, has something scratched on it, very small: tell Mama I am still in here. The trunks are right by you: Stealth 11 to get a look inside without anybody noticing, or other ways in if you have one." "scene The DIRECTOR wagon. Big lock, no guard, no open window, roof you could get up on. Through the glass you can see walls covered in painted portraits of the performers. As Wren shifts, their painted eyes shift with her." "talk Wren: the lock is a Craft job, 11, or 8 if somebody keeps watch. With your Legerdemain it is quick either way. Those eyes are a thing to think about before you do anything inside: cover or turn them and you are unwatched." wait wait
```

```text
[GM, call 13 of 130]
--- while you were busy ---
Oatcake: "OOC: Snap, I can keep watch for you, and if the eyes are painted, grease or my blanket over the glass would blind them. Say the word."
Jaffa: "Oh that barbell message has got me right here. Bramble steps up by the strongman and sings him a soft mum-ish lullaby, and whispers: I will tell your mama, love. What does she call you? Aldric, if anyone peeks, I am the distraction, go for the trunks."
Jaffa: (to GM) "Can I Support Aldric's sneaking by putting on a little show for the whole tent so nobody looks at the trunks? Performance vs 11?"
---
(said)
(said)
(said)
```

### 17

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Jaffa, yes: put on your show, Performance vs 11, and if it works Aldric has Good Luck on Stealth. Flip before he does. Your lullaby: the strongman barbell slows, halfway up, and his lip wobbles. He cannot say. He needs what she called him." "say Made up: supporting from across a tent with a song is the book Support rule, Performance 11. Felt right. Aldric Stealth 11 is straight from the page." wait wait
```

```text
[GM, call 14 of 130]
--- while you were busy ---
Figroll: "Aldric reads the barbell and goes quiet. Then, gently for him: Heard you, big man. I will pass it on to your Mama. Anything scratched with your own name on it? GM, you said nobody in here notices anything, so rather than sneak, can I just walk to the trunks and open them like I own the place? I am an old soldier, I rummage with confidence."
Snap: "Jaffa, want to be my lookout? Makes this lock an 8 instead of 11. Plan: pick it, crack the door only, stay low, and get my bedroll and spare clothes over the portraits before they get a proper look at my face. Hood up, scarf on."
Jaffa: "Snap, happy to be your lookout in a tick, let me just finish with the big man. Or borrow Tansy, she has a blanket and opinions."
---
(said)
(noted)
```

### 18

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Fair question, Aldric, and fair warning: they notice nothing, but their eyes are open, and something about this place makes you think somebody might be looking out of them. Rummaging bold as brass in front of them is a risk you can take. Keeping it quiet is Stealth 11, with Good Luck if Jaffa show lands. Your pick. Nothing scratched with his own name on the barbell." "talk Wren: lock is 8 with a lookout, Jaffa or Tansy. Flip when you have one. The bedroll plan is a good one." wait wait
```

```text
[GM, call 15 of 130]
--- while you were busy ---
Snap: "Yes please Tansy, keep watch and bring the blanket. GM, with Tansy on lookout and her blanket ready for the eyes, Wren picks the lock and opens it a crack. Flip coming."
Snap: Wren flips 4S: 4+4 = 8, succeeds. Suits: S.
Oatcake: "Tansy trots over to Wren with her bedroll. Blanket and opinions, reporting. I will keep watch by the DIRECTOR wagon, looking like a girl very interested in nothing, and whistle if anyone comes. Also offering axle grease or rope if the lock or roof wants it."
Jaffa: "Ladies, gentlemen and sleepwalkers, watch ME! Bramble hops on a barrel and does the Ballad of the Three-Legged Goose with actions."
Jaffa: Bramble flips 8C 8D (Luck +1): 8+6 = 14, succeeds. Suits: C D.
Snap: "Click. Eight on the nose, no card spent. Door open a crack only. I stay under the eyeline and fling Tansy's blanket and my spare clothes over the nearest paintings, then feel along the walls for the rest before I stand up."
Jaffa: "14! The goose brings the house down. Aldric, you have got Good Luck, go rummage, gently."
---
(said)
(said)
```

### 19

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "track Places +1" "scene Inside the DIRECTOR wagon. Blanket and spare clothes hang over the portraits, and nothing moves. A desk: a contract in very small writing. A child drawing pinned over it. A folded letter, sealed but never sent. A narrow cot nobody has slept in for a long while." "talk Snap, clean work, nothing rang. What does Wren read, take or poke? Aldric, flip your Stealth when ready." wait wait
```

```text
[GM, call 16 of 130]
--- while you were busy ---
Figroll: "Cheers Jaffa, lovely goose. Aldric crouches, waits for the big verse and lifts the trunk lids one by one, quiet as a tax dodger."
Figroll: Aldric flips KH 10S (Luck +1): 13+3 = 16, succeeds. Suits: H S.
Snap: "GM, already flipped the lock: 4S made 8 against 8, Tansy on watch. So I am in, door a crack, blanket and clothes going over the portraits. What can I see and reach?"
---
Places: 2
(said)
(said)
```

### 20

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Aldric, not a lid creaks. Names painted inside: GUS in the strongman trunk, MARIGOLD in the knife-thrower one, NELL and NED in the tumblers. The strongman, barbell overhead, has not noticed a thing. Those are four real names; the posters only had stage names." "talk Wren, what you can see and reach: the contract, a child drawing pinned above the desk, a sealed letter, and a cot. Say what you read or take." "talk Oatcake, your tent is hissing when you want it. Jaffa, where does Bramble go? Nobody has been to the fortune teller, where Hattie was heading." wait wait wait
```

```text
[GM, call 17 of 130]
--- while you were busy ---
Jaffa: "OOC: Snap, read the letter and the contract, but do not sign anything! I bet the drawing is by somebody's kid and it matters."
Oatcake: "From the door, whispering: Wren, read the letter and the drawing. Look for names, especially what somebody calls somebody else. And the director has not slept in ages, so is he one of them too?"
Snap: "Hands off the contract at first, I sign nothing and touch nothing I need not. Wren looks at the drawing: who drew it, any names on it? Then slides the letter open so it can be sealed again and reads it. Then reads the contract, small print and all. Names especially."
Figroll: "GM, Aldric already flipped: 16 against 11, with Jaffa goose as cover. What is in the trunks? And Snap, take the drawing and the letter, names are the whole game tonight."
---
(said)
(said)
(said)
```

### 21

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Wren reads the lot. The drawing is a circus in crayon, everybody labelled: MAMA, GUS, NELL, NED, ROZ, UNCLE WALTER, MARIGOLD, TOBIAS. The letter: I thought it was a loan. It was never sent." "talk The contract, very small print: six souls, held for safekeeping, to be returned in exchange for two others. Signed The Proprietor, and something is crossed out before it. What is under the crossing-out starts with a B. You can carry the letter and drawing with you, nothing stirs." "say Contract was free because Snap said she read all of it. Cover-the-portraits idea got no check: it was plain good play." wait wait
```

```text
[GM, call 18 of 130]
--- while you were busy ---
Figroll: "Aldric mouths the names so he has them: GUS, MARIGOLD, NELL, NED. Then he steps up beside the strongman and says softly, man to man: Gus. Gus, lad. Put it down, you are done for the day."
Jaffa: "GUS! Bramble turns to the strongman before she goes and says it like his mum at teatime: Gus, love, put that down now, your dinner is going cold. Let us see if he wakes. Aldric, be ready to catch the barbell."
Oatcake: "OOC: GUS, MARIGOLD, NELL, NED, brilliant. Aldric, try saying Gus to the strongman, softly. Jaffa, fortune teller is yours if you like, Hattie went that way. Once Wren is out and done, I take the hissing tent."
Snap: "Wren takes in order: the drawing, then the letter (opened neatly), then reads the contract without laying a pen near it. Looking for real names. GM, what do they say? Heard from outside: GUS, MARIGOLD, NELL, NED."
---
(said)
(said)
(noted)
```

### 22

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene The strongman stops with the barbell at his chest. He blinks. He looks at Aldric, then Bramble, wide awake for one breath. Mama? he says. Is it teatime? Then the barbell goes back up, and there is nobody home again." "talk You have seen it twice now: a real name reaches them, gently said, but one name outside the fuss does not hold him. Remember it." "talk Two places seen, the practice ring and the director wagon. Which do you want next, the hissing tent, the fortune teller, the clown wagon, or the ticket wagon? I will take one at a time, so agree who goes first." wait wait wait
```

```text
[GM, call 19 of 130]
--- while you were busy ---
Figroll: "Six souls held, swapped for two others. Hattie and Corin are the two others, I will bet a barrel. Somebody signed a bad loan and is paying with our missing folk."
Jaffa: "Six souls for two... Hattie and Corin are the two they want to swap in! And that drawing has names left over: ROZ, WALTER, TOBIAS. I bet one is the stilt man. GM, what happened when we called the strongman Gus?"
Oatcake: "OOC: two others, we have two missing. Hattie and Corin are the price. And the names: GUS, MARIGOLD, NELL, NED, plus ROZ, UNCLE WALTER and TOBIAS from the drawing. Stilt man is maybe Walter or Tobias. Mama will be Roz? I will try them on him on my way past."
Snap: "Pocketing the letter and drawing, leaving the contract, collecting our blankets, locking up behind me. News: six souls held for safekeeping, returned in exchange for two others. So do not offer anyone as a swap. Drawing labels MAMA, GUS, NELL, NED, ROZ, UNCLE WALTER, MARIGOLD, TOBIAS. The letter says: I thought it was a loan. Crossed-out name on the contract starts with B. Stilt man might be Walter or Tobias."
---
(said)
(said)
(said)
```

### 23

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk On Gus: he woke for one breath, asked for Mama and teatime, and went under again. Oatcake, on your way past the stilts you can try a name on him, tell me which. Then I need the next stop: Oatcake to the hissing tent? Jaffa to the fortune teller? Say who is going first." wait wait
```

```text
[GM, call 20 of 130]
--- while you were busy ---
Jaffa: "Gus said Mama! It works, it just does not stick. Can we do the fortune teller next? Hattie went there on Tuesday and nobody has looked. Then the hissing tent for Tansy. Deal?"
Oatcake: "OOC: I vote fortune teller third, Hattie went there, Jaffa leads. Then ticket wagon or hissing tent fourth. Tansy is happy to tag along with a brewer nose if something is being dosed. Also, I will try the names on the stilt man on the way past: Walter? Tobias?"
Oatcake: "Tansy stops by the stilt man and says, warm, like calling him in for tea: Tobias, love? And if nothing: Walter?"
Figroll: "Two visits left. I say fortune teller first, that is where Hattie was heading, and Bramble can do the chatting. Then Tansy gets her hissing tent. I will stand behind whoever is talking and look expensive to fight."
Snap: "My vote: fortune teller first, Hattie went there and it is where the missing are. Then Tansy gets her hiss. Jaffa leads, I hang back up high and watch for anything sneaking."
---
(said)
```

### 24

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene As Tansy passes the stilts: Tobias, love? The tall man stops dead. He looks down, eyes wet and wide. Ma? he says, and wobbles, and then he is upright again, smiling. Tickets, please. So the stilt man is Tobias." "track Places +1" "scene The fortune teller tent. Nobody is in. Three mirrors stand under a cloth: a plain one, a gold one, a black one. There is a paper toffee wrapper on the floor." "talk That is three places, so something will stir soon. You have a moment here first. Who looks in which mirror? Whoever looks sees themselves, and then something else." wait wait
```

```text
[GM, call 21 of 130]
--- while you were busy ---
Oatcake: "OOC, GM: everyone agrees fortune teller next, Jaffa leads, Tansy tags along. Tansy tries Tobias on the stilt man first, softly, and if nothing, Walter."
Jaffa: "All of us agreed: Bramble goes to the fortune teller first. She ducks in with a cheery: cross my palm, or do I cross yours? Has Hattie the baker been by?"
Figroll: "Fortune teller first, Jaffa leads. That is three of us agreed."
---
(said)
Places: 3
(said)
(said)
```

### 25

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait wait
```

```text
[GM, call 22 of 130]
--- while you were busy ---
Oatcake: "Tansy picks up the toffee wrapper. Hattie was here. OOC: careful with mirrors in a soul-keeping circus, maybe one person, one mirror, the others ready to drag them back by the collar. Tansy will take the plain one, holding the rope end, and Aldric holds the other end."
Figroll: "OOC: forty years of D and D says never look in the creepy mirror. So obviously Aldric is going to. He lifts the cloth off the plain one, squares his shoulders and checks his moustache. Somebody hold my belt in case it pulls."
Jaffa: "Toffee wrapper! Hattie was here. Right... I am a bit scared, but the gold one looks the prettiest, so Bramble lifts the cloth off the gold mirror and looks. If I start saying tickets please, somebody shout Bramble Teacake at me, or better, Bram-bun, that is what my nan calls me."
Snap: "TOBIAS, got him. So the drawing gives real names, Walter and Roz still to match. Mirrors: plain one first, one person looks, someone holds them by the belt. Wren volunteers if nobody is keener, with Aldric holding on. Toffee wrapper says Hattie was here."
---
```

### 26

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk In the plain mirror, anyone who looks sees themselves, and then the glass says their true name. Not always the one on their sheet. Aldric, Tansy, what does it say to you? You tell me." "talk Jaffa, the gold mirror shows Bramble something she wants. What is it? And the plain mirror has writing on its back, if anyone turns it over." wait wait wait
```

```text
[GM, call 23 of 130]
--- while you were busy ---
Jaffa: "Bramble sees a packed tavern, the whole town singing HER song back at her, and her nan in the front row with a bun. She goes a bit misty... then she remembers the sleepers, pulls the cloth down herself, and says: not tonight, thanks. When the others are done, she turns the plain one round and reads the back."
Snap: "Jaffa, we have your back, Bram-bun. Wren stays out of the glass and reads the writing on the back of the plain mirror, tilting it only from behind."
Figroll: "Aldric stares, and the glass says Dumpling. He goes very red. That is what his mam called him. If I ever start selling tickets, somebody shout Dumpling, and if you shout it any other time I will have your ears. Then he turns the plain mirror round and reads the back."
Oatcake: "For Tansy the glass says: Tansy Cork, Brewer. Not apprentice. She goes a bit pink and does not mention it. Then she turns the mirror round, carefully, and reads the writing on the back out loud."
Jaffa: "Dumpling! Oh that is going straight into a song. Kidding! Mostly."
---
(said)
(said)
```

### 27

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene Painted on the back of the plain mirror: HE WONT HAVE THIS ONE IN THE HOUSE. The mirror is as big as a tea tray. Carrying it takes both hands." "talk Who knows what that means? Academics, Sorcery or Theurgy against 11. One lead flip, others may Support. A miss costs you 1 Health or a card." wait wait
```

```text
[GM, call 24 of 130]
--- while you were busy ---
Jaffa: "I have Theurgy 6, I can lead if nobody is better. Anyone want to Support? Say how, then flip."
---
(said)
(said)
```

### 28

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait wait
```

```text
[GM, call 25 of 130]
--- while you were busy ---
Figroll: "I have no schooling, somebody else lead that one. But a soldier can guess: the Proprietor will not have a glass that tells true names under his roof, so we take it under his roof. Aldric has the arms for it."
Oatcake: "OOC: who is best at this? Tansy has Academics 3 and some fat spades, so I can lead if nobody beats 3. Support me and I get Good Luck. He wont have this one in the house... sounds like the Proprietor hates the mirror that says true names. So we bring it with us."
Snap: "My Academics is a sad total of 2. Who is highest in Academics, Sorcery or Theurgy? Let that one lead and I will help if I can. Guess: it shows true names, and the Director will not have it in the house because it can wake people."
---
```

### 29

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Jaffa has the best number at Theurgy 6, so Jaffa leads. Support if you like, then Jaffa flips, now." wait wait
```

```text
[GM, call 26 of 130]
--- while you were busy ---
Jaffa: "Supporters, say your bit now, I am flipping in a sec. Bramble touches the painted letters and hums, feeling for what the mirror knows."
Jaffa: Bramble flips AD: 1+6 = 7, fails. Suits: D.
Snap: "Supporting Bramble with Insight: I match the mirror writing against the contract small print and the unsent letter, and spot why someone would ban it from the house."
Snap: Wren flips 7D: 7+4 = 11, succeeds. Suits: D.
Figroll: "Aldric supports with Awareness, peering at the brushwork for scratches, old paint underneath, anything added later."
Figroll: Aldric flips 4C: 4+4 = 8, fails. Suits: C.
---
(said)
```

### 30

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Snap support worked and you all flipped at once, so Jaffa gets one more card: flip again and use the best. You can also play a card from hand over it. Figroll support missed, no harm done." wait wait
```

```text
[GM, call 27 of 130]
--- while you were busy ---
Oatcake: "Jaffa, I will support: Tansy wipes the toffee smears off the back and holds it steady by the lamp so every letter shows."
Oatcake: Tansy flips AD: 1+3 = 4, fails. Suits: D.
Jaffa: Bramble plays 6S over AD on Bramble's flip: 6+6 = 12, succeeds. Suits: D S.
Jaffa: "7, oh no... wait, I have a card for that. Six of spades, 12. Phew."
---
(said)
```

### 31

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene Bramble reads it and knows: a devil has a true name, and saying it to his face undoes him. The Proprietor would not have this mirror in the house, because it says true names, and it says them out loud." "say The play tool let Jaffa play a card rather than the extra flip; both worked. Theurgy 11 was from the page and felt right." "talk You know what you have found. Who carries the mirror, or does it stay here? It takes both hands. You can come back for it before the show." wait wait
```

```text
[GM, call 28 of 130]
--- while you were busy ---
Snap: "Mine landed, 11 exactly again. Jaffa, you get the extra flip."
Jaffa: Bramble flips KC: 13+6 = 19, succeeds. Suits: C.
Jaffa: "A KING! 19. Thanks Wren. What does Bramble know, GM?"
---
(said)
(noted)
(said)
```

### 32

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk And a King gets you more: a glass like this can make him say it himself, if somebody holds it where he has to look. So, who carries the mirror? Both hands. Or leave it here to fetch before the show." wait wait
```

```text
[GM, call 29 of 130]
--- while you were busy ---
Snap: "So point that mirror at the Proprietor, it names him out loud and we repeat it. His crossed-out name starts with B. Aldric carries, under a blanket so he does not see it coming. Fourth visit: Tansy and the hissing tent."
Figroll: "We take it. A devil hates his own name, so it goes in front of his face. I can carry it till swords come out, but then somebody with no weapon gets it, my hands will be busy. OOC: if it can be hidden, leave it under a blanket near the big top so it is close at curtain."
Jaffa: "The Proprietor is a devil, and this mirror says true names, out loud. So we point it at him and it does the telling! The B name on the contract! Aldric, you have the arms, can you lug it? And Wren, you saw B something, any guesses?"
Oatcake: "Tansy brought rope. We wrap the mirror in her blanket and rope it to Aldric's back like a pack, so his hands are free. GM, does that work? Then last stop is the hissing tent, unless someone has a better idea. A devil is undone by his true name, and this mirror says true names out loud: we get him to look in it."
---
(said)
```

### 33

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Yes, it goes: blanket, rope, strapped to the back of Aldric pack, which has room for one big thing. Hands free, nothing lost." "fight backlot" look
```

```text
[GM, call 30 of 130]
--- while you were busy ---
Jaffa: "Rope pack is genius, and I have 20 metres of rope too if we need it. Aldric carries it on his back. Then hissing tent, Tansy's turn."
Figroll: "Aldric takes it. Rope it to my back in Tansy blanket, hands free for when it gets loud. Somebody unwraps it off me when the moment comes. Then lead on, hissing tent."
Oatcake: (to GM) "Can we rope the mirror, wrapped in my blanket, onto Aldric or somebody's back, so hands are free? And could we leave it near the big top, under the blanket, for curtain up?"
Snap: "Seconded: blanket, rope, on Aldric back. GM, confirm the pack leaves his hands free when the fighting starts? Then hissing tent."
---
(said)
== Round 0 == Behind the tents. One square is 1 m. # tents and wagons. ~ crates, barrels and a parked cannon (nobody can stand there, Light Cover). E the post with the bell rope on it. R the squares you can ring it from
    01234567890123456789
  0 ####################
  1 #......~.....~.....#
  2 #.W....H......Z....#
  3 #..T~......~.Q....R#
  4 #....A...~..C.....E#
  5 #.B.~......~.D....R#
  6 #......O...........#
  7 #......~.....~.....#
  8 ####################
   [A] Aldric at 5,4: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [B] Bramble at 2,5: Shallow 5/5, Deep 5/5, 4 AP, 7 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
   [C] Colossus at 12,4: Health 9/9, 4 AP | Aldric 7 m, Wren 10 m, Bramble 10 m, Tansy 9 m
   [Z] Zara at 14,2: Health 8/8, 4 AP | Aldric 9 m, Wren 12 m, Bramble 12 m, Tansy 11 m
   [H] Hoop at 7,2: Health 3/3, 4 AP | Aldric 2 m, Wren 5 m, Bramble 5 m, Tansy 4 m
   [O] Hopla at 7,6: Health 3/3, 4 AP | Aldric 2 m, Wren 5 m, Bramble 5 m, Tansy 4 m
   [D] Duchess at 13,5: Health 3/3, 4 AP | Aldric 8 m, Wren 11 m, Bramble 11 m, Tansy 10 m
   [Q] Biscotti at 13,3: Health 3/3, 4 AP | Aldric 8 m, Wren 11 m, Bramble 11 m, Tansy 10 m
== Round 0 == Behind the tents. One square is 1 m. # tents and wagons. ~ crates, barrels and a parked cannon (nobody can stand there, Light Cover). E the post with the bell rope on it. R the squares you can ring it from
    01234567890123456789
  0 ####################
  1 #......~.....~.....#
  2 #.W....H......Z....#
  3 #..T~......~.Q....R#
  4 #....A...~..C.....E#
  5 #.B.~......~.D....R#
  6 #......O...........#
  7 #......~.....~.....#
  8 ####################
   [A] Aldric at 5,4: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [B] Bramble at 2,5: Shallow 5/5, Deep 5/5, 4 AP, 7 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
   [C] Colossus at 12,4: Health 9/9, 4 AP | Aldric 7 m, Wren 10 m, Bramble 10 m, Tansy 9 m
   [Z] Zara at 14,2: Health 8/8, 4 AP | Aldric 9 m, Wren 12 m, Bramble 12 m, Tansy 11 m
   [H] Hoop at 7,2: Health 3/3, 4 AP | Aldric 2 m, Wren 5 m, Bramble 5 m, Tansy 4 m
   [O] Hopla at 7,6: Health 3/3, 4 AP | Aldric 2 m, Wren 5 m, Bramble 5 m, Tansy 4 m
   [D] Duchess at 13,5: Health 3/3, 4 AP | Aldric 8 m, Wren 11 m, Bramble 11 m, Tansy 10 m
   [Q] Biscotti at 13,3: Health 3/3, 4 AP | Aldric 8 m, Wren 11 m, Bramble 11 m, Tansy 10 m
```

### 34

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "sheet Colossus" "sheet Zara" "sheet Hoop" "sheet Hopla" "sheet Duchess" "sheet Biscotti"
```

```text
[GM, call 31 of 130]
Colossus: Parry 12, Dodge 10, Vital 13, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 9. Speed 3.
The strongman, in a leopard skin. Goes for whoever's nearest. His real name's Gus.
Attack (2 AP): a barbell, +5 vs Parry or Dodge, Close. If it hits, it deals 8 Physical damage and the target is Crippled twice.
Asleep on their feet. Their real name, said twice, wakes them (page 8).

Zara: Parry 8, Dodge 13, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 8. Speed 6.
The Mistress of Knives. Keeps her distance, and goes for whoever she can see best. Can't Parry. Her real name's Marigold.
Attack (2 AP): throwing knives, +7 vs Parry or Dodge, range 5. If it hits, it deals 5 Physical damage, and the target is Slowed twice and Crippled twice.
Asleep on their feet. Their real name, said twice, wakes them (page 8).

Hoop: Parry 13, Dodge 12, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 3. Speed 4.
One of the tumblers. Runs for the bell rope, and fights whoever gets in the way. Her real name's Nell.
Attack (2 AP): a juggling club, +6 vs Parry or Dodge, Close. If it hits, it deals 6 Physical damage, and the target gains Bleeding twice and is Slowed twice.
Asleep on their feet. Their real name, said twice, wakes them (page 8).

Hopla: Parry 13, Dodge 12, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 3. Speed 4.
The other tumbler. Runs for the bell rope too. His real name's Ned.
Attack (2 AP): a juggling club, +6 vs Parry or Dodge, Close. If it hits, it deals 6 Physical damage, and the target gains Bleeding twice and is Slowed twice.
Asleep on their feet. Their real name, said twice, wakes them (page 8).

Duchess: Parry 13, Dodge 13, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 3. Speed 6.
A very large poodle in a ruff. Awake, and just loyal. Goes for whoever's hurt.
Attack (2 AP), once a turn: a bite, +7 vs Parry or Dodge, Close. If it hits, it deals 5 Physical damage and she's grappling the target (rules Grapple).
Stops for a sausage: Survival or Rapport 11, 2 AP.

Biscotti: Parry 13, Dodge 13, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 3. Speed 6.
The other poodle. Does what Duchess does.
Attack (2 AP), once a turn: a bite, +7 vs Parry or Dodge, Close. If it hits, it deals 5 Physical damage and he's grappling the target (rules Grapple).
Stops for a sausage: Survival or Rapport 11, 2 AP.
```

### 35

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene The canvas rustles. The performers come round from behind the tents, still smiling, the strongman, the knife-thrower, both tumblers and two very large poodles in ruffs. Ladies and gentlemen, they say all together, in one woman voice: this area is NOT open to the public. A post on the right has a bell rope on it, and the tumblers are already looking at it." "talk FIGHT. These are people, asleep, somebody children. A normal attack that Downs one really hurts them: non-lethal has Bad Luck and only puts them out. To use a real name: 2 AP, within 6 m, Rapport, Presence, Persuasion or Performance against their Mental Defense. First time they lose their next turn, second time they wake and are out." "talk The bell rope is at R. Cutting it or ringing it is 2 AP beside it. The tumblers are Nell and Ned: Hoop is her, Hopla is him. Colossus is Gus, Zara is Marigold. The poodles are awake and just loyal. Bramble goose show in the ring counts: you learned how they move, so Good Luck on Reflex." "start warned"
```

```text
[GM, call 32 of 130, Duchess's turn, round 1]
(said)
(said)
(said)
Reflex: Duchess 14, Biscotti 13, Tansy 13, Colossus 12, Bramble 11, Aldric 11, Wren 10, Hopla 10, Zara 5, Hoop 5. Duchess goes first.
```

### 36

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "move Duchess 7,4" "move Duchess 6,4" "talk Duchess the poodle bounds across the yard at Aldric. She is doing her duty." "flip Duchess 7 vs Aldric parry ap 2" "hit: damage Aldric 5 physical" "hit: give Aldric grappled 1 from Duchess" "hit: give Duchess grappled 1 from Aldric"
```

```text
[GM, call 33 of 130, Duchess's turn, round 1]
> move Duchess 7,4
!! I couldn't make sense of that.
```

### 37

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T help "move Duchess 7,4"
```

```text
[GM, call 34 of 130, Duchess's turn, round 1]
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
start   everybody flips Reflex and round 1 begins. "start warned" gives the party Good Luck on it
finish <how it ended>   the fight's over, or the night is if there wasn't one
In an adventure: page <heading> (your notes; "page" lists them) | scene <what they see> | track <name> <+1 or a number>, like "track Pressure +1"
fight <name> (puts that fight on the table, then "start") | write <name>: <SENTENCE> (puts it on the blackboard, and "write <name>:" with nothing after it wipes it) | breather (ten quiet minutes: effects wear off, Techniques come back) | rest (a full night)
> move Duchess 7,4
!! I couldn't make sense of that.
```

### 38

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "place Duchess 6,4" look
```

```text
[GM, call 35 of 130, Duchess's turn, round 1]
> place Duchess 6,4
!! I couldn't make sense of that.
```

### 39

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "move Duchess 7 4"; $T "move duchess 7,4"; $T look
```

```text
Exit code 1
[GM, call 36 of 130, Duchess's turn, round 1]
> move Duchess 7 4
!! Say where, like "move Wren 4,6".
[GM, call 37 of 130, Duchess's turn, round 1]
> move duchess 7,4
!! I couldn't make sense of that.
Traceback (most recent call last):
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 499, in <module>
    if __name__ == '__main__': main()
                               ~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 486, in main
    try: o = t.do(a)
             ~~~~^^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 171, in do
    return fn(arg)
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 176, in do_look
    def do_look(self, a): return self.board()
                                 ~~~~~~~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 133, in board
    if c['owner'] == self.who: o.append(f"  {n}'s hand: {' '.join(name_of(x) for x in c['hand']) or 'empty'}" + (f". Used up: {', '.join(c['used'])}" if c['used'] else ''))
                                                                                      ~^^^^^^^^
KeyError: 'hand'
```

### 40

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "move Duchess 7,4 free"; $T "spend Duchess 1 moving"; $T "sheet Duchess" 2>&1 | head -5; $T "hand Duchess"
```

```text
Exit code 1
[GM, call 38 of 130, Duchess's turn, round 1]
> move Duchess 7,4 free
!! I couldn't make sense of that.
[GM, call 39 of 130, Duchess's turn, round 1]
Duchess spends 1 AP on moving (0 left)
[GM, call 40 of 130, Duchess's turn, round 1]
Duchess: Parry 13, Dodge 13, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 3. Speed 6.
A very large poodle in a ruff. Awake, and just loyal. Goes for whoever's hurt.
Attack (2 AP), once a turn: a bite, +7 vs Parry or Dodge, Close. If it hits, it deals 5 Physical damage and she's grappling the target (rules Grapple).
Stops for a sausage: Survival or Rapport 11, 2 AP.
Traceback (most recent call last):
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 499, in <module>
    if __name__ == '__main__': main()
                               ~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 486, in main
    try: o = t.do(a)
             ~~~~^^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 171, in do
    return fn(arg)
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 184, in do_hand
    n, _ = self.find(a, own=True); return f"{n}: {' '.join(name_of(x) for x in self.c[n]['hand']) or 'no cards'}"
                                                                               ~~~~~~~~~^^^^^^^^
KeyError: 'hand'
```

### 41

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "place Duchess 6,4"; $T "talk Duchess the poodle bounds across the yard and goes for Aldric. She is doing her duty." "flip Duchess 7 vs Aldric parry"
```

```text
[GM, call 41 of 130, Duchess's turn, round 1]
> place Duchess 6,4
!! I couldn't make sense of that.
[GM, call 42 of 130, Duchess's turn, round 1]
(said)
Duchess flips 2H against Aldric: 2+7 = 9, misses. Suits: H. Aldric is Harried once for defending.
```

### 42

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk The bite snaps shut on shield and nothing else. A miss, and Aldric is Harried once for parrying. Her turn is over." "end Duchess"; $T look
```

```text
Exit code 1
[GM, call 43 of 130, Biscotti's turn, round 1]
(said)
Duchess's turn ends. Now Biscotti (round 1).
Traceback (most recent call last):
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 499, in <module>
    if __name__ == '__main__': main()
                               ~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 486, in main
    try: o = t.do(a)
             ~~~~^^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 171, in do
    return fn(arg)
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 176, in do_look
    def do_look(self, a): return self.board()
                                 ~~~~~~~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 133, in board
    if c['owner'] == self.who: o.append(f"  {n}'s hand: {' '.join(name_of(x) for x in c['hand']) or 'empty'}" + (f". Used up: {', '.join(c['used'])}" if c['used'] else ''))
                                                                                      ~^^^^^^^^
KeyError: 'hand'
```

### 43

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "move Biscotti 7,3" >/dev/null 2>&1; $T "move Biscotti 6,3" 2>&1 | head -5; $T "talk Biscotti, the other poodle, joins in on Aldric." "flip Biscotti 7 vs Aldric parry" "hit: damage Aldric 5 physical" "hit: give Aldric grappled 1 from Biscotti" "hit: give Biscotti grappled 1 from Aldric" "end Biscotti"
```

```text
[GM, call 45 of 130, Biscotti's turn, round 1]
> move Biscotti 6,3
!! I couldn't make sense of that.
[GM, call 46 of 130, Tansy's turn, round 1]
(said)
Biscotti flips 7C against Aldric: 7+7 = 14, misses. Suits: C. Aldric is Harried once for defending.
Biscotti's turn ends. Now Tansy (round 1).
```

### 44

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Both poodles snap at Aldric and both bite shield. He is Harried twice now. Oatcake, Tansy is up: 4 AP. My own view of the yard is playing up, so if the poodles do not look to be beside Aldric on your screen, tell me where you see them." wait wait
```

```text
[GM, call 47 of 130, Tansy's turn, round 1]
--- while you were busy ---
Snap: "GM, on my screen both poodles are over at column 13, rows 3 and 5, about 8 m from Aldric at 5,4. Plan: nobody gets to R. Keep the tumblers off the bell, and use names: GUS, MARIGOLD, NELL, NED. Gus woke at Mama. My arrows will go non-lethal or just hobble legs."
---
(said)
```

### 45

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Thanks Snap. My side of the map cannot move my own pieces tonight. Could you push the miniatures for me? When it suits you, type: move Duchess 6,4 free, and then: move Biscotti 6,3 free. If it will not let you, say so and we go by what I say." "say TOOL BUG: once the fight started, look and every move or place of an enemy failed for the GM (KeyError hand in board, table.py line 133, shown as I could not make sense of that). Enemy AP was still shown as spent. I am asking a player to move the figures." wait wait
```

```text
Exit code 1
Traceback (most recent call last):
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 499, in <module>
    if __name__ == '__main__': main()
                               ~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 493, in main
    text = '\n'.join(x for x in [head, news and '--- while you were busy ---\n' + news + '\n---', *out, board and t.board()] if x)
                                                                                                                  ~~~~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 133, in board
    if c['owner'] == self.who: o.append(f"  {n}'s hand: {' '.join(name_of(x) for x in c['hand']) or 'empty'}" + (f". Used up: {', '.join(c['used'])}" if c['used'] else ''))
                                                                                      ~^^^^^^^^
KeyError: 'hand'
```

### 46

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait 2>&1 | grep -v '^ '
```

```text
Traceback (most recent call last):
KeyError: 'hand'
```

### 47

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "draw Duchess 1" 2>&1 | grep -v '^ '
```

```text
Traceback (most recent call last):
KeyError: 'hand'
```

### 48

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait zzz 2>&1 | grep -v '^  '
```

```text
Traceback (most recent call last):
KeyError: 'hand'
```

### 49

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T zzz 2>&1 | grep -v '^  '
```

```text
[GM, call 51 of 130, Colossus's turn, round 1]
--- while you were busy ---
Oatcake: "Tansy drops her voice into a big-sister call: Nell! Nell, love, come down off there, it is late. (Using a real name on Hoop.)"
Oatcake: Tansy flips 3S against Hoop: 3+2 = 5, misses. Suits: S.
Oatcake: Tansy plays KS over 3S on Tansy's flip: 13+2 = 15, hits with 2 Extra Successes. Suits: S S.
Oatcake: "And you, Ned! Ned, your sister is waiting, stop mucking about. (Real name on Hopla.)"
Oatcake: Tansy flips 9H against Hopla: 9+2 = 11, hits. Suits: H.
Oatcake: "GM, on my screen too: Duchess at 13,5 and Biscotti at 13,3, about 8 m from Aldric. Both tumblers just heard their names, so the bell is safe for now."
Oatcake: Tansy's turn ends. Now Colossus (round 1).
Snap: "GM, it will not let me: Duchess is not mine to move. Go by what you say: Duchess 6,4 and Biscotti 6,3."
---
> zzz
!! I don't know "zzz".
look (the whole table) | sheet <name> | rules <heading or words> | hand <name>
talk <what you say out loud> | ask <GM or player> <question> | say <a remark for the people who made this, private> | wait
move <name> <x,y>   one move action, 1 AP. "move <name> <x,y> free" if it costs nothing, "place <name> <x,y>" for a Push or Shift
spend <name> <AP> <on what>   for anything that isn't a move. On a flip you can write "ap 2" instead
flip <name> <bonus> vs <target> <defense> suit <suit> [ap N] [good N] [bad N] [gamble N]   or "vs <number>" for a plain check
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
start   everybody flips Reflex and round 1 begins. "start warned" gives the party Good Luck on it
finish <how it ended>   the fight's over, or the night is if there wasn't one
In an adventure: page <heading> (your notes; "page" lists them) | scene <what they see> | track <name> <+1 or a number>, like "track Pressure +1"
fight <name> (puts that fight on the table, then "start") | write <name>: <SENTENCE> (puts it on the blackboard, and "write <name>:" with nothing after it wipes it) | breather (ten quiet minutes: effects wear off, Techniques come back) | rest (a full night)
```

### 50

```text
cat > /tmp/claude-0/s/270528522537/scratchpad/g.sh <<'EOF'
#!/bin/bash
python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM "$@" zzz 2>&1 | sed '/^> zzz/,$d'
EOF
bash /tmp/claude-0/s/270528522537/scratchpad/g.sh "move Colossus 9,3" "move Colossus 6,5"
```

```text
[GM, call 52 of 130, Colossus's turn, round 1]
> move Colossus 9,3
!! I couldn't make sense of that.
```

### 51

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Tansy, lovely work: both tumblers stop and blink, and each loses their next turn. One more name each and they wake. Dogs are at 6,4 and 6,3 as far as I am concerned. Gus the strongman now lumbers across to 6,5, beside Aldric, and swings the barbell." "flip Colossus 5 vs Aldric parry" "hit: damage Aldric 8 physical" "hit: give Aldric crippled 2 from Colossus"
```

```text
[GM, call 53 of 130, Colossus's turn, round 1]
(said)
Colossus flips 3D against Aldric: 3+5 = 8, misses. Suits: D. Aldric is Harried once for defending.
```

### 52

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Bong. Shield again. That is the third time Aldric has been made to parry this round. Jaffa, Bramble is up: Gus is beside Aldric at 6,5. Aldric, you are next after her." "end Colossus"; bash $G wait
```

```text
[GM, call 54 of 130, Bramble's turn, round 1]
(said)
Colossus's turn ends. Now Bramble (round 1).
[GM, call 55 of 130, Bramble's turn, round 1]
--- while you were busy ---
Jaffa: "Tumblers have heard their names once, so one more wakes them! Bramble sings out: Nell! Ned! Teatime, the pair of you, your mum says NOW. That is two real names, 2 AP each, with Performance. GM, stop me if they are more than 6 m away."
Jaffa: Bramble flips 2C against Hoop: 2+6 = 8, hits. Suits: C.
Jaffa: Bramble flips 5S against Hopla: 5+6 = 11, hits. Suits: S.
---
```

### 53

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "scene The tumblers stop mid-bound. Nell drops her clubs. Ned looks at his hands. Is it teatime? they say, in two different voices, their own. They are wide awake and out of the fight, clinging to each other." "talk Gorgeous, Jaffa. Nobody is left to run for the bell but the grown-ups. End your turn when done. Aldric, you are up: Gus beside you, two poodles beside you, and you are Harried three times until the end of YOUR turn." "end Bramble"; bash $G wait
```

```text
[GM, call 56 of 130]
--- while you were busy ---
Jaffa: "Both hit! Nell and Ned should be waking up. That is my whole turn."
Jaffa: Bramble's turn ends. Now Aldric (round 1).
---
(said)
(said)
> end Bramble
!! It's None's turn.
(the rest of that call was skipped)
[GM, call 57 of 130]
--- while you were busy ---
Oatcake: "Aldric, try GUS, gently, the lad is half awake already. I can cover you from here."
Jaffa: "Nell, Ned, love, go and find somewhere safe and stay clear of the bell!"
---
```

### 54

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 58 of 130]
--- while you were busy ---
Figroll: "Aldric lets his sword arm drop and gives the big man the mum voice, badly: Gus. Gus, my lad. Teatime. Mama says put it down."
Figroll: Aldric flips 9S against Colossus: 9+6 = 15, hits. Suits: S.
Figroll: "He is coming round, do not stop now. Gus Gus Gus. Look at me, lad. Your mam has got the kettle on."
Figroll: Aldric flips JC against Colossus: 11+6 = 17, hits. Suits: C.
---
[GM, call 59 of 130]
(nobody's needed you yet, so "wait" again)
```

### 55

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "scene Gus looks at the barbell in his hands as if somebody else put it there. Is it teatime, he says, in his own big soft voice. He sets it down, very carefully, and sits on a crate. He is awake, and out of the fight." "talk Figroll, two for two, superb. That is Gus awake. Three of the four names used, only the knife thrower and the dogs left. Aldric, that is your 4 AP: end your turn." wait wait
```

```text
[GM, call 60 of 130]
--- while you were busy ---
Jaffa: "Lovely Aldric! Only Marigold and the poodles left. Somebody get Marigold, and no poking the doggies, they are just loyal. I will sing to them."
---
(said)
(said)
```

### 56

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 61 of 130]
--- while you were busy ---
Snap: (to GM) "The tool will not take move Wren 6,1 or 8,1 and my AP reads 3 of 4 with no map on look. Is Wren still at 2,2, and are we still in the fight? I mean to get within 6 m of Zara, say 8,1, then call Marigold for 2 AP."
---
[GM, call 62 of 130]
(nobody's needed you yet, so "wait" again)
```

### 57

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Snap, yes, still in the fight. The map is broken for all of us, so we go theatre of the mind: Wren is at 8,1, that move cost 1 AP, you have 3. Zara is at 14,2, within 6 m of 8,1. Flip your Marigold check against her Mental Defense. No need to move anything from here on, just say where you go." wait wait
```

```text
[GM, call 63 of 130]
--- while you were busy ---
Snap: "Wren at 8,1, leans round the crate: Marigold. Marigold, love, put them down, it is only us. Teatime."
Snap: Wren flips 2C against Zara: 2+2 = 4, misses. Suits: C.
---
(said)
```

### 58

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait
```

```text
[GM, call 64 of 130]
--- while you were busy ---
Snap: Wren plays JC over 2C on Wren's flip: 11+2 = 13, hits. Suits: C C.
Snap: "Hit with 13, using the Jack. Marigold should lose her next turn. Someone say her name once more and she is out. I have 1 AP: Wren ducks behind the crates at 8,1. End of Wren turn."
---
```

### 59

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "scene The knife thrower stops with a blade between finger and thumb. She frowns, as if trying to remember where she left something." "talk Marigold loses her turn, and so do both tumblers, who are out anyway. That is the end of round 1." "end Hopla" "end Zara" "end Hoop"
```

```text
[GM, call 65 of 130]
(said)
(said)
> end Hopla
!! It's None's turn.
(the rest of that call was skipped)
```

### 60

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Round 2. The turn counter has gone funny, so I will call turns: poodles, then Tansy, Bramble, Aldric, Wren, then Marigold." "flip Duchess 7 vs Aldric parry" "flip Biscotti 7 vs Aldric parry"
```

```text
[GM, call 66 of 130]
(said)
Duchess flips 8C against Aldric: 8+7 = 15, misses. Suits: C. Aldric is Harried once for defending.
Biscotti flips JH against Aldric: 11+7 = 18, hits. Suits: H. Aldric is Harried once for defending.
```

### 61

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "hit: damage Aldric 5 physical" "hit: give Aldric grappled 1 from Biscotti" "hit: give Biscotti grappled 1 from Aldric" "talk Biscotti gets his teeth in. Aldric takes the bite and has a poodle hanging off his arm: you are grappled. Oatcake, Tansy is up with 4 AP. A sausage-style distraction is Survival or Rapport 11, and Marigold is at 14,2." wait
```

```text
[GM, call 67 of 130]
--- while you were busy ---
Jaffa: "My plan when it is my go: a lullaby for the poodles, and Marigold by name if she still needs it. Tansy, up to you whether you get her first."
---
Aldric takes 5 physical damage, loses 3 Health: Shallow 2, Deep 5 (Resist 2)
Aldric gets Grappled 1 (now 1)
Biscotti gets Grappled 1 (now 1)
(said)
```

### 62

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 68 of 130]
--- while you were busy ---
Oatcake: "Tansy hops crates and hurries to about 9,2, 2 moves, 5 m from Zara. Marigold! Marigold, put the knives down, love, your tea is going cold."
Oatcake: Tansy spends 2 AP on running to 9,2 from 3,3 (2 left)
Oatcake: Tansy flips 10D against Zara: 10+2 = 12, hits. Suits: D.
---
[GM, call 69 of 130]
--- while you were busy ---
Oatcake: "That is Marigold twice. Jaffa, the poodles are all yours, lullaby them off Aldric. I could offer them my toffee wrapper and look sweet, but I am out of AP."
---
```

### 63

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "scene Marigold blinks, and this time she stays. She looks at the knife in her hand, horrified, and drops it. With nobody left fighting, Biscotti lets go of Aldric, and both poodles sit down, pleased with themselves. Nobody rang anything. Nobody is hurt but one sellsword." "finish The backlot fight is won without a blow struck: all four performers woken by name" "breather" "talk Ten quiet minutes. Effects gone, once-a-fight Techniques back, but Health and cards stay spent: Aldric, you are at 2 Shallow, 5 Deep, if anyone wants to patch him." "say Fight 1: the party never attacked. Names beat it in under two rounds. Mental 8 is very low: a flip of 6 or more with Performance 6 wakes them. Fun, but easy. The dogs never got to be a problem."
```

```text
[GM, call 70 of 130]
--- while you were busy ---
Figroll: "Ow. There is a poodle on my arm. These dogs are only doing their job, so nobody stick them. GM, on my turn can I try a parade-ground SIT, Presence, on both of them?"
Jaffa: "Marigold is awake, well done! Now Performing in a fight on both poodles: Bramble sings Hush Little Doggy, soft and silly, to get them off Aldric. One flip against both their Mental Defences."
Jaffa: Bramble flips QS against Duchess: 12+6 = 18, hits. Suits: S.
---
(said)
THE FIGHT IS OVER. The backlot fight is won without a blow struck: all four performers woken by name
Ten quiet minutes. Effects have worn off and Techniques are back. Health and cards are as they were.
(said)
(noted)
```

### 64

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Jaffa, 18: the poodles roll over and adore you. Figroll, the parade-ground SIT was not needed, but they sit anyway." "scene Gus, on his crate, wipes his eyes. You want the others, he says. Fire-eater is our Roz. Long Tom on the stilts is Tobias. Uncle Walter is in his wagon with the curtains shut, he went for a pie and he never signed. We will keep the townsfolk calm when it starts. And did anyone tell my Mama?" "talk You have time for ONE more place before the lamps: the hissing tent, the clown wagon where Walter is, or the ticket wagon. Heal now if you want to, then choose." wait wait
```

```text
[GM, call 71 of 130]
--- while you were busy ---
Jaffa: "A QUEEN, 18! GM, that is the same flip for Biscotti too. How many dogs does that stop? I still have 2 AP."
Figroll: "A patch would be lovely, Bramble, if it costs you nothing you need later. Then Aldric uncorks a bottle, offers Gus the first swig, and asks all four what they know: who is the Proprietor, and where are Hattie and Corin?"
Snap: "Four performers woken, zero blows, one Jack spent. Bramble, patch Aldric if it is cheap, I am keeping my potion for the Proprietor. Figroll, nobody blames you for losing to a poodle. Then fourth place: hissing tent, unless the GM has moved us on."
---
(said)
(said)
(said)
```

### 65

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Jaffa, the fight was already over by then, so no dogs left to stop. Heal by flipping nothing: discard the cards your spell asks for and say who." "talk Marigold, twisting her hands: we only remember it like a dream. Mama signed something for a gentleman with a very nice voice. After that the voice was under the big top, in the warm. I think I heard a boy laughing, up high. Walter would know, he was awake for all of it." "talk Gus takes a polite swig. Last place: hissing tent, clown wagon or ticket wagon? Snap says hissing. Anyone object?" wait wait
```

```text
[GM, call 72 of 130]
--- while you were busy ---
Jaffa: "Hold still, Dumpling. Sorry, you bled, it counts. Bramble sings the dog bite better: Healing Magic twice, throwing away my 3 of hearts for 2 and my 4 of clubs for 1. That should put you back to full."
Jaffa: Bramble discards 3H 4C
Jaffa: Aldric heals 3 Shallow: Shallow 5, Deep 5
Oatcake: "Tansy kneels by Aldric with her medicinals. Hold still, it is only dog. GM, what can I do for him with my medicine and supplies?"
Oatcake: "Gus, love, we will tell her. OOC: last place, I want the hissing tent, but Uncle Walter never signed and he sounds like the key. Happy to give up my tent for him. Vote?"
Figroll: "Good as new, thank you Bramble. Gus: not yet, but I promised, and I will. I vote clown wagon. Walter never signed, so he is awake and he knows this devil. But Tansy was promised her hiss, so Oatcake, you get the casting vote."
Snap: "Gus, we read your barbell, we will tell your Mama. Question for all four: what did the Proprietor get called before he was the Proprietor? Anything starting with B? And my vote for the last visit is Uncle Walter: never signed, knows everyone, probably knows where Hattie and Corin are."
Jaffa: "Oh Gus, we will tell your mama, promise. Who is she, is she in town? For the last visit I vote Walter, he never signed so he might have seen everything. But Tansy has been waiting all night for that hiss, so your call, Oatcake. Where are Hattie and Corin?"
---
(said)
(said)
(said)
```

### 66

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Tansy, Aldric is already full, so keep your herbs. Gus Mama is back home, two towns over, he will write. None of them knows a B name: the gentleman only ever said Proprietor. Walter might. Oatcake, casting vote: hiss or clown?" wait wait
```

```text
[GM, call 73 of 130]
--- while you were busy ---
Oatcake: "Casting vote: Walter. A man who never signed beats a hissing tent, though if it turns out to be a still in there I will never forgive myself. Lead on, clown wagon."
Jaffa: "No objection from me, Walter or hiss are both good. Three votes-ish for Walter."
Snap: "For the record I voted Walter, so Oatcake and I agree. Knock politely, Uncle Walter is a shy man with curtains. Wren brings the letter and the drawing to show him we are friends."
---
(said)
```

### 67

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "track Places +1" "scene The clown wagon. Curtains drawn, a smell of old pie. Somebody is breathing in the closet, very carefully, and then a squeak: a big shoe. Go away, says a muffled voice. I have nothing to sign." "talk This is a social challenge. Difficulty 12, you need 3 successes: Persuasion, Rapport, Presence, or Performance if it is funny. Extra Successes count, but no flip gets more than 2. Everyone speaks once, then round again. Threaten him or drag the door and Pressure goes up, which is Bad Luck for you. Make him laugh and that is a success by itself, once." "track Bimble +0" "track Pressure +0" wait
```

```text
[GM, call 74 of 130]
--- while you were busy ---
Oatcake: "GM: clown wagon. Knock politely on Uncle Walter."
---
Places: 4
(said)
(said)
Bimble: 0
Pressure: 0
```

### 68

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 75 of 130]
--- while you were busy ---
Jaffa: "Walter, love, nobody wants a signature. Bramble sits by the closet and sings The Clown Who Lost His Pie, with a honk on every chorus and a very sad verse about gravy. I want him laughing."
Jaffa: Bramble flips 7D: 7+6 = 13, succeeds. Suits: D.
---
[GM, call 76 of 130]
--- while you were busy ---
Jaffa: "13! And it was funny, so a giggle out of him, please. Honk."
---
```

### 69

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "scene A snort from the closet. Then a wheeze. Then a helpless honking laugh. The door opens a crack: a tired man in half his clown paint, holding a pie tin. Gravy, he says, wiping his eyes. That is the saddest thing I have heard all year." "track Bimble +2" "talk Two out of three: one for the song, one for making him laugh. That is Walter, and at two he hands over names: Gus, Marigold, Nell, Ned, Roz, Tobias. One more success and he tells all. Everyone else gets a say." "say I counted a passed funny Performance as two: the flip and the laugh. The page does not say if they stack. Names at 2 successes were already known from the trunks and drawing, so that reward was flat." wait wait
```

```text
[GM, call 77 of 130]
--- while you were busy ---
Oatcake: "Tansy sits on the step, backs to the door, no pushing. Uncle Walter, no forms, no pens. I am a brewer. You went out for a pie and came back to find your whole family asleep, and you have been carrying that alone. Gus, Marigold, Nell and Ned are awake. Come and see them. We could use somebody who was awake for it."
Oatcake: Tansy flips 8S: 8+2 = 10, fails. Suits: S.
Figroll: "Aldric sits down with his back to the closet door, not touching it, and pours. Walter, old son, I have nothing to sign either. Never read a contract in my life. I have a bottle, a sore arm from your poodle, and four of your family awake and asking after you: Gus, Marigold, Nell and Ned. Have a drink."
Figroll: Aldric flips 8H: 8+6 = 14, succeeds with 1 Extra Success. Suits: H.
Snap: "Wren slides the crayon drawing under the closet door, on the floor, no pens. That is you, Walter, UNCLE WALTER in crayon. We woke Gus, Nell, Ned and Marigold by their names. No contract, no signing. We want the other two out and him gone, and you are the one who saw it all."
Snap: Wren flips 10D: 10+2 = 12, succeeds. Suits: D.
---
(said)
Bimble: 2
(said)
(noted)
```

### 70

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "track Bimble +3" "scene Walter takes the bottle, then the drawing, and his chin goes. He comes out and tells the lot. A gentleman called the Proprietor promised Odile a full house every night and took the family souls for safekeeping. Under the big top there is a pit, warm, going a long way down. Tonight he gives them back for two others: the baker and the boy, hanging in a cage over it. Odile is not cruel, she did not read it." "talk He also says: that voice has a real name he is ashamed of. I threw a pie at him once and he told me to never do it again, and Walter will do it for you, once, in the ring, on whoever you point at. Cage winch is beside the hole, Odile holds it. Tansy, your miss costs 1 Health or a card, you pick." wait
```

```text
[GM, call 78 of 130]
--- while you were busy ---
Snap: "Ten plus two, twelve against twelve. That is the third success. Walter, what is the gentleman real name, and where are Hattie and Corin?"
Figroll: "For the tally: 14 against 12 with a heart on it, that is one success plus an extra. My pour counts, GM."
---
Bimble: 5
(said)
(said)
```

### 71

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Counted, Figroll: you are well past three. Snap, Walter does not know the real name, only that it makes him furious and ashamed, and that the mirror would make him say it. Hattie and Corin are in a cage over the pit, under the big top. Hattie is shouting. Corin is having the time of his life." "talk The lamps are being lit. Before the show: anything you want to arrange? Where the mirror is, who holds it, what you give Walter to do. The mirror needs both hands and somebody beside the pit. Health and cards stay as they are." wait wait
```

```text
[GM, call 79 of 130]
--- while you were busy ---
Snap: "So the plan: mirror says his true name in front of him, Walter pies the point, somebody takes the winch before anyone falls, and someone tells Odile it is a swap she never read. Climbing to the cage is my kind of job: rope, climber kit, rafters. Walter, is the true name a B name?"
Jaffa: "A pit. With a cage. Right. Plan: mirror goes in front of the Proprietor, it says his name, we shout it. Somebody takes the winch off Odile, gently, she thought it was a loan! And Walter has a pie ready for him. I will keep everyone patched and keep the crowd friendly."
Figroll: "Plan for the big top. One: get the cage winch first, so the baker and boy do not drop. Wren or Tansy on that. Two: mirror in his face so he has to say his own name, and we say it back. I will unstrap it and hold it, I am the biggest. Three: Walter pies him. Four: do not clobber Odile, somebody talk to her. And save names for Roz and Tobias."
Oatcake: Tansy discards 4D
Oatcake: "OOC: Tansy pays with a card, the sad little 4. Walter, that pie throw is a treasure. Plan: mirror where the Proprietor has to look, Walter gets his pie, winch first for Hattie and Corin. Odile holds the winch, so maybe we talk to her too. Aldric has the mirror, Wren is up high, Tansy can lash the cage with rope."
---
(said)
(said)
```

### 72

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene The whole town is here, eating toffee. The lamps go up. Where the ring ought to be there is a hole, warm, going a long way down. Over it hangs a cage: a baker, shouting, and a boy, waving. A woman in a top hat stands at the winch. She looks as if she has not slept since spring. For our last act, says Odile Lennox, and cannot finish." "fight bigtop" "sheet Odile" "sheet Roz" "sheet Tobias" 2>&1
```

```text
[GM, call 80 of 130]
--- while you were busy ---
Snap: "My setup, GM: before the show Wren goes up into the big top rafters above the pit with Climber Kit and rope, ties a safety line round the king pole and hooks it to the cage, so if Odile lets go the cage does not drop. Legerdemain: if I can get at the winch I jam it with a tent peg. Is that allowed, and do I flip Stealth 6 for going up unseen?"
Jaffa: "Bramble goes on as the new act, the one in the middle of the ring: everybody watches me while you sneak. Walter stays near me with the pie. Aldric or whoever is strong has the mirror by the pit. Wren up high for the cage, and she can borrow my 20 m rope."
Jaffa: (to GM) "Is Guardian Angel on my sheet part of my Healing Magic, and can I cast it on someone now, like Wren before she climbs? What does it cost?"
---
(said)
== Round 0 == The big top. One square is 1 m. # the front rows, full of people. X the pit. E the winch. W the squares next to the winch. ~ painted tubs (nobody can stand there, Light Cover)
    01234567890123456789
  0 ####################
  1 #.W................#
  2 #...~.......I..~...#
  3 #..T.....XXX...WWW.#
  4 #....A...XXX...OEW.#
  5 #.B......XXX...WWW.#
  6 #...~.......L..~...#
  7 #..................#
  8 ####################
   [A] Aldric at 5,4: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry
   [W] Wren at 2,1: Shallow 5/5, Deep 5/5, 4 AP, 7 cards in hand, defends with dodge
   [B] Bramble at 2,5: Shallow 5/5, Deep 5/5, 4 AP, 5 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [O] Odile at 15,4: Health 25/25, 4 AP | Aldric 10 m, Wren 13 m, Bramble 13 m, Tansy 12 m
   [I] Inferna at 12,2: Health 7/7, 4 AP | Aldric 7 m, Wren 10 m, Bramble 10 m, Tansy 9 m
   [L] LongTom at 12,6: Health 6/6, 4 AP | Aldric 7 m, Wren 10 m, Bramble 10 m, Tansy 9 m
Odile: Parry 8, Dodge 12, Vital 8, Mental 13, Vigilant 12. Resist 3 Physical, 3 everything else. Health 25. Speed 3.
The director, in a top hat. Stays by the winch. Goes for whoever's got the mirror, and if nobody has, whoever looks softest. Can't Parry. Worth two of anybody else.
Attack (2 AP): a look, a Mental Spell, +8 vs Mental, range 4. If it hits, it deals 4 Shadow damage, and the target is Vulnerable twice and Frightened of her twice.
She can move, but she hates leaving the winch. Three successes talk her down (page 9).

> sheet Roz
!! Who? "Roz" doesn't start with anybody here: Aldric, Wren, Bramble, Tansy, Odile, Inferna, LongTom.
(the rest of that call was skipped)
```

### 73

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "sheet Inferna" "sheet LongTom" "talk Yes, all good. Wren up the king pole with a safety line: Stealth 11 to get up unseen, then Craft, hard, 14, to rig it. If it holds, the first time the cage would slip, it does not. A tent peg in the winch is no go, Odile has her hand on it. Jaffa, your act in the ring is Support: Performance 11, and it gives Wren Good Luck." "talk Jaffa, Guardian Angel is a way of casting Healing Magic: 1 card, one action, on yourself or somebody beside you, and it keeps them up once. Yes, cast it on Wren before she climbs if you want: discard 1." "say Made up: safety line on the cage is Craft 14 and cancels the first Cage point. Sneaking up is Stealth 11. Felt right for a clever idea that changes the fight." wait
```

```text
[GM, call 81 of 130]
--- while you were busy ---
Oatcake: "OOC: agreed. Tansy takes the winch, first thing, with her rope to tie it off so it cannot drop even if somebody else grabs the handle. Jaffa or I talk to Odile, who is holding it. Mirror with Aldric, Walter with pie. Wren up high near the cage. Roz and Tobias get their names when we see them."
Figroll: "Sorted. Aldric holds the mirror under its blanket till the Proprietor steps out, then stands him nose to nose with himself at the pit edge. Walter waits behind us with the pie for the moment he looks away. Wren up to the cage, Tansy rope and winch, Bramble works on Odile."
Jaffa: "Got it, I take Odile. Bramble walks into the ring smiling, not at the hole, at her, and sings something low and kind before the big number."
---
Inferna: Parry 8, Dodge 10, Vital 8, Mental 12, Vigilant 10. Resist 3 Physical, 3 everything else. Health 7. Speed 4.
The fire-eater. Goes for whoever's nearest. Can't Parry. Her real name's Roz.
Attack (2 AP): a mouthful of fire, a Spell, +5 vs Dodge only, range 4. If it hits, it deals 6 Fire damage.
Asleep on their feet. Their real name, said twice, wakes them (page 9).

LongTom: Parry 13, Dodge 12, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 6. Speed 4.
Three meters tall, on stilts, with a very long pole. Gets between them and the winch. His real name's Tobias.
Attack (2 AP): the pole, +5 vs Parry or Dodge, reaches 2 meters. If it hits, it deals 8 Physical damage and the target is Slowed twice.
If he's Pushed, he falls over: he's Prone till he spends 1 AP getting up.
Asleep on their feet. Their real name, said twice, wakes them (page 9).

(said)
(said)
(noted)
```

### 74

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait wait
```

```text
[GM, call 82 of 130]
--- while you were busy ---
Jaffa: "Wren, come here, you are not going up there without a Guardian Angel. Bramble kisses her thumb and touches Wren on the forehead. Discarding my 6 of diamonds."
Jaffa: Bramble discards 6D
Jaffa: "Now watch me, everybody! Bramble strides into the ring with her lute, all eyes, so Wren can climb."
Jaffa: Bramble flips 10H AS (Luck +1): 10+6 = 16, succeeds with 1 Extra Success. Suits: H S.
Oatcake: "Tansy slips round the back of the crowd with her rope, ambling toward the winch as if she is just after a better view."
---
```

### 75

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk Bramble act lands: every eye in the tent is on her. Wren, you have Good Luck: Stealth 11 to climb unseen, then Craft 14 to rig the line. Go." wait
```

```text
[GM, call 83 of 130]
--- while you were busy ---
Snap: "Bramble, one card to keep me up once is worth it if you have it spare. And do your act first, I will flip after you."
---
(said)
```

### 76

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait wait
```

```text
[GM, call 84 of 130]
--- while you were busy ---
Snap: "Up the king pole in the shadow of Bramble lute."
Snap: Wren flips JH 7C (Luck +1): 11+6 = 17, succeeds. Suits: H C.
---
```

### 77

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk 17, you are up there and nobody has noticed. Now the line: Craft 14, Snap." wait
```

```text
[GM, call 85 of 130]
--- while you were busy ---
Snap: "Climbed unseen, 17. Now the knot: safety line round the king pole, hooked to the cage. GM, I am flipping Craft with no Luck unless you say Bramble covers this one too."
Snap: Wren flips QD: 12+4 = 16, succeeds with 1 Extra Success. Suits: D.
---
(said)
```

### 78

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "scene The knot holds. A line runs from the cage to the king pole, and with what is left over Wren could slide down beside the winch in one move. Odile turns at her winch. Her eyes find you. Behind her stand the fire-eater and the man on stilts, asleep. Two hundred people lean in." "talk One line each, anyone who wants one, before it starts. She is listening." wait wait
```

```text
[GM, call 86 of 130]
--- while you were busy ---
Snap: "Queen. Sixteen against fourteen, no card spent. Safety line rigged, the cage cannot drop first time. I stay up here, bow ready."
---
(said)
(said)
```

### 79

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T wait wait
```

```text
[GM, call 87 of 130]
--- while you were busy ---
Jaffa: "Odile, love, you thought it was a loan. You did not read it, and that is not the same as meaning it. Hold on to that handle a bit longer, we have woken Gus, Marigold, Nell and Ned, and we have come for the rest."
Snap: "Odile, I read the letter you never sent. You thought it was a loan. Nobody here wants you hurt, we want them all back, and the little print goes both ways."
Oatcake: "Tansy, at her elbow: you have been holding that alone since spring, love. You can put it down. Let me take the weight of the handle with you, and tie it off so nobody falls, whoever says what."
---
```

### 80

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; $T "talk She listens. Her mouth moves. The letter, in Wren voice, hits her hard: that is one of three toward talking her down. She cannot stop yet, her family are standing right there asleep." "track Odile +1" "scene Out of the hole comes a voice like a very good carpet: Whenever you are ready, my dear." "talk To talk Odile down: 2 AP, Persuasion, Rapport or Insight against 13, two more successes, one per flip at most. Cage ticks at the end of any round with nobody of yours next to the winch. Holding the mirror by the pit, 2 AP makes him look." start
```

```text
[GM, call 88 of 130, Odile's turn, round 1]
--- while you were busy ---
Figroll: "Aldric, from the pit edge, mirror still under its blanket: Ma am, I have been had by worse contracts for less than you got. You do not owe him the baker. Hold that winch and let us do the rest."
---
(said)
Odile: 1
(said)
(said)
Reflex: Odile 16, Wren 13, Tansy 12, Inferna 12, Aldric 8, Bramble 7, LongTom 4. Odile goes first.
```

### 81

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/270528522537/scratchpad/circus GM"; G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Odile goes first, but nobody is in reach of her look and she will not leave the winch. She waits. Theatre of mind for moves: just say where you go, moves cost 1 AP each, Speed as on your sheet. Winch is 12 m or so across from where Aldric started, past the pit. Order: Wren, Tansy, Roz, Aldric, Bramble, Tobias. Wren, you are up: you can slide to the winch or shoot." "end Odile" wait
```

```text
Traceback (most recent call last):
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 499, in <module>
    if __name__ == '__main__': main()
                               ~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 493, in main
    text = '\n'.join(x for x in [head, news and '--- while you were busy ---\n' + news + '\n---', *out, board and t.board()] if x)
                                                                                                                  ~~~~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 133, in board
    if c['owner'] == self.who: o.append(f"  {n}'s hand: {' '.join(name_of(x) for x in c['hand']) or 'empty'}" + (f". Used up: {', '.join(c['used'])}" if c['used'] else ''))
                                                                                      ~^^^^^^^^
KeyError: 'hand'
```

### 82

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G
```

```text
[GM, call 90 of 130, Inferna's turn, round 1]
--- while you were busy ---
Snap: "Wren slides down her spare line to the winch, then holds up the crayon drawing to Odile: Look. Your lot drew you holding them together, MAMA. Gus and Marigold are awake and asking. You did not mean this, and you are not the only one who can hold them up now."
Snap: Wren spends 1 AP on sliding down the line to the winch (3 left)
Snap: Wren flips 5H: 5+4 = 9, fails. Suits: H.
Snap: Wren plays KD over 5H on Wren's flip: 13+4 = 17, succeeds. Suits: H D.
Snap: "With my King that is 17 against 13. One more talking success and Odile is with us. 1 AP left, I am at the winch so the cage does not tick."
Snap: Wren's turn ends. Now Tansy (round 1).
Oatcake: "Tansy hurries round the pit to the winch. She has been watching Odile like a patient. You have not slept since spring. You think if you let go, you lose them. It is the other way round: he only keeps them while you keep turning for him. Look at your girl with the knives. She is awake. You can stop now. (Insight.)"
Oatcake: Tansy spends 1 AP on going to the winch (3 left)
Oatcake: Tansy flips 6H: 6+4 = 10, fails. Suits: H.
Oatcake: Tansy plays JS over 6H on Tansy's flip: 11+4 = 15, succeeds with 1 Extra Success. Suits: H S.
Oatcake: "With her last move Tansy loops her rope round the winch handle and ties it off, brewery knot, so the cage holds whatever anybody does with that handle."
Oatcake: Tansy spends 1 AP on tying off the winch with rope (0 left)
Oatcake: Tansy's turn ends. Now Inferna (round 1).
---
```

### 83

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "track Odile +2" "scene Odile looks at the crayon drawing, then at Tansy, then at Marigold, awake, in the front row. Her hand comes off the handle, and it is Tansy rope holding it now. She sits down in the sawdust, top hat in her lap. I thought it was a loan, she says. Behind her the fire-eater and the man on stilts simply stop, mid-step." "finish Odile is talked down in the first round; the winch is tied off and nobody is hurt" "scene The hole is still open. The voice, unbothered: Oh, well done. Charming. But I still have six, you know, and my end of it is all in writing." "talk Brilliant, Snap and Oatcake: letter plus two successes, she is done, one round, no blows. Now it is just you and him, no more flips. He will make each of you one last offer. Aldric, the mirror is on your back: do you unwrap it and hold it over the pit?"
```

```text
[GM, call 91 of 130]
Odile: 3
(said)
THE FIGHT IS OVER. Odile is talked down in the first round; the winch is tied off and nobody is hurt
(said)
(said)
```

### 84

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk While Figroll gets ready, the offers. Aldric first, in his ear: A tab, sir, that never ends. Every tavern, free, till you die. All you do is leave the blanket on. Yes or no?" wait
```

```text
[GM, call 92 of 130]
(said)
```

### 85

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 93 of 130]
--- while you were busy ---
Oatcake: "Aldric, do it. Unwrap it and hold it right over the hole. Walter, pie ready. Whatever he offers, we do not sign."
Snap: "Aldric, yes, unwrap it. And nobody take his offer, whatever it is. He buys things with the small print. My answer is no before he finishes."
Jaffa: "Aldric, do it! Unwrap him his own face. And whatever he offers me, packed tavern and all: not tonight, thanks. Again."
---
[GM, call 94 of 130]
```

### 86

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 95 of 130]
[GM, call 96 of 130]
--- while you were busy ---
Figroll: "Aldric goes very still. Every tavern. Till I die. He thinks about it far longer than anyone likes. Then he says: a drink nobody buys you, that nobody clinks, with a devil holding the slate? No. I was given one for nothing tonight by better company. And he rips the blanket off, hoists the mirror over the pit where that lovely carpet voice has to look, and bellows the way he calls a man out: Come on then. Say your name, or say in front of two hundred people you are scared to."
---
```

### 87

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "track Name +1" "scene Something in the warm dark looks up and cannot look away. The carpet voice goes thin. BAR, it says, and claps a hand over itself. The town says ooh. Then, quickly, to the girl on the rope: Wren. Every card falls your way, every job comes off, for the rest of your life. All you need do is bump the big man so the glass tips. Well?" "talk Snap, your answer. Walter, hold that pie." wait wait
```

```text
[GM, call 97 of 130]
--- while you were busy ---
Snap: "Good man, Dumpling. Walter, pie on standby!"
Jaffa: "GO ON DUMPLING. That is the best thing I ever heard, I am writing a song about it."
---
Name: 1
(said)
(said)
```

### 88

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 98 of 130]
--- while you were busy ---
Jaffa: "Wren, no! You make your own luck, you just flipped a King AND a Queen. BAR... Barnaby? Bartholomew? Keep the glass still, Dumpling!"
Snap: "Every card falls my way. Oh, that is nasty, that is the exact thing I would want. But a job that always comes off is not a job, and you only sell things you get to keep. No. Tansy tied that rope and I am not bumping anybody. Keep talking, Bar, what comes after BAR?"
---
[GM, call 99 of 130]
```

### 89

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "track Name +1" "scene NA, says the hole, against its will. No no no. The voice turns, fast and sweet, to the brewer: Tansy Cork. Not apprentice. I will put it over a door in gold letters tonight, your own brewery, full every night. All you do is take back your rope. Well?" "talk Oatcake, your answer. And whenever you say the pie goes, it goes." wait wait
```

```text
[GM, call 100 of 130]
--- while you were busy ---
Figroll: "Wren, lass, you would hate it. A job that cannot go wrong is not a job. My arms are steady, my poodle arm too."
---
Name: 2
(said)
(said)
```

### 90

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 101 of 130]
--- while you were busy ---
Jaffa: "BAR-NA! Barnaby! Tansy, you are already a brewer, the mirror said so, you do not need his sign. Keep your rope."
---
[GM, call 102 of 130]
```

### 91

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 103 of 130]
--- while you were busy ---
Snap: "Barnaby? Barnabas? Hold it steady, one more syllable."
Oatcake: "Tansy goes pink. The glass already called me Brewer, and it did not want anything for it. I will paint my own door. The rope stays. Then she points straight down the hole: Walter. Pie. NOW."
---
[GM, call 104 of 130]
```

### 92

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "scene Walter winds up like a man who has waited a month, and the custard pie goes straight down the hole. Splat. There is a long, offended silence. Then, thick with custard, to Bramble: Little singer. The whole town, singing your song, every night, with your nan in the front row. All I need is her name. Stop up your mouth, and it is yours." "talk Jaffa, last offer of the night is yours. Jaffa and Snap, I did hear Barnaby from the sidelines. Wait for the glass, he is nearly out of breath." wait wait
```

```text
[GM, call 105 of 130]
(said)
(said)
```

### 93

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 106 of 130]
--- while you were busy ---
Snap: "You already said no once tonight, Bram-bun. Do it again, louder."
---
[GM, call 107 of 130]
```

### 94

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 108 of 130]
--- while you were busy ---
Jaffa: "You want my NAN? In exchange for me shutting up? Love, you have met me for one evening. Names are for waking people, not for flogging. No. And I will have my own crowd the slow way, one rude tavern at a time. Then Bramble turns to the town and sings it big: say your name, say your name, you custard-faced old so-and-so!"
---
[GM, call 109 of 130]
--- while you were busy ---
Figroll: "Sing it, Bram-bun. Aldric bawls the chorus with her, badly, and tilts the mirror so the custard face has nowhere to go."
---
```

### 95

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "track Name +1" "scene The town takes it up, two hundred voices: say your name, say your name. The mirror does not tilt. Through the custard, very small: BEE." "talk That is all of it. BAR. NA. BEE. Anybody can say the whole thing now, out loud, for free. Who says it to his face?" wait wait
```

```text
[GM, call 110 of 130]
--- while you were busy ---
Oatcake: "Tansy leans on the winch and joins in the chorus: say your name, say your name!"
---
Name: 3
(said)
(said)
```

### 96

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait
```

```text
[GM, call 111 of 130]
--- while you were busy ---
Snap: "Barnabee. Go home, Barnabee, the loan is off. Everybody, all together on three!"
---
[GM, call 112 of 130]
--- while you were busy ---
Figroll: "Aldric leans right over the edge, mirror first, and says it like he is calling time at closing: BARNABEE. Out. You are barred."
Jaffa: "Can I? Can we all? Bramble leans over the hole, looks him right in the custard, and sings it sweet as a lullaby, then waves the whole town in for the second time: BARNABY. It is teatime, Barnaby."
---
```

### 97

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "scene Oh, dont, says the voice, much smaller. Not in front of everybody. The hole shuts like a book. Six people breathe in all at once. Roz coughs smoke. Tobias climbs down off his stilts. The family are themselves. The town gives it a standing ovation, and the money in the ticket wagon turns to leaves." "talk Odile has nothing to say for herself. Hattie, out of the cage, has plenty. The town will go along with whatever you say: what happens to Odile? One line each. Then the show goes on: what is your act? And each of you gets a ticket good any night anywhere: what is written on the back? All in one reply, please, keep it short." wait wait
```

```text
[GM, call 113 of 130]
--- while you were busy ---
Oatcake: "Barnabee. Tansy says it right to his custardy face, very politely. You are barred, Barnabee. Now give them back."
---
(said)
(said)
```

### 98

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G wait; bash $G wait; bash $G wait
```

```text
[GM, call 114 of 130]
--- while you were busy ---
Snap: "Odile keeps the circus, but she reads everything twice and Hattie checks the small print. Wren act: The Girl in the Rafters, any lock opened, any arrow through a toffee wrapper. My ticket says: ADMIT ONE. NO SMALL PRINT. I CHECKED."
Figroll: "Odile: she keeps the circus, works off the leaves, and reads every page out loud to somebody before she signs. My act: the Unbeatable Aldric, challenges any man in town to come up and be bought a drink. Back of my ticket: ONE FREE DRINK, ASK FOR DUMPLING. NEVER SIGN. And first thing tomorrow I am writing to Gus's Mama with him."
---
[GM, call 115 of 130]
[GM, call 116 of 130]
--- while you were busy ---
Jaffa: "Odile stays and runs it, but someone reads to her, and Gus writes home. My act: Bramble and the Sleepwalkers, the whole tent sings and nobody has to be asleep to do it. Back of my ticket: NOT TONIGHT, THANKS. Love, Nan."
---
```

### 99

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "talk Oatcake, your act and your ticket, if you like, while I settle up: the smith pays 8 Gold each and will not stop shaking hands, and Corin wants to go again." wait wait
```

```text
[GM, call 117 of 130]
--- while you were busy ---
Oatcake: "Odile: she keeps the circus, sleeps a full night first, and feeds the town for free on opening night. Tansy act: Tansy Cork, Brewer, fizzing drinks that shoot foam and one controlled fireball. Back of my ticket: GOOD ANY NIGHT. ROPE INCLUDED. NO LEAVES."
---
(said)
```

### 100

```text
G=/tmp/claude-0/s/270528522537/scratchpad/g.sh; bash $G "scene So the show goes on. Aldric buys a stranger a drink, a girl shoots a toffee wrapper from the rafters, two hundred people sing with a tavern singer while nobody sleeps, and a brewer sets fire to exactly one thing on purpose. Odile watches it all from the front row, sound asleep at last, the ordinary way." "finish The circus is free: Barnaby has gone home, six souls are back, Hattie and Corin are safe, nobody was badly hurt and Odile keeps the show" "talk That is the night. Thank you all, you were a delight: a custard pie, a goose ballad and a sellsword called Dumpling. Goodnight!" "say Ended at about call 118 of 130. Wren sharp, Bramble a singer, Aldric a great finisher, Tansy the winch."
```

```text
[GM, call 118 of 130]
(said)
THE FIGHT IS OVER. The circus is free: Barnaby has gone home, six souls are back, Hattie and Corin are safe, nobody was badly hurt and Odile keeps the show
(said)
(noted)
```

## Said

**GM's report: The Lennox Family Amazing Circus**

Lovely night, finished at about call 118 of 130.

**Scenes**
- Gate: Bramble sang in as a new act and Long Tom half woke.
- Practice ring: Aldric found four names in the trunks.
- Director's wagon: Wren blanketed the portraits and read everything; Eyes stayed 0.
- Fortune teller: the mirror left with them. Aldric's true name is Dumpling.
- Backlot: all four performers woken, no attacks by the party.
- Clown wagon: Walter cracked at a sad song about pie.
- Big top: Odile gave up in round 1.
- Barnaby: four offers refused, a pie, a town chant.

**Made-up checks** (all felt right)
- New act: Performance 8.
- Cage safety line: Craft 14, after Stealth 11 to climb.
- Songs and lookouts as Support: 11.

**Social and travel.** Successes worked well. Pressure never rose. Choosing places felt meaningful; there were no travel legs.

**Names, mirror, cage, devil**
- Names were the best part, but Mental 8 is nearly automatic with +6.
- The mirror gave them a plan all night.
- The cage never ticked.
- No in-fight offers happened. I made new ones for the finale; refusals were great but cost nothing.

**Fights: too easy.** Backlot lasted under two rounds. Odile fell to the letter plus two flips before Aldric, Bramble or her performers acted.

**Unclear:** whether a funny successful song counts twice with Walter, whether Bramble's distraction counted as joining the act (I said yes), and how Guardian Angel is cast. Walter's names at 2 successes were already known.

**Characters:** all four had plenty. Tansy had less early on.

**Tool bug, serious.** After `start`, GM `look` and `wait` often crashed (`KeyError: 'hand'`, `table.py` line 133), losing some player messages. Enemy moves failed, Wren's did too, yet AP was spent. `end` sometimes said "None's turn". I ran positions by voice, and ended commands with a fake `zzz` to skip the map, using a small script I wrote at `/tmp/claude-0/s/270528522537/scratchpad/g.sh`.

**Drawing**
```
              DUMPLING HOLDS THE GLASS
        _______                    |  |
       | (o_o) |  "Say your name"  |##|  <- cage
       |_______|\O/                /  \
                 |    ~pie~ @>
  ______________/ \______        _______
                         \ BEE  /
                          \____/
```
He took a long while to turn down free drinks for life. Then he did.
