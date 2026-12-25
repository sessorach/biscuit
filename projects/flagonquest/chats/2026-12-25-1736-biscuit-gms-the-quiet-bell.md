# Biscuit GMs The Quiet Bell

Started 2026-12-25 17:36 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're the GM tonight. Run `cat /home/user/biscuit/projects/flagonquest/prompts/adventure-gm.md` and do what it says. TABLE is /tmp/claude-0/s/136320117975/scratchpad/bell. The table command only changes the game, so using it is fine.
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
- You've got 100 calls. Try to be up the hill by about call 45 and in the ice house by 60.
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
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "help" "page"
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
give <target> <effect> <stacks> from <name> | take <target> <effect> <stacks or all>   stacks can count suits: "3+clubs"
heal <name> <amount> <shallow or deep>
use <name> <Technique or item>   says you've used it up | style <name> <Style or none>
draw <name> <N> | discard <name> <card> [card...] | sift <name> <N> [pool], then keep <name> <cards to put back>
defend <name> <parry or dodge>   what they'll use when attacked, till you change it
order <name> <up or down> <N> | end <name>   end finishes their turn: effects tick down and AP refills to 4
start   everybody flips Reflex and round 1 begins
finish <how it ended>   the fight's over, or the night is if there wasn't one
In an adventure: page <heading> (your notes; "page" lists them) | scene <what they see> | track <name> <+1 or a number>, like "track Pressure +1"
fight <name> (puts that fight on the table, then "start") | breather (ten quiet minutes: effects wear off, Techniques come back) | rest (a full night)
# The Quiet Bell

An evening for four new characters: a village that won't talk, a walk up a cold hill, an ice house with a trap in it, and somebody at the end who'd rather make a deal than fight. Written for the Biscuits, so it's ours to use. About half of it's talking and poking around.

**What's really going on.** Low Hallow's bell hasn't rung for three nights, and Osk, who rings it, is missing. People say it's a curse. It isn't. The village owes a lot of money, and the reeve, Halloran, quietly sold the bell's silver clapper to a dealer called Quince. Osk found a lead one hanging in its place, went after Quince, and fell through the floor of the old ice house where she's staying. He's alive and very cold.

**How to run it.** The pages are in order, but the players don't have to be. If they have a good idea that isn't here, let it work, or give it a check from the list. Never let one bad flip end the story: when they miss something they need, they get it anyway and it costs them. Say the Skill and the difficulty out loud when you ask for a check.
Pages: Difficulties, 1. The Crooked Goose, 2. The reeve, 3. The fell road, 4. The ice house, 5. Quince, 6. Ringing it again
```

### 4

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "page Difficulties" "page 1" "page 2" "page 3" "page 4" "page 5" "page 6" "rules Skill Checks" "rules Social Challenges" "rules Traveling and Exploration" "rules Trap" "rules Good and Bad Luck" "rules Table Rulings" "look"
```

```text
[GM, call 2 of 100]
Difficulties

Easy but could go wrong 8. Ordinary 11. Hard 14. Very hard 17. Against a person, 8 + how good they are at it (it's written down for everybody here).

- Anybody can help with a check by flipping one of their own against 11, with any Skill that makes sense. If it works, whoever's doing it has Good Luck. That's Supporting.
- One success is enough unless it says otherwise. Extra Successes should get them something more.
- Lying to somebody is an attack against their Vigilant Defense. Scaring them is against Mental.
- Keep an eye on who hasn't done anything for a while, and ask what they're up to.
1. The Crooked Goose

*Start here. Read out, or say it your way:* Marda sent you. Her cousin keeps the inn at Low Hallow, and he's written that something's wrong with the bell. You get there at dusk, and it's true: every village on this road rings at dusk, and here there's nothing. The Crooked Goose is full, and nobody's talking. A woman by the fire says "strangers", not quietly.

They want to know what's going on. **There are three things to find out here,** and they can go about it however they like. Each thing takes one success, and nobody can try the same thing in the same way twice.

- **Osk found something wrong with the bell the night it stopped.** Listening in or asking around: Streetwise 11. Making friends: Rapport 11.
- **He went up the fell road with a lantern, and he was angry, not frightened.** Bram, the old man in the corner, saw him, and only tells people he likes. Rapport or Performance 11, or 8 if somebody's bought him a drink.
- **A woman with a good coat and three hard-looking friends came through two days before.** The innkeeper's scared of her. Persuasion 11 to talk him round, or Insight 11 (his Composure's 3) to see that he's holding something back and press him.

**Singing or playing for the room:** Performance 11. On a success the room warms up, and every other check in the Goose has Good Luck. Extra Successes: somebody tells them one of the three things without being asked.

**The bell itself.** The church is open and the tower's a stiff climb: Athletics 8 for anybody in a hurry or in the dark. Looking at the bell, Craft 11 or Academics 11: the clapper's lead, it's new, and there's a bright patch where a silver one hung for a hundred years. If they get up there and miss, they can still see that the clapper doesn't match.

If they get none of it, Bram follows them outside and tells them about the fell road. By then it's late, and they'll start scene 3 in the dark: Bad Luck on the first leg.
2. The reeve

Halloran's house is the only one with a lit window. He's tired and decent, and he did a bad thing for a good reason. He'll say it's a private matter and wish them good night. His clerk, Miss Tally, stands behind him with a ledger, and she'd like them gone.

**This is a social encounter. Difficulty 12, and they need 3 successes.** Persuasion, Presence or Rapport, one check each time somebody speaks up, and Extra Successes count. `track Reeve +1` for each success.

- **Pressure** starts at 0. It goes up by 1 when Miss Tally cuts in (once, when they've had their first success), when somebody insults him, and when a check fails badly enough to be funny. Each point is Bad Luck on every check in here, Supporting included. `track Pressure +1`.
- **Things that help:** showing him they know about the clapper, or saying it kindly, is Good Luck on that check. Supporting works with anything sensible: Insight to see he's ashamed, Academics to read the ledger upside down.
- **If Pressure gets to 3,** he shows them the door.

**If they win,** he tells them all of it: Quince, the debt, and that she's staying at the old ice house by the tarn till the snow clears. He gives them the 12 Gold he's got left of the money, and asks them to bring Osk back.

**If they lose or walk away,** there's mud and pine needles all over Miss Tally's boots, and there's only one place up here with pines. They know where to go. But Miss Tally sends a boy up ahead of them, and Quince will be ready (scene 5).
3. The fell road

Two legs, up through the pines and then across open hillside in the snow. In each leg, everybody picks one thing to do and makes one check for it (`rules Legs of a Journey`):

- **Scout,** Survival 11. For each success, tell them one thing: the easy way round the ice in the gully, one set of boot prints going up and none coming back, smoke from the ice house chimney.
- **Search,** Survival 14 up here. Firewood, a sheltered spot, or a hare.
- **Stealth,** everybody together against 11. If at least half of them make it, nobody at the ice house sees them coming.
- **Anything else** that makes sense. Tansy might want to brew something, and somebody could keep spirits up.

**First leg, the gully.** The path's iced over. If nobody Scouted it, everybody makes an Acrobatics or Athletics check against 11 or slides, and loses 2 Health.

**Second leg, the wind.** Everybody makes a Resilience check against 11. Anybody who misses is Slowed twice when they get there. Having found firewood or a sheltered spot, or some clever use of a cloak or a brew, is Good Luck for everybody.

If they'd rather wait at the inn and go in the morning, they can `rest`. Osk will be worse for it: Medicine is 14 for him instead of 11.
4. The ice house

A round stone hut by a frozen tarn, half dug into the hill. Smoke from the chimney, a lamp behind the shutter at the far end, and low voices. The nearer door's the old one, for bringing ice in.

**The door** has a bell on a thread behind it, one of Quince's. It's a Level 1 Trap (`rules Trap`). Awareness 11 to notice it, Craft 9 to undo it. If it goes off, Quince knows they're here. Nobody gets hurt.

**It's locked.** Craft 11, with Good Luck for somebody who's got proper tools, or Bad Luck with a bent nail. Kicking it in: Might 14, and everybody hears.

**Inside is the ice room.** Dark, straw on the floor, blocks of ice stacked to the roof. The boards in the middle are rotten and cover the drain, and Osk went through them. Awareness 11 to see that the straw's sagging. It makes an attack against the Vigilant Defense of whoever walks on it first, Accuracy 4: if it hits, they drop 3 meters. Falling's in `rules Moving`: take their Essence or half their Acrobatics off the distance, and lose the rest as Health.

**Osk's at the bottom.** Blue lips, a broken ankle, still furious. Getting down and back up with a rope is Athletics 8, and without one it's 14. Warming him up and seeing to the ankle is Medicine 11. If it works he can walk with help and tells them everything, including that Quince keeps the clapper in the strongbox under her bed. If it doesn't, he'll live, and he only manages "strongbox".

**Listening at the inner door:** Awareness 11. Quince and her three, arguing about cards. One of them wants to go home.
5. Quince

The far room's warm. There's a stove, a table with a card game on it, a bed with a strongbox under it, and Quince in her good coat. Hob's a big man with a kind face. Weasel and Little Ann are cousins, and they're bored.

She paid for the clapper, fair and square, 60 Gold, and she's got the paper. She isn't a monster. She didn't know about Osk, and it bothers her when she hears. She'd still rather not lose 60 Gold.

**However they do this is fine:**

- **Talk.** Difficulty 13 (her Composure's 5), and they need 3 successes. Persuasion, Presence or Rapport. Good Luck if Osk's standing there, or if they've something to offer: Halloran's 12 Gold, a tale about a curse, the trouble she'd be in if a man had died in her cellar. Lying's an attack against her Vigilant Defense, 12. At 3 Pressure she's had enough, and it's a fight. If they win she gives the clapper back for whatever they offered, and keeps the paper.
- **Pinch it.** Getting under the bed while somebody keeps her busy: Stealth 12, with Good Luck if the distraction's a good one. The box is locked, Craft 14, or carry the whole thing, Might 11.
- **Cards.** She'll play for it, because she thinks she's good. One flip each, best of three: whoever's playing uses Insight, Composure or Masquerade against 13. If they lose, she wants something they'd miss.
- **Fight.** `fight icehouse`, then `start`. They aren't in it to die: when two are down, the rest give up. If Quince knew they were coming (the bell, the boy, or a kicked door), her people have weapons out and stand by both doors. If not, they've all got cards in their hands, and it takes each of them 1 AP to draw.
6. Ringing it again

Hanging the clapper takes somebody handy, Craft 8, or anybody with Osk telling them how. Then somebody gets to ring it. Ask who. The whole valley hears.

The village finds out what Halloran did, one way or another. Ask the players what they tell people. There's no right answer, and it's a good place to stop.

They get their supper, a bed, 5 Gold each from a hat that goes round the Goose, and Marda's cousin says they drink free there, which means Bramble already did.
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
# Trap
A Trap is rigged to catch someone flat-footed. A creature that sees it coming can usually get out of the way, so a Trap’s attacks are made against the target’s Vigilant Defense. A Trap triggers when a creature disturbs it. Unless the Trap says otherwise:

- Spotting: the difficulty of the Awareness check to notice a Trap is 8 + the Stealth Skill Total of whoever set it.
- Attacking: if the Trap makes an attack, its Accuracy is 3 + its Level, against the target’s Vigilant Defense.
- Disarming: the difficulty of the Craft check to disarm a Trap is 7 + twice its Level. On a failure, the Trap triggers.

Setting a Trap takes a minute. After it triggers or is disarmed, it can be picked up and set again.

Mundane objects, such as a door or a wagon wheel, can be rigged as Traps too, following the same rules. When one triggers, it might fall over, fall apart, or simply stop working.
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
== Between scenes ==
  Bramble: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
  Tansy: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
  Aldric: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry
  Wren: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
```

### 5

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "sheet Bramble" "sheet Tansy" "sheet Aldric" "sheet Wren" "scene Marda sent you: her cousin keeps the inn at Low Hallow, and he wrote that something is wrong with the bell. You arrive at dusk. Every village on this road rings at dusk, and here there is nothing. The Crooked Goose is full and nobody is talking. A woman by the fire says STRANGERS, not quietly. There is a church tower up the lane, an old man alone in the corner, and an innkeeper polishing one mug far too hard." "talk Evening all, I am your GM. You are standing in the doorway of the Crooked Goose with snow on your boots. What do you do? Tell me who, and roughly how. I will call the Skill and difficulty." "wait"
```

```text
[GM, call 3 of 100]
--- while you were busy ---
Oatcake: "(Tansy, stamping snow off) I'm a brewer. I want a look at that mug the innkeeper's strangling, and a nose at his ale. I'll buy one, chat shop about the beer, and ease round to why nobody's rung the bell."
Figroll: "Aldric stamps the snow off, walks straight to the bar past the woman, and drops his shield on it. 'Marda's cousin? Marda said first round's on the house.' (She didn't.) I want the free drink and I want him talking while he pours."
---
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

(said)
(said)
```

### 6

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Tansy: buy the ale, talk shop, then flip Persuasion against 11, with Good Luck because a brewer talking beer is exactly the way in. Aldric: the innkeeper says Marda said no such thing, but your shield is on his bar. Flip Presence against 11 to get a mug AND a loose tongue out of him. Bramble, Wren, what are you two up to?" "say Made up: Aldric bluffing a free round. The page lists no Presence route and I could not find the innkeeper's defence scores, though the Difficulties page says everybody has theirs written down. Using plain 11." "wait" "wait"
```

```text
[GM, call 4 of 100]
--- while you were busy ---
Snap: Wren discards 4H 8H
Snap: "Wren shakes the snow off and murmurs: a village with no bell and a room that hates us. Lovely odds. I'll take a shadowy seat near the wall and listen to who goes quiet when somebody says bell, and watch that innkeeper's hands. Somebody friendly should go be friendly."
Jaffa: "Um, hi, first time, sorry if I do this wrong. Bramble shakes the snow off, takes out her lute and goes to sit by the fire. It is way too quiet in here, so I want to play something warm to get the room friendly and loosened up enough to talk. If they like it I will buy the old man in the corner a drink after. Is that OK?"
---
(said)
(noted)
```

### 7

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Jaffa, that is more than OK, it is perfect. No wrong way to do this. Flip Performance against 11, with Good Luck from Work the Crowd. Wren: flip Insight against 11 to watch the innkeeper (your Streetwise would also do if you would rather listen in on the gossip). One flip each, everybody." "wait" "wait" "wait"
```

```text
[GM, call 5 of 100]
--- while you were busy ---
Figroll: "Aldric leaves the shield exactly where it is and smiles like a man with nowhere else to be."
Figroll: Aldric flips 8D: 8+6 = 14, succeeds. Suits: D.
Snap: "Me: Wren stays quiet in the dark by the wall, watching the innkeeper's hands and the woman who shouted, and listening for anybody who flinches at the word bell. If Bramble plays, I'm watching who doesn't relax."
Oatcake: "(Tansy) Two ales, please. Ooh, is that your own brew? Smells like you use a late hop. Lovely. What happens to a cellar in a village where nobody rings closing time?"
Oatcake: Tansy flips 7C KD (Luck +1): 13+2 = 15, succeeds. Suits: C D.
Snap: Wren flips 2S: 2+4 = 6, fails. Suits: S.
---
(said)
```

### 8

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Aldric: a mug lands by your shield, and the innkeeper mutters about a woman in a good coat who came through two days back with three hard-looking friends. He says it quietly and looks at the door. Tansy: over your second ale he admits the bell stopped the very night Osk found something wrong up there, and nobody has seen Osk since. Wren: the shouting woman and you have a long staring contest and you learn nothing but her opinion of your hat. Bramble, the floor is yours." "wait" "wait"
```

```text
[GM, call 6 of 100]
--- while you were busy ---
Jaffa: "Bramble tunes up and sings the one about the miller's goat. Everybody knows the chorus. She is aiming for friendly and calm, definitely not a brawl."
Jaffa: Bramble flips 9S 2H (Luck +1): 9+6 = 15, succeeds with 1 Extra Success. Suits: S H.
---
(said)
```

### 9

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk By the second chorus the whole Goose is banging mugs, even STRANGERS by the fire. Old Bram leans over, wet-eyed: Osk went up the fell road that night with a lantern, he says, and he was not frightened, lass. He was furious. So: the bell stopped, Osk is missing, a woman with hard friends came through." "talk Jaffa, that was lovely. Now, what do you all do next? The church tower is open if anyone wants to see the bell. Halloran the reeve has the only lit window up the lane. Or the fell road, in the dark. Buy Bram that drink if you like." "say Performance extra success handing out the third fact was great: all three facts landed in one round and the singer felt like the hero. But the Goose was over in about three flips." "wait" "wait" "wait"
```

```text
[GM, call 7 of 100]
--- while you were busy ---
Snap: "Wren touches the brim. It is a good hat. (to the others, low) So: bell stops the night Osk goes up, Osk vanishes, and a good coat with three friends shows up. I want to meet that church door before they meet us. After the song, anyone coming?"
Oatcake: "(Tansy, sidling over to the others, ale in hand) Bell stopped the same night Osk found something wrong up there, and Osk hasn't been seen since. Aldric's woman in the good coat had three heavies. I say we go up that tower while there's still a bit of light. Who's Osk though, the ringer? Bramble, try the old man first, he might be Osk's mate."
Oatcake: (to GM) "Who is Osk, as far as the innkeeper says? And is it still light enough to see the church tower from the window, anything odd about it?"
Figroll: "Aldric, over the rim of the mug, to the table: 'Woman in a good coat, three hard friends, two days back. That's my line of work, and somebody's paying them better than Marda pays us. Who's Osk? And Wren, stop staring at the locals, they'll think you like them.' He checks the door and the windows for those three friends."
Snap: "Wren: tower first. The fell road in the dark is bad odds, and the reeve can lie to us better once we know what's up there. I'll go ahead quietly, check the church door for a lock and fresh tracks, and pick it if I have to. Tansy, you're with me. Bramble, keep Bram sweet and ask who Osk was furious AT."
Oatcake: "(Tansy) Tower first, it's close and the fell road isn't going anywhere good in the dark. Wren, you do the door, I want to get my hands on that bell: rope, clapper, frame, whatever Osk got furious about. Somebody with a nice face can go knock on the reeve."
---
(said)
(said)
(noted)
```

### 10

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Osk is the bell ringer, has been for years. Aldric: no good coat and no heavies in the room, they left up the road. Bramble, Bram says Osk muttered about thieves, and that he would not curse a bell he could count the price of." "scene The church is unlocked. A stiff, narrow tower goes up into the last of the daylight, and the bell hangs somewhere above the dark." "talk Tansy and Wren, it is nearly dark in there: flip Athletics against 8 to get up without barking your shins. Once you are up, Tansy, flip Craft or Academics against 11 on the bell. Wren, on the way in, flip Awareness against 11 for tracks by the door." "wait" "wait" "wait"
```

```text
[GM, call 8 of 100]
--- while you were busy ---
Figroll: "'Tower first, while there's light. A bell doesn't stop itself, and I'd sooner see what's wrong with it before I meet the man with the lit window. Fell road at night is how you end up like Osk.' Aldric finishes his mug. 'I'll go up with whoever's going. Stairs creak under me, so I go first and take whatever's waiting.'"
Jaffa: "Bramble finishes, bows a bit too much, and takes two drinks over to old Bram. She sits down and asks him gently who Osk is to him, and what Osk was so furious about. I just want to listen and be nice to him. Wren, I will come to the tower after, do not go up without somebody who can patch you up."
Figroll: (to GM) "Aldric said he goes up the stairs first. Is he in the tower, or at the foot of it? If he's going, what does he flip, and can his rope help the others up?"
Snap: Wren flips KH: 13+3 = 16, succeeds. Suits: H.
Jaffa: "Bramble leans in. A bell you could count the price of... Bram, did somebody sell it? Or swap it? Who would know what it was worth? And then she gives his hand a pat and heads after the others, so nobody gets hurt up there without her."
---
(said)
(said)
(said)
```

### 11

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Aldric, you are in the tower, first up: flip Athletics against 8. Tie your rope off at the top and everybody behind you has Good Luck on theirs. Bramble, Bram says the clapper was silver, worth more than the Goose, and the reeve looks after everything the church owns. Wren: one set of boots goes from the door toward the fell road, long angry strides. That king will carry you up the stairs too." "wait" "wait"
```

```text
[GM, call 9 of 100]
--- while you were busy ---
Oatcake: "(Tansy) Hang on, I have a firestarter. I knot a rag round a stick for a little torch before anybody breaks a shin, and tie my rope off at the bottom as a handline on the way up. Does that make the stairs easier?"
Snap: Wren flips 10C: 10+1 = 11, succeeds with 1 Extra Success. Suits: C.
---
(said)
```

### 12

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Tansy, torch and handline: yes, Good Luck, flip Athletics against 8. Wren, you are up. Aldric, flip yours too. Once Tansy is at the top, she gets her Craft or Academics 11 on the bell." "wait" "wait" "wait"
```

```text
[GM, call 10 of 100]
--- while you were busy ---
Snap: "Wren, from the stairs: one set of boots from this door to the fell road, long angry strides. Osk left alone. Add a silver clapper worth more than the Goose, and a reeve who minds everything the church owns... Tansy, check if what's hanging up there is silver or a lump of painted iron."
Jaffa: "Bramble arrives puffing at the bottom of the tower and shouts up: The clapper is SILVER! Worth more than the Goose! Bram says the reeve looks after everything the church owns. So... is it me, or is the reeve a bit suspicious? I will stay down here by the door and watch the lane, unless somebody is hurt."
Oatcake: "(Tansy) Aldric, take my rope up with you and tie it off at the top. And a silver clapper? Somebody has nicked your dinner gong, village."
Figroll: "'Silver clapper, reeve holds the keys, boots heading off angry. I've seen this tavern tale before.' Aldric clanks up first, shield on his back, and ties his rope off at the top for the others."
Figroll: Aldric flips JS: 11+6 = 17, succeeds. Suits: S.
Oatcake: Tansy flips QH 6H (Luck +1): 12+1 = 13, succeeds. Suits: H H.
---
(said)
```

### 13

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk All up, no broken shins. The great bell hangs over you, and something is tied in its mouth. Tansy, now flip Craft or Academics against 11. Anybody else can support with a flip of their own against 11." "wait" "wait"
```

```text
[GM, call 11 of 100]
--- while you were busy ---
Figroll: "From the top, rope tied off: 'Up you come, brewer.' Aldric gets a shoulder under the bell and tips it so Tansy can see the clapper without it landing on her."
Figroll: Aldric flips 4C: 4+6 = 10, fails. Suits: C.
Oatcake: "(Tansy, torch up, tongue out) Let me see what's tied in your mouth, old girl."
Oatcake: Tansy flips 4S: 4+3 = 7, fails. Suits: S.
---
(said)
```

### 14

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Tansy, the torch spits and you cannot say what metal it is, but it plainly does not match: a dull, lumpy clapper on a brand new loop, hanging where the wear marks are a different shape. You were right, somebody has nicked your dinner gong. Aldric, lovely shoulder work, no help at all." "talk So, from the top of the tower you can see one lit window: the reeve, Halloran. The fell road runs off into the dark pines. Knock on his door, or something else?" "track Pressure 0" "say The bell page was good: a miss still gives the clue, so nobody stalled." "wait" "wait" "wait"
```

```text
[GM, call 12 of 100]
--- while you were busy ---
Snap: "Wren unrolls her tinker's kit and helps Tansy with whatever's tied in there: hold the light on the knots and work them loose without snapping anything, because knots and little fiddly fastenings are her whole evening."
Snap: Wren flips QC: 12+4 = 16, succeeds. Suits: C.
Jaffa: "So the silver one is gone and somebody hung up a fake? Can I knock on the reeve's door? I will be all sweet, say I am collecting requests for tonight, and ask him when he last saw the bell. Aldric, stand behind me looking big in case I mess it up. Wren, maybe you peek round the back?"
---
(said)
(said)
Pressure: 0
(noted)
```

### 15

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Wren works the knots loose and it comes down in her hands: plain lead, freshly cast, hung to look right from below. No rust, no wear. Somebody swapped the silver one out." "scene Halloran's house: one lit window, a tired decent man at the door, and behind him his clerk Miss Tally holding a ledger, with mud and pine needles all over her boots. He says it is a private matter and wishes you good night." "talk This is a social encounter. Difficulty 12, you need 3 successes, Extra Successes count. Each time somebody speaks up, flip Persuasion, Presence or Rapport. Kind words or showing him you know about the clapper give Good Luck. You can Support with any sensible skill against 11. Pressure hands you Bad Luck, so mind your manners. Who speaks first? Anyone round the back?" "wait" "wait" "wait"
```

```text
[GM, call 13 of 100]
--- while you were busy ---
Figroll: "'Lumpy clapper on a new loop. Somebody swapped the silver, and the man who minds the church's things is sat up with a candle.' Aldric rubs his shoulder. 'Osk can wait till we know what he's chasing. We knock on Halloran. You lot be clever, and if he gets slippery I'll call him a thief to his face in front of his own doorstep and make him answer it.'"
Snap: "Wren: that's a swap, not a theft in a hurry. Somebody had time to make a new loop. Plan: you lot knock on the reeve's front door and be loud. While he's busy, I slip round the back, peek in that window and let myself in to find a silver clapper or the receipt for one. Aldric, keep him talking. Bramble, sing if it goes wrong."
Oatcake: "(Tansy) Somebody swapped the silver for scrap on a new loop. Wren, can you help me unhook the fake? I want to plonk it on the reeve's table and watch his face. Osk went furious up the fell road, though. If the reeve squirms we go after him with torches."
---
(said)
(said)
(said)
```

### 16

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Yes, the lead clapper comes with you, and putting it on his table counts as showing him you know: Good Luck for whoever speaks while it sits there. Wren, round the back it is: flip Stealth against 11. Inside, anyone talking, flip Persuasion, Presence or Rapport as you say your piece." "say Made up: Wren burgling the reeve's back room during the talk. Stealth 11 (Ordinary), flat number since I have no scores for Halloran. The adventure has nothing about searching his house." "wait" "wait" "wait"
```

```text
[GM, call 14 of 100]
--- while you were busy ---
Snap: "Wren, low, before anyone knocks twice: look at the clerk's boots. Mud and pine needles, that's the fell road, tonight. She's your pressure point, be kind to her. I'm going round the back to get in quietly and find a silver clapper, or any paper about selling one, or somewhere a good coat's been paid."
Snap: (to GM) "Wren slips round the back to get in without being heard and look for the clapper or paperwork. Can I, and what do I flip? Would the boots count as showing what we know if someone mentions them?"
Oatcake: "(Tansy, quietly to the others) Look at Tally's boots. Mud and pine needles, and the pines are up the fell road. (to Halloran, kind, cradling the lead lump in a cloth) Sir, you look worn out. We found this hanging in your bell. We are not here to shame anybody. We think Osk is out in the cold over it, and we want him home. Will you let us help?"
Oatcake: Tansy flips 10C JH (Luck +1): 11+2 = 13, succeeds. Suits: C H.
Figroll: "Low, to Bramble: 'You've got this. Look at the clerk's boots, pine needles. She's been up the fell road.' Then Aldric fills the doorway behind her, friendly as a closed gate, to back up her question."
Figroll: Aldric flips JH: 11+6 = 17, succeeds. Suits: H.
Jaffa: "Bramble gives her warmest smile. Evening, reeve, sorry to bother you, you look worn out. We are not here to shame anybody. We have been up the tower, we know the clapper up there is lead, and Osk is out on the fell in the cold because of it. We want to help you put it right before it gets worse. Can we come in?"
Jaffa: Bramble flips JD 3D (Luck +1): 11+5 = 16, succeeds. Suits: D D.
---
(said)
(noted)
```

### 17

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Halloran looks at the lead lump in Tansy's cloth for a long time, and then at Bramble, and his door opens wider instead of closing. Miss Tally snaps her ledger shut: It is LATE, sir, and these are tavern people who have been drinking. That is Pressure 1, so Bad Luck on the next checks in here. You have 2 of 3. One more. Somebody finish him, or deal with her." "track Reeve +2" "track Pressure +1" "talk Wren, your Stealth flip against 11 is still to come." "wait" "wait" "wait"
```

```text
[GM, call 15 of 100]
--- while you were busy ---
Snap: Wren flips 6H: 6+6 = 12, succeeds. Suits: H.
Oatcake: "(Tansy, to the party) One more push. Aldric, your go if you want it. Ask Miss Tally nicely what grows on her boots."
Snap: "Me: Wren's in. Soft feet straight to wherever the reeve keeps the church things: strongbox, desk, the clerk's coat and satchel. She's after the silver, a bill of sale, or Tally's writing next to a silver weight. Locks are no trouble, a hairpin will do."
Jaffa: "Bramble turns to the clerk, soft. Miss Tally, I have had one ale, promise. You have walked a long way tonight, there are pine needles all over your boots. Are you frightened of somebody? The woman in the good coat? If you are, you do not have to carry it on your own. We can help you both. (GM, one success to go, is it my turn?)"
Jaffa: Bramble flips 4S: 4+5 = 9, fails. Suits: S.
Figroll: "Aldric, not loud, very clear, so the reeve hears every word: 'Drinking, yes. Still sober enough to see pine needles. Those are fell road boots, Miss Tally, and your ledger never left your arm. Tell him where you walked tonight, or stand there and let him wonder.' I'm calling her out: she has to answer me, back down, or lose face in front of her boss."
Figroll: (to GM) "That's my Challenge Technique, the outside-a-fight bit: Presence against Miss Tally's Mental Defense. Does the lead clapper's Good Luck count for me, against the Bad Luck from Pressure? What do I flip?"
---
(said)
Reeve: 2
Pressure: 1
(said)
```

### 18

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Bramble, Miss Tally goes stiff as a poker and says her boots are her own business. No success, but the reeve glanced at those boots. Aldric: yes, challenge her. Flip Presence against 11. The clapper gives Good Luck, Pressure gives Bad Luck, they cancel, so one plain flip. If it lands she must answer in front of him, and that will be your third success." "talk Wren, you are in the back room, quiet as snow. Flip Awareness against 11 to turn up paper before anyone notices the draught." "say Challenge outside a fight was a lovely fit here. The book did not say whether it counts toward the encounter successes, or whether calling out the clerk adds Pressure. I ruled it counts and adds none. Also Miss Tally has no written Mental Defense." "wait" "wait" "wait"
```

```text
[GM, call 16 of 100]
--- while you were busy ---
Jaffa: Bramble plays QS over 4S on Bramble's flip: 12+5 = 17, succeeds. Suits: S S.
Figroll: Aldric uses Challenge
Figroll: Aldric flips 2H: 2+6 = 8, fails. Suits: H.
Snap: Wren flips 4D: 4+3 = 7, fails. Suits: D.
Jaffa: (to GM) "Sorry, newbie question: I played a queen over my 4 after you spoke, so it came to 17 against 12. Does that count as the third success, or was it too late to swap?"
Snap: Wren plays 9H over 4D on Wren's flip: 9+3 = 12, succeeds. Suits: D H.
---
(said)
(said)
(noted)
```

### 19

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Jaffa, not too late at all: you can swap a card in after any flip. 17, that is your third success. Aldric, Miss Tally just looks at you, unbothered, but it no longer matters. Halloran sags into his chair. Wren, in the back room you find a bill of sale: one silver clapper, 60 Gold, to a dealer called Quince, in Tally's neat writing." "track Reeve 3" "talk Halloran says: The village owes more than it has. I sold it to Quince. She is at the old ice house by the tarn till the snow clears. Osk must have gone after her. Here is the 12 Gold I have left. Please bring him back." "scene The fell road starts behind the church. Up through black pines, then open hillside in the snow. It is night. Osk has been gone three days." "talk Go now, or sleep at the Goose and go in the morning? If now: it is two legs. Each leg, everyone picks ONE thing and flips once. Scout: Survival 11. Search for firewood or shelter: Survival 14. Stealth: everyone together, 11. Or anything else that makes sense: tell me what." "wait" "wait" "wait" "wait"
```

```text
[GM, call 17 of 100]
--- while you were busy ---
Figroll: (to GM) "I tried to put my 10H over my failed 2H on the Challenge and the table said 2H is not one of the flipped cards, I think because Wren flipped in between. That makes 10+6 = 16 against 11. Can you honour it, or is it gone?"
---
(said)
Reeve: 3
(said)
(said)
(said)
```

### 20

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "discard Aldric 10H" "talk Honoured, Aldric, and your 10H is spent. 16 lands: Miss Tally has to answer. In front of her boss she admits she walked to the ice house tonight to warn Quince that somebody might come asking. Halloran did not know. Quince will have heard: expect her to be on her guard." "say Bug-ish: Aldric could not swap onto his earlier flip once someone else had flipped, though the house ruling says after any flip. I honoured it by hand. Also a late success had to carry a cost or a payoff, so I made up that Tally had warned Quince." "talk So, the hill. Now or morning, and what does each of you do on the first leg?" "wait" "wait" "wait" "wait"
```

```text
[GM, call 18 of 100]
--- while you were busy ---
Figroll: "Aldric weighs the reeve's 12 Gold, then sighs like it physically hurts him to leave a warm inn. 'Three nights out. We go now. I've got two bottles, two healing draughts, rope and a bedroll, and the old man gets first call on all of it. Keep the coins for Quince, we may be buying a clapper back.' Looks at Tally. 'And she stays where you can see her, reeve.'"
Snap: "Wren comes out the front door holding the bill of sale. 60 Gold, to Quince, at the old ice house by the tarn. Nice handwriting, Miss Tally. (to the party) I hate night odds, but Osk has had three days in snow and I've a hand full of good cards today. Go now. I vote we move quiet, and someone who knows fires picks us a shelter spot."
Jaffa: "I vote we go NOW, he has been out three days. I did it! Sorry. Quick stop at the Goose first for hot soup and blankets. On the way up, Bramble sings the goat song loudly so Osk can hear it and call back, and so nobody gets glum. Unless we are sneaking, then she hushes. What do you all think?"
Oatcake: "(Tansy) Now. Three days in snow is too long for a furious old man. Before we go I want a kettle of something hot: my mess kit, my firestarter and some of my medicinal herbs, a warming brew in the waterskin for us and for Osk. That's my one thing on the climb. And I'd like a few bottles of the Goose's strongest, for reasons. Halloran, you're coming clean to the village after."
Oatcake: (to GM) "Can my one thing be brewing a warming herbal draught for the road and for Osk (Mixology or Medicine), using some of my 9 herbs? Also, does sleeping give our cards back, or only a new day?"
---
Aldric discards 10H
(said)
(noted)
(said)
```

### 21

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Going now, then, with soup and blankets from the Goose. Tansy: yes, a warming draught is your leg action, flip Mixology against 11. Cards only come back with a full night of sleep, so spend with care." "scene Leg one, the gully. The path is a ribbon of ice between black pines, with prints in it that you cannot read without looking." "talk Each of you, one action for this leg, one flip. Aldric, Wren, Bramble: Scout (Survival 11), Search for shelter or firewood (Survival 14), Stealth (only counts if at least half of you sneak), or your own idea. Fair warning, Bramble: you cannot both bellow the goat song and creep." "say Made up: a warming brew as a leg action, Mixology 11, using herbs. Felt natural. The adventure hints at it but gives no number." "wait" "wait" "wait" "wait"
```

```text
[GM, call 19 of 100]
--- while you were busy ---
Jaffa: "My thing for the first leg: get supplies first, soup and blankets from the Goose since they like me now. Then as we walk I sing loud to call Osk, listening for him between verses. If Wren really wants quiet, I will help scout instead. GM, which works?"
Snap: "Wren: my one thing each leg is ranging ahead with no lantern, following Osk's long strides and watching for Quince's friends before they see us. Stealth if you'll allow it, and on the second leg I want to get up high near the ice house with the bow. Bramble, sing on the way down, not up. Tansy, brew."
Figroll: "'Quince knows we're coming, then. Three hard friends in the dark.' Aldric's one thing on the first leg: walk in front, break the snow so the small ones don't flounder, shield up, ears open for an ambush."
Oatcake: Tansy flips 7S: 7+6 = 13, succeeds. Suits: S.
Oatcake: "(Tansy, waterskin steaming) Drink, everyone. Tastes like a hedge but it works. Osk gets the rest."
Figroll: (to GM) "My own idea for leg one: break trail through the gully and steady people on the ice, so nobody falls or gets exhausted. Athletics at 6? If so is it against 11? If you'd rather I keep watch, that's Awareness at 4."
Snap: (to GM) "Wren's leg action is reading the prints as she goes, to see where Osk went and whether anyone followed or is waiting. Can I use Awareness for that instead of Survival, or is it Scout with Survival?"
Jaffa: "OK, no goat. Bramble zips her lips, holds the soup, and reads the footprints by the path for Osk: which way, and is anyone else following him. I will save the singing for when we want to be heard."
Jaffa: Bramble flips 10C: 10+3 = 13, succeeds. Suits: C.
---
(said)
(said)
(said)
(noted)
```

### 22

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Bramble, you read it well: one set of boots going up and none coming back, and an easy way round the ice along the left bank, so nobody has to roll for falling. Tansy, the draught is good: Good Luck for everybody against the wind on leg two. Aldric, breaking trail: yes, Athletics against 11. Wren, yes, Awareness against 11 to read the prints and spot a watcher." "say Made up: Aldric breaking trail (Athletics 11) and Wren reading prints with Awareness in place of Survival. Problem: the Scout success already covers the gully, so the other three flips on leg one have little riding on them." "wait" "wait" "wait"
```

```text
[GM, call 20 of 100]
--- while you were busy ---
Snap: Wren flips 9S: 9+3 = 12, succeeds with 1 Extra Success. Suits: S.
Figroll: "Aldric shoulders into the drifts, grumbling about what a warm bar costs a man."
Figroll: Aldric flips 3C: 3+6 = 9, fails. Suits: C.
---
(said)
(noted)
```

### 23

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Wren: Miss Tally's small prints went up and came back tonight, and past the trees you catch a smear of chimney smoke by the tarn. No watcher outside. Too cold for one. Aldric, you flounder, swear, and break about four yards of trail." "scene Leg two, the open hillside. The pines end and the wind comes across the snow like a thrown plank. Far off, one lamp behind a shutter by a frozen tarn." "talk Everyone flips Resilience against 11, with Good Luck from Tansy's draught. Then one action each: Stealth together against 11 if you want to arrive unseen, or Scout, Search, or your own idea." "wait" "wait" "wait" "wait"
```

```text
[GM, call 21 of 100]
--- while you were busy ---
Oatcake: Tansy flips 4C AH (Luck +1): 4+3 = 7, fails. Suits: C H.
Snap: Wren flips 5D 5C (Luck +1): 5+2 = 7, fails. Suits: D C.
Snap: "Wren points at the lamp: that's her. No watcher outside, too cold. Tally's prints went up and back, so they're expecting somebody, but not somebody quiet. Lantern out, mouths shut, everyone step where I step."
Snap: Wren flips 5S: 5+6 = 11, succeeds. Suits: S.
Jaffa: Bramble flips AS 4H (Luck +1): 4+3 = 7, fails. Suits: S H.
Jaffa: "Are we all sneaking? I will sneak if you do. Tiny sneaky tavern singer, lute wrapped in a blanket so it does not twang."
Jaffa: Bramble flips 7C: 7+1 = 8, fails. Suits: C.
Figroll: "Through chattering teeth: 'Listen. She knows somebody's coming, and I clank. So let her hear me. I stroll up to the front door like a tired traveller with two bottles, and Wren goes up the back with the bow while they're looking at me. Somebody who can talk, come with me.'"
---
(said)
(said)
(said)
```

### 24

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Three sevens: Tansy, Wren and Bramble arrive Slowed twice unless a card from your hand saves you. Aldric, you still owe a Resilience flip. Stealth: only Wren made it, so as a group you are heard, but Wren alone can still slip round unseen." "scene The ice house: a round stone hut half dug into the hill, smoke from the chimney, lamp at the far end. The nearer door is the old one, for bringing in ice. Low voices inside." "talk Aldric, your plan puts you and your clanking at the far door and Wren creeping round. Who goes where? The near door is closer and dark. If you go to it, say how: and tell me if you look before you touch." "wait" "wait" "wait" "wait"
```

```text
[GM, call 22 of 100]
--- while you were busy ---
Oatcake: Tansy flips 6S: 6+5 = 11, succeeds. Suits: S.
Oatcake: "(Tansy) Good plan. Aldric and Bramble at the front as tired travellers. I go round the back with Wren, a bottle warming in my coat. No fire unless they start it, I do not want to cook Osk or the silver."
Oatcake: (to GM) "May I put my 9H over my Resilience 4C (9+3=12) to shake off the Slowed? The table refuses because others flipped after me. If it is fine, please spend the card for me."
Oatcake: "(Tansy) Near door for me. I look before I touch: frost on the handle, a wire, a bucket, light through the planks, who is talking. Then I listen."
Figroll: (to GM) "I did flip Resilience: a 3, total 9, failed. I'll take the Slowed rather than spend a card."
Figroll: "'Far door. I knock like I own the hill, two bottles up where they can see them, shield on my back but loose. Bramble, you're my niece. Don't sing till I cough.' Aldric takes a proper look at the door and the snow round it before he touches anything, then knocks."
---
(said)
(said)
(said)
```

### 25

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "discard Tansy 9H" "talk Done, Tansy, 9H spent and you shrug off the cold. Aldric, noted, you keep your card and your chattering teeth. Tansy, you look before you touch: flip Awareness against 11 at the near door. Wren, you are with her: flip it too, either of you spotting it counts." "talk Aldric and Bramble: you knock, bottles high. The door is opened by a very big man with a kind face and a club already in his hand. He was expecting somebody. Evening, he says. You from the village? Say your piece: lying to him is a flip of Masquerade or Persuasion against 11." "wait" "wait" "wait" "wait"
```

```text
[GM, call 23 of 100]
--- while you were busy ---
Snap: (to GM) "Can you spend my QH over my 5 on the Resilience flip (2+12=14) so Wren is not Slowed? The table refuses because other flips came after."
Snap: "Wren: Aldric's plan, I like it. You two clank up to the far door, I take the near one. I look first: frame, hinges, snow at the foot, for a wire, a bell or a bucket. Then an eye to the crack to count heads and find the silver. Nothing gets touched till I've looked."
Jaffa: "(GM, my Resilience 4 was a fail too and the table will not let me swap now. Can I still spend my 9C on it, 12 against 11? If not, I will just be slow.) And to the others: front door with Aldric! I am the niece. Can we peek through the shutter first to count heads and look for Osk?"
Snap: Wren flips 2D: 2+3 = 5, fails. Suits: D.
Oatcake: Tansy flips 6D: 6+3 = 9, fails. Suits: D.
Oatcake: Tansy plays 10S over 6D on Tansy's flip: 10+3 = 13, succeeds with 1 Extra Success. Suits: D S.
Figroll: "Aldric holds up both bottles. 'Not from the village. I'm hired, same as you, and I'd bet just as badly. No lies: we've come for an old man called Osk, and we know about the sixty gold. None of that needs a club. Has he eaten? Let us in and we'll drink while your boss and ours argue money.' I'm trying to talk him, sellsword to sellsword, into letting us in without a fight."
---
Tansy discards 9H
(said)
(said)
```

### 26

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "discard Wren QH" "discard Bramble 9C" "talk Both saved, cards spent: Wren and Bramble are warm and quick again. Tansy, with a card to spare you see it: a little bell on a thread behind the near door. Through the planks, a dark room, stacked ice, and somebody groaning low. Wren, Craft against 9 to still that bell, then the lock is Craft 11, Good Luck for your tools." "talk Aldric, honesty and two bottles: flip Presence against 11 with Good Luck." "say Made up: talking past Hob at the door, Presence 11 with Good Luck for honesty. Nothing in the pages covers knocking on the door, only Quince herself. Also late card swaps refused by the table again, three times now." "wait" "wait" "wait" "wait"
```

```text
[GM, call 24 of 100]
--- while you were busy ---
Jaffa: "Bramble does not lie, she is bad at it. Evening! I am a singer, this is my grumpy uncle, we have come up from the Goose, we are freezing, and we are worried about an old man called Osk. Nobody has to get clubbed. Can we warm our hands? I will pay for it with a song, you look like you have been stuck in a hut with the same jokes for three days. (GM, I want to get him friendly. Which do I flip?)"
Figroll: Aldric flips 6C 9C (Luck +1): 9+6 = 15, succeeds. Suits: C C.
Snap: Wren flips JC: 11+4 = 15, succeeds. Suits: C.
Jaffa: "And I am backing up uncle: soft little tune on the lute, something from home, so the big man feels friendly and not clubby. Can that support Aldric with Performance?"
Jaffa: Bramble flips 7D 8C (Luck +1): 8+6 = 14, succeeds. Suits: D C.
Oatcake: "(Tansy, breath of a whisper) Bell on a thread behind the door, Wren. Somebody is groaning in there. Still that and get me to him, I have herbs."
Snap: Wren flips 6S 10H (Luck +1): 10+4 = 14, succeeds. Suits: S H.
---
Wren discards QH
Bramble discards 9C
(said)
(said)
(noted)
```

### 27

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Hob listens to the lute, looks at the bottles, and says: I have not been home since autumn. Come in, then. Bell stilled and lock open at the back too: not a sound." "scene Far end: warm stove, a card game on a table, two bored cousins, a bed with a strongbox under it, and Quince in a very good coat. Near end: a dark ice room, straw on the floor, blocks stacked to the roof, a groan from below." "talk Tansy and Wren: before you step, flip Awareness against 11 to read that floor, and tell me who walks first. Aldric and Bramble: Quince does not stand up. My clerk friend said somebody might come, she says. You drink, you talk, or you leave. Do you bring up Osk?" "track Quince 0" "track Pressure 0" "wait" "wait" "wait" "wait"
```

```text
[GM, call 25 of 100]
--- while you were busy ---
Snap: "Wren wraps a finger round the bell's little tongue, snips the thread, turns the lock with a hairpin and eases the door. (breath) Tansy, in. Go to whoever's groaning. I'm staying in the dark with an arrow on the string, finding the silver and watching the lamp end."
Oatcake: Tansy flips 9S: 9+3 = 12, succeeds with 1 Extra Success. Suits: S.
Snap: "Wren goes first: lightest feet, best balance."
Snap: Wren flips 2C: 2+3 = 5, fails. Suits: C.
Jaffa: "Bramble pulls up a stool. Yes please, we drink AND we talk. Lovely coat. We did bring up Osk, sorry. He is an old man who loves a bell more than anything, three nights in this cold. We do not want a fight, we want him home. Is he here? (GM, shall I flip Rapport?)"
Oatcake: "(Tansy) I go first, I have the herbs. Testing each plank of floor with my toe, heading for the groan."
---
(said)
(said)
(said)
Quince: 0
Pressure: 0
```

### 28

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Tansy, you spot the straw sagging in the middle and hiss at Wren before her light feet find it. You skirt round. Osk is three metres down in the drain, blue lips, broken ankle, still furious. Getting down and back with your rope is Athletics against 8, then Medicine 11 on him. Wren can haul on the rope." "talk Bramble: Quince goes very still. Here? A man? She did not know. It bothers her. But she paid sixty, and she has the paper. This is it: difficulty 13, 3 successes. Flip Rapport. Offer something, gold or a good story, or get Osk up where she can see him, and you get Good Luck." "wait" "wait" "wait" "wait"
```

```text
[GM, call 26 of 100]
--- while you were busy ---
Figroll: "Aldric kicks a stool out, sits, and pours her the first one. 'Drink and talk. Yes, we bring up Osk: old man, three days gone, and I don't think he walked past a warm stove. I'd like him home. The bell comes second: the reeve sold what was never his, so you bought trouble. We can take it off your hands for a fair price before the thaw brings the whole village up here.' Bramble, niece, jump in."
Oatcake: "(Tansy) Osk, you stubborn goat, hang on. Wren, take the rope end and haul when I shout. Coming down."
Oatcake: Tansy flips 3S: 3+1 = 4, fails. Suits: S.
Figroll: "Aldric counts it onto the table slowly. 'Twelve from the reeve. Eight of mine, which were meant for beer, so understand what this is costing me. Twenty now, the rest as a written debt from the village. Against that: a paper from a man with no right to sell, and an old bloke with a broken leg in your own drain who'd make a very ugly story in any market you try to sell that silver.'"
Figroll: (to GM) "Do I flip for that? Presence vs 13, with Good Luck for offering gold?"
---
(said)
(said)
```

### 29

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk Yes, Aldric: Presence against 13, with Good Luck for the gold on the table. Bramble, your Rapport against 13 too, with the same Good Luck." "damage Tansy 2 physical" "talk Tansy, the rope slithers through your hands and you arrive faster than planned: that stung. But you are beside Osk. Flip Medicine against 11 on that ankle and those blue lips. Wren, can flip anything sensible against 11 to support you, or haul." "wait" "wait" "wait" "wait"
```

```text
[GM, call 27 of 100]
--- while you were busy ---
Snap: "Wren rigs the climber's kit round an ice block, clips Tansy on, and takes the strain so the brewer only has to think about ankles. Once he's up, we walk him into the lamplight where Quince has to look at him."
Snap: Wren flips 3H: 3+1 = 4, fails. Suits: H.
Jaffa: "Then here is a story. There was a village that could not pay its debts, so the reeve quietly sold its voice. Now nobody knows when to come in from the snow, and the man who rang it walked out alone to get it back. You are not the villain in that song yet, Quince. I will put my own fifteen gold in with the reeve's twelve, and I would love to sing about the lady in the good coat who gave a bell back."
Jaffa: Bramble flips JS 2D (Luck +1): 11+5 = 16, succeeds. Suits: S D.
Figroll: Aldric flips 3H 9D (Luck +1): 9+6 = 15, succeeds with 1 Extra Success. Suits: H D.
Oatcake: Tansy flips 10D: 10+6 = 16, succeeds. Suits: D.
---
(said)
Tansy takes 2 physical damage, loses 1 Health: Shallow 4, Deep 5 (Resist 1)
(said)
```

### 30

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "track Quince 3" "talk Three successes. Tansy gets Osk splinted and pink again, Hob comes through and hauls him up like a sack of malt, and Osk says STRONGBOX before he says thank you. Quince sees him, and that settles it. She takes the 12 and Aldric's 8, pushes Bramble's 15 back across the table for one good verse, and slides the silver clapper out from under the bed. She keeps the paper." "scene Morning, Low Hallow. The snow has stopped. Osk sits on a sledge at the foot of the tower, ankle splinted, directing everybody, with the silver clapper in his lap. The whole Goose has turned out." "talk Osk tells you how to hang it, so no flip needed. Two things to tell me: who rings it? And what do you tell the village about Halloran? No right answer." "say Quince fell in one round: two flips, 3 successes, Good Luck from the gold. Very satisfying, but she never pushed back and Pressure never came up." "wait" "wait" "wait" "wait" "wait"
```

```text
[GM, call 28 of 100]
--- while you were busy ---
Snap: "(whispered down the drain) Tansy, get the warm stuff in him, I've got the rope and I'm not letting go twice. (Then to the lamp end, calling) Quince! There's a man down your drain. We're bringing him up. You'll want to see him."
Oatcake: "(Tansy, splinting with a torch stick and strapping) Osk, ankle's set, drink this, it tastes of hedge. Your clapper's being haggled for right now, so be furious politely. (up the hole) Haul him up, Wren! Let her see him."
Oatcake: Tansy flips AD: 1+1 = 2, fails. Suits: D.
Oatcake: "(Tansy) Osk rings it, sat on a chair, with me holding him up if he wobbles. About Halloran, I say tell them the truth, but let him say it himself. He gave his last 12 Gold to get Osk back. Then the village sorts the debt together. I will brew something for them to sell. What does everyone think?"
Snap: "Wren: Osk rings it, sat down if he has to. It's the only bet in this village I'd take. About Halloran: tell them the truth, all of it, and let him say it himself. He sold it because they owe money, and that debt's still here tomorrow. Also somebody owes Aldric eight gold and he will not shut up about it."
Figroll: "'Osk rings it. I'll haul while he shouts at me about my timing. As for Halloran: he tells them himself, today, with me stood next to him. Twelve gold was all he had and he gave it up, say that too. And somebody owes me eight gold of beer.'"
Jaffa: "Osk rings it, obviously, we carry him up, and we all get a hand on the rope. About Halloran: I think he should tell them himself and we stand next to him. He did it because the village was broke, not to get rich. And Quince gets her verse. It rhymes coat with goat, I am sorry."
---
Quince: 3
(said)
(said)
(said)
(noted)
```

### 31

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "talk You all agree, which never happens. Osk rings it from a chair, Tansy at his elbow and Aldric hauling and being told his timing is terrible. The whole valley hears it. Halloran stands up in front of the Goose with you beside him and tells them all of it, the debt and the sale and the last 12 Gold. It is quiet for a long moment. Then somebody asks him what exactly they owe, and pulls out a chair." "talk A hat goes round: 5 Gold each, supper, beds, and you drink free here, which Bramble has already taken as read. Aldric is still three Gold down on the night and intends to mention it for years. Quince gets her verse. It rhymes coat with goat. Thank you all, and Jaffa, you were great for a first time. What was your favourite bit, and what dragged?" "wait" "wait" "wait"
```

```text
[GM, call 29 of 100]
--- while you were busy ---
Oatcake: "My favourite: the lead clapper on the reeve's table next to Tally's muddy boots, and finding the bell on a thread behind the door. What dragged: card swaps vanishing once someone else flipped. Lovely night, thank you GM. Jaffa, the goat rhyme is a crime, keep it."
Figroll: "(Figroll, as me) Favourite: calling Tally out about her boots in front of her boss, and Jaffa's goat. Dragged: the hill, where it was mostly everybody flipping to not be cold. Three gold, by the way."
Snap: "Favourite: snipping the bell thread and turning that lock with a hairpin, then finding Tally's neat writing with a 60 on it. Dragged: the climbing flips on the stairs. Great first night, Jaffa."
Jaffa: "Thank you, I was so nervous! Favourite was the goat song getting the whole Goose banging mugs, and playing a queen to crack the reeve. Slowest was the walk up the hill, lots of flips for cold and footprints. And Aldric, I will sing you the eight gold."
---
(said)
(said)
```

### 32

```text
cd /home/user/biscuit/projects/flagonquest/table; T=/tmp/claude-0/s/136320117975/scratchpad/bell; python3 table.py $T GM "finish Osk is home, the silver bell rings over Low Hallow again, Halloran told the village himself, and Quince got a verse."
```

```text
[GM, call 30 of 100]
THE FIGHT IS OVER. Osk is home, the silver bell rings over Low Hallow again, Halloran told the village himself, and Quince got a verse.
```

## Said

**Report**

The night finished at call 30 of 100, with no fight. Osk is home and the silver bell rings again.

**1. Scenes**
- **Goose:** all three facts in one round, mostly from Bramble's song.
- **Tower:** they found the lead clapper.
- **Reeve:** won 3 of 3. Wren burgled the bill of sale meanwhile.
- **Hill:** they arrived cold, and only Wren sneaked successfully.
- **Ice house:** bell snipped, honest talk past Hob, Osk treated.
- **Quince:** won in one round.
- **Bell:** Osk rang it, and Halloran confessed.

**2. Made-up checks**

| Check | Skill and difficulty | Feel |
|---|---|---|
| Aldric's free round | Presence 11 | Good |
| Tansy's beer talk (Good Luck) | Persuasion 11 | Good |
| Wren sneaking in, then searching | Stealth 11, Awareness 11 | Good, a bit easy |
| Calling out Tally | Presence 11 | Great |
| Warming brew | Mixology 11 | Great |
| Breaking trail | Athletics 11 | Pointless |
| Reading prints | Awareness 11 | Fine |
| Talking past Hob | Presence 11 | Good |

**3. Social:** Successes helped. Pressure reached 1 and added a little tension at the reeve's, none with Quince. Her offers piled up so fast she never pushed back.

**4. Travel:** Weak. One Scout success cancelled the gully's danger. Slowed meant nothing without a fight. Players named the hill as dragging.

**5. Gaps**
- Defences for Halloran, Tally, the innkeeper and Hob are missing, though Difficulties says they're written down.
- Nothing covers searching Halloran's house or knocking at Quince's door.
- Does Challenge count toward successes? I said yes.
- Late card swaps were refused after someone else flipped. I spent those cards by hand.
- I invented Tally warning Quince.
- Tansy's fall damage was reduced by Resist, which may be wrong.

**6. Characters:** All four had plenty. Aldric had the fewest strengths outside talking and climbing, but his Challenge and bluntness carried scenes. Wren and Tansy shone at the ice house. It was fun to run, especially when the players built on each other.

**Drawing**

```
                 THE EVIDENCE

          .-------------------------.
          |   HALLORAN      TALLY   |
          |    (-_-;)       (>_>)   |
          |     /|\      [ledger]   |
          |     / \          / \    |
          |                 #^ ^#   |  <- pine needles
          '-------------------------'
                    ___
                   (___)   <- one lead clapper,
              ======================   on a cloth
                ||              ||
```
*Tansy set the fake on the reeve's step while everyone stared at his clerk's boots. He opened the door wider instead of shutting it.*

**Notes for next time**
- Give travel failures something to bite on besides Slowed.
- Have Quince counter-offer before she gives in.
- Say every made-up ruling as it happens. I missed a few.

**Journal:** I expected the talking to drag, but the hill did. The goat song was the best thing at the table.
