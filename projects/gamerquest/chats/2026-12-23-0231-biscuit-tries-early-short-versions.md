# Biscuit tries early short versions

Started 2026-12-23 02:31 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/short-early/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: you'd just cleared Thornwick Grove, around level 37. Your real game is safe and carries on later.

You've met the Showground, the place off the west road where you fight by hand. It has a second tab now, `Short versions`: a whole dungeon squeezed onto one packed floor, with three ringleaders on it. Each ringleader gives everything on the floor an edge until they're down, and once all three are down you've won. Nothing notices you until you're within 4 squares or you hit it. It's a first version, and the designer wants to know if it's any good.

What we'd like you to do:

- `go showground; press Short versions` and have a look. Say what you make of it before you press anything.
- Try these, in any order: the Briarwood, Thornwick Grove and the Greyvein Mine. Give each one a few goes. Losing costs nothing.
- Before you move, look at the map and say who you're going for first and why. Then say afterwards if it was the right call.
- Play it yourself, a few turns at a time. `walk <x,y>` crosses open floor and stops when there's something to see.
- Change your gear, your bar or your talents between tries if you think it'd help, and say what made you.

What we'd love to know, using `say` as it happens: did it matter who you went for first? Could you pick your fights, or did everything land on you at once? Was it clear what killed you? Is it more fun than the bosses, or less? Too easy, too long, unfair? How does the pay feel next to idling the dungeon it's from? When something makes you laugh or swear, say that too.

There's no target and no rush. You have up to 110 calls. If you've had enough of one, move on and say why. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 300 words: for each one, how many tries and wins, who you went for first and whether it mattered, and what you'd change. End with whether you'd rather do this, a boss act, or leave a dungeon idling, and when.
```

### 1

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
- `enter <dungeon>`: set out for a dungeon from town.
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

### 2

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "go showground; press Short versions"
```

```text
Call 1 of 110, run 0 of 10, about 0.0 hours played
The Showground | 1460 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | New | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | Clear The Underways | Clear Cinderdeep | Clear The Ashen Bastion | Clear Sallow Fen | Clear Galecrown Spire | Clear Frostfang Pass | Clear The Deepvault | Clear The Hollow Gate | Thornwick, Before Lunch | Go in | "Twelve floors of trees? Who's got the time? Here's the bit with teeth." | From Thornwick Grove · level 38, 3 levels above you | One packed floor and three ringleaders. Each one gives everything on it an edge until you beat them, and once all three are down you're done. | The Cook Anything you've hurt heals a bit every turn. | The Armorer Everything takes a quarter less damage. | The Drummer Everything hits a quarter harder. | Pays 48 Heartwood and 480 gold. That's double, for the first win. A quarter more if you're out in 100 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New* (greyed: Clear The Underways) (greyed: Clear Cinderdeep) (greyed: Clear The Ashen Bastion) (greyed: Clear Sallow Fen) (greyed: Clear Galecrown Spire) (greyed: Clear Frostfang Pass) (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [8] Go in
```

### 3

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say First look: one floor, three named ringleaders, each with its buff written out plainly. I like that. No potions and no Auto is scary. Double pay for the first win is tasty. Thornwick is 3 levels over me though.; press 5; say Briarwood now; press Leave; items; notes"
```

```text
Call 2 of 110, run 0 of 10, about 0.0 hours played
Noted.
Noted.
ON YOU: [ring] Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. | [weapon] Bright Hand Axe (rare, level 26, weapon): 4–12 damage, +1 weapon damage, +4 mana, +2 spell power | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Leather Cap of Vigor (magic, level 18, helmet): +11 Health | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [offhand] Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Grim Boots (rare, level 28, boots): +2% dodge, +9 Health, +4 mana | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Ring of Embers (magic, level 36, ring): +2 spell power {if equipped: +2 spell power} | ▲ Lucky Tome (rare, level 29, offhand): +10% spell damage, +4 spell power, +2 armor {if equipped: -7 Health, +2 armor, +1 spell power, +7 % of a monster hit turned away} | Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -9 Health, +4 mana} | Hand Axe of the Fox (magic, level 39, weapon): 6–15 damage, +3% dodge {if equipped: +1.5 damage, -4 mana, -2 spell power} | Bramblegrip (unique, level 37, gloves): +2% crit chance, 8% chance a weapon hit Roots the enemy for 2 turns, Your hits do 15% more damage to Rooted enemies, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage} | Bitter Staff (rare, level 37, weapon): 3–5 damage, two-handed, +20% spell damage, +6 spell power, +2 mana each time you kill something, +3% crit chance {if equipped: -5 damage, -7 Health, -4 mana, +1 spell power} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Quiet Bow (rare, level 36, weapon): 5–11 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 spell power, +11 Health {if equipped: -1 damage, +4 Health, -4 mana, -3 spell power} | Chain Shirt of Embers (magic, level 36, chest): +4 armor, +2 spell power {if equipped: -11 Health, -4 mana, +2 spell power} | Maul of Vigor (magic, level 35, weapon): 12–16 damage, two-handed, +11 Health {if equipped: +5 damage, +4 Health, -4 mana, -5 spell power} | Gloves of the Fox (magic, level 34, gloves): +2% crit chance, +3% dodge {if equipped: -1 damage} | Tome of the Mind (magic, level 31, offhand): +10% spell damage, +2 spell power, +4 mana {if equipped: -7 Health, +4 mana, -1 spell power} | Gilded Ring (magic, level 30, ring): +16% gold found | Jerkin of the Fox (magic, level 28, chest): +8 Health, +3% dodge {if equipped: -3 Health, -4 armor, -4 mana, -21 % of a monster hit turned away} | Boots (normal, level 28, boots): +2% dodge {if equipped: -9 Health, -4 mana} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -7 Health} (and 9 more, lower level)
## What I know

### Getting the game to play itself
- Job board first, and take every job. They pay more XP than the runs do.
- Then the Loot bucket. Sell all, then press Yes.
- Trail map, Practice dummy, Potion belt. Then the Waymarkers and the Travel journal, and that's Idle, after about 45 minutes. Greyvein has the Ore for it.
- The Signal bell is Repeat, ten runs on one press. It has its own switch in the Menu, so check it's On.
- The "Next:" line at the bottom of town is usually right.
- Tactics board: tell Mend to wait until I'm missing some Health, and set when to drink potions.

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
| The Hollow Gate | 92 to 100 | A bit of everything, and I have to fight the Patron myself | Not tried since it changed |

### Builds
- Mend, Guardian Spirit and Catch Breath go in everything. The other two are for the dungeon I'm in.
- Read what the dungeon list says is hard about a place before going. It's worth a whole build change.
- Change the bar and the talents together. Resetting talents is free.
- A new class catches up fast. The Druid went from 1 to 67 in ten Briarwood runs, and the Pyromancer from 1 to 29 in one of Frostfang.
- The Ranger doesn't need a bow. Mine was weaker than my mace.

### Gear and gold
- The ▲ goes by my build now, so trust it.
- At the smith, Order one made beats Take a chance. Ask for Health.
- A two-hander and a shield push each other off. Check my slots after a swap.
- A full stash is worth thousands. Sell it before I go looking for gold.

### Workshops and the long bills
- Sawmill and Smelter first, and start before I need them.
- Workshops go right beside the Handcart, not at a corner. A Storehouse in front of each, or they stop at about 12.
- The cart holds back whatever the next road needs.
- Leave a gap to walk through. Taking a building down pays everything back.
- Each road's bill has something slow on it: Planks and Tools for the ladders, Fittings for the causeway, Peat and Bricks for the stair irons, Lenses for the sledge, Cold Stores for the lift, Restored Relics for the wards.
- Lenses need Wild Herbs, which grow in a Crop Plot, not in the Herb Garden. A Thresher picks them for me.
- Cold Stores need Fish. Crab Pots catch those while I'm out, and with an Icehouse going that's about a dozen Cold Stores a run.
- Read the whole Workshop list when I come home with a lot. Three class buildings had been affordable for ages.
- The Gate wards want 400 Relics, and a clear of the Vault pays about 17.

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
- A game with no Priest and no Warrior: a Druid with a wolf out front, a Pyromancer behind, and every first clear by hand.
- Sheep Lane, level 3.
- Fishing. I've bought the rod and never used it.
Millbrook | Biscuit | 1460 gold | Character level 35 | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, The Showground, Workshop, Your cottage, The Old Ridge, Signpost
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Old oak, Notice board, Museum, Empty plinth, Town Hall, Tavern, Pet house
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (2 pieces, at the gear stand). Then clear The Underways (level 34+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Timber, 70 Ore, 19 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "wear Ring of Embers; wear Lucky Tome; go Training hall; look; more"
```

```text
Call 3 of 110, run 0 of 10, about 0.0 hours played
You equip Ring of Embers (level 36) instead of Ring of the Scholar.
You equip Lucky Tome (level 29) instead of Old Tome.
That was all of it.
Training hall | Character level 35 | 1460 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 35 | Slot 1 | Warrior 34 | ✕ | Slot 2 | Priest 30 | ✕ | Slot 3 | Mage 27 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 35 | always | Warrior 34 | slot 1 | Mage 27 | slot 3 | Priest 30 | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 34 | 443 of 580 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +2 Health · next point at level 37 | Armor · first point at level 37 | +1 weapon damage · next point at level 49 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 160% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 11–24 (160% of your weapon's 7–15) | War Cry ON YOUR BAR 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 6 turns. | Charge 5 mana · 5 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 35 [3] Slot 1 Warrior 34 [4] ✕ [5] Slot 2 Priest 30 [6] ✕ [7] Slot 3 Mage 27 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 35 always [13] Warrior 34 slot 1* [14] Mage 27 slot 3 [15] Priest 30 slot 2 [16] Take Warrior out
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "press Ability bar; more; press Talents and builds; more"
```

```text
Call 4 of 110, run 0 of 10, about 0.0 hours played
... turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 11–23 (150% of your weapon's 7–15) | STILL TO COME | Cleave at level 40 | Bloodlust from a quest
That was all of it.
Training hall | Character level 35 | 1460 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 35 | Slot 1 | Warrior 34 | ✕ | Slot 2 | Priest 30 | ✕ | Slot 3 | Mage 27 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 10 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Warrior tree · 9 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 1 / 3 | War Cry's weakening lasts 1 turn longer per rank. (1 turn longer total) | + | − | Battle Rhythm | 2 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. (+2 mana total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | Tier 4 | Warrior level 35 | Weap ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 35 [3] Slot 1 Warrior 34 [4] ✕ [5] Slot 2 Priest 30 [6] ✕ [7] Slot 3 Mage 27 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior* [15] Priest [16] Mage [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin) [20] − (Rallying Cry) [21] − (Battle Rhythm)
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "key Escape; go showground; press Short versions; press 5; press Go in; look"
```

```text
Call 5 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 0 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15
 9  ##..............
10  ##..............
11  ##..............
12  ##.............#
13  ##..####........
14  ##..##..........
15  ##..............
16  ##..............
17  ##..@...........
18  ##..............
19  ##..............
20  ##..#.#..#......
21  ##......##......
22  ################
23  ################
@ you at 4,17. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: The Briarwood, Pruned. / "I had them take out everything but the trees and the trouble." / Three ringleaders. Beat all of them and you're done.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say Briarwood plan: Lookout first. Packs joining in is what gets a lazy player killed, so kill him while I'm fresh. Armorer second, Miser last since mana only matters when I run dry.; walk 24,21"
```

```text
Call 6 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "look"
```

```text
Call 7 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 0 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15
 9  ##..............
10  ##..............
11  ##..............
12  ##.............#
13  ##..####........
14  ##..##..........
15  ##..............
16  ##..............
17  ##..@...........
18  ##..............
19  ##..............
20  ##..#.#..#......
21  ##......##......
22  ################
23  ################
@ you at 4,17. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 22,19"
```

```text
Call 8 of 110, run 1 of 10, about 0.0 hours played
They've noticed you.
The Briarwood, Pruned | Level 34 · turn 0 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##............AAB......
11  ##.............A.###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##.............B#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug, b Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 15,11 (100%), Bandit Archer at 15,17 (100%, shoots), Bandit Thug at 14,10 (100%), Bandit Thug at 15,10 (100%), Bandit Archer at 16,10 (100%, shoots)
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: The Lookout whistles, and the next lot come too.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say Walked toward the Lookout and got five at once, plus his whistle. So yes, the whistle is why. Fighting them here.; use Magic Missile; use War Cry; use Iron Strike"
```

```text
Call 9 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "look"
```

```text
Call 10 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 0 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##............AAB......
11  ##.............A.###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##.............B#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug, b Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 15,11 (100%), Bandit Archer at 15,17 (100%, shoots), Bandit Thug at 14,10 (100%), Bandit Thug at 15,10 (100%), Bandit Archer at 16,10 (100%, shoots)
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile"
```

```text
Call 11 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 8 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##..............B......
11  ##............AA.###...
12  ##............A#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug, b Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 14,12 (100%), Bandit Thug at 15,11 (100%), Bandit Thug at 14,11 (100%), Bandit Archer at 16,10 (100%, shoots)
You: 88/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Archer for 15. / The Bandit Archer is down. / The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use War Cry"
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Iron Strike"
```

```text
Call 12 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 9 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##..............B......
11  ##...............###...
12  ##...........AA#####...
13  ##..####.....A....###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug, b Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 13,13 (100%), Bandit Thug at 14,12 (100%), Bandit Thug at 13,12 (100%), Bandit Archer at 16,10 (100%, shoots)
You: 84/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 10, 4 mana).
Log: War Cry! / The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 13 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 9 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##..............B......
11  ##...............###...
12  ##...........AA#####...
13  ##..####.....A....###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug, b Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 13,13 (100%), Bandit Thug at 14,12 (100%), Bandit Thug at 13,12 (100%), Bandit Archer at 16,10 (100%, shoots)
You: 84/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 10, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "rest; use Iron Strike"
```

```text
Call 14 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 11 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##..............BA.....
11  ##...............###...
12  ##.............#####...
13  ##..####.....A....###..
14  ##..##.....AA.....##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug, b Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 12,14 (8%), Bandit Thug at 11,14 (100%), Bandit Thug at 13,13 (100%), Bandit Archer at 16,10 (100%, shoots), Bandit Thug at 17,10 (100%)
You: 83/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 8, 4 mana).
Log: You dodge the Bandit Archer's arrow. / You hit the Bandit Thug for 11. / Your Guard soaks up the Bandit Thug's hit. / The Bandit Archer shoots you for 1.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile at 12,14; rest; use Iron Strike; rest; rest; use Iron Strike"
```

```text
Call 15 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 13 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##..............BB.....
11  ##.............AA###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##.....AA.....##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug, b Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 12,14 (86%), Bandit Thug at 11,14 (72%), Bandit Thug at 15,11 (100%), Bandit Archer at 16,10 (100%, shoots), Bandit Thug at 16,11 (100%), Bandit Archer at 17,10 (100%, shoots)
You: 65/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 6, 4 mana).
Log: You hit the Bandit Thug for 12. / The Bandit Thug is down. / The Bandit Thug hits you for 4. / The Bandit Archer shoots you for 3. / The Bandit Thug hits you for 5. / The Bandit Thug hits you for 4. / The Bandit Archer shoots you for 2.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Iron Strike at 11,14; use Magic Missile at 11,14"
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "rest; use Magic Missile; use Catch Breath; use Iron Strike; rest; use Magic Missile"
```

```text
Call 16 of 110, run 1 of 10, about 0.0 hours played
There's nothing to hit at 11,14.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 14 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##..............B......
11  ##.............AB###...
12  ##............A#####...
13  ##..####..........###..
14  ##..##......A.....##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug, b Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 12,14 (72%), Bandit Thug at 14,12 (100%), Bandit Thug at 15,11 (100%), Bandit Archer at 16,10 (100%, shoots), Bandit Archer at 16,11 (100%, shoots)
You: 65/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 5, 4 mana).
Log: You hit the Bandit Thug for 15. / The Bandit Thug is down. / Your Guard soaks up the Bandit Thug's hit. / Your Guard soaks up the Bandit Archer's hit.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 17 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 15 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##..............BA.....
11  ##..............B###...
12  ##............A#####...
13  ##..####.....A....###..
14  ##..##......A.....##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug, b Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 12,14 (58%), Bandit Thug at 13,13 (100%), Bandit Thug at 14,12 (100%), Bandit Archer at 16,10 (100%, shoots), Bandit Archer at 16,11 (100%, shoots), Bandit Thug at 17,10 (100%)
You: 55/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 4, 4 mana).
Log: The Bandit Thug hits you for 4. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile at 12,14; rest; use Iron Strike; use Magic Missile; rest; use Iron Strike"
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "look"
```

```text
Call 18 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 17 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##...............A.....
10  ##..............AB.....
11  ##..............A###...
12  ##.............#####...
13  ##..####.....B....###..
14  ##..##......B.....##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 12,14 (86%), Bandit Thug at 13,13 (100%), Bandit Archer at 16,10 (100%, shoots), Bandit Archer at 16,11 (100%, shoots), Bandit Archer at 17,9 (100%, shoots), Bandit Thug at 17,10 (100%)
You: 41/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 2, 4 mana).
Log: You hit the Bandit Thug for 12. / The Bandit Thug is down. / You dodge the Bandit Archer's arrow. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 4. / The Bandit Thug hits you for 5. / The Bandit Archer shoots you for 3.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 19 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 17 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##...............A.....
10  ##..............AB.....
11  ##..............A###...
12  ##.............#####...
13  ##..####.....B....###..
14  ##..##......B.....##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 12,14 (86%), Bandit Thug at 13,13 (100%), Bandit Archer at 16,10 (100%, shoots), Bandit Archer at 16,11 (100%, shoots), Bandit Archer at 17,9 (100%, shoots), Bandit Thug at 17,10 (100%)
You: 41/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 2, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Mend; use Iron Strike at 12,14; use Magic Missile at 12,14"
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 7,15"
```

```text
Call 20 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 20 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##...............A.....
10  ##..............AB.....
11  ##..............A###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 16,10 (100%, shoots), Bandit Archer at 16,11 (100%, shoots), Bandit Archer at 17,9 (100%, shoots), Bandit Thug at 17,10 (100%)
You: 49/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: Mend. / The Bandit Archer shoots you for 4. / The Bandit Thug hits you for 4. / The Bandit Archer shoots you for 4. / You hit the Bandit Thug for 15. / The Bandit Thug is down. / Your Guard soaks up the Bandit Archer's hit. / Your Guard soaks up the Bandit Archer's hit. / You hit the Bandit Thug for 14. / The Bandit Thug is down. / The Bandit Archer shoots you for 1. / The Bandit Archer shoots you for 2.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 21 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 20 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##...............A.....
10  ##..............AB.....
11  ##..............A###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 16,10 (100%, shoots), Bandit Archer at 16,11 (100%, shoots), Bandit Archer at 17,9 (100%, shoots), Bandit Thug at 17,10 (100%)
You: 49/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say The Miser rule is invisible so far: mana has sat at 27 while I shot things. Iron Strike Guard is carrying me.; use Magic Missile; rest; use Magic Missile; rest; use Magic Missile"
```

```text
Call 22 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say The Miser rule has been invisible so far, mana stays full while I shoot. Iron Strike Guard is carrying me. Also the screen tool hiccups when I talk and act in one go in here."
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; rest; use Magic Missile; rest; use Magic Missile"
```

```text
Call 23 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 24 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 25 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##...............A.....
10  ##..............AB.....
11  ##..............A###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 16,10 (100%, shoots), Bandit Archer at 16,11 (100%, shoots), Bandit Archer at 17,9 (100%, shoots), Bandit Thug at 17,10 (100%)
You: 28/92 Health, 26/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Archer for 15. / The Bandit Archer is down. / That's the whole pack, but nobody's cheering while the Miser's about. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 3. / The Bandit Archer shoots you for 4. / You hit the Bandit Archer for 19. / The Bandit Archer is down. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 4. / You hit the Bandit Archer for 19. / The Bandit Archer is down. / The Bandit Archer shoots you for 2.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Catch Breath; use Mend; use Magic Missile; rest; use Iron Strike; rest"
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "look"
```

```text
Call 25 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 29 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##...............A.....
10  ##..............AB.....
11  ##..............A###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 16,10 (100%, shoots), Bandit Archer at 16,11 (100%, shoots), Bandit Archer at 17,9 (100%, shoots), Bandit Thug at 17,10 (100%)
You: 35/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: Catch Breath. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 3. / Mend. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 2. / You hit the Bandit Archer for 21. / The Bandit Archer is down. / The Bandit Archer shoots you for 3. / The Bandit Archer shoots you for 4. / You dodge the Bandit Archer's arrow.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 26 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 29 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##...............A.....
10  ##..............AB.....
11  ##..............A###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 16,10 (100%, shoots), Bandit Archer at 16,11 (100%, shoots), Bandit Archer at 17,9 (100%, shoots), Bandit Thug at 17,10 (100%)
You: 35/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; rest; use Magic Missile; rest; use Mend; use Magic Missile"
```

```text
Call 27 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 35 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##.....................
11  ##..............A###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 16,11 (100%, shoots)
You: 36/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Archer for 19. / The Bandit Archer is down. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 3. / The Bandit Archer shoots you for 3. / You hit the Bandit Archer for 18. / The Bandit Archer is down. / That's the whole pack, but nobody's cheering while the Miser's about. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 2. / Mend. / The Bandit Archer shoots you for 4. / You hit the Bandit Thug for 20. / The Bandit Thug is down. / The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Catch Breath; use Magic Missile; rest; use Magic Missile; use Mend"
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Mend; use Mend; rest; rest; use Mend"
```

```text
Call 28 of 110, run 1 of 10, about 0.0 hours played
You can't reach anything with Magic Missile from here: something solid's in the way.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 36 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##.....................
11  ##..............A###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 16,11 (100%, shoots)
You: 36/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready, 4 mana).
Log: Catch Breath. / You dodge the Bandit Archer's arrow.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 29 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 41 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
    0    5    10   15   20
 7  ##..#..................
 8  ##.....................
 9  ##.....................
10  ##.....................
11  ##..............A###...
12  ##.............#####...
13  ##..####..........###..
14  ##..##............##...
15  ##.........@....###....
16  ##..............####...
17  ##..............#......
18  ##..............##....#
19  ##..............#......
20  ##..#.#..#......#.#....
21  ##......##......#......
22  #######################
23  #######################
@ you at 11,15. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 16,11 (100%, shoots)
You: 88/92 Health, 24/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready, 4 mana).
Log: Mend. / The Bandit Archer shoots you for 3. / Mend. / The Bandit Archer shoots you for 3. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 4. / Mend. / The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "step right; step up-right; step up-right; use Magic Missile"
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; rest; use Iron Strike"
```

```text
Call 30 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 44 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      5    10   15   20   25
 5  ..###..........##......
 6  ..##...........##....#.
 7  .#..................##.
 8  .......................
 9  .......................
10  .......................
11  ..............###......
12  ...........A#####......
13  .####......@...###.....
14  .##............##.....#
15  .............###......#
16  .............####......
17  .............#.........
18  .............##....#...
19  .............#.........
20  .#.#..#......#.#.......
21  .....##......#.......1.
@ you at 14,13. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 14,12 (100%, shoots)
You: 84/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready, 4 mana).
Log: The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 31 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 46 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      5    10   15   20   25
 5  ..###..........##......
 6  ..##...........##....#.
 7  .#..................##.
 8  .......................
 9  .......................
10  .......................
11  ..............###......
12  ............#####......
13  .####......@...###.....
14  .##............##.....#
15  .............###......#
16  .............####......
17  .............#.........
18  .............##....#...
19  .............#.........
20  .#.#..#......#.#.......
21  .....##......#.......1.
@ you at 14,13. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
You: 84/92 Health, 24/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Archer for 13. / The Bandit Archer is down. / That's the whole pack, but nobody's cheering while the Miser's about.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 22,19"
```

```text
Call 32 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
The Briarwood, Pruned | Level 34 · turn 46 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      5    10   15   20   25
 4  ..##.......bab##......#
 5  ..###..........##......
 6  ..##...........##....#.
 7  .#..................##.
 8  .......................
 9  .......................
10  .......................
11  ..............###......
12  ...........@#####......
13  .####..........###.....
14  .##............##.....#
15  .............###......#
16  .............####......
17  .............#.........
18  .............##....#...
19  .............#.........
20  .#.#..#......#.#.......
@ you at 14,12. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 15,4, 8 squares off
You: 84/92 Health, 24/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 22,19"
```

```text
Call 33 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
The Briarwood, Pruned | Level 34 · turn 46 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
     5    10   15   20   25
 3  ..........aaa#......###
 4  .##.......bab##......##
 5  .###..........##......#
 6  .##...........##....#..
 7  #..................##..
 8  .......................
 9  .......................
10  .......................
11  ...........@.###.......
12  ...........#####.......
13  ####..........###......
14  ##............##.....#.
15  ............###......##
16  ............####.......
17  ............#..........
18  ............##....#....
19  ............#..........
@ you at 15,11. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
Asleep: 6 (Bandit Archer, Bandit Thug), nearest at 15,4, 7 squares off
You: 84/92 Health, 24/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 22,19"
```

```text
Call 34 of 110, run 1 of 10, about 0.0 hours played
They've noticed you.
The Briarwood, Pruned | Level 34 · turn 46 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@..........#
11  .........###..........#
12  .......#####..........#
13  ..........###.........#
14  ..........##..BBB#....#
15  ........###....B.####.#
16  ........####..........#
17  ........#...........###
18  ........##....#.....#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,21, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 22,14 (100%), Bandit Thug at 23,14 (100%), Bandit Thug at 23,15 (100%), Bandit Thug at 24,14 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 84/92 Health, 24/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: The Lookout whistles, and the next lot come too.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Magic Missile; use War Cry; use Iron Strike; use Magic Missile; use Magic Missile; use Iron Strike"
```

```text
Call 35 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 53 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@..........#
11  .........###..........#
12  .......#####..........#
13  ..........###.BB......#
14  ..........##...B.#C...#
15  ........###....B.####.#
16  ........####..........#
17  ........#...........###
18  ........##....#.....#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug, c Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 25,20, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 22,13 (22%), Bandit Thug at 23,14 (100%), Bandit Thug at 23,13 (100%), Bandit Thug at 23,15 (100%), Wolf at 26,14 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 84/92 Health, 21/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Thug for 11.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use War Cry; use Iron Strike; use Magic Missile; use Iron Strike; use Magic Missile"
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use War Cry; use Iron Strike; use Magic Missile; use Iron Strike; use Magic Missile; use Iron Strike"
```

```text
Call 36 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 55 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@..........#
11  .........###.B........#
12  .......#####.B........#
13  ..........###B........#
14  ..........##....C#C...#
15  ........###......####.#
16  ........####.....C....#
17  ........#......A....###
18  ........##....#..1..#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug, c Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 25,18, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 21,12 (100%), Bandit Thug at 21,11 (100%), Bandit Thug at 21,13 (100%), Wolf at 24,14 (100%), Wolf at 25,16 (100%), Bandit Archer at 23,17 (100%, shoots), Wolf at 26,14 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 84/92 Health, 14/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (1 kills off, 0 mana), War Cry (ready in 10, 4 mana).
Log: You hit the Bandit Thug for 14. / The Bandit Thug is down. / War Cry!
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 37 of 110, run 1 of 10, about 0.0 hours played
War Cry didn't work.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 55 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@..........#
11  .........###.B........#
12  .......#####.B........#
13  ..........###B........#
14  ..........##....C#C...#
15  ........###......####.#
16  ........####.....C....#
17  ........#......A....###
18  ........##....#..1..#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug, c Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 25,18, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 21,12 (100%), Bandit Thug at 21,11 (100%), Bandit Thug at 21,13 (100%), Wolf at 24,14 (100%), Wolf at 25,16 (100%), Bandit Archer at 23,17 (100%, shoots), Wolf at 26,14 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 84/92 Health, 14/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (1 kills off, 0 mana), War Cry (ready in 10, 4 mana).
Log: War Cry is recharging (10 turns).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; rest; use Iron Strike; use Magic Missile; use Iron Strike; rest; use Magic Missile"
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "look"
```

```text
Call 38 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 56 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@B.........#
11  .........###B.........#
12  .......#####B.........#
13  ..........###....C....#
14  ..........##...C.#....#
15  ........###.....C####.#
16  ........####...AA.....#
17  ........#........1..###
18  ........##....#.....#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug, c Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 25,17, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 20,11 (22%), Bandit Thug at 20,10 (100%), Bandit Thug at 20,12 (100%), Wolf at 23,14 (100%), Wolf at 24,15 (100%), Bandit Archer at 23,16 (100%, shoots), Bandit Archer at 24,16 (100%, shoots), Wolf at 25,13 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 84/92 Health, 11/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (1 kills off, 0 mana), War Cry (ready in 9, 4 mana).
Log: You hit the Bandit Thug for 11.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 39 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 56 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@B.........#
11  .........###B.........#
12  .......#####B.........#
13  ..........###....C....#
14  ..........##...C.#....#
15  ........###.....C####.#
16  ........####...AA.....#
17  ........#........1..###
18  ........##....#.....#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug, c Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 25,17, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 20,11 (22%), Bandit Thug at 20,10 (100%), Bandit Thug at 20,12 (100%), Wolf at 23,14 (100%), Wolf at 24,15 (100%), Bandit Archer at 23,16 (100%, shoots), Bandit Archer at 24,16 (100%, shoots), Wolf at 25,13 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 84/92 Health, 11/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (1 kills off, 0 mana), War Cry (ready in 9, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Iron Strike; rest; use Magic Missile; use Iron Strike; rest; rest; use Iron Strike"
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Iron Strike; rest; rest; use Iron Strike; rest; rest; use Iron Strike"
```

```text
Call 40 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 60 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@..........#
11  .........###B.........#
12  .......#####.C........#
13  ..........###.C.......#
14  ..........##.....#....#
15  ........###....A1####.#
16  ........####....AC....#
17  ........#...........###
18  ........##....#.....#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug, c Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,15, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 20,11 (22%), Wolf at 21,12 (100%), Wolf at 22,13 (100%), Cinderbelly the Lookout at 24,15 (100%, shoots), Bandit Archer at 23,15 (100%, shoots), Bandit Archer at 24,16 (100%, shoots), Wolf at 25,16 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 82/92 Health, 12/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 5, 4 mana).
Log: You hit the Bandit Thug for 15. / The Bandit Thug is down. / Your Guard soaks up the Bandit Thug's hit. / Cinderbelly the Lookout is here. Mana Burn: drains 3 of your mana with each hit. / You dodge the Bandit Archer's arrow. / The Bandit Thug is down. / You hit the Wolf for 14. / The Wolf is down. / Your Guard soaks up the Bandit Archer's hit. / You hit the Bandit Thug for 9. / Your Guard soaks up the Bandit Archer's hit. / The Bandit Thug hits you for 2.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 41 of 110, run 1 of 10, about 0.0 hours played
Iron Strike didn't work.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 61 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@..........#
11  .........###C.........#
12  .......#####.C........#
13  ..........###.........#
14  ..........##.....#....#
15  ........###....A1####.#
16  ........####....AC....#
17  ........#...........###
18  ........##....#.....#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug, c Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,15, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Wolf at 20,11 (100%), Wolf at 21,12 (100%), Cinderbelly the Lookout at 24,15 (100%, shoots), Bandit Archer at 23,15 (100%, shoots), Bandit Archer at 24,16 (100%, shoots), Wolf at 25,16 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 74/92 Health, 12/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 4, 4 mana).
Log: You hit the Bandit Thug for 14. / The Bandit Thug is down. / That's the whole pack, but nobody's cheering while the Miser's about. / Cinderbelly the Lookout shoots you for 5. / The Bandit Archer shoots you for 3. / Iron Strike is recharging (1 turns).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "rest; use Iron Strike; use Magic Missile; rest; use Iron Strike; rest; use Mend"
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use War Cry; use Iron Strike; use Magic Missile; use Mend; rest; use Iron Strike"
```

```text
Call 42 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 65 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@..........#
11  .........###..........#
12  .......#####..........#
13  ..........###.........#
14  ..........##.....#....#
15  ........###....A1####.#
16  ........####....AC....#
17  ........#...........###
18  ........##....#.....#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug, c Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,15, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Cinderbelly the Lookout at 24,15 (100%, shoots), Bandit Archer at 23,15 (100%, shoots), Bandit Archer at 24,16 (100%, shoots), Wolf at 25,16 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 64/92 Health, 26/27 mana, 5 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: Cinderbelly the Lookout shoots you for 4. / The Bandit Archer shoots you for 2. / The Wolf hits you for 4. / Critical! You hit the Wolf for 36. / The Wolf is down. / Your Guard soaks up Cinderbelly the Lookout's hit. / Your Guard soaks up the Bandit Archer's hit. / You hit the Wolf for 14. / The Wolf is down. / Your Guard soaks up Cinderbelly the Lookout's hit. / You dodge the Bandit Archer's arrow. / Your Guard soaks up Cinderbelly the Lookout's hit. / Your Guard soaks up the Bandit Archer's hit.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 43 of 110, run 1 of 10, about 0.0 hours played
War Cry didn't work.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 65 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
      10   15   20   25   30
 2  ........##..aa.########
 3  .......a.#..b...#######
 4  ......bab##......######
 5  ..........##......#####
 6  ..........##....#....2#
 7  ...............##.....#
 8  ......................#
 9  ......................#
10  ...........@..........#
11  .........###..........#
12  .......#####..........#
13  ..........###.........#
14  ..........##.....#....#
15  ........###....A1####.#
16  ........####....AC....#
17  ........#...........###
18  ........##....#.....#.#
@ you at 19,10. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug, c Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,15, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Cinderbelly the Lookout at 24,15 (100%, shoots), Bandit Archer at 23,15 (100%, shoots), Bandit Archer at 24,16 (100%, shoots), Wolf at 25,16 (100%)
Asleep: 3 (Bandit Archer, Bandit Thug), nearest at 20,3, 7 squares off
Asleep: 4 (Bandit Archer, Bandit Thug), nearest at 15,4, 6 squares off
You: 64/92 Health, 26/27 mana, 5 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: No enemies in earshot.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "step down-right; step down-right; step down-right; step down-right"
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Iron Strike at 24,15; use Mend; rest; rest; use Iron Strike at 24,15"
```

```text
Call 44 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 69 | Lookout | packs join in | Armorer | they take less | Miser | no cheers
       15   20   25   30
 6  ......##....#....2##
 7  ...........##.....##
 8  ..................##
 9  ..................##
10  ..................##
11  .....###..........##
12  ...#####..........##
13  ......###.........##
14  ......##...@.#....##
15  ....###....A1####.##
16  ....####....AB....##
17  ....#...........####
18  ....##....#.....#.##
19  ....#.............##
20  ....#.#...........##
21  ....#.............##
22  ####################
@ you at 23,14. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout at 24,15, wake one pack and the ones near it come too ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Cinderbelly the Lookout at 24,15 (93%, shoots), Bandit Archer at 23,15 (78%, shoots), Bandit Archer at 24,16 (100%, shoots), Wolf at 25,16 (100%)
You: 30/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: Your Guard soaks up Cinderbelly the Lookout's hit. / You dodge the Bandit Archer's arrow. / The Bandit Archer shoots you for 2. / Cinderbelly the Lookout shoots you for 4. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 4. / Cinderbelly the Lookout shoots you for 5. / The Bandit Archer shoots you for 3. / The Bandit Archer shoots you for 4. / Cinderbelly the Lookout hits you for 4. / The Bandit Archer hits you for 2. / The Bandit Archer shoots you for 2.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 45 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 74 | Lookout | down | Armorer | they take less | Miser | no cheers
       15   20   25   30
 6  ......##....#....2##
 7  ...........##.....##
 8  ..................##
 9  ..................##
10  ..................##
11  .....###..........##
12  ...#####..........##
13  ......###.........##
14  ......##...@.#....##
15  ....###......####.##
16  ....####....A.....##
17  ....#...........####
18  ....##....#.....#.##
19  ....#.............##
20  ....#.#...........##
21  ....#.............##
22  ####################
@ you at 23,14. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 24,16 (100%, shoots)
You: 43/92 Health, 27/27 mana, 6 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: Cinderbelly the Lookout is down, so the packs are on their own now. 2 to go. / Somebody throws a hat. / Your Guard soaks up the Bandit Archer's hit. / Your Guard soaks up the Bandit Archer's hit. / Mend. / Your Guard soaks up the Bandit Archer's hit. / Your Guard soaks up the Bandit Archer's hit. / Your Guard soaks up the Wolf's hit. / The Bandit Archer hits you for 2. / The Bandit Archer shoots you for 3. / The Wolf hits you for 4. / The Bandit Archer is down. / The Bandit Archer shoots you for 4. / The Wolf hits you for 4. / You hit the Wolf for 15. / The Wolf is down. / That's the whole pack, but nobody's cheering while the Miser's about. / Your Guard soaks up the Bandit Archer's hit.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Catch Breath; use Magic Missile; use Mend; use Mend; use Iron Strike"
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say Lookout down and somebody threw a hat. Ha. Going for him first was right: with him gone I can pick packs one at a time."
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 29,6"
```

```text
Call 46 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 78 | Lookout | down | Armorer | they take less | Miser | no cheers
       15   20   25   30
 6  ......##....#....2##
 7  ...........##.....##
 8  ..................##
 9  ..................##
10  ..................##
11  .....###..........##
12  ...#####..........##
13  ......###.........##
14  ......##...@.#....##
15  ....###......####.##
16  ....####..........##
17  ....#...........####
18  ....##....#.....#.##
19  ....#.............##
20  ....#.#...........##
21  ....#.............##
22  ####################
@ you at 23,14. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
You: 89/92 Health, 14/27 mana, 2 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: Catch Breath. / Your Guard soaks up the Bandit Archer's hit. / Critical! You hit the Bandit Archer for 38. / The Bandit Archer is down. / That's the whole pack, but nobody's cheering while the Miser's about. / Mend. / Mend.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 47 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 48 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
The Briarwood, Pruned | Level 34 · turn 78 | Lookout | down | Armorer | they take less | Miser | no cheers
      15   20   25   30
 5  .....##......######
 6  .....##....#...a2##
 7  ..........##...a.##
 8  .................##
 9  .................##
10  .................##
11  ....###..........##
12  ..#####..........##
13  .....###...@.....##
14  .....##.....#....##
15  ...###......####.##
16  ...####..........##
17  ...#...........####
18  ...##....#.....#.##
19  ...#.............##
20  ...#.#...........##
21  ...#.............##
@ you at 24,13. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
Asleep: 2 (Bandit Archer), nearest at 28,7, 6 squares off
You: 89/92 Health, 14/27 mana, 2 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 29,6"
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 29,6"
```

```text
Call 49 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
The Briarwood, Pruned | Level 34 · turn 78 | Lookout | down | Armorer | they take less | Miser | no cheers
     15   20   25   30
 4  ...##......#######
 5  ....##......######
 6  ....##....#...a2##
 7  .........##...a.##
 8  ................##
 9  ................##
10  ................##
11  ...###..........##
12  .#####.....@....##
13  ....###.........##
14  ....##.....#....##
15  ..###......####.##
16  ..####..........##
17  ..#...........####
18  ..##....#.....#.##
19  ..#.............##
20  ..#.#...........##
@ you at 25,12. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
Asleep: 3 (Dreadtooth the Armorer, Bandit Archer), nearest at 28,7, 5 squares off
You: 89/92 Health, 14/27 mana, 2 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: Dreadtooth the Armorer is here. Mighty: hits 40% harder.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 50 of 110, run 1 of 10, about 0.0 hours played
They've noticed you.
The Briarwood, Pruned | Level 34 · turn 78 | Lookout | down | Armorer | they take less | Miser | no cheers
    15   20   25   30
 3  ..#......########
 4  ..##......#######
 5  ...##......######
 6  ...##....#...A2##
 7  ........##...A.##
 8  ...............##
 9  ...............##
10  ...............##
11  ..###......@...##
12  #####..........##
13  ...###.........##
14  ...##.....#....##
15  .###......####.##
16  .####..........##
17  .#...........####
18  .##....#.....#.##
19  .#.............##
@ you at 26,11. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 28,7 (100%, shoots), Dreadtooth the Armorer at 29,6 (100%, shoots), Bandit Archer at 28,6 (100%, shoots)
You: 89/92 Health, 14/27 mana, 2 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use War Cry; use Magic Missile at 29,6; step up-right; step up-right; step up-right; step up; use Iron Strike at 29,6"
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "look"
```

```text
Call 51 of 110, run 1 of 10, about 0.0 hours played
War Cry didn't work.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 78 | Lookout | down | Armorer | they take less | Miser | no cheers
    15   20   25   30
 3  ..#......########
 4  ..##......#######
 5  ...##......######
 6  ...##....#...A2##
 7  ........##...A.##
 8  ...............##
 9  ...............##
10  ...............##
11  ..###......@...##
12  #####..........##
13  ...###.........##
14  ...##.....#....##
15  .###......####.##
16  .####..........##
17  .#...........####
18  .##....#.....#.##
19  .#.............##
@ you at 26,11. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 28,7 (100%, shoots), Dreadtooth the Armorer at 29,6 (100%, shoots), Bandit Archer at 28,6 (100%, shoots)
You: 89/92 Health, 14/27 mana, 2 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: No enemies in earshot.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 52 of 110, run 1 of 10, about 0.0 hours played
The Briarwood, Pruned | Level 34 · turn 78 | Lookout | down | Armorer | they take less | Miser | no cheers
    15   20   25   30
 3  ..#......########
 4  ..##......#######
 5  ...##......######
 6  ...##....#...A2##
 7  ........##...A.##
 8  ...............##
 9  ...............##
10  ...............##
11  ..###......@...##
12  #####..........##
13  ...###.........##
14  ...##.....#....##
15  .###......####.##
16  .####..........##
17  .#...........####
18  .##....#.....#.##
19  .#.............##
@ you at 26,11. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 28,7 (100%, shoots), Dreadtooth the Armorer at 29,6 (100%, shoots), Bandit Archer at 28,6 (100%, shoots)
You: 89/92 Health, 14/27 mana, 2 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile at 29,6; step up-right; step up-right; step up"
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use War Cry; use Iron Strike at 29,6; use Magic Missile at 29,6; rest; use Iron Strike at 29,6"
```

```text
Call 53 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 82 | Lookout | down | Armorer | they take less | Miser | no cheers
    15   20   25   30
 3  ..#......########
 4  ..##......#######
 5  ...##......######
 6  ...##....#...A2##
 7  ........##...A.##
 8  ...............##
 9  ...............##
10  ...............##
11  ..###......@...##
12  #####..........##
13  ...###.........##
14  ...##.....#....##
15  .###......####.##
16  .####..........##
17  .#...........####
18  .##....#.....#.##
19  .#.............##
@ you at 26,11. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 28,7 (100%, shoots), Dreadtooth the Armorer at 29,6 (47%, shoots), Bandit Archer at 28,6 (100%, shoots)
You: 83/92 Health, 17/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: You hit Dreadtooth the Armorer for 14. / Dreadtooth the Armorer shoots you for 4. / You dodge the Bandit Archer's arrow. / The Bandit Archer shoots you for 2.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 54 of 110, run 1 of 10, about 0.0 hours played
War Cry didn't work.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 82 | Lookout | down | Armorer | they take less | Miser | no cheers
    15   20   25   30
 3  ..#......########
 4  ..##......#######
 5  ...##......######
 6  ...##....#...A2##
 7  ........##...A.##
 8  ...............##
 9  ...............##
10  ...............##
11  ..###......@...##
12  #####..........##
13  ...###.........##
14  ...##.....#....##
15  .###......####.##
16  .####..........##
17  .#...........####
18  .##....#.....#.##
19  .#.............##
@ you at 26,11. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer at 29,6, everything takes a quarter less damage ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 28,7 (100%, shoots), Dreadtooth the Armorer at 29,6 (47%, shoots), Bandit Archer at 28,6 (100%, shoots)
You: 83/92 Health, 17/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: No enemies in earshot.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile at 29,6; use Magic Missile at 29,6; use Magic Missile at 29,6; use Magic Missile at 29,6"
```

```text
Call 55 of 110, run 1 of 10, about 0.0 hours played
There's nothing to hit at 29,6.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 83 | Lookout | down | Armorer | down | Miser | no cheers
    15   20   25   30
 3  ..#......########
 4  ..##......#######
 5  ...##......######
 6  ...##....#...A.##
 7  ........##...A.##
 8  ...............##
 9  ...............##
10  ...............##
11  ..###......@...##
12  #####..........##
13  ...###.........##
14  ...##.....#....##
15  .###......####.##
16  .####..........##
17  .#...........####
18  .##....#.....#.##
19  .#.............##
@ you at 26,11. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 28,7 (100%, shoots), Bandit Archer at 28,6 (100%, shoots)
You: 82/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit Dreadtooth the Armorer for 15. / Dreadtooth the Armorer is down. / Dreadtooth the Armorer is down, so you're hurting them properly now. 1 to go. / The whole crowd is on its feet. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Magic Missile; walk 4,4"
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 4,4"
```

```text
Call 56 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
The Briarwood, Pruned | Level 34 · turn 85 | Lookout | down | Armorer | down | Miser | no cheers
       15   20   25   30
 0  ####################
 1  ####################
 2  ....##..a..#########
 3  .....#..b...########
 4  .....##......#######
 5  ......##......######
 6  ......##....#.....##
 7  ...........##.....##
 8  ...........@......##
 9  ..................##
10  ..................##
11  .....###..........##
12  ...#####..........##
13  ......###.........##
14  ......##.....#....##
15  ....###......####.##
16  ....####..........##
@ you at 23,8. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
Asleep: 2 (Bandit Archer, Bandit Thug), nearest at 20,3, 5 squares off
You: 78/92 Health, 23/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Archer for 17. / The Bandit Archer is down. / The Bandit Archer shoots you for 4. / You hit the Bandit Archer for 20. / The Bandit Archer is down. / That's the whole pack, but nobody's cheering while the Miser's about.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 57 of 110, run 1 of 10, about 0.0 hours played
They've noticed you.
The Briarwood, Pruned | Level 34 · turn 85 | Lookout | down | Armorer | down | Miser | no cheers
        15   20   25   30
 0  #####################
 1  #####################
 2  .....##..AA.#########
 3  ......#..B...########
 4  ......##......#######
 5  .......##......######
 6  .......##....#.....##
 7  ...........@##.....##
 8  ...................##
 9  ...................##
10  ...................##
11  ......###..........##
12  ....#####..........##
13  .......###.........##
14  .......##.....#....##
15  .....###......####.##
@ you at 22,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 20,3 (100%), Bandit Archer at 21,2 (100%, shoots), Bandit Archer at 20,2 (100%, shoots)
You: 78/92 Health, 23/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Magic Missile; use Magic Missile; use Iron Strike; rest; use Iron Strike; use Magic Missile"
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 4,4"
```

```text
Call 58 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 90 | Lookout | down | Armorer | down | Miser | no cheers
        15   20   25   30
 0  #####################
 1  #####################
 2  .....##..AA.#########
 3  ......#......########
 4  ......##......#######
 5  .......##......######
 6  .......##....#.....##
 7  ...........@##.....##
 8  ...................##
 9  ...................##
10  ...................##
11  ......###..........##
12  ....#####..........##
13  .......###.........##
14  .......##.....#....##
15  .....###......####.##
@ you at 22,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 21,2 (100%, shoots), Bandit Archer at 20,2 (100%, shoots)
You: 72/92 Health, 26/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Thug for 15. / The Bandit Thug is down. / The Bandit Archer shoots you for 3. / The Bandit Archer shoots you for 3.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 59 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 90 | Lookout | down | Armorer | down | Miser | no cheers
        15   20   25   30
 0  #####################
 1  #####################
 2  .....##..AA.#########
 3  ......#......########
 4  ......##......#######
 5  .......##......######
 6  .......##....#.....##
 7  ...........@##.....##
 8  ...................##
 9  ...................##
10  ...................##
11  ......###..........##
12  ....#####..........##
13  .......###.........##
14  .......##.....#....##
15  .....###......####.##
@ you at 22,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 21,2 (100%, shoots), Bandit Archer at 20,2 (100%, shoots)
You: 72/92 Health, 26/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Magic Missile"
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 4,4"
```

```text
Call 60 of 110, run 1 of 10, about 0.0 hours played
You can't reach anything with Magic Missile from here: something solid's in the way.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 91 | Lookout | down | Armorer | down | Miser | no cheers
        15   20   25   30
 0  #####################
 1  #####################
 2  .....##...A.#########
 3  ......#......########
 4  ......##.....A#######
 5  .......##......######
 6  .......##....#.....##
 7  ...........@##.....##
 8  ...................##
 9  ...................##
10  ...................##
11  ......###..........##
12  ....#####..........##
13  .......###.........##
14  .......##.....#....##
15  .....###......####.##
@ you at 22,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 24,4 (100%, shoots), Bandit Archer at 21,2 (100%, shoots)
You: 68/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Archer for 20. / The Bandit Archer is down. / The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 61 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 91 | Lookout | down | Armorer | down | Miser | no cheers
        15   20   25   30
 0  #####################
 1  #####################
 2  .....##...A.#########
 3  ......#......########
 4  ......##.....A#######
 5  .......##......######
 6  .......##....#.....##
 7  ...........@##.....##
 8  ...................##
 9  ...................##
10  ...................##
11  ......###..........##
12  ....#####..........##
13  .......###.........##
14  .......##.....#....##
15  .....###......####.##
@ you at 22,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 24,4 (100%, shoots), Bandit Archer at 21,2 (100%, shoots)
You: 68/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; step up; use Magic Missile; step left; use Magic Missile"
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 4,4"
```

```text
Call 62 of 110, run 1 of 10, about 0.0 hours played
You can't reach anything with Magic Missile from here: something solid's in the way.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 91 | Lookout | down | Armorer | down | Miser | no cheers
        15   20   25   30
 0  #####################
 1  #####################
 2  .....##...A.#########
 3  ......#......########
 4  ......##.....A#######
 5  .......##......######
 6  .......##....#.....##
 7  ...........@##.....##
 8  ...................##
 9  ...................##
10  ...................##
11  ......###..........##
12  ....#####..........##
13  .......###.........##
14  .......##.....#....##
15  .....###......####.##
@ you at 22,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 24,4 (100%, shoots), Bandit Archer at 21,2 (100%, shoots)
You: 68/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 63 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 91 | Lookout | down | Armorer | down | Miser | no cheers
        15   20   25   30
 0  #####################
 1  #####################
 2  .....##...A.#########
 3  ......#......########
 4  ......##.....A#######
 5  .......##......######
 6  .......##....#.....##
 7  ...........@##.....##
 8  ...................##
 9  ...................##
10  ...................##
11  ......###..........##
12  ....#####..........##
13  .......###.........##
14  .......##.....#....##
15  .....###......####.##
@ you at 22,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 24,4 (100%, shoots), Bandit Archer at 21,2 (100%, shoots)
You: 68/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 65

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "step up; step up; step up; use Magic Missile"
```

### 66

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; step left; use Magic Missile; step up-left; use Iron Strike"
```

```text
Call 64 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 93 | Lookout | down | Armorer | down | Miser | no cheers
        15   20   25   30
 0  #####################
 1  #####################
 2  .....##.....#########
 3  ......#......########
 4  ......##......#######
 5  .......##..@A..######
 6  .......##....#.....##
 7  ............##.....##
 8  ...................##
 9  ...................##
10  ...................##
11  ......###..........##
12  ....#####..........##
13  .......###.........##
@ you at 22,5. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 23,5 (100%, shoots)
You: 64/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: The Bandit Archer shoots you for 4. / You dodge the Bandit Archer's arrow.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 65 of 110, run 1 of 10, about 0.0 hours played
You can't reach anything with Magic Missile from here: something solid's in the way.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 95 | Lookout | down | Armorer | down | Miser | no cheers
    10   15   20   25   30
 0  ######################
 1  ######################
 2  ......##.....#########
 3  .......#......########
 4  .......##......#######
 5  ........##.@....######
 6  ........##....#.....##
 7  .............##.....##
 8  ....................##
 9  ....................##
10  ....................##
11  .......###..........##
12  .....#####..........##
13  ........###.........##
@ you at 21,5. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
You: 60/92 Health, 26/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Archer for 18. / The Bandit Archer is down. / The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 67

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Catch Breath; use Mend; walk 4,4"
```

### 68

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 4,4"
```

```text
Call 66 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 96 | Lookout | down | Armorer | down | Miser | no cheers
    10   15   20   25   30
 0  ######################
 1  ######################
 2  ......##.....#########
 3  .......#......########
 4  .......##......#######
 5  ........##.@A...######
 6  ........##....#.....##
 7  .............##.....##
 8  ....................##
 9  ....................##
10  ....................##
11  .......###..........##
12  .....#####..........##
13  ........###.........##
@ you at 21,5. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 22,5 (100%, shoots)
You: 60/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready, 4 mana).
Log: Catch Breath.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 67 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 96 | Lookout | down | Armorer | down | Miser | no cheers
    10   15   20   25   30
 0  ######################
 1  ######################
 2  ......##.....#########
 3  .......#......########
 4  .......##......#######
 5  ........##.@A...######
 6  ........##....#.....##
 7  .............##.....##
 8  ....................##
 9  ....................##
10  ....................##
11  .......###..........##
12  .....#####..........##
13  ........###.........##
@ you at 21,5. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 22,5 (100%, shoots)
You: 60/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 69

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Mend; walk 4,4"
```

### 70

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 4,4"
```

```text
Call 68 of 110, run 1 of 10, about 0.0 hours played
They've noticed you.
The Briarwood, Pruned | Level 34 · turn 98 | Lookout | down | Armorer | down | Miser | no cheers
       10   15   20   25
 0  #######################
 1  #######################
 2  .........##.....#######
 3  .......AAA#......######
 4  .......BAB##......#####
 5  #..........##......####
 6  ...........##....#.....
 7  ...........@....##.....
 8  .......................
 9  .......................
10  .......................
11  ..........###..........
12  ........#####..........
13  #..........###.........
14  ...........##.....#....
15  .........###......####.
@ you at 18,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 15,4 (100%, shoots), Bandit Thug at 16,4 (100%), Bandit Archer at 14,3 (100%, shoots), Bandit Archer at 15,3 (100%, shoots), Bandit Archer at 16,3 (100%, shoots), Bandit Thug at 14,4 (100%)
You: 83/92 Health, 19/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Archer for 20. / The Bandit Archer is down. / That's the whole pack, but nobody's cheering while the Miser's about. / Mend.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 69 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 98 | Lookout | down | Armorer | down | Miser | no cheers
       10   15   20   25
 0  #######################
 1  #######################
 2  .........##.....#######
 3  .......AAA#......######
 4  .......BAB##......#####
 5  #..........##......####
 6  ...........##....#.....
 7  ...........@....##.....
 8  .......................
 9  .......................
10  .......................
11  ..........###..........
12  ........#####..........
13  #..........###.........
14  ...........##.....#....
15  .........###......####.
@ you at 18,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 15,4 (100%, shoots), Bandit Thug at 16,4 (100%), Bandit Archer at 14,3 (100%, shoots), Bandit Archer at 15,3 (100%, shoots), Bandit Archer at 16,3 (100%, shoots), Bandit Thug at 14,4 (100%)
You: 83/92 Health, 19/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 71

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Magic Missile; use Magic Missile; use War Cry; use Iron Strike; use Magic Missile; use Iron Strike"
```

### 72

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Iron Strike; use Magic Missile; use Mend; use Iron Strike; use Magic Missile; rest; use Iron Strike; use Magic Missile; use Magic Missile"
```

### 73

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Magic Missile; use Mend; walk 4,4"
```

```text
Call 70 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 102 | Lookout | down | Armorer | down | Miser | no cheers
       10   15   20   25
 0  #######################
 1  #######################
 2  .........##.....#######
 3  .......AAA#......######
 4  ........B.##......#####
 5  #.........B##......####
 6  ...........##....#.....
 7  ...........@....##.....
 8  .......................
 9  .......................
10  .......................
11  ..........###..........
12  ........#####..........
13  #..........###.........
14  ...........##.....#....
15  .........###......####.
@ you at 18,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 17,5 (100%), Bandit Thug at 15,4 (100%), Bandit Archer at 14,3 (100%, shoots), Bandit Archer at 15,3 (100%, shoots), Bandit Archer at 16,3 (100%, shoots)
You: 72/92 Health, 26/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (1 kills off, 0 mana), War Cry (ready, 4 mana).
Log: Critical! You hit the Bandit Archer for 36. / The Bandit Archer is down. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 3.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 71 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 102 | Lookout | down | Armorer | down | Miser | no cheers
       10   15   20   25
 0  #######################
 1  #######################
 2  .........##.....#######
 3  .......AAA#......######
 4  ........B.##......#####
 5  #.........B##......####
 6  ...........##....#.....
 7  ...........@....##.....
 8  .......................
 9  .......................
10  .......................
11  ..........###..........
12  ........#####..........
13  #..........###.........
14  ...........##.....#....
15  .........###......####.
@ you at 18,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer, b Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 17,5 (100%), Bandit Thug at 15,4 (100%), Bandit Archer at 14,3 (100%, shoots), Bandit Archer at 15,3 (100%, shoots), Bandit Archer at 16,3 (100%, shoots)
You: 72/92 Health, 26/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (1 kills off, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 72 of 110, run 1 of 10, about 0.1 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 105 | Lookout | down | Armorer | down | Miser | no cheers
       10   15   20   25
 0  #######################
 1  #######################
 2  .........##.....#######
 3  .......AAA#......######
 4  ..........##......#####
 5  #..........##......####
 6  ...........##....#.....
 7  ...........@....##.....
 8  .......................
 9  .......................
10  .......................
11  ..........###..........
12  ........#####..........
13  #..........###.........
14  ...........##.....#....
15  .........###......####.
@ you at 18,7. The floor's 32 by 24, and you can see all of its layout. a Bandit Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Archer at 14,3 (100%, shoots), Bandit Archer at 15,3 (100%, shoots), Bandit Archer at 16,3 (100%, shoots)
You: 62/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Bandit Thug for 16. / The Bandit Thug is down. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 4. / You hit the Bandit Thug for 18. / The Bandit Thug is down. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 4. / Mend. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 3. / The Bandit Archer shoots you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 74

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "step up-left; step up-left; use Magic Missile; use Magic Missile; use Magic Missile; use Mend; use Catch Breath"
```

### 75

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 4,4"
```

```text
Call 73 of 110, run 1 of 10, about 0.1 hours played
The Briarwood, Pruned | Level 34 · turn 112 | Lookout | down | Armorer | down | Miser | no cheers
    5    10   15   20   25
 0  #######################
 1  #######################
 2  ...........##.....#####
 3  ............#......####
 4  ##..........##......###
 5  ###........@.##......##
 6  ##...........##....#...
 7  ..................##...
 8  .......................
 9  .......................
10  .......................
11  ............###........
12  ..........#####........
13  ###..........###.......
@ you at 16,5. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
You: 55/92 Health, 22/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready, 4 mana).
Log: The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 3. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 2. / The Bandit Archer shoots you for 4. / You hit the Bandit Archer for 25. / The Bandit Archer is down. / The Bandit Archer shoots you for 4. / The Bandit Archer shoots you for 3. / You hit the Bandit Archer for 25. / The Bandit Archer is down. / The Bandit Archer shoots you for 4. / You hit the Bandit Archer for 24. / The Bandit Archer is down. / That's the whole pack, but nobody's cheering while the Miser's about. / Mend. / Catch Breath.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 74 of 110, run 1 of 10, about 0.1 hours played
They've noticed you.
The Briarwood, Pruned | Level 34 · turn 112 | Lookout | down | Armorer | down | Miser | no cheers
    0    5    10   15
 0  ##################
 1  ##################
 2  ##A3A.@.........##
 3  ##...............#
 4  ##...##..........#
 5  ##...###..........
 6  ##...##...........
 7  ##..#.............
 8  ##................
 9  ##................
10  ##................
@ you at 6,2. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 3,2, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 4,2 (100%), Sludgehook the Miser at 3,2 (100%), Bandit Thug at 2,2 (100%)
You: 55/92 Health, 22/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready, 4 mana).
Log: Sludgehook the Miser is here. Vampiric: heals for half the damage it deals.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 76

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use War Cry; use Iron Strike at 4,2; use Magic Missile at 3,2; use Mend; use Iron Strike; use Magic Missile at 3,2; use Magic Missile at 3,2"
```

```text
Call 75 of 110, run 1 of 10, about 0.1 hours played
More of them are after you.
The Briarwood, Pruned | Level 34 · turn 123 | Lookout | down | Armorer | down | Miser | no cheers
    0    5    10   15
 0  ##################
 1  ##################
 2  ##.A.A@.........##
 3  ##..3............#
 4  ##...##..........#
 5  ##...###..........
 6  ##...##...........
 7  ##..#.............
 8  ##................
 9  ##................
10  ##................
@ you at 6,2. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 4,3, finishing off a pack doesn't get you a cheer, so no mana back
After you: Bandit Thug at 5,2 (100%), Sludgehook the Miser at 4,3 (100%), Bandit Thug at 3,2 (100%)
You: 55/92 Health, 18/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready in 10, 4 mana).
Log: War Cry!
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 77

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Iron Strike; use Magic Missile at 4,3; use Magic Missile at 4,3; use Iron Strike; use Magic Missile at 4,3; rest; use Iron Strike"
```

### 78

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile at 4,3; use Iron Strike; use Magic Missile at 4,3; use Mend; use Magic Missile at 4,3; use Iron Strike; use Magic Missile at 4,3"
```

```text
Call 76 of 110, run 1 of 10, about 0.1 hours played
There's nothing to hit at 4,3.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 124 | Lookout | down | Armorer | down | Miser | no cheers
    0    5    10   15
 0  ##################
 1  ##################
 2  ##..A.@.........##
 3  ##...3...........#
 4  ##...##..........#
 5  ##...###..........
 6  ##...##...........
 7  ##..#.............
 8  ##................
 9  ##................
10  ##................
@ you at 6,2. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 5,3, finishing off a pack doesn't get you a cheer, so no mana back
After you: Sludgehook the Miser at 5,3 (100%), Bandit Thug at 4,2 (100%)
You: 55/92 Health, 14/27 mana, 8 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready in 9, 4 mana).
Log: You hit the Bandit Thug for 12. / The Bandit Thug is down.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 77 of 110, run 1 of 10, about 0.1 hours played
There's nothing to hit at 4,3.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 124 | Lookout | down | Armorer | down | Miser | no cheers
    0    5    10   15
 0  ##################
 1  ##################
 2  ##..A.@.........##
 3  ##...3...........#
 4  ##...##..........#
 5  ##...###..........
 6  ##...##...........
 7  ##..#.............
 8  ##................
 9  ##................
10  ##................
@ you at 6,2. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 5,3, finishing off a pack doesn't get you a cheer, so no mana back
After you: Sludgehook the Miser at 5,3 (100%), Bandit Thug at 4,2 (100%)
You: 55/92 Health, 14/27 mana, 8 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready in 9, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 79

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile at 5,3; use Iron Strike at 5,3; use Magic Missile at 5,3; rest; use Iron Strike at 5,3; use Magic Missile at 5,3; use Mend"
```

### 80

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Iron Strike; use Magic Missile; rest; use Iron Strike; use Magic Missile; use Magic Missile"
```

```text
Call 78 of 110, run 1 of 10, about 0.1 hours played
Iron Strike didn't work.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 125 | Lookout | down | Armorer | down | Miser | no cheers
    0    5    10   15
 0  ##################
 1  ##################
 2  ##...A@.........##
 3  ##...3...........#
 4  ##...##..........#
 5  ##...###..........
 6  ##...##...........
 7  ##..#.............
 8  ##................
 9  ##................
10  ##................
@ you at 6,2. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 5,3, finishing off a pack doesn't get you a cheer, so no mana back
After you: Sludgehook the Miser at 5,3 (55%), Bandit Thug at 5,2 (100%)
You: 55/92 Health, 13/27 mana, 4 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready in 8, 4 mana).
Log: You hit Sludgehook the Miser for 16. / Your Guard soaks up Sludgehook the Miser's hit. / Iron Strike is recharging (1 turns).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 79 of 110, run 1 of 10, about 0.1 hours played
Iron Strike didn't work.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Briarwood, Pruned | Level 34 · turn 125 | Lookout | down | Armorer | down | Miser | no cheers
    0    5    10   15
 0  ##################
 1  ##################
 2  ##...A@.........##
 3  ##...3...........#
 4  ##...##..........#
 5  ##...###..........
 6  ##...##...........
 7  ##..#.............
 8  ##................
 9  ##................
10  ##................
@ you at 6,2. The floor's 32 by 24, and you can see all of its layout. a Bandit Thug. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Cinderbelly the Lookout (down) ; 2 Dreadtooth the Armorer (down) ; 3 Sludgehook the Miser at 5,3, finishing off a pack doesn't get you a cheer, so no mana back
After you: Sludgehook the Miser at 5,3 (55%), Bandit Thug at 5,2 (100%)
You: 55/92 Health, 13/27 mana, 4 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (2 kills off, 0 mana), War Cry (ready in 8, 4 mana).
Log: Iron Strike is recharging (1 turns).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 81

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile at 5,3; use Magic Missile at 5,3; use Magic Missile at 5,3"
```

```text
Call 80 of 110, run 0 of 10, about 0.1 hours played
You won | Leave the ring | Go again | The crowd threw in 48 Timber and 220 gold. | Double for the first win. | 126 turns, 2 cheers · Lowest Health: 21 of 92
BUTTONS: [1] Leave the ring [2] Go again
```

### 82

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say Won Briarwood first go. 126 turns, lowest 21. Lookout first was right: everything after him came in small bites. The Miser barely mattered, I never ran dry. Best bit was the hat. Worst bit: archers behind trees, you cant walk while they are after you and Magic Missile says something solid is in the way."
```

### 83

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "press Leave the ring; go showground; press Short versions; press Thornwick Grove; press Go in"
```

```text
Call 81 of 110, run 0 of 10, about 0.1 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 82 of 110, run 0 of 10, about 0.1 hours played
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Showground | 1680 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | Purse 0% | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | Clear The Underways | Clear Cinderdeep | Clear The Ashen Bastion | Clear Sallow Fen | Clear Galecrown Spire | Clear Frostfang Pass | Clear The Deepvault | Clear The Hollow Gate | The Briarwood, Pruned | Go in | Tall story | "I had them take out everything but the trees and the trouble." | From The Briarwood · level 34, about your level · won 1 time | One packed floor and three ringleaders. Each one gives everything on it an edge until you beat them, and once all three are down you're done. | The Lookout Wake one pack and the ones near it come too. | The Armorer Everything takes a quarter less damage. | The Miser Finishing off a pack doesn't get you a cheer, so no mana back. | Pays 6 Timber and 28 gold, with the purse 0% full. A quarter more if you're out in 100 turns. | Once you're level 39, he'll tell it as a tall story: the same thing above your level, for double. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood Purse 0%* [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New (greyed: Clear The Underways) (greyed: Clear Cinderdeep) (greyed: Clear The Ashen Bastion) (greyed: Clear Sallow Fen) (greyed: Clear Galecrown Spire) (greyed: Clear Frostfang Pass) (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [8] Go in (greyed: Tall story)
```

### 84

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "press 7; press Go in"
```

```text
Call 83 of 110, run 1 of 10, about 0.1 hours played
Thornwick, Before Lunch | Level 38 · turn 0 | Cook | they heal | Armorer | they take less | Drummer | hits harder
    0    5    10   15
 2  ################
 3  ################
 4  ################
 5  ####.#######...#
 6  ##......##......
 7  ##..............
 8  ##..............
 9  ##..............
10  ##..@...........
11  ##..............
12  ##..............
13  ##..............
14  ##......##....#.
15  ####.####....###
16  ##########....#.
17  ##########......
18  ###########.....
@ you at 4,10. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Warthowl the Cook at 29,8, anything you've hurt heals a bit every turn ; 2 Blightbelly the Armorer at 19,13, everything takes a quarter less damage ; 3 Blightshank the Drummer at 21,5, everything hits a quarter harder
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: Thornwick, Before Lunch. / "Twelve floors of trees? Who's got the time? Here's the bit with teeth." / Three ringleaders. Beat all of them and you're done.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 85

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say Thornwick plan: Drummer first. Things are 3 levels over me, so hitting harder is what kills me. Cook second if burst isnt enough, Armorer last."
```

### 86

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 19,7"
```

```text
Call 84 of 110, run 1 of 10, about 0.1 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 85 of 110, run 1 of 10, about 0.1 hours played
You see more of them.
Thornwick, Before Lunch | Level 38 · turn 0 | Cook | they heal | Armorer | they take less | Drummer | hits harder
    0    5    10   15
 3  #################
 4  #################
 5  ####.#######...#.
 6  ##......##.......
 7  ##...............
 8  ##...............
 9  ##...............
10  ##...............
11  ##...@.......a...
12  ##...............
13  ##...............
14  ##......##....#..
15  ####.####....###.
16  ##########....#..
17  ##########.......
18  ###########......
19  ############.....
@ you at 5,11. The floor's 32 by 24, and you can see all of its layout. a Antlered Stag. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Warthowl the Cook at 29,8, anything you've hurt heals a bit every turn ; 2 Blightbelly the Armorer at 19,13, everything takes a quarter less damage ; 3 Blightshank the Drummer at 21,5, everything hits a quarter harder
Asleep: 1 (Antlered Stag), nearest at 13,11, 8 squares off
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 87

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 19,7"
```

### 88

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 19,7"
```

```text
Call 86 of 110, run 1 of 10, about 0.1 hours played
You see more of them.
Thornwick, Before Lunch | Level 38 · turn 0 | Cook | they heal | Armorer | they take less | Drummer | hits harder
    0    5    10   15
 4  ##################
 5  ####.#######...#..
 6  ##......##........
 7  ##................
 8  ##................
 9  ##................
10  ##................
11  ##...........ab...
12  ##....@.......a...
13  ##................
14  ##......##....#...
15  ####.####....###..
16  ##########....#...
17  ##########........
18  ###########.......
19  ############.....#
20  ##################
@ you at 6,12. The floor's 32 by 24, and you can see all of its layout. a Antlered Stag, b Sap Sprite. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Warthowl the Cook at 29,8, anything you've hurt heals a bit every turn ; 2 Blightbelly the Armorer at 19,13, everything takes a quarter less damage ; 3 Blightshank the Drummer at 21,5, everything hits a quarter harder
Asleep: 3 (Antlered Stag, Sap Sprite), nearest at 13,11, 7 squares off
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 87 of 110, run 1 of 10, about 0.1 hours played
They've noticed you.
Thornwick, Before Lunch | Level 38 · turn 0 | Cook | they heal | Armorer | they take less | Drummer | hits harder
    0    5    10   15   20
 5  ####.#######...#...##
 6  ##......##...........
 7  ##...................
 8  ##...................
 9  ##...................
10  ##...................
11  ##...........A.......
12  ##...................
13  ##.......@.........2.
14  ##......##....#......
15  ####.####....###.....
16  ##########....#....#.
17  ##########.BA......##
18  ###########.......###
19  ############.....####
20  #####################
21  #####################
@ you at 9,13. The floor's 32 by 24, and you can see all of its layout. a Antlered Stag, b Sap Sprite. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Warthowl the Cook at 29,8, anything you've hurt heals a bit every turn ; 2 Blightbelly the Armorer at 19,13, everything takes a quarter less damage ; 3 Blightshank the Drummer at 21,5, everything hits a quarter harder
After you: Antlered Stag at 13,11 (100%), Sap Sprite at 11,17 (100%, shoots), Antlered Stag at 12,17 (100%)
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 89

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Magic Missile; use War Cry; use Iron Strike; use Magic Missile"
```

### 90

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use War Cry; use Iron Strike; use Magic Missile; use Mend; use Iron Strike; use Magic Missile; rest; use Iron Strike"
```

```text
Call 88 of 110, run 1 of 10, about 0.1 hours played
More of them are after you.
Thornwick, Before Lunch | Level 38 · turn 6 | Cook | they heal | Armorer | they take less | Drummer | hits harder
    0    5    10   15   20
 5  ####.#######...#...##
 6  ##......##...........
 7  ##...................
 8  ##...................
 9  ##...................
10  ##...................
11  ##...................
12  ##...................
13  ##.......@.........2.
14  ##......##....#......
15  ####.####....###.....
16  ##########..B.#....#.
17  ##########.A.......##
18  ###########.......###
19  ############.....####
20  #####################
21  #####################
@ you at 9,13. The floor's 32 by 24, and you can see all of its layout. a Sap Sprite, b Antlered Stag. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Warthowl the Cook at 29,8, anything you've hurt heals a bit every turn ; 2 Blightbelly the Armorer at 19,13, everything takes a quarter less damage ; 3 Blightshank the Drummer at 21,5, everything hits a quarter harder
After you: Antlered Stag at 12,16 (42%), Sap Sprite at 11,17 (100%, shoots)
You: 86/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Antlered Stag for 15. / The Sap Sprite blasts you for 6.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 89 of 110, run 1 of 10, about 0.1 hours played
More of them are after you.
Thornwick, Before Lunch | Level 38 · turn 7 | Cook | they heal | Armorer | they take less | Drummer | hits harder
    0    5    10   15   20
 5  ####.#######...#...##
 6  ##......##...........
 7  ##...................
 8  ##...................
 9  ##...................
10  ##...................
11  ##...................
12  ##...................
13  ##.......@.........2.
14  ##......##....#......
15  ####.####.AB.###.....
16  ##########....#....#.
17  ##########.AA......##
18  ###########.......###
19  ############.....####
20  #####################
21  #####################
@ you at 9,13. The floor's 32 by 24, and you can see all of its layout. a Sap Sprite, b Antlered Stag. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Warthowl the Cook at 29,8, anything you've hurt heals a bit every turn ; 2 Blightbelly the Armorer at 19,13, everything takes a quarter less damage ; 3 Blightshank the Drummer at 21,5, everything hits a quarter harder
After you: Sap Sprite at 10,15 (100%, shoots), Antlered Stag at 11,15 (46%), Sap Sprite at 12,17 (100%, shoots), Sap Sprite at 11,17 (100%, shoots)
You: 79/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 10, 4 mana).
Log: War Cry! / The Sap Sprite blasts you for 7.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 91

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Iron Strike; use Magic Missile; use Magic Missile; use Iron Strike; use Magic Missile; use Mend"
```

### 92

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Iron Strike; use Magic Missile; use Mend; use Magic Missile; use Iron Strike; use Magic Missile"
```

### 93

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Mend; use Magic Missile; use Iron Strike; use Magic Missile; use Magic Missile; rest; use Mend"
```

```text
Call 90 of 110, run 1 of 10, about 0.1 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Thornwick, Before Lunch | Level 38 · turn 7 | Cook | they heal | Armorer | they take less | Drummer | hits harder
    0    5    10   15   20
 5  ####.#######...#...##
 6  ##......##...........
 7  ##...................
 8  ##...................
 9  ##...................
10  ##...................
11  ##...................
12  ##...................
13  ##.......@.........2.
14  ##......##....#......
15  ####.####.AB.###.....
16  ##########....#....#.
17  ##########.AA......##
18  ###########.......###
19  ############.....####
20  #####################
21  #####################
@ you at 9,13. The floor's 32 by 24, and you can see all of its layout. a Sap Sprite, b Antlered Stag. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Warthowl the Cook at 29,8, anything you've hurt heals a bit every turn ; 2 Blightbelly the Armorer at 19,13, everything takes a quarter less damage ; 3 Blightshank the Drummer at 21,5, everything hits a quarter harder
After you: Sap Sprite at 10,15 (100%, shoots), Antlered Stag at 11,15 (46%), Sap Sprite at 12,17 (100%, shoots), Sap Sprite at 11,17 (100%, shoots)
You: 79/92 Health, 25/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 10, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 91 of 110, run 1 of 10, about 0.1 hours played
More of them are after you.
Thornwick, Before Lunch | Level 38 · turn 8 | Cook | they heal | Armorer | they take less | Drummer | hits harder
    0    5    10   15   20
 5  ####.#######...#...##
 6  ##......##...........
 7  ##...................
 8  ##...................
 9  ##...................
10  ##...................
11  ##...................
12  ##...................
13  ##.......@.........2.
14  ##......##A...#......
15  ####.####.BA.###.....
16  ##########..B.#....#.
17  ##########.B.......##
18  ###########.......###
19  ############.....####
20  #####################
21  #####################
@ you at 9,13. The floor's 32 by 24, and you can see all of its layout. a Antlered Stag, b Sap Sprite. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Warthowl the Cook at 29,8, anything you've hurt heals a bit every turn ; 2 Blightbelly the Armorer at 19,13, everything takes a quarter less damage ; 3 Blightshank the Drummer at 21,5, everything hits a quarter harder
After you: Antlered Stag at 10,14 (100%), Antlered Stag at 11,15 (100%), Sap Sprite at 10,15 (100%, shoots), Sap Sprite at 12,16 (100%, shoots), Sap Sprite at 11,17 (100%, shoots)
You: 69/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 9, 4 mana).
Log: You hit the Antlered Stag for 13. / The Antlered Stag is down. / The Sap Sprite blasts you for 4. / The Sap Sprite blasts you for 6.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 92 of 110, run 1 of 10, about 0.1 hours played
More of them are after you.
Thornwick, Before Lunch | Level 38 · turn 12 | Cook | they heal | Armorer | they take less | Drummer | hits harder
    0    5    10   15   20
 5  ####.#######...#...##
 6  ##......##...........
 7  ##...................
 8  ##...................
 9  ##...................
10  ##...................
11  ##..........B........
12  ##...................
13  ##.......@.........2.
14  ##......##A...#......
15  ####.####.BB.###.....
16  ##########..B.#....#.
17  ##########.........##
18  ###########.......###
19  ############.....####
20  #####################
21  #####################
@ you at 9,13. The floor's 32 by 24, and you can see all of its layout. a Antlered Stag, b Sap Sprite. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Warthowl the Cook at 29,8, anything you've hurt heals a bit every turn ; 2 Blightbelly the Armorer at 19,13, everything takes a quarter less damage ; 3 Blightshank the Drummer at 21,5, everything hits a quarter harder
After you: Antlered Stag at 10,14 (17%), Sap Sprite at 10,15 (100%, shoots), Sap Sprite at 11,15 (100%, shoots), Sap Sprite at 12,11 (100%, shoots), Sap Sprite at 12,16 (100%, shoots)
You: 16/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 5, 4 mana).
Log: Mend. / The Antlered Stag hits you for 8. / The Sap Sprite blasts you for 6. / The Sap Sprite blasts you for 7. / You hit the Antlered Stag for 14. / The Antlered Stag hits you for 11. / The Sap Sprite blasts you for 7. / You dodge the Sap Sprite's bolt. / The Sap Sprite blasts you for 8. / You hit the Antlered Stag for 17. / The Antlered Stag is down. / Your Guard soaks up the Sap Sprite's hit. / The Sap Sprite blasts you for 2. / You hit the Antlered Stag for 19. / The Antlered Stag hits you for 12. / The Sap Sprite blasts you for 7. / The Sap Sprite blasts you for 8. / You dodge the Sap Sprite's bolt.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 94

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Catch Breath; use Mend; use Mend; use Mend; use Magic Missile"
```

```text
Call 93 of 110, run 0 of 10, about 0.1 hours played
You lost this one | Go again | Leave the ring | A Sap Sprite got you. All three of the ringleaders were still up. | You haven't lost anything. Somebody helps you up and hands you your hat. | Ambrose Pike: "Anything you've hurt and left alone, the Cook puts right again. Finish what you start, or go and see him first." | 12 turns, 0 cheers
BUTTONS: [1] Go again [2] Leave the ring
```

### 95

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "press Leave the ring; go showground; press Short versions; press 6; press Go in"
```

```text
Call 94 of 110, run 0 of 10, about 0.1 hours played
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Showground | 1680 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | Purse 0% | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | Clear The Underways | Clear Cinderdeep | Clear The Ashen Bastion | Clear Sallow Fen | Clear Galecrown Spire | Clear Frostfang Pass | Clear The Deepvault | Clear The Hollow Gate | Thornwick, Before Lunch | Go in | "Twelve floors of trees? Who's got the time? Here's the bit with teeth." | From Thornwick Grove · level 38, 3 levels above you | One packed floor and three ringleaders. Each one gives everything on it an edge until you beat them, and once all three are down you're done. | The Cook Anything you've hurt heals a bit every turn. | The Armorer Everything takes a quarter less damage. | The Drummer Everything hits a quarter harder. | Pays 48 Heartwood and 480 gold. That's double, for the first win. A quarter more if you're out in 100 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood Purse 0% [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New* (greyed: Clear The Underways) (greyed: Clear Cinderdeep) (greyed: Clear The Ashen Bastion) (greyed: Clear Sallow Fen) (greyed: Clear Galecrown Spire) (greyed: Clear Frostfang Pass) (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [8] Go in
```

### 96

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "press 6; press Go in"
```

```text
Call 95 of 110, run 1 of 10, about 0.1 hours played
Greyvein, the Bottom Bit | Level 36 · turn 0 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15
 7  #########.######
 8  #######....#####
 9  #######.....####
10  #######.....####
11  ######........##
12  #####....##....#
13  ####..#..##..#.#
14  ###.....####....
15  ###.@..###.....#
16  ###...###.......
17  #########....#..
18  #########....###
19  #######.....####
20  #######....#####
21  #######....#####
22  ################
23  ################
@ you at 4,15. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: Greyvein, the Bottom Bit. / "Nobody comes for the tunnels, do they? They come for what's at the end of them." / Three ringleaders. Beat all of them and you're done.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 97

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say Greyvein plan: Hexer first. I live on Mend and he is closest. Crier next before the extra packs pile up."
```

### 98

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 18,13"
```

### 99

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 18,13"
```

```text
Call 96 of 110, run 1 of 10, about 0.1 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 97 of 110, run 1 of 10, about 0.1 hours played
They've noticed you.
Greyvein, the Bottom Bit | Level 36 · turn 0 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@....######.
12  #####....##..AA#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Ghoul. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Ghoul at 13,12 (100%), Ghoul at 14,12 (100%)
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 98 of 110, run 1 of 10, about 0.1 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Greyvein, the Bottom Bit | Level 36 · turn 0 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@....######.
12  #####....##..AA#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Ghoul. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Ghoul at 13,12 (100%), Ghoul at 14,12 (100%)
You: 92/92 Health, 27/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 100

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use War Cry; use Iron Strike; use Magic Missile; use Iron Strike; use Magic Missile"
```

### 101

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use War Cry; use Iron Strike; use Magic Missile; rest; use Iron Strike; use Magic Missile; rest; use Iron Strike"
```

### 102

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 18,13"
```

```text
Call 99 of 110, run 1 of 10, about 0.1 hours played
More of them are after you.
Greyvein, the Bottom Bit | Level 36 · turn 6 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@...A######.
12  #####....##..A.#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Ghoul. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Ghoul at 13,12 (100%), Ghoul at 13,11 (100%)
You: 92/92 Health, 24/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: Critical! You hit the Ghoul for 34. / The Ghoul is down.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 100 of 110, run 1 of 10, about 0.1 hours played
No enemies in earshot.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Greyvein, the Bottom Bit | Level 36 · turn 6 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@...A######.
12  #####....##..A.#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Ghoul. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Ghoul at 13,12 (100%), Ghoul at 13,11 (100%)
You: 92/92 Health, 24/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: No enemies in earshot.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 101 of 110, run 1 of 10, about 0.1 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Greyvein, the Bottom Bit | Level 36 · turn 6 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@...A######.
12  #####....##..A.#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Ghoul. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Ghoul at 13,12 (100%), Ghoul at 13,11 (100%)
You: 92/92 Health, 24/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 103

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; use Magic Missile; use Magic Missile; rest; use Iron Strike; use Magic Missile"
```

### 104

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "walk 18,13"
```

```text
Call 102 of 110, run 1 of 10, about 0.1 hours played
More of them are after you.
Greyvein, the Bottom Bit | Level 36 · turn 7 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@..A.######.
12  #####....##AA..#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Ghoul. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Ghoul at 11,12 (100%), Ghoul at 12,12 (27%), Ghoul at 12,11 (100%)
You: 92/92 Health, 21/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Log: You hit the Ghoul for 18.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 103 of 110, run 1 of 10, about 0.1 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Greyvein, the Bottom Bit | Level 36 · turn 7 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@..A.######.
12  #####....##AA..#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Ghoul. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Ghoul at 11,12 (100%), Ghoul at 12,12 (27%), Ghoul at 12,11 (100%)
You: 92/92 Health, 21/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 105

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use War Cry; use Iron Strike; use Magic Missile; use Iron Strike; use Magic Missile; rest; use Iron Strike; use Magic Missile"
```

### 106

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Iron Strike; use Magic Missile; use Magic Missile; rest; use Iron Strike; use Magic Missile"
```

### 107

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "look"
```

```text
Call 104 of 110, run 1 of 10, about 0.1 hours played
More of them are after you.
Greyvein, the Bottom Bit | Level 36 · turn 8 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######....A########.
11  ######...@AA..######.
12  #####....##B...#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Ghoul, b Skeleton. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Ghoul at 10,11 (100%), Ghoul at 11,11 (31%), Ghoul at 11,10 (100%), Skeleton at 11,12 (100%)
You: 92/92 Health, 17/27 mana. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 10, 4 mana).
Log: War Cry!
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 105 of 110, run 1 of 10, about 0.1 hours played
Greyvein, the Bottom Bit | Level 36 · turn 14 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@A...######.
12  #####....##....#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Skeleton. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Skeleton at 10,11 (100%)
You: 84/92 Health, 12/27 mana, 14 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 4, 4 mana).
Log: You hit the Ghoul for 19. / Your Guard soaks up the Ghoul's hit. / You hit the Ghoul for 20. / The Ghoul is down. / Your Guard soaks up the Ghoul's hit. / You hit the Ghoul for 20. / The Ghoul is down. / The Ghoul hits you for 4. / The Ghoul hits you for 4. / You hit the Ghoul for 22. / The Ghoul is down. / You hit the Skeleton for 16. / The Skeleton is down.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 106 of 110, run 1 of 10, about 0.1 hours played
Greyvein, the Bottom Bit | Level 36 · turn 14 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@A...######.
12  #####....##....#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Skeleton. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
After you: Skeleton at 10,11 (100%)
You: 84/92 Health, 12/27 mana, 14 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 4, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 108

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "use Magic Missile; rest; use Iron Strike; walk 18,13"
```

### 109

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "say Stopping Greyvein here, nearly out of goes. Ghouls came in a tidy file and War Cry plus Iron Strike ate them. Leaving costs nothing so I dont mind."
```

### 110

```text
/home/user/gamerquest/tools/petgamer/trials/short-early/play "journal Tried the Showground short versions. Beat The Briarwood first go by taking the Lookout first, and somebody threw a hat. Thornwick ate me in 12 turns because Sap Sprites do not care about my Iron Strike. Who you go for first really does matter, which is more than I can say for most of my button pressing."
```

```text
Call 107 of 110, run 1 of 10, about 0.1 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Greyvein, the Bottom Bit | Level 36 · turn 16 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@....######.
12  #####....##....#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
You: 88/92 Health, 14/27 mana, 14 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 2, 4 mana).
Log: You hit the Skeleton for 14. / The Skeleton is down. / The whole crowd is on its feet.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 108 of 110, run 1 of 10, about 0.1 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 109 of 110, run 1 of 10, about 0.1 hours played
Written in your journal.
Greyvein, the Bottom Bit | Level 36 · turn 16 | Cook | they heal | Crier | more keep coming | Hexer | half healing
    0    5    10   15   20
 3  #####################
 4  #####################
 5  #####################
 6  #####################
 7  #########.###########
 8  #######....##########
 9  #######.....#########
10  #######.....########.
11  ######...@....######.
12  #####....##....#####.
13  ####..#..##..#.##.3..
14  ###.....####.........
15  ###....###.....#..#..
16  ###...###...........#
17  #########....#.....##
18  #########....###...##
19  #######.....#########
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Bonehowl the Cook at 25,2, anything you've hurt heals a bit every turn ; 2 Bloodspine the Crier at 27,17, another pack turns up every 25 turns ; 3 Gritknuckle the Hexer at 18,13, healing only does half as much for you
You: 88/92 Health, 14/27 mana, 14 Guard. Your bar: Mend (ready, 5 mana), Magic Missile (ready, 3 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), War Cry (ready in 2, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

## Report

**Short versions, from Biscuit** (109 of 110 calls)

| Floor | Tries, wins | First target | Did it matter? |
|---|---|---|---|
| Briarwood | 1, 1 (126 turns, lowest 21 HP) | Lookout | Yes. Before, packs chained; after, mostly one at a time. Armorer died fast, Miser never starved me |
| Thornwick | 1, 0 (dead in 12 turns) | Drummer | Never reached him. A Sap Sprite killed me, clearly explained |
| Greyvein | 1, unfinished | Hexer | Never reached him |

I didn't manage a few goes each. The only gear change was before try one: Ring of Embers and Lucky Tome, because the game marked them ▲.

**Verdict:** better than I expected. I could pick fights by walking, and the hat made me laugh. Thornwick at three levels up felt harsh, but that's one try.

**What I'd change**
- "Something's after you" blocks `walk` even when the enemy is behind trees and Magic Missile can't reach. That was tedious.
- War Cry, Iron Strike and blocked shots kept interrupting my action chains.
- The screen tool often crashed (`page.evaluate ... 'name'`), especially on `say` inside the ring, so several remarks were probably lost.

**Pay:** Briarwood gave 48 Timber and 220 gold, great once. Repeats show 6 Timber and 28 gold, which looks thin for 126 turns. I didn't idle to compare.

**What I'd rather do:** idle for materials. I'd play a short version for each first win, or when I want something to do. I didn't try a boss act, so I can't rank it.

Journal written.

```text
{"success":true,"message":"Report delivered to your caller."}
```
