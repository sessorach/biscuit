# Biscuit laps, level 100

Started 2026-12-23 08:14 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Your whole job is described in one file. Read it with `cat /tmp/claude-0/s/535855875800/scratchpad/prompt-laps-100.txt` and do exactly what it says, using only the commands it allows. Your final message should be the report it asks for.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/prompt-laps-100.txt
```

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/laps-100/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: level 100, with every dungeon cleared. Every class is trained to 96, and Tobin's ladder goes down to floor 180, so you can start on 181. Your real games are safe.

You've been down the Delve before, and a lot of what you said about it is in the game now, so tell us if it's better or worse. It's a longer slog: it gets a level harder every two floors where it used to be one, the floors are bigger, there's a boss every fifth, and past every tenth there's a landing where what you've found goes home. `go The old well` to look, and `enter delve` to climb down (`enter delve 81` starts from floor 81, which is level 41, if your ladder gets there). Then `idle` or `fight`, like anywhere else. A trip nearly always ends in a fall, and that's normal down there.

There are two things we'd like to know.

**One: how the classes go together.** Take each of these down, always from the bottom of your ladder so they can be compared: **Warrior, Mage and Priest** first, because that's the one we measure the rest against. Then these, which you've never tried: Druid, Rogue and Necromancer; Priest, Druid and Rogue; Warrior, Rogue and Necromancer; Priest, Rogue and Apothecary; Mage, Druid and Ranger.

- For each: swap the classes, set up the bar and the talents (resetting is free) and put on gear that suits it. Give it an honest try at being good, the way you'd set it up if it was the only one you had. Two trips each is plenty, or one if it's obvious. If a trip shows you a mistake in how you set it up, fix it and go again.
- `say` for each one: which class did the work, which was just along for the ride, and which two abilities went well together, if any did. What did you have to do without? What stopped it, and was that the classes or the way you'd set it up? The end card and Last run in the Training hall show what did what.
- If a class feels far too strong or no use at all, in more than one mix, say that and say why. If there's an ability you never want on your bar, or a talent you always take, say that too.

**Two: the Delve itself, and the gear.** Uniques have all been reworked, and there's a mixed pile in your stash (more than you'd really have by now, so you've something to try).

- Look at what's in the stash and what you bring home. Did a unique ever make you change a build, or keep one on that the ▲ didn't like? Which ones do you like, which are boring, and which don't make sense from what they say?
- Is the long way down a good kind of slog or a boring one? Is it worth going, next to idling a dungeon? Was there a moment you were nervous about falling before a landing?

You have up to 85 calls and 40 trips. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 450 words: a line for each build (classes, the floor it fell on each trip, what killed it, who did the work, whether you'd play it again), then the classes from strongest to weakest as you see them with a reason for the top and bottom two, then the uniques worth talking about, then what you'd change about the Delve.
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
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "notes; look; go The old well"
```

```text
Call 1 of 85, run 0 of 40, about 0.0 hours played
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
The old well | 38017 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 181. It's level 91, well under you | Floor 1 | Floor 21 | Floor 41 | Floor 61 | Floor 81 | Floor 101 | Floor 121 | Floor 141 | Floor 161 | Floor 181 | The deepest you've been is floor 180. | It's a long way between levels. It gets a level harder every 2 floors, and the floors are bigger than the ones you're used to. Each could be from any dungeon you've opened up. There's a boss every 5, and past every 10th floor there's a landing, where everything you've found goes up to town in the bucket. A fall only costs you what you've found since. | The gear's what you go down for. It's the level of the floor you found it on, however deep that is, and any boss can drop its own unique. There's a rare waiting the first time you get to each landing, and every 50 floors it's a unique. | There are no supplies, and you get about two thirds of the XP and gold you'd get from a dungeon in the same time. | Auto and Idle work down here. Repeat's on, so on Idle you'll go straight back down after a fall.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down [6] Floor 1 (Start from) [7] Floor 21 (Start from) [8] Floor 41 (Start from) [9] Floor 61 (Start from) [10] Floor 81 (Start from) [11] Floor 101 (Start from) [12] Floor 121 (Start from) [13] Floor 141 (Start from) [14] Floor 161 (Start from) [15] Floor 181 (Start from)*
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Escape; look; items; more"
```

```text
Call 2 of 85, run 0 of 40, about 0.0 hours played
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Bright Mace (rare, level 90, weapon): 18–22 damage, +3 weapon damage, +22 Health, +4 spell power | [chest] Weathered Chain Shirt (rare, level 97, chest): +8 armor, +5 spell power, +7 mana, +23 Health | [helmet] Raven Leather Cap (rare, level 81, helmet): +30 Health, +4% dodge, +5 armor | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 87, amulet): +21 Health, +27% gold found, +4% crit chance | [boots] Wayward Boots (rare, level 81, boots): +6% dodge, +5 armor, +20 Health | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health | [offhand] Gallows Buckler (rare, level 95, offhand): +12 armor, +22 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Pale Boots (rare, level 99, boots): +7% dodge, +6 armor, +5 spell power {if equipped: -20 Health, +1 armor, +5 spell power} | ▲ Mire Mother's Locket (unique, level 98, amulet): Healing past full Health becomes Guard, up to 25% of your Health, Healing is 20% stronger, Potions do 20% more, +23 Health, There's a lock of hair inside. You don't want to know whose. {if equipped: +2 Health} | ▲ Cinderlash (unique, level 98, weapon): 12–31 damage, Your weapon hits set enemies Burning for 12 damage a turn, Whatever you kill bursts, doing 15 damage to everything next to it, Your hits do 15% more damage to Burning enemies, +5% crit chance, +17 Health, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. {if equipped: -1.5 damage, -5 Health, -4 spell power} | ▲ Nameless Chain Shirt (rare, level 97, chest): +14 armor, +4% crit chance, +5 spell power {if equipped: -23 Health, +6 armor, -7 mana} | ▲ Hedge Knight's Buckler (unique, level 97, offhand): You take 7% less damage for each enemy next to you after the first, +12 armor, +17 Health, +4% dodge, There's a dent in it shaped exactly like a goblin. {if equipped: -5 Health} | ▲ Ram's Brow (unique, level 97, helmet): Your weapon hits do extra damage, 30% of your armor, +8 armor, +26 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. {if equipped: -4 Health, +3 armor} | Tome of the Fox (magic, level 102, offhand): +10% spell damage, +4 spell power, +5% dodge {if equipped: -22 Health, -12 armor, +4 spell power} | Gloves of the Mind (magic, level 102, gloves): +2% crit chance, +7 mana {if equipped: -3 damage, -21 Health, +7 mana, -4 spell power} | Mace of the Fox (magic, level 99, weapon): 19–23 damage, +5% dodge {if equipped: -2 damage, -22 Health, -4 spell power} | Moonlit Bow (rare, level 99, weapon): 12–23 damage, two-handed, Shoots anything in sight up to 5 tiles away, +23 Health, +5% crit chance {if equipped: -5.5 damage, -21 Health, -12 armor, -4 spell power} | Borrowed Boots (rare, level 99, boots): +2% dodge, +5% crit chance, +5 spell power, +6 armor {if equipped: -20 Health, +1 armor, +5 spell power} | Ring of Vigor (magic, level 99, ring): +23 Health {if equipped: +2 Health, -4 spell power} | Crooked Leather Cap (rare, level 99, helmet): +12 Health, +30% chance of magic or better gear, +6 armor {if equipped: -18 Health, +1 armor} | Amulet of the Fox (magic, level 99, amulet): +5% dodge {if equipped: -21 Health} | Chain Shirt of the Fox (magic, level 99, chest): +8 armor, +5% dodge {if equipped: -23 Health, -7 mana, -5 spell power} | Ring of Fortune (magic, level 99, ring): +30% chance of magic or better gear {if equipped: -21 Health, -4 spell power} | Old Gloves (rare, level 99, gloves): +7% crit chance, +5% dodge, +3 weapon damage {if equipped: -21 Health, -4 spell power} | Iron Staff (rare, level 99, weapon): 3–5 damage, two-handed, +20% spell damage, +8 spell power, +2 mana each time you kill something, +23 Health, +5% crit chance {if equipped: -19 damage, -21 Health, -12 armor, +4 spell power} (and 612 more, lower level)
That was all of it.
Millbrook | Biscuit | 38017 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Chapterhouse, Guild Hall, Library, Chapel, Barracks, Card den, Museum
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: hand in your 26 finished jobs at the job board. Then equip the better gear in your cottage (4 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 71 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 86 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 416 Rime, 23 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "go Training hall"
```

```text
Call 3 of 85, run 0 of 40, about 0.0 hours played
Training hall | Character level 100 | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Mage 96 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 100 | always | Warrior 96 | slot 1 | Pyromancer 96 | Mage 96 | slot 3 | Priest 96 | slot 2 | Druid 96 | Rogue 96 | Paladin 96 | Necromancer 96 | Esotericist 96 | Ranger 96 | Apothecary 96 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 96 | 97,976 of 213,917 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +7 Health | +2 armor | +3 weapon damage · next point at level 97 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 35–40 (130% of your weapon's 27–31) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Mage 96 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 100 always [13] Warrior 96 slot 1* [14] Pyromancer 96 [15] Mage 96 slot 3 [16] Priest 96 slot 2 [17] Druid 96 [18] Rogue 96 [19] Paladin 96 [20] Necromancer 96 [21] Esotericist 96 [22] Ranger 96 [23] Apothecary 96 [24] Take Warrior out
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Ability bar; more"
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Talents and builds; more"
```

```text
Call 4 of 85, run 0 of 40, about 0.0 hours played
... | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 41–47 (150% of your weapon's 27–31) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 24–28 (90% of your weapon's 27–31) | STILL TO COME | Bloodlust from a quest
Training hall | Character level 100 | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Mage 96 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Arcane Blast | 6 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | 5 Magic Missile 3 mp | 4 Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Mage 96 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] + Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 4 mp [26] + Blessing 4 mp [27] 2 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] 5 Magic Missile 3 mp [31] 4 Arcane Blast 6 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp [34] + Starfall 14 mp
```

```text
Call 5 of 85, run 0 of 40, about 0.0 hours played
That was all of it.
Training hall | Character level 100 | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Mage 96 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Warrior tree · 6 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 3 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. (+3 mana total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Weapon Master | 0 / 3 | +1 weapon ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Mage 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior* [15] Priest [16] Mage [17] Reset [18] − (Battle Rhythm) [19] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [20] Delete [21] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [22] Delete [23] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [24] Delete [25] Build name [26] Save
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Adventurer; more; more; press Priest; more; more; press Mage; more; more"
```

```text
Call 6 of 85, run 0 of 40, about 0.0 hours played
... damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
That was all of it.
That was all of it.
That was all of it.
That was all of it.
That was all of it.
Training hall | Character level 100 | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Mage 96 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Mage tree · 18 points Reset | Tier 1 | Focus | 2 / 3 | Magic Missile does 1 more damage per rank. (+2 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 3 / 3 | Arcane Blast does 1 more damage per rank. (+3 damage total) | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Yours | When a spell k ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Mage 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior [15] Priest [16] Mage* [17] Reset [18] − (Focus) [19] − (Deep Reserves) [20] − (Arcane Mind) [21] − (Blastcraft) [22] − (Studious) [23] − (Wellspring) [24] − (Thrift) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Build name [32] Save
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Escape; go Your cottage"
```

```text
Call 7 of 85, run 0 of 40, about 0.0 hours played
Millbrook | Biscuit | 38017 gold | Character level 100 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Creel and trophies, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 71 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 86 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 416 Rime, 23 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Menu O
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "go Gear stand"
```

```text
Call 8 of 85, run 0 of 40, about 0.0 hours played
Your gear · 630 in your stash of 500 | 38017 gold | Leave Esc | Bright Mace | WEAPON | Gallows Buckler | OFFHAND | Raven Leather Cap | HELMET | Weathered Chain Shirt | CHEST | Pale Gloves | GLOVES | Wayward Boots | BOOTS | Ashen Ring | LEFT RING | Biscuit's Amulet | AMULET | Raven Ring | RIGHT RING | Biscuit | Biscuit, at character level 100 | Health | 276 | Mana | 55 | Weapon damage | 27–31 | Armor | 33 (46% off hits from level 100 foes) | Crit | 17.1% | Dodge | 23.9% | Spell power | +29 | Spell damage | +40% | Against Burning enemies | +10% damage | Gold found | +27.4% | XP earned | +5.3% | Adventurer 100 | Max level | Warrior 96 | 97,976 of 213,917 XP | Priest 96 | 48,464 of 213,917 XP | Mage 96 | 0 of 213,917 XP | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Sell all 618 unequipped · 27,740g | Drop one here to sell it | ▲ is better than what you've got on. | That's a lot of gear. Your loot bucket can pick what to sell and what to keep. | 97 | ▲ | 98 | ▲ | 97 | ▲ | 98 | ▲ | 97 | ▲ | 99 | ▲ | 96 | 98 | 99 | 98 | 97 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 98 | 99 | 95 | 96 | 97 | 98 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Bright Mace WEAPON [3] Gallows Buckler OFFHAND [4] Raven Leather Cap HELMET [5] Weathered Chain Shirt CHEST [6] Pale Gloves GLOVES [7] Wayward Boots BOOTS [8] Ashen Ring LEFT RING [9] Biscuit's Amulet AMULET [10] Raven Ring RIGHT RING [11] All* [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] Sell all 618 unequipped · 27,740g [21] 97 ▲ [22] 98 ▲ [23] 97 ▲ [24] 98 ▲ [25] 97 ▲ [26] 99 ▲ [27] 96 [28] 98 [29] 99 [30] 98 [31] 97 [32] 99 [33] 95 [34] 96 [35] 97 [36] 98 [37] 99 [38] 95 [39] 96 [40] 97 [41] 98 [42] 99 [43] 95 [44] 96 [45] 97 [46] 98 [47] 99 [48] 95 [49] 96 [50] 97 [51] 98 [52] 99 [53] 95 [54] 96 [55] 97 [56] 98 [57] 99 [58] 95 [59] 96 [60] 97
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Escape; go Loot bucket"
```

```text
Call 9 of 85, run 0 of 40, about 0.0 hours played
Loot bucket · 630 in your stash of 500 | 38017 gold | Leave Esc | Sell what's showing | 609 items for 27,156g · 21 left out | Not selling 9 pieces that might beat what you've got on, or what you had made. Click one to change that. | 28 plain, 422 magic, 138 rare, 21 unique | Sell all 609 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Under level 100 | Under level 110 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 97 | 96 | 98 | 99 | 98 | 98 | 97 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Sell all 609 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Amulet [12] Any rarity* [13] Plain [14] Magic [15] Rare [16] Unique [17] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [18] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [19] Newest* [20] Item level [21] Slot [22] Rarity [23] 97 [24] 96 [25] 98 [26] 99 [27] 98 [28] 98 [29] 97 [30] 97 [31] 98 [32] 99 [33] 95 [34] 96 [35] 97 [36] 98 [37] 99 [38] 95 [39] 96 [40] 97 [41] 98 [42] 99 [43] 95 [44] 96 [45] 97 [46] 98 [47] 99 [48] 95 [49] 96 [50] 97 [51] 98 [52] 99 [53] 95 [54] 96 [55] 97 [56] 98 [57] 99 [58] 95 [59] 96 [60] 97
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Magic; press Sell all; press Yes; press Rare; press Sell all; press Yes; press Plain; press Sell all; press Yes; key Escape; items; more; more"
```

```text
Call 10 of 85, run 0 of 40, about 0.0 hours played
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Bright Mace (rare, level 90, weapon): 18–22 damage, +3 weapon damage, +22 Health, +4 spell power | [chest] Weathered Chain Shirt (rare, level 97, chest): +8 armor, +5 spell power, +7 mana, +23 Health | [helmet] Raven Leather Cap (rare, level 81, helmet): +30 Health, +4% dodge, +5 armor | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 87, amulet): +21 Health, +27% gold found, +4% crit chance | [boots] Wayward Boots (rare, level 81, boots): +6% dodge, +5 armor, +20 Health | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health | [offhand] Gallows Buckler (rare, level 95, offhand): +12 armor, +22 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Pale Boots (rare, level 99, boots): +7% dodge, +6 armor, +5 spell power {if equipped: -20 Health, +1 armor, +5 spell power} | ▲ Mire Mother's Locket (unique, level 98, amulet): Healing past full Health becomes Guard, up to 25% of your Health, Healing is 20% stronger, Potions do 20% more, +23 Health, There's a lock of hair inside. You don't want to know whose. {if equipped: +2 Health} | ▲ Cinderlash (unique, level 98, weapon): 12–31 damage, Your weapon hits set enemies Burning for 12 damage a turn, Whatever you kill bursts, doing 15 damage to everything next to it, Your hits do 15% more damage to Burning enemies, +5% crit chance, +17 Health, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. {if equipped: -1.5 damage, -5 Health, -4 spell power} | ▲ Nameless Chain Shirt (rare, level 97, chest): +14 armor, +4% crit chance, +5 spell power {if equipped: -23 Health, +6 armor, -7 mana} | ▲ Hedge Knight's Buckler (unique, level 97, offhand): You take 7% less damage for each enemy next to you after the first, +12 armor, +17 Health, +4% dodge, There's a dent in it shaped exactly like a goblin. {if equipped: -5 Health} | ▲ Ram's Brow (unique, level 97, helmet): Your weapon hits do extra damage, 30% of your armor, +8 armor, +26 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. {if equipped: -4 Health, +3 armor} | Old Molar (unique, level 99, weapon): 27–35 damage, two-handed, Your weapon hits go straight through armor and plate, 15% chance a weapon hit stuns the enemy for a turn, +4 weapon damage, +17 Health, A giant's tooth on an oak handle. The giant would like it back. {if equipped: +12 damage, -27 Health, -12 armor, -4 spell power} | Brother Tam's Hymnal (unique, level 99, offhand): Healing is 25% stronger, +10 spell power, +17 Health, +7 mana, +10% spell damage, Every hymn in it is about soup. Brother Tam had priorities. {if equipped: -5 Health, -12 armor, +7 mana, +10 spell power} | Corpse-Candle (unique, level 98, amulet): Whatever you kill bursts, doing 19 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +5 spell power, +17 Health, A stub of grave-wax on a chain. It lights itself. {if equipped: -4 Health, +5 spell power} | Keeper's Ring of Keys (unique, level 97, ring): +47% chance of magic or better gear, +13% XP earned, +19 Health, Eleven keys on a band, and none of them fit anything you've found yet. {if equipped: -2 Health, -4 spell power} | Keeper's Ring of Keys (unique, level 97, ring): +47% chance of magic or better gear, +13% XP earned, +19 Health, Eleven keys on a band, and none of them fit anything you've found yet. {if equipped: -2 Health, -4 spell power} | Gravel Choir (unique, level 97, weapon): 15–46 damage, two-handed, Every weapon hit carries on into another enemy next to you, for half, +3 weapon damage, +23 Health, It hums when it swings, and hums lower when it hits two at once. {if equipped: +10.5 damage, -21 Health, -12 armor, -4 spell power} | Cobbler's Last Hope (unique, level 96, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +17 Health, Somebody walked out of the Warren in these. Nobody else did. {if equipped: -3 Health, -5 armor} | Gloves of the Long Grudge (unique, level 96, gloves): Your hits do 40% more damage while you're under half Health, +4 weapon damage, +23 Health, +2% crit chance, They remember every hit you've taken, and they want a word about it. {if equipped: +1 damage, +2 Health, -4 spell power} | Martyr's Shroud (unique, level 94, chest): Once a turn, gain 22 Guard when you're hit without any, +41 Health, Healing is 10% stronger, +4 armor, Stitched from a saint's robes. It looks after whoever's inside it, whether they deserve it or not. {if equipped: +18 Health, -4 armor, -7 mana, -5 spell power} | Pilgrim's Crook (unique, level 88, weapon): 3–5 damage, two-handed, Heal 9 Health each time you kill something, Healing is 15% stronger, +18 Health, +11 spell power, +20% spell damage, +2 mana each time you kill something, It's bent at the top for catching lost sheep, and lost people. {if equipped: -19 damage, -26 Health, -12 armor, +7 spell power} | Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power {if equipped: -3 damage, -5 Health, -1 spell power} | The Captain's Tricorn (unique, level 18, helmet): When you dodge, your next hit is a critical one, +4% dodge, +10% gold found, +8 Health, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. {if equipped: -22 Health, -5 armor} (and 24 more, lower level)
... 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 95 | 96 | 97 | 98 | 99 | 102 | 102 | 99 | 98 | 97 | 97 | 97 | 96 | 96 | 96 | 98 | 95 | 97 | 95 | 96 | 94 | 94 | 93 | 95 | 93 | 93 | 93 | 87 | 87 | 18 | 18 | 97 | 97 | 94 | 94 | 94 | 94 | 93 | 93 | 94 | 90 | 89 | 90 | 88 | 88 | 89 | 87 | 87 | 85 | 97 | 97 | 95 | 97 | 94 | 94 | 94 | 93 | 95 | 93 | 95 | 92 | 92 | 92 | 91 | 91 | 92 | 90 | 92 | 89 | 90 | 88 | 87 | 89 | 86 | 86 | 86 | 88 | 86 | 86 | 85 | 85 | 85 | 97 | 97 | 97 | 94 | 96 | 93 | 95 | 93 | 92 | 92 | 91 | 93 | 92 | 90 | 92 | 90 | 89 | 88 | 88 | 87 | 86 | 86 | 97 | 97 | 95 | 95 | 96 | 94 | 92 | 94 | 91 | 92 | 92 | 91 | 91 | 89 | 87 | 88 | 97 | 97 | 95 | 94 | 94 | 93 | 93 | 95 | 95 | 93 | 92 | 92 | 92 | 92 | 89 | 89 | 89 | 89 | 86 | 88 | 88 | 86 | 85 | 97 | 97 | 95 | 94 | 94 | 96 | 93 | 95 | 93 | 95 | 93 | 93 | 94 | 94 | 92 | 92 | 94 | 91 | 91 | 93 | 90 | 90 | 90 | 89 | 89 | 88 | 97 | 97 | 95 | 96 | 94 | 94 | 94 | 94 | 94 | 95 | 93 | 95 | 95 | 92 | 92 | 93 | 90 | 92 | 90 | 90 | 92 | 91 | 91 | 88 | 89 | 87 | 85 | 97 | 95 | 94 | 96 | 95 | 92 | 92 | 94 | 91 | 91 | 91 | 90 | 92 | 92 | 88 | 90 | 87 | 87 | 87 | 89 | 88 | 85 | 95 | 97 | 97 | 97 | 95 | 95 | 94 | 96 | 94 | 93 | 93 | 92 | 94 | 92 | 94 | 93 | 90 | 90 | 92 | 91 | 87 | 86 | 88 | 86 | 85 | 85 | 97 | 97 | 95 | 95 | 95 | 94 | 93 | 92 | 92 | 94 | 93 | 91 | 90 | 91 | 91 | 90 | 89 | 89 | 85 | 85 | 97 | 97 | 97 | 97 | 96 | 94 | 94 | 94 | 95 | 93 | 92 | 92 | 92 | 91 | 93 | 91 | 90 | 90 | 90 | 90 | 92 | 89 | 89 | 89 | 87 | 86 | 97 | 97 | 97 | 94 | 94 | 95 | 93 | 93 | 91 | 90 | 89 | 91 | 89 | 88 | 86 | 86 | 88 | 86 | 85 | 95 | 97 | 97 | 95 | 94 | 94 | 91 | 90 | 90 | 89 | 88 | 88 | 88 | 88 | 97 | 97 | 97 | 95 | 95 | 94 | 94 | 96 | 94 | 95 | 93 | 92 | 94 | 91 | 91 | 88 | 88 | 90
... | 87 | 87 | 97 | 97 | 97 | 97 | 96 | 94 | 93 | 93 | 94 | 92 | 91 | 91 | 90 | 90 | 89 | 91 | 89 | 89 | 87 | 88 | 88 | 97 | 97 | 96 | 94 | 96 | 93 | 93 | 91 | 93 | 90 | 92 | 92 | 89 | 91 | 90 | 88 | 90 | 88 | 89 | 87 | 97 | 97 | 95 | 95 | 96 | 94 | 93 | 91 | 92 | 89 | 89 | 88 | 88 | 89 | 87 | 89 | 87 | 89 | 89 | 95 | 97 | 97 | 95 | 95 | 94 | 94 | 93 | 93 | 93 | 92 | 93 | 93 | 91 | 90 | 89 | 89 | 89 | 90 | 88 | 88 | 90 | 90 | 89 | 87 | 88 | 88 | 97 | 97 | 95 | 95 | 94 | 95 | 93 | 91 | 91 | 91 | 91 | 90 | 90 | 90 | 89 | 89 | 88 | 88 | 87 | 97 | 97 | 95 | 95 | 97 | 95 | 94 | 94 | 93 | 93 | 92 | 92 | 92 | 92 | 91 | 91 | 90 | 90 | 92 | 88 | 89 | 88 | 88 | 97 | 97 | 95 | 94 | 96 | 95 | 93 | 93 | 92 | 94 | 92 | 92 | 91 | 88 | 88 | 89 | 97 | 96 | 94 | 97 | 95 | 92 | 97 | 87 | 87 | 87 | 62 | 62 | 62 | 62 | 62 | 62 | 62
Millbrook | Biscuit | 63800 gold | Character level 100 | Menu O | Save slots
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Creel and trophies, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 71 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 86 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 416 Rime, 23 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Menu O
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Escape; wear Mire Mother's Locket; wear Cinderlash; wear Hedge Knight's Buckler; wear Ram's Brow; wear Martyr's Shroud; wear Cobbler's Last Hope; enter delve 181; idle"
```

```text
Call 11 of 85, run 2 of 40, about 0.4 hours played
You equip Mire Mother's Locket (level 98) instead of Biscuit's Amulet.
You equip Cinderlash (level 98) instead of Bright Mace.
You equip Hedge Knight's Buckler (level 97) instead of Gallows Buckler.
You equip Ram's Brow (level 97) instead of Raven Leather Cap.
You equip Martyr's Shroud (level 94) instead of Weathered Chain Shirt.
You equip Cobbler's Last Hope (level 96) instead of Wayward Boots.
You fell on floor 215 of the Delve (A Bodyguard got you), so the run is over: 821 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 215 of the Delve (An Initiate got you), so the run is over: 837 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 215. 5,173 gold, 1,497,452 XP and 53 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | An Initiate got you | From floor 181 down to floor 215, which is level 108 | Your deepest is floor 215. | Kept 707,381 experience and 174 of 349 gold | Lost everything else you found since the last landing | Already up in the bucket: 2,367 gold and 26 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | The Tollkeeper | Moonlit Boots | Grim Mace | Pale Staff | Restless Boots | Spiteful Bow | Jerkin of Precision | Maul of the Fox | Tome of the Fox | Sharp Gloves | Bow of Precision | and 15 more | What did the work | Damage Magic Missile 49%, Your weapon 24%, Gear 17%, Spell Echo 7%, Burning 2% | Healing Mend 88%, Stairs 7%, Potions 5% | Mana Getting hit 94%, Stairs 4%, Potions 1%, Arcane Feedback 1% | Hits taken by Guard 68%, you 32% | Hurt most by Initiate 9%, Fire Beetle 9%, Rotwood Treant 9% | Never used Iron Strike (not enough mana), Arcane Blast (not enough mana)
BUTTONS: [1] Back to town
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Baseline Warrior/Mage/Priest from 181: fell on 215 both trips. The Mage did the hitting (Magic Missile 49%), Priest did the healing, Warrior mostly fed mana by being hit. Iron Strike and Arcane Blast never fired - not enough mana.; go Training hall; press Take Warrior out; press Priest 96; press Take Priest out; press Mage 96; press Take Mage out; press Druid 96; more"
```

```text
Call 12 of 85, run 2 of 40, about 0.4 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 98 | ✕ | Slot 2 | Priest 98 | ✕ | Slot 3 | Mage 98 | ✕ | Classes | Ability bar | Talents and builds | Last run | Talents · 0 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Mage tree · 18 points Reset | Tier 1 | Focus | 2 / 3 | Magic Missile does 1 more damage per rank. (+2 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 3 / 3 | Arcane Blast does 1 more damage per rank. (+3 damage total) | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Yours | Whe ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 98 [4] ✕ [5] Slot 2 Priest 98 [6] ✕ [7] Slot 3 Mage 98 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Last run [13] Reset all [14] Adventurer [15] Warrior [16] Priest [17] Mage* [18] Reset [19] − (Focus) [20] − (Deep Reserves) [21] − (Arcane Mind) [22] − (Blastcraft) [23] − (Studious) [24] − (Wellspring) [25] − (Thrift) [26] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [27] Delete [28] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [29] Delete [30] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [31] Delete [32] Build name [33] Save
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Last run; more"
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Classes; press ✕; press ✕; press ✕; press Druid 96"
```

```text
Call 13 of 85, run 2 of 40, about 0.4 hours played
...n a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 3 / 3 | +5 max mana per rank. (+15 max mana total) | + | − | Spell Echo | Yours | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 1 / 3 | Arcane Blast costs 1 less mana per rank. (1 less mana total) | + | − | Spellblade | Yours | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Yours | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 98 | ✕ | Slot 2 | Priest 98 | ✕ | Slot 3 | Mage 98 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 215. You fell. | Damage 60,708 | Magic Missile | 29,944 · 49% | Your weapon | 14,806 · 24% | Gear | 10,573 · 17% | Spell Echo | 4,313 · 7% | Burning | 1,072 · 2% | Healing 27,183 | Mend | 23,954 · 88% | Stairs | 1,889 · 7% | Potions | 1,340 · 5% | Mana 5,429 | Getting hit | 5,109 · 94% | Stairs | 234 · 4% | Potions | 55 · 1% | Arcane Feedback | 31 · 1% | Hits taken by 47,270 | Guard | 32,137 · 68% | You | 15,133 · 32% | Hurt most by 15,133 | Initiate | 1,389 · 9% | Fire Beetle | 1,368 · 9% | Rotwood Treant | 1,335 · 9% | Fallen Knight | 1,214 · 8% | Vault Guardian | 1,045 · 7% | Ghoul | 916 · 6% | Slag Golem | 819 · 5% | Ash Cultist | 725 · 5% | Patron's Keeper | 718 · 5% | Frost Wolf | 699 · 5% | Ice Archer | 650 · 4% | Ashen Marshal | 624 · 4% | Skeleton | 492 · 3% | Animated Armor | 479 · 3% | Storm Warden | 306 · 2% | Crossbowman | 300 · 2% | Sewer Rat | 296 · 2% | Bandit Thug | 257 · 2% | Kobold Slinger | 240 · 2% | Hollow Abbot | 226 · 1% | Drowned | 204 · 1% | Crow | 117 · 1% | Cutpurse | 111 · 1% | Gargoyle | 111 · 1% ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 98 [4] ✕ [5] Slot 2 Priest 98 [6] ✕ [7] Slot 3 Mage 98 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

```text
Call 14 of 85, run 2 of 40, about 0.4 hours played
Training hall | Character level 100 | 30 talent points to spend | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 4 | Talents and builds 30 | Last run | Classes | Adventurer 100POINTS4 FOR YOUR BAR | always | Warrior 98 | Pyromancer 96 | Mage 98 | Priest 98 | Druid 96 | Rogue 96 | Paladin 96 | Necromancer 96 | Esotericist 96 | Ranger 96 | Apothecary 96 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Druid in slot 1 | Druid 96 | 0 of 213,917 XP | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush to hide in. You bring it for one or two of those, not all of them. It suits anyone who fights from a distance. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +7 Health | +2 mana | +1 spell power | Entangle 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can st ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Classes* [4] Ability bar 4 [5] Talents and builds 30 [6] Last run [7] Adventurer 100POINTS4 FOR YOUR BAR always [8] Warrior 98 [9] Pyromancer 96 [10] Mage 98 [11] Priest 98 [12] Druid 96* [13] Rogue 96 [14] Paladin 96 [15] Necromancer 96 [16] Esotericist 96 [17] Ranger 96 [18] Apothecary 96 [19] Put Druid in slot 1
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Put Druid in; more; press Rogue 96; press Put Rogue in; more; press Necromancer 96; press Put Necromancer in; more"
```

```text
Call 15 of 85, run 2 of 40, about 0.4 hours played
...ill shoot. | Call Wolf 6 mana · 20 turn cooldown | A wolf comes to fight beside you for 12 turns, or until it dies. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Thornskin 5 mana · 12 turn cooldown | For 6 turns, anything that hits you up close takes 3 damage, plus your spell power. | Thorns 3 | Overgrowth 6 mana · 15 turn cooldown | Brush grows over the open ground around you, 5x5, for 10 turns. Nobody can see through it, archers included, but anyone can walk through. | STILL TO COME | Grove Guardian from a quest
That was all of it.
That was all of it.
Training hall | Character level 100 | 30 talent points to spend | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Necromancer 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Classes | Adventurer 100POINTS | always | Warrior 98 | Pyromancer 96 | Mage 98 | Priest 98 | Druid 96POINTS | slot 1 | Rogue 96POINTS | slot 2 | Paladin 96 | Necromancer 96POINTS | slot 3 | Esotericist 96 | Ranger 96 | Apothecary 96 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Necromancer out | Necromancer 96 | 0 of 213,917 XP | Turns every fight into a bigger one, on your side. Needs things to die first, so bring a class that kills them. | Passive: Enemies that die within 4 tiles of you leave a corpse for 15 turns, for your abilities to raise or blow up. | Stat growth | +2 spell power | +3 mana | Raise Dead 4 mana · no cooldown | Raise a Skeleton from a corpse up to 5 tiles away. It fights beside you for 20 turns, or until it dies. You can have 2 at once; raising another lets the oldest go. | Skeleton: 92 Health, bites for 24–40 | Bone Spear Spell 3 mana · no cooldown | A spear of bone that goes through every enemy in a line, up t ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Necromancer 96 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 30 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 98 [15] Pyromancer 96 [16] Mage 98 [17] Priest 98 [18] Druid 96POINTS slot 1 [19] Rogue 96POINTS slot 2 [20] Paladin 96 [21] Necromancer 96POINTS slot 3* [22] Esotericist 96 [23] Ranger 96 [24] Apothecary 96 [25] Take Necromancer out
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Ability bar; more; press Talents and builds; press Druid; more; more"
```

```text
Call 16 of 85, run 2 of 40, about 0.4 hours played
...o 5 tiles. | Damage 21–23 (4–6 base, +16 spell power, +5% spell damage) | Corpse Explosion Spell 4 mana · 4 turn cooldown | Blow up a corpse up to 6 tiles away, whichever has the most enemies around it. Every enemy in the 3x3 blast gets hit, and your summons are safe. | Damage 22–25 (5–8 base, +16 spell power, +5% spell damage) | Army of the Dead 10 mana · 30 turn cooldown | Every corpse you can see gets up as a Skeleton for 10 turns. They don't count toward Raise Dead's limit. | STILL TO COME | Bone Golem from a quest
That was all of it.
That was all of it.
Training hall | Character level 100 | 30 talent points to spend | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Necromancer 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Spen ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Necromancer 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS* [16] Rogue POINTS [17] Necromancer POINTS [18] + (Barkhide) [19] + (Wild Heart) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Classes; press Rogue 96; more; press Ability bar"
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Talents and builds; press Rogue; more; more; press Necromancer; more; more"
```

```text
Call 17 of 85, run 2 of 40, about 0.4 hours played
...d 9 more points above | Thicket | 0 / 3 | Overgrowth lasts 3 turns longer per rank. | + | − | Rootwise | 0 / 3 | Rooted enemies take 5% more damage from you per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Call Wolf comes back 3 turns sooner per rank. | + | − | Alpha | Milestone | Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Creeping Roots | 0 / 3 | Entangle's roots hold 1 turn longer per rank. | + | − | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Hidden Paths | Milestone | While you stand in Overgrowth, enemies that can't see you lose track of you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 30 talent points to spend | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Necromancer 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Entangle | 3 mp | ✕ | 2 | Call Wolf | 6 mp | ✕ | 3 | Thornskin | 5 mp | ✕ | 4 | Overgrowth | 6 mp | ✕ | 5 | Backstab | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Druid | 1 Entangle 3 mp | 2 Call Wolf 6 mp | 3 Thornskin 5 mp | 4 Overgrowth 6 mp | Rogue | 5 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Necromancer | + Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Necromancer 96 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Entangle 3 mp [23] 2 Call Wolf 6 mp [24] 3 Thornskin 5 mp [25] 4 Overgrowth 6 mp [26] 5 Backstab 2 mp [27] + Shadowstep 3 mp [28] + Mark for Death 3 mp [29] + Killing Spree 6 mp [30] + Raise Dead 4 mp [31] + Bone Spear 3 mp [32] + Corpse Explosion 4 mp [33] + Army of the Dead 10 mp
```

```text
Call 18 of 85, run 2 of 40, about 0.4 hours played
That was all of it.
That was all of it.
That was all of it.
That was all of it.
Training hall | Character level 100 | 30 talent points to spend | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Necromancer 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart, it bu ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Necromancer 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Rogue POINTS [17] Necromancer POINTS* [18] + (Dark Pact) [19] + (Grave Dust) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Druid; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); look"
```

```text
Call 19 of 85, run 2 of 40, about 0.4 hours played
Training hall | Character level 100 | 21 talent points to spend | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Necromancer 96 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Talents · 21 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Druid tree · 9 points Reset | Tier 1 | Barkhide | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Thick Fur | 3 / 3 | Your wolf has 50% more Health per rank. (150% more total) | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Yours | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Sharp Fangs | 3 / 3 | Your wolf bites 20% harder per rank. (60% harder total) | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Yours | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Th ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Necromancer 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 21* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS* [16] Rogue POINTS [17] Necromancer POINTS [18] Reset [19] + (Wild Heart) [20] + (Wild Stride) [21] − (Sharp Fangs) [22] + (Briars) [23] + (Thicket) [24] + (Rootwise) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Build name [32] Save
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Rootwise); press + (Rootwise); press + (Rootwise); press Necromancer; press + (Dark Pact); press + (Dark Pact); press + (Dark Pact); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sharp Bones); press + (Sharp Bones); press + (Sharp Bones); press Rogue"
```

```text
Call 20 of 85, run 2 of 40, about 0.4 hours played
Training hall | Character level 100 | 9 talent points to spend | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Necromancer 96 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Necromancer POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy tha ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Necromancer 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Rogue POINTS* [17] Necromancer POINTS [18] + (Sharp Edges) [19] + (Ruthless) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); press + (Opportunist); press + (Opportunist); press + (Opportunist); press + (Serrated); press + (Serrated); press + (Serrated); press Ability bar; press 3 Thornskin; press 4 Overgrowth; press 1 Entangle; press + Raise Dead; press + Corpse Explosion; press + Catch Breath; key Escape; wear Corpse-Candle; enter delve 181; idle"
```

```text
Call 21 of 85, run 2 of 40, about 0.4 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 100 | 68973 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Necromancer 96 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Raise Dead | 4 mp | ✕ | 2 | Call Wolf | 6 mp | ✕ | 3 | Corpse Explosion | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Backstab | 1 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Druid | + Entangle 3 mp | 2 Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Rogue | 5 Backstab 1 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Necromancer | 1 Raise Dead 4 mp | + Bone Spear 3 mp | 3 Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Ambush comes free with it: Shadowstep dazes the enemy you step behind for 1 turn.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Necromancer 96 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Entangle 3 mp [23] 2 Call Wolf 6 mp [24] + Thornskin 5 mp [25] + Overgrowth 6 mp [26] 5 Backstab 1 mp [27] + Shadowstep 3 mp [28] + Mark for Death 3 mp [29] + Killing Spree 6 mp [30] 1 Raise Dead 4 mp [31] + Bone Spear 3 mp [32] 3 Corpse Explosion 4 mp [33] + Army of the Dead 10 mp
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Escape; wear Corpse-Candle; enter delve 181; idle"
```

```text
Call 22 of 85, run 4 of 40, about 0.6 hours played
You equip Corpse-Candle (level 98) instead of Mire Mother's Locket.
You read an Escape Scroll, so the run is over: 448 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 205 of the Delve (A Vault Guardian got you), so the run is over: 554 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 205. 3,660 gold, 727,364 XP and 23 items. Gained 4 Cold Stores, 2 Peat, 1 Contraband. Used 4 Rime. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Vault Guardian got you | From floor 181 down to floor 205, which is level 103 | Your deepest is floor 215. | Kept 342,731 experience and 225 of 451 gold | Kept your best find: Porcupine Targe | Lost everything else you found since the last landing | Already up in the bucket: 1,538 gold and 9 items | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Sharp Mace | Winter Jerkin | Lucky Maul | Buckler of the Mind | Chain Shirt of the Fox | Boots of Vigor | Leather Cap of Vigor | Sharp Gloves | Greataxe of Vigor | What did the work | Damage Backstab 38%, Gear 26%, Skeleton 25%, Wolf 6%, Burning 4% | Healing Stairs 69%, Potions 31% | Mana Kills 50%, Catch Breath 29%, Critical hits 18%, Stairs 2%, Potions 1% | Hits taken by Guard 43%, you 27%, Wolf 16%, Skeleton 15% | Hurt most by Initiate 12%, Vault Guardian 9%, Storm Warden 7%
BUTTONS: [1] Back to town
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Druid/Rogue/Necro: no healing anywhere - healing was 69% stairs, 31% potions, so it fell at 205 (baseline 215). Backstab did 38%, skeletons 25%, the wolf 6%; Corpse Explosion never showed on the damage list. Fixing: Bandage in, Pilgrim's Crook for heal-on-kill.; go Training hall; press Ability bar; press 3 Corpse Explosion; press + Bandage; key Escape; wear Pilgrim's Crook; enter delve 181; idle"
```

```text
Call 23 of 85, run 6 of 40, about 0.8 hours played
Noted.
You equip Pilgrim's Crook (level 88) instead of Cinderlash. It needs both hands, so Hedge Knight's Buckler has come off.
You fell on floor 191 of the Delve (A Fallen Knight got you), so the run is over: 137 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 192 of the Delve (A Hollow Seer got you), so the run is over: 230 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 192. 1,639 gold, 168,457 XP and 15 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Hollow Seer got you | From floor 181 down to floor 192, which is level 96 | Your deepest is floor 215. | Kept 111,221 experience and 65 of 130 gold | Lost everything else you found since the last landing | Already up in the bucket: 717 gold and 8 items | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Gilded Amulet | Staff of Embers | Heart of the Hollow | Boots of Embers | Ring of the Mind | Sharp Short Sword | Tome of Embers | Forgemaster's Maul | What did the work | Damage Skeleton 29%, Backstab 27%, Wolf 20%, Gear 20%, Bleeding 3% | Healing Bandage 61%, Potions 24%, Gear 15% | Mana Kills 67%, Critical hits 16%, Catch Breath 15%, Stairs 1% | Hits taken by Guard 39%, you 36%, Wolf 21%, Skeleton 4% | Hurt most by Hollow Seer 49%, Fallen Knight 8%, Storm Elemental 7%
BUTTONS: [1] Back to town
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Mistake: Pilgrim's Crook made DRN much worse (192 vs 205) - 3-5 damage kills Backstab, and losing the buckler hurt. Crook reads great but only for a pure caster. Back to Cinderlash + buckler, keeping Bandage.; wear Cinderlash; wear Hedge Knight's Buckler; enter delve 181; idle"
```

```text
Call 24 of 85, run 8 of 40, about 1.1 hours played
Noted.
You equip Cinderlash (level 98) instead of Pilgrim's Crook.
You equip Hedge Knight's Buckler (level 97).
You fell on floor 220 of the Delve (The Storm Warden got you), so the run is over: 1000 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 217 of the Delve (A Crossbowman got you), so the run is over: 771 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 220. 5,778 gold, 1,795,856 XP and 49 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Crossbowman got you | From floor 181 down to floor 217, which is level 109 | Your deepest is floor 220. | Kept 922,445 experience and 303 of 607 gold | Kept your best find: Quiet Boots | Lost everything else you found since the last landing | Already up in the bucket: 2,535 gold and 23 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Grim Boots | Wayward Boots | Midnight Gloves | Honest Tome | Winter Mace | Storm Jerkin | Moonlit Staff | Chain Shirt of Embers | Gloves of Vigor | Leather Cap of Precision | Buckler of Embers | and 12 more | What did the work | Damage Backstab 35%, Skeleton 27%, Gear 22%, Wolf 8%, Burning 5% | Healing Bandage 84%, Potions 13%, Stairs 3% | Mana Kills 60%, Catch Breath 19%, Critical hits 16%, Potions 3%, Stairs 3% | Hits taken by you 34%, Guard 33%, Wolf 17%, Skeleton 16% | Hurt most by Ash Cultist 16%, Crossbowman 8%, Fallen Knight 7%
BUTTONS: [1] Back to town
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say DRN with Cinderlash + Bandage: 220 and 217, past the Warrior/Mage/Priest 215. Healing was Bandage 84% - the Adventurer button was the healer. Rogue did the work, skeletons soaked hits, wolf was extra.; go Training hall; press Classes; press 8; press Priest 98; press Put Priest in; more"
```

```text
Call 25 of 85, run 8 of 40, about 1.1 hours played
Noted.
That was all of it.
Training hall | Character level 100 | 9 talent points to spend | 80050 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 99 | ✕ | Slot 2 | Rogue 99 | ✕ | Slot 3 | Priest 98 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Classes | Adventurer 100POINTS | always | Warrior 98 | Pyromancer 96 | Mage 98 | Priest 98POINTS | slot 3 | Druid 99POINTS | slot 1 | Rogue 99POINTS | slot 2 | Paladin 96 | Necromancer 99 | Esotericist 96 | Ranger 96 | Apothecary 96 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Priest out | Priest 98 | 98,469 of 258,839 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | +3 mana | +1 spell power | Mend ON YOUR BAR 5 mana · no cooldown | Heal 8 Health, plus your spell power. | Heals 36 (8 base, +20 spell power, +30% healing) | Blessing 5 mana · 8 turn cooldown | Gain 8 Guard, plus your spell power. Guard takes hits before your Health does. | Guard 28 (8 base, +20 spell power) | Guardian Spirit 7 mana · 25 turn cooldown  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 99 [4] ✕ [5] Slot 2 Rogue 99 [6] ✕ [7] Slot 3 Priest 98 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 9 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 98 [15] Pyromancer 96 [16] Mage 98 [17] Priest 98POINTS slot 3* [18] Druid 99POINTS slot 1 [19] Rogue 99POINTS slot 2 [20] Paladin 96 [21] Necromancer 99 [22] Esotericist 96 [23] Ranger 96 [24] Apothecary 96 [25] Take Priest out
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Talents and builds; press Priest; more; more"
```

```text
Call 26 of 85, run 8 of 40, about 1.1 hours played
...| For 10 turns, a hit that would kill you heals you to half your Health instead. | Radiance 8 mana · 6 turn cooldown | Heal 6 Health, plus 3 for each enemy within 2 tiles. They're dazed for 1 turn. | Heals 34 (6 base, +20 spell power, +30% healing) | Consecrate 8 mana · 10 turn cooldown | Bless the 3x3 patch of ground around you for 5 turns. Any enemy standing on it takes 3 holy damage a turn, plus your spell power.
That was all of it.
Training hall | Character level 100 | 9 talent points to spend | 80050 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 99 | ✕ | Slot 2 | Rogue 99 | ✕ | Slot 3 | Priest 98 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Rogue POINTS | Priest POINTS | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing cost 1 le ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 99 [4] ✕ [5] Slot 2 Rogue 99 [6] ✕ [7] Slot 3 Priest 98 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Rogue POINTS [17] Priest POINTS* [18] + (Greater Mend) [19] + (Devotion) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Devotion); press + (Devotion); press + (Devotion); press + (Renewal); press + (Renewal); press + (Renewal); press + (Deep Mend); press + (Deep Mend); press + (Deep Mend); press Ability bar; press + Mend; look"
```

```text
Call 27 of 85, run 8 of 40, about 1.1 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 80050 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 99 | ✕ | Slot 2 | Rogue 99 | ✕ | Slot 3 | Priest 98 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Call Wolf | 6 mp | ✕ | 3 | Bandage | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Backstab | 1 mp | ✕ | Adventurer | + Throw Rock 2 mp | 3 Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Druid | + Entangle 3 mp | 2 Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Rogue | 5 Backstab 1 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Lifebond comes free with it: Your spells heal you for 20% of the damage they deal, from any class.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 99 [4] ✕ [5] Slot 2 Rogue 99 [6] ✕ [7] Slot 3 Priest 98 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] 3 Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Entangle 3 mp [23] 2 Call Wolf 6 mp [24] + Thornskin 5 mp [25] + Overgrowth 6 mp [26] 5 Backstab 1 mp [27] + Shadowstep 3 mp [28] + Mark for Death 3 mp [29] + Killing Spree 6 mp [30] 1 Mend 4 mp [31] + Blessing 4 mp [32] + Guardian Spirit 7 mp [33] + Radiance 8 mp [34] + Consecrate 8 mp
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press 3 Bandage; press + Guardian Spirit; press 4 Catch Breath; press + Killing Spree; key Escape; wear Mire Mother's Locket; enter delve 181; idle"
```

```text
Call 28 of 85, run 10 of 40, about 1.4 hours played
You equip Mire Mother's Locket (level 98) instead of Corpse-Candle.
You fell on floor 214 of the Delve (A Storm Elemental got you), so the run is over: 642 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 210 of the Delve (A Drowned got you), so the run is over: 671 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 214. 4,922 gold, 1,212,933 XP and 45 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Drowned got you | From floor 181 down to floor 210, which is level 105 | Your deepest is floor 220. | Kept 517,690 experience and 469 of 938 gold | Kept your best find: Raven Boots | Lost everything else you found since the last landing | Already up in the bucket: 1,615 gold and 16 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Restless Mace | Lucky Boots | Quiet Buckler | Quiet Gloves | Bitter Hand Axe | Leather Cap of the Scholar | Bow of Embers | Sharp Greataxe | Hand Axe of Precision | Amulet of Precision | Greataxe of Vigor | and 5 more | What did the work | Damage Backstab 53%, Gear 19%, Wolf 15%, Burning 6%, Your weapon 6% | Healing Mend 62%, Kills 17%, Stairs 13%, Potions 8% | Mana Kills 78%, Critical hits 19%, Potions 2%, Stairs 1% | Hits taken by Guard 45%, Wolf 32%, you 22% | Hurt most by Ash Cultist 12%, Slag Golem 11%, Storm Elemental 9%
BUTTONS: [1] Back to town
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Priest/Druid/Rogue: 214 and 210. Backstab 53% did the work; Priest healed (Mend 62%); wolf soaked a third of hits, so Druid was the tank; fine, about level with the baseline.; go Training hall; press Classes; press 8; press 4; press Warrior 98; press Put Warrior in; press Necromancer 99; press Put Necromancer in; press Talents and builds; press Warrior; press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm)"
```

```text
Call 29 of 85, run 10 of 40, about 1.4 hours played
Noted.
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 100 | 17 talent points to spend | 84972 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Warrior 98 | ✕ | Slot 3 | Necromancer 99 | ✕ | Classes | Ability bar | Talents and builds 17 | Last run | Talents · 17 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Warrior POINTS | Necromancer POINTS | Warrior tree · 4 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 1 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. (+1 mana total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 2 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Warrior 98 [6] ✕ [7] Slot 3 Necromancer 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 17* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Warrior POINTS* [17] Necromancer POINTS [18] Reset [19] + (Heavy Blows) [20] + (Rallying Cry) [21] + (Battle Rhythm) [22] − (Battle Rhythm) [23] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [24] Delete [25] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [26] Delete [27] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [28] Delete [29] Build name [30] Save
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Battle Rhythm); press + (Battle Rhythm); press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); press Necromancer; press + (Dark Pact); press + (Dark Pact); press + (Dark Pact); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sharp Bones); press + (Sharp Bones); press + (Sharp Bones); look"
```

```text
Call 30 of 85, run 10 of 40, about 1.4 hours played
Training hall | Character level 100 | 3 talent points to spend | 84972 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Warrior 98 | ✕ | Slot 3 | Necromancer 99 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Warrior POINTS | Necromancer POINTS | Necromancer tree · 9 points Reset | Tier 1 | Dark Pact | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Sturdy Bones | 3 / 3 | Your Skeletons have 30% more Health per rank. (90% more total) | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Yours | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Sharp Bones | 3 / 3 | Your Skeletons hit 20% harder per rank. (60% harder total) | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Yours | When one of your Skeletons falls apart, it ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Warrior 98 [6] ✕ [7] Slot 3 Necromancer 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Warrior POINTS [17] Necromancer POINTS* [18] Reset [19] + (Grave Dust) [20] + (Soul Harvest) [21] − (Sharp Bones) [22] + (Splinter) [23] + (Volatile) [24] + (Shallow Graves) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Build name [32] Save
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Soul Harvest); press + (Soul Harvest); press + (Soul Harvest); press Ability bar; look"
```

```text
Call 31 of 85, run 10 of 40, about 1.4 hours played
Training hall | Character level 100 | 84972 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Warrior 98 | ✕ | Slot 3 | Necromancer 99 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | War Cry | 4 mp | ✕ | 3 | Charge | 5 mp | ✕ | 4 | Killing Spree | 6 mp | ✕ | 5 | Backstab | 1 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Rogue | 5 Backstab 1 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | 4 Killing Spree 6 mp | Warrior | 1 Iron Strike 4 mp | 2 War Cry 4 mp | 3 Charge 5 mp | + Cleave 5 mp | Necromancer | + Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Grim Harvest comes free with it: Corpse Explosion heals you 2 for each enemy it hits.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Warrior 98 [6] ✕ [7] Slot 3 Necromancer 99 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Backstab 1 mp [23] + Shadowstep 3 mp [24] + Mark for Death 3 mp [25] 4 Killing Spree 6 mp [26] 1 Iron Strike 4 mp [27] 2 War Cry 4 mp [28] 3 Charge 5 mp [29] + Cleave 5 mp [30] + Raise Dead 4 mp [31] + Bone Spear 3 mp [32] + Corpse Explosion 4 mp [33] + Army of the Dead 10 mp
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press 3 Charge; press + Raise Dead; press 4 Killing Spree; press + Bandage; key Escape; enter delve 181; idle"
```

```text
Call 32 of 85, run 12 of 40, about 1.8 hours played
You fell on floor 215 of the Delve (A Hollow Seer got you), so the run is over: 628 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 215 of the Delve (A Bog Witch got you), so the run is over: 689 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 215. 5,750 gold, 1,521,276 XP and 47 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Bog Witch got you | From floor 181 down to floor 215, which is level 108 | Your deepest is floor 220. | Kept 838,236 experience and 287 of 574 gold | Kept your best find: Staff of Embers | Lost everything else you found since the last landing | Already up in the bucket: 2,671 gold and 24 items | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Featherstep Boots | Ashen Bow | Weathered Short Sword | Solemn Mace | Moonlit Amulet | Dusk Buckler | Honest Gloves | Solemn Tome | Wayward Leather Cap | Amulet of Fortune | Buckler of the Mind | and 13 more | What did the work | Damage Skeleton 46%, Iron Strike 20%, Backstab 17%, Gear 13%, Burning 4% | Healing Bandage 55%, Kills 23%, Potions 12%, Stairs 10% | Mana Kills 56%, Getting hit 30%, Critical hits 11%, Potions 2%, Stairs 1% | Hits taken by Guard 51%, Skeleton 27%, you 22% | Hurt most by Initiate 23%, Bog Witch 21%, Storm Elemental 16%
BUTTONS: [1] Back to town
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Warrior/Rogue/Necro: 215 both trips. Skeletons did 46% and soaked a quarter of hits, Iron Strike 20%. Warrior was the glue (mana from hits, Guard). Raise Dead + Rogue kills is a real pair. No healer and Bandage was fine.; go Training hall; press Classes; press 8; press 6; press Priest 98; press Put Priest in; press Apothecary 96; press Put Apothecary in; press Ability bar; more"
```

```text
Call 33 of 85, run 12 of 40, about 1.8 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 21 talent points to spend | 90722 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 21 | Last run | Classes | Adventurer 100POINTS3 FOR YOUR BAR | always | Warrior 100 | Pyromancer 96 | Mage 98 | Priest 99 | Druid 100 | Rogue 100POINTS3 FOR YOUR BAR | slot 1 | Paladin 96 | Necromancer 100 | Esotericist 96 | Ranger 96 | Apothecary 96 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Necromancer in slot 2 | Necromancer 100 | Max level | Turns every fight into a bigger one, on your side. Needs things to die first, so bring a class that kills them. | Passive: Enemies that die within 4 tiles of you leave a corpse for 15 turns, for your abilities to raise or blow up. | Stat growth | +2 spell power | +3 mana | Raise Dead 4 mana · no cooldown | Raise a Skeleton from a corpse up to 5 tiles away. It fights beside you for 20 turns, or until it dies. You can have 2 at once; raising another lets the oldest go. | Bone Spear Spell 3 mana · no cooldown | A spear of bone that goes through e ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Classes* [6] Ability bar 3 [7] Talents and builds 21 [8] Last run [9] Adventurer 100POINTS3 FOR YOUR BAR always [10] Warrior 100 [11] Pyromancer 96 [12] Mage 98 [13] Priest 99 [14] Druid 100 [15] Rogue 100POINTS3 FOR YOUR BAR slot 1 [16] Paladin 96 [17] Necromancer 100* [18] Esotericist 96 [19] Ranger 96 [20] Apothecary 96 [21] Put Necromancer in slot 2
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Priest 99; press Put Priest in; press Apothecary 96; press Put Apothecary in; more; press Ability bar"
```

```text
Call 34 of 85, run 12 of 40, about 1.8 hours played
...very enemy in a line, up to 5 tiles. | Damage 4–6, plus your spell power | Corpse Explosion Spell 4 mana · 4 turn cooldown | Blow up a corpse up to 6 tiles away, whichever has the most enemies around it. Every enemy in the 3x3 blast gets hit, and your summons are safe. | Damage 5–8, plus your spell power | Army of the Dead 10 mana · 30 turn cooldown | Every corpse you can see gets up as a Skeleton for 10 turns. They don't count toward Raise Dead's limit. | STILL TO COME | Bone Golem from a quest
Training hall | Character level 100 | 21 talent points to spend | 90722 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Priest 99 | ✕ | Slot 3 | Apothecary 96 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Blessing | 5 mp | ✕ | 3 | Guardian Spirit | 7 mp | ✕ | 4 | Bandage | 3 mp | ✕ | 5 | Backstab | 1 mp | ✕ | Adventurer | + Throw Rock 2 mp | 4 Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Rogue | 5 Backstab 1 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Priest | 1 Mend 5 mp | 2 Blessing 5 mp | 3 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Apothecary | + Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Priest 99 [6] ✕ [7] Slot 3 Apothecary 96 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 21 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] 4 Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Backstab 1 mp [23] + Shadowstep 3 mp [24] + Mark for Death 3 mp [25] + Killing Spree 6 mp [26] 1 Mend 5 mp [27] 2 Blessing 5 mp [28] 3 Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] + Salve 4 mp [32] + Field Brew 6 mp [33] + Acid Flask 6 mp [34] + Panacea 8 mp
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Classes; press Apothecary 96; more; press Talents and builds; press Apothecary; more"
```

```text
Call 35 of 85, run 12 of 40, about 1.8 hours played
That was all of it.
That was all of it.
Training hall | Character level 100 | 21 talent points to spend | 90722 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Priest 99 | ✕ | Slot 3 | Apothecary 96 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Talents · 21 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Priest POINTS | Apothecary POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Spend 9 mor ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Priest 99 [6] ✕ [7] Slot 3 Apothecary 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 21* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Priest POINTS [17] Apothecary POINTS* [18] + (Herbalism) [19] + (Hardy) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Hardy); press + (Hardy); press + (Hardy); press + (Potent); press + (Potent); press + (Potent); press + (Volatile); press + (Volatile); press + (Volatile); press Priest; press + (Devotion); press + (Devotion); press + (Devotion); press + (Renewal); press + (Renewal); press + (Renewal)"
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Deep Mend); press + (Deep Mend); press + (Deep Mend); press Apothecary; look; more"
```

```text
Call 36 of 85, run 12 of 40, about 1.8 hours played
Training hall | Character level 100 | 6 talent points to spend | 90722 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Priest 99 | ✕ | Slot 3 | Apothecary 96 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Priest POINTS | Apothecary POINTS | Priest tree · 6 points Reset | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 3 / 3 | Heal 1 Health per kill, per rank. (3 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Yours | Mend and Blessing cost 1 less ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Priest 99 [6] ✕ [7] Slot 3 Apothecary 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Priest POINTS* [17] Apothecary POINTS [18] Reset [19] + (Greater Mend) [20] + (Shield of Faith) [21] − (Renewal) [22] + (Deep Mend) [23] + (Martyr) [24] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [25] Delete [26] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [27] Delete [28] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [29] Delete [30] Build name [31] Save
```

```text
Call 37 of 85, run 12 of 40, about 1.8 hours played
... mana. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Sanctity | 0 / 3 | +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Milestone | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes half that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save | That opens a new tier, and Serenity comes free with it: Mend and Blessing cost 1 less mana.
Training hall | Character level 100 | 3 talent points to spend | 90722 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Priest 99 | ✕ | Slot 3 | Apothecary 96 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Priest POINTS | Apothecary POINTS | Apothecary tree · 9 points Reset | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Tier 2 | Potent | 3 / 3 | Your potions do 10% more per rank. (30% more total) | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Yours | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Volatile | 3 / 3 | Acid Flask hits 15% harder per rank. (45% harder total) | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Yours | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Measured Dose ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Priest 99 [6] ✕ [7] Slot 3 Apothecary 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Priest POINTS [17] Apothecary POINTS* [18] Reset [19] + (Herbalism) [20] + (Slow Release) [21] − (Volatile) [22] + (Reagents) [23] + (Measured Dose) [24] + (Iron Stomach) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Build name [32] Save
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Measured Dose); press + (Measured Dose); press + (Measured Dose); press Ability bar; press 4 Bandage; press 2 Blessing; press + Acid Flask; press + Field Brew; key Escape; enter delve 181; idle"
```

```text
Call 38 of 85, run 14 of 40, about 2.3 hours played
You fell on floor 226 of the Delve (A Hollow Seer got you), so the run is over: 799 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 222 of the Delve (A Slag Golem got you), so the run is over: 869 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 226. 7,364 gold, 1,625,250 XP and 68 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Slag Golem got you | From floor 181 down to floor 222, which is level 111 | Your deepest is floor 226. | Kept 799,505 experience and 37 of 75 gold | Lost everything else you found since the last landing | Already up in the bucket: 3,599 gold and 35 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Border Boots | Storm Greataxe | Weathered Staff | Weathered Tome | Old Gloves | Wayward Mace | Bright Bow | Gallows Staff | Bright Bow | Staff of Embers | Chain Shirt of Precision | and 24 more | What did the work | Damage Backstab 43%, Acid Flask 17%, Burning 16%, Gear 13%, Your weapon 10% | Healing Mend 42%, Potions 38%, Lifebond 9%, Kills 6%, Stairs 5% | Mana Kills 63%, Critical hits 21%, Potions 14%, Stairs 2% | Hits taken by Guard 52%, you 48% | Hurt most by Slag Golem 21%, Fallen Knight 12%, Hollow Knight 11%
BUTTONS: [1] Back to town
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Priest/Rogue/Apothecary: 226 and 222, best so far. Backstab 43%, Acid Flask 17% plus Burning 16% (Caustic + Cinderlash is a lovely pair), potions 38% of healing thanks to Field Brew. Guard took half the hits.; go Training hall; press Classes; press 8; press 6; press 4; press Mage 98; press Put Mage in; press Druid 100; press Put Druid in; press Ranger 96; press Put Ranger in; press Ability bar"
```

```text
Call 39 of 85, run 14 of 40, about 2.3 hours played
Noted.
Training hall | Character level 100 | 30 talent points to spend | 98086 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 98 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Blink | 4 mp | ✕ | 4 | Mana Shield | 3 mp | ✕ | 5 | Starfall | 14 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | 1 Magic Missile 3 mp | 2 Arcane Blast 7 mp | 3 Blink 4 mp | 4 Mana Shield 3 mp | 5 Starfall 14 mp | Druid | + Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 98 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Magic Missile 3 mp [23] 2 Arcane Blast 7 mp [24] 3 Blink 4 mp [25] 4 Mana Shield 3 mp [26] 5 Starfall 14 mp [27] + Entangle 3 mp [28] + Call Wolf 6 mp [29] + Thornskin 5 mp [30] + Overgrowth 6 mp [31] + Aimed Shot 2 mp [32] + Snare Trap 3 mp [33] + Volley 5 mp [34] + Disengage 3 mp
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Talents and builds; press Mage; press + (Focus); press + (Focus); press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Blastcraft); press + (Blastcraft); press + (Blastcraft); press + (Studious); press + (Studious); press + (Studious)"
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Wellspring); press + (Wellspring); press + (Wellspring); press + (Thrift); press Druid; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press Ranger; more"
```

```text
Call 40 of 85, run 14 of 40, about 2.3 hours played
Training hall | Character level 100 | 16 talent points to spend | 98086 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 98 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 16 | Last run | Talents · 16 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Druid POINTS | Ranger POINTS | Mage tree · 14 points Reset | Tier 1 | Focus | 2 / 3 | Magic Missile does 1 more damage per rank. (+2 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 3 / 3 | Arcane Blast does 1 more damage per rank. (+3 damage total) | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes ba ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 98 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 16* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Druid POINTS [17] Ranger POINTS [18] Reset [19] + (Focus) [20] − (Focus) [21] − (Deep Reserves) [22] − (Arcane Mind) [23] − (Blastcraft) [24] − (Studious) [25] + (Long Blink) [26] + (Far Blink) [27] + (Wellspring) [28] + (Attunement) [29] + (Thrift) [30] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [31] Delete [32] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [33] Delete [34] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [35] Delete [36] Build name [37] Save
```

```text
Call 41 of 85, run 14 of 40, about 2.3 hours played
...ck 1 turn sooner. | + | − | Arcane Feedback | Yours | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Yours | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Yours | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 1 more point above | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 4 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 6 talent points to spend | 98086 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 98 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Druid POINTS | Ranger POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots what it hits  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 98 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Druid POINTS [17] Ranger POINTS* [18] + (Eagle Eye) [19] + (Steady Hand) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); press + (Leathers); press + (Leathers); press + (Leathers); press Ability bar; press 3 Blink; press 4 Mana Shield; press 5 Starfall; press + Aimed Shot; press + Call Wolf; press + Bandage; key Escape; wear Corpse-Candle"
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "enter delve 181; idle"
```

```text
Call 42 of 85, run 14 of 40, about 2.3 hours played
You equip Corpse-Candle (level 98) instead of Mire Mother's Locket.
Millbrook | Biscuit | 98086 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: hand in your 26 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 72 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 88 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 412 Rime, 27 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 43 of 85, run 16 of 40, about 2.5 hours played
You read an Escape Scroll, so the run is over: 393 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 205 of the Delve (The Storm Warden got you), so the run is over: 434 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 205. 3,617 gold, 775,227 XP and 28 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | The Storm Warden got you | From floor 181 down to floor 205, which is level 103 | That's the deepest these classes have got together. | Kept 402,845 experience and 215 of 430 gold | Kept your best find: Chain Shirt of Embers | Lost everything else you found since the last landing | Already up in the bucket: 1,704 gold and 13 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Moonlit Ring | Wayward Bow | Widow's Bow | Maul of the Fox | Bow of the Fox | Tome of Vigor | Maul of Vigor | Short Sword of Precision | Bow of the Fox | Chain Shirt of Precision | Amulet of the Fox | and 2 more | What did the work | Damage Your weapon 57%, Gear 20%, Magic Missile 12%, Spell Echo 4%, Aimed Shot 2% | Healing Potions 43%, Stairs 38%, Bandage 19% | Mana Stairs 58%, Potions 42% | Hits taken by Guard 55%, you 33%, Wolf 12% | Hurt most by Crossbowman 16%, Hollow Seer 16%, Siege Archer 11% | Never used Arcane Blast (not enough mana)
BUTTONS: [1] Back to town
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Mage/Druid/Ranger fell at 205: nobody makes mana. Arcane Blast never fired, my mace did 57%. Ranger and Druid were passengers. Fixing with Pilgrim's Crook (mana on kill) and Catch Breath.; go Training hall; press Ability bar; press Aimed Shot; press + Catch Breath; key Escape; wear Pilgrim's Crook; enter delve 181; idle"
```

```text
Call 44 of 85, run 18 of 40, about 2.8 hours played
Noted.
You equip Pilgrim's Crook (level 88) instead of Cinderlash. It needs both hands, so Hedge Knight's Buckler has come off.
You fell on floor 210 of the Delve (A Hollow Seer got you), so the run is over: 524 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 215 of the Delve (A Storm Elemental got you), so the run is over: 848 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 215. 4,964 gold, 1,123,799 XP and 36 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Storm Elemental got you | From floor 181 down to floor 215, which is level 108 | That's the deepest these classes have got together. | Kept 653,044 experience and 168 of 336 gold | Kept your best find: Short Sword of Precision | Lost everything else you found since the last landing | Already up in the bucket: 2,731 gold and 21 items | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Widow's Mace | Harvest Chain Shirt | Lucky Boots | Hunter's Bow | Pale Maul | Raven Bow | Storm Mace | Winter Staff | Restless Tome | Weathered Hand Axe | Wayward Staff | and 10 more | What did the work | Damage Magic Missile 63%, Gear 23%, Your weapon 10%, Spell Echo 2%, Wolf 2% | Healing Bandage 52%, Potions 29%, Gear 19% | Mana Kills 63%, Catch Breath 24%, Stairs 8%, Potions 4%, Arcane Feedback 1% | Hits taken by you 35%, Wolf 33%, Guard 32% | Hurt most by Initiate 20%, Storm Warden 13%, Ash Cultist 12% | Never used Arcane Blast (Magic Missile always goes first)
BUTTONS: [1] Back to town
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Pilgrim's Crook took Mage/Druid/Ranger from 205 (and an early scroll) to 210 and 215 - a unique that changed a build, loved it. Arcane Blast still never fires because Magic Missile goes first.; go Training hall; press Talents and builds; press Ring Mage Warrior; press Ability bar"
```

```text
Call 45 of 85, run 18 of 40, about 2.8 hours played
Noted.
Training hall | Character level 100 | 2 talent points to spend | 106667 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | 5 Magic Missile 3 mp | + Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Loaded Ring Mage.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 2 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Iron Strike 4 mp [23] + War Cry 4 mp [24] + Charge 5 mp [25] + Cleave 5 mp [26] 1 Mend 4 mp [27] + Blessing 4 mp [28] 2 Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] 5 Magic Missile 3 mp [32] + Arcane Blast 6 mp [33] + Blink 4 mp [34] + Mana Shield 3 mp [35] + Starfall 14 mp
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press ✕; press ✕; press ✕; press ✕; press ✕; press + Arcane Blast; press + Mend; press + Guardian Spirit; press + Iron Strike; press + Catch Breath; key Escape; wear Cinderlash; wear Hedge Knight's Buckler; wear Mire Mother's Locket; enter delve 181; idle"
```

```text
Call 46 of 85, run 18 of 40, about 2.8 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 30 talent points to spend | 106667 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 4 | Talents and builds 30 | Last run | Ability bar · 0 / 5 | 1 | Empty | 2 | Empty | 3 | Empty | 4 | Empty | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Classes [4] Ability bar 4* [5] Talents and builds 30 [6] Last run [7] + Throw Rock 2 mp [8] + Bandage 3 mp [9] + Catch Breath 0 mp [10] + Power Strike 3 mp
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Talents and builds; press Ring Mage Warrior; press Ability bar; press 1 Mend; press 2 Guardian Spirit; press 3 Iron Strike; press 4 Catch Breath; press 5 Magic Missile; press + Arcane Blast; press + Mend; press + Guardian Spirit; press + Iron Strike; press + Catch Breath; look"
```

```text
Call 47 of 85, run 18 of 40, about 2.8 hours played
Training hall | Character level 100 | 2 talent points to spend | 106667 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Ability bar · 5 / 5 | 1 | Arcane Blast | 6 mp | ✕ | 2 | Mend | 4 mp | ✕ | 3 | Guardian Spirit | 7 mp | ✕ | 4 | Iron Strike | 4 mp | ✕ | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 4 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 2 Mend 4 mp | + Blessing 4 mp | 3 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 1 Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Loaded Ring Mage.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 2 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 5 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 4 Iron Strike 4 mp [23] + War Cry 4 mp [24] + Charge 5 mp [25] + Cleave 5 mp [26] 2 Mend 4 mp [27] + Blessing 4 mp [28] 3 Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] + Magic Missile 3 mp [32] 1 Arcane Blast 6 mp [33] + Blink 4 mp [34] + Mana Shield 3 mp [35] + Starfall 14 mp
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Escape; wear Cinderlash; wear Hedge Knight's Buckler; wear Mire Mother's Locket; enter delve 181; idle"
```

```text
Call 48 of 85, run 20 of 40, about 3.3 hours played
You equip Cinderlash (level 98) instead of Pilgrim's Crook.
You equip Hedge Knight's Buckler (level 108). You have another Hedge Knight's Buckler at level 97: say the level to pick that one.
You equip Mire Mother's Locket (level 98) instead of Corpse-Candle.
You fell on floor 227 of the Delve (A Rotwood Treant got you), so the run is over: 1067 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 224 of the Delve (A Slag Golem got you), so the run is over: 883 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 227. 7,573 gold, 2,033,770 XP and 57 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Slag Golem got you | From floor 181 down to floor 224, which is level 112 | Your deepest is floor 227. | Kept 828,834 experience and 167 of 334 gold | Kept your best find: Solemn Chain Shirt | Lost everything else you found since the last landing | Already up in the bucket: 3,498 gold and 26 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Seven-League Shoes | Gravewarden's Hood | Bright Mace | Pale Boots | Moonlit Gloves | Quiet Mace | Hunter's Ring | Lucky Short Sword | Borrowed Amulet | Bitter Maul | Weathered Tome | and 15 more | What did the work | Damage Iron Strike 26%, Arcane Blast 26%, Your weapon 25%, Gear 13%, Spell Echo 6% | Healing Mend 88%, Stairs 7%, Potions 5% | Mana Getting hit 74%, Catch Breath 13%, Stairs 5%, Arcane Feedback 4%, Potions 3% | Hits taken by Guard 69%, you 31% | Hurt most by Storm Elemental 12%, Slag Golem 9%, Crossbowman 8%
BUTTONS: [1] Back to town
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Warrior/Mage/Priest redone with Arcane Blast first and Catch Breath: 227 and 224, up from 215. Two buttons of ordering was worth 10 floors - that should not be so hidden.; items; more"
```

```text
Call 49 of 85, run 20 of 40, about 3.3 hours played
Noted.
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Cinderlash (unique, level 98, weapon): 12–31 damage, Your weapon hits set enemies Burning for 12 damage a turn, Whatever you kill bursts, doing 15 damage to everything next to it, Your hits do 15% more damage to Burning enemies, +5% crit chance, +17 Health, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. | [chest] Martyr's Shroud (unique, level 94, chest): Once a turn, gain 22 Guard when you're hit without any, +41 Health, Healing is 10% stronger, +4 armor, Stitched from a saint's robes. It looks after whoever's inside it, whether they deserve it or not. | [helmet] Ram's Brow (unique, level 97, helmet): Your weapon hits do extra damage, 30% of your armor, +8 armor, +26 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Mire Mother's Locket (unique, level 98, amulet): Healing past full Health becomes Guard, up to 25% of your Health, Healing is 20% stronger, Potions do 20% more, +23 Health, There's a lock of hair inside. You don't want to know whose. | [boots] Cobbler's Last Hope (unique, level 96, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +17 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health | [offhand] Hedge Knight's Buckler (unique, level 108, offhand): You take 7% less damage for each enemy next to you after the first, +12 armor, +19 Health, +5% dodge, There's a dent in it shaped exactly like a goblin.
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Honest Gloves (rare, level 101, gloves): +2% crit chance, +5% dodge, +5 spell power, +24 Health {if equipped: -3 damage, +3 Health, +1 spell power} | ▲ Corpse-Candle (unique, level 98, amulet): Whatever you kill bursts, doing 19 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +5 spell power, +17 Health, A stub of grave-wax on a chain. It lights itself. {if equipped: -6 Health, +5 spell power} | ▲ Ashen Marshal's Plate (unique, level 95, chest): You take 8% less damage for each enemy next to you after the first, +14 armor, +26 Health, Grey all the way through, and it still stands to attention when you put it down. {if equipped: -15 Health, +10 armor} | Bitter Tome (rare, level 115, offhand): +10% spell damage, +4 spell power, +26 Health, +8 mana {if equipped: +7 Health, -12 armor, +8 mana, +4 spell power, -6 % of a monster hit turned away} | Widow's Short Sword (rare, level 115, weapon): 18–26 damage, +26 Health, +4 weapon damage {if equipped: +4.5 damage, +9 Health} | Boots of Fortune (magic, level 112, boots): +2% dodge, +32% chance of magic or better gear {if equipped: -17 Health} | Hand Axe of Vigor (magic, level 112, weapon): 13–34 damage, +26 Health {if equipped: +2 damage, +9 Health} | Nameless Chain Shirt (rare, level 112, chest): +9 armor, +5 spell power, +26 Health, +5% dodge {if equipped: -15 Health, +5 armor, +5 spell power} | Winter Short Sword (rare, level 112, weapon): 17–26 damage, +5% crit chance, +5% dodge {if equipped: -17 Health} | Border Boots (rare, level 112, boots): +2% dodge, +5 spell power, +6 armor {if equipped: -17 Health, +6 armor, +5 spell power} | Staff of Embers (magic, level 112, weapon): 3–5 damage, two-handed, +20% spell damage, +14 spell power, +2 mana each time you kill something {if equipped: -17.5 damage, -36 Health, -12 armor, +14 spell power, -6 % of a monster hit turned away} | Ring of the Mind (magic, level 112, ring): +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} | Porcupine Targe (unique, level 112, offhand): Anything that hits you up close takes 22 damage, +15 armor, +26 Health, Someone glued every spine on by hand. Most of them point outwards. {if equipped: +7 Health, +3 armor} | Faithful Amulet (rare, level 110, amulet): +8 mana, +11% XP earned, +32% gold found {if equipped: -23 Health, +8 mana} | Moonlit Gloves (rare, level 110, gloves): +2% crit chance, +8 mana, +5 spell power, +5% dodge {if equipped: -3 damage, -21 Health, +8 mana, +1 spell power} | Leather Cap (normal, level 108, helmet): +13 Health {if equipped: -13 Health, -8 armor} | Leather Cap of Precision (magic, level 107, helmet): +12 Health, +5% crit chance {if equipped: -14 Health, -8 armor} | Sullen Ring (rare, level 107, ring): +5% crit chance, +31% gold found, +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} (and 445 more, lower level)
That was all of it.
Millbrook | Biscuit | 114240 gold | Character level 100 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 72 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 88 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 412 Rime, 27 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "say Trying the uniques on Warrior/Mage/Priest: Porcupine Targe and Ashen Marshal's Plate in place of the ▲ buckler and Martyr's Shroud.; wear Porcupine Targe; wear Ashen Marshal's Plate; enter delve 181; idle"
```

```text
Call 50 of 85, run 22 of 40, about 3.6 hours played
Noted.
You equip Porcupine Targe (level 112) instead of Hedge Knight's Buckler. You have another Porcupine Targe at level 104 and 98: say the level to pick that one.
You equip Ashen Marshal's Plate (level 95) instead of Martyr's Shroud.
You read an Escape Scroll, so the run is over: 730 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 207 of the Delve (A Hollow Seer got you), so the run is over: 453 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 215. 5,120 gold, 1,174,608 XP and 38 items. Gained 8 Cold Stores, 2 Peat, 1 Contraband. Used 8 Rime. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Hollow Seer got you | From floor 181 down to floor 207, which is level 104 | Your deepest is floor 227. | Kept 481,426 experience and 327 of 654 gold | Kept your best find: Dusk Jerkin | Lost everything else you found since the last landing | Already up in the bucket: 1,703 gold and 14 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 1 worth least for 38 gold. | Border Mace | Faithful Tome | Bitter Greataxe | Maul of Vigor | Sturdy Boots | Leather Cap of Precision | Maul of Vigor | Sturdy Leather Cap | Tome of Precision | Mace of Vigor | Hand Axe of the Mind | and 3 more | What did the work | Damage Gear 28%, Your weapon 24%, Arcane Blast 22%, Iron Strike 20%, Spell Echo 4% | Healing Mend 78%, Potions 13%, Stairs 9% | Mana Getting hit 68%, Catch Breath 16%, Stairs 8%, Potions 5%, Arcane Feedback 3% | Hits taken by Guard 58%, you 42% | Hurt most by Hollow Seer 34%, Initiate 17%, Storm Elemental 12%
BUTTONS: [1] Back to town
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Porcupine Targe + Marshal's Plate: 215 (bailed by scroll) and 207, worse than 224-227. Gear did 28% but the armor uniques do not beat the Guard from Martyr's Shroud. Porcupine reads fun though.; go Training hall; press Classes; press 8; press 6; press 4; press Mage 100; press Put Mage in; press Druid 100; press Put Druid in; press Ranger 96; press Put Ranger in; press Talents and builds; press Mage"
```

```text
Call 51 of 85, run 22 of 40, about 3.6 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 30 talent points to spend | 119360 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 30 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100 | Pyromancer 96 | Mage 100POINTS | slot 1 | Priest 100 | Druid 100POINTS | slot 2 | Rogue 100 | Paladin 96 | Necromancer 100 | Esotericist 96 | Ranger 98 | Apothecary 98 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Druid out | Druid 100 | Max level | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush to hide in. You bring it for one or two of those, not all of them. It suits anyone who fights from a distance. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +7 Health | +2 mana | +1 spell power | Entangle 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can still shoot. | Call Wolf 6 mana · 20 turn cooldown | A w ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds 30 [10] Last run [11] Adventurer 100POINTS always [12] Warrior 100 [13] Pyromancer 96 [14] Mage 100POINTS slot 1 [15] Priest 100 [16] Druid 100POINTS slot 2* [17] Rogue 100 [18] Paladin 96 [19] Necromancer 100 [20] Esotericist 96 [21] Ranger 98 [22] Apothecary 98 [23] Take Druid out
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press Ranger 98; press Put Ranger in; press Talents and builds; press Mage; press + (Focus); press + (Focus); press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Blastcraft); press + (Blastcraft); press + (Blastcraft); press + (Studious)"
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Studious); press + (Studious); press + (Wellspring); press + (Wellspring); press + (Wellspring); press + (Thrift); press Druid; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press Ranger; press + (Steady Hand); press + (Steady Hand)"
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press + (Steady Hand); press + (Leathers); press + (Leathers); press + (Leathers); press Ability bar"
```

```text
Call 52 of 85, run 22 of 40, about 3.6 hours played
Training hall | Character level 100 | 18 talent points to spend | 119360 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Ranger 98 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Druid POINTS | Ranger POINTS | Mage tree · 12 points Reset | Tier 1 | Focus | 2 / 3 | Magic Missile does 1 more damage per rank. (+2 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 3 / 3 | Arcane Blast does 1 more damage per rank. (+3 damage total) | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 1 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+1 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Slot 3 Ranger 98 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Druid POINTS [17] Ranger POINTS [18] Reset [19] + (Focus) [20] − (Focus) [21] − (Deep Reserves) [22] − (Arcane Mind) [23] − (Blastcraft) [24] + (Studious) [25] − (Studious) [26] + (Long Blink) [27] + (Far Blink) [28] + (Wellspring) [29] + (Attunement) [30] + (Thrift) [31] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [32] Delete [33] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [34] Delete [35] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [36] Delete [37] Build name [38] Save
```

```text
Call 53 of 85, run 22 of 40, about 3.6 hours played
Training hall | Character level 100 | 4 talent points to spend | 119360 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Ranger 98 | ✕ | Classes | Ability bar | Talents and builds 4 | Last run | Talents · 4 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Druid POINTS | Ranger POINTS | Ranger tree · 2 points Reset | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 2 / 3 | +2% crit chance per rank. (+4% crit chance total) | + | − | Tier 2 | Spend 1 more point above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 4 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Slot 3 Ranger 98 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 4* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Druid POINTS [17] Ranger POINTS* [18] Reset [19] + (Eagle Eye) [20] + (Steady Hand) [21] − (Steady Hand) [22] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [23] Delete [24] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [25] Delete [26] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [27] Delete [28] Build name [29] Save
```

```text
Call 54 of 85, run 22 of 40, about 3.6 hours played
Training hall | Character level 100 | 119360 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Ranger 98 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Arcane Blast | 6 mp | ✕ | 3 | Blink | 4 mp | ✕ | 4 | Mana Shield | 3 mp | ✕ | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Mage | 1 Magic Missile 3 mp | 2 Arcane Blast 6 mp | 3 Blink 4 mp | 4 Mana Shield 3 mp | + Starfall 14 mp | Druid | + Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 0 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Pin Down comes free with it: Aimed Shot Roots what it hits for 1 turn.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Slot 3 Ranger 98 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 5 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Magic Missile 3 mp [23] 2 Arcane Blast 6 mp [24] 3 Blink 4 mp [25] 4 Mana Shield 3 mp [26] + Starfall 14 mp [27] + Entangle 3 mp [28] + Call Wolf 6 mp [29] + Thornskin 5 mp [30] + Overgrowth 6 mp [31] + Aimed Shot 2 mp [32] + Snare Trap 0 mp [33] + Volley 5 mp [34] + Disengage 3 mp
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press 1 Magic Missile; press 2 Arcane Blast; press 3 Blink; press 4 Mana Shield; press + Arcane Blast; press + Magic Missile; press + Call Wolf; press + Bandage; key Escape; wear Pilgrim's Crook; wear Corpse-Candle 98; wear Martyr's Shroud; enter delve 181; idle"
```

```text
Call 55 of 85, run 24 of 40, about 3.9 hours played
You equip Pilgrim's Crook (level 88) instead of Cinderlash. It needs both hands, so Porcupine Targe has come off.
You equip Corpse-Candle (level 98) instead of Mire Mother's Locket.
You equip Martyr's Shroud (level 110) instead of Ashen Marshal's Plate. You have another Martyr's Shroud at level 99 and 94: say the level to pick that one.
You fell on floor 210 of the Delve (A Drowned got you), so the run is over: 585 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 204 of the Delve (A Hollow Seer got you), so the run is over: 461 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 210. 5,096 gold, 1,085,552 XP and 27 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Hollow Seer got you | From floor 181 down to floor 204, which is level 102 | Your deepest is floor 227. | Kept 439,410 experience and 204 of 409 gold | Kept your best find: Hollow Gloves | Lost everything else you found since the last landing | Already up in the bucket: 1,664 gold and 10 items | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 11 worth least for 458 gold. | Gloves | Crooked Mace | Iron Amulet | Sturdy Leather Cap | Sharp Gloves | Proud Tome | Storm Bow | Mace of Vigor | Greataxe of Embers | Dusk Leather Cap | What did the work | Damage Magic Missile 70%, Gear 17%, Your weapon 7%, Spell Echo 4%, Wolf 3% | Healing Potions 46%, Bandage 34%, Gear 19% | Mana Kills 62%, Catch Breath 27%, Stairs 10%, Arcane Feedback 1% | Hits taken by Guard 40%, you 32%, Wolf 28% | Hurt most by Hollow Seer 77%, Rotwood Treant 3%, Storm Elemental 3% | Never used Arcane Blast (Magic Missile always goes first)
BUTTONS: [1] Back to town
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Mage/Druid/Ranger again: 210 and 204. Magic Missile 70%. Ranger was dead weight, Arcane Blast still never fired even with it first on the bar.; go Training hall; press Classes; press 8; press 6; press 4; press Talents and builds; press Ring Mage Warrior; key Escape; wear Cinderlash; wear Hedge Knight's Buckler 108; wear Mire Mother's Locket; look"
```

```text
Call 56 of 85, run 24 of 40, about 3.9 hours played
Noted.
You equip Cinderlash (level 98) instead of Pilgrim's Crook. You have another Cinderlash at level 97: say the level to pick that one.
You equip Hedge Knight's Buckler (level 108).
You equip Mire Mother's Locket (level 98) instead of Corpse-Candle. You have another Mire Mother's Locket at level 95: say the level to pick that one.
Millbrook | Biscuit | 124456 gold | Character level 100 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "enter delve 181; fight; look"
```

```text
Call 57 of 85, run 25 of 40, about 3.9 hours played
Floor explored, 68 kills. You stand on the stairs (key Enter uses it).
Guard 70 | Health 270 / 286 | Mana 6 / 48 | The Delve · floor 181, level 91 | Menu O
No enemies in sight.
Log: Arcane Feedback: 1 mana back. / Catch Breath. / Critical! You hit the Frost Wolf for 72. / The Frost Wolf dies. (+47 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 91 down here | Next boss floor 185 | Next landing past floor 190 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Guardian Spirit 7 mp (dimmed: you can't use it right now) [13] 3 Iron Strike 4 mp [14] 4 Catch Breath 0 mp 2 kills [15] 5 Magic Missile 3 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait [21] Enter Descend
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 58 of 85, run 25 of 40, about 4.1 hours played
Floor explored, 66 kills. You stand on the stairs (key Enter uses it).
Floor explored, 27 kills. You stand on the stairs (key Enter uses it). Gear found: Gallows Staff.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of the Mind, Raven Tome.
Floor explored, 17 kills. You stand on the stairs (key Enter uses it).
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Guard 135 | Health 286 / 286 | Mana 2 / 48 | The Delve · floor 189, level 95 | Menu O
No enemies in sight.
Log: The Rat dies. (+201 XP) / You dodge the Bat's attack. / You hit the Bat for 85. / The Bat dies. (+276 XP) / Catch Breath. / Your Guard soaks up the Rat's hit. / Critical! You hit the Rat for 216. / The Rat dies. (+201 XP) / You dodge the Rat's attack. / You hit the Rat for 66. / The Rat dies. (+201 XP) / You pick up 14 gold. / You pick up 13 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 95 down here | Next boss floor 190 | Next landing past floor 190 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp (dimmed: you can't use it right now) [12] 2 Guardian Spirit 7 mp (dimmed: you can't use it right now) [13] 3 Iron Strike 4 mp (dimmed: you can't use it right now) [14] 4 Catch Breath 0 mp 1 kill [15] 5 Magic Missile 3 mp (dimmed: you can't use it right now) [16] H 3 [17] M 0 [18] T 1 [19] B Bag 3 [20] Spc Wait [21] Enter Descend
```

```text
Call 59 of 85, run 25 of 40, about 4.3 hours played
Floor explored, 12 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Embers, Moonlit Amulet.
Floor explored, 20 kills. You stand on the stairs (key Enter uses it).
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Floor explored, 20 kills. You stand on the stairs (key Enter uses it). Gear found: Saint Ursel's Rod.
Floor explored, 15 kills. You stand on the stairs (key Enter uses it).
Floor explored, 8 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Amulet of the Fox, Sharp Maul.
Floor explored, 5 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 25 kills. You stand on the stairs (key Enter uses it).
Guard 26 | Health 252 / 286 | Mana 2 / 48 | The Delve · floor 197, level 99 | Menu O
No enemies in sight.
Log: The Crow dies. (+527 XP) / You hit the Drowned for 84. / Echo! The Drowned takes 19 more. / The Drowned dies. (+1404 XP) / Catch Breath. / You hit the Crow for 36. / The Crow dies. (+527 XP) / You pick up 17 gold. / You pick up 18 gold. / Your Guard soaks up the Marsh Lurker's hit. / You hit the Marsh Lurker for 81. / Echo! The Marsh Lurker takes 40 more. / The Marsh Lurker dies. (+1579 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 99 down here | Next boss floor 200 | Next landing past floor 200 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp (dimmed: you can't use it right now) [12] 2 Guardian Spirit 7 mp (dimmed: you can't use it right now) [13] 3 Iron Strike 4 mp (dimmed: you can't use it right now) [14] 4 Catch Breath 0 mp 1 kill [15] 5 Magic Missile 3 mp (dimmed: you can't use it right now) [16] H 3 [17] M 0 [18] T 1 [19] B Bag 3 [20] Spc Wait [21] Enter Descend
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "say By hand, floors 181 to 205: two landings went by and I never felt a thing - full Health, only mana runs out. Bosses every 5 did not register.; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 60 of 85, run 25 of 40, about 4.5 hours played
Floor explored, 5 kills. You stand on the stairs (key Enter uses it).
Floor explored, 24 kills, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it).
Floor explored, 43 kills. You stand on the stairs (key Enter uses it). Gear found: Sturdy Jerkin, Amulet of Precision, Spiteful Hand Axe.
Floor explored, 21 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Precision, Greataxe of the Fox.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Floor explored, 20 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of the Mind, Chain Shirt of Vigor, Gallows Boots.
Guard 31 | Health 201 / 286 | Mana 8 / 48 | The Delve · floor 205, level 103 | Menu O
No enemies in sight.
Log: The Restless Spirit dodges. / You hit the Restless Spirit for 35. / Your Guard soaks up the Restless Spirit's hit. / The Restless Spirit dodges. / The Restless Spirit hits you for 37. / Mend. / You hit the Restless Spirit for 35. / The Restless Spirit dies. (+299 XP) / You hit the Restless Spirit for 36. / You hit the Restless Spirit for 36. / The Restless Spirit dies. (+299 XP) / Catch Breath. / You pick up 18 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 103 down here | Boss floor The stairs are behind it. | Next landing past floor 210 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Guardian Spirit 7 mp [13] 3 Iron Strike 4 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Magic Missile 3 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 5 [20] Spc Wait [21] Enter Descend
```

```text
Call 61 of 85, run 25 of 40, about 4.6 hours played
Noted.
Floor explored, 15 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Vigor.
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Faithful Ring.
Floor explored, 13 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Dusk Mace, Nameless Boots, Iron Short Sword.
Floor explored, 21 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it).
Guard 113 | Health 215 / 286 | Mana 2 / 48 | The Delve · floor 212, level 106 | Menu O
No enemies in sight.
Log: You hit the Bramble Crawler for 70. / Your Guard soaks up the Bramble Crawler's hit. / You hit the Bramble Crawler for 104. / The Bramble Crawler dies. (+393 XP) / Your Guard soaks up the Bramble Crawler's hit. / Catch Breath. / Your Guard soaks up the Bramble Crawler's hit. / You hit the Bramble Crawler for 35. / The Bramble Crawler hits you for 21. / Mend. / You dodge the Bramble Crawler's attack. / Critical! You hit the Bramble Crawler for 180. / The Bramble Crawler dies. (+393 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 106 down here | Next boss floor 215 | Next landing past floor 220 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp (dimmed: you can't use it right now) [12] 2 Guardian Spirit 7 mp (dimmed: you can't use it right now) [13] 3 Iron Strike 4 mp (dimmed: you can't use it right now) [14] 4 Catch Breath 0 mp 2 kills [15] 5 Magic Missile 3 mp (dimmed: you can't use it right now) [16] H 2 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait [21] Enter Descend
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 65

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 62 of 85, run 25 of 40, about 4.7 hours played
Floor explored, 16 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 15 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Weathered Tome, Jerkin of the Fox, Proud Buckler.
Floor explored, 9 kills. You stand on the stairs (key Enter uses it).
You stop: Health is low (100 of 286), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 100 / 286 | Mana 41 / 48 | The Delve · floor 217, level 109 | Menu O
Enemies in sight: emberbat, firebeetle, firebeetle, emberbat, firebeetle, firebeetle
Log: Ashhowl the Fire Beetle dies. (+2274 XP) / Your Guard soaks up the Fire Beetle's hit. / The Ember Bat dodges. / The Fire Beetle hits you for 45. / The Fire Beetle hits you for 13. / The Ember Bat hits you for 49. / You drink a Health Potion. It doesn't take a turn. / The Ember Bat dodges. / The Fire Beetle hits you for 49. / The Fire Beetle hits you for 4. / The Ember Bat hits you for 29. / Mend. / The Fire Beetle hits you for 54. / The Fire Beetle hits you for 22.
Objectives: Objectives ▾ J | Level 109 down here | Next boss floor 220 | Next landing past floor 220 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Guardian Spirit 7 mp [13] 3 Iron Strike 4 mp [14] 4 Catch Breath 0 mp 2 kills [15] 5 Magic Missile 3 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 3 [20] Spc Wait (greyed: Enter Use)
```

```text
Call 63 of 85, run 25 of 40, about 4.7 hours played
You stop: Health is low (104 of 286), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 104 / 286 | Mana 48 / 48 | The Delve · floor 217, level 109 | Menu O
Enemies in sight: emberbat, firebeetle, firebeetle, emberbat, firebeetle, firebeetle
Log: Mend. / You dodge the Fire Beetle's attack. / The Fire Beetle hits you for 37. / Mend. / The Fire Beetle hits you for 25. / The Fire Beetle hits you for 8. / You hit the Fire Beetle for 70. / You dodge the Fire Beetle's attack. / Your Guard soaks up the Fire Beetle's hit. / The Ember Bat hits you for 22. / Mend. / The Fire Beetle hits you for 18. / The Fire Beetle hits you for 10. / The Ember Bat hits you for 44.
Objectives: Objectives ▾ J | Level 109 down here | Next boss floor 220 | Next landing past floor 220 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Guardian Spirit 7 mp [13] 3 Iron Strike 4 mp 1 [14] 4 Catch Breath 0 mp 2 kills [15] 5 Magic Missile 3 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 3 [20] Spc Wait (greyed: Enter Use)
```

### 66

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "say NOW I am nervous: floor 217, out of potions, fire beetles and ember bats, landing is at 220 and everything since 210 is in my bag.; press 2; fight; fight; look"
```

```text
Call 64 of 85, run 25 of 40, about 4.8 hours played
Noted.
You stop: Health is low (60 of 286), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 60 / 286 | Mana 48 / 48 | The Delve · floor 217, level 109 | Menu O
Enemies in sight: emberbat, firebeetle, emberbat, firebeetle
Log: The Fire Beetle hits you for 41. / You hit the Fire Beetle for 101. / Your Guard soaks up the Ember Bat's hit. / The Fire Beetle hits you for 9. / The Fire Beetle burns up. / The Fire Beetle dies. (+758 XP) / Mend. / The Fire Beetle hits you for 12. / The Fire Beetle hits you for 20. / Mend. / The Ember Bat hits you for 38. / The Fire Beetle hits you for 15. / The Ember Bat hits you for 45. / The Fire Beetle hits you for 38.
Objectives: Objectives ▾ J | Level 109 down here | Next boss floor 220 | Next landing past floor 220 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Guardian Spirit 7 mp [13] 3 Iron Strike 4 mp [14] 4 Catch Breath 0 mp [15] 5 Magic Missile 3 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 3 [20] Spc Wait (greyed: Enter Use)
```

### 67

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "press 2; press 1; fight; look"
```

```text
Call 65 of 85, run 25 of 40, about 4.8 hours played
A panel is open.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Save for the boss | None | 1 of each | 2 of each | Auto drinks what you're carrying whenever it needs to. | Escape Scroll | Never | Under 15% | Under 25% | Once your Health drops under this, Auto reads an Escape Scroll the first moment nothing can see you, drinking Health Potions until then. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Hid ...("more" shows the rest)
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On (Mode)* [6] Careful (Mode) [7] Idle (Mode) [8] Off (Mode) [9] Off (Repeat) [10] On (Repeat)* [11] Never (Health Potion) [12] Under 25% (Health Potion) [13] Under 40% (Health Potion)* [14] Under 60% (Health Potion) [15] Never (Mana Potion) [16] Under 10% (Mana Potion) [17] Under 25% (Mana Potion) [18] Under 50% (Mana Potion)* [19] None (Save for the boss)* [20] 1 of each (Save for the boss) [21] 2 of each (Save for the boss) [22] Never (Escape Scroll) [23] Under 15% (Escape Scroll) [24] Under 25% (Escape Scroll)* [25] Off (Abilities) [26] On (Abilities)* [27] Choose abilities
```

### 68

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Escape; key 2; key 1; fight; look"
```

```text
Call 66 of 85, run 25 of 40, about 4.8 hours played
You stop: Health is low (82 of 286), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 31 | Health 82 / 286 | Mana 46 / 48 | The Delve · floor 217, level 109 | Menu O
Enemies in sight: emberbat, firebeetle, emberbat
Log: Critical! You hit the Fire Beetle for 186. / The Fire Beetle dies. (+758 XP) / Your Guard soaks up the Fire Beetle's hit. / Mend. / You dodge the Fire Beetle's attack. / Mend. / Your Guard soaks up the Ember Bat's hit. / The Fire Beetle hits you for 31. / Mend. / The Fire Beetle hits you for 18. / The Ember Bat hits you for 10. / The Ember Bat dodges. / The Fire Beetle hits you for 58. / You dodge the Ember Bat's attack.
Objectives: Objectives ▾ J | Level 109 down here | Next boss floor 220 | Next landing past floor 220 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Guardian Spirit 7 mp 19 [13] 3 Iron Strike 4 mp 2 [14] 4 Catch Breath 0 mp [15] 5 Magic Missile 3 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 3 [20] Spc Wait (greyed: Enter Use)
```

### 69

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "fight; fight; look"
```

```text
Call 67 of 85, run 25 of 40, about 4.8 hours played
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Staff of Precision.
Floor explored, 0 kills. You stand on the stairs (key Enter uses it).
Guard 11 | Health 218 / 286 | Mana 1 / 48 | The Delve · floor 217, level 109 | Menu O
No enemies in sight.
Log: The Fire Beetle dies. (+758 XP) / Catch Breath. / The Fire Beetle hits you for 10. / You hit the Fire Beetle for 73. / You dodge the Fire Beetle's attack. / You hit the Fire Beetle for 41. / The Fire Beetle dies. (+758 XP) / You pick up 18 gold. / You hit the Ember Bat for 81. / Your Guard soaks up the Ember Bat's hit. / Mend. / The Ember Bat burns up. / The Ember Bat dies. (+631 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Level 109 down here | Next boss floor 220 | Next landing past floor 220 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp (dimmed: you can't use it right now) [12] 2 Guardian Spirit 7 mp (dimmed: you can't use it right now) [13] 3 Iron Strike 4 mp (dimmed: you can't use it right now) [14] 4 Catch Breath 0 mp 1 kill [15] 5 Magic Missile 3 mp (dimmed: you can't use it right now) [16] H 0 [17] M 0 [18] T 1 [19] B Bag 4 [20] Spc Wait [21] Enter Descend
```

### 70

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 68 of 85, run 25 of 40, about 4.8 hours played
Floor explored, 15 kills. You stand on the stairs (key Enter uses it).
You stop: Health is low (94 of 286), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 31 | Health 94 / 286 | Mana 5 / 48 | The Delve · floor 219, level 110 | Menu O
Enemies in sight: treant
Log: You hit the Rotwood Treant for 101. / You dodge the Rotwood Treant's attack. / You hit the Rotwood Treant for 101. / Echo! The Rotwood Treant takes 101 more. / The Rotwood Treant hits you for 45. / Mend. / The Rotwood Treant hits you for 51. / You hit the Rotwood Treant for 35. / You dodge the Rotwood Treant's attack. / You hit the Rotwood Treant for 65. / You dodge the Rotwood Treant's attack. / You hit the Rotwood Treant for 105. / Echo! The Rotwood Treant takes 105 more. / The Rotwood Treant hits you for 40.
Objectives: Objectives ▾ J | Level 110 down here | Next boss floor 220 | Next landing past floor 220 | Your deepest is floor 227
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Guardian Spirit 7 mp (dimmed: you can't use it right now) [13] 3 Iron Strike 4 mp [14] 4 Catch Breath 0 mp 2 kills [15] 5 Magic Missile 3 mp [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 4 [20] Spc Wait (greyed: Enter Use)
```

### 71

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "fight; fight; key Enter; fight; fight; look"
```

```text
Call 69 of 85, run 25 of 40, about 4.8 hours played
You fell on floor 219 of the Delve (A Rotwood Treant got you), so the run is over: 718 kills in all.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
You fell | Back to town | A Rotwood Treant got you | From floor 181 down to floor 219, which is level 110 | Your deepest is floor 227. | Kept 678,657 experience and 343 of 686 gold | Kept your best find: Weathered Tome | Lost everything else you found since the last landing | Already up in the bucket: 2,418 gold and 21 items | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 21 worth least for 903 gold. | Saint Ursel's Rod | Dusk Mace | Nameless Boots | Iron Short Sword | Gallows Boots | Faithful Ring | Spiteful Hand Axe | Moonlit Amulet | Raven Tome | Gallows Staff | Hand Axe of the Mind | and 10 more | What did the work | Damage Magic Missile 37%, Iron Strike 22%, Your weapon 22%, Gear 10%, Spell Echo 6% | Healing Mend 59%, Stairs 32%, Potions 9% | Mana Getting hit 65%, Catch Breath 19%, Stairs 8%, Potions 7% | Hits taken by Guard 71%, you 29% | Hurt most by Fire Beetle 27%, Rotwood Treant 11%, Antlered Stag 9%
BUTTONS: [1] Back to town
```

### 72

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "key Enter; say Fell on 219 by hand with the 220 landing one floor away and Saint Ursel's Rod in the bag. That stung, and it is the best the Delve felt all day.; items; more"
```

```text
Call 70 of 85, run 25 of 40, about 4.8 hours played
Noted.
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Cinderlash (unique, level 98, weapon): 12–31 damage, Your weapon hits set enemies Burning for 12 damage a turn, Whatever you kill bursts, doing 15 damage to everything next to it, Your hits do 15% more damage to Burning enemies, +5% crit chance, +17 Health, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. | [chest] Martyr's Shroud (unique, level 110, chest): Once a turn, gain 25 Guard when you're hit without any, +46 Health, Healing is 10% stronger, +4 armor, Stitched from a saint's robes. It looks after whoever's inside it, whether they deserve it or not. | [helmet] Ram's Brow (unique, level 97, helmet): Your weapon hits do extra damage, 30% of your armor, +8 armor, +26 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Mire Mother's Locket (unique, level 98, amulet): Healing past full Health becomes Guard, up to 25% of your Health, Healing is 20% stronger, Potions do 20% more, +23 Health, There's a lock of hair inside. You don't want to know whose. | [boots] Cobbler's Last Hope (unique, level 96, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +17 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health | [offhand] Hedge Knight's Buckler (unique, level 108, offhand): You take 7% less damage for each enemy next to you after the first, +12 armor, +19 Health, +5% dodge, There's a dent in it shaped exactly like a goblin.
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Honest Gloves (rare, level 101, gloves): +2% crit chance, +5% dodge, +5 spell power, +24 Health {if equipped: -3 damage, +3 Health, +1 spell power} | ▲ Corpse-Candle (unique, level 98, amulet): Whatever you kill bursts, doing 19 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +5 spell power, +17 Health, A stub of grave-wax on a chain. It lights itself. {if equipped: -6 Health, +5 spell power} | ▲ Ashen Marshal's Plate (unique, level 95, chest): You take 8% less damage for each enemy next to you after the first, +14 armor, +26 Health, Grey all the way through, and it still stands to attention when you put it down. {if equipped: -20 Health, +10 armor} | Bitter Tome (rare, level 115, offhand): +10% spell damage, +4 spell power, +26 Health, +8 mana {if equipped: +7 Health, -12 armor, +8 mana, +4 spell power, -6 % of a monster hit turned away} | Widow's Short Sword (rare, level 115, weapon): 18–26 damage, +26 Health, +4 weapon damage {if equipped: +4.5 damage, +9 Health} | Boots of Fortune (magic, level 112, boots): +2% dodge, +32% chance of magic or better gear {if equipped: -17 Health} | Hand Axe of Vigor (magic, level 112, weapon): 13–34 damage, +26 Health {if equipped: +2 damage, +9 Health} | Nameless Chain Shirt (rare, level 112, chest): +9 armor, +5 spell power, +26 Health, +5% dodge {if equipped: -20 Health, +5 armor, +5 spell power} | Winter Short Sword (rare, level 112, weapon): 17–26 damage, +5% crit chance, +5% dodge {if equipped: -17 Health} | Border Boots (rare, level 112, boots): +2% dodge, +5 spell power, +6 armor {if equipped: -17 Health, +6 armor, +5 spell power} | Staff of Embers (magic, level 112, weapon): 3–5 damage, two-handed, +20% spell damage, +14 spell power, +2 mana each time you kill something {if equipped: -17.5 damage, -36 Health, -12 armor, +14 spell power, -6 % of a monster hit turned away} | Ring of the Mind (magic, level 112, ring): +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} | Gallows Tome (rare, level 112, offhand): +10% spell damage, +9 spell power, +8 mana, +6 armor {if equipped: -19 Health, -6 armor, +8 mana, +9 spell power} | Faithful Amulet (rare, level 110, amulet): +8 mana, +11% XP earned, +32% gold found {if equipped: -23 Health, +8 mana} | Moonlit Gloves (rare, level 110, gloves): +2% crit chance, +8 mana, +5 spell power, +5% dodge {if equipped: -3 damage, -21 Health, +8 mana, +1 spell power} | Leather Cap (normal, level 108, helmet): +13 Health {if equipped: -13 Health, -8 armor} | Leather Cap of Precision (magic, level 107, helmet): +12 Health, +5% crit chance {if equipped: -14 Health, -8 armor} | Sullen Ring (rare, level 107, ring): +5% crit chance, +31% gold found, +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} (and 482 more, lower level)
That was all of it.
Millbrook | Biscuit | 128120 gold | Character level 100 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 73

```text
/home/user/gamerquest/tools/petgamer/trials/laps-100/play "journal Did laps of the Delve with six class mixes at level 100. Healing and mana decide it: a Rogue or a Warrior to make mana, and something that heals, even just Bandage. Priest, Rogue and Apothecary went deepest of the new mixes. Pilgrim's Crook made a starved Mage mix work and wrecked a Backstab one, so read a unique against the build. Best moment was losing Saint Ursel's Rod on floor 219, one floor short of the landing."
```

```text
Call 71 of 85, run 25 of 40, about 4.8 hours played
Written in your journal.
Millbrook | Biscuit | 128120 gold | Character level 100 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Builds** (all idle from floor 181; 25 trips, 71 calls)
- **Warrior/Mage/Priest:** 215, 215. Iron Strike and Arcane Blast never fired. With Blast first and Catch Breath: 227 (Rotwood Treant), 224 (Slag Golem). Magic Missile, later Iron Strike/Blast/weapon; Priest healed. Play again: yes. By hand: fell 219 (Treant).
- **Druid/Rogue/Necromancer:** scroll, 205; Pilgrim's Crook 191, 192; Cinderlash + Bandage 220, 217 (Crossbowman). Backstab and skeletons. Yes.
- **Priest/Druid/Rogue:** 214 (Storm Elemental), 210 (Drowned). Backstab 53%; wolf tanked. Maybe.
- **Warrior/Rogue/Necromancer:** 215, 215 (Hollow Seer, Bog Witch). Skeletons 46%; Raise Dead plus Rogue kills is a real pair. Yes.
- **Priest/Rogue/Apothecary:** 226, 222 (Hollow Seer, Slag Golem). Backstab; Acid Flask's burn with Cinderlash is lovely; Field Brew supplies potions. Favourite.
- **Mage/Druid/Ranger:** scroll, 205 (no mana); Crook + Catch Breath 210, 215; again 210, 204 (Hollow Seer). Magic Missile; Ranger along for the ride. No. Arcane Blast never fired even after I put it first (slot not rechecked; possible bug).

**Classes, strongest first:** Rogue, Priest, Warrior, Apothecary, Necromancer, Mage, Druid, Ranger.
- Rogue: Backstab is cheap, kills make mana.
- Priest: reliable healing, though Bandage can cover.
- Druid: in every Druid mix the wolf mostly soaked; little damage.
- Ranger: unfairly tested. Aimed Shot did 2% on one mana-starved trip, then was benched.

Keep Catch Breath when nothing makes mana. I always took Devotion and Renewal with Priest.

**Uniques**
- **Cinderlash:** favourite, stayed on almost everything.
- **Pilgrim's Crook:** changed a build. Great for starved casters, awful with Backstab.
- **Mire Mother's Locket, Martyr's Shroud:** strong, clear.
- **Porcupine Targe + Ashen Marshal's Plate:** fun, but 215 (scroll) and 207.
- **Hedge Knight's Buckler and Marshal's Plate:** near-identical effect, boring together. Corpse-Candle repeats Cinderlash's burst.
- **Keeper's Ring:** dull.
- The end card lumps uniques into "Gear", so I can't tell which worked. Duplicates pile up.

**Delve**
- Good: landings keeping loot, and level 115 drops. Losing Saint Ursel's Rod on 219, one floor short of the 220 landing, was the best moment.
- Idle makes it painless; by hand, floors 181 to 216 were a dull stroll. Bosses every fifth never registered. Make them hit harder or announce them.
- I can't honestly compare it with idling a dungeon: I ran none. A pair of trips gave up to 2M XP, 7.5k gold, 68 items.
- Show the depth on scroll exits.
- Ability order and mana swung results about 10 floors, with little guidance. Warn when a build has no mana source.

Caveats: one or two pairs per build is noisy, gear varied between mixes, and I sold the save's plain, magic and rare stash to see the uniques.

```text
{"success":true,"message":"Report delivered to your caller."}
```
