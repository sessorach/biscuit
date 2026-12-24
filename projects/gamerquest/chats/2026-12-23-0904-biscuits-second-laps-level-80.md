# Biscuit's second laps, level 80

Started 2026-12-23 09:04 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Read the file /tmp/claude-0/s/535855875800/scratchpad/prompt-laps2-80.txt and do exactly what it says. It has everything you need. Your final message should be the report it asks for.
```

### 1

```text
/tmp/claude-0/s/535855875800/scratchpad/prompt-laps2-80.txt
```

```text
1	You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.
2	
3	This is a one-off, on an older save of yours: the level 80 one, with everything you'd got by the end of your laps. Your real games are safe.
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
15	  - Warrior, Mage and Priest, to have something to measure by.
16	  - Druid, Mage and Apothecary again. You got to floor 173 with it from the bottom of your ladder, and said nothing in it healed you.
17	  - Warrior, Pyromancer and Apothecary, which our bots got deepest with.
18	  - Priest, Esotericist and Apothecary, which came second for them.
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
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "notes; look; items"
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
ON YOU: [ring] Gambler's Knucklebone (unique, level 53, ring): When you dodge, your next hit is a critical one, +21% gold found, +5% crit chance, +4% dodge, It's a die with no numbers. It still comes up lucky. | [weapon] Cinderlash (unique, level 44, weapon): 6–17 damage, Your weapon hits set enemies Burning for 6 damage a turn, Whatever you kill bursts, doing 8 damage to everything next to it, Your hits do 15% more damage to Burning enemies, +3% crit chance, +9 Health, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. | [chest] Hedgehog Hauberk (unique, level 81, chest): Anything that hits you up close takes 23 damage, +12 armor, +23 Health, Mail with spikes riveted on every ring. Hugs are out of the question. | [helmet] Ram's Brow (unique, level 52, helmet): Your weapon hits do extra damage, 30% of your armor, +5 armor, +16 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] The Fence's Gloves (unique, level 75, gloves): Your hits do 20% more damage to enemies under 30% Health, +33% gold found, +8% crit chance, +4% dodge, They're fingerless for counting, and a little sticky for everything else. | [amulet] Abbot's Censer (unique, level 82, amulet): +8 spell power, Healing is 15% stronger, +9 mana, +7 Health, It's still smoking, faintly. Better not to ask what's burning in there. | [boots] Lucky Boots (rare, level 67, boots): +2% dodge, +4% crit chance, +17 Health, +4 armor | [ring2] Kindling Band (unique, level 48, ring): Your critical hits set enemies Burning for 6 damage a turn, Your hits do 15% more damage to Burning enemies, +5% crit chance, +9 Health, It's warm to the touch, and warmer the closer you get to something on fire. | [offhand] Porcupine Targe (unique, level 49, offhand): Anything that hits you up close takes 11 damage, +7 armor, +13 Health, Someone glued every spine on by hand. Most of them point outwards.
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Executioner's Signet (unique, level 81, ring): Your hits do 35% more damage to enemies under 30% Health, Crits do 25% more damage, +5% crit chance, +13 Health, A plain black seal. It's only ever pressed into one kind of wax. {if equipped: +4 Health} | ▲ Brother Tam's Hymnal (unique, level 77, offhand): Healing is 25% stronger, +8 spell power, +14 Health, +6 mana, +10% spell damage, Every hymn in it is about soup. Brother Tam had priorities. {if equipped: +1 Health, -7 armor, +6 mana, +8 spell power} | ▲ Briar Hook (unique, level 75, weapon): 9–25 damage, 20% chance a weapon hit Roots the enemy for 2 turns, Your hits do 20% more damage to Rooted enemies, +3 weapon damage, +14 Health, Thorns grow back along the haft every spring, whatever you do. {if equipped: +8.5 damage, +5 Health} | Iron Gloves (rare, level 88, gloves): +6% crit chance, +21 Health {if equipped: +21 Health} | Harrow Maul (rare, level 88, weapon): 25–32 damage, two-handed, +4% dodge, +4% crit chance, +3 weapon damage {if equipped: +20 damage, -22 Health, -7 armor} | Gallows Jerkin (rare, level 87, chest): +38 Health, +4% crit chance {if equipped: +15 Health, -12 armor, -5 % of a monster hit turned away} | Sturdy Jerkin (magic, level 87, chest): +17 Health, +5 armor {if equipped: -6 Health, -7 armor} | Boots of the Mind (magic, level 87, boots): +2% dodge, +7 mana {if equipped: -17 Health, -4 armor, +7 mana} | Sturdy Boots (magic, level 87, boots): +2% dodge, +5 armor {if equipped: -17 Health, +1 armor} | Staff of Vigor (magic, level 87, weapon): 3–5 damage, two-handed, +20% spell damage, +7 spell power, +2 mana each time you kill something, +21 Health {if equipped: -7.5 damage, -1 Health, -7 armor, +7 spell power} | Hand Axe of Embers (magic, level 87, weapon): 10–28 damage, +4 spell power {if equipped: +7.5 damage, -9 Health, +4 spell power} | Tome of Precision (magic, level 85, offhand): +10% spell damage, +3 spell power, +4% crit chance {if equipped: -13 Health, -7 armor, +3 spell power} | Amulet of Fortune (magic, level 85, amulet): +27% chance of magic or better gear {if equipped: -7 Health, -9 mana, -8 spell power} | Leather Cap (normal, level 85, helmet): +10 Health {if equipped: -6 Health, -5 armor} | Amulet of the Fox (magic, level 85, amulet): +4% dodge {if equipped: -7 Health, -9 mana, -8 spell power} | Leather Cap of Embers (magic, level 85, helmet): +10 Health, +4 spell power {if equipped: -6 Health, -5 armor, +4 spell power} | Ring of the Fox (magic, level 84, ring): +4% dodge {if equipped: -9 Health} | Gloves (normal, level 82, gloves): +2% crit chance (and 482 more, lower level)
Millbrook | Biscuit | 55180 gold | Character level 80 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (3 pieces, at the gear stand). Then Siege ladders from Tobin (under Around town) opens the way to The Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband, 26 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "go Training hall; press Ability bar; look; more"
```

```text
Call 2 of 65, run 0 of 25, about 0.0 hours played
That was all of it.
Training hall | Character level 80 | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Priest 72 | ✕ | Slot 2 | Pyromancer 61 | ✕ | Slot 3 | Necromancer 65 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Wildfire | 6 mp | ✕ | 2 | Firebolt | 3 mp | ✕ | 3 | Catch Breath | 0 mp | ✕ | 4 | Mend | 4 mp | ✕ | 5 | Raise Dead | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 3 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 4 Mend 4 mp | + Blessing 4 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Pyromancer | 2 Firebolt 3 mp | + Fireball 8 mp | 1 Wildfire 6 mp | + Flashfire 8 mp | Necromancer | 5 Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | ↑ | ↓ | On | Raise Dead Necromancer | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Wildfire Pyromancer | ↑ | ↓ | On | Firebolt Pyromancer | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Priest 72 [4] ✕ [5] Slot 2 Pyromancer 61 [6] ✕ [7] Slot 3 Necromancer 65 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 3 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 4 Mend 4 mp [23] + Blessing 4 mp [24] + Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] 2 Firebolt 3 mp [28] + Fireball 8 mp [29] 1 Wildfire 6 mp [30] + Flashfire 8 mp [31] 5 Raise Dead 4 mp [32] + Bone Spear 3 mp [33] + Corpse Explosion 4 mp [34] + Army of the Dead 10 mp [35] Sort it for me [36] ↓ (Mend) [37] On (Mend)* [38] ↑ (Raise Dead) [39] ↓ (Raise Dead) [40] On (Raise Dead)* [41] ↑ (Catch Breath) [42] ↓ (Catch Breath) [43] On (Catch Breath)* [44] ↑ (Wildfire) [45] ↓ (Wildfire) [46] On (Wildfire)* [47] ↑ (Firebolt) [48] On (Firebolt)*
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "key Escape; go Your cottage; look; go Gear stand; look"
```

```text
Call 3 of 65, run 0 of 25, about 0.0 hours played
Your gear · 500 in your stash of 500 | 55180 gold | Leave Esc | Cinderlash | WEAPON | Porcupine Targe | OFFHAND | Ram's Brow | HELMET | Hedgehog Hauberk | CHEST | The Fence's Gloves | GLOVES | Lucky Boots | BOOTS | Gambler's Knucklebone | LEFT RING | Abbot's Censer | AMULET | Kindling Band | RIGHT RING | Biscuit | Biscuit, at character level 80 | Health | 143 | Mana | 37 | Weapon damage | 6–17 | Armor | 28 (46% off hits from level 80 foes) | Crit | 35% | Dodge | 14.6% | Spell power | +12 | Against Burning enemies | +65% damage | Gold found | +53.1% | XP earned | +0.3% | Adventurer 80 | 90,072 of 93,109 XP | Priest 72 | 16,875 of 21,718 XP | Pyromancer 61 | 4,079 of 7,612 XP | Necromancer 65 | 7,668 of 11,145 XP | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Uniques | Sell all 500 unequipped · 17,994g | Drop one here to sell it | ▲ is better than what you've got on. | That's a lot of gear. Your loot bucket can pick what to sell and what to keep. | 77 | ▲ | 75 | ▲ | 81 | ▲ | 85 | 82 | 82 | 81 | 79 | 78 | 80 | 80 | 77 | 77 | 75 | 72 | 72 | 69 | 70 | 70 | 68 | 67 | 67 | 67 | 67 | 67 | 63 | 65 | 65 | 64 | 61 | 62 | 62 | 59 | 60 | 60 | 57 | 57 | 58 | 57 | 57 | 55 | 55 | 49 | 50 | 49 | 57 | 47 | 44 | 67 | 56 | 57 | 51 | 82 | 51 | 52 | 88 | 87 | 87 | 86 | 85 | 85 | 84 | 82 | 82 | 82 | 80 | 80 | 77 | 77 | 77 | 75 | 75 | 75 | 73 | 71 | 73 | 72 | 72 | 69 | 70 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Cinderlash WEAPON [3] Porcupine Targe OFFHAND [4] Ram's Brow HELMET [5] Hedgehog Hauberk CHEST [6] The Fence's Gloves GLOVES [7] Lucky Boots BOOTS [8] Gambler's Knucklebone LEFT RING [9] Abbot's Censer AMULET [10] Kindling Band RIGHT RING [11] All* [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] Uniques [21] Sell all 500 unequipped · 17,994g [22] 77 ▲ [23] 75 ▲ [24] 81 ▲ [25] 85 [26] 82 [27] 82 [28] 81 [29] 79 [30] 78 [31] 80 [32] 80 [33] 77 [34] 77 [35] 75 [36] 72 [37] 72 [38] 69 [39] 70 [40] 70 [41] 68 [42] 67 [43] 67 [44] 67 [45] 67 [46] 67 [47] 63 [48] 65 [49] 65 [50] 64 [51] 61 [52] 62 [53] 62 [54] 59 [55] 60 [56] 60 [57] 57 [58] 57 [59] 58 [60] 57
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press 20; look; more"
```

```text
Call 4 of 65, run 0 of 25, about 0.0 hours played
... | 70 | 68 | 68 | 67 | 67 | 67 | 65 | 65 | 62 | 63 | 62 | 62 | 61 | 60 | 60 | 59 | 57 | 57 | 53 | 47 | 45 | 88 | 87 | 87 | 86 | 83 | 85 | 85 | 84 | 82 | 82 | 79 | 81 | 80 | 80 | 77 | 77 | 76 | 75 | 75 | 72 | 72 | 72 | 70 | 70 | 68 | 69 | 68 | 67 | 67 | 65 | 64 | 65 | 65 | 63 | 62 | 62 | 60 | 60 | 59 | 57 | 57 | 55 | 53 | 52 | 50 | 48 | 46 | 47 | 46 | 70 | 87 | 87 | 87 | 84 | 84 | 85 | 85 | 83 | 84 | 82 | 82 | 82 | 81 | 80 | 80 | 79 | 76 | 77 | 77 | 73 | 75 | 75 | 72 | 72 | 70 | 70 | 70 | 67 | 67 | 67 | 67 | 64 | 65 | 65 | 65 | 63 | 62 | 62 | 60 | 60 | 59 | 58 | 57 | 57 | 52 | 44 | 85 | 85 | 85 | 85 | 84 | 85 | 84 | 85 | 85 | 82 | 82 | 81 | 80 | 80 | 79 | 76 | 77 | 77 | 74 | 75 | 75 | 74 | 73 | 72 | 72 | 71 | 70 | 70 | 67 | 67 | 67 | 65 | 65 | 61 | 62 | 62 | 60 | 60 | 58 | 57 | 57 | 57 | 55 | 55 | 50 | 45 | 52 | 75 | 72 | 72 | 69 | 70 | 70 | 70 | 68 | 67 | 67 | 67 | 65 | 65 | 65 | 62 | 62 | 61 | 60 | 60 | 57 | 55 | 52 | 51 | 52 | 47 | 75 | 72 | 72 | 70 | 67 | 65 | 65 | 65 | 61 | 62 | 62 | 60 | 60 | 58 | 57 | 57 | 50 | 50 | 46 | 47 | 45 | 44 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 79 | 81 | 79 | 80 | 80 | 77 | 77 | 74 | 75 | 75 | 75 | 74 | 72 | 72 | 71 | 70 | 70 | 68 | 67 | 67 | 69 | 67 | 67 | 67 | 64 | 66 | 65 | 65 | 62 | 62 | 62 | 60 | 58 | 60 | 60 | 57 | 57 | 56 | 49 | 47 | 47 | 45 | 45 | 78 | 77 | 77 | 77 | 75 | 75 | 74 | 72 | 70 | 72 | 69 | 68 | 70 | 70 | 67 | 67 | 67 | 65 | 65 | 65 | 62 | 62 | 60 | 60 | 57 | 57 | 53 | 55 | 55 | 55 | 50 | 45 | 41 | 74 | 72 | 72 | 68 | 70 | 70 | 66 | 66 | 67 | 67 | 64 | 65 | 65 | 64 | 62 | 62 | 60 | 60 | 57 | 50 | 52 | 52 | 50 | 47 | 44 | 44 | 70 | 70 | 70 | 70 | 69 | 70 | 70 | 67 | 67 | 65 | 65 | 62 | 62 | 62 | 62 | 60 | 59 | 57 | 57 | 56 | 55 | 47 | 45 | 26 | 46 | 44 | 51 | 49 | 50 | 51 | 50 | 48 | 51 | 49 | 50
Your gear · 500 in your stash of 500 | 55180 gold | Leave Esc | Cinderlash | WEAPON | Porcupine Targe | OFFHAND | Ram's Brow | HELMET | Hedgehog Hauberk | CHEST | The Fence's Gloves | GLOVES | Lucky Boots | BOOTS | Gambler's Knucklebone | LEFT RING | Abbot's Censer | AMULET | Kindling Band | RIGHT RING | Biscuit | Biscuit, at character level 80 | Health | 143 | Mana | 37 | Weapon damage | 6–17 | Armor | 28 (46% off hits from level 80 foes) | Crit | 35% | Dodge | 14.6% | Spell power | +12 | Against Burning enemies | +65% damage | Gold found | +53.1% | XP earned | +0.3% | Adventurer 80 | 90,072 of 93,109 XP | Priest 72 | 16,875 of 21,718 XP | Pyromancer 61 | 4,079 of 7,612 XP | Necromancer 65 | 7,668 of 11,145 XP | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Uniques | Sell all 500 unequipped · 17,994g | Drop one here to sell it | ▲ is better than what you've got on. | That's a lot of gear. Your loot bucket can pick what to sell and what to keep. | 77 | ▲ | 75 | ▲ | 81 | ▲ | 49 | 57 | 47 | 67 | 56 | 57 | 51 | 82 | 51 | 52 | 77 | 52 | 50 | 47 | 70 | 67 | 44 | 52 | 70 | 55 | 75 | 65 | 57 | 45 | 77 | 55 | 74 | 50 | 56 | 26 | 51 | 49 | 50 | 51 | 50 | 49 | 51 | 51 | 51 | 52 | 49 | 56 | 46 | 36 | 46 | 9 | 18 | 1 | 46
BUTTONS: [1] Leave Esc [2] Cinderlash WEAPON [3] Porcupine Targe OFFHAND [4] Ram's Brow HELMET [5] Hedgehog Hauberk CHEST [6] The Fence's Gloves GLOVES [7] Lucky Boots BOOTS [8] Gambler's Knucklebone LEFT RING [9] Abbot's Censer AMULET [10] Kindling Band RIGHT RING [11] All [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] Uniques* [21] Sell all 500 unequipped · 17,994g [22] 77 ▲ [23] 75 ▲ [24] 81 ▲ [25] 49 [26] 57 [27] 47 [28] 67 [29] 56 [30] 57 [31] 51 [32] 82 [33] 51 [34] 52 [35] 77 [36] 52 [37] 50 [38] 47 [39] 70 [40] 67 [41] 44 [42] 52 [43] 70 [44] 55 [45] 75 [46] 65 [47] 57 [48] 45 [49] 77 [50] 55 [51] 74 [52] 50 [53] 56 [54] 26 [55] 51 [56] 49 [57] 50 [58] 51 [59] 50 [60] 49
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "wear Gravedigger's Gloves; wear Hedge Knight's Buckler; items"
```

```text
Call 5 of 65, run 0 of 25, about 0.0 hours played
You equip Gravedigger's Gloves (level 51) instead of The Fence's Gloves. You have another Gravedigger's Gloves at level 1: say the level to pick that one.
You have no "Hedge Knight's Buckler" to equip.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Cinderlash WEAPON [3] Porcupine Targe OFFHAND [4] Ram's Brow HELMET [5] Hedgehog Hauberk CHEST [6] The Fence's Gloves GLOVES [7] Lucky Boots BOOTS [8] Gambler's Knucklebone LEFT RING [9] Abbot's Censer AMULET [10] Kindling Band RIGHT RING [11] All [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] Uniques* [21] Sell all 500 unequipped · 17,994g [22] 77 ▲ [23] 75 ▲ [24] 81 ▲ [25] 49 [26] 57 [27] 47 [28] 67 [29] 56 [30] 57 [31] 51 [32] 82 [33] 51 [34] 52 [35] 77 [36] 52 [37] 50 [38] 47 [39] 70 [40] 67 [41] 44 [42] 52 [43] 70 [44] 55 [45] 75 [46] 65 [47] 57 [48] 45 [49] 77 [50] 55 [51] 74 [52] 50 [53] 56 [54] 26 [55] 51 [56] 49 [57] 50 [58] 51 [59] 50 [60] 49
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "items"
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "wear Hedge Knight Buckler; wear The Fence's Gloves; key Escape; key Escape; go Training hall; press Talents and builds; look; more"
```

```text
Call 6 of 65, run 0 of 25, about 0.0 hours played
ON YOU: [ring] Gambler's Knucklebone (unique, level 53, ring): When you dodge, your next hit is a critical one, +21% gold found, +5% crit chance, +4% dodge, It's a die with no numbers. It still comes up lucky. | [weapon] Cinderlash (unique, level 44, weapon): 6–17 damage, Your weapon hits set enemies Burning for 6 damage a turn, Whatever you kill bursts, doing 8 damage to everything next to it, Your hits do 15% more damage to Burning enemies, +3% crit chance, +9 Health, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. | [chest] Hedgehog Hauberk (unique, level 81, chest): Anything that hits you up close takes 23 damage, +12 armor, +23 Health, Mail with spikes riveted on every ring. Hugs are out of the question. | [helmet] Ram's Brow (unique, level 52, helmet): Your weapon hits do extra damage, 30% of your armor, +5 armor, +16 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Gravedigger's Gloves (unique, level 51, gloves): 30% chance a weapon hit carries on into another enemy next to you, for half, +3 weapon damage, +12 Health, +2% crit chance, They're worn through at the knuckles. He dug a lot, and he argued more. | [amulet] Abbot's Censer (unique, level 82, amulet): +8 spell power, Healing is 15% stronger, +9 mana, +7 Health, It's still smoking, faintly. Better not to ask what's burning in there. | [boots] Lucky Boots (rare, level 67, boots): +2% dodge, +4% crit chance, +17 Health, +4 armor | [ring2] Kindling Band (unique, level 48, ring): Your critical hits set enemies Burning for 6 damage a turn, Your hits do 15% more damage to Burning enemies, +5% crit chance, +9 Health, It's warm to the touch, and warmer the closer you get to something on fire. | [offhand] Porcupine Targe (unique, level 49, offhand): Anything that hits you up close takes 11 damage, +7 armor, +13 Health, Someone glued every spine on by hand. Most of them point outwards.
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Executioner's Signet (unique, level 81, ring): Your hits do 35% more damage to enemies under 30% Health, Crits do 25% more damage, +5% crit chance, +13 Health, A plain black seal. It's only ever pressed into one kind of wax. {if equipped: +4 Health} | ▲ Brother Tam's Hymnal (unique, level 77, offhand): Healing is 25% stronger, +8 spell power, +14 Health, +6 mana, +10% spell damage, Every hymn in it is about soup. Brother Tam had priorities. {if equipped: +1 Health, -7 armor, +6 mana, +8 spell power} | ▲ Briar Hook (unique, level 75, weapon): 9–25 damage, 20% chance a weapon hit Roots the enemy for 2 turns, Your hits do 20% more damage to Rooted enemies, +3 weapon damage, +14 Health, Thorns grow back along the haft every spring, whatever you do. {if equipped: +8.5 damage, +5 Health} | Iron Gloves (rare, level 88, gloves): +6% crit chance, +21 Health {if equipped: -3 damage, +9 Health} | Harrow Maul (rare, level 88, weapon): 25–32 damage, two-handed, +4% dodge, +4% crit chance, +3 weapon damage {if equipped: +20 damage, -22 Health, -7 armor} | Gallows Jerkin (rare, level 87, chest): +38 Health, +4% crit chance {if equipped: +15 Health, -12 armor, -5 % of a monster hit turned away} | Sturdy Jerkin (magic, level 87, chest): +17 Health, +5 armor {if equipped: -6 Health, -7 armor} | Boots of the Mind (magic, level 87, boots): +2% dodge, +7 mana {if equipped: -17 Health, -4 armor, +7 mana} | Sturdy Boots (magic, level 87, boots): +2% dodge, +5 armor {if equipped: -17 Health, +1 armor} | Staff of Vigor (magic, level 87, weapon): 3–5 damage, two-handed, +20% spell damage, +7 spell power, +2 mana each time you kill something, +21 Health {if equipped: -7.5 damage, -1 Health, -7 armor, +7 spell power} | Hand Axe of Embers (magic, level 87, weapon): 10–28 damage, +4 spell power {if equipped: +7.5 damage, -9 Health, +4 spell power} | Tome of Precision (magic, level 85, offhand): +10% spell damage, +3 spell power, +4% crit chance {if equipped: -13 Health, -7 armor, +3 spell power} | Amulet of Fortune (magic, level 85, amulet): +27% chance of magic or better gear {if equipped: -7 Health, -9 mana, -8 spell power} | Leather Cap (normal, level 85, helmet): +10 Health {if equipped: -6 Health, -5 armor} | Amulet of the Fox (magic, level 85, amulet): +4% dodge {if equipped: -7 Health, -9 mana, -8 spell power} | Leather Cap of Embers (magic, level 85, helmet): +10 Health, +4 spell power {if equipped: -6 Health, -5 armor, +4 spell power} | Ring of the Fox (magic, level 84, ring): +4% dodge {if equipped: -9 Health} | Gloves (normal, level 82, gloves): +2% crit chance {if equipped: -3 damage, -12 Health} (and 482 more, lower level)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Cinderlash WEAPON [3] Porcupine Targe OFFHAND [4] Ram's Brow HELMET [5] Hedgehog Hauberk CHEST [6] The Fence's Gloves GLOVES [7] Lucky Boots BOOTS [8] Gambler's Knucklebone LEFT RING [9] Abbot's Censer AMULET [10] Kindling Band RIGHT RING [11] All [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] Uniques* [21] Sell all 500 unequipped · 17,994g [22] 77 ▲ [23] 75 ▲ [24] 81 ▲ [25] 49 [26] 57 [27] 47 [28] 67 [29] 56 [30] 57 [31] 51 [32] 82 [33] 51 [34] 52 [35] 77 [36] 52 [37] 50 [38] 47 [39] 70 [40] 67 [41] 44 [42] 52 [43] 70 [44] 55 [45] 75 [46] 65 [47] 57 [48] 45 [49] 77 [50] 55 [51] 74 [52] 50 [53] 56 [54] 26 [55] 51 [56] 49 [57] 50 [58] 51 [59] 50 [60] 49
```

```text
Call 7 of 65, run 0 of 25, about 0.0 hours played
You have no "Hedge Knight Buckler" to equip.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Cinderlash WEAPON [3] Porcupine Targe OFFHAND [4] Ram's Brow HELMET [5] Hedgehog Hauberk CHEST [6] The Fence's Gloves GLOVES [7] Lucky Boots BOOTS [8] Gambler's Knucklebone LEFT RING [9] Abbot's Censer AMULET [10] Kindling Band RIGHT RING [11] All [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] Uniques* [21] Sell all 500 unequipped · 17,994g [22] 77 ▲ [23] 75 ▲ [24] 81 ▲ [25] 49 [26] 57 [27] 47 [28] 67 [29] 56 [30] 57 [31] 51 [32] 82 [33] 51 [34] 52 [35] 77 [36] 52 [37] 50 [38] 47 [39] 70 [40] 67 [41] 44 [42] 52 [43] 70 [44] 55 [45] 75 [46] 65 [47] 57 [48] 45 [49] 77 [50] 55 [51] 74 [52] 50 [53] 56 [54] 26 [55] 51 [56] 49 [57] 50 [58] 51 [59] 50 [60] 49
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "wear The Fence's Gloves; key Escape; key Escape; go Training hall; press Talents and builds; look; more"
```

```text
Call 8 of 65, run 0 of 25, about 0.0 hours played
You equip The Fence's Gloves (level 75) instead of Gravedigger's Gloves. You have another The Fence's Gloves at level 50 and 46 and 46 and 46: say the level to pick that one.
That was all of it.
Training hall | Character level 80 | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Priest 72 | ✕ | Slot 2 | Pyromancer 61 | ✕ | Slot 3 | Necromancer 65 | ✕ | Classes | Ability bar | Talents and builds | Last run | Talents · 0 of 26 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Priest | Pyromancer | Necromancer | Priest tree · 9 points Reset | Tier 1 | Greater Mend | 3 / 3 | Mend heals 2 more per rank. (+6 healing total) | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 3 / 3 | Heal 1 Health per kill, per rank. (3 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Yours | Mend and Blessing cost 1 less mana. | Free once tier 3 ope ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Priest 72 [4] ✕ [5] Slot 2 Pyromancer 61 [6] ✕ [7] Slot 3 Necromancer 65 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Last run [13] Reset all [14] Adventurer [15] Priest* [16] Pyromancer [17] Necromancer [18] Reset [19] − (Greater Mend) [20] − (Devotion) [21] − (Renewal)
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Classes; look; more"
```

```text
Call 9 of 65, run 0 of 25, about 0.0 hours played
...ns. | Tier 4 | Sanctity | 0 / 3 | +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Yours | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes half that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above, and Priest level 75 | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 80 | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Priest 72 | ✕ | Slot 2 | Pyromancer 61 | ✕ | Slot 3 | Necromancer 65 | ✕ | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 80 | always | Warrior 65 | Pyromancer 61 | slot 2 | Mage 67 | Priest 72 | slot 1 | Druid 57 | Rogue 59 | Paladin 69 | Necromancer 65 | slot 3 | Esotericist 64 | Ranger 50 | Apothecary 65 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Priest out | Its talent points come back to you to spend again. | Priest 72 | 16,875 of 21,718 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | +2 mana · next point at level 76 | +1 spell power | Mend ON YOUR BAR 5 mana · no cooldown | Heal 14 Health, plus your spell power. | Heals 39 (14 base, +12 spell power, +50% healing) | Blessing 5 mana · 8 turn cooldown | Gain 8 Guard, plus your spell power. Guard takes hits before your Health does. | Guard 20 (8 base, +12 spell power) | Guardian ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Priest 72 [4] ✕ [5] Slot 2 Pyromancer 61 [6] ✕ [7] Slot 3 Necromancer 65 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Last run [13] Adventurer 80 always [14] Warrior 65 [15] Pyromancer 61 slot 2 [16] Mage 67 [17] Priest 72 slot 1* [18] Druid 57 [19] Rogue 59 [20] Paladin 69 [21] Necromancer 65 slot 3 [22] Esotericist 64 [23] Ranger 50 [24] Apothecary 65 [25] Take Priest out
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press 8; press ✕; press ✕; press Warrior 65; look"
```

```text
Call 10 of 65, run 0 of 25, about 0.0 hours played
Training hall | Character level 80 | 26 talent points to spend | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 26 | Last run | Classes | Adventurer 80POINTS3 FOR YOUR BAR | always | Warrior 65 | Pyromancer 61 | Mage 67 | Priest 72 | Druid 57 | Rogue 59 | Paladin 69 | Necromancer 65 | Esotericist 64 | Ranger 50 | Apothecary 65 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Warrior in slot 1 | Warrior 65 | 4,438 of 11,145 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +4 Health · next point at level 66 | +1 armor · next point at level 73 | +2 weapon damage · next point at level 73 | Iron Strike 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | War Cry 4 mana · 10 turn cooldown | Every enemy you can see wit ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Classes* [4] Ability bar 3 [5] Talents and builds 26 [6] Last run [7] Adventurer 80POINTS3 FOR YOUR BAR always [8] Warrior 65* [9] Pyromancer 61 [10] Mage 67 [11] Priest 72 [12] Druid 57 [13] Rogue 59 [14] Paladin 69 [15] Necromancer 65 [16] Esotericist 64 [17] Ranger 50 [18] Apothecary 65 [19] Put Warrior in slot 1
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Put Warrior in slot 1; press Mage 67; press Put Mage in slot 2; press Priest 72; press Put Priest in slot 3; press Ability bar; look; more"
```

```text
Call 11 of 65, run 0 of 25, about 0.0 hours played
...hin 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | STILL TO COME | Bloodlust from a quest
Training hall | Character level 80 | 26 talent points to spend | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Warrior 65 | ✕ | Slot 2 | Mage 67 | ✕ | Slot 3 | Priest 72 | ✕ | Classes | Ability bar | Talents and builds 26 | Last run | Ability bar · 5 / 5 | 1 | Charge | 5 mp | ✕ | 2 | Cleave | 5 mp | ✕ | 3 | Catch Breath | 0 mp | ✕ | 4 | Iron Strike | 4 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 3 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 4 Iron Strike 4 mp | 5 War Cry 4 mp | 1 Charge 5 mp | 2 Cleave 5 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Priest | + Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing on your bar heals you. Bandage, Mend or Guardian Spirit would. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | War Cry Warrior | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Iron Strike Warrior | ↑ | ↓ | On | Charge Warrior | ↑ |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Warrior 65 [4] ✕ [5] Slot 2 Mage 67 [6] ✕ [7] Slot 3 Priest 72 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 26 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 3 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 4 Iron Strike 4 mp [23] 5 War Cry 4 mp [24] 1 Charge 5 mp [25] 2 Cleave 5 mp [26] + Magic Missile 3 mp [27] + Arcane Blast 7 mp [28] + Blink 4 mp [29] + Mana Shield 3 mp [30] + Starfall 14 mp [31] + Mend 5 mp [32] + Blessing 5 mp [33] + Guardian Spirit 7 mp [34] + Radiance 8 mp [35] + Consecrate 8 mp [36] Sort it for me [37] ↓ (War Cry) [38] On (War Cry)* [39] ↑ (Catch Breath) [40] ↓ (Catch Breath) [41] On (Catch Breath)* [42] ↑ (Iron Strike) [43] ↓ (Iron Strike) [44] On (Iron Strike)* [45] ↑ (Charge) [46] ↓ (Charge) [47] On (Charge)* [48] ↑ (Cleave) [49] On (Cleave)*
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Charge 5 mp; press Cleave 5 mp; press War Cry 4 mp; press + Arcane Blast 7 mp; press + Mend 5 mp; press + Guardian Spirit 7 mp; press Sort it for me; look; more"
```

```text
Call 12 of 65, run 0 of 25, about 0.0 hours played
...↓ | On | Cleave Warrior | ↑ | ↓ | On
Training hall | Character level 80 | 26 talent points to spend | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Warrior 65 | ✕ | Slot 2 | Mage 67 | ✕ | Slot 3 | Priest 72 | ✕ | Classes | Ability bar | Talents and builds 26 | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Catch Breath | 0 mp | ✕ | 4 | Iron Strike | 4 mp | ✕ | 5 | Arcane Blast | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 3 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 4 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Mage | + Magic Missile 3 mp | 5 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | ↑ | ↓ | On | Guardian Spirit Priest | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Iron Strike Warrior | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Warrior 65 [4] ✕ [5] Slot 2 Mage 67 [6] ✕ [7] Slot 3 Priest 72 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 26 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 3 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 4 Iron Strike 4 mp [23] + War Cry 4 mp [24] + Charge 5 mp [25] + Cleave 5 mp [26] + Magic Missile 3 mp [27] 5 Arcane Blast 7 mp [28] + Blink 4 mp [29] + Mana Shield 3 mp [30] + Starfall 14 mp [31] 1 Mend 5 mp [32] + Blessing 5 mp [33] 2 Guardian Spirit 7 mp [34] + Radiance 8 mp [35] + Consecrate 8 mp (greyed: Sort it for me) [36] ↓ (Mend) [37] On (Mend)* [38] ↑ (Guardian Spirit) [39] ↓ (Guardian Spirit) [40] On (Guardian Spirit)* [41] ↑ (Catch Breath) [42] ↓ (Catch Breath) [43] On (Catch Breath)* [44] ↑ (Arcane Blast) [45] ↓ (Arcane Blast) [46] On (Arcane Blast)* [47] ↑ (Iron Strike) [48] On (Iron Strike)*
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Talents and builds; press Mage; look; more"
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Warrior; look; more"
```

```text
Call 13 of 65, run 0 of 25, about 0.0 hours played
That was all of it.
Training hall | Character level 80 | 26 talent points to spend | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Warrior 65 | ✕ | Slot 2 | Mage 67 | ✕ | Slot 3 | Priest 72 | ✕ | Classes | Ability bar | Talents and builds 26 | Last run | Talents · 26 of 26 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Mage POINTS | Priest POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Milesto ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Warrior 65 [4] ✕ [5] Slot 2 Mage 67 [6] ✕ [7] Slot 3 Priest 72 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 26* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS [15] Mage POINTS* [16] Priest POINTS [17] + (Focus) [18] + (Deep Reserves)
```

```text
Call 14 of 65, run 0 of 25, about 0.0 hours played
...ne | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Milestone | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Mage level 75 | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 80 | 26 talent points to spend | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Warrior 65 | ✕ | Slot 2 | Mage 67 | ✕ | Slot 3 | Priest 72 | ✕ | Classes | Ability bar | Talents and builds 26 | Last run | Talents · 26 of 26 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Mage POINTS | Priest POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once tier 3 o ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Warrior 65 [4] ✕ [5] Slot 2 Mage 67 [6] ✕ [7] Slot 3 Priest 72 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 26* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS* [15] Mage POINTS [16] Priest POINTS [17] + (Heavy Blows) [18] + (Thick Skin)
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Priest POINTS; press + (Greater Mend); press + (Greater Mend); press + (Greater Mend); press + (Devotion); press + (Devotion); press + (Devotion); press + (Renewal); press + (Renewal); press + (Renewal); press Lifebond; look"
```

```text
Call 15 of 65, run 0 of 25, about 0.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 80 | 17 talent points to spend | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Warrior 65 | ✕ | Slot 2 | Mage 67 | ✕ | Slot 3 | Priest 72 | ✕ | Classes | Ability bar | Talents and builds 17 | Last run | Talents · 17 of 26 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Mage POINTS | Priest POINTS | Priest tree · 9 points Reset | Tier 1 | Greater Mend | 3 / 3 | Mend heals 2 more per rank. (+6 healing total) | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 3 / 3 | Heal 1 Health per kill, per rank. (3 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Yours | Mend and Blessing  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Warrior 65 [4] ✕ [5] Slot 2 Mage 67 [6] ✕ [7] Slot 3 Priest 72 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 17* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Mage POINTS [17] Priest POINTS* [18] Reset [19] − (Greater Mend) [20] − (Devotion) [21] + (Shield of Faith) [22] − (Renewal) [23] + (Deep Mend) [24] + (Martyr) [25] + (Sanctity) [26] + (Shining)
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Mage POINTS; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); press + (Wellspring); press + (Wellspring); press + (Wellspring); press Warrior POINTS; press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); look"
```

```text
Call 16 of 65, run 0 of 25, about 0.0 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 80 | 3 talent points to spend | 55180 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Warrior 65 | ✕ | Slot 2 | Mage 67 | ✕ | Slot 3 | Priest 72 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 26 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Mage POINTS | Priest POINTS | Warrior tree · 2 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 2 / 3 | +4 max Health per rank. (+8 max Health total) | + | − | Tier 2 | Spend 1 more point above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 4 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, fr ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Warrior 65 [4] ✕ [5] Slot 2 Mage 67 [6] ✕ [7] Slot 3 Priest 72 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS* [16] Mage POINTS [17] Priest POINTS [18] Reset [19] + (Heavy Blows) [20] + (Thick Skin) [21] − (Thick Skin)
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); key Escape; go The old well; look"
```

```text
Call 17 of 65, run 0 of 25, about 0.0 hours played
The old well | 55180 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 81. It's level 41, well under you | Floor 1 | Floor 21 | Floor 41 | Floor 61 | Floor 81 | The deepest you've been is floor 180. | It's a long way between levels. It gets a level harder every 2 floors, and the floors are bigger than the ones you're used to. Each could be from any dungeon you've opened up. There's a boss every 5, and past every 10th floor there's a landing, where everything you've found goes up to town in the bucket. A fall only costs you what you've found since. | The gear's what you go down for. It's the level of the floor you found it on, up to 10 over your own, and any boss can drop its own unique. There's a rare waiting the first time you get to each landing, and every 50 floors it's a unique. | There are no supplies, and you get about two thirds of the XP and gold you'd get from a dungeon in the same time. Once the floors get past the level you were when you climbed down, those stop going up. | Auto and Idle work down here. So does Repeat, and it carries on when you fall, because that's how most trips end.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down [6] Floor 1 (Start from) [7] Floor 21 (Start from) [8] Floor 41 (Start from) [9] Floor 61 (Start from) [10] Floor 81 (Start from)*
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "key Escape; wear Brother Tam's Hymnal; enter delve 81; idle"
```

```text
Call 18 of 65, run 1 of 25, about 0.5 hours played
You equip Brother Tam's Hymnal (level 77) instead of Porcupine Targe.
You fell on floor 185 of the Delve (A Cutpurse got you), so the run is over: 1629 kills in all.
You fell | Back to town | A Cutpurse got you | From floor 81 down to floor 185, which is level 93 | That's the deepest you've been. It was floor 180. | Kept 45,989 experience and 183 of 367 gold | Kept your best find: Amulet of Precision | Lost everything else you found since the last landing | Waiting for you past floor 180: Quiet Boots | Already up in the bucket: 7,087 gold and 71 items | 20 bosses beaten, and the Health you had left after the last six: The Hollow Abbot on 155, 100% · The Goblin Chief on 160, 100% · The Heartrot on 165, 100% · The Heartrot on 170, 100% · The Heartrot on 175, 100% · The Bandit Captain on 180, 93% | The strays following you bolted when you fell. | 4 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 72 worth least for 1,947 gold. | The Captain's Tricorn | Corpse-Candle | Crown of Thistles | Lucky Copper | Pale Buckler | Quiet Boots | Storm Greataxe | Winter Amulet | Bright Short Sword | Stubborn Greataxe | Borrowed Boots | and 60 more | What did the work | Damage Hedgehog Hauberk 26%, Your weapon 25%, Arcane Blast 22%, Iron Strike 15%, Cinderlash 9% | Healing Mend 62%, Lifebond 30%, Potions 6%, Kills 2% | Mana Getting hit 50%, Catch Breath 25%, Stairs 16%, Potions 5%, Arcan ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Back to town; say WMP fell at 185 from 81, a Cutpurse got me, not a boss: six bosses left me 93-100 percent Health. Hedgehog Hauberk did the most damage (26), Arcane Blast 22, Lifebond 30 of healing.; go Training hall; press Classes; press ✕; press Druid 57; press Put Druid in slot 1; look"
```

```text
Call 19 of 65, run 1 of 25, about 0.5 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 81 | 6 talent points to spend | 64397 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Mage 68 | ✕ | Slot 2 | Priest 73 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 6 | Last run | Classes | Adventurer 81POINTS3 FOR YOUR BAR | always | Warrior 66 | Pyromancer 61 | Mage 68POINTS4 FOR YOUR BAR | slot 1 | Priest 73POINTS3 FOR YOUR BAR | slot 2 | Druid 57 | Rogue 59 | Paladin 69 | Necromancer 65 | Esotericist 64 | Ranger 50 | Apothecary 65 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Druid in slot 3 | Druid 57 | 4,840 of 5,199 XP | It'll catch up. The XP it takes your Priest to go up one level would take the Druid to level 61. | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush that hides you and heals you. You bring it for one or two of those, not all of them. It suits anyone who fights from a distance. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +4 Health · next point at level 66 | +1 mana · next point at level 68 | Spell power · fi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Mage 68 [4] ✕ [5] Slot 2 Priest 73 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 6 [10] Last run [11] Adventurer 81POINTS3 FOR YOUR BAR always [12] Warrior 66 [13] Pyromancer 61 [14] Mage 68POINTS4 FOR YOUR BAR slot 1 [15] Priest 73POINTS3 FOR YOUR BAR slot 2 [16] Druid 57* [17] Rogue 59 [18] Paladin 69 [19] Necromancer 65 [20] Esotericist 64 [21] Ranger 50 [22] Apothecary 65 [23] Put Druid in slot 3
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press 6; press Apothecary 65; press Put Apothecary in slot 2; press Druid 57; press Put Druid in slot 1; press Ability bar; look; more"
```

```text
Call 20 of 65, run 1 of 25, about 0.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 81 | 15 talent points to spend | 64397 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Mage 68 | ✕ | Slot 2 | Apothecary 65 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 15 | Last run | Classes | Adventurer 81POINTS | always | Warrior 66 | Pyromancer 61 | Mage 68POINTS | slot 1 | Priest 73 | Druid 57 | Rogue 59 | Paladin 69 | Necromancer 65 | Esotericist 64 | Ranger 50 | Apothecary 65POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Druid in slot 3 | Druid 57 | 4,840 of 5,199 XP | It'll catch up. The XP it takes your Mage to go up one level would take the Druid to level 60. | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush that hides you and heals you. You bring it for one or two of those, not all of them. It suits anyone who fights from a distance. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +4 Health · next point at level 66 | +1 mana · next point at level 68 | Spell power · first point at level 73 | Entangle 3 mana  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Mage 68 [4] ✕ [5] Slot 2 Apothecary 65 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds 15 [10] Last run [11] Adventurer 81POINTS always [12] Warrior 66 [13] Pyromancer 61 [14] Mage 68POINTS slot 1 [15] Priest 73 [16] Druid 57* [17] Rogue 59 [18] Paladin 69 [19] Necromancer 65 [20] Esotericist 64 [21] Ranger 50 [22] Apothecary 65POINTS slot 2 [23] Put Druid in slot 3
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Put Druid in slot 3; press Ability bar; look; more"
```

```text
Call 21 of 65, run 1 of 25, about 0.5 hours played
...· no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can still shoot. | Call Wolf 6 mana · 20 turn cooldown | A wolf comes to fight beside you for 12 turns, or until it dies. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Thornskin 5 mana · 12 turn cooldown | For 6 turns, anything that hits you up close takes 3 damage, plus your spell power. | Thorns 3 | Overgrowth 6 mana · 15 turn cooldown | Brush grows over the open ground around you, 5x5, for 10 turns. Nobody can see through it, archers included, but anyone can walk through. You heal 2 Health for each turn you're standing in it. Your spell power adds to the total, spread over those turns. | STILL TO COME | Grove Guardian from a quest
Training hall | Character level 81 | 15 talent points to spend | 64397 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Mage 68 | ✕ | Slot 2 | Apothecary 65 | ✕ | Slot 3 | Druid 57 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Ability bar · 5 / 5 | 1 | Salve | 4 mp | ✕ | 2 | Field Brew | 6 mp | ✕ | 3 | Catch Breath | 0 mp | ✕ | 4 | Acid Flask | 6 mp | ✕ | 5 | Arcane Blast | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 3 Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | 5 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Apothecary | 1 Salve 4 mp | 2 Field Brew 6 mp | 4 Acid Flask 6 mp | + Panacea 8 mp | Druid | + Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Salve Apothecary | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Acid Flask Apothecary | ↑ | ↓ | On | Field Brew Apothecary | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Mage 68 [4] ✕ [5] Slot 2 Apothecary 65 [6] ✕ [7] Slot 3 Druid 57 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 15 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 3 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Magic Missile 3 mp [23] 5 Arcane Blast 7 mp [24] + Blink 4 mp [25] + Mana Shield 3 mp [26] + Starfall 14 mp [27] 1 Salve 4 mp [28] 2 Field Brew 6 mp [29] 4 Acid Flask 6 mp [30] + Panacea 8 mp [31] + Entangle 3 mp [32] + Call Wolf 6 mp [33] + Thornskin 5 mp [34] + Overgrowth 6 mp [35] Sort it for me [36] ↓ (Salve) [37] On (Salve)* [38] ↑ (Catch Breath) [39] ↓ (Catch Breath) [40] On (Catch Breath)* [41] ↑ (Arcane Blast) [42] ↓ (Arcane Blast) [43] On (Arcane Blast)* [44] ↑ (Acid Flask) [45] ↓ (Acid Flask) [46] On (Acid Flask)* [47] ↑ (Field Brew) [48] On (Field Brew)*
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press 2 Field Brew 6 mp; press 4 Acid Flask 6 mp; press + Call Wolf 6 mp; press + Overgrowth 6 mp; press Sort it for me; press Talents and builds; press Druid POINTS; look; more"
```

```text
Call 22 of 65, run 1 of 25, about 0.5 hours played
That was all of it.
Training hall | Character level 81 | 15 talent points to spend | 64397 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Mage 68 | ✕ | Slot 2 | Apothecary 65 | ✕ | Slot 3 | Druid 57 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Apothecary POINTS | Druid POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 9 mo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Mage 68 [4] ✕ [5] Slot 2 Apothecary 65 [6] ✕ [7] Slot 3 Druid 57 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Apothecary POINTS [17] Druid POINTS* [18] + (Barkhide) [19] + (Wild Heart)
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Wild Heart); press + (Wild Heart); press + (Wild Heart); press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); press Apothecary POINTS; look; more"
```

```text
Call 23 of 65, run 1 of 25, about 0.5 hours played
...re points above | Thicket | 0 / 3 | Overgrowth lasts 3 turns longer per rank. | + | − | Rootwise | 0 / 3 | Rooted enemies take 5% more damage from you per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Call Wolf comes back 3 turns sooner per rank. | + | − | Alpha | Milestone | Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Druid level 75 | Creeping Roots | 0 / 3 | Entangle's roots hold 1 turn longer per rank. | + | − | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Hidden Paths | Milestone | While you stand in Overgrowth, enemies that can't see you lose track of you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 81 | 6 talent points to spend | 64397 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Mage 68 | ✕ | Slot 2 | Apothecary 65 | ✕ | Slot 3 | Druid 57 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Apothecary POINTS | Druid POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Spend 9 more points a ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Mage 68 [4] ✕ [5] Slot 2 Apothecary 65 [6] ✕ [7] Slot 3 Druid 57 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Apothecary POINTS* [17] Druid POINTS [18] + (Herbalism) [19] + (Hardy)
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Herbalism); press + (Herbalism); press + (Herbalism); press + (Slow Release); press + (Slow Release); press + (Slow Release); key Escape; say Overgrowth now says 2 Health a turn plus spell power, a clear number. Druid Mage Apothecary: Salve, Overgrowth and wolf on the bar this time.; enter delve 81; idle"
```

```text
Call 24 of 65, run 2 of 25, about 0.9 hours played
Noted.
You fell on floor 168 of the Delve (An Ash Cultist got you), so the run is over: 1477 kills in all.
You fell | Back to town | An Ash Cultist got you | From floor 81 down to floor 168, which is level 84 | Your deepest is floor 185. | Kept 43,542 experience and 327 of 655 gold | Kept your best find: Hollow Short Sword | Lost everything else you found since the last landing | Already up in the bucket: 5,819 gold and 58 items | 17 bosses beaten, and the Health you had left after the last six: The Heartrot on 140, 95% · The Heartrot on 145, 79% · The Forgemaster on 150, 66% · The Bandit Captain on 155, 63% · The Bandit Captain on 160, 48% · The Hollow Abbot on 165, 51% | The stray following you bolted when you fell. | Town business: The tavern lamps. The clerk has it at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 59 worth least for 1,642 gold. | Abbot's Censer | Bright Staff | Harrow Staff | Nameless Maul | Border Mace | Proud Staff | Gallows Maul | Proud Short Sword | Widow's Ring | Raven Short Sword | Old Greataxe | and 47 more | What did the work | Damage Your weapon 43%, Hedgehog Hauberk 28%, Cinderlash 14%, Arcane Blast 9%, Wolf 5% | Healing Salve 49%, Potions 24%, Overgrowth 16%, Stairs 11% | Mana Catch Breath 47%, Stairs 27%, Potions 20%, Arcane Feedback 6% | Hits taken by you 83%, Wolf 17% | Hurt most by Crossbowman 20%, Bandit A ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Back to town; say Druid Mage Apothecary fell at 168 to an Ash Cultist (last time 173, same ballpark). Now it heals: Salve 49, Overgrowth 16. Boss Health slid 95 down to 48-51, I noticed! My weapon and the Hauberk still did 71 percent; Mage barely blasted.; go Training hall; press Classes; press 4; press 6; press Warrior 66; look"
```

```text
Call 25 of 65, run 2 of 25, about 0.9 hours played
Noted.
Training hall | Character level 81 | 21 talent points to spend | 72185 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Apothecary 67 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 21 | Last run | Classes | Adventurer 81POINTS3 FOR YOUR BAR | always | Warrior 66 | Pyromancer 61 | Mage 69 | Priest 73 | Druid 60 | Rogue 59 | Paladin 69 | Necromancer 65 | Esotericist 64 | Ranger 50 | Apothecary 67POINTS3 FOR YOUR BAR | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Warrior in slot 2 | Warrior 66 | 9,346 of 12,259 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +5 Health · next point at level 80 | +1 armor · next point at level 73 | +2 weapon damage · next point at level 73 | Iron Strike 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | War Cry 4 mana · 10 turn cooldown | Every enemy you can see wi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Apothecary 67 [4] ✕ [5] Classes* [6] Ability bar 3 [7] Talents and builds 21 [8] Last run [9] Adventurer 81POINTS3 FOR YOUR BAR always [10] Warrior 66* [11] Pyromancer 61 [12] Mage 69 [13] Priest 73 [14] Druid 60 [15] Rogue 59 [16] Paladin 69 [17] Necromancer 65 [18] Esotericist 64 [19] Ranger 50 [20] Apothecary 67POINTS3 FOR YOUR BAR slot 1 [21] Put Warrior in slot 2
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Put Warrior in slot 2; press Pyromancer 61; press Put Pyromancer in slot 3; press Ability bar; look; more"
```

```text
Call 26 of 65, run 2 of 25, about 0.9 hours played
...thin 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | STILL TO COME | Bloodlust from a quest
Training hall | Character level 81 | 21 talent points to spend | 72185 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Apothecary 67 | ✕ | Slot 2 | Warrior 66 | ✕ | Slot 3 | Pyromancer 61 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Ability bar · 5 / 5 | 1 | Salve | 4 mp | ✕ | 2 | Charge | 5 mp | ✕ | 3 | Catch Breath | 0 mp | ✕ | 4 | Iron Strike | 4 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 3 Catch Breath 0 mp | + Power Strike 3 mp | Apothecary | 1 Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Warrior | 4 Iron Strike 4 mp | 5 War Cry 4 mp | 2 Charge 5 mp | + Cleave 5 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Salve Apothecary | ↑ | ↓ | On | War Cry Warrior | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Iron Strike Warrior | ↑ | ↓ | On | Charge Warrior | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Apothecary 67 [4] ✕ [5] Slot 2 Warrior 66 [6] ✕ [7] Slot 3 Pyromancer 61 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 21 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 3 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Salve 4 mp [23] + Field Brew 6 mp [24] + Acid Flask 6 mp [25] + Panacea 8 mp [26] 4 Iron Strike 4 mp [27] 5 War Cry 4 mp [28] 2 Charge 5 mp [29] + Cleave 5 mp [30] + Firebolt 3 mp [31] + Fireball 8 mp [32] + Wildfire 6 mp [33] + Flashfire 8 mp [34] Sort it for me [35] ↓ (Salve) [36] On (Salve)* [37] ↑ (War Cry) [38] ↓ (War Cry) [39] On (War Cry)* [40] ↑ (Catch Breath) [41] ↓ (Catch Breath) [42] On (Catch Breath)* [43] ↑ (Iron Strike) [44] ↓ (Iron Strike) [45] On (Iron Strike)* [46] ↑ (Charge) [47] On (Charge)*
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press 2 Charge 5 mp; press 5 War Cry 4 mp; press + Fireball 8 mp; press + Wildfire 6 mp; press Sort it for me; press Talents and builds; press Pyromancer POINTS; look; more"
```

```text
Call 27 of 65, run 2 of 25, about 0.9 hours played
That was all of it.
Training hall | Character level 81 | 21 talent points to spend | 72185 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Apothecary 67 | ✕ | Slot 2 | Warrior 66 | ✕ | Slot 3 | Pyromancer 61 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Talents · 21 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Warrior POINTS | Pyromancer POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Apothecary 67 [4] ✕ [5] Slot 2 Warrior 66 [6] ✕ [7] Slot 3 Pyromancer 61 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 21* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Apothecary POINTS [16] Warrior POINTS [17] Pyromancer POINTS* [18] + (Kindling) [19] + (Hot Hands)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Kindling); press + (Kindling); press + (Kindling); press + (Pyre); press + (Pyre); press + (Pyre); press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press + (Heat Shield); press + (Heat Shield); press + (Heat Shield); press + (Searing); press + (Searing); press + (Searing); press Warrior POINTS"
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Heavy Blows); press + (Heavy Blows); press + (Heavy Blows); key Escape; enter delve 81; idle"
```

```text
Call 28 of 65, run 2 of 25, about 0.9 hours played
Training hall | Character level 81 | 6 talent points to spend | 72185 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Apothecary 67 | ✕ | Slot 2 | Warrior 66 | ✕ | Slot 3 | Pyromancer 61 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Warrior POINTS | Pyromancer POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Apothecary 67 [4] ✕ [5] Slot 2 Warrior 66 [6] ✕ [7] Slot 3 Pyromancer 61 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Apothecary POINTS [16] Warrior POINTS* [17] Pyromancer POINTS [18] + (Heavy Blows) [19] + (Thick Skin)
```

```text
Call 29 of 65, run 3 of 25, about 1.5 hours played
You fell on floor 192 of the Delve (A Slag Golem got you), so the run is over: 1801 kills in all.
You fell | Back to town | A Slag Golem got you | From floor 81 down to floor 192, which is level 96 | That's the deepest you've been. It was floor 185. | Kept 64,453 experience and 75 of 150 gold | Lost everything else you found since the last landing | Waiting for you past floor 190: Hollow Ring | Already up in the bucket: 8,209 gold and 86 items | 22 bosses beaten, and the Health you had left after the last six: The Goblin Chief on 165, 95% · The Forgemaster on 170, 64% · The Bandit Captain on 175, 88% · The Goblin Chief on 180, 91% · The Goblin Chief on 185, 85% · The Heartrot on 190, 90% | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 86 worth least for 2,475 gold. | Gravedigger's Gloves | Ossuary Coat | Abbot's Censer | Seven-League Shoes | Hunter's Short Sword | Hollow Ring | Quiet Mace | Old Mace | Wayward Leather Cap | Nameless Buckler | Proud Staff | and 75 more | What did the work | Damage Hedgehog Hauberk 30%, Your weapon 21%, Iron Strike 18%, Fireball 13%, Cinderlash 9% | Healing Salve 82%, Potions 18% | Mana Getting hit 38%, Catch Breath 25%, Kills 16%, Stairs 8%, Fire Eater 7% | Hits taken by Guard 51%, you 49% | Hurt most by Crossbowman 1 ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Back to town; say Warrior Pyromancer Apothecary got to floor 192, a new deepest. A Slag Golem got me on the way, not a boss. Hauberk 30, weapon 21, Iron Strike 18.; go Training hall; press Classes; press 6; press 6; press Priest 73; press Put Priest in slot 2; press Esotericist 64; press Put Esotericist in slot 3; press Ability bar; look; more"
```

```text
Call 30 of 65, run 3 of 25, about 1.5 hours played
Noted.
...4%, Bandit Archer 12%, Kobold Slinger 8%
Training hall | Character level 82 | 21 talent points to spend | 82944 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Apothecary 68 | ✕ | Slot 2 | Priest 73 | ✕ | Slot 3 | Esotericist 64 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Ability bar · 5 / 5 | 1 | Salve | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Catch Breath | 0 mp | ✕ | 4 | Mend | 5 mp | ✕ | 5 | Blessing | 5 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 3 Catch Breath 0 mp | + Power Strike 3 mp | Apothecary | 1 Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Priest | 4 Mend 5 mp | 5 Blessing 5 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Esotericist | + Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | ↑ | ↓ | On | Guardian Spirit Priest | ↑ | ↓ | On | Salve Apothecary | ↑ | ↓ | On | Blessing Priest | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Apothecary 68 [4] ✕ [5] Slot 2 Priest 73 [6] ✕ [7] Slot 3 Esotericist 64 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 21 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 3 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Salve 4 mp [23] + Field Brew 6 mp [24] + Acid Flask 6 mp [25] + Panacea 8 mp [26] 4 Mend 5 mp [27] 5 Blessing 5 mp [28] 2 Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] + Recollection 2 mp [32] + Reprise 4 mp [33] + Litany 6 mp [34] + Forgotten Rite 10 mp (greyed: Sort it for me) [35] ↓ (Mend) [36] On (Mend)* [37] ↑ (Guardian Spirit) [38] ↓ (Guardian Spirit) [39] On (Guardian Spirit)* [40] ↑ (Salve) [41] ↓ (Salve) [42] On (Salve)* [43] ↑ (Blessing) [44] ↓ (Blessing) [45] On (Blessing)* [46] ↑ (Catch Breath) [47] On (Catch Breath)*
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Classes; press Esotericist 64; look; more; press Priest 73; more"
```

```text
Call 31 of 65, run 3 of 25, about 1.5 hours played
That was all of it.
That was all of it.
Training hall | Character level 82 | 21 talent points to spend | 82944 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Apothecary 68 | ✕ | Slot 2 | Priest 73 | ✕ | Slot 3 | Esotericist 64 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Classes | Adventurer 82POINTS | always | Warrior 68 | Pyromancer 63 | Mage 69 | Priest 73POINTS | slot 2 | Druid 60 | Rogue 59 | Paladin 69 | Necromancer 65 | Esotericist 64POINTS | slot 3 | Ranger 50 | Apothecary 68POINTS | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Priest out | Priest 73 | 9,911 of 23,890 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | +2 mana · next point at level 76 | +1 spell power | Mend ON YOUR BAR 5 mana · no cooldown | Heal 8 Health, plus your spell power. | Heals 43 (8 base, +19 spell power, +60% healing) | Blessing ON YOUR BAR 5 mana · 8 turn cooldown | Gain 8 Guard, plus your spell power. Guard takes hits before your Health does. | Guard 27 (8 base, +19 spell power) ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Apothecary 68 [4] ✕ [5] Slot 2 Priest 73 [6] ✕ [7] Slot 3 Esotericist 64 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 21 [12] Last run [13] Adventurer 82POINTS always [14] Warrior 68 [15] Pyromancer 63 [16] Mage 69 [17] Priest 73POINTS slot 2* [18] Druid 60 [19] Rogue 59 [20] Paladin 69 [21] Necromancer 65 [22] Esotericist 64POINTS slot 3 [23] Ranger 50 [24] Apothecary 68POINTS slot 1 [25] Take Priest out
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press 22; more; more"
```

```text
Call 32 of 65, run 3 of 25, about 1.5 hours played
... | Guardian Spirit ON YOUR BAR 7 mana · 25 turn cooldown | For 10 turns, a hit that would kill you heals you to half your Health instead. | Radiance 8 mana · 6 turn cooldown | Heal 6 Health, plus 3 for each enemy within 2 tiles. They're dazed for 1 turn. | Heals 40 (6 base, +19 spell power, +60% healing) | Consecrate 8 mana · 10 turn cooldown | Bless the 3x3 patch of ground around you for 5 turns. Any enemy standing on it takes 3 holy damage a turn, plus your spell power.
That was all of it.
Training hall | Character level 82 | 21 talent points to spend | 82944 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Apothecary 68 | ✕ | Slot 2 | Priest 73 | ✕ | Slot 3 | Esotericist 64 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Classes | Adventurer 82POINTS | always | Warrior 68 | Pyromancer 63 | Mage 69 | Priest 73POINTS | slot 2 | Druid 60 | Rogue 59 | Paladin 69 | Necromancer 65 | Esotericist 64POINTS | slot 3 | Ranger 50 | Apothecary 68POINTS | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Esotericist out | Esotericist 64 | 3,466 of 10,131 XP | Makes mana out of variety. Every ability you haven't used lately pays you back, so it wants a full bar and a different button every turn. | Passive: Fresh Mind gives you 2 mana for using an ability that isn't one of the last 2 you used. Abilities that cost nothing don't count. | Stat growth | +1 spell power · next point at level 73 | +2 mana · next point at level 91 | Recollection Spell 2 mana · no cooldown | Hit an enemy up to 6 tiles away. It does 1 more damage for every turn since you last used it, up to 8 more. | Damage 23–25 (2–4 base, +19 spell power, +10% spell damage) | Reprise 4 mana · 8 turn ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Apothecary 68 [4] ✕ [5] Slot 2 Priest 73 [6] ✕ [7] Slot 3 Esotericist 64 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 21 [12] Last run [13] Adventurer 82POINTS always [14] Warrior 68 [15] Pyromancer 63 [16] Mage 69 [17] Priest 73POINTS slot 2 [18] Druid 60 [19] Rogue 59 [20] Paladin 69 [21] Necromancer 65 [22] Esotericist 64POINTS slot 3* [23] Ranger 50 [24] Apothecary 68POINTS slot 1 [25] Take Esotericist out
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Ability bar; press 2 Guardian Spirit 7 mp; press 5 Blessing 5 mp; press 3 Catch Breath 0 mp; press + Recollection 2 mp; press + Acid Flask 6 mp; press + Consecrate 8 mp; press Sort it for me; press Talents and builds; press Priest POINTS; press + (Greater Mend); press + (Greater Mend); press + (Greater Mend); press + (Devotion); press + (Devotion); press + (Devotion)"
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Renewal); press + (Renewal); press + (Renewal); press Esotericist POINTS; look; more"
```

```text
Call 33 of 65, run 3 of 25, about 1.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 82 | 21 talent points to spend | 82944 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Apothecary 68 | ✕ | Slot 2 | Priest 73 | ✕ | Slot 3 | Esotericist 64 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Ability bar · 5 / 5 | 1 | Salve | 4 mp | ✕ | 2 | Acid Flask | 6 mp | ✕ | 3 | Consecrate | 8 mp | ✕ | 4 | Mend | 5 mp | ✕ | 5 | Recollection | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Apothecary | 1 Salve 4 mp | + Field Brew 6 mp | 2 Acid Flask 6 mp | + Panacea 8 mp | Priest | 4 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | 3 Consecrate 8 mp | Esotericist | 5 Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | ↑ | ↓ | On | Salve Apothecary | ↑ | ↓ | On | Consecrate Priest | ↑ | ↓ | On | Acid Flask Apothecary | ↑ | ↓ | On | Recollection Esotericist | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Apothecary 68 [4] ✕ [5] Slot 2 Priest 73 [6] ✕ [7] Slot 3 Esotericist 64 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 21 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Salve 4 mp [23] + Field Brew 6 mp [24] 2 Acid Flask 6 mp [25] + Panacea 8 mp [26] 4 Mend 5 mp [27] + Blessing 5 mp [28] + Guardian Spirit 7 mp [29] + Radiance 8 mp [30] 3 Consecrate 8 mp [31] 5 Recollection 2 mp [32] + Reprise 4 mp [33] + Litany 6 mp [34] + Forgotten Rite 10 mp (greyed: Sort it for me) [35] ↓ (Mend) [36] On (Mend)* [37] ↑ (Salve) [38] ↓ (Salve) [39] On (Salve)* [40] ↑ (Consecrate) [41] ↓ (Consecrate) [42] On (Consecrate)* [43] ↑ (Acid Flask) [44] ↓ (Acid Flask) [45] On (Acid Flask)* [46] ↑ (Recollection) [47] On (Recollection)*
```

```text
Call 34 of 65, run 3 of 25, about 1.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Apothecary 68 [4] ✕ [5] Slot 2 Priest 73 [6] ✕ [7] Slot 3 Esotericist 64 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 21 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Salve 4 mp [23] + Field Brew 6 mp [24] 2 Acid Flask 6 mp [25] + Panacea 8 mp [26] 4 Mend 5 mp [27] + Blessing 5 mp [28] + Guardian Spirit 7 mp [29] + Radiance 8 mp [30] 3 Consecrate 8 mp [31] 5 Recollection 2 mp [32] + Reprise 4 mp [33] + Litany 6 mp [34] + Forgotten Rite 10 mp (greyed: Sort it for me) [35] ↓ (Mend) [36] On (Mend)* [37] ↑ (Salve) [38] ↓ (Salve) [39] On (Salve)* [40] ↑ (Consecrate) [41] ↓ (Consecrate) [42] On (Consecrate)* [43] ↑ (Acid Flask) [44] ↓ (Acid Flask) [45] On (Acid Flask)* [46] ↑ (Recollection) [47] On (Recollection)*
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press 11; press Priest POINTS; press + (Greater Mend); press + (Greater Mend); press + (Greater Mend); press + (Devotion); press + (Devotion); press + (Devotion); press + (Renewal); press + (Renewal); press + (Renewal); press Esotericist POINTS; look; more"
```

```text
Call 35 of 65, run 3 of 25, about 1.5 hours played
That was all of it.
Training hall | Character level 82 | 12 talent points to spend | 82944 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Apothecary 68 | ✕ | Slot 2 | Priest 73 | ✕ | Slot 3 | Esotericist 64 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Priest POINTS | Esotericist POINTS | Esotericist tree · 0 points | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise covers your next two ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Apothecary 68 [4] ✕ [5] Slot 2 Priest 73 [6] ✕ [7] Slot 3 Esotericist 64 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Apothecary POINTS [16] Priest POINTS [17] Esotericist POINTS* [18] + (Studious) [19] + (Obscure Lore)
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Studious); press + (Studious); press + (Studious); press + (Obscure Lore); press + (Obscure Lore); press + (Obscure Lore); press + (Insight); press + (Insight); press + (Insight); press + (Long Recall); press + (Long Recall); press + (Long Recall); key Escape; enter delve 81; idle"
```

```text
Call 36 of 65, run 4 of 25, about 2.0 hours played
You fell on floor 195 of the Delve (An Ash Cultist got you), so the run is over: 1826 kills in all.
You fell | Back to town | An Ash Cultist got you | From floor 81 down to floor 195, which is level 98 | That's the deepest you've been. It was floor 192. | Kept 82,597 experience and 201 of 403 gold | Kept your best find: Hunter's Hand Axe | Lost everything else you found since the last landing | Already up in the bucket: 8,155 gold and 80 items | 22 bosses beaten, and the Health you had left after the last six: The Goblin Chief on 165, 100% · The Bandit Captain on 170, 100% · The Hollow Abbot on 175, 100% · The Fence on 180, 80% · The Hollow Abbot on 185, 100% · The Bandit Captain on 190, 100% | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 81 worth least for 2,361 gold. | Featherstep Boots | Hedge Knight's Buckler | Dusk Tome | Wayward Jerkin | Restless Gloves | Nameless Maul | Harrow Ring | Patient Leather Cap | Patient Hand Axe | Moonlit Greataxe | Moonlit Chain Shirt | and 69 more | What did the work | Damage Recollection 32%, Acid Flask 30%, Hedgehog Hauberk 10%, Burning 8%, Cinderlash 7% | Healing Mend 45%, Lifebond 21%, Potions 13%, Salve 11%, Kills 7% | Mana Not repeating yourself 90%, Stairs 8%, Potions 2% | Hits taken by you 100% | Hurt most ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Back to town; say Priest Esotericist Apothecary: floor 195, a new deepest, bosses mostly left me at 100 percent. Recollection 32, Acid Flask 30. And a Hedge Knights Buckler dropped!; wear Hedge Knight's Buckler; wear Briar Hook; items"
```

```text
Call 37 of 65, run 4 of 25, about 2.0 hours played
Noted.
You equip Hedge Knight's Buckler (level 46) instead of Brother Tam's Hymnal.
You equip Briar Hook (level 75) instead of Cinderlash.
ON YOU: [ring] Gambler's Knucklebone (unique, level 53, ring): When you dodge, your next hit is a critical one, +21% gold found, +5% crit chance, +4% dodge, It's a die with no numbers. It still comes up lucky. | [weapon] Briar Hook (unique, level 75, weapon): 9–25 damage, 20% chance a weapon hit Roots the enemy for 2 turns, Your hits do 20% more damage to Rooted enemies, +3 weapon damage, +14 Health, Thorns grow back along the haft every spring, whatever you do. | [chest] Hedgehog Hauberk (unique, level 81, chest): Anything that hits you up close takes 23 damage, +12 armor, +23 Health, Mail with spikes riveted on every ring. Hugs are out of the question. | [helmet] Ram's Brow (unique, level 52, helmet): Your weapon hits do extra damage, 30% of your armor, +5 armor, +16 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] The Fence's Gloves (unique, level 75, gloves): Your hits do 20% more damage to enemies under 30% Health, +33% gold found, +8% crit chance, +4% dodge, They're fingerless for counting, and a little sticky for everything else. | [amulet] Abbot's Censer (unique, level 82, amulet): +8 spell power, Healing is 15% stronger, +9 mana, +7 Health, It's still smoking, faintly. Better not to ask what's burning in there. | [boots] Lucky Boots (rare, level 67, boots): +2% dodge, +4% crit chance, +17 Health, +4 armor | [ring2] Kindling Band (unique, level 48, ring): Your critical hits set enemies Burning for 6 damage a turn, Your hits do 15% more damage to Burning enemies, +5% crit chance, +9 Health, It's warm to the touch, and warmer the closer you get to something on fire. | [offhand] Hedge Knight's Buckler (unique, level 46, offhand): 10% chance a weapon hit stuns the enemy for a turn, +6 armor, +10 Health, +3% dodge, There's a dent in it shaped exactly like a goblin.
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Ossuary Coat (unique, level 92, chest): Gain 18 Guard each time you kill something, +14 armor, +26 Health, Every plate is a shoulder blade. Every one of them belonged to someone stubborn. {if equipped: +3 Health, +2 armor} | ▲ Executioner's Signet (unique, level 81, ring): Your hits do 35% more damage to enemies under 30% Health, Crits do 25% more damage, +5% crit chance, +13 Health, A plain black seal. It's only ever pressed into one kind of wax. {if equipped: +4 Health} | ▲ Brother Tam's Hymnal (unique, level 77, offhand): Healing is 25% stronger, +8 spell power, +14 Health, +6 mana, +10% spell damage, Every hymn in it is about soup. Brother Tam had priorities. {if equipped: +4 Health, -6 armor, +6 mana, +8 spell power} | Dusk Tome (rare, level 93, offhand): +10% spell damage, +4 spell power, +7 mana, +6 armor {if equipped: -10 Health, +7 mana, +4 spell power} | Hand Axe of Precision (magic, level 93, weapon): 11–29 damage, +4% crit chance {if equipped: -14 Health} | Hunter's Hand Axe (rare, level 93, weapon): 11–29 damage, +3 weapon damage, +22 Health {if equipped: +3 damage, +8 Health} | Mace of the Mind (magic, level 92, weapon): 18–22 damage, +7 mana {if equipped: -14 Health, +7 mana} | Staff of Precision (magic, level 92, weapon): 3–5 damage, two-handed, +20% spell damage, +7 spell power, +2 mana each time you kill something, +4% crit chance {if equipped: -16 damage, -24 Health, -6 armor, +7 spell power} | Amulet of Embers (magic, level 92, amulet): +5 spell power {if equipped: -7 Health, -9 mana, -3 spell power} | Gloves of the Fox (magic, level 92, gloves): +2% crit chance, +4% dodge | Chain Shirt of the Fox (magic, level 92, chest): +7 armor, +4% dodge {if equipped: -23 Health, -5 armor} | Gravedigger's Gloves (unique, level 92, gloves): 30% chance a weapon hit carries on into another enemy next to you, for half, +4 weapon damage, +18 Health, +2% crit chance, They're worn through at the knuckles. He dug a lot, and he argued more. {if equipped: +4 damage, +18 Health} | Ring of the Scholar (magic, level 92, ring): +10% XP earned {if equipped: -9 Health} | Amulet of Vigor (magic, level 92, amulet): +22 Health {if equipped: +15 Health, -9 mana, -8 spell power} | The Captain's Tricorn (unique, level 91, helmet): When you dodge, your next hit is a critical one, +7% dodge, +20% gold found, +22 Health, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. {if equipped: +6 Health, -5 armor} | Quiet Boots (rare, level 91, boots): +2% dodge, +7 mana, +22 Health {if equipped: +5 Health, -4 armor, +7 mana} | Sturdy Boots (magic, level 90, boots): +2% dodge, +5 armor {if equipped: -17 Health, +1 armor} | Leather Cap of the Fox (magic, level 88, helmet): +11 Health, +4% dodge {if equipped: -5 Health, -5 armor} (and 482 more, lower level)
Millbrook | Biscuit | 93661 gold | Character level 83 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband, 26 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "wear Ossuary Coat; wear Gravedigger's Gloves 92; wear Executioner's Signet; go Training hall; press Classes; press 4; press 6; press 8; press Warrior 68; press Put Warrior in slot 1; press Paladin 69; press Put Paladin in slot 2; press Rogue 59; press Put Rogue in slot 3; press Ability bar; look"
```

```text
Call 38 of 65, run 4 of 25, about 2.0 hours played
You equip Ossuary Coat (level 92) instead of Hedgehog Hauberk.
You equip Gravedigger's Gloves (level 92) instead of The Fence's Gloves.
You equip Executioner's Signet (level 81) instead of Kindling Band. You have another Executioner's Signet at level 51: say the level to pick that one.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 83 | 18 talent points to spend | 93661 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Priest 74 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 18 | Last run | Your last run | The Delve, floor 195. You fell. | Damage 70,587 | Recollection | 22,518 · 32% | Acid Flask | 21,106 · 30% | Hedgehog Hauberk | 7,355 · 10% | Burning | 5,512 · 8% | Cinderlash | 5,272 · 7% | Consecrate | 4,749 · 7% | Your weapon | 4,075 · 6% | Healing 11,866 | Mend | 5,334 · 45% | Lifebond | 2,533 · 21% | Potions | 1,513 · 13% | Salve | 1,358 · 11% | Kills | 774 · 7% | Stairs | 354 · 3% | Mana 9,968 | Not repeating yourself | 8,961 · 90% | Stairs | 760 · 8% | Potions | 247 · 2% | Hits taken by 12,025 | You | 12,025 · 100% | Hurt most by 12,025 | Ash Cultist | 3,683 · 31% | Crossbowman | 1,622 · 13% | Fence | 752 · 6% | Hollow Abbot | 727 · 6% | Bandit Captain | 598 · 5% | Fire Beetle | 578 · 5% | Slag Golem | 461 · 4% | Goblin | 432 · 4% | Rat | 347 · 3% | Antlered Stag | 344 · 3% | Bramble Crawler | 310 · 3% | Sap Sprite | 302 · 3% | Forgemaster | 251 · 2% | Kobold Slinger | 251 · 2% | Bat | 228 · 2% | Skeleton | 224 · 2% | Bandit Thug | 176 · 1% | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Priest 74 [4] ✕ [5] Classes [6] Ability bar 3 [7] Talents and builds 18 [8] Last run*
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press 4; press Classes; press Warrior 68; press Put Warrior in slot 1; press Paladin 69; press Put Paladin in slot 2; press Rogue 59; press Put Rogue in slot 3; press Ability bar; look; more"
```

```text
Call 39 of 65, run 4 of 25, about 2.0 hours played
... Kobold Digger | 169 · 1% | Cutpurse | 135 · 1% | Ghoul | 125 · 1% | Bandit Archer | 118 · 1% | Bog Leech | 89 · 1%
Training hall | Character level 83 | 27 talent points to spend | 93661 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Warrior 68 | ✕ | Slot 2 | Paladin 69 | ✕ | Slot 3 | Rogue 59 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | War Cry | 4 mp | ✕ | 3 | Charge | 5 mp | ✕ | 4 | Cleave | 5 mp | ✕ | 5 | Holy Strike | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Iron Strike 4 mp | 2 War Cry 4 mp | 3 Charge 5 mp | 4 Cleave 5 mp | Paladin | 5 Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | War Cry Warrior | ↑ | ↓ | On | Iron Strike Warrior | ↑ | ↓ | On | Charge Warrior | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On | Cleave Warrior | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Warrior 68 [4] ✕ [5] Slot 2 Paladin 69 [6] ✕ [7] Slot 3 Rogue 59 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 27 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Iron Strike 4 mp [23] 2 War Cry 4 mp [24] 3 Charge 5 mp [25] 4 Cleave 5 mp [26] 5 Holy Strike 3 mp [27] + Lay on Hands 6 mp [28] + Shield Slam 4 mp [29] + Holy Wrath 7 mp [30] + Backstab 2 mp [31] + Shadowstep 3 mp [32] + Mark for Death 3 mp [33] + Killing Spree 6 mp [34] Sort it for me [35] ↓ (War Cry) [36] On (War Cry)* [37] ↑ (Iron Strike) [38] ↓ (Iron Strike) [39] On (Iron Strike)* [40] ↑ (Charge) [41] ↓ (Charge) [42] On (Charge)* [43] ↑ (Holy Strike) [44] ↓ (Holy Strike) [45] On (Holy Strike)* [46] ↑ (Cleave) [47] On (Cleave)*
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press 2 War Cry 4 mp; press 3 Charge 5 mp; press + Lay on Hands 6 mp; press + Catch Breath 0 mp; press Sort it for me; press Talents and builds; press Paladin POINTS; look"
```

```text
Call 40 of 65, run 4 of 25, about 2.0 hours played
Training hall | Character level 83 | 27 talent points to spend | 93661 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Warrior 68 | ✕ | Slot 2 | Paladin 69 | ✕ | Slot 3 | Rogue 59 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Rogue POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retributio ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Warrior 68 [4] ✕ [5] Slot 2 Paladin 69 [6] ✕ [7] Slot 3 Rogue 59 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS [15] Paladin POINTS* [16] Rogue POINTS [17] + (Fortitude) [18] + (Righteous)
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press + (Devotion); press + (Devotion); press + (Devotion); press Warrior POINTS"
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Heavy Blows); press + (Heavy Blows); press + (Heavy Blows); press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); press Rogue POINTS; look"
```

```text
Call 41 of 65, run 4 of 25, about 2.0 hours played
Training hall | Character level 83 | 12 talent points to spend | 93661 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Warrior 68 | ✕ | Slot 2 | Paladin 69 | ✕ | Slot 3 | Rogue 59 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Rogue POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Warrior 68 [4] ✕ [5] Slot 2 Paladin 69 [6] ✕ [7] Slot 3 Rogue 59 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS* [16] Paladin POINTS [17] Rogue POINTS [18] + (Heavy Blows) [19] + (Thick Skin)
```

```text
Call 42 of 65, run 4 of 25, about 2.0 hours played
Training hall | Character level 83 | 3 talent points to spend | 93661 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Warrior 68 | ✕ | Slot 2 | Paladin 69 | ✕ | Slot 3 | Rogue 59 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Rogue POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Warrior 68 [4] ✕ [5] Slot 2 Paladin 69 [6] ✕ [7] Slot 3 Rogue 59 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Paladin POINTS [17] Rogue POINTS* [18] + (Sharp Edges) [19] + (Ruthless)
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); key Escape; say Trying a new three: Warrior, Paladin, Rogue with Ossuary Coat, Gravediggers Gloves, Hedge Knights Buckler and Briar Hook.; enter delve 81; idle"
```

```text
Call 43 of 65, run 5 of 25, about 2.6 hours played
Noted.
You fell on floor 201 of the Delve (A Crossbowman got you), so the run is over: 1926 kills in all.
You fell | Back to town | A Crossbowman got you | From floor 81 down to floor 201, which is level 101 | That's the deepest you've been. It was floor 195. | Kept 119,860 experience and 26 of 53 gold | Lost everything else you found since the last landing | Waiting for you past floor 200: Leech Ring | Already up in the bucket: 7,425 gold and 89 items | 24 bosses beaten, and the Health you had left after the last six: The Fence on 175, 100% · The Fence on 180, 100% · The Hollow Abbot on 185, 100% · The Bandit Captain on 190, 100% · The Forgemaster on 195, 100% · The Hollow Abbot on 200, 100% | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 89 worth least for 2,673 gold. | Leech Ring | Porcupine Targe | Gravel Choir | Harvest Leather Cap | Ashen Buckler | Restless Greataxe | Hollow Bow | Old Staff | Dusk Bow | Stubborn Ring | Iron Bow | and 78 more | What did the work | Damage Iron Strike 48%, Holy Strike 21%, Retribution 16%, Cleave 15% | Healing Holy Strike 81%, Lay on Hands 8%, Stairs 8%, Potions 3% | Mana Kills 52%, Critical hits 33%, Getting hit 12%, Catch Breath 2%, Lay on Hands 1% | Hits taken by Guard 87%, you 13% | Hurt most by Crossbowman 50%, Skel ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Back to town; say Warrior Paladin Rogue fell on floor 201, deepest yet, to a Crossbowman. Every boss left me at 100 percent. Guard soaked 87 percent.; enter delve 81; idle 185"
```

```text
Call 44 of 65, run 6 of 25, about 3.2 hours played
Noted.
You fell on floor 205 of the Delve (A Rotwood Treant got you), so the run is over: 1947 kills in all.
You fell | Back to town | A Rotwood Treant got you | From floor 81 down to floor 205, which is level 103 | That's the deepest you've been. It was floor 201. | Kept 141,220 experience and 138 of 276 gold | Lost everything else you found since the last landing | Already up in the bucket: 7,225 gold and 85 items | 24 bosses beaten, and the Health you had left after the last six: The Goblin Chief on 175, 100% · The Fence on 180, 100% · The Fence on 185, 100% · The Heartrot on 190, 100% · The Forgemaster on 195, 61% · The Goblin Chief on 200, 100% | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 85 worth least for 2,586 gold. | Gambler's Knucklebone | Hunter's Amulet | Dusk Bow | Patient Maul | Widow's Greataxe | Patient Amulet | Crooked Greataxe | Raven Amulet | Bitter Short Sword | Spiteful Short Sword | Borrowed Jerkin | and 74 more | What did the work | Damage Iron Strike 47%, Holy Strike 22%, Cleave 16%, Retribution 15% | Healing Holy Strike 76%, Lay on Hands 12%, Potions 7%, Stairs 6% | Mana Kills 51%, Critical hits 34%, Getting hit 11%, Catch Breath 3%, Lay on Hands 1% | Hits taken by Guard 80%, you 20% | Hurt most by Crossbowman 36%, Ash Cultist 21%, ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "press Back to town; enter delve 81; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; look"
```

```text
Call 45 of 65, run 7 of 25, about 3.3 hours played
Floor explored, 23 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Embers, Amulet of the Mind.
Floor explored, 15 kills. You stand on the stairs (key Enter uses it).
Floor explored, 19 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap.
Floor explored, 23 kills. You stand on the stairs (key Enter uses it).
Floor explored, 6 kills. You stand on the stairs (key Enter uses it). Gear found: Gilded Ring, Hand Axe of the Fox.
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 86, level 43 | Menu O
No enemies in sight.
Log: You find Hand Axe of the Fox (magic). / You pick up 8 gold. / You pick up 12 gold. / Stairs down. Press Enter to take them. / Floor 86, and it looks like the Underways down here.
Objectives: Objectives ▾ J | Level 43 down here | Next boss floor 90 | Next landing past floor 90 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 3 [15] M 0 [16] T 1 [17] B Bag 5 [18] Spc Wait (greyed: Enter Use)
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 46 of 65, run 7 of 25, about 3.5 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap.
Floor explored, 20 kills. You stand on the stairs (key Enter uses it).
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 9 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Vigor, Hand Axe of the Fox.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 29 kills. You stand on the stairs (key Enter uses it). Gear found: Buckler of Vigor.
Floor explored, 9 kills. You stand on the stairs (key Enter uses it).
Guard 120 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 94, level 47 | Menu O
No enemies in sight.
Log: The Bat dodges. / The Rat dies. (+1 XP) / Critical! You hit the Rat for 160. / The Rat dies. (+1 XP) / You dodge the Bat's attack. / Critical! You hit the Bat for 193. / The Bat dies. (+1 XP) / You pick up 14 gold. / The Bat dodges. / Your Guard soaks up the Bat's hit. / You hit the Bat for 86. / The Bat dies. (+1 XP) / Stairs down. Press Enter to take them. / Floor 94, and it looks like Greyvein Mine down here.
Objectives: Objectives ▾ J | Level 47 down here | Next boss floor 95 | Next landing past floor 100 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 4 [15] M 4 [16] T 2 [17] B Bag 1 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 47 of 65, run 7 of 25, about 3.7 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of Fortune, Sharp Hand Axe.
Floor explored, 21 kills. You stand on the stairs (key Enter uses it).
Floor explored, 18 kills. You stand on the stairs (key Enter uses it). Gear found: Boots.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 20 kills. You stand on the stairs (key Enter uses it).
Floor explored, 9 kills. You stand on the stairs (key Enter uses it). Gear found: Staff of Embers, Buckler of Precision.
Floor explored, 8 kills. You stand on the stairs (key Enter uses it). Gear found: Mace of the Fox.
Guard 127 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 102, level 51 | Menu O
No enemies in sight.
Log: The Rat dies. (+1 XP) / You find Mace of the Fox (magic). / Your Guard soaks up the Rat's hit. / You hit the Rat for 72. / The Rat dies. (+1 XP) / You pick up 8 gold. / Your Guard soaks up the Rat's hit. / You hit the Rat for 86. / The Rat dies. (+1 XP) / You hit the Rat for 53. / The Rat dies. (+1 XP) / You pick up 8 gold. / Stairs down. Press Enter to take them. / Floor 102, and it looks like Greyvein Mine down here.
Objectives: Objectives ▾ J | Level 51 down here | Next boss floor 105 | Next landing past floor 110 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 4 [15] M 4 [16] T 2 [17] B Bag 1 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 48 of 65, run 7 of 25, about 3.9 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 25 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Vigor, Pilgrim's Crook.
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Floor explored, 9 kills. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt of the Mind, Maul of Embers, The Fence's Gloves.
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Floor explored, 19 kills. You stand on the stairs (key Enter uses it). Gear found: Staff.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 21 kills. You stand on the stairs (key Enter uses it).
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 110, level 55 | Menu O
No enemies in sight.
Log: You dodge the Bat's attack. / Critical! You hit the Bat for 175. / The Bat dies. (+1 XP) / You hit the Kobold Digger for 44. / The Kobold Digger dies. (+1 XP) / Your Guard soaks up the Kobold Digger's hit. / You hit the Kobold Digger for 63. / The Kobold Digger dies. (+1 XP) / You pick up 7 gold. / Your Guard soaks up the Kobold Digger's hit. / You hit the Kobold Digger for 70. / The Kobold Digger dies. (+1 XP) / Stairs down. Press Enter to take them. / Floor 110, and it looks like the Goblin Warren down here. The Goblin Chief has this floor to itself.
Objectives: Objectives ▾ J | Level 55 down here | Boss floor Beat it and everything goes up in the bucket. | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 4 [15] M 5 [16] T 2 [17] B Bag 7 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 49 of 65, run 7 of 25, about 4.0 hours played
Floor explored, 6 kills. You stand on the stairs (key Enter uses it). Gear found: Mace of Embers, Gloves of Vigor.
Floor explored, 22 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 25 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Gilded Ring.
Floor explored, 9 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of the Fox, Hollow Staff.
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Guard 146 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 118, level 59 | Menu O
No enemies in sight.
Log: The Fire Beetle dies. (+1 XP) / You hit the Fire Beetle for 59. / The Fire Beetle dies. (+1 XP) / You pick up 7 gold. / You dodge the Ash Cultist's fire. / Your Guard soaks up the Ash Cultist's hit. / Your Guard soaks up the Ash Cultist's hit. / You dodge the Ash Cultist's fire. / Your Guard soaks up the Ash Cultist's hit. / Critical! You hit the Ash Cultist for 233. / The Ash Cultist dies. (+1 XP) / You pick up 7 gold. / Stairs down. Press Enter to take them. / Floor 118, and it looks like the Goblin Warren down here.
Objectives: Objectives ▾ J | Level 59 down here | Next boss floor 120 | Next landing past floor 120 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 5 [15] M 5 [16] T 2 [17] B Bag 3 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 50 of 65, run 7 of 25, about 4.2 hours played
Floor explored, 8 kills. You stand on the stairs (key Enter uses it).
Floor explored, 26 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Vigor, Gloves of the Mind.
Floor explored, 9 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of Fortune, Short Sword of Precision.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Precision.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Spiteful Greataxe.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of Fortune, Greataxe of Embers.
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 126, level 63 | Menu O
No enemies in sight.
Log: You hit the Heartrot for 92. / The Heartrot dies. (+66 XP) / The stairs were behind it. There's a landing past the next one. / You find Amulet of Fortune (magic). / Your Guard soaks up the Sap Sprite's hit. / Critical! You hit the Sap Sprite for 128. / The Sap Sprite dies. (+2 XP) / Stairs down. Press Enter to take them. / You find Greataxe of Embers (magic). / You pick up 8 gold. / You pick up 8 gold. / You pick up 10 gold. / Stairs down. Press Enter to take them. / Floor 126, and it looks like Cinderdeep down here.
Objectives: Objectives ▾ J | Level 63 down here | Next boss floor 130 | Next landing past floor 130 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 5 [15] M 6 [16] T 2 [17] B Bag 4 [18] Spc Wait (greyed: Enter Use)
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 51 of 65, run 7 of 25, about 4.4 hours played
Floor explored, 17 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 18 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Precision.
Floor explored, 6 kills. You stand on the stairs (key Enter uses it). Gear found: Nameless Mace, Mace of the Mind.
Floor explored, 26 kills. You stand on the stairs (key Enter uses it). Gear found: Old Ring.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 8 kills. You stand on the stairs (key Enter uses it).
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 134, level 67 | Menu O
No enemies in sight.
Log: Your Guard soaks up the Bat's hit. / Critical! You hit the Bat for 148. / The Bat dies. (+6 XP) / You pick up 13 gold. / Your Guard soaks up the Rat's hit. / Critical! You hit the Rat for 123. / The Rat dies. (+5 XP) / You dodge the Rat's attack. / Critical! You hit the Rat for 143. / The Rat dies. (+5 XP) / Critical! You hit the Rat for 130. / The Rat dies. (+5 XP) / Stairs down. Press Enter to take them. / Floor 134, and it looks like Greyvein Mine down here.
Objectives: Objectives ▾ J | Level 67 down here | Next boss floor 135 | Next landing past floor 140 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 5 [15] M 6 [16] T 2 [17] B Bag 1 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 52 of 65, run 7 of 25, about 4.6 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of Fortune, Porcupine Targe.
Floor explored, 21 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it).
Floor explored, 19 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of Embers.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 9 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of the Mind, Gloves of the Fox.
Floor explored, 22 kills. You stand on the stairs (key Enter uses it).
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 142, level 71 | Menu O
Enemies in sight: crossbow
Log: The Fire Beetle dies. (+22 XP) / You hit the Fire Beetle for 54. / The Fire Beetle dies. (+22 XP) / You pick up 12 gold. / You dodge the Ash Cultist's fire. / Your Guard soaks up the Ash Cultist's hit. / Your Guard soaks up the Ash Cultist's hit. / Your Guard soaks up the Ash Cultist's hit. / Critical! You hit the Ash Cultist for 140. / The Ash Cultist dies. (+29 XP) / You pick up 14 gold. / You pick up 11 gold. / Stairs down. Press Enter to take them. / Floor 142, and it looks like the Underways down here.
Objectives: Objectives ▾ J | Level 71 down here | Next boss floor 145 | Next landing past floor 150 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 6 [15] M 6 [16] T 2 (dimmed: you can't use it right now) [17] B Bag 0 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 53 of 65, run 7 of 25, about 4.8 hours played
Floor explored, 21 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Maul of Precision, Amulet of the Fox.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 8 kills. You stand on the stairs (key Enter uses it).
Floor explored, 21 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 150, level 75 | Menu O
Enemies in sight: crawler, crawler
Log: The Kobold Digger dies. (+19 XP) / You hit the Skeleton for 40. / The Skeleton dies. (+22 XP) / Your Guard soaks up the Kobold Slinger's hit. / You hit the Kobold Slinger for 49. / The Kobold Slinger dies. (+19 XP) / You pick up 13 gold. / Your Guard soaks up the Kobold Digger's hit. / You hit the Kobold Digger for 48. / The Kobold Digger dies. (+19 XP) / You pick up 12 gold. / You pick up 13 gold. / Stairs down. Press Enter to take them. / Floor 150, and it looks like Thornwick Grove down here. The Heartrot has this floor to itself.
Objectives: Objectives ▾ J | Level 75 down here | Boss floor Beat it and everything goes up in the bucket. | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 7 [15] M 9 [16] T 2 (dimmed: you can't use it right now) [17] B Bag 2 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 54 of 65, run 7 of 25, about 5.0 hours played
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of Precision, Hunter's Greataxe.
Floor explored, 24 kills. You stand on the stairs (key Enter uses it).
Floor explored, 8 kills. You stand on the stairs (key Enter uses it).
Floor explored, 23 kills. You stand on the stairs (key Enter uses it). Gear found: Moonlit Buckler.
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Mace of Vigor, Wayward Mace, Short Sword of Vigor.
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 158, level 79 | Menu O
No enemies in sight.
Log: The Bandit Thug dies. (+48 XP) / Your Guard soaks up the Wolf's hit. / Critical! You hit the Wolf for 113. / The Wolf dies. (+29 XP) / You hit the Wolf for 59. / The Wolf dies. (+29 XP) / Critical! You hit the Wolf for 180. / The Wolf dies. (+29 XP) / Your Guard soaks up the Bandit Thug's hit. / You hit the Bandit Thug for 51. / The Bandit Thug dies. (+48 XP) / You pick up 11 gold. / Stairs down. Press Enter to take them. / Floor 158, and it looks like Cinderdeep down here.
Objectives: Objectives ▾ J | Level 79 down here | Next boss floor 160 | Next landing past floor 160 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 8 [15] M 9 [16] T 2 [17] B Bag 4 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 55 of 65, run 7 of 25, about 5.2 hours played
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Floor explored, 9 kills. You stand on the stairs (key Enter uses it).
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of Embers, Sturdy Buckler.
Floor explored, 8 kills. You stand on the stairs (key Enter uses it).
Floor explored, 23 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 21 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Nameless Gloves, Jerkin, Spiteful Short Sword.
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 166, level 83 | Menu O
No enemies in sight.
Log: Your Guard soaks up the Ghoul's hit. / Critical! You hit the Ghoul for 163. / The Ghoul dies. (+34 XP) / You pick up 12 gold. / You hit the Restless Spirit for 53. / The Restless Spirit dies. (+25 XP) / You dodge the Skeleton's attack. / Critical! You hit the Skeleton for 78. / The Skeleton dies. (+29 XP) / You pick up 12 gold. / You pick up 11 gold. / You pick up 12 gold. / Stairs down. Press Enter to take them. / Floor 166, and it looks like Cinderdeep down here.
Objectives: Objectives ▾ J | Level 83 down here | Next boss floor 170 | Next landing past floor 170 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 8 [15] M 10 [16] T 2 [17] B Bag 3 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 56 of 65, run 7 of 25, about 5.3 hours played
Floor explored, 26 kills. You stand on the stairs (key Enter uses it). Gear found: Sturdy Chain Shirt.
Floor explored, 24 kills. You stand on the stairs (key Enter uses it).
Floor explored, 23 kills. You stand on the stairs (key Enter uses it).
Floor explored, 20 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of the Mind.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Mace, Staff of the Fox.
Floor explored, 22 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of the Mind.
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 174, level 87 | Menu O
No enemies in sight.
Log: The Rat dies. (+27 XP) / You hit the Goblin for 59. / The Goblin dies. (+48 XP) / The Bat dodges. / Your Guard soaks up the Bat's hit. / The Bat dodges. / You dodge the Bat's attack. / Critical! You hit the Bat for 103. / The Bat dies. (+37 XP) / Critical! You hit the Rat for 85. / The Rat dies. (+27 XP) / You pick up a Health Potion. / Stairs down. Press Enter to take them. / Floor 174, and it looks like Thornwick Grove down here.
Objectives: Objectives ▾ J | Level 87 down here | Next boss floor 175 | Next landing past floor 180 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 10 [15] M 13 [16] T 2 [17] B Bag 1 [18] Spc Wait (greyed: Enter Use)
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 57 of 65, run 7 of 25, about 5.5 hours played
Floor explored, 19 kills. You stand on the stairs (key Enter uses it). Gear found: Maul of the Mind, Leather Cap of the Mind.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of the Fox, Greataxe of Vigor.
Floor explored, 17 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 8 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Precision.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Bow of the Fox, Sharp Maul, Bow of the Fox.
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 182, level 91 | Menu O
No enemies in sight.
Log: Your Guard soaks up the Crossbowman's hit. / The Crossbowman hits you for 22. / Critical! You hit the Crossbowman for 133. / The Crossbowman dies. (+105 XP) / You pick up 12 gold. / Your Guard soaks up the Sewer Rat's hit. / Critical! You hit the Sewer Rat for 155. / The Sewer Rat dies. (+39 XP) / Critical! You hit the Sewer Rat for 173. / The Sewer Rat dies. (+39 XP) / Critical! You hit the Sewer Rat for 118. / The Sewer Rat dies. (+39 XP) / Stairs down. Press Enter to take them. / Floor 182, and it looks like Greyvein Mine down here.
Objectives: Objectives ▾ J | Level 91 down here | Next boss floor 185 | Next landing past floor 190 | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 11 [15] M 14 [16] T 3 [17] B Bag 0 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 58 of 65, run 7 of 25, about 5.7 hours played
Floor explored, 17 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it).
Floor explored, 15 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of the Fox, Jerkin of the Fox.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Weathered Leather Cap.
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Vigor.
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Guard 114 | Health 207 / 207 | Mana 26 / 26 | The Delve · floor 190, level 95 | Menu O
Enemies in sight: archer
Log: You hit the Fire Beetle for 47. / The Fire Beetle dies. (+184 XP) / You pick up 11 gold. / Your Guard soaks up the Ash Cultist's hit. / The Ash Cultist scorches you for 10. / The Ash Cultist hits you for 30. / You hit the Ash Cultist for 57. / The Ash Cultist is Rooted. / Your Guard soaks up the Ash Cultist's hit. / Critical! You hit the Ash Cultist for 292. / The Ash Cultist dies. (+246 XP) / You pick up 11 gold. / Stairs down. Press Enter to take them. / Floor 190, and it looks like the Briarwood down here. The Bandit Captain has this floor to itself.
Objectives: Objectives ▾ J | Level 95 down here | Boss floor Beat it and everything goes up in the bucket. | Your deepest is floor 205
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Iron Strike 4 mp [10] 2 Lay on Hands 6 mp [11] 3 Catch Breath 0 mp [12] 4 Cleave 5 mp [13] 5 Holy Strike 1 mp [14] H 12 [15] M 14 [16] T 3 (dimmed: you can't use it right now) [17] B Bag 4 [18] Spc Wait (greyed: Enter Use)
```

```text
Call 59 of 65, run 7 of 25, about 5.7 hours played
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of the Mind, Midnight Short Sword.
You fell on floor 191 of the Delve (A Crossbowman got you), so the run is over: 1740 kills in all.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 122689 gold | Character level 85 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Siege ladders from Tobin (under Around town) opens the way to The Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband, 26 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/laps2-80/play "say By hand with Warrior Paladin Rogue I sat at 207 of 207 Health for a hundred floors and then fell on 191 (idle got 201 and 205). Slow for a long while, and then it was over before I saw it coming.; journal Did my laps of the Delve again from floor 81, and Warrior, Paladin and Rogue with an Ossuary Coat went deepest, 205. The Druid finally heals in its own bushes and I felt it. Bosses now tell me what Health I had left, and only the Druid build really sweated. Playing a hundred floors by hand was mostly stairs; next time the game should let Idle hand me the reins near the end."
```

```text
Call 60 of 65, run 7 of 25, about 5.7 hours played
Noted.
Written in your journal.
Millbrook | Biscuit | 122689 gold | Character level 85 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband, 26 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Builds** (all from floor 81; 59 of 65 calls before the last notes, 7 of 25 trips)

| Classes | Fell on | Ended by | Who did the work |
|---|---|---|---|
| Warrior, Mage, Priest | 185 | Cutpurse | All three: Arcane Blast, Iron Strike, Mend. Hauberk and weapon did half the damage. |
| Druid, Mage, Apothecary | 168 (last time 173) | Ash Cultist | Weapon and Hauberk (71%), Salve healing. Mage and wolf mostly rode along. |
| Warrior, Pyromancer, Apothecary | 192 | Slag Golem | Hauberk, weapon, Iron Strike, Fireball; Salve healed 82%. |
| Priest, Esotericist, Apothecary | 195 | Ash Cultist | Recollection and Acid Flask; Priest healed. |
| Mine: Warrior, Paladin, Rogue (Ossuary Coat) | 201, 205; by hand 191 | Crossbowman, Treant, Crossbowman | Warrior and Paladin. Rogue had no button; kills and crits fed mana. |

The 205 trip happened because I tried "idle 185", hoping it would stop there. It didn't, so I played the hand trip from 81. It was slow, at full Health for about 100 floors, then suddenly over.

**Changes**
1. Auto order and Sort: **better**. Heals went first, and it warned when nothing healed.
2. Overgrowth and wolf: **better** for healing (16%). The wolf still did only 5% of damage.
3. Bosses: the Health readout is **better**. I only really noticed them on the Druid trip (down to 48%). None ended a trip; most builds stayed near 100%.
4. Uniques filter: **better**, but tiles show levels, not names.
5. Buckler, Gloves, Knucklebone: **no different** that I could see. The end cards I read didn't credit them.
6. XP: **no different** to me. I went from 80 to 85, but had no old figure to compare.

I built around the Ossuary Coat, which I hadn't tried. It suited my own three well.

**Next change:** let Idle stop at a floor I choose, or before a landing, and hand me control.

```text
{"success":true,"message":"Report delivered to your caller."}
```
