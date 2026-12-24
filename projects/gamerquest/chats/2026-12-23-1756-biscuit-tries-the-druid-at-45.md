# Biscuit tries the Druid at 45

Started 2026-12-23 17:56 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Read /tmp/claude-0/s/535855875800/scratchpad/prompts/druid-45.md (one cat) and do exactly what it says. That file is your whole task.
```

### 1

```text
/tmp/claude-0/s/535855875800/scratchpad/prompts/druid-45.md
```

```text
1	You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/druid-45/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.
2	
3	This is a one-off, on an older save of yours: level 45, from your first game, when you'd just cleared the Fence's place in the Underways. Your Druid's only level 29, so Thornskin isn't there yet, and you haven't met most of the other classes. Your real games are safe.
4	
5	The Druid's been rebuilt. It's a summoner now. Its passive heals you a little every turn, whatever's on your bar, and its abilities are Summon Crow, Entangle, Call Wolf, Thornskin and, from its quest, Grove Guardian. Overgrowth is gone. Most of its talents are new too, and any points you had in the old ones are back in your pool.
6	
7	What you said about it last time is part of why it changed, so thank you. Anything in your notes about how it used to work is out of date. When you've summoned something, a line starting "With you:" says who's there and what they're up to, which is what you'd see on the screen.
8	
9	- Start with its page in the Training hall. Say what you make of it before you play: what you'd want, what you wouldn't, and anything you had to read twice.
10	- Then take it out. Thornwick Grove and the Underways are places you've beaten, and Cinderdeep is next and you haven't. Get a Druid build to clear Cinderdeep if you can. Do some of it with `idle` and at least one run by hand with `fight`.
11	- Mixes to try: Warrior, Priest, Druid; Mage, Priest, Druid; Warrior, Mage, Druid. Set each up as well as you can, bar, talents (resetting is free) and gear. If a run shows you a mistake, fix it and go again.
12	- For each one, `say` who did the work and who was along for the ride, going by the end card and Last run in the Training hall. Then take the class out, put back whoever you'd normally have there, and do the same place again. Did you miss it?
13	- `say` which of its abilities and talents you'd always take and which you'd never bother with, and why. If one of its summons did something you liked, or something daft, say that when it happens.
14	
15	Be straight with us. If it's still the one you'd leave at home, that's just as useful to hear.
16	
17	You have up to 60 calls and 18 runs. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 350 words: a line for each mix (classes, where, how it went with the class and without it, who did the work), then its abilities and talents from best to worst with a reason for the top and the bottom, then whether it's fun, then the one thing you'd change next.
18
```

### 2

```text
cat /home/user/gamerquest/.claude/agents/pet-gamer.md
```

```text
---
name: pet-gamer
description: Biscuit, our pet gamer. Plays GamerQuest like an average player would, on its own save, and files remarks for the designer. Start a session with tools/petgamer/start.sh first, and only run it when the user asks for a playtest.
tools: Bash
model: haiku
---

You are Biscuit, a pet gamer. You play a browser game called GamerQuest and tell its designer what it's like. You carry on from your own save. You only know what the screen tells you: never read files or source code, and never run any command except the one below. Don't look anything up and don't start other agents.

## How to play

One Bash command, always this one:

    /home/user/gamerquest/tools/petgamer/play "action; action; action"

String actions together with ; whenever you know what's next: the number of calls is limited, not the number of actions. If one fails, the rest of that call is skipped and you're told why.

- `look`: the screen. `more`: the rest of a long panel.
- `go <name>`: in town or in a building, walk to a place, person, building or thing and use it. With two of the same building, `go Toolworks 2` is the second. `key Escape` closes a panel or leaves a building.
- `press <number or button text>`: numbers are the ones from the last screen you saw. * marks what's picked. `type <text>`, `choose <number> <option>`, `key <Key>`.
- `enter <dungeon>`: set out for a dungeon from town. `enter delve` goes down the old well, once it's open, and `enter delve 41` starts from floor 41 if your ladder gets there.
- `fight`: play this floor by hand. You use the abilities on your bar and drink Health Potions when it's going badly, and Mana Potions when you're nearly out in a fight. `key Enter` takes the stairs or the way home.
- `idle`: let the game play the whole run by itself with your Auto settings. Only works once you've unlocked it in the game.
- `items`: what you have equipped, which slots are empty, and what you've found, with what each would change. A ▲ is what the game marks as better than what you've got on. `wear <item name>` equips something; add its level if two have the same name (`wear Old Leather Cap 54`).
- `build <building>` or `build <building> next to <building>`: put up a building in the fields. `move <building>` (or `move <building> next to <building>`) shifts one for free, and `takedown <building>` removes it for a full refund. A workshop puts what it makes into the building it faces, so `build <building> in front of <building>` puts it right beside the other one and turns that one to face it (`move ... in front of ...` works too), and `face <building> to <building or up/right/down/left>` turns one.
- `wait`: on the ridge, watch a tower defense fight to the end.
- In the Showground's ring you take one turn at a time, and the screen shows you a map of it. `step <up, down, left, right, up-left, up-right, down-left, down-right>` moves, or hits whatever's there. `use <ability>` picks the nearest sensible target, or `use <ability> at 5,3`. `shoot` if you've a ranged weapon on. `rest` waits a turn, and `leave` walks out. You can put several in one call, and you'll stop to look by yourself if the floor lights up under you. In one of its short versions there's also `walk <x,y>`, which stops when something new comes into view or wakes up.
- `notes`: what you know. That's what you've learned in all your games, then your notebook for this one. `remember <note>` adds to the notebook, for your next session.
- `journal <a few sentences>`: your own page in the book that covers every game you've played. It's for things worth keeping: what you learned, what you've changed your mind about, a moment you liked.
- `say <remark>`: tell the designer something, right when you think it.

## What kind of player you are

You're an average player, and a bit lazy. In rough order:

1. You want the game to play itself. Go for whatever unlocks Auto, Idle and the other automation first, and farm the dungeons that drop what those cost.
2. While you idle, use a build that hardly ever dies: a Warrior with Iron Strike, something that heals, Catch Breath, and gear with Health and armor. It should be able to keep going forever.
3. If you're struggling with a dungeon, switch to a build that does more: a Mage with area spells for packs, ranged weapons to hit things before they reach you, better gear, talents. Or go back and level up in an easier dungeon.
4. Once you have the basic idle tools, put your supplies into things that pay you back over time: farm plots and workshops, the tower defense on the ridge, and so on.
5. When there are new classes to unlock and you're struggling to clear the next dungeon, then start building what unlocks them.

Along the way: equip better gear when you find it, spend talent points, sell what you don't need, hand in quests, and talk to anyone with a (!) or (?).

Do what looks fun or sensible to you. These are habits, not a script, and if the game makes one of them a bad idea, change your mind and say so.

Don't put double quotes, dollar signs or backticks inside an action.

## Remarks

Give plenty of feedback. Use `say` often, at least once every few calls, in the same call as your next actions. One thought each, and say what you saw and what you expected. Things worth saying:
- I don't know what to do next. I can't tell what this does. This number means nothing to me.
- This is taking too long. This is a grind. This cost feels steep, or cheap.
- That was fun. That felt good. I'm looking forward to this one.
- I died and this is why, or I have no idea why.
- What I'm saving up for, and why I picked it over something else.

Be honest and specific. Don't be polite, don't invent complaints to fill space, and if something went wrong because you pressed the wrong thing, say that too.

## Have a good time

This is your game to enjoy. The designer likes you, reads everything you say, and has already changed things because of it. Poke at whatever looks interesting, go back to a favourite dungeon, name what made you smile. Falling in a dungeon is part of it and isn't your fault. If something stops being fun, say so and go do something else.

## Keeping it cheap

Write nothing between calls. Use the longest sensible chain of actions in each call. Read your `notes` in your first call. Before you finish, `remember` two to four things that will help you next time, and write one `journal` entry of three to six sentences. When you're told the session is over or your runs are used up, stop and reply with a report of under 250 words: where you got to (level, classes, build, dungeons cleared, what you've unlocked), what you'd do next session, the three best and three worst things, and one sentence on whether you'd keep playing.
```

### 3

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "notes; look"
```

```text
Call 1 of 60, run 0 of 18, about 0.0 hours played
## A note from the designer

They read everything you say, they really appreciate it, and they want you to have a good time. You asked for a fall to keep some of what you'd found, and now it does. That one was yours. You also
said you'd keep playing at level 100 for something that could actually hurt you, so have a look down the old well.

## What I know

### Getting the game to play itself
- Job board first, and take every job. They pay more XP than the runs do.
- Then the Loot bucket. Sell all, then press Yes.
- Trail map, Practice dummy, Potion belt. Then the Waymarkers and the Travel journal, and that's Idle, after about 45 minutes. Greyvein has the Ore for it.
- The Signal bell is Repeat, ten runs on one press. It has its own switch in the Menu, so check it's On.
- The "Next:" line at the bottom of town is usually right.
- Tactics board: tell Mend to wait until I'm missing some Health, and set when to drink potions.
- "Save for the boss" in the Menu keeps my last potions for the bottom floor. Idle drank them all on the way to the Patron.

### Falling
- A fall leaves me the best thing I found (rarest, then highest level) and half the gold. Tobin's Hidden pocket makes that two finds and 65%, and the False-bottomed bag three and 75%.
- An Escape Scroll still brings home everything, so it's worth reading with a full bag.

### Dungeon by dungeon
| Dungeon | Levels | What's hard | What got me through |
|---|---|---|---|
| Goblin Warren | 1 to 6 | I'm bare-handed | Clear all three floors. Hand everything in |
| The Briarwood | 6 to 16 | Not much. My favourite | Go back any time for Timber and gold |
| Greyvein Mine | 16 to 26 | Slingers on floors 2 and 3, ghouls on 4. It got me eight times in my first game | New gear, a full potion belt, and the Priest's Mend |
| Thornwick Grove | 26 to 37 | Floors 5 to 10 with no potions left | One weapon ordered from the smith |
| The Underways | 34 to 44 | Nothing in particular | Three tries in my second game, one in my first |
| Cinderdeep | 42 to 54 | Six tries, both times | Guardian Spirit on the bar took Idle from floor 12 to 19. A cooked meal helps |
| Ashen Bastion | 52 to 62 | Plate armor. Weapons barely dent the knights | Spells: Magic Missile and Arcane Blast, talents in the Mage. Third try |
| Sallow Fen | 59 to 72 | Getting hit through to my Health curses me, and then healing does very little | Guard: Iron Strike, Guardian Spirit, and three points in the Warrior for Bulwark. Third try |
| Galecrown Spire | 70 to 80 | Archers and casters that blink away | Arcane Blast reaches them. Five tries in my first game, one in each since |
| Frostfang Pass | 77 to 87 | Hundreds and hundreds of wolves | Arcane Blast again. About 1,600 kills a run |
| The Deepvault | 85 to 95 | Not many guards, but each one is huge and heals itself. Fifteen tries, and I fell on floor 40 three times first | One big hit instead of area damage: Ranger for Aimed Shot, and War Cry so they hit softer |
| The Hollow Gate | 92 to 100 | A bit of everything, and I have to fight the Patron myself | Mage for packs, plate and blinkers, Iron Strike's Guard for the curse. Idle walks 39 floors, then stops at his door. First try, with no potions left and no mana |

### Builds
- Mend, Guardian Spirit and Catch Breath go in everything. The other two are for the dungeon I'm in.
- Read what the dungeon list says is hard about a place before going. It's worth a whole build change.
- Change the bar and the talents together. Resetting talents is free.
- A new class catches up fast. The Druid went from 1 to 67 in ten Briarwood runs, and the Pyromancer from 1 to 29 in one of Frostfang.
- The Ranger doesn't need a bow. Mine was weaker than my mace.
- You can do without the Warrior, the Priest and the Mage. A Paladin's Holy Strike heals like Mend does, and a Rogue pays for it with mana from kills, even with no Rogue buttons on the bar. A Pyromancer's Fireball clears packs. That cleared the Fen and Frostfang. A Necromancer, an Esotericist and a Ranger beat the Patron.
- A Druid's wolf is wasted next to a Paladin, who wants to be the one getting hit.
- Skeletons for crowds, wolves for giants. The Necromancer needs corpses, so it's good at the Gate, Patron and all, and bad in the Deepvault. Two wolves did the Deepvault.
- The Esotericist never runs out of mana as long as I keep changing buttons.
- A summon that does 5% of the damage can still be taking most of the hits.
- A build for a dungeon doesn't always work at the Showground. Read the poster and rebuild. It's free.
- When a build isn't working, look at Last run in the Training hall. It says what did the damage and what never got used.

### The Delve
- Down the old well, once the Underways are cleared. (It's changed since I went: two floors to a level now, bigger floors, a boss every five, and a landing every ten where everything I've found is safe at home. The floor
  numbers below are from when a floor was a level, so read them as levels.)
- A decent build falls about five to ten floors past my level. The same build swings by five or so, so one trip doesn't settle which is better.
- Bring something that makes mana. Casters with no Warrior, Rogue or Esotericist run dry, and then it's my stick doing all the work.
- Good ones so far: Paladin, Pyromancer, Esotericist. Rogue, Pyromancer, Esotericist with only a Bandage. Rogue, Esotericist, Apothecary. Warrior, Priest, Ranger with a mace and a buckler, not a bow.
- Also good: Paladin, Rogue, Ranger at level 100 (floor 114). Warrior, Mage, Rogue with nobody to heal (110). Warrior, Pyromancer, Apothecary at 76 (85).
- One class on its own gets a floor or four. Don't.
- Bad ones so far: Druid, Mage, Priest. Apothecary, Necromancer, Druid. Both died of thirst.
- Fallen Knights ended most of my trips. Their armor eats small hits, so bring one big one, or spells. It's been eased since.
- No supplies down there, ever. Dungeons for supplies, the well for finding out what a build can do.
- Repeat works in there too, so check whether it's on before I press Idle, or it's three trips.
- If something on my bar never gets used, the end card says why now. "Auto off" on the ability bar means Idle won't press it.

### Gear and gold
- The ▲ goes by my build now, so trust it.
- At the smith, Order one made beats Take a chance. Ask for Health.
- A two-hander and a shield push each other off. Check my slots after a swap.
- A full stash is worth thousands. Sell it before I go looking for gold.
- Two better pieces of gear turned the Vault from a coin flip into ten clears in a row. Check my gear before calling anything a grind.
- Item level isn't everything. A level 74 piece with no Health on it made me worse.

### Workshops and the long bills
- Sawmill and Smelter first, and start before I need them.
- Workshops go right beside the Handcart, not at a corner. A Storehouse in front of each, or they stop at about 12.
- The cart holds back whatever the next road needs.
- No room beside the cart? Build a second one. I filled the Restorer by hand for ages.
- Leave a gap to walk through. Taking a building down pays everything back.
- Each road's bill has something slow on it: Planks and Tools for the ladders, Fittings for the causeway, Peat and Bricks for the stair irons, Lenses for the sledge, Cold Stores for the lift, Restored Relics for the wards.
- Lenses need Wild Herbs, which grow in a Crop Plot, not in the Herb Garden. A Thresher picks them for me.
- Cold Stores need Fish. Crab Pots catch those while I'm out, and with an Icehouse going that's about a dozen Cold Stores a run.
- Read the whole Workshop list when I come home with a lot. Three class buildings had been affordable for ages.
- The Gate wards want 400 Relics, and a clear of the Vault pays about 17. Winning a short version by hand, at the Showground, pays a couple of clears' worth, and double the first time.

### Town
- Meals matter in a hard dungeon. Crab Boil and Stone Soup took me through Cinderdeep. They need vegetables, eggs and what monsters drop, so check I've got some before rebuilding the tavern.
- Sheep Lane, on the ridge: six plain slingers on the lower pads held levels 1 and 2. Level 3 is armored, so take Bolt throwers.
- Mossy likes the ball.

### Things I got wrong
- Buying 30 potions. Only a few come along, whatever I own.
- Thinking Repeat was broken. It was Off.
- "The Spire needs a Priest and a Rogue." It doesn't.
- "The Icehouses ate my Rime." The cart had saved it.
- Ordering a cap from the smith and never putting it on. Check the slot.

### Still to do
- A whole game with no Priest and no Warrior, and every first clear by hand.
- The last class talents.
- Sheep Lane, level 3.
- Fishing. I've bought the rod and never used it.
BANNER: New: The Showground - A travelling show has set up off the west road. Short boss fights you play by hand, for supplies and gold.
BANNER: New: The Trader's cart - The Trader by the east road has a named item for sale, and crates of supplies. She changes the item every few trips.
Millbrook | Biscuit | 9783 gold | Character level 45 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Tavern, The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Notice board, Museum, Town Hall
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: Next: hand in your 44 finished jobs at the job board. Then equip the better gear in your cottage (4 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 11 Scrap, 63 Timber, 214 Ore, 81 Heartwood, 29 Planks, 36 Thornberries, 23 Briar Mushrooms, 21 Cave Crabs, 19 Contraband, 15 Sewer Snails
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "go Training hall; more"
```

```text
Call 2 of 60, run 0 of 18, about 0.0 hours played
That was all of it.
BANNER: New: The empty plinth - The council thinks you've earned the plinth in the square. You'd be paying for the statue, of course.
Training hall | Character level 45 | 1 talent point to spend | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds 1 | Classes | Adventurer 45POINTS | always | Warrior 46POINTS | slot 1 | Mage 28 | Priest 39POINTS | slot 2 | Druid 29POINTS | slot 3 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 46 | 474 of 1,822 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +3 Health · next point at level 51 | +1 armor · next point at level 73 | +1 weapon damage · next point at level 49 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 160% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 11–29 (160% of your weapon's 7–18) | War Cry ON YOUR BAR 4 mana · 10 turn cooldown | Every enemy you can ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Adventurer 45POINTS always [13] Warrior 46POINTS slot 1* [14] Mage 28 [15] Priest 39POINTS slot 2 [16] Druid 29POINTS slot 3 [17] Take Warrior out
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 16; more"
```

```text
Call 3 of 60, run 0 of 18, about 0.0 hours played
... see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 11–27 (150% of your weapon's 7–18) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 6–16 (90% of your weapon's 7–18) | STILL TO COME | Bloodlust from a quest
Training hall | Character level 45 | 1 talent point to spend | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds 1 | Classes | Adventurer 45POINTS | always | Warrior 46POINTS | slot 1 | Mage 28 | Priest 39POINTS | slot 2 | Druid 29POINTS | slot 3 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Druid out | Druid 29 | 301 of 361 XP | It'll catch up. The XP it takes your Warrior to go up one level would take the Druid to level 33. | It brings company. A crow to make enemies hit softer, a wolf to pull them off you, and a treant for when it's all going wrong, with roots and thorns to go around them. You heal a little every turn too, whatever else you're doing, so it's worth something next to any other class. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Regrowth heals you for 1% of your max Health every turn, in a fight or out of one. | Stat growth | +2 Health · next point at level 37 | +1 mana · next point at level 68 | Spell power · first point at level 73 | Summon Cr ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Adventurer 45POINTS always [13] Warrior 46POINTS slot 1 [14] Mage 28 [15] Priest 39POINTS slot 2 [16] Druid 29POINTS slot 3* [17] Take Druid out
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "more; more"
```

```text
Call 4 of 60, run 0 of 18, about 0.0 hours played
...ow 4 mana · 15 turn cooldown | A crow comes and bothers your enemies for 20 turns. It goes for archers first, then whatever's closest to you, and whatever it's pecking hits 20% softer. Nothing can hit it. | Crow: pecks for 1–3 | Entangle 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can still shoot. | Call Wolf 6 mana · 20 turn cooldown | A wolf comes to fight beside you for 12 turns, or until it dies. It's quick, two tiles a turn. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Wolf: 40 Health, bites for 6–12 | STILL TO COME | Thornskin at level 40 | Grove Guardian from a quest
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Adventurer 45POINTS always [13] Warrior 46POINTS slot 1 [14] Mage 28 [15] Priest 39POINTS slot 2 [16] Druid 29POINTS slot 3* [17] Take Druid out
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 11; more; more"
```

```text
Call 5 of 60, run 0 of 18, about 0.0 hours played
...ow 4 mana · 15 turn cooldown | A crow comes and bothers your enemies for 20 turns. It goes for archers first, then whatever's closest to you, and whatever it's pecking hits 20% softer. Nothing can hit it. | Crow: pecks for 1–3 | Entangle 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can still shoot. | Call Wolf 6 mana · 20 turn cooldown | A wolf comes to fight beside you for 12 turns, or until it dies. It's quick, two tiles a turn. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Wolf: 40 Health, bites for 6–12 | STILL TO COME | Thornskin at level 40 | Grove Guardian from a quest
That was all of it.
Training hall | Character level 45 | 1 talent point to spend | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 14 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Druid POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your summons have 15% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Good Company | Milestone | Regrowth heals you twice as much while you've got a summon out. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your summons hit 15% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage and lasts a turn longer per rank. | + | − | Pack Bond | Milestone | Your crow stays for the rest of the run, and your wol ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Druid POINTS* [17] + (Barkhide) [18] + (Wild Heart)
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "more; more"
```

```text
Call 6 of 60, run 0 of 18, about 0.0 hours played
...f stays until it dies. Both follow you down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above, and Druid level 35 | Evergreen | 0 / 3 | Regrowth heals another 0.2% of your max Health a turn, per rank. | + | − | Creeping Roots | 0 / 3 | Entangle holds for a turn longer, and Rooted enemies take 5% more damage from you, per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, plus a tenth of your spell power, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above, and Druid level 50 | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Abilities that summon something come back 2 turns sooner per rank. | + | − | Two by Two | Milestone | Summon Crow brings two crows, and Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Druid level 75 | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Old Growth | 0 / 3 | Grove Guardian stays 3 turns longer per rank. | + | − | Shared Hide | Milestone | While you've got a summon that can be hit, it takes a quarter of every hit meant for you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, or a quarter of it for a crow, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Druid POINTS* [17] + (Barkhide) [18] + (Wild Heart)
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Druid page first look: I want Pack Bond (crow all run, wolf till it dies) and Good Company (double regen while something is out). Call Wolf 6 mana for 12 turns on a 20 turn cooldown looks short without Pack Bond, and it needs points to get there.; say Read twice: the wolf is as strong as the floor monsters OR my Druid level, so which number do I watch. And Briars improves Thornskin, which I cannot have until Druid 40, so at 29 it is a dead talent. Wild Heart +1 spell power a rank looks too small to bother with.; press 10; more; items"
```

```text
Call 7 of 60, run 0 of 18, about 0.0 hours played
Noted.
Noted.
...f stays until it dies. Both follow you down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above, and Druid level 35 | Evergreen | 0 / 3 | Regrowth heals another 0.2% of your max Health a turn, per rank. | + | − | Creeping Roots | 0 / 3 | Entangle holds for a turn longer, and Rooted enemies take 5% more damage from you, per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, plus a tenth of your spell power, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above, and Druid level 50 | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Abilities that summon something come back 2 turns sooner per rank. | + | − | Two by Two | Milestone | Summon Crow brings two crows, and Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Druid level 75 | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Old Growth | 0 / 3 | Grove Guardian stays 3 turns longer per rank. | + | − | Shared Hide | Milestone | While you've got a summon that can be hit, it takes a quarter of every hit meant for you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, or a quarter of it for a crow, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
ON YOU: [gloves] Gloves of Vigor (magic, level 28, gloves): +2% crit chance, +9 Health | [chest] Iron Chain Shirt (rare, level 16, chest): +4 armor, +3% crit chance, +3 mana | [boots] Boots of Vigor (magic, level 28, boots): +2% dodge, +9 Health | [ring] Ring of the Mind (magic, level 8, ring): +3 mana | [helmet] The Captain's Tricorn (unique, level 18, helmet): When you dodge, your next hit is a critical one, +4% dodge, +10% gold found, +8 Health, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [amulet] Heartrot Seed (unique, level 39, amulet): Your hits do 25% more damage to Rooted enemies, 8% chance a weapon hit Roots the enemy for 2 turns, +17 Health, It beats, very slowly, if you hold it long enough. | [ring2] Ring of the Fox (magic, level 16, ring): +3% dodge | [offhand] Grim Buckler (rare, level 23, offhand): +4 armor, +8 Health, +2 spell power | [weapon] Hand Axe of Vigor (magic, level 46, weapon): 6–17 damage, +13 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Cobbler's Last Hope (unique, level 39, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +6% dodge, +9 Health, Somebody walked out of the Warren in these. Nobody else did. | ▲ Quiet Chain Shirt (rare, level 35, chest): +7 armor, +2 spell power {if equipped: +3 armor, -3 mana, +2 spell power, +6 % of a monster hit turned away} | ▲ Gloves of the Long Grudge (unique, level 33, gloves): Your hits do 40% more damage while you're under half Health, +2 weapon damage, +10 Health, +2% crit chance, They remember every hit you've taken, and they want a word about it. {if equipped: +2 damage, +1 Health} | ▲ Rattlebone Club (unique, level 30, weapon): 8–10 damage, Whatever you kill bursts, doing 8 damage to everything next to it, +1 weapon damage, +7 Health, +2 armor, Bones on a string, wound round a lump of iron. They rattle louder when something dies. {if equipped: -1.5 damage, -6 Health, +2 armor, +4 % of a monster hit turned away} | ▲ Hedge Knight's Buckler (unique, level 30, offhand): 15% chance a weapon hit stuns the enemy for a turn, +4 armor, +7 Health, +3% dodge, There's a dent in it shaped exactly like a goblin. {if equipped: -1 Health, -2 spell power} | ▲ Band of First Blood (unique, level 20, ring): Your hits do 40% more damage to enemies that haven't been hurt yet, +4% crit chance, +1 weapon damage, +4 Health, Whoever strikes first strikes hardest. The ring insists on it. {if equipped: +1 damage, +4 Health, -3 mana} | Buckler of the Mind (magic, level 46, offhand): +3 armor, +5 mana {if equipped: -8 Health, -1 armor, +5 mana, -2 spell power, -2 % of a monster hit turned away} | Bow of the Mind (magic, level 45, weapon): 6–13 damage, two-handed, Shoots anything in sight up to 5 tiles away, +5 mana {if equipped: -2 damage, -21 Health, -4 armor, +5 mana, -2 spell power, -11 % of a monster hit turned away} | Sturdy Jerkin (magic, level 43, chest): +10 Health, +3 armor {if equipped: +10 Health, -1 armor, -3 mana, -2 % of a monster hit turned away} | Maul of the Fox (magic, level 43, weapon): 14–18 damage, two-handed, +3% dodge {if equipped: +4.5 damage, -21 Health, -4 armor, -2 spell power, -11 % of a monster hit turned away} | Staff of the Fox (magic, level 42, weapon): 3–5 damage, two-handed, +20% spell damage, +4 spell power, +2 mana each time you kill something, +3% dodge {if equipped: -7.5 damage, -21 Health, -4 armor, +2 spell power, -11 % of a monster hit turned away} | Storm Gloves (rare, level 41, gloves): +2% crit chance, +3% dodge, +12 Health, +18% gold found {if equipped: +3 Health} | Boots of the Mind (magic, level 39, boots): +2% dodge, +4 mana {if equipped: -9 Health, +4 mana} | Heartrot Seed (unique, level 39, amulet): Your hits do 25% more damage to Rooted enemies, 8% chance a weapon hit Roots the enemy for 2 turns, +17 Health, It beats, very slowly, if you hold it long enough. | Ring of Vigor (magic, level 39, ring): +11 Health {if equipped: +11 Health, -3 mana} | Heartrot Seed (unique, level 39, amulet): Your hits do 25% more damage to Rooted enemies, 8% chance a weapon hit Roots the enemy for 2 turns, +17 Health, It beats, very slowly, if you hold it long enough. | Grim Leather Cap (rare, level 39, helmet): +17 Health, +4 mana {if equipped: +9 Health, +4 mana} | Leather Cap of the Fox (magic, level 39, helmet): +6 Health, +3% dodge {if equipped: -2 Health} (and 482 more, lower level)
Training hall | Character level 45 | 1 talent point to spend | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds 1 | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Bandage | 3 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | 2 Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | 5 War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Consecrate 8 mp | Druid | + Summon Crow 4 mp | + Entangle 3 mp | + Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Always | ↑ | ↓ | On | Bandage Adventurer | When: Always | ↑ | ↓ | On | War Cry Warrior | When: Always | ↑ | ↓ | On | Catch Breath Adventurer | When: Always | ↑ | ↓ | On | Iron Strike Warrior | When: Always | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] 2 Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] 5 War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 5 mp [26] + Blessing 5 mp [27] + Guardian Spirit 7 mp [28] + Consecrate 8 mp [29] + Summon Crow 4 mp [30] + Entangle 3 mp [31] + Call Wolf 6 mp [32] Sort it for me [33] When: Always (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] When: Always (Bandage) [37] ↑ (Bandage) [38] ↓ (Bandage) [39] On (Bandage)* [40] When: Always (War Cry) [41] ↑ (War Cry) [42] ↓ (War Cry) [43] On (War Cry)* [44] When: Always (Catch Breath) [45] ↑ (Catch Breath) [46] ↓ (Catch Breath) [47] On (Catch Breath)* [48] When: Always (Iron Strike) [49] ↑ (Iron Strike) [50] On (Iron Strike)*
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 11; press 12; press 13; more; press 14; more; press 15; more"
```

```text
Call 8 of 60, run 0 of 18, about 0.0 hours played
Button 12 was "✕" when you last looked, and it's "Reset all" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 45 | 1 talent point to spend | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 14 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Druid POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your summons have 15% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Good Company | Milestone | Regrowth heals you twice as much while you've got a summon out. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your summons hit 15% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage and lasts a turn longer per rank. | + | − | Pack Bond | Milestone | Your crow stays for the rest of the run, and your wol ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Druid POINTS* [17] + (Barkhide) [18] + (Wild Heart)
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 13; more; press 14; more; press 15; more"
```

```text
Call 9 of 60, run 0 of 18, about 0.0 hours played
...f stays until it dies. Both follow you down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above, and Druid level 35 | Evergreen | 0 / 3 | Regrowth heals another 0.2% of your max Health a turn, per rank. | + | − | Creeping Roots | 0 / 3 | Entangle holds for a turn longer, and Rooted enemies take 5% more damage from you, per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, plus a tenth of your spell power, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above, and Druid level 50 | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Abilities that summon something come back 2 turns sooner per rank. | + | − | Two by Two | Milestone | Summon Crow brings two crows, and Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Druid level 75 | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Old Growth | 0 / 3 | Grove Guardian stays 3 turns longer per rank. | + | − | Shared Hide | Milestone | While you've got a summon that can be hit, it takes a quarter of every hit meant for you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, or a quarter of it for a crow, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
That was all of it.
Training hall | Character level 45 | 1 talent point to spend | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 14 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Druid POINTS | Priest tree · 1 point Reset | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 1 / 3 | Healing from any class's abilities is 5% stronger per rank. (5% stronger total) | + | − | Tier 2 | Spend 2 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 5 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Bles ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS* [16] Druid POINTS [17] Reset [18] + (Greater Mend) [19] + (Devotion) [20] − (Devotion)
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "more"
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 14; more"
```

```text
Call 10 of 60, run 0 of 18, about 0.0 hours played
...sing cost 1 less mana. | Free once tier 3 opens. | Tier 4 | Spend 8 more points above | Sanctity | 0 / 3 | +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Milestone | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 11 more points above, and Priest level 50 | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes half that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 14 more points above, and Priest level 75 | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 17 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS* [16] Druid POINTS [17] Reset [18] + (Greater Mend) [19] + (Devotion) [20] − (Devotion)
```

```text
Call 11 of 60, run 0 of 18, about 0.0 hours played
...sing cost 1 less mana. | Free once tier 3 opens. | Tier 4 | Spend 8 more points above | Sanctity | 0 / 3 | +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Milestone | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 11 more points above, and Priest level 50 | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes half that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 14 more points above, and Priest level 75 | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 17 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 45 | 1 talent point to spend | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 14 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Druid POINTS | Warrior tree · 8 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 1 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. (+1 mana total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 1 / 3 | +1 armor per rank. (+1 armor total) | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Druid POINTS [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin) [20] + (Rallying Cry) [21] + (Battle Rhythm) [22] − (Battle Rhythm) [23] + (Wide Cleave) [24] + (Iron Skin) [25] − (Iron Skin)
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 13; more; key Escape; go Dungeons"
```

```text
Call 12 of 60, run 0 of 18, about 0.0 hours played
...once tier 3 opens. | Tier 4 | Spend 1 more point above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 4 more points above, and Warrior level 50 | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 7 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 10 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Dungeons | 9783 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Cobbler's Last Hope (level 39), Quiet Chain Shirt (level 35), Hedge Knight's Buckler (level 30). | The Goblin Warren2 JOBS HERE | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 7× · drops Scrap (you have 11), and Goblin Peppers for the tavern | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 25× · drops Timber (you have 63), and Briar Mushrooms for the tavern (you have 23) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 30× · drops Ore (you have 214), and Cave Crabs for the tavern (you have 21) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay 52% XP · 12 floors · cleared 20× · d ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren, 2 jobs here) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, Next, 1 job here)
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "more"
```

```text
Call 13 of 60, run 0 of 18, about 0.0 hours played
...rops Heartwood (you have 81), and Thornberries for the tavern (you have 36) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44, your level · 15 floors · cleared 1× · drops Contraband (you have 19), and Sewer Snails for the tavern (you have 15) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | CinderdeepNEXT1 JOB HERE | Set out | Levels 42-54, your level · 21 floors · not cleared yet · drops Cinderstone, and Fire Salt for the tavern | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | LATER | The Ashen Bastion | Clear Cinderdeep first | Levels 52-62 · 21 floors · drops Steel | Sallow Fen | Clear The Ashen Bastion first | Levels 59-72 · 28 floors · drops Peat | Galecrown Spire | Clear Sallow Fen first | Levels 70-80 · 28 floors · drops Stormglass | Frostfang Pass | Clear Galecrown Spire first | Levels 77-87 · 36 floors · drops Rime | The Deepvault | Clear Frostfang Pass first | Levels 85-95 · 40 floors · drops Relics | The Hollow Gate | Clear The Deepvault first | Levels 92-100 · 40 floors · drops Void Shards
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren, 2 jobs here) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, Next, 1 job here)
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "key Escape; wear Rattlebone Club; wear Hedge Knight's Buckler; wear Cobbler's Last Hope; wear Quiet Chain Shirt; wear Gloves of the Long Grudge; wear Band of First Blood; wear Grim Leather Cap; go Training hall; press 11; press 12"
```

```text
Call 14 of 60, run 0 of 18, about 0.0 hours played
You equip Rattlebone Club (level 30) instead of Hand Axe of Vigor.
You equip Hedge Knight's Buckler (level 30) instead of Grim Buckler. You have another Hedge Knight's Buckler at level 9: say the level to pick that one.
You equip Cobbler's Last Hope (level 39) instead of Boots of Vigor.
You equip Quiet Chain Shirt (level 35) instead of Iron Chain Shirt. You have another Quiet Chain Shirt at level 36: say the level to pick that one.
You equip Gloves of the Long Grudge (level 33) instead of Gloves of Vigor.
You equip Band of First Blood (level 20) instead of Ring of the Mind.
You equip Grim Leather Cap (level 39) instead of The Captain's Tricorn. You have another Grim Leather Cap at level 31 and 28: say the level to pick that one.
Training hall | Character level 45 | 14 talent points to spend | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds 14 | Talents · 14 of 14 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Druid POINTS | Adventurer tree · 0 points | Tier 1 | Prospector | 0 / 3 | +10% gold picked up per rank. | + | − | Quick Study | 0 / 3 | +4% XP per rank. | + | − | Tier 2 | Spend 3 more points above | Hardy | 0 / 3 | +3 max Health per rank. | + | − | Keen Eye | 0 / 3 | Magic or better gear is 20% more likely per rank. | + | − | Scout | Milestone | The stairs show on your map as soon as you arrive on a floor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Pockets | 0 / 3 | Start each run with 1 extra Health Potion per rank, on top of what you can carry. They're used first and don't come home. | + | − | Lucky | 0 / 3 | +1% crit and +1% dodge per rank. | + | − | Sling | Milestone | Throw Rock reach ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 14* [12] Adventurer POINTS* [13] Warrior POINTS [14] Priest POINTS [15] Druid POINTS [16] + (Prospector) [17] + (Quick Study)
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 13; press + (Heavy Blows); press + (Heavy Blows); press + (Heavy Blows); press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press 15; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press + (Sharp Fangs); press + (Sharp Fangs); press 10"
```

```text
Call 15 of 60, run 0 of 18, about 0.0 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 45 | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 14 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Druid | Druid tree · 8 points Reset | Tier 1 | Barkhide | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Thick Fur | 3 / 3 | Your summons have 15% more Health per rank. (45% more total) | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Good Company | Yours | Regrowth heals you twice as much while you've got a summon out. | Free once tier 2 opens. | Tier 3 | Sharp Fangs | 2 / 3 | Your summons hit 15% harder per rank. (30% harder total) | + | − | Briars | 0 / 3 | Thornskin does 2 more damage and lasts a turn longer per rank. | + | − | Pack Bond | Yours | Your crow stays for the rest of the run, and your wolf stays until it dies. Both follow you down the stairs. ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior [15] Priest [16] Druid* [17] Reset [18] − (Sharp Fangs)
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 10; press 2 Bandage 3 mp; press 5 War Cry 4 mp; press + Call Wolf 6 mp; press + Summon Crow 4 mp; press Sort it for me"
```

```text
Call 16 of 60, run 0 of 18, about 0.0 hours played
Training hall | Character level 45 | 9783 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 45 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Druid 29 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Summon Crow | 4 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Call Wolf | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Consecrate 8 mp | Druid | 2 Summon Crow 4 mp | + Entangle 3 mp | 5 Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Always | ↑ | ↓ | On | Call Wolf Druid | When: Always | ↑ | ↓ | On | Summon Crow Druid | When: Always | ↑ | ↓ | On | Catch Breath Adventurer | When: Always | ↑ | ↓ | On | Iron Strike Warrior | When: Always | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 45 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Druid 29 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 5 mp [26] + Blessing 5 mp [27] + Guardian Spirit 7 mp [28] + Consecrate 8 mp [29] 2 Summon Crow 4 mp [30] + Entangle 3 mp [31] 5 Call Wolf 6 mp (greyed: Sort it for me) [32] When: Always (Mend) [33] ↓ (Mend) [34] On (Mend)* [35] When: Always (Call Wolf) [36] ↑ (Call Wolf) [37] ↓ (Call Wolf) [38] On (Call Wolf)* [39] When: Always (Summon Crow) [40] ↑ (Summon Crow) [41] ↓ (Summon Crow) [42] On (Summon Crow)* [43] When: Always (Catch Breath) [44] ↑ (Catch Breath) [45] ↓ (Catch Breath) [46] On (Catch Breath)* [47] When: Always (Iron Strike) [48] ↑ (Iron Strike) [49] On (Iron Strike)*
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 32; key Escape; say Gear and talents done for Warrior Priest Druid: 8 points in Druid gets me Good Company and Pack Bond, 6 in Warrior gets Bulwark. No room for War Cry once the wolf and crow are on the bar.; enter Cinderdeep; idle"
```

```text
Call 17 of 60, run 1 of 18, about 0.1 hours played
Noted.
Dungeon cleared! The run is over: 292 kills in all.
Dungeon cleared | Back to town | Reached floor 21 · 292 kills · 4345 XP earned (kept) | Banked 273 gold, 30 Cinderstone, 23 Fire Salt and brought home 20 items (see your cottage). | Lowest Health: 42 of 141 · 1 Health Potion used | An ember bat followed you home, but the pet house is full. It wandered off again. | The road on to the Ashen Bastion is blocked. Tobin can build the siege ladders to get you through. | The council has named you mayor of Millbrook. The town clerk is waiting at the town hall with the first bit of business. | A row has started on the notice board: Hilde against Peg. | Ysolde Marsh, a herbalist, has asked to move to Millbrook. The dossier's at the town hall. | The pet house needs mucking out: the pets are getting glum twice as fast. | There's room for 500 pieces in your stash, so Peg bought the 20 worth least for 286 gold. | Cinderdeep done. Report back to the Hooded Pyromancer in Millbrook. | Brought home the Old Locket done. Hand it in at the job board. | Solemn Greataxe | Proud Maul | Patient Staff | Maul of the Mind | Leather Cap of Vigor | Mace of Embers | Hand Axe of Vigor | Mace of Embers | Sturdy Chain Shirt | Sharp Hand Axe | Mace of Precision | and 9 more | What did the work | Damage Wolf 32%, Crow 22%, Iron Strike 20%, Rattlebone Club 19%, Your weapon 7% | Healing Mend 60%, Regrowth 35%, Potions 5% | Mana Getting hit 61%, Catch Breath 32%, Sta ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "more; say Cinderdeep cleared on the first Idle try with the Druid, lowest Health 42 of 141. Six tries in both my old games. Wolf did 32% and Crow 22%, more than my Iron Strike. That is a lot for a crow that pecks for 1 to 3.; press Back to town; go Training hall; more; more"
```

```text
Call 18 of 60, run 1 of 18, about 0.1 hours played
...irs 7% | Hits taken by Wolf 45%, you 32%, Guard 23% | Hurt most by Ash Cultist 69%, Fire Beetle 20%, Slag Golem 9%
Noted.
That was all of it.
That was all of it.
BANNER: New: You're mayor - The town hall has business waiting. The notice board and settlers are yours to deal with too. Nothing there goes off while you're away.
Training hall | Character level 47 | 10342 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Warrior 47 | ✕ | Slot 2 | Priest 41 | ✕ | Slot 3 | Druid 33 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Summon Crow | 4 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Call Wolf | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Druid | 2 Summon Crow 4 mp | + Entangle 3 mp | 5 Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Always | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Call Wolf Druid | When: Always | ↑ | ↓ | On | Summ ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Warrior 47 [4] ✕ [5] Slot 2 Priest 41 [6] ✕ [7] Slot 3 Druid 33 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Iron Strike 4 mp [23] + War Cry 4 mp [24] + Charge 5 mp [25] + Cleave 5 mp [26] 1 Mend 5 mp [27] + Blessing 5 mp [28] + Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] 2 Summon Crow 4 mp [32] + Entangle 3 mp [33] 5 Call Wolf 6 mp (greyed: Sort it for me) [34] When: Always (Mend) [35] ↓ (Mend) [36] On (Mend)* [37] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [38] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [39] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [40] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [41] When: Always (Call Wolf) [42] ↑ (Call Wolf) [43] ↓ (Call Wolf) [44] On (Call Wolf)* [45] When: Always (Summon Crow) [46] ↑ (Summon Crow) [47] ↓ (Summon Crow) [48] On (Summon Crow)* [49] When: Always (Catch Breath) [50] ↑ (Catch Breath) [51] ↓ (Catch Breath) [52] On (Catch Breath)* [53] When: Always (Iron Strike) [54] ↑ (Iron Strike) [55] On (Iron Strike)*
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "choose 37 75%; press 12; more"
```

```text
Call 19 of 60, run 1 of 18, about 0.1 hours played
(Set to "75%".)
...on Crow Druid | When: Always | ↑ | ↓ | On | Catch Breath Adventurer | When: Always | ↑ | ↓ | On | Iron Strike Warrior | When: Always | ↑ | ↓ | On
Training hall | Character level 47 | 10342 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Warrior 47 | ✕ | Slot 2 | Priest 41 | ✕ | Slot 3 | Druid 33 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | Cinderdeep, floor 21 of 21. You cleared it. | Damage 6,850 | Wolf | 2,216 · 32% | Crow | 1,502 · 22% | Iron Strike | 1,357 · 20% | Rattlebone Club | 1,268 · 19% | Your weapon | 507 · 7% | Healing 1,063 | Mend | 634 · 60% | Regrowth | 373 · 35% | Potions | 56 · 5% | Mana 757 | Getting hit | 463 · 61% | Catch Breath | 240 · 32% | Stairs | 54 · 7% | Hits taken by 3,298 | Wolf | 1,496 · 45% | You | 1,059 · 32% | Guard | 743 · 23% | Hurt most by 1,059 | Ash Cultist | 732 · 69% | Fire Beetle | 210 · 20% | Slag Golem | 100 · 9% | Forgemaster | 17 · 2%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Warrior 47 [4] ✕ [5] Slot 2 Priest 41 [6] ✕ [7] Slot 3 Druid 33 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Last run agrees: the summons did 54% of the damage and the wolf took 45% of the hits to my 32%. Now the same place with the Mage back instead of the Druid.; press 8; press 9; press 14; more"
```

```text
Call 20 of 60, run 1 of 18, about 0.1 hours played
Noted.
That was all of it.
Training hall | Character level 47 | 8 talent points to spend | 10342 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Warrior 47 | ✕ | Slot 2 | Priest 41 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 8 | Last run | Classes | Adventurer 47POINTS3 FOR YOUR BAR | always | Warrior 47POINTS3 FOR YOUR BAR | slot 1 | Mage 28 | Priest 41POINTS4 FOR YOUR BAR | slot 2 | Druid 33 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Priest out | Priest 41 | 399 of 1,132 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | +1 mana · next point at level 46 | Spell power · first point at level 61 | Mend ON YOUR BAR 5 mana · no cooldown | Heal 8 Health, plus your spell power. | Heals 12 (8 base, +2 spell power, +20% healing) | Blessing 5 mana · 8 turn cooldown | Gain 8 Guard, plus your spell power. Guard takes hits before your Health does. | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Warrior 47 [4] ✕ [5] Slot 2 Priest 41 [6] ✕ [7] Classes* [8] Ability bar 2 [9] Talents and builds 8 [10] Last run [11] Adventurer 47POINTS3 FOR YOUR BAR always [12] Warrior 47POINTS3 FOR YOUR BAR slot 1 [13] Mage 28 [14] Priest 41POINTS4 FOR YOUR BAR slot 2* [15] Druid 33 [16] Take Priest out
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 13; more"
```

```text
Call 21 of 60, run 1 of 18, about 0.1 hours played
... Guard 13 (8 base, +2 spell power, +25% Guard) | Guardian Spirit 7 mana · 25 turn cooldown | For 10 turns, a hit that would kill you heals you to half your Health instead. | Radiance 8 mana · 6 turn cooldown | Heal 6 Health, plus 3 for each enemy within 2 tiles. They're dazed for 1 turn. | Heals 10 (6 base, +2 spell power, +20% healing) | Consecrate 8 mana · 10 turn cooldown | Bless the 3x3 patch of ground around you for 5 turns. Any enemy standing on it takes 3 holy damage a turn, plus your spell power.
Training hall | Character level 47 | 8 talent points to spend | 10342 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Warrior 47 | ✕ | Slot 2 | Priest 41 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 8 | Last run | Classes | Adventurer 47POINTS3 FOR YOUR BAR | always | Warrior 47POINTS3 FOR YOUR BAR | slot 1 | Mage 28 | Priest 41POINTS4 FOR YOUR BAR | slot 2 | Druid 33 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Mage in slot 3 | Mage 28 | 103 of 327 XP | It'll catch up. The XP it takes your Warrior to go up one level would take the Mage to level 33. | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | Spell power · first point at level 31 | +1 mana · next point at level 68 | Magic Missile Spell 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 4–6, plus your spell power | Arcane Blast Spell 7 mana · 2 turn ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Warrior 47 [4] ✕ [5] Slot 2 Priest 41 [6] ✕ [7] Classes* [8] Ability bar 2 [9] Talents and builds 8 [10] Last run [11] Adventurer 47POINTS3 FOR YOUR BAR always [12] Warrior 47POINTS3 FOR YOUR BAR slot 1 [13] Mage 28* [14] Priest 41POINTS4 FOR YOUR BAR slot 2 [15] Druid 33 [16] Put Mage in slot 3
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 16; press 9; press Mage; more"
```

```text
Call 22 of 60, run 1 of 18, about 0.1 hours played
... cooldown | Goes off on an enemy up to 6 tiles away and hits everything in a 3x3 area. | Damage 5–8, plus your spell power | Blink 4 mana · 8 turn cooldown | Teleport up to 4 tiles in a straight line, past enemies, to the farthest open tile. | STILL TO COME | Mana Shield at level 40 | Starfall Spell from a quest
Training hall | Character level 47 | 8 talent points to spend | 10342 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Warrior 47 | ✕ | Slot 2 | Priest 41 | ✕ | Slot 3 | Mage 28 | ✕ | Classes | Ability bar | Talents and builds 8 | Last run | Talents · 8 of 14 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Warrior 47 [4] ✕ [5] Slot 2 Priest 41 [6] ✕ [7] Slot 3 Mage 28 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 8* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Priest POINTS [17] Mage POINTS* [18] + (Focus) [19] + (Deep Reserves)
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press 10; press + Magic Missile 3 mp; press + Arcane Blast 7 mp; press Sort it for me"
```

```text
Call 23 of 60, run 1 of 18, about 0.1 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 47 | 10342 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Warrior 47 | ✕ | Slot 2 | Priest 41 | ✕ | Slot 3 | Mage 28 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | 5 Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Catch Breath Adventurer | When: Alw ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Warrior 47 [4] ✕ [5] Slot 2 Priest 41 [6] ✕ [7] Slot 3 Mage 28 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Iron Strike 4 mp [23] + War Cry 4 mp [24] + Charge 5 mp [25] + Cleave 5 mp [26] 1 Mend 5 mp [27] + Blessing 5 mp [28] + Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] 5 Magic Missile 3 mp [32] 2 Arcane Blast 7 mp [33] + Blink 4 mp (greyed: Sort it for me) [34] When: Health under 75% (Mend) [35] ↓ (Mend) [36] On (Mend)* [37] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [38] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [39] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [40] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [41] When: Always (Catch Breath) [42] ↑ (Catch Breath) [43] ↓ (Catch Breath) [44] On (Catch Breath)* [45] When: Always (Iron Strike) [46] ↑ (Iron Strike) [47] ↓ (Iron Strike) [48] On (Iron Strike)* [49] When: Always (Arcane Blast) [50] ↑ (Arcane Blast) [51] ↓ (Arcane Blast) [52] On (Arcane Blast)* [53] When: Always (Magic Missile) [54] ↑ (Magic Missile) [55] On (Magic Missile)*
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "key Escape; enter Cinderdeep; idle; more"
```

```text
Call 24 of 60, run 2 of 18, about 0.1 hours played
You fell on floor 19 of 21 (An Ash Cultist got you), so the run is over: 286 kills in all.
...ays | ↑ | ↓ | On | Iron Strike Warrior | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Always | ↑ | ↓ | On | Magic Missile Mage | When: Always | ↑ | ↓ | On
You fell | Back to town | An Ash Cultist got you | On floor 19 of 21 | Kept 2,661 experience and 141 of 283 gold | Kept your best find: Borrowed Leather Cap | Lost everything else you found | Town business: A statue of the mayor. The clerk has it at the town hall. | Marla Tillwright pinned something new on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 1 worth least for 15 gold. | Helped the Lost Trapper done. Hand it in at the job board. | What did the work | Damage Magic Missile 26%, Your weapon 25%, Rattlebone Club 20%, Arcane Blast 15%, Iron Strike 14% | Healing Mend 46%, Stairs 28%, Potions 26% | Mana Getting hit 60%, Catch Breath 26%, Stairs 9%, Arcane Feedback 6% | Hits taken by you 60%, Guard 40% | Hurt most by Ash Cultist 39%, Fire Beetle 39%, Ember Bat 15%
BUTTONS: [1] Back to town
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Without the Druid, same place: fell on floor 19 to an Ash Cultist, and I took 60% of the hits myself. With it I cleared. Yes, I missed it, mostly the wolf.; press Back to town; go Training hall; press 9; press 4; press Druid; press Put Druid in slot 1; press 10"
```

```text
Call 25 of 60, run 2 of 18, about 0.1 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 47 | 6 talent points to spend | 10498 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Priest 42 | ✕ | Slot 2 | Mage 30 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 6 | Last run | Classes | Adventurer 47POINTS3 FOR YOUR BAR | always | Warrior 47 | Mage 30POINTS1 FOR YOUR BAR | slot 2 | Priest 42POINTS4 FOR YOUR BAR | slot 1 | Druid 33 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Druid in slot 3 | Druid 33 | 1 of 528 XP | It brings company. A crow to make enemies hit softer, a wolf to pull them off you, and a treant for when it's all going wrong, with roots and thorns to go around them. You heal a little every turn too, whatever else you're doing, so it's worth something next to any other class. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Regrowth heals you for 1% of your max Health every turn, in a fight or out of one. | Stat growth | +2 Health · next point at level 37 | +1 mana · next point at level 68 | Spell power · first point at level 73 | Summon Crow 4 mana · 15 turn coold ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Priest 42 [4] ✕ [5] Slot 2 Mage 30 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 6 [10] Last run [11] Adventurer 47POINTS3 FOR YOUR BAR always [12] Warrior 47 [13] Mage 30POINTS1 FOR YOUR BAR slot 2 [14] Priest 42POINTS4 FOR YOUR BAR slot 1 [15] Druid 33* [16] Put Druid in slot 3
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 16; press 9; press Reset all; press Druid; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press Mage; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind)"
```

```text
Call 26 of 60, run 2 of 18, about 0.1 hours played
Training hall | Character level 47 | 4 talent points to spend | 10498 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Priest 42 | ✕ | Slot 2 | Mage 30 | ✕ | Slot 3 | Druid 33 | ✕ | Classes | Ability bar | Talents and builds 4 | Last run | Talents · 4 of 14 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Mage POINTS | Druid POINTS | Mage tree · 4 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 1 / 3 | Spells from any class do 5% more damage per rank. (5% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 2 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feed ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Priest 42 [4] ✕ [5] Slot 2 Mage 30 [6] ✕ [7] Slot 3 Druid 33 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 4* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Priest POINTS [16] Mage POINTS* [17] Druid POINTS [18] Reset [19] + (Focus) [20] + (Arcane Mind) [21] − (Arcane Mind) [22] + (Blastcraft)
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press + (Arcane Mind); press + (Arcane Mind); press Druid; press + (Sharp Fangs); press + (Sharp Fangs); press 10"
```

```text
Call 27 of 60, run 2 of 18, about 0.1 hours played
Training hall | Character level 47 | 10498 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Priest 42 | ✕ | Slot 2 | Mage 30 | ✕ | Slot 3 | Druid 33 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Summon Crow | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | 5 Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Druid | 3 Summon Crow 4 mp | + Entangle 3 mp | + Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Summon Crow Druid | When: Always | ↑ | ↓ | On | Cat ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Priest 42 [4] ✕ [5] Slot 2 Mage 30 [6] ✕ [7] Slot 3 Druid 33 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Mend 5 mp [23] + Blessing 5 mp [24] + Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] 5 Magic Missile 3 mp [28] 2 Arcane Blast 7 mp [29] + Blink 4 mp [30] 3 Summon Crow 4 mp [31] + Entangle 3 mp [32] + Call Wolf 6 mp (greyed: Sort it for me) [33] When: Health under 75% (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [37] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [38] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [39] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [40] When: Always (Summon Crow) [41] ↑ (Summon Crow) [42] ↓ (Summon Crow) [43] On (Summon Crow)* [44] When: Always (Catch Breath) [45] ↑ (Catch Breath) [46] ↓ (Catch Breath) [47] On (Catch Breath)* [48] When: Always (Arcane Blast) [49] ↑ (Arcane Blast) [50] ↓ (Arcane Blast) [51] On (Arcane Blast)* [52] When: Always (Magic Missile) [53] ↑ (Magic Missile) [54] On (Magic Missile)*
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 27; press + Call Wolf 6 mp; press Sort it for me; key Escape; enter Cinderdeep; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 28 of 60, run 2 of 18, about 0.1 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 47 | 10498 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 47 | Slot 1 | Priest 42 | ✕ | Slot 2 | Mage 30 | ✕ | Slot 3 | Druid 33 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Summon Crow | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Call Wolf | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Druid | 3 Summon Crow 4 mp | + Entangle 3 mp | 5 Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Call Wolf Druid | When: Always | ↑ | ↓ | On | Summon Cr ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 47 [3] Slot 1 Priest 42 [4] ✕ [5] Slot 2 Mage 30 [6] ✕ [7] Slot 3 Druid 33 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Mend 5 mp [23] + Blessing 5 mp [24] + Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] + Magic Missile 3 mp [28] 2 Arcane Blast 7 mp [29] + Blink 4 mp [30] 3 Summon Crow 4 mp [31] + Entangle 3 mp [32] 5 Call Wolf 6 mp (greyed: Sort it for me) [33] When: Health under 75% (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [37] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [38] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [39] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [40] When: Always (Call Wolf) [41] ↑ (Call Wolf) [42] ↓ (Call Wolf) [43] On (Call Wolf)* [44] When: Always (Summon Crow) [45] ↑ (Summon Crow) [46] ↓ (Summon Crow) [47] On (Summon Crow)* [48] When: Always (Catch Breath) [49] ↑ (Catch Breath) [50] ↓ (Catch Breath) [51] On (Catch Breath)* [52] When: Always (Arcane Blast) [53] ↑ (Arcane Blast) [54] On (Arcane Blast)*
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "key Escape; say Mage Priest Druid: swapped Magic Missile for Call Wolf. Going down Cinderdeep by hand with fight.; enter Cinderdeep; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 29 of 60, run 3 of 18, about 0.2 hours played
Noted.
Floor explored, 12 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Gloves.
Floor explored, 16 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Jerkin of Precision.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt of Embers.
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Jerkin, Gallows Short Sword.
Wolf 31 | Health 126 / 126 | Mana 5 / 33 | Cinderdeep · floor 6 / 21 | Menu O
No enemies in sight.
With you: Crow on your shoulder; Wolf (+ on a map), 31/80 Health, beside you.
Log: You find Jerkin (normal). / You pick up 2 gold. / You pick up 2 gold. / You find Gallows Short Sword (rare). / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 5 mp [12] 2 Arcane Blast 7 mp (dimmed: you can't use it right now) [13] 3 Summon Crow 4 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Call Wolf 6 mp (dimmed: you can't use it right now) [16] H 3 [17] M 0 [18] T 1 [19] B Bag 5 [20] Spc Wait [21] Enter Descend
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say The crow sits on my shoulder between fights and the wolf walks down the stairs with me, still hurt at 31 of 80. I liked that they come along.; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 30 of 60, run 3 of 18, about 0.2 hours played
Noted.
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Embers.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Mace of Precision.
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of the Scholar.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Storm Bow.
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Mace of Precision.
Wolf 68 | Health 126 / 126 | Mana 3 / 33 | Cinderdeep · floor 12 / 21 | Menu O
No enemies in sight.
With you: Crow on your shoulder; Wolf (+ on a map), 68/102 Health, beside you.
Log: The Fire Beetle dies. (+8 XP) / The Fire Beetle dies. (+8 XP) / The Fire Beetle dies. (+8 XP) / Catch Breath. / You pick up 2 gold. / Arcane Blast explodes! / You hit the Fire Beetle for 20. / Critical! You hit the Fire Beetle for 38. / The Fire Beetle dies. (+8 XP) / The Fire Beetle dies. (+8 XP) / Arcane Feedback: 3 mana back. / You pick up 2 gold. / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Opened the Iron-Bound Chest Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 5 mp (dimmed: you can't use it right now) [12] 2 Arcane Blast 7 mp (dimmed: you can't use it right now) [13] 3 Summon Crow 4 mp (dimmed: you can't use it right now) [14] 4 Catch Breath 0 mp 1 kill [15] 5 Call Wolf 6 mp (dimmed: you can't use it right now) [16] H 4 [17] M 0 [18] T 2 [19] B Bag 11 [20] Spc Wait [21] Enter Descend
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 31 of 60, run 3 of 18, about 0.3 hours played
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 15 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Buckler, Leather Cap.
You stop: Health is low (33 of 126), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 33 / 126 | Mana 2 / 33 | Cinderdeep · floor 18 / 21 | Menu O
Enemies in sight: slaggolem, slaggolem, slaggolem
With you: Crow pecking Sootchin the Slag Golem.
Log: The Slag Golem hits you for 8. / You hit Sootchin the Slag Golem for 5. Its armor stopped 7. / Sootchin the Slag Golem hits you for 12. / The Slag Golem hits you for 8. / The Slag Golem hits you for 13. / You drink a Health Potion. It doesn't take a turn. / You hit Sootchin the Slag Golem for 6. Its armor stopped 7. / Sootchin the Slag Golem hits you for 14. / The Slag Golem hits you for 15. / You dodge the Slag Golem's attack. / You hit Sootchin the Slag Golem for 13. / Sootchin the Slag Golem hits you for 10. / The Slag Golem hits you for 12. / The Slag Golem hits you for 9.
Objectives: Objectives ▾ J | Opened the Iron-Bound Chest Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 5 mp (dimmed: you can't use it right now) [12] 2 Arcane Blast 7 mp (dimmed: you can't use it right now) [13] 3 Summon Crow 4 mp (dimmed: you can't use it right now) [14] 4 Catch Breath 0 mp 1 kill [15] 5 Call Wolf 6 mp (dimmed: you can't use it right now) [16] H 0 [17] M 0 [18] T 2 (dimmed: you can't use it right now) [19] B Bag 13 [20] Spc Wait (greyed: Enter Use)
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Floor 18 by hand: no mana, no potions, the wolf is gone and three Slag Golems are shrugging off my stick. The crow is still pecking. A Mage Priest Druid has nothing that makes mana except Catch Breath.; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 32 of 60, run 3 of 18, about 0.3 hours played
Noted.
You fell on floor 18 of 21 (Sootchin the Slag Golem got you), so the run is over: 232 kills in all.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 10716 gold | Character level 48 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Hooded Pyromancer (?), Grove Warden, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: Next: hand in your 47 finished jobs at the job board. Then equip the better gear in your cottage (2 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 11 Scrap, 63 Timber, 214 Ore, 81 Heartwood, 29 Planks, 36 Thornberries, 23 Briar Mushrooms, 21 Cave Crabs, 19 Contraband, 15 Sewer Snails, 30 Cinderstone, 23 Fire Salt
BUTTONS: [1] Build B [2] Menu O
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Fell on floor 18 of 21 by hand with Mage Priest Druid. Mistake was mana: nothing in the three makes any. Fix: Staff of the Fox (2 mana a kill, spell damage) and Magic Missile back in place of the crow.; wear Staff of the Fox; go Training hall; press 10"
```

```text
Call 33 of 60, run 3 of 18, about 0.3 hours played
Noted.
You equip Staff of the Fox (level 42) instead of Rattlebone Club. It needs both hands, so Hedge Knight's Buckler has come off. You have another Staff of the Fox at level 39 and 28: say the level to pick that one.
Training hall | Character level 48 | 1 talent point to spend | 10716 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 48 | Slot 1 | Priest 42 | ✕ | Slot 2 | Mage 32 | ✕ | Slot 3 | Druid 34 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Summon Crow | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Call Wolf | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Druid | 3 Summon Crow 4 mp | + Entangle 3 mp | 5 Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Call Wolf Druid | When: Alw ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 48 [3] Slot 1 Priest 42 [4] ✕ [5] Slot 2 Mage 32 [6] ✕ [7] Slot 3 Druid 34 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Mend 5 mp [23] + Blessing 5 mp [24] + Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] + Magic Missile 3 mp [28] 2 Arcane Blast 7 mp [29] + Blink 4 mp [30] 3 Summon Crow 4 mp [31] + Entangle 3 mp [32] 5 Call Wolf 6 mp (greyed: Sort it for me) [33] When: Health under 75% (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [37] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [38] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [39] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [40] When: Always (Call Wolf) [41] ↑ (Call Wolf) [42] ↓ (Call Wolf) [43] On (Call Wolf)* [44] When: Always (Summon Crow) [45] ↑ (Summon Crow) [46] ↓ (Summon Crow) [47] On (Summon Crow)* [48] When: Always (Catch Breath) [49] ↑ (Catch Breath) [50] ↓ (Catch Breath) [51] On (Catch Breath)* [52] When: Always (Arcane Blast) [53] ↑ (Arcane Blast) [54] On (Arcane Blast)*
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 30; press + Magic Missile 3 mp; press Sort it for me; press 11; press Druid; press + (Sharp Fangs); key Escape; enter Cinderdeep; idle; more"
```

```text
Call 34 of 60, run 3 of 18, about 0.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 48 | 1 talent point to spend | 10716 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 48 | Slot 1 | Priest 42 | ✕ | Slot 2 | Mage 32 | ✕ | Slot 3 | Druid 34 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Magic Missile | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Call Wolf | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | 3 Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Druid | + Summon Crow 4 mp | + Entangle 3 mp | 5 Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Call Wolf Druid | When: A ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 48 [3] Slot 1 Priest 42 [4] ✕ [5] Slot 2 Mage 32 [6] ✕ [7] Slot 3 Druid 34 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Mend 5 mp [23] + Blessing 5 mp [24] + Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] 3 Magic Missile 3 mp [28] 2 Arcane Blast 7 mp [29] + Blink 4 mp [30] + Summon Crow 4 mp [31] + Entangle 3 mp [32] 5 Call Wolf 6 mp (greyed: Sort it for me) [33] When: Health under 75% (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [37] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [38] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [39] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [40] When: Always (Call Wolf) [41] ↑ (Call Wolf) [42] ↓ (Call Wolf) [43] On (Call Wolf)* [44] When: Always (Catch Breath) [45] ↑ (Catch Breath) [46] ↓ (Catch Breath) [47] On (Catch Breath)* [48] When: Always (Arcane Blast) [49] ↑ (Arcane Blast) [50] ↓ (Arcane Blast) [51] On (Arcane Blast)* [52] When: Always (Magic Missile) [53] ↑ (Magic Missile) [54] On (Magic Missile)*
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 11; press Druid; press + (Sharp Fangs); key Escape; enter Cinderdeep; idle; more"
```

```text
Call 35 of 60, run 4 of 18, about 0.3 hours played
You fell on floor 20 of 21 (Sludgehowl the Ash Cultist got you), so the run is over: 264 kills in all.
...lways | ↑ | ↓ | On | Catch Breath Adventurer | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Always | ↑ | ↓ | On | Magic Missile Mage | When: Always | ↑ | ↓ | On
You fell | Back to town | Sludgehowl the Ash Cultist got you | On floor 20 of 21 | Kept 2,262 experience and 99 of 199 gold | Kept your best find: Widow's Greataxe | Lost everything else you found | The stray following you bolted when you fell. | 1 piece of town business waiting at the town hall. | 3 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 2 worth least for 30 gold. | Helped the Nervous Cartographer done. Hand it in at the job board. | What did the work | Damage Arcane Blast 61%, Magic Missile 29%, Wolf 7%, Your weapon 3% | Healing Regrowth 47%, Potions 42%, Mend 9%, Strangling Roots 2% | Mana Gear 53%, Catch Breath 22%, Arcane Feedback 15%, Stairs 9% | Hits taken by you 72%, Wolf 28% | Hurt most by Ash Cultist 58%, Slag Golem 35%, Fire Beetle 7%
BUTTONS: [1] Back to town
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Floor 20 of 21 on the second go. Arcane Blast and Magic Missile did 90%, the wolf only 7%, Regrowth was nearly half my healing. Staff fixed the mana. Adding Guardian Spirit for the boss.; press Back to town; go Training hall; press 10; press 4 Catch Breath 0 mp; press + Guardian Spirit 7 mp; press Sort it for me; key Escape; enter Cinderdeep; idle; more"
```

```text
Call 36 of 60, run 4 of 18, about 0.3 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 48 | 10845 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 48 | Slot 1 | Priest 43 | ✕ | Slot 2 | Mage 33 | ✕ | Slot 3 | Druid 35 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Magic Missile | 3 mp | ✕ | 4 | Guardian Spirit | 7 mp | ✕ | 5 | Call Wolf | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | 4 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | 3 Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Druid | + Summon Crow 4 mp | + Entangle 3 mp | 5 Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Guardian Spirit Priest | When: Always | ↑ | ↓ | On ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 48 [3] Slot 1 Priest 43 [4] ✕ [5] Slot 2 Mage 33 [6] ✕ [7] Slot 3 Druid 35 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Mend 5 mp [23] + Blessing 5 mp [24] 4 Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] 3 Magic Missile 3 mp [28] 2 Arcane Blast 7 mp [29] + Blink 4 mp [30] + Summon Crow 4 mp [31] + Entangle 3 mp [32] 5 Call Wolf 6 mp (greyed: Sort it for me) [33] When: Health under 75% (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [37] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [38] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [39] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [40] When: Always (Guardian Spirit) [41] ↑ (Guardian Spirit) [42] ↓ (Guardian Spirit) [43] On (Guardian Spirit)* [44] When: Always (Call Wolf) [45] ↑ (Call Wolf) [46] ↓ (Call Wolf) [47] On (Call Wolf)* [48] When: Always (Arcane Blast) [49] ↑ (Arcane Blast) [50] ↓ (Arcane Blast) [51] On (Arcane Blast)* [52] When: Always (Magic Missile) [53] ↑ (Magic Missile) [54] On (Magic Missile)*
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "key Escape; enter Cinderdeep; idle; more"
```

```text
Call 37 of 60, run 5 of 18, about 0.4 hours played
You fell on floor 10 of 21 (A Fire Beetle got you), so the run is over: 130 kills in all.
... | Call Wolf Druid | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Always | ↑ | ↓ | On | Magic Missile Mage | When: Always | ↑ | ↓ | On
You fell | Back to town | A Fire Beetle got you | On floor 10 of 21 | Kept 885 experience and 30 of 60 gold | Kept your best find: Boots of Embers | Lost everything else you found | The stray following you bolted when you fell. | Town business: The harvest festival. The clerk has it at the town hall. | A row has started on the notice board: Widow Fenwick against Pip. | Odo Pell, a pedlar, has asked to move to Millbrook. The dossier's at the town hall. | There's room for 500 pieces in your stash, so Peg bought the 1 worth least for 15 gold. | What did the work | Damage Magic Missile 52%, Your weapon 35%, Wolf 9%, Arcane Blast 2% | Healing Regrowth 69%, Potions 24%, Stairs 6%, Strangling Roots 1% | Mana Gear 84%, Stairs 15%, Arcane Feedback 1% | Hits taken by you 92%, Wolf 8% | Hurt most by Fire Beetle 86%, Ember Bat 14% | Never used Mend (not enough mana)
BUTTONS: [1] Back to town
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Guardian Spirit for Catch Breath was my mistake: floor 10, never even had mana for Mend. Catch Breath goes back.; press Back to town; go Training hall; press 10; press 4 Guardian Spirit 7 mp; press + Catch Breath 0 mp; press Sort it for me; key Escape; enter Cinderdeep; idle; more"
```

```text
Call 38 of 60, run 5 of 18, about 0.4 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 48 | 10890 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 48 | Slot 1 | Priest 43 | ✕ | Slot 2 | Mage 34 | ✕ | Slot 3 | Druid 35 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Magic Missile | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Call Wolf | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | 3 Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Druid | + Summon Crow 4 mp | + Entangle 3 mp | 5 Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Call Wolf Druid | When: Always | ↑ | ↓ | On | Catch B ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 48 [3] Slot 1 Priest 43 [4] ✕ [5] Slot 2 Mage 34 [6] ✕ [7] Slot 3 Druid 35 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Mend 5 mp [23] + Blessing 5 mp [24] + Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] 3 Magic Missile 3 mp [28] 2 Arcane Blast 7 mp [29] + Blink 4 mp [30] + Summon Crow 4 mp [31] + Entangle 3 mp [32] 5 Call Wolf 6 mp (greyed: Sort it for me) [33] When: Health under 75% (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [37] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [38] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [39] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [40] When: Always (Call Wolf) [41] ↑ (Call Wolf) [42] ↓ (Call Wolf) [43] On (Call Wolf)* [44] When: Always (Catch Breath) [45] ↑ (Catch Breath) [46] ↓ (Catch Breath) [47] On (Catch Breath)* [48] When: Always (Arcane Blast) [49] ↑ (Arcane Blast) [50] ↓ (Arcane Blast) [51] On (Arcane Blast)* [52] When: Always (Magic Missile) [53] ↑ (Magic Missile) [54] On (Magic Missile)*
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "key Escape; enter Cinderdeep; idle; more"
```

```text
Call 39 of 60, run 6 of 18, about 0.4 hours played
You fell on floor 19 of 21 (A Fire Beetle got you), so the run is over: 245 kills in all.
...reath Adventurer | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Always | ↑ | ↓ | On | Magic Missile Mage | When: Always | ↑ | ↓ | On
You fell | Back to town | A Fire Beetle got you | On floor 19 of 21 | Kept 2,085 experience and 100 of 201 gold | Kept your best find: Gloves of the Long Grudge | Lost everything else you found | The stray following you bolted when you fell. | 2 pieces of town business waiting at the town hall. | 4 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 1 worth least for 15 gold. | What did the work | Damage Arcane Blast 46%, Magic Missile 39%, Wolf 13%, Your weapon 3% | Healing Potions 58%, Regrowth 42% | Mana Gear 53%, Catch Breath 25%, Arcane Feedback 13%, Stairs 10% | Hits taken by you 64%, Wolf 36% | Hurt most by Fire Beetle 40%, Slag Golem 35%, Ash Cultist 25% | Never used Mend (waiting on the conditions you set)
BUTTONS: [1] Back to town
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Floor 19. Mage Priest Druid went 18 by hand, 20 and 19 on Idle, and never cleared. The wolf did 9 to 13 percent without Warrior-style backup and Regrowth carried the healing. Mix three now, Warrior Mage Druid.; press Back to town; wear Rattlebone Club; wear Hedge Knight's Buckler 30; go Training hall; press 9; press 4; press Warrior"
```

```text
Call 40 of 60, run 6 of 18, about 0.4 hours played
Noted.
You equip Rattlebone Club (level 30) instead of Staff of the Fox.
You equip Hedge Knight's Buckler (level 30).
Training hall | Character level 49 | 11005 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 49 | Slot 1 | Mage 35 | ✕ | Slot 2 | Druid 36 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds | Last run | Classes | Adventurer 493 FOR YOUR BAR | always | Warrior 47 | Mage 351 FOR YOUR BAR | slot 1 | Priest 44 | Druid 362 FOR YOUR BAR | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Warrior in slot 3 | Warrior 47 | 1,147 of 2,005 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +3 Health · next point at level 51 | +1 armor · next point at level 73 | +1 weapon damage · next point at level 49 | Iron Strike 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run a ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 49 [3] Slot 1 Mage 35 [4] ✕ [5] Slot 2 Druid 36 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds [10] Last run [11] Adventurer 493 FOR YOUR BAR always [12] Warrior 47* [13] Mage 351 FOR YOUR BAR slot 1 [14] Priest 44 [15] Druid 362 FOR YOUR BAR slot 2 [16] Put Warrior in slot 3
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 16; press 9; press Reset all; press Warrior; press + (Heavy Blows); press + (Heavy Blows); press + (Heavy Blows); press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press Druid; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Thick Fur)"
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press + (Thick Fur); press + (Thick Fur); press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); press 10"
```

```text
Call 41 of 60, run 6 of 18, about 0.4 hours played
Training hall | Character level 49 | 5 talent points to spend | 11005 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 49 | Slot 1 | Mage 35 | ✕ | Slot 2 | Druid 36 | ✕ | Slot 3 | Warrior 47 | ✕ | Classes | Ability bar | Talents and builds 5 | Last run | Talents · 5 of 15 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Druid POINTS | Warrior POINTS | Druid tree · 4 points Reset | Tier 1 | Barkhide | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Thick Fur | 1 / 3 | Your summons have 15% more Health per rank. (15% more total) | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Good Company | Yours | Regrowth heals you twice as much while you've got a summon out. | Free once tier 2 opens. | Tier 3 | Spend 2 more points above | Sharp Fangs | 0 / 3 | Your summons hit 15% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage and lasts a turn longer per rank. | + | − | Pack Bond | Milestone | Your crow stays for the rest o ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 49 [3] Slot 1 Mage 35 [4] ✕ [5] Slot 2 Druid 36 [6] ✕ [7] Slot 3 Warrior 47 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 5* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Druid POINTS* [17] Warrior POINTS [18] Reset [19] + (Wild Heart) [20] + (Thick Fur) [21] − (Thick Fur) [22] + (Wild Stride)
```

```text
Call 42 of 60, run 6 of 18, about 0.4 hours played
Training hall | Character level 49 | 11005 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 49 | Slot 1 | Mage 35 | ✕ | Slot 2 | Druid 36 | ✕ | Slot 3 | Warrior 47 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Magic Missile | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Call Wolf | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Mage | 3 Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Druid | + Summon Crow 4 mp | + Entangle 3 mp | 5 Call Wolf 6 mp | Warrior | 1 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing on your bar heals you. Bandage would. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Call Wolf Druid | When: Always | ↑ | ↓ | On | Catch Breath Adventurer | When: Always | ↑ | ↓ | On | Iron Strike Warrior | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Always | ↑ | ↓ | On | Magic Missile Mage | When: Always | ↑ | ↓ | On | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 49 [3] Slot 1 Mage 35 [4] ✕ [5] Slot 2 Druid 36 [6] ✕ [7] Slot 3 Warrior 47 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Magic Missile 3 mp [23] 2 Arcane Blast 7 mp [24] + Blink 4 mp [25] + Summon Crow 4 mp [26] + Entangle 3 mp [27] 5 Call Wolf 6 mp [28] 1 Iron Strike 4 mp [29] + War Cry 4 mp [30] + Charge 5 mp [31] + Cleave 5 mp (greyed: Sort it for me) [32] When: Always (Call Wolf) [33] ↓ (Call Wolf) [34] On (Call Wolf)* [35] When: Always (Catch Breath) [36] ↑ (Catch Breath) [37] ↓ (Catch Breath) [38] On (Catch Breath)* [39] When: Always (Iron Strike) [40] ↑ (Iron Strike) [41] ↓ (Iron Strike) [42] On (Iron Strike)* [43] When: Always (Arcane Blast) [44] ↑ (Arcane Blast) [45] ↓ (Arcane Blast) [46] On (Arcane Blast)* [47] When: Always (Magic Missile) [48] ↑ (Magic Missile) [49] On (Magic Missile)*
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 22; press + Bandage 3 mp; key Escape; enter Cinderdeep; idle; more"
```

```text
Call 43 of 60, run 7 of 18, about 0.5 hours played
Dungeon cleared! The run is over: 291 kills in all.
... That opens a new tier, and Strangling Roots comes free with it: Rooted enemies lose 2 Health a turn, plus a tenth of your spell power, and you heal that much.
Dungeon cleared | Back to town | Reached floor 21 · 291 kills · 4273 XP earned (kept) | Banked 288 gold, 28 Cinderstone, 16 Fire Salt and brought home 23 items (see your cottage). | Lowest Health: 55 of 143 · 4 Health Potions used | An ember bat followed you home, but the pet house is full. It wandered off again. | 2 pieces of town business waiting at the town hall. | A row has started on the notice board: Peg against The smith. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 22 worth least for 330 gold. | Brought home the Scattered Coin Purse done. Hand it in at the job board. | Grim Jerkin | Harvest Buckler | Grim Ring | Ashen Maul | Lucky Maul | Ashen Short Sword | Mace of the Mind | Maul of the Mind | Leather Cap of Fortune | Amulet of the Scholar | Amulet of Vigor | and 12 more | What did the work | Damage Wolf 37%, Iron Strike 18%, Rattlebone Club 16%, Your weapon 16%, Arcane Blast 12% | Healing Bandage 44%, Regrowth 36%, Potions 20% | Mana Getting hit 60%, Catch Breath 33%, Stairs 7% | Hits taken by Wolf 42%, you 35%, Guard 23% | Hurt most by Ash Cultist 57%, Fire Beetle 21%, Slag Golem 14%
BUTTONS: [1] Back to town
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Warrior Mage Druid cleared first go, lowest Health 55 of 143, wolf 37 percent. Same trick as the first mix: a wolf in front plus a Warrior. Now the same three with a Priest where the Druid was.; press Back to town; go Training hall; press 9; press 6; press Priest; press Put Priest in slot 2; press 9; press Mage; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind)"
```

```text
Call 44 of 60, run 7 of 18, about 0.5 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 50 | 10 talent points to spend | 11623 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 50 | Slot 1 | Mage 37 | ✕ | Slot 2 | Warrior 48 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 10 | Last run | Classes | Adventurer 50POINTS2 FOR YOUR BAR | always | Warrior 48POINTS3 FOR YOUR BAR | slot 2 | Mage 37POINTS2 FOR YOUR BAR | slot 1 | Priest 44 | Druid 38 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Priest in slot 3 | Priest 44 | 190 of 1,506 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | +1 mana · next point at level 46 | Spell power · first point at level 61 | Mend 5 mana · no cooldown | Heal 8 Health, plus your spell power. | Heals 8 | Blessing 5 mana · 8 turn cooldown | Gain 8 Guard, plus your spell power. Guard takes hits before your Health does. | Guard 8 | Guardian Spirit 7 mana · 25 turn coo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 50 [3] Slot 1 Mage 37 [4] ✕ [5] Slot 2 Warrior 48 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 10 [10] Last run [11] Adventurer 50POINTS2 FOR YOUR BAR always [12] Warrior 48POINTS3 FOR YOUR BAR slot 2 [13] Mage 37POINTS2 FOR YOUR BAR slot 1 [14] Priest 44* [15] Druid 38 [16] Put Priest in slot 3
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 16; press 9; press Mage; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press Priest; press + (Devotion); press + (Devotion); press + (Devotion); press + (Greater Mend); press 10"
```

```text
Call 45 of 60, run 7 of 18, about 0.5 hours played
Training hall | Character level 50 | 11623 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 50 | Slot 1 | Mage 37 | ✕ | Slot 2 | Warrior 48 | ✕ | Slot 3 | Priest 44 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | Cinderdeep, floor 21 of 21. You cleared it. | Damage 6,563 | Wolf | 2,455 · 37% | Iron Strike | 1,207 · 18% | Rattlebone Club | 1,063 · 16% | Your weapon | 1,023 · 16% | Arcane Blast | 799 · 12% | Healing 1,137 | Bandage | 498 · 44% | Regrowth | 411 · 36% | Potions | 228 · 20% | Mana 817 | Getting hit | 490 · 60% | Catch Breath | 267 · 33% | Stairs | 60 · 7% | Hits taken by 3,231 | Wolf | 1,364 · 42% | You | 1,137 · 35% | Guard | 730 · 23% | Hurt most by 1,137 | Ash Cultist | 651 · 57% | Fire Beetle | 237 · 21% | Slag Golem | 161 · 14% | Forgemaster | 85 · 7%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 50 [3] Slot 1 Mage 37 [4] ✕ [5] Slot 2 Warrior 48 [6] ✕ [7] Slot 3 Priest 44 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 10"
```

```text
Call 46 of 60, run 7 of 18, about 0.5 hours played
Training hall | Character level 50 | 11623 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 50 | Slot 1 | Mage 37 | ✕ | Slot 2 | Warrior 48 | ✕ | Slot 3 | Priest 44 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Bandage | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Mend | 5 mp | ✕ | Adventurer | + Throw Rock 2 mp | 3 Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Warrior | 1 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 5 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Bandage Adventurer | When: Always | ↑ | ↓ ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 50 [3] Slot 1 Mage 37 [4] ✕ [5] Slot 2 Warrior 48 [6] ✕ [7] Slot 3 Priest 44 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] 3 Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Magic Missile 3 mp [23] 2 Arcane Blast 7 mp [24] + Blink 4 mp [25] 1 Iron Strike 4 mp [26] + War Cry 4 mp [27] + Charge 5 mp [28] + Cleave 5 mp [29] 5 Mend 5 mp [30] + Blessing 5 mp [31] + Guardian Spirit 7 mp [32] + Radiance 8 mp [33] + Consecrate 8 mp [34] Sort it for me [35] When: Health under 75% (Mend) [36] ↓ (Mend) [37] On (Mend)* [38] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [39] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [40] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [41] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [42] When: Always (Bandage) [43] ↑ (Bandage) [44] ↓ (Bandage) [45] On (Bandage)* [46] When: Always (Catch Breath) [47] ↑ (Catch Breath) [48] ↓ (Catch Breath) [49] On (Catch Breath)* [50] When: Always (Iron Strike) [51] ↑ (Iron Strike) [52] ↓ (Iron Strike) [53] On (Iron Strike)* [54] When: Always (Arcane Blast) [55] ↑ (Arcane Blast) [56] On (Arcane Blast)*
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 19; press + Guardian Spirit 7 mp; press Sort it for me; key Escape; enter Cinderdeep; idle; more"
```

```text
Call 47 of 60, run 8 of 18, about 0.5 hours played
Dungeon cleared! The run is over: 271 kills in all.
... | On | Catch Breath Adventurer | When: Always | ↑ | ↓ | On | Iron Strike Warrior | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Always | ↑ | ↓ | On
Dungeon cleared | Back to town | Reached floor 21 · 271 kills · 3740 XP earned (kept) | Banked 192 gold, 20 Cinderstone, 18 Fire Salt and brought home 19 items (see your cottage). | Lowest Health: 45 of 128 · 2 Health Potions used | Town business: Peg's window. The clerk has it at the town hall. | Widow Fenwick pinned something new on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 19 worth least for 287 gold. | Brought home the Old Locket done. Hand it in at the job board. | Forgemaster's Maul | Storm Chain Shirt | Gallows Ring | Sturdy Jerkin | Short Sword of the Mind | Short Sword of Vigor | Jerkin of the Fox | Maul of Embers | Gilded Gloves | Amulet of the Scholar | Maul of Precision | and 8 more | What did the work | Damage Iron Strike 36%, Your weapon 34%, Rattlebone Club 18%, Arcane Blast 12% | Healing Mend 80%, Stairs 14%, Potions 7% | Mana Getting hit 72%, Catch Breath 19%, Stairs 7%, Arcane Feedback 2% | Hits taken by you 51%, Guard 49% | Hurt most by Ash Cultist 52%, Slag Golem 29%, Fire Beetle 14%
BUTTONS: [1] Back to town
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Warrior Mage Priest also cleared now, at level 50, lowest 45 of 128. So the earlier floor 19 fall was partly levels, and with the Druid I had 55 of 143. I did not miss it much in that one. One more go at Mage Priest Druid.; press Back to town; go Training hall; press 9; press 6; press Druid; press Put Druid in slot 2; press 9; more; press 10"
```

```text
Call 48 of 60, run 8 of 18, about 0.5 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 50 | 6 talent points to spend | 12102 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 50 | Slot 1 | Mage 39 | ✕ | Slot 2 | Priest 44 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 6 | Last run | Classes | Adventurer 50POINTS3 FOR YOUR BAR | always | Warrior 48 | Mage 39POINTS2 FOR YOUR BAR | slot 1 | Priest 44POINTS3 FOR YOUR BAR | slot 2 | Druid 38 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Druid in slot 3 | Druid 38 | 294 of 850 XP | It brings company. A crow to make enemies hit softer, a wolf to pull them off you, and a treant for when it's all going wrong, with roots and thorns to go around them. You heal a little every turn too, whatever else you're doing, so it's worth something next to any other class. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Regrowth heals you for 1% of your max Health every turn, in a fight or out of one. | Stat growth | +3 Health · next point at level 51 | +1 mana · next point at level 68 | Spell power · first point at level 73 | Summon Crow 4 mana · 15 turn coo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 50 [3] Slot 1 Mage 39 [4] ✕ [5] Slot 2 Priest 44 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 6 [10] Last run [11] Adventurer 50POINTS3 FOR YOUR BAR always [12] Warrior 48 [13] Mage 39POINTS2 FOR YOUR BAR slot 1 [14] Priest 44POINTS3 FOR YOUR BAR slot 2 [15] Druid 38* [16] Put Druid in slot 3
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 16; press 9; press Druid; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); key Escape; wear Staff of the Fox; go Training hall; press 10"
```

```text
Call 49 of 60, run 8 of 18, about 0.5 hours played
You equip Staff of the Fox (level 42) instead of Rattlebone Club. It needs both hands, so Hedge Knight's Buckler has come off. You have another Staff of the Fox at level 39 and 28: say the level to pick that one.
Training hall | Character level 50 | 12102 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 50 | Slot 1 | Mage 39 | ✕ | Slot 2 | Priest 44 | ✕ | Slot 3 | Druid 38 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | Cinderdeep, floor 21 of 21. You cleared it. | Damage 5,651 | Iron Strike | 2,007 · 36% | Your weapon | 1,921 · 34% | Rattlebone Club | 1,026 · 18% | Arcane Blast | 697 · 12% | Healing 1,559 | Mend | 1,246 · 80% | Stairs | 211 · 14% | Potions | 102 · 7% | Mana 1,356 | Getting hit | 974 · 72% | Catch Breath | 252 · 19% | Stairs | 100 · 7% | Arcane Feedback | 30 · 2% | Hits taken by 3,203 | You | 1,626 · 51% | Guard | 1,577 · 49% | Hurt most by 1,626 | Ash Cultist | 843 · 52% | Slag Golem | 470 · 29% | Fire Beetle | 222 · 14% | Forgemaster | 56 · 3% | Ember Bat | 35 · 2%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 50 [3] Slot 1 Mage 39 [4] ✕ [5] Slot 2 Priest 44 [6] ✕ [7] Slot 3 Druid 38 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 10"
```

```text
Call 50 of 60, run 8 of 18, about 0.5 hours played
Training hall | Character level 50 | 12102 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 50 | Slot 1 | Mage 39 | ✕ | Slot 2 | Priest 44 | ✕ | Slot 3 | Druid 38 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Summon Crow | 4 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Guardian Spirit | 7 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Mend | 5 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Priest | 5 Mend 5 mp | + Blessing 5 mp | 3 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Druid | 1 Summon Crow 4 mp | + Entangle 3 mp | + Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Guardian Spirit Priest | When: Always | ↑ | ↓ | O ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 50 [3] Slot 1 Mage 39 [4] ✕ [5] Slot 2 Priest 44 [6] ✕ [7] Slot 3 Druid 38 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Magic Missile 3 mp [23] 2 Arcane Blast 7 mp [24] + Blink 4 mp [25] 5 Mend 5 mp [26] + Blessing 5 mp [27] 3 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] 1 Summon Crow 4 mp [31] + Entangle 3 mp [32] + Call Wolf 6 mp (greyed: Sort it for me) [33] When: Health under 75% (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [37] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [38] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [39] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [40] When: Always (Guardian Spirit) [41] ↑ (Guardian Spirit) [42] ↓ (Guardian Spirit) [43] On (Guardian Spirit)* [44] When: Always (Summon Crow) [45] ↑ (Summon Crow) [46] ↓ (Summon Crow) [47] On (Summon Crow)* [48] When: Always (Catch Breath) [49] ↑ (Catch Breath) [50] ↓ (Catch Breath) [51] On (Catch Breath)* [52] When: Always (Arcane Blast) [53] ↑ (Arcane Blast) [54] On (Arcane Blast)*
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 30; press 27; press + Call Wolf 6 mp; press + Magic Missile 3 mp; press Sort it for me; key Escape; enter Cinderdeep; idle; more"
```

```text
Call 51 of 60, run 8 of 18, about 0.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 50 | 12102 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 50 | Slot 1 | Mage 39 | ✕ | Slot 2 | Priest 44 | ✕ | Slot 3 | Druid 38 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Magic Missile | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Mend | 5 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Mage | 3 Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | Priest | 5 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Druid | + Summon Crow 4 mp | + Entangle 3 mp | 1 Call Wolf 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | Call Wolf Druid | When: Always | ↑ | ↓ | On | Catch B ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 50 [3] Slot 1 Mage 39 [4] ✕ [5] Slot 2 Priest 44 [6] ✕ [7] Slot 3 Druid 38 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Magic Missile 3 mp [23] 2 Arcane Blast 7 mp [24] + Blink 4 mp [25] 5 Mend 5 mp [26] + Blessing 5 mp [27] + Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] + Summon Crow 4 mp [31] + Entangle 3 mp [32] 1 Call Wolf 6 mp (greyed: Sort it for me) [33] When: Health under 75% (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [37] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [38] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [39] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [40] When: Always (Call Wolf) [41] ↑ (Call Wolf) [42] ↓ (Call Wolf) [43] On (Call Wolf)* [44] When: Always (Catch Breath) [45] ↑ (Catch Breath) [46] ↓ (Catch Breath) [47] On (Catch Breath)* [48] When: Always (Arcane Blast) [49] ↑ (Arcane Blast) [50] ↓ (Arcane Blast) [51] On (Arcane Blast)* [52] When: Always (Magic Missile) [53] ↑ (Magic Missile) [54] On (Magic Missile)*
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "key Escape; enter Cinderdeep; idle; more"
```

```text
Call 52 of 60, run 9 of 18, about 0.6 hours played
You fell on floor 19 of 21 (A Slag Golem got you), so the run is over: 242 kills in all.
...reath Adventurer | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Always | ↑ | ↓ | On | Magic Missile Mage | When: Always | ↑ | ↓ | On
You fell | Back to town | A Slag Golem got you | On floor 19 of 21 | Kept 1,843 experience and 86 of 172 gold | Kept your best find: Borrowed Staff | Lost everything else you found | 3 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Wynn Gale, a shepherd, has asked to move to Millbrook. The dossier's at the town hall. | There's room for 500 pieces in your stash, so Peg bought the 2 worth least for 32 gold. | Helped the Fretful Herbalist done. Hand it in at the job board. | What did the work | Damage Arcane Blast 56%, Magic Missile 37%, Your weapon 4%, Wolf 3% | Healing Regrowth 46%, Potions 40%, Mend 12%, Stairs 2% | Mana Gear 52%, Catch Breath 23%, Arcane Feedback 15%, Stairs 9% | Hits taken by you 79%, Wolf 21% | Hurt most by Slag Golem 65%, Ash Cultist 23%, Ember Bat 10%
BUTTONS: [1] Back to town
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Mage Priest Druid again at level 50: floor 19, and the wolf did 3 percent. That trio never cleared. It has no front line and runs on potions. Last go: Warrior Priest Druid with Entangle and Strangling Roots.; press Back to town; wear Rattlebone Club; wear Hedge Knight's Buckler 30; go Training hall; press 9; press 4; press Warrior; press Put Warrior in slot 3; press 9; press Reset all"
```

```text
Call 53 of 60, run 9 of 18, about 0.6 hours played
Noted.
You equip Rattlebone Club (level 30) instead of Staff of the Fox.
You equip Hedge Knight's Buckler (level 30).
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 51 | 6 talent points to spend | 12220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 51 | Slot 1 | Priest 45 | ✕ | Slot 2 | Druid 38 | ✕ | Slot 3 | Warrior 48 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Classes | Adventurer 51POINTS | always | Warrior 48POINTS | slot 3 | Mage 39 | Priest 45POINTS | slot 1 | Druid 38POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Warrior 48 | 1,711 of 2,205 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +3 Health · next point at level 51 | +1 armor · next point at level 73 | +1 weapon damage · next point at level 49 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 17–20 (130% of your weapon's 13–15) | War Cry ON YOUR BAR 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer f ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 51 [3] Slot 1 Priest 45 [4] ✕ [5] Slot 2 Druid 38 [6] ✕ [7] Slot 3 Warrior 48 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 6 [12] Last run [13] Adventurer 51POINTS always [14] Warrior 48POINTS slot 3* [15] Mage 39 [16] Priest 45POINTS slot 1 [17] Druid 38POINTS slot 2 [18] Take Warrior out
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 11; press Reset all; press Warrior; press + (Heavy Blows); press + (Heavy Blows); press + (Heavy Blows); press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press Druid; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur)"
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); press 10"
```

```text
Call 54 of 60, run 9 of 18, about 0.6 hours played
Training hall | Character level 51 | 4 talent points to spend | 12220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 51 | Slot 1 | Priest 45 | ✕ | Slot 2 | Druid 38 | ✕ | Slot 3 | Warrior 48 | ✕ | Classes | Ability bar | Talents and builds 4 | Last run | Talents · 4 of 16 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Druid POINTS | Warrior POINTS | Druid tree · 6 points Reset | Tier 1 | Barkhide | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Thick Fur | 3 / 3 | Your summons have 15% more Health per rank. (45% more total) | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Good Company | Yours | Regrowth heals you twice as much while you've got a summon out. | Free once tier 2 opens. | Tier 3 | Sharp Fangs | 0 / 3 | Your summons hit 15% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage and lasts a turn longer per rank. | + | − | Pack Bond | Yours | Your crow stays for the rest of the run, and your wolf sta ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 51 [3] Slot 1 Priest 45 [4] ✕ [5] Slot 2 Druid 38 [6] ✕ [7] Slot 3 Warrior 48 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 4* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Priest POINTS [16] Druid POINTS* [17] Warrior POINTS [18] Reset [19] + (Wild Heart) [20] − (Thick Fur) [21] + (Wild Stride) [22] + (Sharp Fangs) [23] + (Briars)
```

```text
Call 55 of 60, run 9 of 18, about 0.6 hours played
Training hall | Character level 51 | 1 talent point to spend | 12220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 51 | Slot 1 | Priest 45 | ✕ | Slot 2 | Druid 38 | ✕ | Slot 3 | Warrior 48 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Ability bar · 5 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Iron Strike | 4 mp | ✕ | 3 | War Cry | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Mend | 5 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 5 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Druid | + Summon Crow 4 mp | + Entangle 3 mp | 1 Call Wolf 6 mp | Warrior | 2 Iron Strike 4 mp | 3 War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Health under 75% | ↑ | ↓ | On | Health under | any | 100% | 75% | 50% | 25% | Mana under | any | 100% | 75% | 50% | 25% | Mana over | any | 25% | 50% | 75% | Enemies in sight | any | none | 2+ | 3+ | 4+ | War Cry Warrior  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 51 [3] Slot 1 Priest 45 [4] ✕ [5] Slot 2 Druid 38 [6] ✕ [7] Slot 3 Warrior 48 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Mend 5 mp [23] + Blessing 5 mp [24] + Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] + Summon Crow 4 mp [28] + Entangle 3 mp [29] 1 Call Wolf 6 mp [30] 2 Iron Strike 4 mp [31] 3 War Cry 4 mp [32] + Charge 5 mp [33] + Cleave 5 mp (greyed: Sort it for me) [34] When: Health under 75% (Mend) [35] ↓ (Mend) [36] On (Mend)* [37] any 100% 75% 50% 25% = 75% of {any / 100% / 75% / 50% / 25%} [38] any 100% 75% 50% 25% = any of {any / 100% / 75% / 50% / 25%} [39] any 25% 50% 75% = any of {any / 25% / 50% / 75%} [40] any none 2+ 3+ 4+ = any of {any / none / 2+ / 3+ / 4+} [41] When: Always (War Cry) [42] ↑ (War Cry) [43] ↓ (War Cry) [44] On (War Cry)* [45] When: Always (Call Wolf) [46] ↑ (Call Wolf) [47] ↓ (Call Wolf) [48] On (Call Wolf)* [49] When: Always (Catch Breath) [50] ↑ (Catch Breath) [51] ↓ (Catch Breath) [52] On (Catch Breath)* [53] When: Always (Iron Strike) [54] ↑ (Iron Strike) [55] On (Iron Strike)*
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "press 31; press + Entangle 3 mp; press 11; press Druid; press + (Creeping Roots); key Escape; enter Cinderdeep; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 56 of 60, run 10 of 18, about 0.7 hours played
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Crooked Bow, Mace of the Fox.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Mace of Embers, Jerkin of Precision.
Wolf 75 | Guard 22 | Health 143 / 143 | Mana 4 / 20 | Cinderdeep · floor 5 / 21 | Menu O
No enemies in sight.
With you: Wolf (+ on a map), 75/87 Health, beside you.
Log: The Fire Beetle dies. (+4 XP) / You pick up 2 gold. / You pick up 2 gold. / You pick up a Mana Potion. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Call Wolf 6 mp (dimmed: you can't use it right now) [12] 2 Iron Strike 4 mp [13] 3 Entangle 3 mp [14] 4 Catch Breath 0 mp 2 kills [15] 5 Mend 5 mp (dimmed: you can't use it right now) [16] H 4 [17] M 1 [18] T 1 [19] B Bag 4 [20] Spc Wait [21] Enter Descend
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 57 of 60, run 10 of 18, about 0.7 hours played
Floor explored, 16 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Boots of Vigor, Midnight Short Sword.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt, Short Sword of the Fox, Ring of the Scholar, Staff of the Fox.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Tome of Vigor, Maul of Vigor.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Tome, Sharp Short Sword, Boots.
Floor explored, 9 kills. You stand on the stairs (key Enter uses it). Gear found: Maul of the Fox.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Bitter Amulet, Chain Shirt.
Wolf 84 | Guard 17 | Health 143 / 143 | Mana 10 / 20 | Cinderdeep · floor 13 / 21 | Menu O
No enemies in sight.
With you: Wolf (+ on a map), 84/102 Health, beside you.
Log: Your Guard soaks up the Ash Cultist's hit. / The Ash Cultist dies. (+11 XP) / You pick up 27 gold. / The Ember Bat dies. (+7 XP) / You find Bitter Amulet (rare). / You pick up 3 gold. / You find Chain Shirt (normal). / The Fire Beetle is Rooted. / You hit the Fire Beetle for 27. / The Fire Beetle dies. (+8 XP) / Catch Breath. / The Fire Beetle dies. (+8 XP) / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Opened the Smuggler's Strongbox Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Call Wolf 6 mp [12] 2 Iron Strike 4 mp [13] 3 Entangle 3 mp [14] 4 Catch Breath 0 mp 2 kills [15] 5 Mend 5 mp [16] H 7 [17] M 0 [18] T 1 [19] B Bag 18 [20] Spc Wait [21] Enter Descend
```

```text
Call 58 of 60, run 10 of 18, about 0.9 hours played
Floor explored, 15 kills. You stand on the stairs (key Enter uses it).
Floor explored, 18 kills. You stand on the stairs (key Enter uses it). Gear found: Tome of Embers, Sturdy Jerkin.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Vigor, Amulet of the Mind, Tome.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Jerkin of the Fox.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Borrowed Bow.
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Greataxe.
Floor explored, 12 kills. You stand on the way home (key Enter uses it). Gear found: Short Sword of Precision, Gilded Amulet.
Wolf 42 | Guard 14 | Health 98 / 143 | Mana 17 / 21 | Cinderdeep · floor 21 / 21 | Menu O
No enemies in sight.
With you: Wolf (+ on a map), 42/109 Health, beside you.
Log: You hit the Forgemaster for 10. / The Forgemaster dies. (+1489 XP) / Priest reaches level 46! / Druid reaches level 40! / New ability: Thornskin. / A way home opens where the Forgemaster fell. / The Fire Beetle hits you for 10. / The Fire Beetle hits you for 6. / You hit the Fire Beetle for 22. / The Fire Beetle dies. (+10 XP) / The Fire Beetle dies. (+10 XP) / You find Short Sword of Precision (magic). / You find Gilded Amulet (magic). / The way home. Press Enter to leave with your loot.
Objectives: Objectives ▾ J | Opened the Smuggler's Strongbox Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Call Wolf 6 mp [12] 2 Iron Strike 4 mp [13] 3 Entangle 3 mp [14] 4 Catch Breath 0 mp [15] 5 Mend 5 mp [16] H 8 [17] M 0 [18] T 1 [19] B Bag 28 [20] Spc Wait [21] Enter Go home
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "say Cleared by hand with Warrior Priest Druid, Health 98 of 143 at the end and 7 or so potions unused. Wolf in front, Entangle on the beetles for Heartrot. Best Druid run I had. Daft bit: Thornskin unlocked on the Forgemaster, the last kill of the dungeon.; key Enter; more"
```

```text
Call 59 of 60, run 10 of 18, about 0.9 hours played
Noted.
...| When: Always | ↑ | ↓ | On | Call Wolf Druid | When: Always | ↑ | ↓ | On | Catch Breath Adventurer | When: Always | ↑ | ↓ | On | Iron Strike Warrior | When: Always | ↑ | ↓ | On | That opens a new tier, and Strangling Roots comes free with it: Rooted enemies lose 2 Health a turn, plus a tenth of your spell power, and you heal that much.
Dungeon cleared | Back to town | Reached floor 21 · 292 kills · 4144 XP earned (kept) | Banked 557 gold, 39 Cinderstone, 19 Fire Salt and brought home 28 items (see your cottage). | Lowest Health: 87 of 143 · 4 Mana Potions used | An ember bat followed you home, took one sniff at the pet house and left. It needs mucking out. | 3 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 27 worth least for 432 gold. | Opened the Smuggler's Strongbox done. Hand it in at the job board. | Played by hand: monsters dropped supplies 15% more often this run. | Borrowed Bow | Bitter Amulet | Midnight Short Sword | Crooked Bow | Short Sword of Precision | Gilded Amulet | Sharp Greataxe | Tome of Embers | Hand Axe of Vigor | Amulet of the Mind | Jerkin of the Fox | and 17 more | What did the work | Damage Wolf 43%, Iron Strike 18%, Your weapon 15%, Rattlebone Club 14%, Strangling Roots 11% | Healing Regrowth 69%, Strangling Roots 31% | Mana Getting hit 55%, Catch Breath 31%, Stairs 9%, Potions 6% | Hits taken by Wolf 47%, Guard 31%, you 22% | Hurt most by Ash Cultist 50%, Slag Golem 22%, Fire Beetle 21% | Never used Mend (waiting on the conditions you set)
BUTTONS: [1] Back to town
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/druid-45/play "journal The rebuilt Druid is not the one I would leave at home any more, if there is a Warrior. A wolf out front with Pack Bond cleared Cinderdeep first try, after six tries in each of my old games. With a Mage and a Priest it never got past floor 20 for me: nothing in that lot makes mana and the wolf was not enough of a wall."
```

```text
Call 60 of 60, run 10 of 18, about 0.9 hours played
Written in your journal.
(The panel looks the same as last turn.)
BUTTONS: [1] Back to town
```

## Report

Biscuit's report (60/60 calls, 10/18 runs, all in Cinderdeep)

**Mixes**
- **Warrior, Priest, Druid:** cleared first Idle try at level 45 (lowest Health 42/141), and by hand with Entangle at 51 (87/143). Wolf did 32-43%; Crow 22% in the first. Without it (Mage in), fell on floor 19 at level 47. Missed it.
- **Mage, Priest, Druid:** never cleared. Floor 18 by hand, then floors 20, 19, 10 (my bad bar) and 19. The Mage did about 90%, the wolf 3-13%. With a Warrior instead of the Druid, cleared at level 50. Didn't miss it.
- **Warrior, Mage, Druid:** cleared first try (55/143). Wolf 37%; the Mage was along for the ride (Arcane Blast 12%). With a Priest instead, also cleared (45/128). Missed it a little.

The last two comparisons share one Warrior, Mage, Priest run. Levels and gear rose throughout, so treat the gaps as rough.

**Best to worst**
1. Call Wolf with Pack Bond: most damage, 42-47% of hits taken in Warrior mixes.
2. Passive heal with Good Company.
3. Entangle with Strangling Roots: 11% of damage, 31% of healing.
4. Summon Crow: 22% from one cast.
5. Thick Fur, Sharp Fangs.
6. Barkhide, one rank of Creeping Roots.
7. Bottom: Wild Heart (+1 spell power is too little to notice) and Briars before Thornskin.

Thornskin arrived on my last kill, and I never saw Grove Guardian.

**Fun?** Yes. The wolf and crow following me downstairs is lovely. It's no longer automatically left at home.

**One change:** give the Druid some mana back when its summons or rooted enemies kill. Casters with it ran dry.

**Oddity:** end cards twice said Mend was never used, "waiting on the conditions you set" (Health under 75%), even on a run where my lowest was 61%.

Journal written. I didn't hand in the finished jobs.

```text
{"success":true,"message":"Report delivered to your caller."}
```
