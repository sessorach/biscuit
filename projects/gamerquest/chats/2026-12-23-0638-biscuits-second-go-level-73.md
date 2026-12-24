# Biscuit's second go, level 73

Started 2026-12-23 06:38 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer, about to playtest a browser game. Your brief is in a file. Run `cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve2-60.txt` first and do what it says, start to finish. After that and the one other `cat` it asks for, the only command you use is the `play` command it names. Your final message is the report it asks for.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve2-60.txt
```

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: level 73, from the one where you cleared the Sallow Fen, with your own gear on and more in the stash. Every class is trained. There's no ladder yet, so your first trip starts from floor 1, and after that it's up to you whether you pay Tobin for one. Your real games are safe.

You've been down the Delve in a few other saves, and what you said has already changed it, so tell us if it's better or worse now. If you need reminding: the bottom has dropped out of the old well by the pond, and it doesn't stop: every floor is one level harder than the last, and each could come from any dungeon you've opened. `go The old well` to look, and `enter delve` to climb down (`enter delve 41` starts from floor 41, if your ladder gets there). Then `idle` or `fight`, like anywhere else. A trip nearly always ends in a fall, and that's normal down there.

It's for finding out what a build can do, so what we'd like is a really wide range of them. Start with the Priest, Warrior and Rogue from your very first game. The rest you've never tried: Priest, Ranger and Rogue. Then Mage, Necromancer and Paladin. Then Warrior, Pyromancer and Apothecary. Halfway through, idle the Sallow Fen a few times with whichever's going best, so you can compare what an hour of each gets you.

- For each build: swap the classes, set up the bar and the talents (resetting is free) and put on gear that suits it, then see how deep it gets. One or two trips each is plenty. The well keeps a list of how far each set of classes got.
- `say` what stopped each one, and whether it surprised you. Look at the end card and Last run in the Training hall.
- After every trip, look at what you came home with, and say what you think of it. Is it worth going down for, next to idling a dungeon? Is there anything you wanted and didn't get?

What we'd also love to know: is it fun, or just a number? Does the page make sense? Is the ladder worth what it costs? What would make you go back down tomorrow?

There's no target. You have up to 65 calls and 40 trips. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 350 words: a line for each build (classes, floor it started from, floor it fell on, what killed it, whether you'd play it again), what you think of the rewards, and what you'd change.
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
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "notes; look; items"
```

```text
Call 1 of 70, run 0 of 40, about 0.0 hours played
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
- Down the old well, once the Underways are cleared. A floor is a level, there's a boss every ten, and past a boss everything I've found is safe at home.
- A decent build falls about ten floors past my level. The same build swings by five or so, so one trip doesn't settle which is better.
- Bring something that makes mana. Casters with no Warrior, Rogue or Esotericist run dry, and then it's my stick doing all the work.
- Good ones so far: Paladin, Pyromancer, Esotericist. Rogue, Pyromancer, Esotericist with only a Bandage. Rogue, Esotericist, Apothecary. Warrior, Priest, Ranger with a mace and a buckler, not a bow.
- Bad ones so far: Druid, Mage, Priest. Apothecary, Necromancer, Druid. Both died of thirst.
- Fallen Knights end more trips than anything. Their armor eats small hits, so bring one big one, or spells.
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
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Iron Mace (rare, level 55, weapon): 12–15 damage, +15 Health, +4% dodge | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Grim Leather Cap (rare, level 58, helmet): +8 Health, +8% XP earned, +4 armor | [gloves] Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power {if equipped: +2 Health, +1 spell power} | ▲ Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power {if equipped: +1.5 damage, +3 Health, +4 spell power} | ▲ Spiteful Boots (rare, level 69, boots): +2% dodge, +4 armor, +6 mana, +4 spell power {if equipped: -16 Health, +4 armor, +1 mana, +4 spell power} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: +1 Health, -4 armor, +6 mana, -3 % of a monster hit turned away} | Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor {if equipped: +1 Health, +1 armor} | Whisperstring (unique, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, Your hits do 30% more damage to enemies that haven't been hurt yet, +5% crit chance, The first arrow is always the quiet one. {if equipped: -30 Health, -8 armor, -3 spell power, -10 % of a monster hit turned away} | Bow of the Fox (magic, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% dodge {if equipped: -30 Health, -8 armor, -3 spell power, -10 % of a monster hit turned away} | Bow of Vigor (magic, level 73, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +18 Health {if equipped: -12 Health, -8 armor, -3 spell power, -10 % of a monster hit turned away} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -16 Health, -5 mana, +4 spell power} | Buckler of Vigor (magic, level 72, offhand): +4 armor, +18 Health {if equipped: +3 Health, -4 armor, -3 spell power, -3 % of a monster hit turned away} | Gilded Ring (magic, level 72, ring): +24% gold found {if equipped: -16 Health} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Jerkin of Embers (magic, level 72, chest): +15 Health, +4 spell power {if equipped: -1 Health, -7 armor, +4 spell power, -8 % of a monster hit turned away} | Ring of Precision (magic, level 72, ring): +4% crit chance {if equipped: -16 Health} | Hollow Tome (rare, level 72, offhand): +10% spell damage, +3 spell power, +4% crit chance, +6 mana, +18 Health {if equipped: +3 Health, -8 armor, +6 mana, -10 % of a monster hit turned away} | Bitter Amulet (rare, level 71, amulet): +4 spell power, +4% crit chance {if equipped: -16 Health, +4 spell power} | Chain Shirt of the Fox (magic, level 71, chest): +6 armor, +4% dodge {if equipped: -16 Health, -1 armor} | Gloves of the Fox (magic, level 71, gloves): +2% crit chance, +4% dodge {if equipped: -16 Health, -3 spell power} (and 89 more, lower level)
BANNER: New: The Showground - A travelling show has set up off the west road. Short boss fights you play by hand, for supplies and gold.
Millbrook | Biscuit | 9018 gold | Character level 73 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (3 pieces, at the gear stand). Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Build; more"
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "key Escape; go The old well; more"
```

```text
Call 2 of 70, run 0 of 40, about 0.0 hours played
That was all of it.
Millbrook | Biscuit | 9018 gold | Character level 73 | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: 9018 gold Scrap 13 Timber 50 Ore 75 Heartwood 13 Contraband 71 Cinderstone 18 Steel 196 Peat 53 Tools 4 Fittings 20 Planks 136 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 5 Workshops 6 Moving and storage 5 Run bonuses 6 Helpers 1 One of a kind 1 Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Sprinkler 4 Ingots, 2 Planks Herb Garden 8 Timber Well 15 Scrap Herbalist 30 Timber, 15 Ore Crop Plot 3 Timber Scarecrow 4 Timber, 2 Scrap Compost Heap 8 Peat, 4 Timber Vegetable Patch, Chicken Coop, Beehive after Rebuild the tavern from Tobin's workshop (Around town tab): 20 Timber, 10 Scrap, 400 gold Crab Pot after Fishing rod from
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 5* [5] Workshops 6 [6] Moving and storage 5 [7] Run bonuses 6 [8] Helpers 1 [9] One of a kind 1 (greyed: Sprinkler 4 Ingots, 2 Planks) [10] Herb Garden 8 Timber (greyed: Well 15 Scrap) [11] Herbalist 30 Timber, 15 Ore [12] Crop Plot 3 Timber [13] Scarecrow 4 Timber, 2 Scrap [14] Compost Heap 8 Peat, 4 Timber
```

```text
Call 3 of 70, run 0 of 40, about 0.0 hours played
That was all of it.
The old well | 9018 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 1, well under you | Nobody's found the bottom yet. | Every floor is a level harder than the last, and it could be a floor from any dungeon you've opened up. There's a boss every 10 floors, and past it everything you've found goes up to town in the bucket, so a fall only costs you what you've found since. | You get about two thirds of the XP, gold and gear a dungeon that level gives you, and no supplies. All of it stops going up at level 78, 5 over your own, however deep you get. The first time you get to a landing from floor 30 on, there's a rare by the stairs, and from floor 100 it's a unique. | Auto and Idle work down here. Repeat's on, so on Idle you'll go straight back down after a fall.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press The ladder; more; press How deep; more; key Escape; go Training hall; more"
```

```text
Call 4 of 70, run 0 of 40, about 0.0 hours played
That was all of it.
That was all of it.
That was all of it.
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 73 | always | Warrior 70 | slot 1 | Pyromancer 70 | Mage 70 | slot 3 | Priest 70 | slot 2 | Druid 70 | Rogue 70 | Paladin 70 | Necromancer 70 | Esotericist 70 | Ranger 70 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 70 | 1,194 of 17,949 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +5 Health · next point at level 80 | +1 armor · next point at level 73 | +2 weapon damage · next point at level 73 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 18–22 (130% of your weapon's 14–17) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer fo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 73 always [13] Warrior 70 slot 1* [14] Pyromancer 70 [15] Mage 70 slot 3 [16] Priest 70 slot 2 [17] Druid 70 [18] Rogue 70 [19] Paladin 70 [20] Necromancer 70 [21] Esotericist 70 [22] Ranger 70 [23] Apothecary 70 [24] Take Warrior out
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Talents and builds; more"
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Ability bar"
```

```text
Call 5 of 70, run 0 of 40, about 0.0 hours played
...r 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 21–26 (150% of your weapon's 14–17) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 13–15 (90% of your weapon's 14–17) | STILL TO COME | Bloodlust from a quest
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Warrior tree · 6 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 3 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. (+3 mana total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Weapon Master | 0 / 3 | +1 weapon da ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior* [15] Priest [16] Mage [17] Reset [18] − (Battle Rhythm)
```

```text
Call 6 of 70, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Arcane Blast | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 5 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 4 mp [26] + Blessing 4 mp [27] 2 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] + Magic Missile 3 mp [31] 5 Arcane Blast 7 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp [34] + Starfall 14 mp
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Classes; press 8; press Rogue 70; more"
```

```text
Call 7 of 70, run 0 of 40, about 0.0 hours played
That was all of it.
Training hall | Character level 73 | 9 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 9 | Classes | Adventurer 73POINTS3 FOR YOUR BAR | always | Warrior 70POINTS3 FOR YOUR BAR | slot 1 | Pyromancer 70 | Mage 70 | Priest 70POINTS3 FOR YOUR BAR | slot 2 | Druid 70 | Rogue 70 | Paladin 70 | Necromancer 70 | Esotericist 70 | Ranger 70 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Rogue in slot 3 | Rogue 70 | 0 of 17,949 XP | Gets in close, kills things and gets mana for it. Its critical hits pay from any distance, so it can keep a caster going too. It has nothing to heal or protect itself with, so bring a class that does, or kill fast enough that it doesn't matter. | Passive: Cutthroat gives you 4 mana when an enemy dies next to you, and dazes the others next to you for a turn (but not bosses). A dazed enemy isn't paying attention, so Backstab does double on it. Your critical hits give you 3 mana too, from any distance. | Stat growth | +2 weapon damage · next point at level 73 | +0.1% crit per  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 9 [10] Adventurer 73POINTS3 FOR YOUR BAR always [11] Warrior 70POINTS3 FOR YOUR BAR slot 1 [12] Pyromancer 70 [13] Mage 70 [14] Priest 70POINTS3 FOR YOUR BAR slot 2 [15] Druid 70 [16] Rogue 70* [17] Paladin 70 [18] Necromancer 70 [19] Esotericist 70 [20] Ranger 70 [21] Apothecary 70 [22] Put Rogue in slot 3
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Put Rogue in slot 3; press Ability bar; more"
```

```text
Call 8 of 70, run 0 of 40, about 0.0 hours played
...level (+3.9% for you) | +1 mana | Backstab 2 mana · no cooldown | Hit an adjacent enemy for 160% weapon damage, or double that if it isn't paying attention to you, which means asleep, stunned, Rooted or busy with one of your summons. | Shadowstep 3 mana · 8 turn cooldown | Step behind an enemy up to 5 tiles away. It loses track of you until your next hit, so a Backstab does double damage. | Mark for Death 3 mana · 10 turn cooldown | Mark an enemy up to 7 tiles away for 8 turns. It takes 25% more damage from you, and if it dies while marked, Cutthroat counts it wherever it is. | Killing Spree 6 mana · 20 turn cooldown | For 8 turns, you hit 20% harder, Cutthroat counts every kill wherever it happens, and each kill brings Shadowstep back. | STILL TO COME | Execute from a quest
Training hall | Character level 73 | 9 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 9 | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Backstab | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Rogue | 5 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 9 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 4 mp [26] + Blessing 4 mp [27] 2 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] 5 Backstab 2 mp [31] + Shadowstep 3 mp [32] + Mark for Death 3 mp [33] + Killing Spree 6 mp
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Talents and builds; press Rogue; more"
```

```text
Call 9 of 70, run 0 of 40, about 0.0 hours played
That was all of it.
Training hall | Character level 73 | 9 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 9 | Talents · 9 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Rogue POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while Bleedin ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Rogue POINTS* [17] + (Sharp Edges) [18] + (Ruthless)
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 18; press 18; press 18; press 17; press 17; press 17"
```

```text
Call 10 of 70, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 3 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 3 | Talents · 3 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Rogue POINTS | Rogue tree · 6 points Reset | Tier 1 | Sharp Edges | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Ruthless | 3 / 3 | Backstab hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Yours | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Yours | An enemy that dies while Bleeding counts for Cu ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Rogue POINTS* [17] Reset [18] − (Sharp Edges) [19] − (Ruthless) [20] + (Cold Blood) [21] + (Opportunist) [22] + (Lingering Mark) [23] + (Serrated)
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 21; press 21; press 21; key Escape; wear Grim Short Sword; wear Nameless Gloves; wear Sturdy Leather Cap; items"
```

```text
Call 11 of 70, run 0 of 40, about 0.0 hours played
You equip Grim Short Sword (level 71) instead of Iron Mace.
You equip Nameless Gloves (level 72) instead of Biscuit's Gloves.
You equip Sturdy Leather Cap (level 74) instead of Grim Leather Cap.
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Bitter Boots (rare, level 55, boots): +6% dodge, +4 armor, +4% crit chance {if equipped: -16 Health, +4 armor, -5 mana} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: -5 armor, +6 mana, -3 % of a monster hit turned away} | Whisperstring (unique, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, Your hits do 30% more damage to enemies that haven't been hurt yet, +5% crit chance, The first arrow is always the quiet one. {if equipped: -1.5 damage, -33 Health, -8 armor, -7 spell power, -8 % of a monster hit turned away} | Bow of the Fox (magic, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% dodge {if equipped: -1.5 damage, -33 Health, -8 armor, -7 spell power, -8 % of a monster hit turned away} | Bow of Vigor (magic, level 73, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +18 Health {if equipped: -1.5 damage, -15 Health, -8 armor, -7 spell power, -8 % of a monster hit turned away} | Maul of Vigor (magic, level 73, weapon): 21–27 damage, two-handed, +18 Health {if equipped: +9 damage, -15 Health, -8 armor, -7 spell power, -8 % of a monster hit turned away} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -16 Health, -5 mana, +4 spell power} | Buckler of Vigor (magic, level 72, offhand): +4 armor, +18 Health {if equipped: +3 Health, -4 armor, -3 spell power, -2 % of a monster hit turned away} | Gilded Ring (magic, level 72, ring): +24% gold found {if equipped: -16 Health} | Old Leather Cap (rare, level 72, helmet): +9 Health, +4% dodge, +4 spell power {if equipped: -5 armor, +4 spell power, -3 % of a monster hit turned away} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Jerkin of Embers (magic, level 72, chest): +15 Health, +4 spell power {if equipped: -1 Health, -7 armor, +4 spell power, -6 % of a monster hit turned away} | Ring of Precision (magic, level 72, ring): +4% crit chance {if equipped: -16 Health} | Hollow Tome (rare, level 72, offhand): +10% spell damage, +3 spell power, +4% crit chance, +6 mana, +18 Health {if equipped: +3 Health, -8 armor, +6 mana, -8 % of a monster hit turned away} | Bitter Amulet (rare, level 71, amulet): +4 spell power, +4% crit chance {if equipped: -16 Health, +4 spell power} | Chain Shirt of the Fox (magic, level 71, chest): +6 armor, +4% dodge {if equipped: -16 Health, -1 armor} | Gloves of the Fox (magic, level 71, gloves): +2% crit chance, +4% dodge {if equipped: -18 Health, -4 spell power} | Winter Gloves (rare, level 70, gloves): +2% crit chance, +2 weapon damage, +24% gold found {if equipped: +2 damage, -18 Health, -4 spell power} (and 89 more, lower level)
Millbrook | Biscuit | 9018 gold | Character level 73 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "say Swapping Mage for Rogue was painless, and wear works from town, nice. First lot: Warrior, Priest, Rogue from my very first save.; enter delve; idle"
```

```text
Call 12 of 70, run 3 of 40, about 0.8 hours played
Noted.
You fell on floor 70 of the Delve (A Fallen Knight got you), so the run is over: 830 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 74 of the Delve (Sludgespine the Fallen Knight got you), so the run is over: 897 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 81 of the Delve (A Fallen Knight got you), so the run is over: 993 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 81. 7,303 gold, 39,795 XP (level 73 to 74) and 226 items. Stopped: Smelter (full), 2 × Sawmill (leaving you your Timber), Fitter (out of Ingots).
You fell | Back to town | A Fallen Knight got you | From floor 1 down to floor 81 | That's the deepest you've been. It was floor 74. | Kept 24,863 experience and 4 of 9 gold | Lost everything else you found since the last landing | Already up in the bucket: 2,622 gold and 73 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Ashen Marshal's Plate | The Captain's Tricorn | Heartrot Seed | Pilgrim's Crook | The Captain's Tricorn | Widow's Tome | Old Leather Cap | Weathered Jerkin | Old Staff | Winter Gloves | Bright Greataxe | and 62 more | What did the work | Damage Backstab 59%, Iron Strike 41% | Healing Mend 80%, Potions 13%, Kills 6% | Mana Kills 43%, Getting hit 37%, Critical hits 10%, Catch Breath 8%, Potions 1% | Hits taken by you 72%, Guard 28% | Hurt most by Fallen Knight 50%, Skeleton 8%, Ash Cultist 8%
BUTTONS: [1] Back to town
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Back to town; say Warrior, Priest, Rogue: floors 70, 74, 81 from floor 1. A Fallen Knight every single time - no surprise, I wrote that down years ago. Still a shock that the third go got 7 floors further on the same build.; items"
```

```text
Call 13 of 70, run 3 of 40, about 0.8 hours played
Noted.
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Bitter Boots (rare, level 55, boots): +6% dodge, +4 armor, +4% crit chance {if equipped: -16 Health, +4 armor, -5 mana} | Greataxe of the Fox (magic, level 79, weapon): 13–39 damage, two-handed, +4% dodge {if equipped: +11 damage, -33 Health, -8 armor, -7 spell power, -8 % of a monster hit turned away} | Amulet of the Fox (magic, level 79, amulet): +4% dodge {if equipped: -16 Health} | Widow's Tome (rare, level 79, offhand): +10% spell damage, +7 spell power, +5 armor, +19 Health {if equipped: +4 Health, -3 armor, +4 spell power} | Short Sword of Embers (magic, level 75, weapon): 12–19 damage, +4 spell power {if equipped: +0.5 damage, -18 Health} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: -5 armor, +6 mana, -3 % of a monster hit turned away} | Whisperstring (unique, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, Your hits do 30% more damage to enemies that haven't been hurt yet, +5% crit chance, The first arrow is always the quiet one. {if equipped: -1.5 damage, -33 Health, -8 armor, -7 spell power, -8 % of a monster hit turned away} | Bow of the Fox (magic, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% dodge {if equipped: -1.5 damage, -33 Health, -8 armor, -7 spell power, -8 % of a monster hit turned away} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -16 Health, -5 mana, +4 spell power} | Buckler of Vigor (magic, level 72, offhand): +4 armor, +18 Health {if equipped: +3 Health, -4 armor, -3 spell power, -2 % of a monster hit turned away} | Gilded Ring (magic, level 72, ring): +24% gold found {if equipped: -16 Health} | Old Leather Cap (rare, level 72, helmet): +9 Health, +4% dodge, +4 spell power {if equipped: -5 armor, +4 spell power, -3 % of a monster hit turned away} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Jerkin of Embers (magic, level 72, chest): +15 Health, +4 spell power {if equipped: -1 Health, -7 armor, +4 spell power, -6 % of a monster hit turned away} | Ring of Precision (magic, level 72, ring): +4% crit chance {if equipped: -16 Health} | Bright Chain Shirt (rare, level 72, chest): +6 armor, +18 Health, +4% dodge, +4% crit chance {if equipped: +2 Health, -1 armor} | Gloves of the Fox (magic, level 71, gloves): +2% crit chance, +4% dodge {if equipped: -18 Health, -4 spell power} | Winter Gloves (rare, level 70, gloves): +2% crit chance, +2 weapon damage, +24% gold found {if equipped: +2 damage, -18 Health, -4 spell power} (and 315 more, lower level)
Millbrook | Biscuit | 16321 gold | Character level 74 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "wear Widow's Tome; wear Bright Chain Shirt; say Haul: 226 items, level 79 Widows Tome among them, better than my buckler. That is a real reward, I could not get a 79 from any dungeon I have. But 300-odd spares in the stash is a chore.; go The old well; press The ladder"
```

```text
Call 14 of 70, run 3 of 40, about 0.8 hours played
You equip Widow's Tome (level 79) instead of Bitter Buckler.
You equip Bright Chain Shirt (level 72) instead of Ashen Marshal's Plate. You have another Bright Chain Shirt at level 70: say the level to pick that one.
Noted.
The old well | 16321 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Build it to floor 30 | You're short for this one | 20 Timber, 20 Ore, 25 Heartwood (you have 13), 1,500 gold | Tobin can run a ladder down to a landing once you've beaten the boss there, and then you can start from the floor below it. The first stretch goes down to floor 30 in one, and it's 10 floors at a time after that. | AFTER THAT | Floor 40 · 25 Contraband, 4 Tools, 2,000 gold | Floor 50 · 40 Cinderstone (you have 18), 8 Tools (you have 4), 2,500 gold
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder* [4] How deep (greyed: Build it to floor 30)
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "key Escape; go Training hall; press 4; press Ranger 70; press Put Ranger in slot 1; press Ability bar"
```

```text
Call 15 of 70, run 3 of 40, about 0.8 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 74 | 6 talent points to spend | 16321 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Priest 70 | ✕ | Slot 2 | Rogue 70 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 6 | Last run | Talents · 6 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Rogue POINTS | Rogue tree · 9 points Reset | Tier 1 | Sharp Edges | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Ruthless | 3 / 3 | Backstab hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 3 / 3 | Cutthroat gives 1 more mana per rank. (+3 mana total) | + | − | Quick Hands | Yours | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Yours | An  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Priest 70 [4] ✕ [5] Slot 2 Rogue 70 [6] ✕ [7] Classes [8] Ability bar 1 [9] Talents and builds 6* [10] Last run [11] Reset all [12] Adventurer POINTS [13] Priest POINTS [14] Rogue POINTS* [15] Reset [16] − (Sharp Edges) [17] − (Ruthless) [18] + (Cold Blood) [19] − (Opportunist) [20] + (Lingering Mark) [21] + (Serrated) [22] + (Exposed) [23] + (Keen Blades)
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Classes; press Ranger 70; press Put Ranger in slot 3; press Talents and builds; press Ranger; more"
```

```text
Call 16 of 70, run 3 of 40, about 0.8 hours played
...enemy that dies while Bleeding counts for Cutthroat wherever it is. | Free once tier 3 opens. | Tier 4 | Exposed | 0 / 3 | Marked enemies take 10% more damage from you per rank. | + | − | Keen Blades | 0 / 3 | +1 weapon damage per rank. | + | − | Ambush | Yours | Shadowstep dazes the enemy you step behind for 1 turn. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above | Deep Cuts | 0 / 3 | Backstab hits 10% harder per rank. | + | − | Swift Death | 0 / 3 | Killing Spree lasts 2 turns longer per rank. | + | − | Open Season | Milestone | Mark for Death costs no mana and comes back 4 turns sooner. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above, and Rogue level 75 | Nimble | 0 / 3 | +2% dodge chance per rank. | + | − | Exploit | 0 / 3 | Every hit on an enemy that isn't paying attention to you does 20% more per rank. | + | − | Ghost Step | Milestone | Shadowstep doesn't take a turn. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and Rogue level 100, and the Rogue's capstone trial | Assassin | Milestone | Capstone. Cutthroat gives double mana, and your first hit after a Shadowstep is always a critical hit. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 74 | 6 talent points to spend | 16321 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Priest 70 | ✕ | Slot 2 | Rogue 70 | ✕ | Slot 3 | Ranger 70 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Rogue POINTS | Ranger POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots what it hits ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Priest 70 [4] ✕ [5] Slot 2 Rogue 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Priest POINTS [16] Rogue POINTS [17] Ranger POINTS* [18] + (Eagle Eye) [19] + (Steady Hand)
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 19; press 19; press 19; press Ability bar; more"
```

```text
Call 17 of 70, run 3 of 40, about 0.8 hours played
... for 1 turn. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Deadly Aim | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Fleet | 0 / 3 | Disengage comes back 2 turns sooner per rank. | + | − | Rain of Arrows | Milestone | Volley covers a 5x5 area. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Bodkin Points | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Predator | 0 / 3 | +2% dodge chance per rank. | + | − | Blast Trap | Milestone | Snare Trap also hits everything next to the enemy that sets it off. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Ranger level 75 | Keen Edge | 0 / 3 | +1 weapon damage per rank. | + | − | Fieldcraft | 0 / 3 | +4 max Health per rank. | + | − | Wind Runner | Milestone | Disengage jumps 2 tiles farther and costs no mana. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Ranger level 100, and the Ranger's capstone trial | Deadeye | Milestone | Capstone. Every third hit you land on an enemy 3 or more tiles away is a critical hit. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 74 | 3 talent points to spend | 16321 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Priest 70 | ✕ | Slot 2 | Rogue 70 | ✕ | Slot 3 | Ranger 70 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Aimed Shot | 2 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Backstab | 1 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Rogue | 5 Backstab 1 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Ranger | 3 Aimed Shot 2 mp | + Snare Trap 0 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Hair Trigger comes free with it: Snare Trap costs no mana and comes back 2 turns sooner.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Priest 70 [4] ✕ [5] Slot 2 Rogue 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 3 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Mend 4 mp [23] + Blessing 4 mp [24] 2 Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] 5 Backstab 1 mp [28] + Shadowstep 3 mp [29] + Mark for Death 3 mp [30] + Killing Spree 6 mp [31] 3 Aimed Shot 2 mp [32] + Snare Trap 0 mp [33] + Volley 5 mp [34] + Disengage 3 mp
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Talents and builds; press Ranger; look"
```

```text
Call 18 of 70, run 3 of 40, about 0.8 hours played
Training hall | Character level 74 | 3 talent points to spend | 16321 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Priest 70 | ✕ | Slot 2 | Rogue 70 | ✕ | Slot 3 | Ranger 70 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Rogue POINTS | Ranger POINTS | Ranger tree · 3 points Reset | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Tier 2 | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Yours | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots what it hits f ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Priest 70 [4] ✕ [5] Slot 2 Rogue 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Priest POINTS [16] Rogue POINTS [17] Ranger POINTS* [18] Reset [19] + (Eagle Eye) [20] − (Steady Hand) [21] + (Strong Snares) [22] + (Leathers)
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 22; press 22; press 22; key Escape; enter delve; idle"
```

```text
Call 19 of 70, run 6 of 40, about 1.6 hours played
You fell on floor 77 of the Delve (A Fallen Knight got you), so the run is over: 937 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 70 of the Delve (A Fallen Knight got you), so the run is over: 880 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 79 of the Delve (Murkmaw the Fallen Knight got you), so the run is over: 957 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 79. 7,604 gold, 23,686 XP and 221 items. Stopped: Smelter (full), 2 × Sawmill (leaving you your Timber), Fitter (out of Ingots).
You fell | Back to town | Murkmaw the Fallen Knight got you | From floor 1 down to floor 79 | That's the deepest these classes have got together. | Kept 13,637 experience and 72 of 144 gold | Kept your best find: Sharp Short Sword | Lost everything else you found since the last landing | Already up in the bucket: 2,395 gold and 70 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 54 worth least for 271 gold. | Mire Mother's Locket | Chief's Cleaver | The Fence's Gloves | Cobbler's Last Hope | Bright Boots | Lucky Tome | Sullen Jerkin | Bitter Tome | Wayward Staff | Crooked Boots | Harvest Short Sword | and 59 more | What did the work | Damage Aimed Shot 75%, Backstab 20%, Your weapon 5% | Healing Mend 46%, Potions 39%, Kills 13%, Stairs 2% | Mana Kills 38%, Critical hits 30%, Catch Breath 24%, Stairs 6%, Potions 2% | Hits taken by you 100% | Hurt most by Fallen Knight 66%, Ash Cultist 7%, Crossbowman 5%
BUTTONS: [1] Back to town
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Back to town; say Priest, Ranger, Rogue: 77, 70, 79. Fallen Knight again, all three. No tank, so I took 100% of the hits, yet it matched the Warrior lot. Aimed Shot did 75%. I expected worse - surprised.; go Training hall; press 4; press 4; press 4; look"
```

```text
Call 20 of 70, run 6 of 40, about 1.6 hours played
Noted.
Training hall | Character level 74 | 24 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 24 | Last run | Talents · 24 of 24 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Put Ranger in a slot to spend points here. | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volle ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Classes [4] Ability bar 3 [5] Talents and builds 24* [6] Last run [7] Adventurer POINTS
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Classes; press Mage 70; press Put Mage in slot 1; press Necromancer 70; press Put Necromancer in slot 2; press Paladin 70; press Put Paladin in slot 3; press Ability bar"
```

```text
Call 21 of 70, run 6 of 40, about 1.6 hours played
Training hall | Character level 74 | 24 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Mage 70 | ✕ | Slot 2 | Necromancer 70 | ✕ | Slot 3 | Paladin 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Ability bar · 5 / 5 | 1 | Arcane Blast | 7 mp | ✕ | 2 | Blink | 4 mp | ✕ | 3 | Mana Shield | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Mage | 5 Magic Missile 3 mp | 1 Arcane Blast 7 mp | 2 Blink 4 mp | 3 Mana Shield 3 mp | + Starfall 14 mp | Necromancer | + Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Paladin | + Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Mage 70 [4] ✕ [5] Slot 2 Necromancer 70 [6] ✕ [7] Slot 3 Paladin 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 24 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Magic Missile 3 mp [23] 1 Arcane Blast 7 mp [24] 2 Blink 4 mp [25] 3 Mana Shield 3 mp [26] + Starfall 14 mp [27] + Raise Dead 4 mp [28] + Bone Spear 3 mp [29] + Corpse Explosion 4 mp [30] + Army of the Dead 10 mp [31] + Holy Strike 3 mp [32] + Lay on Hands 6 mp [33] + Shield Slam 4 mp [34] + Holy Wrath 7 mp
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 24; press 25; press 22; press 31; press 27; press 32; press Talents and builds; press Paladin; more"
```

```text
Call 22 of 70, run 6 of 40, about 1.6 hours played
That was all of it.
Training hall | Character level 74 | 24 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Mage 70 | ✕ | Slot 2 | Necromancer 70 | ✕ | Slot 3 | Paladin 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 24 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Necromancer POINTS | Paladin POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retr ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Mage 70 [4] ✕ [5] Slot 2 Necromancer 70 [6] ✕ [7] Slot 3 Paladin 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Adventurer POINTS [14] Mage POINTS [15] Necromancer POINTS [16] Paladin POINTS* [17] + (Fortitude) [18] + (Righteous)
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 17; press 17; press 17; press 18; press 18; press 18; press Ability bar"
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Talents and builds; press Paladin; look"
```

```text
Call 23 of 70, run 6 of 40, about 1.6 hours played
Training hall | Character level 74 | 18 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Mage 70 | ✕ | Slot 2 | Necromancer 70 | ✕ | Slot 3 | Paladin 70 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Ability bar · 5 / 5 | 1 | Arcane Blast | 7 mp | ✕ | 2 | Raise Dead | 4 mp | ✕ | 3 | Lay on Hands | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Holy Strike | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | 1 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Necromancer | 2 Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Paladin | 5 Holy Strike 3 mp | 3 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Retribution comes free with it: While you have Guard, anything that hits you up close takes 3 damage, plus your spell power.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Mage 70 [4] ✕ [5] Slot 2 Necromancer 70 [6] ✕ [7] Slot 3 Paladin 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 18 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Magic Missile 3 mp [23] 1 Arcane Blast 7 mp [24] + Blink 4 mp [25] + Mana Shield 3 mp [26] + Starfall 14 mp [27] 2 Raise Dead 4 mp [28] + Bone Spear 3 mp [29] + Corpse Explosion 4 mp [30] + Army of the Dead 10 mp [31] 5 Holy Strike 3 mp [32] 3 Lay on Hands 6 mp [33] + Shield Slam 4 mp [34] + Holy Wrath 7 mp
```

```text
Call 24 of 70, run 6 of 40, about 1.6 hours played
Training hall | Character level 74 | 18 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Mage 70 | ✕ | Slot 2 | Necromancer 70 | ✕ | Slot 3 | Paladin 70 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Necromancer POINTS | Paladin POINTS | Paladin tree · 6 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retrib ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Mage 70 [4] ✕ [5] Slot 2 Necromancer 70 [6] ✕ [7] Slot 3 Paladin 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Necromancer POINTS [17] Paladin POINTS* [18] Reset [19] − (Fortitude) [20] − (Righteous) [21] + (Deep Well) [22] + (Mercy) [23] + (Devotion) [24] + (Benevolence)
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 22; press 22; press 22; press Necromancer; more"
```

```text
Call 25 of 70, run 6 of 40, about 1.6 hours played
...ution | Yours | While you have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike costs 2 less mana. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above, and Paladin level 75 | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Ready Shield | 0 / 3 | Shield Slam comes back 1 turn sooner per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Paladin level 100, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Retribution comes free with it: While you have Guard, anything that hits you up close takes 3 damage, plus your spell power.
Training hall | Character level 74 | 15 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Mage 70 | ✕ | Slot 2 | Necromancer 70 | ✕ | Slot 3 | Paladin 70 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Necromancer POINTS | Paladin POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart, it bu ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Mage 70 [4] ✕ [5] Slot 2 Necromancer 70 [6] ✕ [7] Slot 3 Paladin 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Necromancer POINTS* [17] Paladin POINTS [18] + (Dark Pact) [19] + (Grave Dust)
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 18; press 18; press 18; look"
```

```text
Call 26 of 70, run 6 of 40, about 1.6 hours played
Training hall | Character level 74 | 12 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Mage 70 | ✕ | Slot 2 | Necromancer 70 | ✕ | Slot 3 | Paladin 70 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Necromancer POINTS | Paladin POINTS | Necromancer tree · 3 points Reset | Tier 1 | Dark Pact | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Yours | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart, it burst ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Mage 70 [4] ✕ [5] Slot 2 Necromancer 70 [6] ✕ [7] Slot 3 Paladin 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Necromancer POINTS* [17] Paladin POINTS [18] Reset [19] − (Dark Pact) [20] + (Grave Dust) [21] + (Sturdy Bones) [22] + (Soul Harvest)
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 21; press 21; press 21; look"
```

```text
Call 27 of 70, run 6 of 40, about 1.6 hours played
Training hall | Character level 74 | 9 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Mage 70 | ✕ | Slot 2 | Necromancer 70 | ✕ | Slot 3 | Paladin 70 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Necromancer POINTS | Paladin POINTS | Necromancer tree · 6 points Reset | Tier 1 | Dark Pact | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Sturdy Bones | 3 / 3 | Your Skeletons have 30% more Health per rank. (90% more total) | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Yours | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Yours | When one of your Skeletons falls apart, it bursts for 4 damage, pl ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Mage 70 [4] ✕ [5] Slot 2 Necromancer 70 [6] ✕ [7] Slot 3 Paladin 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Necromancer POINTS* [17] Paladin POINTS [18] Reset [19] + (Grave Dust) [20] − (Sturdy Bones) [21] + (Soul Harvest) [22] + (Sharp Bones) [23] + (Splinter)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 22; press 22; press 22; press Mage; more"
```

```text
Call 28 of 70, run 6 of 40, about 1.6 hours played
...us your spell power, on every enemy next to it. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Volatile | 0 / 3 | Corpse Explosion does 2 more damage per rank. | + | − | Shallow Graves | 0 / 3 | Corpses last 5 turns longer per rank. | + | − | Bone Archers | Milestone | Your Skeletons shoot at enemies up to 4 tiles away when nothing's next to them. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Sharpened Bone | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Rabble | 0 / 3 | Army of the Dead lasts 3 turns longer per rank. | + | − | Grim Harvest | Milestone | Corpse Explosion heals you 2 for each enemy it hits. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above, and Necromancer level 75 | Deathly | 0 / 3 | +5% spell damage per rank. | + | − | Unliving | 0 / 3 | +4 max Health and +2 max mana per rank. | + | − | Bone Prison | Milestone | Bone Spear Roots everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Necromancer level 100, and the Necromancer's capstone trial | Lord of the Dead | Milestone | Capstone. Your summons add your spell power to every hit, and Skeletons from Raise Dead stay until they die. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Final Gift comes free with it: When one of your Skeletons falls apart, it bursts for 4 damage, plus your spell power, on every enemy next to it.
Training hall | Character level 74 | 6 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Mage 70 | ✕ | Slot 2 | Necromancer 70 | ✕ | Slot 3 | Paladin 70 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Necromancer POINTS | Paladin POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane F ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Mage 70 [4] ✕ [5] Slot 2 Necromancer 70 [6] ✕ [7] Slot 3 Paladin 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Necromancer POINTS [17] Paladin POINTS [18] + (Focus) [19] + (Deep Reserves)
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 19; press 19; press 19; look"
```

```text
Call 29 of 70, run 6 of 40, about 1.6 hours played
Training hall | Character level 74 | 3 talent points to spend | 23925 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Mage 70 | ✕ | Slot 2 | Necromancer 70 | ✕ | Slot 3 | Paladin 70 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Necromancer POINTS | Paladin POINTS | Mage tree · 3 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedba ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Mage 70 [4] ✕ [5] Slot 2 Necromancer 70 [6] ✕ [7] Slot 3 Paladin 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Necromancer POINTS [17] Paladin POINTS [18] Reset [19] + (Focus) [20] − (Deep Reserves) [21] + (Arcane Mind) [22] + (Blastcraft)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 21; press 21; press 21; key Escape; items"
```

```text
Call 30 of 70, run 6 of 40, about 1.6 hours played
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power | [chest] Bright Chain Shirt (rare, level 72, chest): +6 armor, +18 Health, +4% dodge, +4% crit chance | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Widow's Tome (rare, level 79, offhand): +10% spell damage, +7 spell power, +5 armor, +19 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Chief's Cleaver (unique, level 62, weapon): 13–27 damage, +9 mana, +11 Health, This is the Goblin Chief's own axe. It's still a bit sticky. {if equipped: +5 damage, -7 Health, +9 mana, -4 spell power} | ▲ Bitter Boots (rare, level 55, boots): +6% dodge, +4 armor, +4% crit chance {if equipped: -16 Health, +4 armor, -5 mana, +3 % of a monster hit turned away} | Greataxe of the Fox (magic, level 79, weapon): 13–39 damage, two-handed, +4% dodge {if equipped: +11 damage, -37 Health, -5 armor, -11 spell power, -9 % of a monster hit turned away} | Amulet of the Fox (magic, level 79, amulet): +4% dodge {if equipped: -16 Health} | Sharp Short Sword (magic, level 77, weapon): 13–19 damage, +3 weapon damage {if equipped: +4 damage, -18 Health, -4 spell power} | Short Sword of Embers (magic, level 75, weapon): 12–19 damage, +4 spell power {if equipped: +0.5 damage, -18 Health} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: -5 armor, +6 mana, -9 % of a monster hit turned away} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -16 Health, -5 mana, +4 spell power} | Buckler of Vigor (magic, level 72, offhand): +4 armor, +18 Health {if equipped: -1 Health, -1 armor, -7 spell power, -2 % of a monster hit turned away} | Gilded Ring (magic, level 72, ring): +24% gold found {if equipped: -16 Health} | Old Leather Cap (rare, level 72, helmet): +9 Health, +4% dodge, +4 spell power {if equipped: -5 armor, +4 spell power, -9 % of a monster hit turned away} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Jerkin of Embers (magic, level 72, chest): +15 Health, +4 spell power {if equipped: -3 Health, -6 armor, +4 spell power, -11 % of a monster hit turned away} | Ring of Precision (magic, level 72, ring): +4% crit chance {if equipped: -16 Health} | Hollow Tome (rare, level 72, offhand): +10% spell damage, +3 spell power, +4% crit chance, +6 mana, +18 Health {if equipped: -1 Health, -5 armor, +6 mana, -4 spell power, -9 % of a monster hit turned away} | Iron Jerkin (rare, level 72, chest): +33 Health, +4% crit chance, +4% dodge {if equipped: +15 Health, -6 armor, -11 % of a monster hit turned away} | Gloves of the Fox (magic, level 71, gloves): +2% crit chance, +4% dodge {if equipped: -18 Health, -4 spell power} | Winter Gloves (rare, level 70, gloves): +2% crit chance, +2 weapon damage, +24% gold found {if equipped: +2 damage, -18 Health, -4 spell power} (and 482 more, lower level)
Millbrook | Biscuit | 23925 gold | Character level 74 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "say Setting up one build is about a dozen clicks of plus buttons. I really want that build ledger. Now Mage, Necromancer, Paladin - Paladin heals, skeletons block, I blast.; enter delve; idle"
```

```text
Call 31 of 70, run 9 of 40, about 2.3 hours played
Noted.
You fell on floor 68 of the Delve (A Fallen Knight got you), so the run is over: 837 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 79 of the Delve (A Fallen Knight got you), so the run is over: 1010 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 72 of the Delve (Rotnose the Fallen Knight got you), so the run is over: 906 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 79. 9,558 gold, 23,496 XP (level 74 to 75) and 242 items. Stopped: Smelter (full), 2 × Sawmill (leaving you your Timber), Fitter (out of Ingots).
You fell | Back to town | Rotnose the Fallen Knight got you | From floor 1 down to floor 72 | Your deepest is floor 81. | Kept 9,565 experience and 6 of 13 gold | Lost everything else you found since the last landing | Already up in the bucket: 2,316 gold and 78 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 78 worth least for 849 gold. | The Captain's Tricorn | The Duellist's Guard | The Tollkeeper | Weathered Leather Cap | Harvest Amulet | Spiteful Amulet | Quiet Gloves | Bright Gloves | Quiet Chain Shirt | Crooked Tome | Quiet Amulet | and 67 more | What did the work | Damage Skeleton 29%, Retribution 25%, Holy Strike 21%, Arcane Blast 20%, Your weapon 6% | Healing Potions 37%, Holy Strike 35%, Stairs 28% | Mana Catch Breath 53%, Stairs 26%, Potions 12%, Arcane Feedback 9% | Hits taken by you 59%, Guard 39%, Skeleton 2% | Hurt most by Fallen Knight 55%, Skeleton 20%, Hollow Abbot 9% | Never used Lay on Hands (not enough mana)
BUTTONS: [1] Back to town
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Back to town; say Mage, Necromancer, Paladin: 68, 79, 72, Fallen Knight thrice. Lay on Hands never fired for lack of mana - the end card telling me is great. Peg auto-selling the junk is a good fix.; go Training hall; press 4; press 4; press 4; press Classes; press Warrior 70; press Put Warrior in slot 1; press Pyromancer 70; press Put Pyromancer in slot 2; press Apothecary 70; press Put Apothecary in slot 3; press Ability bar"
```

```text
Call 32 of 70, run 9 of 40, about 2.3 hours played
Noted.
Training hall | Character level 75 | 25 talent points to spend | 33483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 25 | Last run | Ability bar · 5 / 5 | 1 | War Cry | 4 mp | ✕ | 2 | Charge | 5 mp | ✕ | 3 | Cleave | 5 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Iron Strike | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 5 Iron Strike 4 mp | 1 War Cry 4 mp | 2 Charge 5 mp | 3 Cleave 5 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Apothecary | + Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 25 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Iron Strike 4 mp [23] 1 War Cry 4 mp [24] 2 Charge 5 mp [25] 3 Cleave 5 mp [26] + Firebolt 3 mp [27] + Fireball 8 mp [28] + Wildfire 6 mp [29] + Flashfire 8 mp [30] + Salve 4 mp [31] + Field Brew 6 mp [32] + Acid Flask 6 mp [33] + Panacea 8 mp
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 24; press 25; press 27; press 30; press Talents and builds; press Warrior; look"
```

```text
Call 33 of 70, run 9 of 40, about 2.3 hours played
Training hall | Character level 75 | 25 talent points to spend | 33483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 25 | Last run | Talents · 25 of 25 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Pyromancer POINTS | Apothecary POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class.  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 25* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS* [15] Pyromancer POINTS [16] Apothecary POINTS [17] + (Heavy Blows) [18] + (Thick Skin)
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 18; press 18; press 18; look"
```

```text
Call 34 of 70, run 9 of 40, about 2.3 hours played
Training hall | Character level 75 | 22 talent points to spend | 33483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 22 | Last run | Talents · 22 of 25 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Pyromancer POINTS | Apothecary POINTS | Warrior tree · 3 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 22* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS* [16] Pyromancer POINTS [17] Apothecary POINTS [18] Reset [19] + (Heavy Blows) [20] − (Thick Skin) [21] + (Rallying Cry) [22] + (Battle Rhythm)
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 22; press 22; press 22; press Pyromancer; more"
```

```text
Call 35 of 70, run 9 of 40, about 2.3 hours played
...class. | Free once tier 3 opens. | Tier 4 | Spend 6 more points above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 9 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 12 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 15 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Sturdy comes free with it: +1 armor.
Training hall | Character level 75 | 19 talent points to spend | 33483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 19 | Last run | Talents · 19 of 25 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Pyromancer POINTS | Apothecary POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 19* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Pyromancer POINTS* [17] Apothecary POINTS [18] + (Kindling) [19] + (Hot Hands)
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 19; press 19; press 19; look"
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 21; press 21; press 21; press Apothecary; more"
```

```text
Call 36 of 70, run 9 of 40, about 2.3 hours played
Training hall | Character level 75 | 16 talent points to spend | 33483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 16 | Last run | Talents · 16 of 25 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Pyromancer POINTS | Apothecary POINTS | Pyromancer tree · 3 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 16* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Pyromancer POINTS* [17] Apothecary POINTS [18] Reset [19] + (Kindling) [20] − (Hot Hands) [21] + (Pyre) [22] + (Slow Burn)
```

```text
Call 37 of 70, run 9 of 40, about 2.3 hours played
... | − | Fuel | Milestone | Gain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 6 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 9 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 12 more points above, and Pyromancer level 75 | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 15 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Bigger Boom comes free with it: Fireball's blast grows to 5x5.
Training hall | Character level 75 | 13 talent points to spend | 33483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 13 | Last run | Talents · 13 of 25 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Pyromancer POINTS | Apothecary POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Sp ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 13* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Pyromancer POINTS [17] Apothecary POINTS* [18] + (Herbalism) [19] + (Hardy)
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press 19; press 19; press 19; press 18; press 18; press 18; key Escape; wear Iron Jerkin; enter delve; idle"
```

```text
Call 38 of 70, run 12 of 40, about 3.2 hours played
You equip Iron Jerkin (level 72) instead of Bright Chain Shirt.
You fell on floor 81 of the Delve (A Kobold Slinger got you), so the run is over: 1015 kills in all.
Repeat sends you straight back in (run 2). You read an Escape Scroll, so the run is over: 973 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 84 of the Delve (A Fallen Knight got you), so the run is over: 965 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 84. 10,722 gold, 53,395 XP (level 75 to 76) and 214 items. Stopped: Smelter (full), 2 × Sawmill (leaving you your Timber), Fitter (out of Ingots).
You fell | Back to town | A Fallen Knight got you | From floor 1 down to floor 84 | That's the deepest you've been. It was floor 81. | Kept 22,939 experience and 35 of 70 gold | Kept your best find: Staff of the Fox | Lost everything else you found since the last landing | Already up in the bucket: 2,575 gold and 60 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 61 worth least for 854 gold. | Hedge Knight's Buckler | Ashen Marshal's Plate | Hedge Knight's Buckler | Mudlark Waders | Hunter's Tome | Borrowed Mace | Old Boots | Crooked Amulet | Border Leather Cap | Harvest Tome | Bitter Hand Axe | and 49 more | What did the work | Damage Your weapon 33%, Fireball 29%, Iron Strike 25%, Burning 14% | Healing Salve 73%, Potions 21%, Stairs 5% | Mana Getting hit 74%, Catch Breath 13%, Kills 8%, Stairs 4%, Potions 2% | Hits taken by you 68%, Guard 32% | Hurt most by Fallen Knight 20%, Drowned 12%, Skeleton 7%
BUTTONS: [1] Back to town
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Back to town; say Warrior, Pyromancer, Apothecary: 81, an Escape Scroll, then 84 - best ever. First trip the Kobold Slinger got me, the only non-Knight all day. Level 72 Iron Jerkin and Salve did well. Now the Fen on the same build to compare.; enter Sallow Fen; idle"
```

```text
Call 39 of 70, run 22 of 40, about 4.1 hours played
Noted.
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Dungeon cleared! The run is over: 371 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 370 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 382 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 379 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 422 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 386 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 372 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 390 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 401 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 372 kills in all.
THE WHOLE STRETCH: 10 runs of Sallow Fen. 10 cleared. 8,976 gold, 82,933 XP (level 76 to 77) and 226 items. Gained 213 Peat. Stopped: Smelter (full), 2 × Sawmill (leaving you your Timber), Fitter (out of Ingots).
Dungeon cleared | Back to town | Reached floor 28 · 372 kills · 6991 XP earned (kept) | Banked 300 gold, 19 Peat and brought home 15 items (see your cottage). | Lowest Health: 120 of 245 · 3 Mana Potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 15 worth least for 390 gold. | Helped the Eel Fisher done. Hand it in at the job board. | Dusk Chain Shirt | Pale Hand Axe | Nameless Staff | Staff of Precision | Ring of Fortune | Mace of Embers | Hand Axe of Embers | Gloves of Embers | Jerkin of the Mind | Jerkin of the Mind | Ring of Precision | and 4 more | What did the work | Damage Your weapon 45%, Iron Strike 26%, Fireball 20%, Burning 10% | Healing Salve 89%, Stairs 11% | Mana Getting hit 66%, Catch Breath 16%, Kills 12%, Stairs 4%, Potions 2% | Hits taken by Guard 60%, you 40% | Hurt most by Drowned 39%, Bog Witch 29%, Marsh Lurker 22%
BUTTONS: [1] Back to town
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Back to town; say Fen for an hour: 10 clears, 9k gold, 83k XP, 213 Peat, 226 items. Delve for an hour: about 10k gold, 53k XP at best, 214 items, no supplies. The well wins on item level, loses on XP and supplies.; enter Thornwick Grove; idle"
```

```text
Call 40 of 70, run 32 of 40, about 4.4 hours played
Noted.
Dungeon cleared! The run is over: 157 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 156 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 156 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 157 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 155 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 162 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 161 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 145 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 152 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 155 kills in all.
THE WHOLE STRETCH: 10 runs of Thornwick Grove. 10 cleared. 5,863 gold, 1,556 XP and 187 items. Gained 82 Heartwood. Stopped: Smelter (full), 2 × Sawmill (leaving you your Timber), Fitter (out of Ingots).
Dungeon cleared | Back to town | Reached floor 12 · 155 kills · 155 XP earned (kept) | Banked 227 gold, 11 Heartwood and brought home 20 items (see your cottage). | Lowest Health: 239 of 245 · 4 Mana Potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 20 worth least for 349 gold. | Helped the Grieving Brother done. Hand it in at the job board. | Old Molar | Amulet of Fortune | Buckler of the Fox | Mace of Precision | Amulet of Vigor | Short Sword of Vigor | Hand Axe of Vigor | Greataxe of Precision | Gloves of Embers | Amulet of the Mind | Amulet of Embers | and 9 more | What did the work | Damage Your weapon 47%, Fireball 29%, Iron Strike 23%, Burning 2% | Healing Salve 100% | Mana Getting hit 70%, Catch Breath 17%, Potions 8%, Stairs 4%, Kills 1% | Hits taken by Guard 92%, you 8% | Hurt most by Bramble Crawler 38%, Antlered Stag 33%, Sap Sprite 29%
BUTTONS: [1] Back to town
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Back to town; go The old well; press Build it to floor 30; look; key Escape"
```

```text
Call 41 of 70, run 32 of 40, about 4.4 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The old well | 59044 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 1, well under you | The deepest you've been is floor 84. | Every floor is a level harder than the last, and it could be a floor from any dungeon you've opened up. There's a boss every 10 floors, and past it everything you've found goes up to town in the bucket, so a fall only costs you what you've found since. | You get about two thirds of the XP, gold and gear a dungeon that level gives you, and no supplies. All of it stops going up at level 82, 5 over your own, however deep you get. The first time you get to a landing from floor 30 on, there's a rare by the stairs, and from floor 100 it's a unique. | Auto and Idle work down here. Repeat's on, so on Idle you'll go straight back down after a fall.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press The ladder; press Build it to floor 30; look"
```

```text
Call 42 of 70, run 32 of 40, about 4.4 hours played
The old well | 57544 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Build it to floor 40 | Tobin's got everything he needs | 25 Contraband, 4 Tools, 2,000 gold | The ladder goes down to floor 30, so you can start from floor 31, or from any landing above it. He does it 10 floors at a time. | AFTER THAT | Floor 50 · 40 Cinderstone (you have 18), 8 Tools (you have 4), 2,500 gold | Floor 60 · 40 Steel, 8 Fittings, 3,500 gold | The ladder goes down to floor 30 now. You can start from floor 31.
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder* [4] How deep [5] Build it to floor 40
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Build it to floor 40; key Escape; say Ladder to 30 cost 25 Heartwood (one Thornwick idle) and 1500 gold, to 40 another 2000. Cheap with what the well pays. Starting at 41 now.; enter delve 41; idle"
```

```text
Call 43 of 70, run 35 of 40, about 4.8 hours played
Noted.
You read an Escape Scroll, so the run is over: 591 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 82 of the Delve (A Siege Archer got you), so the run is over: 509 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 81 of the Delve (A Fallen Knight got you), so the run is over: 509 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 85. 4,531 gold, 53,934 XP (level 77 to 78) and 69 items. Stopped: Smelter (full), 2 × Sawmill (leaving you your Timber), Fitter (out of Ingots).
You fell | Back to town | A Fallen Knight got you | From floor 41 down to floor 81 | Your deepest is floor 85. | Kept 21,213 experience and 7 of 14 gold | Lost everything else you found since the last landing | Already up in the bucket: 859 gold and 26 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 26 worth least for 695 gold. | Abbot's Censer | Restless Buckler | Quiet Boots | Widow's Short Sword | Bitter Staff | Bitter Amulet | Ashen Jerkin | Bitter Gloves | Moonlit Amulet | Ashen Buckler | Borrowed Leather Cap | and 15 more | What did the work | Damage Fireball 32%, Your weapon 29%, Iron Strike 22%, Burning 16% | Healing Salve 75%, Potions 20%, Stairs 4% | Mana Getting hit 74%, Catch Breath 12%, Kills 9%, Stairs 3%, Potions 1% | Hits taken by you 64%, Guard 36% | Hurt most by Fallen Knight 49%, Wolf 5%, Drowned 5%
BUTTONS: [1] Back to town
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "press Back to town; say From floor 41: an Escape Scroll, 82 (Siege Archer), 81 (Fallen Knight). Reached 85. Skipping 40 floors gave MORE XP (54k) but a third of the items and half the gold. Good trade for depth, bad for loot.; go The old well; press How deep; more"
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "key Escape; items"
```

```text
Call 44 of 70, run 35 of 40, about 4.8 hours played
Noted.
That was all of it.
The old well | 60075 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | The deepest each set of classes has got, and the level you were. The one you've got on is marked. | Floor Classes Your level Trips | 85 Warrior, Pyromancer, Apothecary from floor 41 | usually around 82 77 6 | 81 Warrior, Priest, Rogue | usually around 75 74 3 | 79 Priest, Rogue, Ranger | usually around 75 74 3 | 79 Mage, Necromancer, Paladin | usually around 73 75 3
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder [4] How deep*
```

```text
Call 45 of 70, run 35 of 40, about 4.8 hours played
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power | [chest] Iron Jerkin (rare, level 72, chest): +33 Health, +4% crit chance, +4% dodge | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Widow's Tome (rare, level 79, offhand): +10% spell damage, +7 spell power, +5 armor, +19 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Quiet Boots (rare, level 76, boots): +2% dodge, +5 armor, +19 Health, +4 spell power {if equipped: +3 Health, +5 armor, -5 mana, +4 spell power, +8 % of a monster hit turned away} | ▲ Bright Chain Shirt (rare, level 72, chest): +6 armor, +18 Health, +4% dodge, +4% crit chance {if equipped: -15 Health, +6 armor, +10 % of a monster hit turned away} | ▲ Chief's Cleaver (unique, level 62, weapon): 13–27 damage, +9 mana, +11 Health, This is the Goblin Chief's own axe. It's still a bit sticky. {if equipped: +5 damage, -7 Health, +9 mana, -4 spell power} | Mire Mother's Locket (unique, level 82, amulet): Healing is 12% stronger, Potions do 15% more, There's a lock of hair inside. You don't want to know whose. {if equipped: -16 Health} | Raven Boots (rare, level 82, boots): +6% dodge, +5 armor {if equipped: -16 Health, +5 armor, -5 mana, +8 % of a monster hit turned away} | Greataxe of the Mind (magic, level 82, weapon): 13–40 damage, two-handed, +6 mana {if equipped: +11.5 damage, -37 Health, -5 armor, +6 mana, -11 spell power, -12 % of a monster hit turned away} | Heart of the Hollow (unique, level 82, amulet): Crits do 20% more damage, Your hits do 15% more damage to enemies under 30% Health, +13 Health, It came out of the deepest dark anyone's been to, and it's still beating. {if equipped: -3 Health} | Leather Cap of the Mind (magic, level 82, helmet): +10 Health, +6 mana {if equipped: +1 Health, -5 armor, +6 mana, -12 % of a monster hit turned away} | Jerkin (normal, level 82, chest): +17 Health {if equipped: -16 Health} | Buckler of Precision (magic, level 82, offhand): +5 armor, +4% crit chance {if equipped: -19 Health, -7 spell power} | Buckler of Embers (magic, level 82, offhand): +5 armor, +4 spell power {if equipped: -19 Health, -3 spell power} | Greataxe of the Mind (magic, level 82, weapon): 13–40 damage, two-handed, +6 mana {if equipped: +11.5 damage, -37 Health, -5 armor, +6 mana, -11 spell power, -12 % of a monster hit turned away} | Leather Cap of the Mind (magic, level 81, helmet): +10 Health, +6 mana {if equipped: +1 Health, -5 armor, +6 mana, -12 % of a monster hit turned away} | Ring of Precision (magic, level 81, ring): +4% crit chance {if equipped: -16 Health} | Staff of the Fox (magic, level 81, weapon): 3–5 damage, two-handed, +20% spell damage, +7 spell power, +2 mana each time you kill something, +4% dodge {if equipped: -11 damage, -37 Health, -5 armor, -4 spell power, -12 % of a monster hit turned away} | Nameless Gloves (rare, level 74, gloves): +2% crit chance, +4 spell power, +4% dodge, +18 Health | Gilded Gloves (magic, level 74, gloves): +2% crit chance, +25% gold found {if equipped: -18 Health, -4 spell power} | Ring of the Mind (magic, level 74, ring): +6 mana {if equipped: -16 Health, +6 mana} (and 482 more, lower level)
Millbrook | Biscuit | 60075 gold | Character level 78 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: hand in your 23 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 30 Timber, 55 Ore, 70 Heartwood, 46 Contraband, 18 Cinderstone, 136 Planks, 196 Steel, 20 Fittings, 266 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "say Wanted and did not get: a Delve-only thing I could name in advance, a ladder price for supplies, and saved builds. Heart of the Hollow turning up is the kind of moment I came for.; journal Took four class mixes down the well on an old level 73 save. Warrior, Pyromancer and Apothecary got deepest at floor 85, and Fallen Knights ended nearly every trip whatever I brought. The well pays in item level and records, and the Fen still pays better in XP and supplies. Found Heart of the Hollow in my stash afterwards and that was the moment."
```

```text
Call 46 of 70, run 35 of 40, about 4.8 hours played
Noted.
Written in your journal.
Millbrook | Biscuit | 60075 gold | Character level 78 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 30 Timber, 55 Ore, 70 Heartwood, 46 Contraband, 18 Cinderstone, 136 Planks, 196 Steel, 20 Fittings, 266 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-60/play "say Correction to my journal: with the ladder, three trips from floor 41 took about 0.4 hours, not 0.8, for 54k XP. Per hour that beats the Fen (83k in about 0.9). The Fen only wins on XP if you climb from floor 1. The ladder is very worth it."
```

```text
Call 47 of 70, run 35 of 40, about 4.8 hours played
Noted.
Millbrook | Biscuit | 60075 gold | Character level 78 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 30 Timber, 55 Ore, 70 Heartwood, 46 Contraband, 18 Cinderstone, 136 Planks, 196 Steel, 20 Fittings, 266 Peat
BUTTONS: [1] Build B [2] Menu O
```

## Report

Biscuit's report: 35 of 40 trips, 47 calls.

| Classes | Start | Fell on | What killed me | Again? |
|---|---|---|---|---|
| Warrior, Priest, Rogue | 1 | 70, 74, 81 | Fallen Knight x3 | Yes, solid |
| Priest, Ranger, Rogue | 1 | 77, 70, 79 | Fallen Knight x3 | Yes; surprised it held up with no tank |
| Mage, Necromancer, Paladin | 1 | 68, 79, 72 | Fallen Knight x3 | Maybe; too thirsty, Lay on Hands never fired |
| Warrior, Pyromancer, Apothecary | 1 | 81, scroll, 84 | Kobold Slinger, Knight | Favourite |
| Same | 41 | scroll, 82, 81 (best 85) | Siege Archer, Knight | Yes |

Sallow Fen, ten runs, about 0.9 hours: 9.0k gold, 83k XP, 226 items, 213 Peat.
Delve from floor 1, about 0.8 hours: 7-11k gold, 23-53k XP, 214-242 items.
Delve from 41, about 0.4 hours: 4.5k gold, 54k XP, 69 items.

Rewards: better than before and worth going down for. I brought home level 82 gear, including Heart of the Hollow, and keeping a best find softens falls. No supplies is fine while dungeons have them. The ladder is cheap and worth it: 25 Heartwood and 1,500 gold to floor 30, 2,000 gold more to 40, and it roughly halved my time.

Fun or a number? Both. The per-class-set record made me try things; a unique turning up was the best moment. The page is clear.

I'd change:
- Fallen Knights end nearly everything. Vary the killer.
- Show all three Repeat falls on the end card, not only the last.
- Saved builds: setup is mostly clicking plus buttons.
- Quiet the repeated Smelter/Fitter "Stopped" notes and the flood of spare gear.

Back tomorrow for: a named Delve-only prize at a landing just past my record.

```text
{"success":true,"message":"Report delivered to your caller."}
```
