# Biscuit's second laps, level 100

Started 2026-12-23 09:04 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Read the file /tmp/claude-0/s/535855875800/scratchpad/prompt-laps2-100.txt and do exactly what it says. It has everything you need. Your final message should be the report it asks for.
```

### 1

```text
/tmp/claude-0/s/535855875800/scratchpad/prompt-laps2-100.txt
```

```text
1	You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.
2	
3	This is a one-off, on an older save of yours: the level 100 one, with everything you'd got by the end of your laps. Your real games are safe.
4	
5	You did laps of the Delve on this save with a handful of different classes, and we've changed things because of what you said. Thank you for that, it was really useful. Now we'd like to know whether they're better, no different or worse. What's new: 
6	  1. The Ability bar tab in the Training hall shows the order Auto goes through your abilities, under your bar, with a "Sort it for me" button. It also says if nothing on your bar heals you or makes mana.
7	  2. The Druid's Overgrowth heals you for as long as you stand in it, and the wolf bites harder.
8	  3. Bosses in the Delve are tougher, and the end card says how much Health you had left after each one.
9	  4. The gear stand has a Uniques filter.
10	  5. Hedge Knight's Buckler, Gravedigger's Gloves and Gambler's Knucklebone do something new.
11	  6. The Delve pays less XP than it did.
12	
13	
14	Take these down, always from the bottom of your ladder: 
15	  - Druid, Rogue and Necromancer again. You got to 191 to 220 with it.
16	  - Druid, Pyromancer and Esotericist, the best Druid set our bots found.
17	  - Priest, Druid and Rogue again (210 and 214 last time).
18	  - Paladin, Rogue and Ranger. You've got the furthest with it on another save, and our bots don't rate it at all. Who's right?
19	  - One of your own, any three you've never put together.
20	
21	
22	- For each: set the classes, the bar, the talents (resetting is free) and the gear up as well as you can. One or two trips each. If the end card shows you a mistake, fix it and go again.
23	- `say` who did the work and who was along for the ride, and anything that's different from last time.
24	- Did you notice the bosses this time? Did any of them end a trip, or come close?
25	- Do one trip by hand, on whichever you like most, from the bottom of the ladder: `idle` until it's getting dangerous, then `fight` and `go` yourself and try for the next landing. Was it tense, or just slow?
26	- Look at the uniques in your stash again. Is there one you want to build around that you haven't tried? Try it.
27	
28	You have up to 65 calls and 25 trips. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 350 words: a line for each build (classes, the floor it fell on each trip, what ended it, who did the work), then each change and whether it's better, no different or worse, then the one thing you'd change next.
29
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
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "notes; look"
```

```text
Call 1 of 65, run 0 of 25, about 0.0 hours played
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
Millbrook | Biscuit | 128120 gold | Character level 100 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Chapterhouse, Guild Hall, Library, Chapel, Barracks, Card den, Museum
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: hand in your 26 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "go Training hall; more"
```

```text
Call 2 of 65, run 0 of 25, about 0.0 hours played
That was all of it.
Training hall | Character level 100 | 2 talent points to spend | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100POINTS | slot 1 | Pyromancer 96 | Mage 100POINTS | slot 3 | Priest 100POINTS | slot 2 | Druid 100 | Rogue 100 | Paladin 96 | Necromancer 100 | Esotericist 96 | Ranger 100 | Apothecary 98 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 100 | Max level | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +7 Health | +2 armor | +4 weapon damage | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 25–49 (130% of your weapon's 19–38) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 5  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 2 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100POINTS slot 1* [15] Pyromancer 96 [16] Mage 100POINTS slot 3 [17] Priest 100POINTS slot 2 [18] Druid 100 [19] Rogue 100 [20] Paladin 96 [21] Necromancer 100 [22] Esotericist 96 [23] Ranger 100 [24] Apothecary 98 [25] Take Warrior out
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 4; press Druid 100; more"
```

```text
Call 3 of 65, run 0 of 25, about 0.0 hours played
...turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 29–57 (150% of your weapon's 19–38) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 17–34 (90% of your weapon's 19–38) | STILL TO COME | Bloodlust from a quest
Training hall | Character level 100 | 8 talent points to spend | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Priest 100 | ✕ | Slot 2 | Mage 100 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 8 | Last run | Classes | Adventurer 100POINTS3 FOR YOUR BAR | always | Warrior 100 | Pyromancer 96 | Mage 100POINTS4 FOR YOUR BAR | slot 2 | Priest 100POINTS3 FOR YOUR BAR | slot 1 | Druid 100 | Rogue 100 | Paladin 96 | Necromancer 100 | Esotericist 96 | Ranger 100 | Apothecary 98 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Druid in slot 3 | Druid 100 | Max level | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush that hides you and heals you. You bring it for one or two of those, not all of them. It suits anyone who fights from a distance. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +7 Health | +2 mana | +1 spell power | Entangle 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 100 [4] ✕ [5] Slot 2 Mage 100 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 8 [10] Last run [11] Adventurer 100POINTS3 FOR YOUR BAR always [12] Warrior 100 [13] Pyromancer 96 [14] Mage 100POINTS4 FOR YOUR BAR slot 2 [15] Priest 100POINTS3 FOR YOUR BAR slot 1 [16] Druid 100* [17] Rogue 100 [18] Paladin 96 [19] Necromancer 100 [20] Esotericist 96 [21] Ranger 100 [22] Apothecary 98 [23] Put Druid in slot 3
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 4; press 4; press Druid 100; press Put Druid in slot 1; press Rogue 100; press Put Rogue in slot 2; press Necromancer 100; press Put Necromancer in slot 3; press Ability bar; more"
```

```text
Call 4 of 65, run 0 of 25, about 0.0 hours played
...archer can still shoot. | Call Wolf 6 mana · 20 turn cooldown | A wolf comes to fight beside you for 12 turns, or until it dies. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Thornskin 5 mana · 12 turn cooldown | For 6 turns, anything that hits you up close takes 3 damage, plus your spell power. | Thorns 3 | Overgrowth 6 mana · 15 turn cooldown | Brush grows over the open ground around you, 5x5, for 10 turns. Nobody can see through it, archers included, but anyone can walk through. You heal 2 Health for each turn you're standing in it. Your spell power adds to the total, spread over those turns. | STILL TO COME | Grove Guardian from a quest
Training hall | Character level 100 | 30 talent points to spend | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Necromancer 100 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Thornskin | 5 mp | ✕ | 3 | Overgrowth | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Druid | 5 Entangle 3 mp | 1 Call Wolf 6 mp | 2 Thornskin 5 mp | 3 Overgrowth 6 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Necromancer | + Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Entangle Druid | ↑ | ↓ | On | Call Wolf Druid | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Thornskin Druid | ↑ | ↓ | On | Overgrowth Druid | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Necromancer 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Entangle 3 mp [23] 1 Call Wolf 6 mp [24] 2 Thornskin 5 mp [25] 3 Overgrowth 6 mp [26] + Backstab 2 mp [27] + Shadowstep 3 mp [28] + Mark for Death 3 mp [29] + Killing Spree 6 mp [30] + Raise Dead 4 mp [31] + Bone Spear 3 mp [32] + Corpse Explosion 4 mp [33] + Army of the Dead 10 mp [34] Sort it for me [35] ↓ (Entangle) [36] On (Entangle)* [37] ↑ (Call Wolf) [38] ↓ (Call Wolf) [39] On (Call Wolf)* [40] ↑ (Catch Breath) [41] ↓ (Catch Breath) [42] On (Catch Breath)* [43] ↑ (Thornskin) [44] ↓ (Thornskin) [45] On (Thornskin)* [46] ↑ (Overgrowth) [47] On (Overgrowth)*
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Talents and builds; more; more"
```

```text
Call 5 of 65, run 0 of 25, about 0.0 hours played
That was all of it.
That was all of it.
Training hall | Character level 100 | 30 talent points to spend | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Necromancer 100 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart, i ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Necromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Rogue POINTS [17] Necromancer POINTS* [18] + (Dark Pact) [19] + (Grave Dust) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Druid POINTS; more"
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Rogue POINTS; more"
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Necromancer POINTS; more"
```

```text
Call 6 of 65, run 0 of 25, about 0.0 hours played
...t bursts for 4 damage, plus your spell power, on every enemy next to it. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Volatile | 0 / 3 | Corpse Explosion does 2 more damage per rank. | + | − | Shallow Graves | 0 / 3 | Corpses last 5 turns longer per rank. | + | − | Bone Archers | Milestone | Your Skeletons shoot at enemies up to 4 tiles away when nothing's next to them. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Sharpened Bone | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Rabble | 0 / 3 | Army of the Dead lasts 3 turns longer per rank. | + | − | Grim Harvest | Milestone | Corpse Explosion heals you 2 for each enemy it hits. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Deathly | 0 / 3 | +5% spell damage per rank. | + | − | Unliving | 0 / 3 | +4 max Health and +2 max mana per rank. | + | − | Bone Prison | Milestone | Bone Spear Roots everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Necromancer's capstone trial | Lord of the Dead | Milestone | Capstone. Your summons add your spell power to every hit, and Skeletons from Raise Dead stay until they die. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 30 talent points to spend | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Necromancer 100 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Necromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS* [16] Rogue POINTS [17] Necromancer POINTS [18] + (Barkhide) [19] + (Wild Heart) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

```text
Call 7 of 65, run 0 of 25, about 0.0 hours played
...Spend 9 more points above | Thicket | 0 / 3 | Overgrowth lasts 3 turns longer per rank. | + | − | Rootwise | 0 / 3 | Rooted enemies take 5% more damage from you per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Call Wolf comes back 3 turns sooner per rank. | + | − | Alpha | Milestone | Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Creeping Roots | 0 / 3 | Entangle's roots hold 1 turn longer per rank. | + | − | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Hidden Paths | Milestone | While you stand in Overgrowth, enemies that can't see you lose track of you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 30 talent points to spend | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Necromancer 100 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An en ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Necromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Rogue POINTS* [17] Necromancer POINTS [18] + (Sharp Edges) [19] + (Ruthless) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

```text
Call 8 of 65, run 0 of 25, about 0.0 hours played
...emy that dies while Bleeding counts for Cutthroat wherever it is. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Exposed | 0 / 3 | Marked enemies take 10% more damage from you per rank. | + | − | Keen Blades | 0 / 3 | +1 weapon damage per rank. | + | − | Ambush | Milestone | Shadowstep dazes the enemy you step behind for 1 turn. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Deep Cuts | 0 / 3 | Backstab hits 10% harder per rank. | + | − | Swift Death | 0 / 3 | Killing Spree lasts 2 turns longer per rank. | + | − | Open Season | Milestone | Mark for Death costs no mana and comes back 4 turns sooner. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Nimble | 0 / 3 | +2% dodge chance per rank. | + | − | Exploit | 0 / 3 | Every hit on an enemy that isn't paying attention to you does 20% more per rank. | + | − | Ghost Step | Milestone | Shadowstep doesn't take a turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Rogue's capstone trial | Assassin | Milestone | Capstone. Cutthroat gives double mana, and your first hit after a Shadowstep is always a critical hit. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 30 talent points to spend | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Necromancer 100 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart, i ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Necromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Rogue POINTS [17] Necromancer POINTS* [18] + (Dark Pact) [19] + (Grave Dust) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 18; press 18; press 18"
```

```text
Call 9 of 65, run 0 of 25, about 0.0 hours played
Training hall | Character level 100 | 27 talent points to spend | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Necromancer 100 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Necromancer tree · 3 points Reset | Tier 1 | Dark Pact | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Yours | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart, it b ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Necromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Rogue POINTS [17] Necromancer POINTS* [18] Reset [19] − (Dark Pact) [20] + (Grave Dust) [21] + (Sturdy Bones) [22] + (Soul Harvest) [23] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [24] Delete [25] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [26] Delete [27] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [28] Delete [29] Build name [30] Save
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press + (Sturdy Bones); press + (Sturdy Bones); press + (Sturdy Bones); press + (Soul Harvest); press + (Soul Harvest); press + (Soul Harvest); press + (Sharp Bones); press + (Sharp Bones); press + (Sharp Bones); press + (Volatile); press + (Volatile); press + (Volatile); press + (Sharpened Bone); press + (Sharpened Bone); press + (Sharpened Bone); press Druid POINTS; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Wild Heart); press + (Wild Heart); press + (Wild Heart); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); press + (Thicket); press + (Thicket); press + (Thicket); press Ability bar"
```

```text
Call 10 of 65, run 0 of 25, about 0.0 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 100 | 12 talent points to spend | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Necromancer 100 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Necromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS* [16] Rogue POINTS [17] Necromancer POINTS [18] + (Barkhide) [19] + (Wild Heart) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Wild Heart); press + (Wild Heart); press + (Wild Heart); press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); press + (Thicket); press + (Thicket); press + (Thicket); press Ability bar; more"
```

```text
Call 11 of 65, run 0 of 25, about 0.0 hours played
...Spend 9 more points above | Thicket | 0 / 3 | Overgrowth lasts 3 turns longer per rank. | + | − | Rootwise | 0 / 3 | Rooted enemies take 5% more damage from you per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Call Wolf comes back 3 turns sooner per rank. | + | − | Alpha | Milestone | Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Creeping Roots | 0 / 3 | Entangle's roots hold 1 turn longer per rank. | + | − | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Hidden Paths | Milestone | While you stand in Overgrowth, enemies that can't see you lose track of you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 128120 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Necromancer 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Thornskin | 5 mp | ✕ | 3 | Overgrowth | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Druid | 5 Entangle 3 mp | 1 Call Wolf 6 mp | 2 Thornskin 5 mp | 3 Overgrowth 6 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Necromancer | + Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Entangle Druid | ↑ | ↓ | On | Call Wolf Druid | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Thornskin Druid | ↑ | ↓ | On | Overgrowth Druid | ↑ | ↓ | On | That opens a new tier, and Alpha comes free with it: Call  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Necromancer 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Entangle 3 mp [23] 1 Call Wolf 6 mp [24] 2 Thornskin 5 mp [25] 3 Overgrowth 6 mp [26] + Backstab 2 mp [27] + Shadowstep 3 mp [28] + Mark for Death 3 mp [29] + Killing Spree 6 mp [30] + Raise Dead 4 mp [31] + Bone Spear 3 mp [32] + Corpse Explosion 4 mp [33] + Army of the Dead 10 mp [34] Sort it for me [35] ↓ (Entangle) [36] On (Entangle)* [37] ↑ (Call Wolf) [38] ↓ (Call Wolf) [39] On (Call Wolf)* [40] ↑ (Catch Breath) [41] ↓ (Catch Breath) [42] On (Catch Breath)* [43] ↑ (Thornskin) [44] ↓ (Thornskin) [45] On (Thornskin)* [46] ↑ (Overgrowth) [47] On (Overgrowth)*
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 2 Thornskin 5 mp; press 4 Catch Breath 0 mp; press 5 Entangle 3 mp; press + Raise Dead 4 mp; press + Corpse Explosion 4 mp; press + Bone Spear 3 mp; press Sort it for me; key Escape; items"
```

```text
Call 12 of 65, run 0 of 25, about 0.0 hours played
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Cinderlash (unique, level 98, weapon): 12–31 damage, Your weapon hits set enemies Burning for 12 damage a turn, Whatever you kill bursts, doing 15 damage to everything next to it, Your hits do 15% more damage to Burning enemies, +5% crit chance, +17 Health, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. | [chest] Martyr's Shroud (unique, level 110, chest): Once a turn, gain 25 Guard when you're hit without any, +46 Health, Healing is 10% stronger, +4 armor, Stitched from a saint's robes. It looks after whoever's inside it, whether they deserve it or not. | [helmet] Ram's Brow (unique, level 97, helmet): Your weapon hits do extra damage, 30% of your armor, +8 armor, +26 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Mire Mother's Locket (unique, level 98, amulet): Healing past full Health becomes Guard, up to 25% of your Health, Healing is 20% stronger, Potions do 20% more, +23 Health, There's a lock of hair inside. You don't want to know whose. | [boots] Cobbler's Last Hope (unique, level 96, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +17 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health | [offhand] Hedge Knight's Buckler (unique, level 108, offhand): 10% chance a weapon hit stuns the enemy for a turn, +12 armor, +19 Health, +5% dodge, There's a dent in it shaped exactly like a goblin.
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Honest Gloves (rare, level 101, gloves): +2% crit chance, +5% dodge, +5 spell power, +24 Health {if equipped: -3 damage, +3 Health, +1 spell power} | ▲ Corpse-Candle (unique, level 98, amulet): Whatever you kill bursts, doing 19 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +5 spell power, +17 Health, A stub of grave-wax on a chain. It lights itself. {if equipped: -6 Health, +5 spell power} | ▲ Ashen Marshal's Plate (unique, level 95, chest): You take 8% less damage for each enemy next to you after the first, +14 armor, +26 Health, Grey all the way through, and it still stands to attention when you put it down. {if equipped: -20 Health, +10 armor} | Bitter Tome (rare, level 115, offhand): +10% spell damage, +4 spell power, +26 Health, +8 mana {if equipped: +7 Health, -12 armor, +8 mana, +4 spell power, -12 % of a monster hit turned away} | Widow's Short Sword (rare, level 115, weapon): 18–26 damage, +26 Health, +4 weapon damage {if equipped: +4.5 damage, +9 Health} | Boots of Fortune (magic, level 112, boots): +2% dodge, +32% chance of magic or better gear {if equipped: -17 Health} | Hand Axe of Vigor (magic, level 112, weapon): 13–34 damage, +26 Health {if equipped: +2 damage, +9 Health} | Nameless Chain Shirt (rare, level 112, chest): +9 armor, +5 spell power, +26 Health, +5% dodge {if equipped: -20 Health, +5 armor, +5 spell power} | Winter Short Sword (rare, level 112, weapon): 17–26 damage, +5% crit chance, +5% dodge {if equipped: -17 Health} | Border Boots (rare, level 112, boots): +2% dodge, +5 spell power, +6 armor {if equipped: -17 Health, +6 armor, +5 spell power} | Staff of Embers (magic, level 112, weapon): 3–5 damage, two-handed, +20% spell damage, +14 spell power, +2 mana each time you kill something {if equipped: -17.5 damage, -36 Health, -12 armor, +14 spell power, -12 % of a monster hit turned away} | Ring of the Mind (magic, level 112, ring): +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} | Gallows Tome (rare, level 112, offhand): +10% spell damage, +9 spell power, +8 mana, +6 armor {if equipped: -19 Health, -6 armor, +8 mana, +9 spell power, -2 % of a monster hit turned away} | Faithful Amulet (rare, level 110, amulet): +8 mana, +11% XP earned, +32% gold found {if equipped: -23 Health, +8 mana} | Moonlit Gloves (rare, level 110, gloves): +2% crit chance, +8 mana, +5 spell power, +5% dodge {if equipped: -3 damage, -21 Health, +8 mana, +1 spell power} | Leather Cap (normal, level 108, helmet): +13 Health {if equipped: -13 Health, -8 armor, -5 % of a monster hit turned away} | Leather Cap of Precision (magic, level 107, helmet): +12 Health, +5% crit chance {if equipped: -14 Health, -8 armor, -5 % of a monster hit turned away} | Sullen Ring (rare, level 107, ring): +5% crit chance, +31% gold found, +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} (and 482 more, lower level)
Millbrook | Biscuit | 128120 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "go Your cottage; go gear stand; press Uniques; more"
```

```text
Call 13 of 65, run 0 of 25, about 0.0 hours played
...Wolf brings two wolves.
Your gear · 500 in your stash of 500 | 128120 gold | Leave Esc | Cinderlash | WEAPON | Hedge Knight's Buckler | OFFHAND | Ram's Brow | HELMET | Martyr's Shroud | CHEST | Pale Gloves | GLOVES | Cobbler's Last Hope | BOOTS | Ashen Ring | LEFT RING | Mire Mother's Locket | AMULET | Raven Ring | RIGHT RING | Biscuit | Biscuit, at character level 100 | Health | 286 | Mana | 22 | Weapon damage | 19–38 | Armor | 24 (38% off hits from level 100 foes) | Crit | 23% | Dodge | 25.7% | Spell power | +23 | Spell damage | +5% | Against Burning enemies | +25% damage | XP earned | +5.3% | Adventurer 100 | Max level | Druid 100 | Max level | Rogue 100 | Max level | Necromancer 100 | Max level | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Uniques | Sell all 487 unequipped · 24,579g | Drop one here to sell it | ▲ is better than what you've got on. | That's a lot of gear. Your loot bucket can pick what to sell and what to keep. | 98 | ▲ | 95 | ▲ | 97 | 88 | 102 | 100 | 98 | 95 | 112 | 97 | 94 | 105 | 102 | 100 | 101 | 99 | 97 | 100 | 97 | 102 | 105 | 110 | 97 | 95 | 104 | 102 | 107 | 105 | 102 | 96 | 98 | 99 | 97 | 99 | 97 | 96 | 18 | 18 | 88 | 97 | 97 | 97 | 97 | 97 | 91 | 97 | 97 | 95 | 97
BUTTONS: [1] Leave Esc [2] Cinderlash WEAPON [3] Hedge Knight's Buckler OFFHAND [4] Ram's Brow HELMET [5] Martyr's Shroud CHEST [6] Pale Gloves GLOVES [7] Cobbler's Last Hope BOOTS [8] Ashen Ring LEFT RING [9] Mire Mother's Locket AMULET [10] Raven Ring RIGHT RING [11] All [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] Uniques* [21] Sell all 487 unequipped · 24,579g [22] 98 ▲ [23] 95 ▲ [24] 97 [25] 88 [26] 102 [27] 100 [28] 98 [29] 95 [30] 112 [31] 97 [32] 94 [33] 105 [34] 102 [35] 100 [36] 101 [37] 99 [38] 97 [39] 100 [40] 97 [41] 102 [42] 105 [43] 110 [44] 97 [45] 95 [46] 104 [47] 102 [48] 107 [49] 105 [50] 102 [51] 96 [52] 98 [53] 99 [54] 97 [55] 99 [56] 97 [57] 96 [58] 18 [59] 18 [60] 88
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "wear Gravedigger's Gloves; wear Gambler's Knucklebone; items"
```

```text
Call 14 of 65, run 0 of 25, about 0.0 hours played
You have no "Gravedigger's Gloves" to equip.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Cinderlash WEAPON [3] Hedge Knight's Buckler OFFHAND [4] Ram's Brow HELMET [5] Martyr's Shroud CHEST [6] Pale Gloves GLOVES [7] Cobbler's Last Hope BOOTS [8] Ashen Ring LEFT RING [9] Mire Mother's Locket AMULET [10] Raven Ring RIGHT RING [11] All [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] Uniques* [21] Sell all 487 unequipped · 24,579g [22] 98 ▲ [23] 95 ▲ [24] 97 [25] 88 [26] 102 [27] 100 [28] 98 [29] 95 [30] 112 [31] 97 [32] 94 [33] 105 [34] 102 [35] 100 [36] 101 [37] 99 [38] 97 [39] 100 [40] 97 [41] 102 [42] 105 [43] 110 [44] 97 [45] 95 [46] 104 [47] 102 [48] 107 [49] 105 [50] 102 [51] 96 [52] 98 [53] 99 [54] 97 [55] 99 [56] 97 [57] 96 [58] 18 [59] 18 [60] 88
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 22; items"
```

```text
Call 15 of 65, run 0 of 25, about 0.0 hours played
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Cinderlash (unique, level 98, weapon): 12–31 damage, Your weapon hits set enemies Burning for 12 damage a turn, Whatever you kill bursts, doing 15 damage to everything next to it, Your hits do 15% more damage to Burning enemies, +5% crit chance, +17 Health, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. | [chest] Martyr's Shroud (unique, level 110, chest): Once a turn, gain 25 Guard when you're hit without any, +46 Health, Healing is 10% stronger, +4 armor, Stitched from a saint's robes. It looks after whoever's inside it, whether they deserve it or not. | [helmet] Ram's Brow (unique, level 97, helmet): Your weapon hits do extra damage, 30% of your armor, +8 armor, +26 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Mire Mother's Locket (unique, level 98, amulet): Healing past full Health becomes Guard, up to 25% of your Health, Healing is 20% stronger, Potions do 20% more, +23 Health, There's a lock of hair inside. You don't want to know whose. | [boots] Cobbler's Last Hope (unique, level 96, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +17 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health | [offhand] Hedge Knight's Buckler (unique, level 108, offhand): 10% chance a weapon hit stuns the enemy for a turn, +12 armor, +19 Health, +5% dodge, There's a dent in it shaped exactly like a goblin.
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Honest Gloves (rare, level 101, gloves): +2% crit chance, +5% dodge, +5 spell power, +24 Health {if equipped: -3 damage, +3 Health, +1 spell power} | ▲ Corpse-Candle (unique, level 98, amulet): Whatever you kill bursts, doing 19 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +5 spell power, +17 Health, A stub of grave-wax on a chain. It lights itself. {if equipped: -6 Health, +5 spell power} | ▲ Ashen Marshal's Plate (unique, level 95, chest): You take 8% less damage for each enemy next to you after the first, +14 armor, +26 Health, Grey all the way through, and it still stands to attention when you put it down. {if equipped: -20 Health, +10 armor} | Bitter Tome (rare, level 115, offhand): +10% spell damage, +4 spell power, +26 Health, +8 mana {if equipped: +7 Health, -12 armor, +8 mana, +4 spell power, -12 % of a monster hit turned away} | Widow's Short Sword (rare, level 115, weapon): 18–26 damage, +26 Health, +4 weapon damage {if equipped: +4.5 damage, +9 Health} | Boots of Fortune (magic, level 112, boots): +2% dodge, +32% chance of magic or better gear {if equipped: -17 Health} | Hand Axe of Vigor (magic, level 112, weapon): 13–34 damage, +26 Health {if equipped: +2 damage, +9 Health} | Nameless Chain Shirt (rare, level 112, chest): +9 armor, +5 spell power, +26 Health, +5% dodge {if equipped: -20 Health, +5 armor, +5 spell power} | Winter Short Sword (rare, level 112, weapon): 17–26 damage, +5% crit chance, +5% dodge {if equipped: -17 Health} | Border Boots (rare, level 112, boots): +2% dodge, +5 spell power, +6 armor {if equipped: -17 Health, +6 armor, +5 spell power} | Staff of Embers (magic, level 112, weapon): 3–5 damage, two-handed, +20% spell damage, +14 spell power, +2 mana each time you kill something {if equipped: -17.5 damage, -36 Health, -12 armor, +14 spell power, -12 % of a monster hit turned away} | Ring of the Mind (magic, level 112, ring): +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} | Gallows Tome (rare, level 112, offhand): +10% spell damage, +9 spell power, +8 mana, +6 armor {if equipped: -19 Health, -6 armor, +8 mana, +9 spell power, -2 % of a monster hit turned away} | Faithful Amulet (rare, level 110, amulet): +8 mana, +11% XP earned, +32% gold found {if equipped: -23 Health, +8 mana} | Moonlit Gloves (rare, level 110, gloves): +2% crit chance, +8 mana, +5 spell power, +5% dodge {if equipped: -3 damage, -21 Health, +8 mana, +1 spell power} | Leather Cap (normal, level 108, helmet): +13 Health {if equipped: -13 Health, -8 armor, -5 % of a monster hit turned away} | Leather Cap of Precision (magic, level 107, helmet): +12 Health, +5% crit chance {if equipped: -14 Health, -8 armor, -5 % of a monster hit turned away} | Sullen Ring (rare, level 107, ring): +5% crit chance, +31% gold found, +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} (and 482 more, lower level)
Your gear · 500 in your stash of 500 | 128120 gold | Leave Esc | Cinderlash | WEAPON | Hedge Knight's Buckler | OFFHAND | Ram's Brow | HELMET | Martyr's Shroud | CHEST | Pale Gloves | GLOVES | Cobbler's Last Hope | BOOTS | Ashen Ring | LEFT RING | Mire Mother's Locket | AMULET | Raven Ring | RIGHT RING | Biscuit | Biscuit, at character level 100 | Health | 286 | Mana | 22 | Weapon damage | 19–38 | Armor | 24 (38% off hits from level 100 foes) | Crit | 23% | Dodge | 25.7% | Spell power | +23 | Spell damage | +5% | Against Burning enemies | +25% damage | XP earned | +5.3% | Adventurer 100 | Max level | Druid 100 | Max level | Rogue 100 | Max level | Necromancer 100 | Max level | From your stash | Corpse-Candle unique · item level 98 | Whatever you kill bursts, doing 19 damage to everything next to it | Your hits do 20% more damage to Burning enemies | +5 spell power | +17 Health | A stub of grave-wax on a chain. It lights itself. | vs. equipped: -6 Health +5 spell power +20% damage to Burning enemies | Equip | Sell · 69g | Equipped in your amulet slot | Mire Mother's Locket unique · item level 98 | Healing past full Health becomes Guard, up to 25% of your Health | Healing is 20% stronger | Potions do 20% more | +23 Health | There's a lock of hair inside. You don't want to know whose. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Uniques | Sell all 4 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Cinderlash WEAPON [3] Hedge Knight's Buckler OFFHAND [4] Ram's Brow HELMET [5] Martyr's Shroud CHEST [6] Pale Gloves GLOVES [7] Cobbler's Last Hope BOOTS [8] Ashen Ring LEFT RING [9] Mire Mother's Locket AMULET [10] Raven Ring RIGHT RING [11] Equip [12] Sell · 69g [13] All [14] Weapon [15] Offhand [16] Helmet [17] Chest [18] Gloves [19] Boots [20] Ring [21] Amulet [22] Uniques* [23] Sell all 487 unequipped · 24,579g [24] 98 ▲* [25] 95 ▲ [26] 97 [27] 88 [28] 102 [29] 100 [30] 98 [31] 95 [32] 112 [33] 97 [34] 94 [35] 105 [36] 102 [37] 100 [38] 101 [39] 99 [40] 97 [41] 100 [42] 97 [43] 102 [44] 105 [45] 110 [46] 97 [47] 95 [48] 104 [49] 102 [50] 107 [51] 105 [52] 102 [53] 96 [54] 98 [55] 99 [56] 97 [57] 99 [58] 97 [59] 96 [60] 18
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "key Escape; key Escape; key Escape; go The old well"
```

```text
Call 16 of 65, run 0 of 25, about 0.0 hours played
The old well | 128120 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 181. It's level 91, well under you | Floor 1 | Floor 21 | Floor 41 | Floor 61 | Floor 81 | Floor 101 | Floor 121 | Floor 141 | Floor 161 | Floor 181 | The deepest you've been is floor 227. | It's a long way between levels. It gets a level harder every 2 floors, and the floors are bigger than the ones you're used to. Each could be from any dungeon you've opened up. There's a boss every 5, and past every 10th floor there's a landing, where everything you've found goes up to town in the bucket. A fall only costs you what you've found since. | The gear's what you go down for. It's the level of the floor you found it on, however deep that is, and any boss can drop its own unique. There's a rare waiting the first time you get to each landing, and every 50 floors it's a unique. | There are no supplies, and you get about two thirds of the XP and gold you'd get from a dungeon in the same time. | Auto and Idle work down here. Repeat's on, so on Idle you'll go straight back down after a fall.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down [6] Floor 1 (Start from) [7] Floor 21 (Start from) [8] Floor 41 (Start from) [9] Floor 61 (Start from) [10] Floor 81 (Start from) [11] Floor 101 (Start from) [12] Floor 121 (Start from) [13] Floor 141 (Start from) [14] Floor 161 (Start from) [15] Floor 181 (Start from)*
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "key Escape; press Menu O"
```

```text
Call 17 of 65, run 0 of 25, about 0.0 hours played
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Save for the boss | None | 1 of each | 2 of each | Auto drinks what you're carrying whenever it needs to. | Escape Scroll | Never | Under 15% | Under 25% | Once your Health drops under this, Auto reads an Escape Scroll the first moment nothing can see you, drinking Health Potions until then. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Hid ...("more" shows the rest)
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On (Mode)* [6] Careful (Mode) [7] Idle (Mode) [8] Off (Mode) [9] Off (Repeat) [10] On (Repeat)* [11] Never (Health Potion) [12] Under 25% (Health Potion) [13] Under 40% (Health Potion)* [14] Under 60% (Health Potion) [15] Never (Mana Potion) [16] Under 10% (Mana Potion) [17] Under 25% (Mana Potion) [18] Under 50% (Mana Potion)* [19] None (Save for the boss)* [20] 1 of each (Save for the boss) [21] 2 of each (Save for the boss) [22] Never (Escape Scroll) [23] Under 15% (Escape Scroll) [24] Under 25% (Escape Scroll)* [25] Off (Abilities) [26] On (Abilities)* [27] Choose abilities
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 9; press Done; enter delve 181; idle"
```

```text
Call 18 of 65, run 1 of 25, about 0.1 hours played
You read an Escape Scroll, so the run is over: 425 kills in all.
Back in town | Back to town | From floor 181 down to floor 205, which is level 103 | Your deepest is floor 227. | 425 kills · 546845 XP earned (kept) | Banked 2164 gold and brought home 18 items (see your cottage). | Lowest Health: 49 of 286 · 4 Health Potions and 3 Mana Potions used | 5 bosses beaten, and the Health you had left: The Patron on 185, 96% · The White Stag on 190, 100% · The Forgemaster on 195, 100% · The Patron on 200, 87% · The Mire Mother on 205, 30% | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 18 worth least for 773 gold. | Rattlebone Club | The Patron's Crown | Hedgehog Hauberk | Bloodmoss Jerkin | Storm Ring | Widow's Leather Cap | Bow of Precision | Hand Axe of the Mind | Chain Shirt of the Mind | Amulet of Embers | Hand Axe of Vigor | and 7 more | What did the work | Damage Skeleton 30%, Bone Spear 24%, Your weapon 23%, Cinderlash 9%, Wolf 9% | Healing Stairs 31%, Kills 29%, Overgrowth 18%, Potions 15%, Strangling Roots 7% | Mana Kills 69%, Critical hits 23%, Stairs 5%, Potions 3% | Hits taken by Guard 45%, Skeleton 23%, you 19%, Wolf 13% | Hurt most by Gargoyle 17%, Hollow Seer 11%, Drowned 10%
BUTTONS: [1] Back to town
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; press Menu O; press Never (Escape Scroll); press Done; enter delve 181; idle; say Change 3 works: the end card lists each boss with the Health I had left (30% after the Mire Mother on 205). Also my Escape Scroll setting ended trip 1, so I set it to Never."
```

```text
Call 19 of 65, run 2 of 25, about 0.3 hours played
You fell on floor 215 of the Delve (A Fallen Knight got you), so the run is over: 564 kills in all.
Noted.
You fell | Back to town | A Fallen Knight got you | From floor 181 down to floor 215, which is level 108 | Your deepest is floor 227. | Kept 651,577 experience and 216 of 433 gold | Kept your best find: Sullen Leather Cap | Lost everything else you found since the last landing | Already up in the bucket: 2,389 gold and 18 items | 6 bosses beaten, and the Health you had left: The Fence on 185, 100% · The Ashen Marshal on 190, 100% · The Patron's Keeper on 195, 86% · The Mire Mother on 200, 67% · The Hollow Abbot on 205, 72% · The Hollow Abbot on 210, 80% | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 19 worth least for 820 gold. | Brother Tam's Hymnal | Pale Amulet | Borrowed Boots | Gallows Short Sword | Bright Leather Cap | Moonlit Maul | Bitter Leather Cap | Bitter Tome | Greataxe of the Fox | Sharp Gloves | Boots of Embers | and 7 more | What did the work | Damage Your weapon 28%, Bone Spear 23%, Skeleton 22%, Wolf 9%, Cinderlash 9% | Healing Potions 25%, Stairs 25%, Overgrowth 22%, Kills 22%, Strangling Roots 7% | Mana Kills 65%, Critical hits 28%, Stairs 5%, Potions 2% | Hits taken by Guard 41%, you 24%, Skeleton 18%, Wolf 16% | Hurt most by Fall ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; go Training hall; press Classes; press 6; press 6; press Pyromancer 96; press Put Pyromancer in slot 2; press Esotericist 96; press Put Esotericist in slot 3; press Ability bar; more"
```

```text
Call 20 of 65, run 2 of 25, about 0.3 hours played
...en Knight 25%, Vault Guardian 10%, Animated Armor 9%
Training hall | Character level 100 | 18 talent points to spend | 134482 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Pyromancer 96 | ✕ | Slot 3 | Esotericist 96 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Ability bar · 5 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Wildfire | 6 mp | ✕ | 3 | Overgrowth | 6 mp | ✕ | 4 | Firebolt | 3 mp | ✕ | 5 | Fireball | 8 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Druid | + Entangle 3 mp | 1 Call Wolf 6 mp | + Thornskin 5 mp | 3 Overgrowth 6 mp | Pyromancer | 4 Firebolt 3 mp | 5 Fireball 8 mp | 2 Wildfire 6 mp | + Flashfire 8 mp | Esotericist | + Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Overgrowth Druid | ↑ | ↓ | On | Call Wolf Druid | ↑ | ↓ | On | Wildfire Pyromancer | ↑ | ↓ | On | Fireball Pyromancer | ↑ | ↓ | On | Firebolt Pyromancer | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Pyromancer 96 [6] ✕ [7] Slot 3 Esotericist 96 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 18 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Entangle 3 mp [23] 1 Call Wolf 6 mp [24] + Thornskin 5 mp [25] 3 Overgrowth 6 mp [26] 4 Firebolt 3 mp [27] 5 Fireball 8 mp [28] 2 Wildfire 6 mp [29] + Flashfire 8 mp [30] + Recollection 2 mp [31] + Reprise 4 mp [32] + Litany 6 mp [33] + Forgotten Rite 10 mp [34] Sort it for me [35] ↓ (Overgrowth) [36] On (Overgrowth)* [37] ↑ (Call Wolf) [38] ↓ (Call Wolf) [39] On (Call Wolf)* [40] ↑ (Wildfire) [41] ↓ (Wildfire) [42] On (Wildfire)* [43] ↑ (Fireball) [44] ↓ (Fireball) [45] On (Fireball)* [46] ↑ (Firebolt) [47] On (Firebolt)*
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 4 Firebolt 3 mp; press + Catch Breath 0 mp; press Sort it for me; press Talents and builds; press Pyromancer POINTS; more"
```

```text
Call 21 of 65, run 2 of 25, about 0.3 hours played
That was all of it.
Training hall | Character level 100 | 18 talent points to spend | 134482 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Pyromancer 96 | ✕ | Slot 3 | Esotericist 96 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Esotericist POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn pe ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Pyromancer 96 [6] ✕ [7] Slot 3 Esotericist 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Pyromancer POINTS* [17] Esotericist POINTS [18] + (Kindling) [19] + (Hot Hands) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press + (Kindling); press + (Kindling); press + (Kindling); press + (Pyre); press + (Pyre); press + (Pyre); press + (Searing); press + (Searing); press + (Searing); press Talents and builds; more"
```

```text
Call 22 of 65, run 2 of 25, about 0.3 hours played
...r rank. | + | − | Fuel | Milestone | Gain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 6 talent points to spend | 134482 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Pyromancer 96 | ✕ | Slot 3 | Esotericist 96 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Esotericist POINTS | Pyromancer tree · 12 points Reset | Tier 1 | Kindling | 3 / 3 | Firebolt's Burn does 1 more damage a turn per rank. (+3 a turn total) | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 3 / 3 | Your hits do 5% more damage to Burning enemies per rank. (15% more total) | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Searing | 3 / 3 | Firebolt does 1 more damage per rank. (+3 damage total) | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning f ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Pyromancer 96 [6] ✕ [7] Slot 3 Esotericist 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Pyromancer POINTS* [17] Esotericist POINTS [18] Reset [19] − (Kindling) [20] − (Hot Hands) [21] − (Pyre) [22] + (Slow Burn) [23] − (Searing) [24] + (Heat Shield) [25] + (Spreading Flame) [26] + (Combustion) [27] + (Ember Soul) [28] + (Kindled Mind) [29] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [30] Delete [31] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [32] Delete [33] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [34] Delete [35] Build name [36] Save
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press + (Combustion); press + (Combustion); press + (Combustion); press + (Ember Soul); press + (Ember Soul); press + (Ember Soul); key Escape; enter delve 181; idle"
```

```text
Call 23 of 65, run 3 of 25, about 0.5 hours played
You fell on floor 214 of the Delve (A Rat got you), so the run is over: 549 kills in all.
You fell | Back to town | A Rat got you | From floor 181 down to floor 214, which is level 107 | Your deepest is floor 227. | Kept 658,439 experience and 174 of 349 gold | Lost everything else you found since the last landing | Already up in the bucket: 2,492 gold and 20 items | 6 bosses beaten, and the Health you had left: The Heartrot on 185, 100% · The Heartrot on 190, 90% · The Fence on 195, 59% · The Mire Mother on 200, 63% · The Ashen Marshal on 205, 54% · The Bandit Captain on 210, 58% | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 20 worth least for 878 gold. | Old Molar | Bright Chain Shirt | Nameless Greataxe | Stubborn Short Sword | Border Maul | Hunter's Amulet | Amulet of Embers | Sharp Bow | Boots of Vigor | Jerkin of Embers | Jerkin of the Fox | and 9 more | What did the work | Damage Your weapon 39%, Wolf 21%, Burning 16%, Fireball 12%, Cinderlash 9% | Healing Overgrowth 40%, Stairs 32%, Potions 27% | Mana Not repeating yourself 22%, Fire Eater 22%, Kills 22%, Catch Breath 22%, Stairs 7% | Hits taken by Guard 41%, Wolf 34%, you 25% | Hurt most by Hollow Knight 17%, Fallen Knight 6%, Drowned 6%
BUTTONS: [1] Back to town
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; go Training hall; press Classes; press 6; press 6; press Priest 100; press Put Priest in slot 2; press Rogue 100; press Put Rogue in slot 3; press Ability bar; more"
```

```text
Call 24 of 65, run 3 of 25, about 0.5 hours played
That was all of it.
Training hall | Character level 100 | 18 talent points to spend | 138026 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Ability bar · 5 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Blessing | 5 mp | ✕ | 3 | Overgrowth | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Mend | 5 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Druid | + Entangle 3 mp | 1 Call Wolf 6 mp | + Thornskin 5 mp | 3 Overgrowth 6 mp | Priest | 5 Mend 5 mp | 2 Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | ↑ | ↓ | On | Overgrowth Druid | ↑ | ↓ | On | Call Wolf Druid | ↑ | ↓ | On | Blessing Priest | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 18 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Entangle 3 mp [23] 1 Call Wolf 6 mp [24] + Thornskin 5 mp [25] 3 Overgrowth 6 mp [26] 5 Mend 5 mp [27] 2 Blessing 5 mp [28] + Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] + Backstab 2 mp [32] + Shadowstep 3 mp [33] + Mark for Death 3 mp [34] + Killing Spree 6 mp [35] Sort it for me [36] ↓ (Mend) [37] On (Mend)* [38] ↑ (Overgrowth) [39] ↓ (Overgrowth) [40] On (Overgrowth)* [41] ↑ (Call Wolf) [42] ↓ (Call Wolf) [43] On (Call Wolf)* [44] ↑ (Blessing) [45] ↓ (Blessing) [46] On (Blessing)* [47] ↑ (Catch Breath) [48] On (Catch Breath)*
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 2 Blessing 5 mp; press 4 Catch Breath 0 mp; press + Guardian Spirit 7 mp; press + Backstab 2 mp; press Sort it for me; press Talents and builds; press Priest POINTS; more"
```

```text
Call 25 of 65, run 3 of 25, about 0.5 hours played
That was all of it.
Training hall | Character level 100 | 18 talent points to spend | 138026 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Priest POINTS | Rogue POINTS | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing co ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Priest POINTS* [17] Rogue POINTS [18] + (Greater Mend) [19] + (Devotion) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press + (Greater Mend); press + (Greater Mend); press + (Greater Mend); press + (Devotion); press + (Devotion); press + (Devotion); press + (Renewal); press + (Renewal); press + (Renewal); press + (Martyr); press + (Martyr); press + (Martyr); press + (Deep Mend); press + (Deep Mend); press + (Deep Mend); press Talents and builds"
```

```text
Call 26 of 65, run 3 of 25, about 0.5 hours played
Training hall | Character level 100 | 3 talent points to spend | 138026 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Priest POINTS | Rogue POINTS | Priest tree · 15 points Reset | Tier 1 | Greater Mend | 3 / 3 | Mend heals 2 more per rank. (+6 healing total) | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 3 / 3 | Heal 1 Health per kill, per rank. (3 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 3 / 3 | Mend heals 2 more per rank. (+6 total) | + | − | Martyr | 3 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. (6 Guard total) | + | − | Serenity ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Priest POINTS* [17] Rogue POINTS [18] Reset [19] − (Greater Mend) [20] − (Devotion) [21] + (Shield of Faith) [22] − (Renewal) [23] − (Deep Mend) [24] − (Martyr) [25] + (Sanctity) [26] + (Shining) [27] + (Faithful) [28] + (Quick Prayers) [29] + (Watchful Spirit) [30] + (Steadfast) [31] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [32] Delete [33] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [34] Delete [35] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [36] Delete [37] Build name [38] Save
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press + (Watchful Spirit); press + (Watchful Spirit); press + (Watchful Spirit); key Escape; enter delve 181; idle"
```

```text
Call 27 of 65, run 4 of 25, about 0.6 hours played
You fell on floor 205 of the Delve (An Initiate got you), so the run is over: 499 kills in all.
You fell | Back to town | An Initiate got you | From floor 181 down to floor 205, which is level 103 | Your deepest is floor 227. | Kept 429,969 experience and 174 of 348 gold | Kept your best find: Honest Ring | Lost everything else you found since the last landing | Already up in the bucket: 1,783 gold and 15 items | 5 bosses beaten, and the Health you had left: The Bandit Captain on 185, 100% · The Bandit Captain on 190, 100% · The Fence on 195, 96% · The Mire Mother on 200, 78% · The Storm Warden on 205, 61% | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 16 worth least for 696 gold. | Gravedigger's Gloves | Midnight Jerkin | Faithful Chain Shirt | Maul of Vigor | Sturdy Leather Cap | Short Sword of the Mind | Mace of Embers | Short Sword of Vigor | Short Sword of Precision | Bow of the Mind | Boots of the Fox | and 4 more | What did the work | Damage Backstab 47%, Cinderlash 17%, Wolf 15%, Your weapon 12%, Burning 7% | Healing Mend 33%, Kills 20%, Potions 19%, Stairs 14%, Overgrowth 13% | Mana Kills 79%, Critical hits 16%, Stairs 3%, Potions 1% | Hits taken by Guard 53%, Wolf 27%, you 21% | Hurt most by Storm Elemental 20%, Initiate 14%, Drowned 1 ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; enter delve 181; idle"
```

```text
Call 28 of 65, run 5 of 25, about 0.8 hours played
You fell on floor 205 of the Delve (An Initiate got you), so the run is over: 459 kills in all.
You fell | Back to town | An Initiate got you | From floor 181 down to floor 205, which is level 103 | Your deepest is floor 227. | Kept 391,130 experience and 240 of 480 gold | Kept your best find: Dusk Leather Cap | Lost everything else you found since the last landing | Already up in the bucket: 1,735 gold and 14 items | 5 bosses beaten, and the Health you had left: The Bandit Captain on 185, 100% · The Patron on 190, 95% · The Bandit Captain on 195, 100% · The Bandit Captain on 200, 96% · The Storm Warden on 205, 59% | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 15 worth least for 655 gold. | Dusk Short Sword | Widow's Hand Axe | Moonlit Staff | Storm Greataxe | Mace of Precision | Buckler of Embers | Greataxe of Embers | Mace of the Fox | Tome of the Fox | Greataxe of Precision | Mace of Vigor | and 3 more | What did the work | Damage Backstab 43%, Your weapon 18%, Cinderlash 14%, Wolf 13%, Burning 9% | Healing Mend 46%, Kills 21%, Stairs 16%, Overgrowth 9%, Potions 8% | Mana Kills 73%, Critical hits 22%, Stairs 3%, Potions 1% | Hits taken by Guard 56%, Wolf 24%, you 20% | Hurt most by Storm Elemental 19%, Slag Golem 11%, Initiate 10%
BUTTONS: [1] Back to town
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; go Training hall; press Classes; press 4; press 4; press 4; press Paladin 96; press Put Paladin in slot 1; press Rogue 100; press Put Rogue in slot 2; press Ranger 100; press Put Ranger in slot 3; press Ability bar; more"
```

```text
Call 29 of 65, run 5 of 25, about 0.8 hours played
That was all of it.
Training hall | Character level 100 | 30 talent points to spend | 143309 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Ranger 100 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Holy Strike | 3 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Shield Slam | 4 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Backstab | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 1 Holy Strike 3 mp | 2 Lay on Hands 6 mp | 3 Shield Slam 4 mp | 4 Holy Wrath 7 mp | Rogue | 5 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | ↑ | ↓ | On | Backstab Rogue | ↑ | ↓ | On | Shield Slam Paladin | ↑ | ↓ | On | Holy Wrath Paladin | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Ranger 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Holy Strike 3 mp [23] 2 Lay on Hands 6 mp [24] 3 Shield Slam 4 mp [25] 4 Holy Wrath 7 mp [26] 5 Backstab 2 mp [27] + Shadowstep 3 mp [28] + Mark for Death 3 mp [29] + Killing Spree 6 mp [30] + Aimed Shot 2 mp [31] + Snare Trap 3 mp [32] + Volley 5 mp [33] + Disengage 3 mp [34] Sort it for me [35] ↓ (Lay on Hands) [36] On (Lay on Hands)* [37] ↑ (Backstab) [38] ↓ (Backstab) [39] On (Backstab)* [40] ↑ (Shield Slam) [41] ↓ (Shield Slam) [42] On (Shield Slam)* [43] ↑ (Holy Wrath) [44] ↓ (Holy Wrath) [45] On (Holy Wrath)* [46] ↑ (Holy Strike) [47] On (Holy Strike)*
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 5 Backstab 2 mp; press + Aimed Shot 2 mp; press Sort it for me; press Talents and builds; press Paladin POINTS; more"
```

```text
Call 30 of 65, run 5 of 25, about 0.8 hours played
That was all of it.
Training hall | Character level 100 | 30 talent points to spend | 143309 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Ranger 100 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Ranger 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS* [16] Rogue POINTS [17] Ranger POINTS [18] + (Fortitude) [19] + (Righteous) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Devotion); press + (Devotion); press + (Devotion); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Ranger POINTS"
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "more"
```

```text
Call 31 of 65, run 5 of 25, about 0.8 hours played
Training hall | Character level 100 | 15 talent points to spend | 143309 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Ranger 100 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots wh ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Ranger 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Rogue POINTS [17] Ranger POINTS* [18] + (Eagle Eye) [19] + (Steady Hand) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

```text
Call 32 of 65, run 5 of 25, about 0.8 hours played
...at it hits for 1 turn. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Deadly Aim | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Fleet | 0 / 3 | Disengage comes back 2 turns sooner per rank. | + | − | Rain of Arrows | Milestone | Volley covers a 5x5 area. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Bodkin Points | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Predator | 0 / 3 | +2% dodge chance per rank. | + | − | Blast Trap | Milestone | Snare Trap also hits everything next to the enemy that sets it off. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Keen Edge | 0 / 3 | +1 weapon damage per rank. | + | − | Fieldcraft | 0 / 3 | +4 max Health per rank. | + | − | Wind Runner | Milestone | Disengage jumps 2 tiles farther and costs no mana. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Ranger's capstone trial | Deadeye | Milestone | Capstone. Every third hit you land on an enemy 3 or more tiles away is a critical hit. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save | That opens a new tier, and Hallowed comes free with it: Holy Wrath dazes whatever it hits for 1 turn.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Ranger 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Rogue POINTS [17] Ranger POINTS* [18] + (Eagle Eye) [19] + (Steady Hand) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); press + (Eagle Eye); press + (Eagle Eye); press + (Eagle Eye); press + (Leathers); press + (Leathers); press + (Leathers); press + (Deadly Aim); press + (Deadly Aim); press + (Deadly Aim); press + (Long Shot); press + (Long Shot); press + (Long Shot); key Escape"
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "enter delve 181; idle"
```

```text
Call 33 of 65, run 5 of 25, about 0.8 hours played
Millbrook | Biscuit | 143309 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 34 of 65, run 6 of 25, about 1.0 hours played
You fell on floor 220 of the Delve (The Ashen Marshal got you), so the run is over: 770 kills in all.
You fell | Back to town | The Ashen Marshal got you | From floor 181 down to floor 220, which is level 110 | Your deepest is floor 227. | Kept 804,567 experience and 511 of 1,022 gold | Kept your best find: Pale Leather Cap | Lost everything else you found since the last landing | Already up in the bucket: 2,664 gold and 23 items | 7 bosses beaten, and the Health you had left after the last six: The Forgemaster on 190, 100% · The Hollow Abbot on 195, 100% · The Storm Warden on 200, 77% · The Goblin Chief on 205, 100% · The Ashen Marshal on 210, 100% · The Ashen Marshal on 215, 21% | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 24 worth least for 1,049 gold. | Forgemaster's Maul | Harrow Greataxe | Weathered Tome | Iron Leather Cap | Patient Leather Cap | Borrowed Mace | Proud Bow | Gloves of Precision | Ring of the Mind | Boots of Precision | Hand Axe of Precision | and 12 more | What did the work | Damage Aimed Shot 64%, Cinderlash 14%, Your weapon 6%, Burning 5%, Holy Strike 5% | Healing Holy Strike 50%, Stairs 23%, Lay on Hands 18%, Potions 8%, Holy Wrath 1% | Mana Critical hits 50%, Kills 37%, Stairs 6%, Potions 5%, Lay on Hands 2% | Hits taken by ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; enter delve 181; idle"
```

```text
Call 35 of 65, run 7 of 25, about 1.2 hours played
You fell on floor 225 of the Delve (A Frost Wolf got you), so the run is over: 825 kills in all.
You fell | Back to town | A Frost Wolf got you | From floor 181 down to floor 225, which is level 113 | That's the deepest these classes have got together. | Kept 983,514 experience and 193 of 386 gold | Kept your best find: Buckler of the Mind | Lost everything else you found since the last landing | Already up in the bucket: 3,528 gold and 33 items | 8 bosses beaten, and the Health you had left after the last six: The Goblin Chief on 195, 100% · The Mire Mother on 200, 100% · The Heartrot on 205, 98% · The Patron's Keeper on 210, 89% · The Heartrot on 215, 100% · The Mire Mother on 220, 100% | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 34 worth least for 1,508 gold. | Bright Leather Cap | Midnight Ring | Stubborn Gloves | Wayward Gloves | Honest Greataxe | Spiteful Staff | Quiet Hand Axe | Sullen Jerkin | Moonlit Chain Shirt | Sullen Greataxe | Widow's Bow | and 22 more | What did the work | Damage Aimed Shot 66%, Cinderlash 10%, Holy Strike 6%, Burning 5%, Your weapon 5% | Healing Holy Strike 59%, Stairs 23%, Potions 12%, Lay on Hands 4%, Holy Wrath 1% | Mana Critical hits 50%, Kills 42%, Stairs 6%, Potions 2% | Hits taken by Guard 67%, you 33% | Hurt most by Fallen Knight 24%, Vault Guardian 1 ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; go Training hall; press Classes; press 6; press Warrior 100; press Put Warrior in slot 2; press Ability bar; more"
```

```text
Call 36 of 65, run 7 of 25, about 1.2 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 152762 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 98 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 100 | always | Warrior 100 | Pyromancer 97 | Mage 100 | Priest 100 | Druid 100 | Rogue 100 | Paladin 98 | slot 1 | Necromancer 100 | Esotericist 97 | Ranger 100 | slot 2 | Apothecary 98 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Warrior in slot 3 | Warrior 100 | Max level | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +7 Health | +2 armor | +4 weapon damage | Iron Strike 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It' ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 98 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds [10] Last run [11] Adventurer 100 always [12] Warrior 100* [13] Pyromancer 97 [14] Mage 100 [15] Priest 100 [16] Druid 100 [17] Rogue 100 [18] Paladin 98 slot 1 [19] Necromancer 100 [20] Esotericist 97 [21] Ranger 100 slot 2 [22] Apothecary 98 [23] Put Warrior in slot 3
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Put Warrior in slot 3; press Ability bar; more"
```

```text
Call 37 of 65, run 7 of 25, about 1.2 hours played
...s stunned for 1 turn. | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | STILL TO COME | Bloodlust from a quest
Training hall | Character level 100 | 152762 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 98 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Warrior 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Holy Strike | 1 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Shield Slam | 4 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Aimed Shot | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 1 Holy Strike 1 mp | 2 Lay on Hands 6 mp | 3 Shield Slam 4 mp | 4 Holy Wrath 7 mp | Ranger | 5 Aimed Shot 2 mp | + Snare Trap 0 mp | + Volley 5 mp | + Disengage 0 mp | Warrior | + Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | ↑ | ↓ | On | Shield Slam Paladin | ↑ | ↓ | On | Holy Wrath Paladin | ↑ | ↓ | On | Aimed Shot Ranger | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 98 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Warrior 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Holy Strike 1 mp [23] 2 Lay on Hands 6 mp [24] 3 Shield Slam 4 mp [25] 4 Holy Wrath 7 mp [26] 5 Aimed Shot 2 mp [27] + Snare Trap 0 mp [28] + Volley 5 mp [29] + Disengage 0 mp [30] + Iron Strike 4 mp [31] + War Cry 4 mp [32] + Charge 5 mp [33] + Cleave 5 mp [34] Sort it for me [35] ↓ (Lay on Hands) [36] On (Lay on Hands)* [37] ↑ (Shield Slam) [38] ↓ (Shield Slam) [39] On (Shield Slam)* [40] ↑ (Holy Wrath) [41] ↓ (Holy Wrath) [42] On (Holy Wrath)* [43] ↑ (Aimed Shot) [44] ↓ (Aimed Shot) [45] On (Aimed Shot)* [46] ↑ (Holy Strike) [47] On (Holy Strike)*
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 3 Shield Slam 4 mp; press + War Cry 4 mp; press Sort it for me; key Escape; enter delve 181; idle"
```

```text
Call 38 of 65, run 8 of 25, about 1.3 hours played
You fell on floor 213 of the Delve (A Hollow Seer got you), so the run is over: 578 kills in all.
You fell | Back to town | A Hollow Seer got you | From floor 181 down to floor 213, which is level 107 | Your deepest is floor 227. | Kept 726,663 experience and 114 of 228 gold | Lost everything else you found since the last landing | Already up in the bucket: 2,755 gold and 26 items | 6 bosses beaten, and the Health you had left: The Storm Warden on 185, 100% · The Forgemaster on 190, 94% · The Patron's Keeper on 195, 68% · The Ashen Marshal on 200, 100% · The White Stag on 205, 49% · The Fence on 210, 40% | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 26 worth least for 1,155 gold. | The Duellist's Guard | Winter Boots | Winter Ring | Winter Greataxe | Quiet Boots | Honest Jerkin | Old Maul | Border Boots | Grim Maul | Sharp Mace | Tome of the Fox | and 15 more | What did the work | Damage Aimed Shot 52%, Your weapon 17%, Cinderlash 12%, Retribution 10%, Burning 6% | Healing Stairs 44%, Holy Strike 20%, Potions 18%, Lay on Hands 17% | Mana Getting hit 83%, Stairs 9%, Potions 6%, Lay on Hands 2% | Hits taken by Guard 68%, you 32% | Hurt most by Bramble Crawler 10%, Hollow Seer 10%, Ghoul 8%
BUTTONS: [1] Back to town
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; go Training hall; press Classes; press 8; press Rogue 100; press Put Rogue in slot 3; press Ability bar"
```

```text
Call 39 of 65, run 8 of 25, about 1.3 hours played
Training hall | Character level 100 | 156786 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 99 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Holy Strike | 1 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Backstab | 2 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Aimed Shot | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 1 Holy Strike 1 mp | 2 Lay on Hands 6 mp | + Shield Slam 4 mp | 4 Holy Wrath 7 mp | Ranger | 5 Aimed Shot 2 mp | + Snare Trap 0 mp | + Volley 5 mp | + Disengage 0 mp | Rogue | 3 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | ↑ | ↓ | On | Aimed Shot Ranger | ↑ | ↓ | On | Holy Wrath Paladin | ↑ | ↓ | On | Backstab Rogue | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 99 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Holy Strike 1 mp [23] 2 Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] 4 Holy Wrath 7 mp [26] 5 Aimed Shot 2 mp [27] + Snare Trap 0 mp [28] + Volley 5 mp [29] + Disengage 0 mp [30] 3 Backstab 2 mp [31] + Shadowstep 3 mp [32] + Mark for Death 3 mp [33] + Killing Spree 6 mp (greyed: Sort it for me) [34] ↓ (Lay on Hands) [35] On (Lay on Hands)* [36] ↑ (Aimed Shot) [37] ↓ (Aimed Shot) [38] On (Aimed Shot)* [39] ↑ (Holy Wrath) [40] ↓ (Holy Wrath) [41] On (Holy Wrath)* [42] ↑ (Backstab) [43] ↓ (Backstab) [44] On (Backstab)* [45] ↑ (Holy Strike) [46] On (Holy Strike)*
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 3 Backstab 2 mp; press + Shield Slam 4 mp; press Sort it for me; key Escape; enter delve 181; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 40 of 65, run 8 of 25, about 1.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 156786 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 99 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Holy Strike | 1 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Shield Slam | 4 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Aimed Shot | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 1 Holy Strike 1 mp | 2 Lay on Hands 6 mp | 3 Shield Slam 4 mp | 4 Holy Wrath 7 mp | Ranger | 5 Aimed Shot 2 mp | + Snare Trap 0 mp | + Volley 5 mp | + Disengage 0 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | ↑ | ↓ | On | Aimed Shot Ranger | ↑ | ↓ | On | Shield Slam Paladin | ↑ | ↓ | On | Holy Wrath Paladin | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 99 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Holy Strike 1 mp [23] 2 Lay on Hands 6 mp [24] 3 Shield Slam 4 mp [25] 4 Holy Wrath 7 mp [26] 5 Aimed Shot 2 mp [27] + Snare Trap 0 mp [28] + Volley 5 mp [29] + Disengage 0 mp [30] + Backstab 2 mp [31] + Shadowstep 3 mp [32] + Mark for Death 3 mp [33] + Killing Spree 6 mp (greyed: Sort it for me) [34] ↓ (Lay on Hands) [35] On (Lay on Hands)* [36] ↑ (Aimed Shot) [37] ↓ (Aimed Shot) [38] On (Aimed Shot)* [39] ↑ (Shield Slam) [40] ↓ (Shield Slam) [41] On (Shield Slam)* [42] ↑ (Holy Wrath) [43] ↓ (Holy Wrath) [44] On (Holy Wrath)* [45] ↑ (Holy Strike) [46] On (Holy Strike)*
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "key Escape; enter delve 181; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 41 of 65, run 9 of 25, about 1.5 hours played
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Maul of the Mind.
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Harvest Bow.
Floor explored, 9 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Embers, Patient Amulet.
Floor explored, 72 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Guard 230 | Health 287 / 287 | Mana 19 / 19 | The Delve · floor 187, level 94 | Menu O
No enemies in sight.
Log: You hit the Hollow Knight for 39. / The Hollow Knight dies. (+293 XP) / You pick up 16 gold. / A wayside shrine. Press Enter to pray, and pick a blessing for the rest of this run. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 94 down here | Next boss floor 190 | Next landing past floor 190 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp [13] 3 Shield Slam 4 mp [14] 4 Holy Wrath 7 mp [15] 5 Aimed Shot 2 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 4 [20] Spc Wait [21] Enter Descend
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 42 of 65, run 9 of 25, about 1.6 hours played
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Embers, Ring of Embers.
Floor explored, 23 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of the Mind.
Floor explored, 23 kills. You stand on the stairs (key Enter uses it).
Floor explored, 20 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Embers.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Sullen Hand Axe, Mace of Vigor.
Guard 168 | Health 287 / 287 | Mana 19 / 19 | The Delve · floor 195, level 98 | Menu O
No enemies in sight.
Log: The Hollow Seer blinks away. / You dodge the Hollow Seer's bolt. / Your Guard soaks up the Hollow Seer's hit. / Critical! You hit the Hollow Seer for 114. / The Hollow Seer dies. (+1729 XP) / You find Sullen Hand Axe (rare). / You find Mace of Vigor (magic). / You pick up 16 gold. / Critical! You hit the Hollow Knight for 89. / You dodge the Hollow Knight's attack. / You hit the Hollow Knight for 50. / The Hollow Knight dies. (+2115 XP) / You pick up 16 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 98 down here | Boss floor The stairs are behind it. | Next landing past floor 200 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp [13] 3 Shield Slam 4 mp [14] 4 Holy Wrath 7 mp [15] 5 Aimed Shot 2 mp [16] H 6 [17] M 0 [18] T 1 [19] B Bag 4 [20] Spc Wait [21] Enter Descend
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 43 of 65, run 9 of 25, about 1.8 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Spiteful Maul, Jerkin of the Mind.
Floor explored, 34 kills. You stand on the stairs (key Enter uses it). Gear found: Harrow Maul.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 5 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills, 2 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Bow of the Fox, Boots of Fortune, Old Molar, Tome.
Floor explored, 55 kills. You stand on the stairs (key Enter uses it). Gear found: Harvest Gloves.
Floor explored, 20 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Guard 230 | Health 287 / 287 | Mana 13 / 19 | The Delve · floor 203, level 102 | Menu O
No enemies in sight.
Log: Critical! You hit the Kobold Digger for 110. / The Kobold Digger dies. (+310 XP) / You hit the Tunnel Spider for 120. / The Tunnel Spider dies. (+191 XP) / The Tunnel Spider dodges. / The Tunnel Spider dodges. / You hit the Tunnel Spider for 83. / The Tunnel Spider dies. (+191 XP) / Holy Wrath! / Critical! You hit the Kobold Digger for 42. / Your Guard soaks up the Kobold Digger's hit. / Critical! You hit the Kobold Digger for 110. / The Kobold Digger dies. (+310 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 102 down here | Next boss floor 205 | Next landing past floor 210 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp [13] 3 Shield Slam 4 mp [14] 4 Holy Wrath 7 mp [15] 5 Aimed Shot 2 mp [16] H 5 [17] M 0 [18] T 1 [19] B Bag 1 [20] Spc Wait [21] Enter Descend
```

```text
Call 44 of 65, run 9 of 25, about 2.0 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 55 kills. You stand on the stairs (key Enter uses it). Gear found: Hollow Mace, Chain Shirt of Embers, Featherstep Boots.
Floor explored, 61 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Floor explored, 15 kills. You stand on the stairs (key Enter uses it).
Floor explored, 24 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Gallows Maul, Amulet of the Fox, Gravel Choir.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Guard 230 | Health 288 / 288 | Mana 13 / 19 | The Delve · floor 211, level 106 | Menu O
No enemies in sight.
Log: The Storm Elemental dies. (+1215 XP) / Stairs down. Press Enter to take them. / You pick up 17 gold. / The Initiate blasts you for 4. / You dodge the Initiate's bolt. / Critical! You hit the Initiate for 140. / The Initiate dies. (+1366 XP) / Holy Wrath! / Critical! You hit the Storm Elemental for 44. / The Storm Elemental blinks away. / You hit the Storm Elemental for 52. / Critical! You hit the Storm Elemental for 170. / The Storm Elemental dies. (+1215 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 106 down here | Next boss floor 215 | Next landing past floor 220 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp [13] 3 Shield Slam 4 mp [14] 4 Holy Wrath 7 mp [15] 5 Aimed Shot 2 mp [16] H 7 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait [21] Enter Descend
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 45 of 65, run 9 of 25, about 2.2 hours played
Floor explored, 7 kills. You stand on the stairs (key Enter uses it). Gear found: Crooked Staff.
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap of Embers, Solemn Hand Axe, Patient Buckler.
Floor explored, 18 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Sharp Greataxe.
Floor explored, 78 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of Fortune.
Floor explored, 26 kills. You stand on the stairs (key Enter uses it). Gear found: Border Maul.
Floor explored, 65 kills. You stand on the stairs (key Enter uses it).
Guard 230 | Health 288 / 288 | Mana 8 / 19 | The Delve · floor 219, level 110 | Menu O
No enemies in sight.
Log: You hit the Frost Wolf for 117. / The Frost Wolf dies. (+471 XP) / You hit the Frost Wolf for 131. / The Frost Wolf dies. (+471 XP) / Critical! You hit the Frost Wolf for 164. / The Frost Wolf dies. (+471 XP) / Critical! You hit the Frost Wolf for 164. / The Frost Wolf dies. (+471 XP) / You hit the Frost Wolf for 117. / The Frost Wolf dies. (+471 XP) / Holy Wrath! / You hit the Frost Wolf for 22. / The Frost Wolf dies. (+471 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 110 down here | Next boss floor 220 | Next landing past floor 220 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp [13] 3 Shield Slam 4 mp [14] 4 Holy Wrath 7 mp [15] 5 Aimed Shot 2 mp [16] H 7 [17] M 0 [18] T 1 [19] B Bag 7 [20] Spc Wait [21] Enter Descend
```

```text
Call 46 of 65, run 9 of 25, about 2.4 hours played
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Sturdy Jerkin, Ashen Amulet, Harvest Ring.
Floor explored, 20 kills. You stand on the stairs (key Enter uses it).
Floor explored, 19 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills, 6 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Moonlit Tome, Ring of Precision, Bright Hand Axe.
Floor explored, 71 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Winter Ring.
Guard 172 | Health 288 / 288 | Mana 19 / 19 | The Delve · floor 227, level 114 | Menu O
No enemies in sight.
Log: The Antlered Stag is Rooted. / Critical! You hit the Bramble Crawler for 228. / The Bramble Crawler dies. (+406 XP) / You hit the Bramble Crawler for 92. / The Bramble Crawler is Rooted. / The Bramble Crawler dies. (+406 XP) / You hit the Antlered Stag for 49. / Your Guard soaks up the Antlered Stag's hit. / You hit the Antlered Stag for 68. / The Antlered Stag dies. (+650 XP) / You pick up 16 gold. / You pick up 20 gold. / You pick up 20 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 114 down here | Next boss floor 230 | Next landing past floor 230 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp [13] 3 Shield Slam 4 mp [14] 4 Holy Wrath 7 mp [15] 5 Aimed Shot 2 mp [16] H 1 [17] M 0 [18] T 1 [19] B Bag 4 [20] Spc Wait [21] Enter Descend
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "say Hand trip: floors 181 to 227 were calm (full Health almost every floor), then six potions went on one floor around 225. Now on 227 with one Health Potion left, going for the landing past 230.; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 47 of 65, run 9 of 25, about 2.5 hours played
Noted.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 8 kills. You stand on the stairs (key Enter uses it).
You stop: Health is low (112 of 288), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 25 | Health 112 / 288 | Mana 3 / 19 | The Delve · floor 230, level 115 | Menu O
Enemies in sight: marshal, knight
Log: You dodge the Ashen Marshal's attack. / You dodge the Fallen Knight's attack. / You hit the Fallen Knight for 99. / The Fallen Knight dies. (+2579 XP) / You dodge the Ashen Marshal's attack. / You hit the Ashen Marshal for 99. / The Ashen Marshal is Rooted. / The Ashen Marshal hits you for 68. / You drink a Health Potion. It doesn't take a turn. / You hit the Ashen Marshal for 76. / The Ashen Marshal is Rooted. / The Ashen Marshal hits you for 91. / Critical! You hit the Ashen Marshal for 98. / The Ashen Marshal hits you for 88.
Objectives: Objectives ▾ J | Level 115 down here | Boss floor Beat it and everything goes up in the bucket. | Deeper than you've ever been
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp (dimmed: you can't use it right now) [13] 3 Shield Slam 4 mp (dimmed: you can't use it right now) [14] 4 Holy Wrath 7 mp (dimmed: you can't use it right now) [15] 5 Aimed Shot 2 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 4 [20] Spc Wait (greyed: Enter Use)
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 11"
```

```text
Call 48 of 65, run 9 of 25, about 2.5 hours played
Guard 25 | Health 112 / 288 | Mana 3 / 19 | The Delve · floor 230, level 115 | Menu O
Enemies in sight: marshal, knight
Log: The Ashen Marshal hits you for 91. / Critical! You hit the Ashen Marshal for 98. / The Ashen Marshal hits you for 88.
WAITING FOR YOU: Holy Strike: an enemy next to you, in the direction you pick. Pick a direction with the keys or a click, or Esc to cancel. (key ArrowUp, ArrowDown, ArrowLeft or ArrowRight)
Objectives: Objectives ▾ J | Level 115 down here | Boss floor Beat it and everything goes up in the bucket. | Deeper than you've ever been
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp* [12] 2 Lay on Hands 6 mp (dimmed: you can't use it right now) [13] 3 Shield Slam 4 mp (dimmed: you can't use it right now) [14] 4 Holy Wrath 7 mp (dimmed: you can't use it right now) [15] 5 Aimed Shot 2 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 4 [20] Spc Wait (greyed: Enter Use)
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "key ArrowUp"
```

```text
Call 49 of 65, run 9 of 25, about 2.5 hours played
Guard 25 | Health 112 / 288 | Mana 3 / 19 | The Delve · floor 230, level 115 | Menu O
Enemies in sight: marshal, knight
Log: Critical! You hit the Ashen Marshal for 98. / The Ashen Marshal hits you for 88. / Nothing there.
Objectives: Objectives ▾ J | Level 115 down here | Boss floor Beat it and everything goes up in the bucket. | Deeper than you've ever been
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp (dimmed: you can't use it right now) [13] 3 Shield Slam 4 mp (dimmed: you can't use it right now) [14] 4 Holy Wrath 7 mp (dimmed: you can't use it right now) [15] 5 Aimed Shot 2 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 4 [20] Spc Wait (greyed: Enter Use)
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 11; key ArrowRight"
```

```text
Call 50 of 65, run 9 of 25, about 2.5 hours played
Guard 25 | Health 112 / 288 | Mana 3 / 19 | The Delve · floor 230, level 115 | Menu O
Enemies in sight: marshal, knight
Log: The Ashen Marshal hits you for 88. / Nothing there. / Nothing there.
Objectives: Objectives ▾ J | Level 115 down here | Boss floor Beat it and everything goes up in the bucket. | Deeper than you've ever been
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp (dimmed: you can't use it right now) [13] 3 Shield Slam 4 mp (dimmed: you can't use it right now) [14] 4 Holy Wrath 7 mp (dimmed: you can't use it right now) [15] 5 Aimed Shot 2 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 4 [20] Spc Wait (greyed: Enter Use)
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 11; key ArrowLeft"
```

```text
Call 51 of 65, run 9 of 25, about 2.5 hours played
Guard 25 | Health 112 / 288 | Mana 3 / 19 | The Delve · floor 230, level 115 | Menu O
Enemies in sight: marshal, knight
Log: Nothing there. / Nothing there. / Nothing there.
Objectives: Objectives ▾ J | Level 115 down here | Boss floor Beat it and everything goes up in the bucket. | Deeper than you've ever been
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp (dimmed: you can't use it right now) [13] 3 Shield Slam 4 mp (dimmed: you can't use it right now) [14] 4 Holy Wrath 7 mp (dimmed: you can't use it right now) [15] 5 Aimed Shot 2 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 4 [20] Spc Wait (greyed: Enter Use)
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 11; key ArrowDown"
```

```text
Call 52 of 65, run 9 of 25, about 2.5 hours played
Guard 25 | Health 112 / 288 | Mana 3 / 19 | The Delve · floor 230, level 115 | Menu O
Enemies in sight: marshal, knight
Log: Nothing there. / Nothing there. / Nothing there.
Objectives: Objectives ▾ J | Level 115 down here | Boss floor Beat it and everything goes up in the bucket. | Deeper than you've ever been
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp (dimmed: you can't use it right now) [13] 3 Shield Slam 4 mp (dimmed: you can't use it right now) [14] 4 Holy Wrath 7 mp (dimmed: you can't use it right now) [15] 5 Aimed Shot 2 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 4 [20] Spc Wait (greyed: Enter Use)
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "fight"
```

```text
Call 53 of 65, run 9 of 25, about 2.5 hours played
You fell on floor 230 of the Delve (A Fallen Knight got you), so the run is over: 1124 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 181 down to floor 230, which is level 115 | That's the deepest you've been. It was floor 227. | Kept 1,211,751 experience and 423 of 847 gold | Kept your best find: Winter Ring | Lost everything else you found since the last landing | Already up in the bucket: 3,837 gold and 34 items | 9 bosses beaten, and the Health you had left after the last six: The Storm Warden on 200, 84% · The White Stag on 205, 100% · The Forgemaster on 210, 100% · The Heartrot on 215, 100% · The Forgemaster on 220, 100% · The Mire Mother on 225, 66% | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 35 worth least for 1,563 gold. | Gravel Choir | Featherstep Boots | Old Molar | Ashen Amulet | Harvest Ring | Border Maul | Solemn Hand Axe | Patient Buckler | Crooked Staff | Gallows Maul | Hollow Mace | and 23 more | What did the work | Damage Aimed Shot 39%, Holy Strike 30%, Cinderlash 14%, Retribution 6%, Burning 5% | Healing Holy Strike 83%, Potions 6%, Lay on Hands 5%, Stairs 5%, Holy Wrath 1% | Mana Kills 48%, Critical hits 47%, Stairs 3%, Potions 1%, Lay on Hands 1% | Hits taken by Guard 80%, you 20% | Hurt most by  ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; wear Gravel Choir; wear Gravedigger's Gloves; items"
```

```text
Call 54 of 65, run 9 of 25, about 2.5 hours played
You equip Gravel Choir (level 107) instead of Cinderlash. It needs both hands, so Hedge Knight's Buckler has come off. You have another Gravel Choir at level 97: say the level to pick that one.
You equip Gravedigger's Gloves (level 94) instead of Pale Gloves.
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Gravel Choir (unique, level 107, weapon): 17–50 damage, two-handed, Every weapon hit carries on into another enemy next to you, for half, +3 weapon damage, +25 Health, It hums when it swings, and hums lower when it hits two at once. | [chest] Martyr's Shroud (unique, level 110, chest): Once a turn, gain 25 Guard when you're hit without any, +46 Health, Healing is 10% stronger, +4 armor, Stitched from a saint's robes. It looks after whoever's inside it, whether they deserve it or not. | [helmet] Ram's Brow (unique, level 97, helmet): Your weapon hits do extra damage, 30% of your armor, +8 armor, +26 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Gravedigger's Gloves (unique, level 94, gloves): 30% chance a weapon hit carries on into another enemy next to you, for half, +4 weapon damage, +19 Health, +2% crit chance, They're worn through at the knuckles. He dug a lot, and he argued more. | [amulet] Mire Mother's Locket (unique, level 98, amulet): Healing past full Health becomes Guard, up to 25% of your Health, Healing is 20% stronger, Potions do 20% more, +23 Health, There's a lock of hair inside. You don't want to know whose. | [boots] Cobbler's Last Hope (unique, level 96, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +17 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Bramblegrip (unique, level 102, gloves): 12% chance a weapon hit Roots the enemy for 2 turns, Your hits do 30% more damage to Rooted enemies, +7% crit chance, +3 weapon damage, +12 Health, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage, -7 Health} | ▲ Forgemaster's Maul (unique, level 97, weapon): 27–34 damage, two-handed, Your weapon hits set enemies Burning for 15 damage a turn, Your hits do 20% more damage to Burning enemies, +3 weapon damage, +19 Health, It never quite cools down, so neither does whatever it hits. {if equipped: -3 damage, -6 Health} | ▲ Ashen Marshal's Plate (unique, level 95, chest): You take 8% less damage for each enemy next to you after the first, +14 armor, +26 Health, Grey all the way through, and it still stands to attention when you put it down. {if equipped: -20 Health, +10 armor, +3 % of a monster hit turned away} | Winter Ring (rare, level 116, ring): +5% crit chance, +11% XP earned {if equipped: -21 Health, -4 spell power} | Bitter Tome (rare, level 115, offhand): +10% spell damage, +4 spell power, +26 Health, +8 mana {if equipped: -32.5 damage, +1 Health, +8 mana, +4 spell power} | Widow's Short Sword (rare, level 115, weapon): 18–26 damage, +26 Health, +4 weapon damage {if equipped: -10.5 damage, +1 Health} | Buckler of the Mind (magic, level 113, offhand): +7 armor, +8 mana {if equipped: -32.5 damage, -25 Health, +7 armor, +8 mana, +3 % of a monster hit turned away} | Boots of Fortune (magic, level 112, boots): +2% dodge, +32% chance of magic or better gear {if equipped: -17 Health} | Hand Axe of Vigor (magic, level 112, weapon): 13–34 damage, +26 Health {if equipped: -13 damage, +1 Health} | Nameless Chain Shirt (rare, level 112, chest): +9 armor, +5 spell power, +26 Health, +5% dodge {if equipped: -20 Health, +5 armor, +5 spell power, +3 % of a monster hit turned away} | Winter Short Sword (rare, level 112, weapon): 17–26 damage, +5% crit chance, +5% dodge {if equipped: -15 damage, -25 Health} | Border Boots (rare, level 112, boots): +2% dodge, +5 spell power, +6 armor {if equipped: -17 Health, +6 armor, +5 spell power, +3 % of a monster hit turned away} | Ring of the Mind (magic, level 112, ring): +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} | Bright Leather Cap (rare, level 112, helmet): +13 Health, +32% chance of magic or better gear, +6 armor {if equipped: -13 Health, -2 armor, -3 % of a monster hit turned away} | Gilded Gloves (magic, level 112, gloves): +2% crit chance, +32% gold found {if equipped: -4 damage, -19 Health} | Ashen Amulet (rare, level 112, amulet): +5 spell power, +32% chance of magic or better gear, +32% gold found {if equipped: -23 Health, +5 spell power} | Pale Leather Cap (rare, level 111, helmet): +13 Health, +5% crit chance, +8 mana, +5% dodge {if equipped: -13 Health, -8 armor, +8 mana, -16 % of a monster hit turned away} | Faithful Amulet (rare, level 110, amulet): +8 mana, +11% XP earned, +32% gold found {if equipped: -23 Health, +8 mana} (and 483 more, lower level)
Millbrook | Biscuit | 162609 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "go Training hall; press Classes; press 6; press Warrior 100; press Put Warrior in slot 2; press Ability bar"
```

```text
Call 55 of 65, run 9 of 25, about 2.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 15 talent points to spend | 162609 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 15 | Last run | Classes | Adventurer 100POINTS4 FOR YOUR BAR | always | Warrior 100 | Pyromancer 97 | Mage 100 | Priest 100 | Druid 100 | Rogue 100POINTS4 FOR YOUR BAR | slot 2 | Paladin 100POINTS | slot 1 | Necromancer 100 | Esotericist 97 | Ranger 100 | Apothecary 98 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Warrior in slot 3 | Warrior 100 | Max level | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +7 Health | +2 armor | +4 weapon damage | Iron Strike 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the f ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 15 [10] Last run [11] Adventurer 100POINTS4 FOR YOUR BAR always [12] Warrior 100* [13] Pyromancer 97 [14] Mage 100 [15] Priest 100 [16] Druid 100 [17] Rogue 100POINTS4 FOR YOUR BAR slot 2 [18] Paladin 100POINTS slot 1 [19] Necromancer 100 [20] Esotericist 97 [21] Ranger 100 [22] Apothecary 98 [23] Put Warrior in slot 3
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Put Warrior in slot 3; press Ability bar"
```

```text
Call 56 of 65, run 9 of 25, about 2.5 hours played
Training hall | Character level 100 | 15 talent points to spend | 162609 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Warrior 100 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Ability bar · 5 / 5 | 1 | Holy Strike | 1 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Shield Slam | 4 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Iron Strike | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 1 Holy Strike 1 mp | 2 Lay on Hands 6 mp | 3 Shield Slam 4 mp | 4 Holy Wrath 7 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Warrior | 5 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | ↑ | ↓ | On | Iron Strike Warrior | ↑ | ↓ | On | Shield Slam Paladin | ↑ | ↓ | On | Holy Wrath Paladin | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Warrior 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 15 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Holy Strike 1 mp [23] 2 Lay on Hands 6 mp [24] 3 Shield Slam 4 mp [25] 4 Holy Wrath 7 mp [26] + Backstab 2 mp [27] + Shadowstep 3 mp [28] + Mark for Death 3 mp [29] + Killing Spree 6 mp [30] 5 Iron Strike 4 mp [31] + War Cry 4 mp [32] + Charge 5 mp [33] + Cleave 5 mp (greyed: Sort it for me) [34] ↓ (Lay on Hands) [35] On (Lay on Hands)* [36] ↑ (Iron Strike) [37] ↓ (Iron Strike) [38] On (Iron Strike)* [39] ↑ (Shield Slam) [40] ↓ (Shield Slam) [41] On (Shield Slam)* [42] ↑ (Holy Wrath) [43] ↓ (Holy Wrath) [44] On (Holy Wrath)* [45] ↑ (Holy Strike) [46] On (Holy Strike)*
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press 3 Shield Slam 4 mp; press + Cleave 5 mp; press Sort it for me; press Talents and builds; press Warrior POINTS; more"
```

```text
Call 57 of 65, run 9 of 25, about 2.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 15 talent points to spend | 162609 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Warrior 100 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Ability bar · 5 / 5 | 1 | Holy Strike | 1 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Cleave | 5 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Iron Strike | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 1 Holy Strike 1 mp | 2 Lay on Hands 6 mp | + Shield Slam 4 mp | 4 Holy Wrath 7 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Warrior | 5 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | 3 Cleave 5 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | ↑ | ↓ | On | Iron Strike Warrior | ↑ | ↓ | On | Holy Wrath Paladin | ↑ | ↓ | On | Cleave Warrior | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Warrior 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 15 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Holy Strike 1 mp [23] 2 Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] 4 Holy Wrath 7 mp [26] + Backstab 2 mp [27] + Shadowstep 3 mp [28] + Mark for Death 3 mp [29] + Killing Spree 6 mp [30] 5 Iron Strike 4 mp [31] + War Cry 4 mp [32] + Charge 5 mp [33] 3 Cleave 5 mp (greyed: Sort it for me) [34] ↓ (Lay on Hands) [35] On (Lay on Hands)* [36] ↑ (Iron Strike) [37] ↓ (Iron Strike) [38] On (Iron Strike)* [39] ↑ (Holy Wrath) [40] ↓ (Holy Wrath) [41] On (Holy Wrath)* [42] ↑ (Cleave) [43] ↓ (Cleave) [44] On (Cleave)* [45] ↑ (Holy Strike) [46] On (Holy Strike)*
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Talents and builds; press Warrior POINTS; more"
```

```text
Call 58 of 65, run 9 of 25, about 2.5 hours played
That was all of it.
Training hall | Character level 100 | 15 talent points to spend | 162609 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Warrior 100 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Warrior POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class.  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Warrior 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Rogue POINTS [17] Warrior POINTS* [18] + (Heavy Blows) [19] + (Thick Skin) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press + (Wide Cleave); press + (Wide Cleave); press + (Wide Cleave); press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); press + (Heavy Blows); press + (Heavy Blows); press + (Heavy Blows); key Escape"
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "enter delve 181; idle"
```

```text
Call 59 of 65, run 9 of 25, about 2.5 hours played
Millbrook | Biscuit | 162609 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: hand in your 26 finished jobs at the job board. Then the Rogue's last talent. It starts with the Card den from Tobin (under In town). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 60 of 65, run 10 of 25, about 2.6 hours played
You fell on floor 215 of the Delve (An Initiate got you), so the run is over: 720 kills in all.
You fell | Back to town | An Initiate got you | From floor 181 down to floor 215, which is level 108 | Your deepest is floor 230. | Kept 669,890 experience and 203 of 407 gold | Kept your best find: Quiet Amulet | Lost everything else you found since the last landing | Already up in the bucket: 2,456 gold and 21 items | 7 bosses beaten, and the Health you had left after the last six: The White Stag on 190, 100% · The Ashen Marshal on 195, 100% · The Goblin Chief on 200, 100% · The Mire Mother on 205, 100% · The Hollow Abbot on 210, 100% · The Storm Warden on 215, 71% | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 23 worth least for 1,022 gold. | Brother Tam's Hymnal | Martyr's Shroud | Hedgehog Hauberk | Stubborn Maul | Iron Maul | Proud Boots | Staff of Embers | Sharp Gloves | Mace of the Mind | Tome of Vigor | Boots of the Mind | and 10 more | What did the work | Damage Iron Strike 44%, Holy Strike 30%, Retribution 9%, Holy Wrath 9%, Cleave 8% | Healing Holy Strike 75%, Lay on Hands 10%, Stairs 7%, Potions 5%, Holy Wrath 3% | Mana Kills 52%, Getting hit 31%, Critical hits 14%, Stairs 1%, Lay on Hands 1% | Hits taken by Guard 82%, you 18% | Hurt most ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "press Back to town; wear Gambler's Knucklebone; items"
```

```text
Call 61 of 65, run 10 of 25, about 2.6 hours played
You have no "Gambler's Knucklebone" to equip.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 166290 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-100/play "say Who did the work: Druid Rogue Necro was skeletons, Bone Spear and my weapon, with the Rogue only feeding mana. Druid Pyro Eso was weapon, wolf and fire, Eso along for the ride. Priest Druid Rogue was Backstab and Mend, Druid along. Paladin Rogue Ranger was Aimed Shot and Holy Strike.; say Different from last time: Paladin Rogue Ranger reached 230, my new deepest. Priest Druid Rogue fell shorter, 205 twice. Boss Health is on the end card now.; say The gear stand Uniques filter shows me only levels on the tiles, so I click each one to learn its name.; journal Took the old level 100 save back down the well with five classes mixes and one more built on Gravel Choir and the Gravedigger's Gloves. Paladin, Rogue and Ranger got to 230, so I was right and the bots were not. The last floor by hand, one potion left against the Ashen Marshal, was properly tense. The forty quiet floors before it were not."
```

```text
Call 62 of 65, run 10 of 25, about 2.6 hours played
Noted.
Noted.
Noted.
Written in your journal.
Millbrook | Biscuit | 166290 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

## Report

10 trips, 62 calls. All from floor 181, on Idle except where noted.

**Builds** (floor fallen, cause, who did the work)
- Druid/Rogue/Necromancer: 205 (not a fall: Auto read an Escape Scroll, so I turned that off), 215 Fallen Knight. Weapon, Bone Spear, skeletons; Rogue only fed mana.
- Druid/Pyromancer/Esotericist: 214 Rat. Weapon, wolf, fire; Esotericist along for mana.
- Priest/Druid/Rogue: 205, 205, Initiate both times. Backstab and Mend; Druid along. Down from 210/214.
- Paladin/Rogue/Ranger: 220 Ashen Marshal; 225 Frost Wolf; by hand, 230 Fallen Knight on the Marshal's boss floor. Aimed Shot and Holy Strike. New deepest: you're right, the bots aren't.
- Mine, Paladin/Ranger/Warrior: 213 Hollow Seer. Aimed Shot; Warrior supplied mana.
- Gravel Choir + Gravedigger's Gloves, Paladin/Rogue/Warrior: 215 Initiate. Iron Strike, Holy Strike.

**Bosses:** noticed. Lowest finishes: 21% and 30%. The Marshal ended one trip and was beating me on the last.

**By hand:** 181-227 was slow, mostly full Health. Floor 230, no potions, was properly tense.

**Changes**
1. Auto order/Sort: better. Never saw the heal/mana warning.
2. Overgrowth/wolf: better; up to 40% of healing.
3. Bosses/Health on card: better, though long trips list only the last six.
4. Uniques filter: better, but my view shows only levels until I click.
5. Gravedigger's Gloves: better. Buckler: no different that I noticed. Knucklebone: don't own it.
6. Less XP: no different at level 100.

Also: the well says "no supplies", yet I drank potions and read a scroll.

**Change next:** let the ladder start nearer where I fall; the first thirty-odd floors are a formality.

```text
{"success":true,"message":"Report delivered to your caller."}
```
