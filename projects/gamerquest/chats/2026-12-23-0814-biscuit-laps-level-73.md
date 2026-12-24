# Biscuit laps, level 73

Started 2026-12-23 08:14 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Your whole job is described in one file. Read it with `cat /tmp/claude-0/s/535855875800/scratchpad/prompt-laps-70.txt` and do exactly what it says, using only the commands it allows. Your final message should be the report it asks for.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/prompt-laps-70.txt
```

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/laps-70/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: level 73, with the Sallow Fen cleared. Every class is trained to 70, and Tobin's ladder goes down to floor 120, so you can start on 121. Your real games are safe.

You've been down the Delve before, and a lot of what you said about it is in the game now, so tell us if it's better or worse. It's a longer slog: it gets a level harder every two floors where it used to be one, the floors are bigger, there's a boss every fifth, and past every tenth there's a landing where what you've found goes home. `go The old well` to look, and `enter delve` to climb down (`enter delve 81` starts from floor 81, which is level 41, if your ladder gets there). Then `idle` or `fight`, like anywhere else. A trip nearly always ends in a fall, and that's normal down there.

There are two things we'd like to know.

**One: how the classes go together.** Take each of these down, always from the bottom of your ladder so they can be compared: **Warrior, Mage and Priest** first, because that's the one we measure the rest against. Then these, which you've never tried: Mage, Pyromancer and Ranger; Warrior, Paladin and Apothecary; Pyromancer, Ranger and Apothecary; Priest, Esotericist and Ranger; Warrior, Pyromancer and Ranger.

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
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "notes; look; go The old well; look"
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
BANNER: New: The Showground - A travelling show has set up off the west road. Short boss fights you play by hand, for supplies and gold.
The old well | 9018 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 121. It's level 61, well under you | Floor 1 | Floor 21 | Floor 41 | Floor 61 | Floor 81 | Floor 101 | Floor 121 | The deepest you've been is floor 120. | It's a long way between levels. It gets a level harder every 2 floors, and the floors are bigger than the ones you're used to. Each could be from any dungeon you've opened up. There's a boss every 5, and past every 10th floor there's a landing, where everything you've found goes up to town in the bucket. A fall only costs you what you've found since. | The gear's what you go down for. It's the level of the floor you found it on, up to 10 over your own, and any boss can drop its own unique. There's a rare waiting the first time you get to each landing, and every 50 floors it's a unique. | There are no supplies, and you get about two thirds of the XP and gold you'd get from a dungeon in the same time. Those stop going up 5 levels over your own. | Auto and Idle work down here. Repeat's on, so on Idle you'll go straight back down after a fall.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down [6] Floor 1 (Start from) [7] Floor 21 (Start from) [8] Floor 41 (Start from) [9] Floor 61 (Start from) [10] Floor 81 (Start from) [11] Floor 101 (Start from) [12] Floor 121 (Start from)*
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "key Escape; items; more; more"
```

```text
Call 2 of 85, run 0 of 40, about 0.0 hours played
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Iron Mace (rare, level 55, weapon): 12–15 damage, +15 Health, +4% dodge | [chest] Ashen Marshal's Plate (unique, level 64, chest): You take 8% less damage for each enemy next to you after the first, +10 armor, +19 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Grim Leather Cap (rare, level 58, helmet): +8 Health, +8% XP earned, +4 armor | [gloves] Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power {if equipped: +2 Health, +1 spell power} | ▲ Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power {if equipped: +1.5 damage, +3 Health, +4 spell power} | ▲ Ram's Brow (unique, level 71, helmet): Your weapon hits do extra damage, 30% of your armor, +6 armor, +21 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. {if equipped: +13 Health, +2 armor} | ▲ Cobbler's Last Hope (unique, level 70, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +13 Health, Somebody walked out of the Warren in these. Nobody else did. {if equipped: -3 Health, -5 mana} | ▲ Ring of Spite (unique, level 69, ring): Anything that hits you up close takes 12 damage, Your hits do 25% more damage while you're under half Health, +20 Health, +3 armor, It's always a little too tight, and it takes that out on everyone. {if equipped: +4 Health, +3 armor} | ▲ Corpse-Candle (unique, level 69, amulet): Whatever you kill bursts, doing 14 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +4 spell power, +13 Health, A stub of grave-wax on a chain. It lights itself. {if equipped: -3 Health, +4 spell power} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: +1 Health, -4 armor, +6 mana} | Whisperstring (unique, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, Your critical hits also hit everything next to the enemy, for 50%, Your hits do 30% more damage to enemies that haven't been hurt yet, +8% crit chance, +2 weapon damage, The first arrow is always the quiet one. {if equipped: +2 damage, -30 Health, -8 armor, -3 spell power, -5 % of a monster hit turned away} | Bow of the Fox (magic, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% dodge {if equipped: -30 Health, -8 armor, -3 spell power, -5 % of a monster hit turned away} | Bow of Vigor (magic, level 73, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +18 Health {if equipped: -12 Health, -8 armor, -3 spell power, -5 % of a monster hit turned away} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -16 Health, -5 mana, +4 spell power} | Buckler of Vigor (magic, level 72, offhand): +4 armor, +18 Health {if equipped: +3 Health, -4 armor, -3 spell power} | Gilded Ring (magic, level 72, ring): +24% gold found {if equipped: -16 Health} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Jerkin of Embers (magic, level 72, chest): +15 Health, +4 spell power {if equipped: -4 Health, -10 armor, +4 spell power, -8 % of a monster hit turned away} | Hollow Tome (rare, level 72, offhand): +10% spell damage, +3 spell power, +4% crit chance, +6 mana, +18 Health {if equipped: +3 Health, -8 armor, +6 mana, -5 % of a monster hit turned away} | Jerkin of the Fox (magic, level 72, chest): +15 Health, +4% dodge {if equipped: -4 Health, -10 armor, -8 % of a monster hit turned away} | Bramblegrip (unique, level 72, gloves): 12% chance a weapon hit Roots the enemy for 2 turns, Your hits do 30% more damage to Rooted enemies, +6% crit chance, +2 weapon damage, +9 Health, They're living vines, laced through the fingers, and they grab back. {if equipped: +2 damage, -7 Health, -3 spell power} (and 159 more, lower level)
That was all of it.
That was all of it.
Millbrook | Biscuit | 9018 gold | Character level 73 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (6 pieces, at the gear stand). Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "go Training hall; more; more"
```

```text
Call 3 of 85, run 0 of 40, about 0.0 hours played
That was all of it.
That was all of it.
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 73 | always | Warrior 70 | slot 1 | Pyromancer 70 | Mage 70 | slot 3 | Priest 70 | slot 2 | Druid 70 | Rogue 70 | Paladin 70 | Necromancer 70 | Esotericist 70 | Ranger 70 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 70 | 1,194 of 17,949 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +5 Health · next point at level 80 | +1 armor · next point at level 73 | +2 weapon damage · next point at level 73 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 18–22 (130% of your weapon's 14–17) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer fo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 73 always [13] Warrior 70 slot 1* [14] Pyromancer 70 [15] Mage 70 slot 3 [16] Priest 70 slot 2 [17] Druid 70 [18] Rogue 70 [19] Paladin 70 [20] Necromancer 70 [21] Esotericist 70 [22] Ranger 70 [23] Apothecary 70 [24] Take Warrior out
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press Talents and builds; more; more; more"
```

```text
Call 4 of 85, run 0 of 40, about 0.0 hours played
...r 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 21–26 (150% of your weapon's 14–17) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 13–15 (90% of your weapon's 14–17) | STILL TO COME | Bloodlust from a quest
That was all of it.
That was all of it.
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Warrior tree · 6 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 3 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. (+3 mana total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Weapon Master | 0 / 3 | +1 weapon da ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior* [15] Priest [16] Mage [17] Reset [18] − (Battle Rhythm)
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; more; press Ability bar; more; more; more"
```

```text
Call 5 of 85, run 0 of 40, about 0.0 hours played
...mage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
That was all of it.
That was all of it.
That was all of it.
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Arcane Blast | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 5 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 4 mp [26] + Blessing 4 mp [27] 2 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] + Magic Missile 3 mp [31] 5 Arcane Blast 7 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp [34] + Starfall 14 mp
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press Talents and builds; press Priest; more; more; press Mage; more; more; press Adventurer; more; more"
```

```text
Call 6 of 85, run 0 of 40, about 0.0 hours played
That was all of it.
That was all of it.
That was all of it.
That was all of it.
That was all of it.
That was all of it.
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Adventurer tree · 0 points | Tier 1 | Prospector | 0 / 3 | +10% gold picked up per rank. | + | − | Quick Study | 0 / 3 | +4% XP per rank. | + | − | Tier 2 | Spend 3 more points above | Hardy | 0 / 3 | +3 max Health per rank. | + | − | Keen Eye | 0 / 3 | Magic or better gear is 20% more likely per rank. | + | − | Scout | Milestone | The stairs show on your map as soon as you arrive on a floor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Pockets | 0 / 3 | Start each run with 1 extra Health Potion per rank, on top of what you can carry. They're used first and don't come home. | + | − | Lucky | 0 / 3 | +1% crit and +1% dodge per rank. | + | − | Sling | Milestone | Throw Rock reaches 2 tiles farther and dazes its target for 1 turn.  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer* [14] Warrior [15] Priest [16] Mage
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 15"
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; press 16"
```

```text
Call 7 of 85, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Priest tree · 9 points Reset | Tier 1 | Greater Mend | 3 / 3 | Mend heals 2 more per rank. (+6 healing total) | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 3 / 3 | Heal 1 Health per kill, per rank. (3 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Yours | Mend and Blessing cost 1 less mana. | Free once tier 3 opens. | Tier 4 | Sanctity | 0 / 3  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior [15] Priest* [16] Mage [17] Reset [18] − (Greater Mend) [19] − (Devotion) [20] − (Renewal)
```

```text
Call 8 of 85, run 0 of 40, about 0.0 hours played
...| +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Yours | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes half that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above, and Priest level 75 | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Mage tree · 9 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Yours | When a spell kills 2 or more enemies at once, you get  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior [15] Priest [16] Mage* [17] Reset [18] − (Studious)
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "key Escape; wear Nameless Gloves; wear Grim Short Sword; wear Ram's Brow; wear Ring of Spite; wear Cobbler's Last Hope; go The old well; press 12; enter delve 121; look"
```

```text
Call 9 of 85, run 0 of 40, about 0.0 hours played
You equip Nameless Gloves (level 72) instead of Biscuit's Gloves.
You equip Grim Short Sword (level 71) instead of Iron Mace.
You equip Ram's Brow (level 71) instead of Grim Leather Cap.
You equip Ring of Spite (level 69) instead of Biscuit's Ring.
You equip Cobbler's Last Hope (level 70) instead of Biscuit's Boots.
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The old well | 9018 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 121. It's level 61, well under you | Floor 1 | Floor 21 | Floor 41 | Floor 61 | Floor 81 | Floor 101 | Floor 121 | The deepest you've been is floor 120. | It's a long way between levels. It gets a level harder every 2 floors, and the floors are bigger than the ones you're used to. Each could be from any dungeon you've opened up. There's a boss every 5, and past every 10th floor there's a landing, where everything you've found goes up to town in the bucket. A fall only costs you what you've found since. | The gear's what you go down for. It's the level of the floor you found it on, up to 10 over your own, and any boss can drop its own unique. There's a rare waiting the first time you get to each landing, and every 50 floors it's a unique. | There are no supplies, and you get about two thirds of the XP and gold you'd get from a dungeon in the same time. Those stop going up 5 levels over your own. | Auto and Idle work down here. Repeat's on, so on Idle you'll go straight back down after a fall.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down [6] Floor 1 (Start from) [7] Floor 21 (Start from) [8] Floor 41 (Start from) [9] Floor 61 (Start from) [10] Floor 81 (Start from) [11] Floor 101 (Start from) [12] Floor 121 (Start from)*
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "key Escape; wear Corpse-Candle; press Menu O"
```

```text
Call 10 of 85, run 0 of 40, about 0.0 hours played
You equip Corpse-Candle (level 69) instead of Biscuit's Amulet.
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Save for the boss | None | 1 of each | 2 of each | Auto drinks what you're carrying whenever it needs to. | Escape Scroll | Never | Under 15% | Under 25% | Once your Health drops under this, Auto reads an Escape Scroll the first moment nothing can see you, drinking Health Potions until then. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Hid ...("more" shows the rest)
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On (Mode)* [6] Careful (Mode) [7] Idle (Mode) [8] Off (Mode) [9] Off (Repeat) [10] On (Repeat)* [11] Never (Health Potion) [12] Under 25% (Health Potion) [13] Under 40% (Health Potion)* [14] Under 60% (Health Potion) [15] Never (Mana Potion) [16] Under 10% (Mana Potion) [17] Under 25% (Mana Potion) [18] Under 50% (Mana Potion)* [19] None (Save for the boss)* [20] 1 of each (Save for the boss) [21] 2 of each (Save for the boss) [22] Never (Escape Scroll) [23] Under 15% (Escape Scroll)* [24] Under 25% (Escape Scroll) [25] Off (Abilities) [26] On (Abilities)* [27] Choose abilities
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 9; key o; enter delve 121; idle"
```

```text
Call 11 of 85, run 1 of 40, about 0.3 hours played
You fell on floor 176 of the Delve (A Drowned got you), so the run is over: 889 kills in all.
You fell | Back to town | A Drowned got you | From floor 121 down to floor 176, which is level 88 | That's the deepest you've been. It was floor 120. | Kept 127,395 experience and 153 of 307 gold | Kept your best find: Faithful Chain Shirt | Lost everything else you found since the last landing | Waiting for you past floor 130: Winter Bow | Waiting for you past floor 140: Border Staff | Waiting for you past floor 150: Wolfskin Jerkin | Waiting for you past floor 160: Winter Greataxe | Waiting for you past floor 170: Iron Ring | Already up in the bucket: 2,633 gold and 33 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Chief's Cleaver | Wolfskin Jerkin | Bright Mace | Iron Ring | Hunter's Maul | Winter Greataxe | Weathered Boots | Border Chain Shirt | Border Staff | Faithful Leather Cap | Winter Bow | and 22 more | What did the work | Damage Gear 39%, Arcane Blast 22%, Iron Strike 19%, Your weapon 19%, Spell Echo 1% | Healing Mend 80%, Lifebond 8%, Potions 5%, Kills 5%, Stairs 1% | Mana Getting hit 79%, Catch Breath 12%, Stairs 4%, Arcane Feedback 2%, Potions 2% | Hits taken by you 77%, Guard 23% | Hurt most by Fallen Knight 20%, Crossbowman 10%, Drowned 10%
BUTTONS: [1] Back to town
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Warrior Mage Priest trip one fell on floor 176, level 88, fifteen over me. 55 floors in one sitting is a long, long way and I didn't have to do anything.; items; more; more"
```

```text
Call 12 of 85, run 1 of 40, about 0.3 hours played
Noted.
ON YOU: [ring] Ring of Spite (unique, level 69, ring): Anything that hits you up close takes 12 damage, Your hits do 25% more damage while you're under half Health, +20 Health, +3 armor, It's always a little too tight, and it takes that out on everyone. | [weapon] Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power | [chest] Ashen Marshal's Plate (unique, level 64, chest): You take 8% less damage for each enemy next to you after the first, +10 armor, +19 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Ram's Brow (unique, level 71, helmet): Your weapon hits do extra damage, 30% of your armor, +6 armor, +21 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Corpse-Candle (unique, level 69, amulet): Whatever you kill bursts, doing 14 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +4 spell power, +13 Health, A stub of grave-wax on a chain. It lights itself. | [boots] Cobbler's Last Hope (unique, level 70, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +13 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Chief's Cleaver (unique, level 80, weapon): 16–33 damage, Your hits do 20% more damage to elites and bosses, +15 Health, +3 weapon damage, This is the Goblin Chief's own axe. It's still a bit sticky. {if equipped: +12.5 damage, -3 Health, -4 spell power} | ▲ Kindling Band (unique, level 72, ring): Your critical hits set enemies Burning for 7 damage a turn, Your hits do 15% more damage to Burning enemies, +6% crit chance, +12 Health, It's warm to the touch, and warmer the closer you get to something on fire. {if equipped: -4 Health, -3 spell power} | Ring of the Fox (magic, level 85, ring): +4% dodge {if equipped: -16 Health, -3 spell power} | Chain Shirt of the Mind (magic, level 85, chest): +7 armor, +7 mana {if equipped: -19 Health, -3 armor, +7 mana} | Staff of the Fox (magic, level 85, weapon): 3–5 damage, two-handed, +20% spell damage, +7 spell power, +2 mana each time you kill something, +4% dodge {if equipped: -11 damage, -33 Health, -8 armor} | Bright Mace (rare, level 85, weapon): 17–21 damage, +21 Health, +4 spell power {if equipped: +4 damage, +3 Health} | Hand Axe of Embers (magic, level 85, weapon): 10–27 damage, +4 spell power {if equipped: +3.5 damage, -18 Health} | Faithful Chain Shirt (rare, level 85, chest): +12 armor, +4% crit chance {if equipped: -19 Health, +2 armor} | Weathered Boots (rare, level 80, boots): +6% dodge, +26% chance of magic or better gear {if equipped: -13 Health} | Gloves of the Fox (magic, level 77, gloves): +2% crit chance, +4% dodge {if equipped: -18 Health, -4 spell power} | Buckler of Precision (magic, level 75, offhand): +5 armor, +4% crit chance {if equipped: -15 Health, -3 armor, -3 spell power} | Boots of Embers (magic, level 75, boots): +2% dodge, +4 spell power {if equipped: -13 Health, +4 spell power} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: -12 Health, -6 armor, +6 mana} | Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor {if equipped: -12 Health, -1 armor} | Buckler of Vigor (magic, level 72, offhand): +4 armor, +18 Health {if equipped: +3 Health, -4 armor, -3 spell power} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -13 Health, -4 spell power} | Amulet of Embers (magic, level 72, amulet): +4 spell power {if equipped: -13 Health} | Bramblegrip (unique, level 72, gloves): 12% chance a weapon hit Roots the enemy for 2 turns, Your hits do 30% more damage to Rooted enemies, +6% crit chance, +2 weapon damage, +9 Health, They're living vines, laced through the fingers, and they grab back. {if equipped: +2 damage, -9 Health, -4 spell power} (and 193 more, lower level)
That was all of it.
That was all of it.
Millbrook | Biscuit | 11804 gold | Character level 76 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (2 pieces, at the gear stand). Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "wear Chief's Cleaver; enter delve 121; idle"
```

```text
Call 13 of 85, run 2 of 40, about 0.6 hours played
You equip Chief's Cleaver (level 80) instead of Grim Short Sword.
You fell on floor 175 of the Delve (A Fallen Knight got you), so the run is over: 928 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 121 down to floor 175, which is level 88 | Your deepest is floor 176. | Kept 159,288 experience and 129 of 259 gold | Kept your best find: Amulet of Precision | Lost everything else you found since the last landing | Already up in the bucket: 2,597 gold and 28 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Miser's Locket | Old Mace | Old Leather Cap | Moonlit Jerkin | Sullen Staff | Restless Chain Shirt | Raven Hand Axe | Midnight Bow | Stubborn Bow | Jerkin of the Mind | Jerkin of the Mind | and 17 more | What did the work | Damage Gear 40%, Your weapon 21%, Iron Strike 21%, Arcane Blast 16%, Spell Echo 1% | Healing Mend 78%, Lifebond 9%, Kills 6%, Potions 6%, Stairs 1% | Mana Getting hit 75%, Catch Breath 15%, Stairs 5%, Arcane Feedback 3%, Potions 2% | Hits taken by you 66%, Guard 34% | Hurt most by Fallen Knight 56%, Bandit Archer 4%, Slag Golem 4%
BUTTONS: [1] Back to town
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Warrior Mage Priest: 176 then 175. Gear damage is 40 percent of my damage, more than any button. Steady as a rock. Fallen Knights are still the thing.; go Training hall; press 4; press 6"
```

```text
Call 14 of 85, run 2 of 40, about 0.6 hours played
Noted.
Training hall | Character level 78 | 17 talent points to spend | 14530 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Priest 74 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 17 | Last run | Talents · 17 of 26 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Put Mage in a slot to spend points here. | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Bl ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Priest 74 [4] ✕ [5] Classes [6] Ability bar 2 [7] Talents and builds 17* [8] Last run [9] Reset all [10] Adventurer POINTS [11] Priest POINTS
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 4; press Classes"
```

```text
Call 15 of 85, run 2 of 40, about 0.6 hours played
Training hall | Character level 78 | 26 talent points to spend | 14530 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 26 | Last run | Classes | Adventurer 78POINTS3 FOR YOUR BAR | always | Warrior 74 | Pyromancer 70 | Mage 74 | Priest 74 | Druid 70 | Rogue 70 | Paladin 70 | Necromancer 70 | Esotericist 70 | Ranger 70 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Mage in slot 1 | Mage 74 | 11,665 of 26,278 XP | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +2 spell power · next point at level 91 | +2 mana | Magic Missile Spell 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 4–6, plus your spell power | Arcane Blast Spell 7 mana · 2 turn cooldown | Goes off on an enemy up to 6 tiles away and hits everything in a 3x3 area. ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Classes* [4] Ability bar 3 [5] Talents and builds 26 [6] Last run [7] Adventurer 78POINTS3 FOR YOUR BAR always [8] Warrior 74 [9] Pyromancer 70 [10] Mage 74* [11] Priest 74 [12] Druid 70 [13] Rogue 70 [14] Paladin 70 [15] Necromancer 70 [16] Esotericist 70 [17] Ranger 70 [18] Apothecary 70 [19] Put Mage in slot 1
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 19; press 9; press Put Pyromancer in slot 2; press 17; press Put Ranger in slot 3; more; more"
```

```text
Call 16 of 85, run 2 of 40, about 0.6 hours played
... | Damage 5–8, plus your spell power | Blink 4 mana · 8 turn cooldown | Teleport up to 4 tiles in a straight line, past enemies, to the farthest open tile. | Mana Shield 3 mana · no cooldown | Raise a shield that takes hits on your mana before your Health, 1 mana for every 2 damage, once any Guard is gone. It stays up until you use it again or your mana runs out. | Starfall Spell 14 mana · 12 turn cooldown | Hit every enemy you can see, all at once. | Damage 4–6, plus your spell power
That was all of it.
Training hall | Character level 78 | 26 talent points to spend | 14530 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Mage 74 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Ranger 70 | ✕ | Classes | Ability bar | Talents and builds 26 | Last run | Classes | Adventurer 78POINTS | always | Warrior 74 | Pyromancer 70POINTS | slot 2 | Mage 74POINTS | slot 1 | Priest 74 | Druid 70 | Rogue 70 | Paladin 70 | Necromancer 70 | Esotericist 70 | Ranger 70POINTS | slot 3 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Ranger out | Ranger 70 | 0 of 17,949 XP | Kills things before they reach you, with aimed shots, traps and a jump back when they get close. Likes a bow, and a class that can take the hits that get through anyway. | Passive: Your hits do 15% more damage to enemies 3 or more tiles away. | Stat growth | +2 weapon damage · next point at level 91 | +0.1% crit per level (+3.9% for you) | +0% dodge per level (+1.9% for you) | Aimed Shot 2 mana · no cooldown | Shoot an enemy up to 6 tiles away for 180% weapon damage. It finds the gaps in armor, so armor doesn't help them. | Damage 38–68 (180% of your weapon's 21–38) | Snare Trap 3 mana · 3 turn cooldown | Set a trap on yo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Mage 74 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 26 [12] Last run [13] Adventurer 78POINTS always [14] Warrior 74 [15] Pyromancer 70POINTS slot 2 [16] Mage 74POINTS slot 1 [17] Priest 74 [18] Druid 70 [19] Rogue 70 [20] Paladin 70 [21] Necromancer 70 [22] Esotericist 70 [23] Ranger 70POINTS slot 3* [24] Apothecary 70 [25] Take Ranger out
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; press Ability bar"
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; press 15"
```

```text
Call 17 of 85, run 2 of 40, about 0.6 hours played
...ur tile. The first enemy to step on it takes 100% weapon damage and is Rooted for 3 turns. You can have 3 out at once. | Damage 21–38 (100% of your weapon's 21–38) | Volley 5 mana · 6 turn cooldown | Arrows come down on an enemy up to 6 tiles away and everything in the 3x3 area around it, for 80% weapon damage each. | Damage 17–30 (80% of your weapon's 21–38) | Disengage 3 mana · 10 turn cooldown | Jump up to 3 tiles away from the nearest enemy. Anything that was next to you is dazed for 1 turn. | STILL TO COME | Call the Hounds from a quest
Training hall | Character level 78 | 26 talent points to spend | 14530 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Mage 74 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Ranger 70 | ✕ | Classes | Ability bar | Talents and builds 26 | Last run | Ability bar · 5 / 5 | 1 | Arcane Blast | 7 mp | ✕ | 2 | Blink | 4 mp | ✕ | 3 | Mana Shield | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Mage | 5 Magic Missile 3 mp | 1 Arcane Blast 7 mp | 2 Blink 4 mp | 3 Mana Shield 3 mp | + Starfall 14 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Mage 74 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 26 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Magic Missile 3 mp [23] 1 Arcane Blast 7 mp [24] 2 Blink 4 mp [25] 3 Mana Shield 3 mp [26] + Starfall 14 mp [27] + Firebolt 3 mp [28] + Fireball 8 mp [29] + Wildfire 6 mp [30] + Flashfire 8 mp [31] + Aimed Shot 2 mp [32] + Snare Trap 3 mp [33] + Volley 5 mp [34] + Disengage 3 mp
```

```text
Call 18 of 85, run 2 of 40, about 0.6 hours played
That was all of it.
Training hall | Character level 78 | 26 talent points to spend | 14530 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Mage 74 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Ranger 70 | ✕ | Classes | Ability bar 1 | Talents and builds 26 | Last run | Ability bar · 4 / 5 | 1 | Arcane Blast | 7 mp | ✕ | 2 | Blink | 4 mp | ✕ | 3 | Empty | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Mage | 5 Magic Missile 3 mp | 1 Arcane Blast 7 mp | 2 Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Mage 74 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar 1* [11] Talents and builds 26 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 5 Magic Missile 3 mp [22] 1 Arcane Blast 7 mp [23] 2 Blink 4 mp [24] + Mana Shield 3 mp [25] + Starfall 14 mp [26] + Firebolt 3 mp [27] + Fireball 8 mp [28] + Wildfire 6 mp [29] + Flashfire 8 mp [30] + Aimed Shot 2 mp [31] + Snare Trap 3 mp [32] + Volley 5 mp [33] + Disengage 3 mp
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 2 Blink 4 mp; press 5 Magic Missile 3 mp; press + Fireball 8 mp; press + Bandage 3 mp; press + Aimed Shot 2 mp; press Talents and builds 26; press Pyromancer"
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; more"
```

```text
Call 19 of 85, run 2 of 40, about 0.6 hours played
Training hall | Character level 78 | 26 talent points to spend | 14530 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Mage 74 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Ranger 70 | ✕ | Classes | Ability bar | Talents and builds 26 | Last run | Talents · 26 of 26 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Pyromancer POINTS | Ranger POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | M ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Mage 74 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 26* [12] Last run [13] Adventurer POINTS [14] Mage POINTS [15] Pyromancer POINTS* [16] Ranger POINTS [17] + (Kindling) [18] + (Hot Hands)
```

```text
Call 20 of 85, run 2 of 40, about 0.6 hours played
...ilestone | Gain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Pyromancer level 75 | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Mage 74 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 26* [12] Last run [13] Adventurer POINTS [14] Mage POINTS [15] Pyromancer POINTS* [16] Ranger POINTS [17] + (Kindling) [18] + (Hot Hands)
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 17; press 17; press 17; press 18; press 18; press 18; press + (Pyre); press + (Pyre); press + (Pyre); press + (Slow Burn); press + (Slow Burn); press + (Slow Burn); press Mage POINTS"
```

```text
Call 21 of 85, run 2 of 40, about 0.6 hours played
Training hall | Character level 78 | 14 talent points to spend | 14530 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Mage 74 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Ranger 70 | ✕ | Classes | Ability bar | Talents and builds 14 | Last run | Talents · 14 of 26 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Pyromancer POINTS | Ranger POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Fe ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Mage 74 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 14* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Pyromancer POINTS [17] Ranger POINTS [18] + (Focus) [19] + (Deep Reserves)
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 19; press 19; press 19; press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); press Ranger POINTS; more"
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "look"
```

```text
Call 22 of 85, run 2 of 40, about 0.6 hours played
...edback | Milestone | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Milestone | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Mage level 75 | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Firebrand comes free with it: Every ability that hits an enemy also sets it Burning for 2 a turn, from any class.
Training hall | Character level 78 | 5 talent points to spend | 14530 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Mage 74 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Ranger 70 | ✕ | Classes | Ability bar | Talents and builds 5 | Last run | Talents · 5 of 26 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Pyromancer POINTS | Ranger POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots what i ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Mage 74 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 5* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Pyromancer POINTS [17] Ranger POINTS* [18] + (Eagle Eye) [19] + (Steady Hand)
```

```text
Call 23 of 85, run 2 of 40, about 0.6 hours played
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Mage 74 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Ranger 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 5* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Pyromancer POINTS [17] Ranger POINTS* [18] + (Eagle Eye) [19] + (Steady Hand)
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 19; press 19; press 19; press + (Leathers); press + (Leathers); key Escape; wear Whisperstring; wear Kindling Band; wear Faithful Chain Shirt 85; wear Ashen Marshal's Plate; enter delve 121; idle"
```

```text
Call 24 of 85, run 3 of 40, about 0.9 hours played
You equip Whisperstring (level 74) instead of Chief's Cleaver. It needs both hands, so Bitter Buckler has come off.
You equip Kindling Band (level 72) instead of Biscuit's Ring.
You equip Faithful Chain Shirt (level 85) instead of Ashen Marshal's Plate.
You equip Ashen Marshal's Plate (level 64) instead of Faithful Chain Shirt.
You fell on floor 175 of the Delve (The Fence got you), so the run is over: 887 kills in all.
You fell | Back to town | The Fence got you | From floor 121 down to floor 175, which is level 88 | Your deepest is floor 176. | Kept 118,080 experience and 121 of 243 gold | Kept your best find: Staff of the Mind | Lost everything else you found since the last landing | Already up in the bucket: 2,520 gold and 33 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Whisperstring | Saint Ursel's Rod | Solemn Jerkin | Moonlit Staff | Spiteful Hand Axe | Patient Amulet | Sharp Gloves | Chain Shirt of the Mind | Sharp Short Sword | Bow of the Mind | Bow of the Fox | and 22 more | What did the work | Damage Aimed Shot 50%, Your weapon 22%, Gear 20%, Fireball 3%, Arcane Blast 3% | Healing Bandage 60%, Potions 30%, Stairs 11% | Mana Catch Breath 46%, Kills 23%, Stairs 12%, Fire Eater 8%, Potions 7% | Hits taken by you 100% | Hurt most by Fence 17%, Siege Archer 15%, Crossbowman 13%
BUTTONS: [1] Back to town
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Mage Pyromancer Ranger fell on 175, same as the baseline, but it was the Ranger alone. Aimed Shot 50 percent, Fireball and Arcane Blast 3 each. No mana: the two casters just stood there. Dropping Arcane Blast to see if Fireball gets a go.; go Training hall; press Ability bar; press 1 Arcane Blast 7 mp; press + Disengage 3 mp; key Escape; enter delve 121; idle"
```

```text
Call 25 of 85, run 4 of 40, about 1.1 hours played
Noted.
You read an Escape Scroll, so the run is over: 945 kills in all.
Back in town | Back to town | From floor 121 down to floor 175, which is level 88 | Your deepest is floor 176. | 945 kills · 145278 XP earned (kept) | Banked 3052 gold and brought home 35 items (see your cottage). | Lowest Health: 1 of 165 · 9 Health Potions and 8 Mana Potions used | A sewer rat followed you home, took one sniff at the pet house and left. It needs mucking out. | An ember bat followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | The Fence's Gloves | Bramblegrip | The Fence's Gloves | Bright Staff | Faithful Mace | Proud Leather Cap | Hunter's Bow | Faithful Staff | Sturdy Chain Shirt | Ring of Precision | Sharp Short Sword | and 24 more | What did the work | Damage Aimed Shot 50%, Gear 22%, Your weapon 21%, Fireball 4%, Burning 2% | Healing Bandage 51%, Potions 29%, Stairs 20% | Mana Catch Breath 51%, Kills 20%, Stairs 13%, Potions 7%, Fire Eater 5% | Hits taken by you 100% | Hurt most by Fence 22%, Bandit Archer 13%, Heartrot 13%
BUTTONS: [1] Back to town
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Trip two, no Arcane Blast: 175 again, read a scroll at 1 Health. Fireball 4 percent. Mage was along for the ride, Pyromancer almost too, apart from Firebrand lighting arrows. Ranger carried it. Wanted a heal and a way to get mana.; go Training hall; press Classes; press Put; look"
```

```text
Call 26 of 85, run 4 of 40, about 1.1 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 81 | 1 talent point to spend | 20223 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Mage 77 | ✕ | Slot 2 | Pyromancer 74 | ✕ | Slot 3 | Ranger 74 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Classes | Adventurer 81POINTS | always | Warrior 74 | Pyromancer 74POINTS | slot 2 | Mage 77POINTS | slot 1 | Priest 74 | Druid 70 | Rogue 70 | Paladin 70 | Necromancer 70 | Esotericist 70 | Ranger 74POINTS | slot 3 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Ranger out | Its talent points come back to you to spend again. | Ranger 74 | 3,879 of 26,278 XP | Kills things before they reach you, with aimed shots, traps and a jump back when they get close. Likes a bow, and a class that can take the hits that get through anyway. | Passive: Your hits do 15% more damage to enemies 3 or more tiles away. | Stat growth | +2 weapon damage · next point at level 91 | +0.1% crit per level (+4.1% for you) | +0% dodge per level (+2% for you) | Aimed Shot ON YOUR BAR 2 mana · no cooldown | Shoot an enemy up to 6 tiles away for 180% weapon damage. It finds the gaps in armor, so armor doesn't help them. | Damage 23–40 (180% of your weapon's ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Mage 77 [4] ✕ [5] Slot 2 Pyromancer 74 [6] ✕ [7] Slot 3 Ranger 74 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Last run [13] Adventurer 81POINTS always [14] Warrior 74 [15] Pyromancer 74POINTS slot 2 [16] Mage 77POINTS slot 1 [17] Priest 74 [18] Druid 70 [19] Rogue 70 [20] Paladin 70 [21] Necromancer 70 [22] Esotericist 70 [23] Ranger 74POINTS slot 3* [24] Apothecary 70 [25] Take Ranger out
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 4; press 4; press 4; press Classes; press 8; press Put Warrior in slot 1; press Paladin; press Put Paladin in slot 2; press Apothecary; press Put Apothecary in slot 3; press Ability bar; more"
```

```text
Call 27 of 85, run 4 of 40, about 1.1 hours played
Button 8 was "✕" when you last looked, and it's "Warrior 74" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 81 | 27 talent points to spend | 20223 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 27 | Last run | Classes | Adventurer 81POINTS2 FOR YOUR BAR | always | Warrior 74 | Pyromancer 74 | Mage 77 | Priest 74 | Druid 70 | Rogue 70 | Paladin 70 | Necromancer 70 | Esotericist 70 | Ranger 74 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Ranger in slot 1 | Ranger 74 | 3,879 of 26,278 XP | Kills things before they reach you, with aimed shots, traps and a jump back when they get close. Likes a bow, and a class that can take the hits that get through anyway. | Passive: Your hits do 15% more damage to enemies 3 or more tiles away. | Stat growth | +2 weapon damage · next point at level 91 | +0.1% crit per level (+4.1% for you) | +0% dodge per level (+2% for you) | Aimed Shot 2 mana · no cooldown | Shoot an enemy up to 6 tiles away for 180% weapon damage. It finds the gaps in armor, so armor doesn't help them. | Snare Trap 3 mana · 3 turn  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Classes* [4] Ability bar 2 [5] Talents and builds 27 [6] Last run [7] Adventurer 81POINTS2 FOR YOUR BAR always [8] Warrior 74 [9] Pyromancer 74 [10] Mage 77 [11] Priest 74 [12] Druid 70 [13] Rogue 70 [14] Paladin 70 [15] Necromancer 70 [16] Esotericist 70 [17] Ranger 74* [18] Apothecary 70 [19] Put Ranger in slot 1
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 8; press Put Warrior in slot 1; press 14; press Put Paladin in slot 2; press 18; press Put Apothecary in slot 3; press Ability bar; more"
```

```text
Call 28 of 85, run 4 of 40, about 1.1 hours played
...cooldown | Set a trap on your tile. The first enemy to step on it takes 100% weapon damage and is Rooted for 3 turns. You can have 3 out at once. | Volley 5 mana · 6 turn cooldown | Arrows come down on an enemy up to 6 tiles away and everything in the 3x3 area around it, for 80% weapon damage each. | Disengage 3 mana · 10 turn cooldown | Jump up to 3 tiles away from the nearest enemy. Anything that was next to you is dazed for 1 turn. | STILL TO COME | Call the Hounds from a quest
Training hall | Character level 81 | 27 talent points to spend | 20223 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Warrior 74 | ✕ | Slot 2 | Paladin 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Ability bar · 5 / 5 | 1 | War Cry | 4 mp | ✕ | 2 | Bandage | 3 mp | ✕ | 3 | Charge | 5 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Iron Strike | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | 2 Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 5 Iron Strike 4 mp | 1 War Cry 4 mp | 3 Charge 5 mp | + Cleave 5 mp | Paladin | + Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Apothecary | + Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Warrior 74 [4] ✕ [5] Slot 2 Paladin 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 27 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] 2 Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Iron Strike 4 mp [23] 1 War Cry 4 mp [24] 3 Charge 5 mp [25] + Cleave 5 mp [26] + Holy Strike 3 mp [27] + Lay on Hands 6 mp [28] + Shield Slam 4 mp [29] + Holy Wrath 7 mp [30] + Salve 4 mp [31] + Field Brew 6 mp [32] + Acid Flask 6 mp [33] + Panacea 8 mp
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press Classes; press Paladin 70; more"
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; press Apothecary 70; more; more; press Talents and builds; press Paladin POINTS"
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; more; press Apothecary POINTS"
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; more"
```

```text
Call 29 of 85, run 4 of 40, about 1.1 hours played
That was all of it.
Training hall | Character level 81 | 27 talent points to spend | 20223 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Warrior 74 | ✕ | Slot 2 | Paladin 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Classes | Adventurer 81POINTS | always | Warrior 74POINTS | slot 1 | Pyromancer 74 | Mage 77 | Priest 74 | Druid 70 | Rogue 70 | Paladin 70POINTS | slot 2 | Necromancer 70 | Esotericist 70 | Ranger 74 | Apothecary 70POINTS | slot 3 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Paladin out | Paladin 70 | 0 of 17,949 XP | Stands in the fight and doesn't fall over. Its hits heal, and heals that would go to waste turn into Guard instead. It works with anything, and best next to another healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +4 Health · next point at level 82 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | Spell power · first point at level 91 | Holy Strike 3 mana · no cooldown | Hit an adjacent enemy for 120% weapon damage, and heal half the damage you do. | Damage 17–28 (120% of your weapon's 14–23) | Lay on Hands 6 mana · 15 turn coo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Warrior 74 [4] ✕ [5] Slot 2 Paladin 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 27 [12] Last run [13] Adventurer 81POINTS always [14] Warrior 74POINTS slot 1 [15] Pyromancer 74 [16] Mage 77 [17] Priest 74 [18] Druid 70 [19] Rogue 70 [20] Paladin 70POINTS slot 2* [21] Necromancer 70 [22] Esotericist 70 [23] Ranger 74 [24] Apothecary 70POINTS slot 3 [25] Take Paladin out
```

```text
Call 30 of 85, run 4 of 40, about 1.1 hours played
...ldown | Heal 71 Health (40% of your max Health), plus your spell power. | Heals 80 (71 base, +9 spell power) | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Damage 14–23 (100% of your weapon's 14–23) | Holy Wrath Spell 7 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. | Damage 15–19 (6–10 base, +9 spell power) | STILL TO COME | Divine Shield from a quest
That was all of it.
That was all of it.
Training hall | Character level 81 | 27 talent points to spend | 20223 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Warrior 74 | ✕ | Slot 2 | Paladin 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Apothecary POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Warrior 74 [4] ✕ [5] Slot 2 Paladin 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS [15] Paladin POINTS* [16] Apothecary POINTS [17] + (Fortitude) [18] + (Righteous)
```

```text
Call 31 of 85, run 4 of 40, about 1.1 hours played
...Retribution | Milestone | While you have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike costs 2 less mana. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Paladin level 75 | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Ready Shield | 0 / 3 | Shield Slam comes back 1 turn sooner per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Paladin level 100, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
Training hall | Character level 81 | 27 talent points to spend | 20223 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Warrior 74 | ✕ | Slot 2 | Paladin 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Apothecary POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Spend 9 more point ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Warrior 74 [4] ✕ [5] Slot 2 Paladin 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS [15] Paladin POINTS [16] Apothecary POINTS* [17] + (Herbalism) [18] + (Hardy)
```

```text
Call 32 of 85, run 4 of 40, about 1.1 hours played
...s above | Measured Dose | 0 / 3 | Panacea comes back 3 turns sooner per rank. | + | − | Iron Stomach | 0 / 3 | +1 armor per rank. | + | − | Bottled Mana | Milestone | Field Brew also makes a Mana Potion. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Cure-all | 0 / 3 | Panacea heals 5% more of your max Health per rank. | + | − | Wide Splash | 0 / 3 | Acid Flask comes back a turn sooner per rank. | + | − | Field Medic | Milestone | Salve costs no mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Apothecary level 75 | Vitality | 0 / 3 | +5 max Health per rank. | + | − | Distillation | 0 / 3 | Your potions do 10% more per rank. | + | − | Steady Pour | Milestone | Field Brew works twice a floor. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Apothecary level 100, and the Apothecary's capstone trial | Philosopher's Draught | Milestone | Capstone. Every potion you drink fills the other bar by the same share: Health Potions give mana, Mana Potions give Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Warrior 74 [4] ✕ [5] Slot 2 Paladin 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS [15] Paladin POINTS [16] Apothecary POINTS* [17] + (Herbalism) [18] + (Hardy)
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press Ability bar; press 1 War Cry 4 mp; press 2 Bandage 3 mp; press 3 Charge 5 mp; press 4 Catch Breath 0 mp; press 5 Iron Strike 4 mp; press + Lay on Hands 6 mp; press + Salve 4 mp; press + Acid Flask 6 mp; press + Cleave 5 mp; press + Holy Strike 3 mp; press Talents and builds 27; press Warrior POINTS"
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Apothecary POINTS"
```

```text
Call 33 of 85, run 4 of 40, about 1.1 hours played
Training hall | Character level 81 | 27 talent points to spend | 20223 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Warrior 74 | ✕ | Slot 2 | Paladin 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Apothecary POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Warrior 74 [4] ✕ [5] Slot 2 Paladin 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS* [15] Paladin POINTS [16] Apothecary POINTS [17] + (Heavy Blows) [18] + (Thick Skin)
```

```text
Call 34 of 85, run 4 of 40, about 1.1 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 81 | 12 talent points to spend | 20223 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Warrior 74 | ✕ | Slot 2 | Paladin 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Apothecary POINTS | Paladin tree · 9 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per r ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Warrior 74 [4] ✕ [5] Slot 2 Paladin 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Paladin POINTS* [17] Apothecary POINTS [18] Reset [19] − (Fortitude) [20] − (Righteous) [21] − (Deep Well) [22] + (Mercy) [23] + (Devotion) [24] + (Benevolence) [25] + (Heavy Shield) [26] + (Gleaming Shield)
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Benevolence); press + (Benevolence); press + (Benevolence); press Apothecary POINTS; press + (Hardy); press + (Hardy); press + (Hardy); press + (Herbalism); press + (Herbalism); press + (Herbalism); press + (Slow Release); press + (Slow Release); press + (Slow Release); key Escape; wear Chief's Cleaver; wear Bitter Buckler"
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "enter delve 121; idle"
```

```text
Call 35 of 85, run 4 of 40, about 1.1 hours played
You equip Chief's Cleaver (level 80) instead of Whisperstring.
You equip Bitter Buckler (level 59).
Millbrook | Biscuit | 20223 gold | Character level 81 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 36 of 85, run 5 of 40, about 1.5 hours played
You fell on floor 198 of the Delve (A Skeleton got you), so the run is over: 1226 kills in all.
You fell | Back to town | A Skeleton got you | From floor 121 down to floor 198, which is level 99 | That's the deepest you've been. It was floor 176. | Kept 231,679 experience and 261 of 523 gold | Kept your best find: Wayward Maul | Lost everything else you found since the last landing | Waiting for you past floor 180: Dusk Ring | Waiting for you past floor 190: Proud Mace | Already up in the bucket: 3,757 gold and 44 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Forgemaster's Maul | Miser's Locket | Ossuary Coat | Harrow Staff | Dusk Ring | Stubborn Tome | Proud Mace | Midnight Boots | Grim Ring | Widow's Greataxe | Iron Buckler | and 33 more | What did the work | Damage Holy Strike 29%, Gear 23%, Retribution 19%, Your weapon 11%, Acid Flask 8% | Healing Salve 49%, Holy Strike 33%, Potions 9%, Lay on Hands 7%, Stairs 3% | Mana Getting hit 90%, Stairs 5%, Potions 4%, Lay on Hands 2% | Hits taken by Guard 72%, you 28% | Hurt most by Siege Archer 21%, Fallen Knight 14%, Ash Cultist 12%
BUTTONS: [1] Back to town
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Warrior Paladin Apothecary: floor 198, level 99. Twenty-two floors past anything else. Holy Strike and Retribution, Salve and Guard. Guard took 72 percent of hits. Paladin did the work, Warrior paid for it, Apothecary was Salve. This feels far stronger than the others.; go Training hall; press 4; press 4; press 4; press Classes"
```

```text
Call 37 of 85, run 5 of 40, about 1.5 hours played
Noted.
Training hall | Character level 83 | 27 talent points to spend | 24241 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 4 | Talents and builds 27 | Last run | Classes | Adventurer 83POINTS4 FOR YOUR BAR | always | Warrior 77 | Pyromancer 74 | Mage 77 | Priest 74 | Druid 70 | Rogue 70 | Paladin 73 | Necromancer 70 | Esotericist 70 | Ranger 74 | Apothecary 73 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Apothecary in slot 1 | Apothecary 73 | 17,360 of 23,890 XP | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +4 Health · next point at level 82 | +2 mana | Spell power · first point at level 91 | Salve 4 mana · 6 turn cooldown | Heal 2 Health a turn for 5 turns. Your spell power adds to the total, spread over those turns. | Field Brew 6 mana · no cooldown | Once a floor, brew 1 Health Potion fro ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Classes* [4] Ability bar 4 [5] Talents and builds 27 [6] Last run [7] Adventurer 83POINTS4 FOR YOUR BAR always [8] Warrior 77 [9] Pyromancer 74 [10] Mage 77 [11] Priest 74 [12] Druid 70 [13] Rogue 70 [14] Paladin 73 [15] Necromancer 70 [16] Esotericist 70 [17] Ranger 74 [18] Apothecary 73* [19] Put Apothecary in slot 1
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 9; press Put Pyromancer in slot 1; press Ranger 74; press Put Ranger in slot 2; press Apothecary 73; press Put Apothecary in slot 3; press Ability bar 3; press + Salve 4 mp; press + Fireball 8 mp; press + Field Brew 6 mp; press + Catch Breath 0 mp; press + Aimed Shot 2 mp"
```

```text
Call 38 of 85, run 5 of 40, about 1.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 83 | 27 talent points to spend | 24241 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Pyromancer 74 | ✕ | Slot 2 | Ranger 74 | ✕ | Slot 3 | Apothecary 73 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Classes | Adventurer 83POINTS | always | Warrior 77 | Pyromancer 74POINTS | slot 1 | Mage 77 | Priest 74 | Druid 70 | Rogue 70 | Paladin 73 | Necromancer 70 | Esotericist 70 | Ranger 74POINTS | slot 2 | Apothecary 73POINTS | slot 3 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Apothecary out | Apothecary 73 | 17,360 of 23,890 XP | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +4 Health · next point at level 82 | +2 mana | Spell power · first point at level 91 | Salve 4 mana · 6 turn cooldown | Heal 2 Health a turn for 5 turns. Your spell power adds to the total, spread over those turns. | Field Brew 6 mana · no cooldown | Once a floor, brew 1 Health Potion from what's lying around. It goes in your pack. | Acid Flask Spell  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Pyromancer 74 [4] ✕ [5] Slot 2 Ranger 74 [6] ✕ [7] Slot 3 Apothecary 73 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 27 [12] Last run [13] Adventurer 83POINTS always [14] Warrior 77 [15] Pyromancer 74POINTS slot 1 [16] Mage 77 [17] Priest 74 [18] Druid 70 [19] Rogue 70 [20] Paladin 73 [21] Necromancer 70 [22] Esotericist 70 [23] Ranger 74POINTS slot 2 [24] Apothecary 73POINTS slot 3* [25] Take Apothecary out
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press Ability bar; press + Salve 4 mp; press + Fireball 8 mp; press + Field Brew 6 mp; press + Catch Breath 0 mp; press + Aimed Shot 2 mp; press Talents and builds 27"
```

```text
Call 39 of 85, run 5 of 40, about 1.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 83 | 27 talent points to spend | 24241 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Pyromancer 74 | ✕ | Slot 2 | Ranger 74 | ✕ | Slot 3 | Apothecary 73 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Ability bar · 5 / 5 | 1 | Firebolt | 3 mp | ✕ | 2 | Fireball | 8 mp | ✕ | 3 | Wildfire | 6 mp | ✕ | 4 | Flashfire | 8 mp | ✕ | 5 | Aimed Shot | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Pyromancer | 1 Firebolt 3 mp | 2 Fireball 8 mp | 3 Wildfire 6 mp | 4 Flashfire 8 mp | Ranger | 5 Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Apothecary | + Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Your bar's full. Take something off with its ✕ first, or drag Salve onto the one you want to swap out.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Pyromancer 74 [4] ✕ [5] Slot 2 Ranger 74 [6] ✕ [7] Slot 3 Apothecary 73 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 27 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Firebolt 3 mp [23] 2 Fireball 8 mp [24] 3 Wildfire 6 mp [25] 4 Flashfire 8 mp [26] 5 Aimed Shot 2 mp [27] + Snare Trap 3 mp [28] + Volley 5 mp [29] + Disengage 3 mp [30] + Salve 4 mp [31] + Field Brew 6 mp [32] + Acid Flask 6 mp [33] + Panacea 8 mp
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 22; press 3 Wildfire 6 mp; press 4 Flashfire 8 mp; press + Salve 4 mp; press + Field Brew 6 mp; press + Catch Breath 0 mp; press Talents and builds 27; press Pyromancer POINTS"
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Kindling); press + (Kindling); press + (Kindling); press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press + (Pyre); press + (Pyre); press + (Pyre); press + (Slow Burn); press + (Slow Burn); press + (Slow Burn); press Ranger POINTS; press + (Steady Hand); press + (Steady Hand); press + (Steady Hand)"
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Leathers); press + (Leathers); press + (Leathers); press Apothecary POINTS; press + (Hardy); press + (Hardy); press + (Hardy); press + (Herbalism); press + (Herbalism); press + (Herbalism); press + (Slow Release); press + (Slow Release); press + (Slow Release); key Escape; wear Whisperstring; enter delve 121"
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "idle"
```

```text
Call 40 of 85, run 5 of 40, about 1.5 hours played
Training hall | Character level 83 | 27 talent points to spend | 24241 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Pyromancer 74 | ✕ | Slot 2 | Ranger 74 | ✕ | Slot 3 | Apothecary 73 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Ranger POINTS | Apothecary POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Pyromancer 74 [4] ✕ [5] Slot 2 Ranger 74 [6] ✕ [7] Slot 3 Apothecary 73 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Adventurer POINTS [14] Pyromancer POINTS* [15] Ranger POINTS [16] Apothecary POINTS [17] + (Kindling) [18] + (Hot Hands)
```

```text
Call 41 of 85, run 5 of 40, about 1.5 hours played
Training hall | Character level 83 | 12 talent points to spend | 24241 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Pyromancer 74 | ✕ | Slot 2 | Ranger 74 | ✕ | Slot 3 | Apothecary 73 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Ranger POINTS | Apothecary POINTS | Ranger tree · 3 points Reset | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Tier 2 | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Yours | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Pyromancer 74 [4] ✕ [5] Slot 2 Ranger 74 [6] ✕ [7] Slot 3 Apothecary 73 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Pyromancer POINTS [16] Ranger POINTS* [17] Apothecary POINTS [18] Reset [19] + (Eagle Eye) [20] − (Steady Hand) [21] + (Strong Snares) [22] + (Leathers)
```

```text
Call 42 of 85, run 6 of 40, about 1.5 hours played
You equip Whisperstring (level 85) instead of Chief's Cleaver. It needs both hands, so Bitter Buckler has come off. You have another Whisperstring at level 74: say the level to pick that one.
Health 185 / 185 | Mana 17 / 17 | The Delve · floor 121, level 61 | Menu O
No enemies in sight.
Log: You climb down the ladder to floor 121.
Objectives: Objectives ▾ J | Level 61 down here | Next boss floor 125 | Next landing past floor 130 | Your deepest is floor 198
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Salve 4 mp [12] 2 Fireball 8 mp [13] 3 Field Brew 6 mp [14] 4 Catch Breath 0 mp [15] 5 Aimed Shot 2 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

```text
Call 43 of 85, run 6 of 40, about 1.9 hours played
You fell on floor 190 of the Delve (The Mire Mother got you), so the run is over: 1104 kills in all.
You fell | Back to town | The Mire Mother got you | From floor 121 down to floor 190, which is level 95 | Your deepest is floor 198. | Kept 161,476 experience and 250 of 500 gold | Kept your best find: Iron Buckler | Lost everything else you found since the last landing | Already up in the bucket: 3,291 gold and 40 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | The Fence's Gloves | Quiet Greataxe | Iron Gloves | Bright Greataxe | Old Hand Axe | Lucky Gloves | Proud Tome | Stubborn Leather Cap | Restless Buckler | Widow's Greataxe | Amulet of Precision | and 29 more | What did the work | Damage Aimed Shot 43%, Your weapon 36%, Gear 18%, Burning 3%, Fireball 1% | Healing Salve 46%, Potions 41%, Stairs 13% | Mana Catch Breath 49%, Kills 26%, Stairs 10%, Fire Eater 9%, Potions 7% | Hits taken by you 100% | Hurt most by Kobold Slinger 14%, Bog Witch 12%, Mire Mother 12%
BUTTONS: [1] Back to town
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Pyromancer Ranger Apothecary: floor 190. Aimed Shot 43, bow 36, Fireball 1 percent on 17 max mana. Pyromancer was along for the ride again. Ranger did it all, Apothecary's Salve and potions kept me up. I did without any armour or mana.; go Training hall; press 4; press 4; press 4; press Classes"
```

```text
Call 44 of 85, run 6 of 40, about 1.9 hours played
Noted.
Training hall | Character level 84 | 28 talent points to spend | 27782 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 84 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 28 | Last run | Classes | Adventurer 84POINTS3 FOR YOUR BAR | always | Warrior 77 | Pyromancer 76 | Mage 77 | Priest 74 | Druid 70 | Rogue 70 | Paladin 73 | Necromancer 70 | Esotericist 70 | Ranger 76 | Apothecary 75 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Apothecary in slot 1 | Apothecary 75 | 20,587 of 28,907 XP | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +4 Health · next point at level 82 | +2 mana | Spell power · first point at level 91 | Salve 4 mana · 6 turn cooldown | Heal 2 Health a turn for 5 turns. Your spell power adds to the total, spread over those turns. | Field Brew 6 mana · no cooldown | Once a floor, brew 1 Health Potion fro ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 84 [3] Classes* [4] Ability bar 3 [5] Talents and builds 28 [6] Last run [7] Adventurer 84POINTS3 FOR YOUR BAR always [8] Warrior 77 [9] Pyromancer 76 [10] Mage 77 [11] Priest 74 [12] Druid 70 [13] Rogue 70 [14] Paladin 73 [15] Necromancer 70 [16] Esotericist 70 [17] Ranger 76 [18] Apothecary 75* [19] Put Apothecary in slot 1
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 11; press Put Priest in slot 1; press 16; press Put Esotericist in slot 2; press 17; press Put Ranger in slot 3; press Esotericist 70; more"
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; press Talents and builds 28; press Esotericist POINTS; more; more"
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "more; more; press Ability bar"
```

```text
Call 45 of 85, run 6 of 40, about 1.9 hours played
...m what's lying around. It goes in your pack. | Acid Flask Spell 6 mana · 3 turn cooldown | Smashes on an enemy up to 5 tiles away. Everything in the 3x3 splash gets hit. | Damage 4–6, plus your spell power | Panacea 8 mana · 20 turn cooldown | Heal 30% of your max Health, plus your spell power, and get back 15% of your max mana.
Training hall | Character level 84 | 28 talent points to spend | 27782 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 84 | Slot 1 | Priest 74 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Ranger 76 | ✕ | Classes | Ability bar | Talents and builds 28 | Last run | Classes | Adventurer 84POINTS | always | Warrior 77 | Pyromancer 76 | Mage 77 | Priest 74POINTS | slot 1 | Druid 70 | Rogue 70 | Paladin 73 | Necromancer 70 | Esotericist 70POINTS | slot 2 | Ranger 76POINTS | slot 3 | Apothecary 75 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Esotericist out | Esotericist 70 | 0 of 17,949 XP | Makes mana out of variety. Every ability you haven't used lately pays you back, so it wants a full bar and a different button every turn. | Passive: Fresh Mind gives you 2 mana for using an ability that isn't one of the last 2 you used. Abilities that cost nothing don't count. | Stat growth | +1 spell power · next point at level 73 | +2 mana · next point at level 91 | Recollection Spell 2 mana · no cooldown | Hit an enemy up to 6 tiles away. It does 1 more damage for every turn since you last used it, up to 8 more. | Damage 13–15 (2–4 base, +11 spell power) | Reprise 4 mana · 8 turn cooldown | Your next abili ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 84 [3] Slot 1 Priest 74 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Ranger 76 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 28 [12] Last run [13] Adventurer 84POINTS always [14] Warrior 77 [15] Pyromancer 76 [16] Mage 77 [17] Priest 74POINTS slot 1 [18] Druid 70 [19] Rogue 70 [20] Paladin 73 [21] Necromancer 70 [22] Esotericist 70POINTS slot 2* [23] Ranger 76POINTS slot 3 [24] Apothecary 75 [25] Take Esotericist out
```

```text
Call 46 of 85, run 6 of 40, about 1.9 hours played
...ty costs no mana and doesn't go on cooldown. | Litany Spell 6 mana · 4 turn cooldown | Hit an enemy up to 6 tiles away once for each different ability among the last 3 you used. | Damage 14–15 (3–4 base, +11 spell power) | Forgotten Rite Spell 10 mana · 12 turn cooldown | Hit every enemy you can see. It does 1 more damage for each different ability you've used on this floor, up to 10 more. | Damage 14–16 (3–5 base, +11 spell power) | STILL TO COME | Perfect Recall from a quest
That was all of it.
That was all of it.
Training hall | Character level 84 | 28 talent points to spend | 27782 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 84 | Slot 1 | Priest 74 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Ranger 76 | ✕ | Classes | Ability bar | Talents and builds 28 | Last run | Talents · 28 of 28 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Esotericist POINTS | Ranger POINTS | Esotericist tree · 0 points | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise covers your next two abilities, not ju ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 84 [3] Slot 1 Priest 74 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Ranger 76 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 28* [12] Last run [13] Adventurer POINTS [14] Priest POINTS [15] Esotericist POINTS* [16] Ranger POINTS [17] + (Studious) [18] + (Obscure Lore)
```

```text
Call 47 of 85, run 6 of 40, about 1.9 hours played
...st one. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Chorus | 0 / 3 | Litany's hits do 1 more damage per rank. | + | − | Mnemonic Ward | 0 / 3 | Every fresh ability also gives you 1 Guard per rank. | + | − | Antiphon | Milestone | Litany hits one more time. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Ritualist | 0 / 3 | Forgotten Rite can build up 3 more damage per rank. | + | − | Eidetic | 0 / 3 | +5% spell damage per rank. | + | − | Tabula Rasa | Milestone | Reprise also brings every recharging ability 3 turns closer. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Esotericist level 75 | Cantor | 0 / 3 | Litany costs 1 less mana per rank. | + | − | Novelty | 0 / 3 | Fresh abilities do 5% more damage per rank. | + | − | Short Memory | Milestone | Only the last ability you used counts as recent, not the last 2. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Esotericist level 100, and the Esotericist's capstone trial | The Unrepeated | Milestone | Capstone. Fresh Mind gives double mana, and fresh abilities do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
Training hall | Character level 84 | 28 talent points to spend | 27782 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 84 | Slot 1 | Priest 74 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Ranger 76 | ✕ | Classes | Ability bar | Talents and builds 28 | Last run | Ability bar · 5 / 5 | 1 | Blessing | 5 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Radiance | 8 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Mend | 5 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 5 Mend 5 mp | 1 Blessing 5 mp | 2 Guardian Spirit 7 mp | 3 Radiance 8 mp | + Consecrate 8 mp | Esotericist | + Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 84 [3] Slot 1 Priest 74 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Ranger 76 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 28 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Mend 5 mp [23] 1 Blessing 5 mp [24] 2 Guardian Spirit 7 mp [25] 3 Radiance 8 mp [26] + Consecrate 8 mp [27] + Recollection 2 mp [28] + Reprise 4 mp [29] + Litany 6 mp [30] + Forgotten Rite 10 mp [31] + Aimed Shot 2 mp [32] + Snare Trap 3 mp [33] + Volley 5 mp [34] + Disengage 3 mp
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1 Blessing 5 mp; press 2 Guardian Spirit 7 mp; press 3 Radiance 8 mp; press 4 Catch Breath 0 mp; press 5 Mend 5 mp; press + Mend 5 mp; press + Litany 6 mp; press + Recollection 2 mp; press + Forgotten Rite 10 mp; press + Aimed Shot 2 mp; press Talents and builds 28; press Esotericist POINTS"
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Studious); press + (Studious); press + (Studious); press + (Obscure Lore); press + (Obscure Lore); press + (Obscure Lore); press + (Insight); press + (Insight); press + (Insight); press + (Long Recall); press + (Long Recall); press + (Long Recall); press Priest POINTS; press + (Greater Mend); press + (Greater Mend); press + (Greater Mend)"
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Devotion); press + (Devotion); press + (Devotion); press + (Renewal); press + (Renewal); press + (Renewal); press Ranger POINTS; press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); press + (Leathers); press + (Leathers); press + (Leathers); key Escape; wear Saint Ursel's Rod; items"
```

```text
Call 48 of 85, run 6 of 40, about 1.9 hours played
Training hall | Character level 84 | 28 talent points to spend | 27782 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 84 | Slot 1 | Priest 74 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Ranger 76 | ✕ | Classes | Ability bar | Talents and builds 28 | Last run | Talents · 28 of 28 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Esotericist POINTS | Ranger POINTS | Esotericist tree · 0 points | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise covers your next two abilities, not ju ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 84 [3] Slot 1 Priest 74 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Ranger 76 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 28* [12] Last run [13] Adventurer POINTS [14] Priest POINTS [15] Esotericist POINTS* [16] Ranger POINTS [17] + (Studious) [18] + (Obscure Lore)
```

```text
Call 49 of 85, run 6 of 40, about 1.9 hours played
Training hall | Character level 84 | 13 talent points to spend | 27782 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 84 | Slot 1 | Priest 74 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Ranger 76 | ✕ | Classes | Ability bar | Talents and builds 13 | Last run | Talents · 13 of 28 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Esotericist POINTS | Ranger POINTS | Priest tree · 3 points Reset | Tier 1 | Greater Mend | 3 / 3 | Mend heals 2 more per rank. (+6 healing total) | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing c ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 84 [3] Slot 1 Priest 74 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Ranger 76 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 13* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Priest POINTS* [16] Esotericist POINTS [17] Ranger POINTS [18] Reset [19] − (Greater Mend) [20] + (Devotion) [21] + (Shield of Faith) [22] + (Renewal)
```

```text
Call 50 of 85, run 6 of 40, about 1.9 hours played
You equip Saint Ursel's Rod (level 67) instead of Whisperstring.
ON YOU: [ring] Ring of Spite (unique, level 69, ring): Anything that hits you up close takes 12 damage, Your hits do 25% more damage while you're under half Health, +20 Health, +3 armor, It's always a little too tight, and it takes that out on everyone. | [weapon] Saint Ursel's Rod (unique, level 67, weapon): 3–5 damage, two-handed, Gain 11 Guard each time you kill something, +30% spell damage, +14 Health, +4 armor, +6 spell power, +2 mana each time you kill something, Saint Ursel believed in a good defence. Mostly other people's. | [chest] Ashen Marshal's Plate (unique, level 64, chest): You take 8% less damage for each enemy next to you after the first, +10 armor, +19 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Ram's Brow (unique, level 71, helmet): Your weapon hits do extra damage, 30% of your armor, +6 armor, +21 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Corpse-Candle (unique, level 69, amulet): Whatever you kill bursts, doing 14 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +4 spell power, +13 Health, A stub of grave-wax on a chain. It lights itself. | [boots] Cobbler's Last Hope (unique, level 70, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +13 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Kindling Band (unique, level 72, ring): Your critical hits set enemies Burning for 7 damage a turn, Your hits do 15% more damage to Burning enemies, +6% crit chance, +12 Health, It's warm to the touch, and warmer the closer you get to something on fire.
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Ossuary Coat (unique, level 82, chest): Gain 17 Guard each time you kill something, +14 armor, +23 Health, Every plate is a shoulder blade. Every one of them belonged to someone stubborn. {if equipped: +4 Health, +4 armor} | Iron Buckler (rare, level 94, offhand): +12 armor, +7 mana {if equipped: -14 Health, +8 armor, +7 mana, -6 spell power} | Amulet of Precision (magic, level 92, amulet): +4% crit chance {if equipped: -13 Health, -4 spell power} | Harrow Staff (rare, level 92, weapon): 3–5 damage, two-handed, +20% spell damage, +12 spell power, +2 mana each time you kill something, +4% dodge, +22 Health {if equipped: +8 Health, -4 armor, +6 spell power} | Dusk Ring (rare, level 92, ring): +10% XP earned, +28% chance of magic or better gear {if equipped: -20 Health, -3 armor} | Stubborn Tome (rare, level 92, offhand): +10% spell damage, +9 spell power, +4% crit chance, +7 mana {if equipped: -14 Health, -4 armor, +7 mana, +3 spell power} | Ring of Fortune (magic, level 92, ring): +28% chance of magic or better gear {if equipped: -20 Health, -3 armor} | Greataxe of Precision (magic, level 92, weapon): 15–44 damage, two-handed, +4% crit chance {if equipped: +25.5 damage, -14 Health, -4 armor, -6 spell power} | Proud Mace (rare, level 92, weapon): 18–22 damage, +7 mana, +3 weapon damage {if equipped: +19 damage, -14 Health, -4 armor, +7 mana, -6 spell power} | Wayward Maul (rare, level 92, weapon): 26–33 damage, two-handed, +4% dodge, +5 spell power {if equipped: +25.5 damage, -14 Health, -4 armor, -1 spell power} | Amulet of Precision (magic, level 92, amulet): +4% crit chance {if equipped: -13 Health, -4 spell power} | Boots of Vigor (magic, level 91, boots): +2% dodge, +22 Health {if equipped: +9 Health} | Leather Cap of Embers (magic, level 90, helmet): +11 Health, +4 spell power {if equipped: -10 Health, -6 armor, +4 spell power} | Iron Gloves (rare, level 90, gloves): +2% crit chance, +7 mana, +4 spell power, +28% gold found {if equipped: -18 Health, +7 mana} | Sturdy Chain Shirt (magic, level 89, chest): +12 armor {if equipped: -19 Health, +2 armor} | Sharp Gloves (magic, level 87, gloves): +2% crit chance, +3 weapon damage {if equipped: +3 damage, -18 Health, -4 spell power} | Midnight Boots (rare, level 87, boots): +6% dodge, +5 armor, +4 spell power {if equipped: -13 Health, +5 armor, +4 spell power} | Proud Leather Cap (rare, level 85, helmet): +31 Health, +4 spell power, +4% crit chance {if equipped: +10 Health, -6 armor, +4 spell power} (and 378 more, lower level)
Millbrook | Biscuit | 27782 gold | Character level 84 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "wear Whisperstring 85; wear Ossuary Coat; enter delve 121; idle"
```

```text
Call 51 of 85, run 7 of 40, about 2.3 hours played
You equip Whisperstring (level 85) instead of Saint Ursel's Rod.
You equip Ossuary Coat (level 82) instead of Ashen Marshal's Plate.
You fell on floor 191 of the Delve (A Fallen Knight got you), so the run is over: 1191 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 121 down to floor 191, which is level 96 | Your deepest is floor 198. | Kept 187,443 experience and 14 of 29 gold | Kept your best find: Bow of Embers | Lost everything else you found since the last landing | Already up in the bucket: 3,940 gold and 41 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Chief's Cleaver | Ashen Marshal's Plate | Moonlit Bow | Winter Gloves | Winter Short Sword | Border Boots | Harrow Gloves | Grim Ring | Harvest Leather Cap | Nameless Hand Axe | Widow's Gloves | and 30 more | What did the work | Damage Litany 23%, Gear 22%, Aimed Shot 18%, Forgotten Rite 18%, Recollection 9% | Healing Mend 43%, Potions 27%, Lifebond 14%, Kills 9%, Stairs 7% | Mana Not repeating yourself 92%, Stairs 5%, Potions 3% | Hits taken by you 66%, Guard 34% | Hurt most by Fallen Knight 41%, Slag Golem 11%, Forgemaster 10%
BUTTONS: [1] Back to town
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Priest Esotericist Ranger: 191, level 96. The nicest spread I have had: Litany 23, Aimed Shot 18, Forgotten Rite 18, and mana 92 percent from just not repeating myself. All three did something. Mend and Litany pair well. Fallen Knight got me.; go Training hall; press 4; press 4; press 4; press Classes"
```

```text
Call 52 of 85, run 7 of 40, about 2.3 hours played
Noted.
Training hall | Character level 85 | 28 talent points to spend | 31736 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 85 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 4 | Talents and builds 28 | Last run | Classes | Adventurer 85POINTS4 FOR YOUR BAR | always | Warrior 77 | Pyromancer 76 | Mage 77 | Priest 76 | Druid 70 | Rogue 70 | Paladin 73 | Necromancer 70 | Esotericist 73 | Ranger 77 | Apothecary 75 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Ranger in slot 1 | Ranger 77 | 32,836 of 34,978 XP | Kills things before they reach you, with aimed shots, traps and a jump back when they get close. Likes a bow, and a class that can take the hits that get through anyway. | Passive: Your hits do 15% more damage to enemies 3 or more tiles away. | Stat growth | +2 weapon damage · next point at level 91 | +0.1% crit per level (+4.3% for you) | +0% dodge per level (+2.1% for you) | Aimed Shot 2 mana · no cooldown | Shoot an enemy up to 6 tiles away for 180% weapon damage. It finds the gaps in armor, so armor doesn't help them. | Snare Trap 3 mana · 3 tu ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 85 [3] Classes* [4] Ability bar 4 [5] Talents and builds 28 [6] Last run [7] Adventurer 85POINTS4 FOR YOUR BAR always [8] Warrior 77 [9] Pyromancer 76 [10] Mage 77 [11] Priest 76 [12] Druid 70 [13] Rogue 70 [14] Paladin 73 [15] Necromancer 70 [16] Esotericist 73 [17] Ranger 77* [18] Apothecary 75 [19] Put Ranger in slot 1
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 8; press Put Warrior in slot 1; press 9; press Put Pyromancer in slot 2; press 17; press Put Ranger in slot 3; press Ability bar; more"
```

```text
Call 53 of 85, run 7 of 40, about 2.3 hours played
...rn cooldown | Set a trap on your tile. The first enemy to step on it takes 100% weapon damage and is Rooted for 3 turns. You can have 3 out at once. | Volley 5 mana · 6 turn cooldown | Arrows come down on an enemy up to 6 tiles away and everything in the 3x3 area around it, for 80% weapon damage each. | Disengage 3 mana · 10 turn cooldown | Jump up to 3 tiles away from the nearest enemy. Anything that was next to you is dazed for 1 turn. | STILL TO COME | Call the Hounds from a quest
Training hall | Character level 85 | 28 talent points to spend | 31736 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 85 | Slot 1 | Warrior 77 | ✕ | Slot 2 | Pyromancer 76 | ✕ | Slot 3 | Ranger 77 | ✕ | Classes | Ability bar | Talents and builds 28 | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | War Cry | 4 mp | ✕ | 3 | Charge | 5 mp | ✕ | 4 | Cleave | 5 mp | ✕ | 5 | Firebolt | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Iron Strike 4 mp | 2 War Cry 4 mp | 3 Charge 5 mp | 4 Cleave 5 mp | Pyromancer | 5 Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 85 [3] Slot 1 Warrior 77 [4] ✕ [5] Slot 2 Pyromancer 76 [6] ✕ [7] Slot 3 Ranger 77 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 28 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Iron Strike 4 mp [23] 2 War Cry 4 mp [24] 3 Charge 5 mp [25] 4 Cleave 5 mp [26] 5 Firebolt 3 mp [27] + Fireball 8 mp [28] + Wildfire 6 mp [29] + Flashfire 8 mp [30] + Aimed Shot 2 mp [31] + Snare Trap 3 mp [32] + Volley 5 mp [33] + Disengage 3 mp
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1 Iron Strike 4 mp; press 2 War Cry 4 mp; press 3 Charge 5 mp; press 4 Cleave 5 mp; press 5 Firebolt 3 mp; press + Bandage 3 mp; press + Fireball 8 mp; press + Iron Strike 4 mp; press + Cleave 5 mp; press + Aimed Shot 2 mp; press Talents and builds 28; press Warrior POINTS; press + (Thick Skin); press + (Thick Skin); press + (Thick Skin)"
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); press + (Heavy Blows); press + (Heavy Blows); press + (Heavy Blows); press Pyromancer POINTS; press + (Kindling); press + (Kindling); press + (Kindling); press + (Hot Hands); press + (Hot Hands); press + (Hot Hands)"
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Pyre); press + (Pyre); press + (Pyre); press + (Slow Burn); press + (Slow Burn); press + (Slow Burn); press Ranger POINTS; press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); press + (Leathers); key Escape; wear Chief's Cleaver; wear Iron Buckler; enter delve 121; idle"
```

```text
Call 54 of 85, run 7 of 40, about 2.3 hours played
Training hall | Character level 85 | 25 talent points to spend | 31736 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 85 | Slot 1 | Warrior 77 | ✕ | Slot 2 | Pyromancer 76 | ✕ | Slot 3 | Ranger 77 | ✕ | Classes | Ability bar | Talents and builds 25 | Last run | Talents · 25 of 28 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Pyromancer POINTS | Ranger POINTS | Warrior tree · 3 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 85 [3] Slot 1 Warrior 77 [4] ✕ [5] Slot 2 Pyromancer 76 [6] ✕ [7] Slot 3 Ranger 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 25* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS* [16] Pyromancer POINTS [17] Ranger POINTS [18] Reset [19] + (Heavy Blows) [20] − (Thick Skin) [21] + (Rallying Cry) [22] + (Battle Rhythm)
```

```text
Call 55 of 85, run 7 of 40, about 2.3 hours played
Training hall | Character level 85 | 10 talent points to spend | 31736 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 85 | Slot 1 | Warrior 77 | ✕ | Slot 2 | Pyromancer 76 | ✕ | Slot 3 | Ranger 77 | ✕ | Classes | Ability bar | Talents and builds 10 | Last run | Talents · 10 of 28 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Pyromancer POINTS | Ranger POINTS | Pyromancer tree · 6 points Reset | Tier 1 | Kindling | 3 / 3 | Firebolt's Burn does 1 more damage a turn per rank. (+3 a turn total) | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Your ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 85 [3] Slot 1 Warrior 77 [4] ✕ [5] Slot 2 Pyromancer 76 [6] ✕ [7] Slot 3 Ranger 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 10* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Pyromancer POINTS* [17] Ranger POINTS [18] Reset [19] − (Kindling) [20] − (Hot Hands) [21] + (Pyre) [22] + (Slow Burn) [23] + (Searing) [24] + (Heat Shield)
```

```text
Call 56 of 85, run 8 of 40, about 2.7 hours played
You equip Chief's Cleaver (level 80) instead of Whisperstring. You have another Chief's Cleaver at level 75: say the level to pick that one.
You equip Iron Buckler (level 94). You have another Iron Buckler at level 82: say the level to pick that one.
You fell on floor 203 of the Delve (A Kobold Digger got you), so the run is over: 1319 kills in all.
You fell | Back to town | A Kobold Digger got you | From floor 121 down to floor 203, which is level 102 | That's the deepest you've been. It was floor 198. | Kept 291,332 experience and 51 of 102 gold | Lost everything else you found since the last landing | Waiting for you past floor 200: Heart of the Hollow | Already up in the bucket: 4,450 gold and 54 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Heart of the Hollow | Lucky Copper | Iron Jerkin | Bitter Hand Axe | Midnight Jerkin | Hunter's Amulet | Moonlit Tome | Wayward Leather Cap | Moonlit Short Sword | Stubborn Short Sword | Moonlit Ring | and 43 more | What did the work | Damage Aimed Shot 44%, Fireball 25%, Gear 13%, Burning 7%, Iron Strike 6% | Healing Bandage 62%, Stairs 29%, Potions 9% | Mana Getting hit 46%, Kills 34%, Fire Eater 10%, Stairs 7%, Potions 3% | Hits taken by Guard 70%, you 30% | Hurt most by Drowned 20%, Fallen Knight 16%, Ash Cultist 13% | Never used Cleave (Aimed Shot always goes first)
BUTTONS: [1] Back to town
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Warrior Pyromancer Ranger: floor 203, past everything. Fireball 25 percent the moment a Warrior was there to make mana. Guard took 70 percent of hits. All three pulled weight. Cleave never fired, Aimed Shot always goes first.; items; more"
```

```text
Call 57 of 85, run 8 of 40, about 2.7 hours played
Noted.
ON YOU: [ring] Ring of Spite (unique, level 69, ring): Anything that hits you up close takes 12 damage, Your hits do 25% more damage while you're under half Health, +20 Health, +3 armor, It's always a little too tight, and it takes that out on everyone. | [weapon] Chief's Cleaver (unique, level 80, weapon): 16–33 damage, Your hits do 20% more damage to elites and bosses, +15 Health, +3 weapon damage, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Ossuary Coat (unique, level 82, chest): Gain 17 Guard each time you kill something, +14 armor, +23 Health, Every plate is a shoulder blade. Every one of them belonged to someone stubborn. | [helmet] Ram's Brow (unique, level 71, helmet): Your weapon hits do extra damage, 30% of your armor, +6 armor, +21 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Corpse-Candle (unique, level 69, amulet): Whatever you kill bursts, doing 14 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +4 spell power, +13 Health, A stub of grave-wax on a chain. It lights itself. | [boots] Cobbler's Last Hope (unique, level 70, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +13 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Kindling Band (unique, level 72, ring): Your critical hits set enemies Burning for 7 damage a turn, Your hits do 15% more damage to Burning enemies, +6% crit chance, +12 Health, It's warm to the touch, and warmer the closer you get to something on fire. | [offhand] Iron Buckler (rare, level 94, offhand): +12 armor, +7 mana
IN YOUR STASH, highest level first: Maul of Precision (magic, level 97, weapon): 27–34 damage, two-handed, +4% crit chance {if equipped: +3 damage, -15 Health, -12 armor, -7 mana} | Chain Shirt of Vigor (magic, level 97, chest): +8 armor, +23 Health {if equipped: -6 armor} | Iron Jerkin (rare, level 97, chest): +19 Health, +5 spell power, +4% dodge, +6 armor {if equipped: -4 Health, -8 armor, +5 spell power} | Bitter Hand Axe (rare, level 97, weapon): 11–31 damage, +23 Health, +4% crit chance, +5 spell power {if equipped: -6.5 damage, +8 Health, +5 spell power} | Greataxe of the Fox (magic, level 97, weapon): 15–46 damage, two-handed, +4% dodge {if equipped: +3 damage, -15 Health, -12 armor, -7 mana} | Gilded Gloves (magic, level 97, gloves): +2% crit chance, +29% gold found {if equipped: -18 Health, -4 spell power} | Tome of Embers (magic, level 97, offhand): +10% spell damage, +9 spell power {if equipped: -12 armor, -7 mana, +9 spell power} | Heart of the Hollow (unique, level 97, amulet): Crits do 35% more damage, Your hits do 25% more damage to enemies under 30% Health, +4% crit chance, +27 Health, It came out of the deepest dark anyone's been to, and it's still beating. {if equipped: +14 Health, -4 spell power} | Gloves of the Mind (magic, level 96, gloves): +2% crit chance, +7 mana {if equipped: -18 Health, +7 mana, -4 spell power} | Bow of Precision (magic, level 95, weapon): 11–22 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% crit chance {if equipped: -11 damage, -15 Health, -12 armor, -7 mana} | Ring of the Mind (magic, level 95, ring): +7 mana {if equipped: -20 Health, -3 armor, +7 mana} | Gilded Amulet (magic, level 95, amulet): +29% gold found {if equipped: -13 Health, -4 spell power} | Dusk Ring (rare, level 92, ring): +10% XP earned, +28% chance of magic or better gear {if equipped: -20 Health, -3 armor} | Stubborn Tome (rare, level 92, offhand): +10% spell damage, +9 spell power, +4% crit chance, +7 mana {if equipped: -12 armor, +9 spell power} | Boots of Vigor (magic, level 91, boots): +2% dodge, +22 Health {if equipped: +9 Health} | Leather Cap of Embers (magic, level 90, helmet): +11 Health, +4 spell power {if equipped: -10 Health, -6 armor, +4 spell power} | Border Boots (rare, level 90, boots): +2% dodge, +28% chance of magic or better gear, +7 mana {if equipped: -13 Health, +7 mana} | Leather Cap of Precision (magic, level 87, helmet): +10 Health, +4% crit chance {if equipped: -11 Health, -6 armor} (and 473 more, lower level)
That was all of it.
Millbrook | Biscuit | 36237 gold | Character level 87 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "go Training hall; press 4; press 4; press 4; press Classes; press 8; press Put Warrior in slot 1; press 11; press Put Priest in slot 2; press 10; press Put Mage in slot 3; press Ability bar"
```

```text
Call 58 of 85, run 8 of 40, about 2.7 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 87 | 29 talent points to spend | 36237 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 87 | Slot 1 | Warrior 79 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 29 | Last run | Classes | Adventurer 87POINTS | always | Warrior 79POINTS | slot 1 | Pyromancer 78 | Mage 77 | Priest 76 | Druid 70 | Rogue 70 | Paladin 73 | Necromancer 70 | Esotericist 73 | Ranger 80 | Apothecary 75 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Pyromancer in slot 2 | Pyromancer 78 | 33,906 of 38,474 XP | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +2 spell power | +0% crit per level (+2.2% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 3–5, plus your spell power · Burning 2 a turn for 3 turns | Fireball Spell 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles away. Everything in the 3x3 blast gets hit and starts Burning. | Damage 4–7, plus your sp ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 87 [3] Slot 1 Warrior 79 [4] ✕ [5] Classes* [6] Ability bar [7] Talents and builds 29 [8] Last run [9] Adventurer 87POINTS always [10] Warrior 79POINTS slot 1 [11] Pyromancer 78* [12] Mage 77 [13] Priest 76 [14] Druid 70 [15] Rogue 70 [16] Paladin 73 [17] Necromancer 70 [18] Esotericist 73 [19] Ranger 80 [20] Apothecary 75 [21] Put Pyromancer in slot 2
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 13; press Put Priest in slot 2; press Mage 77; press Put Mage in slot 3; press Ability bar"
```

```text
Call 59 of 85, run 8 of 40, about 2.7 hours played
Training hall | Character level 87 | 29 talent points to spend | 36237 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 87 | Slot 1 | Warrior 79 | ✕ | Slot 2 | Priest 76 | ✕ | Slot 3 | Mage 77 | ✕ | Classes | Ability bar | Talents and builds 29 | Last run | Ability bar · 5 / 5 | 1 | Bandage | 3 mp | ✕ | 2 | Iron Strike | 4 mp | ✕ | 3 | War Cry | 4 mp | ✕ | 4 | Charge | 5 mp | ✕ | 5 | Cleave | 5 mp | ✕ | Adventurer | + Throw Rock 2 mp | 1 Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 2 Iron Strike 4 mp | 3 War Cry 4 mp | 4 Charge 5 mp | 5 Cleave 5 mp | Priest | + Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 87 [3] Slot 1 Warrior 79 [4] ✕ [5] Slot 2 Priest 76 [6] ✕ [7] Slot 3 Mage 77 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 29 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] 1 Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 2 Iron Strike 4 mp [23] 3 War Cry 4 mp [24] 4 Charge 5 mp [25] 5 Cleave 5 mp [26] + Mend 5 mp [27] + Blessing 5 mp [28] + Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] + Magic Missile 3 mp [32] + Arcane Blast 7 mp [33] + Blink 4 mp [34] + Mana Shield 3 mp [35] + Starfall 14 mp
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1 Bandage 3 mp; press 2 Iron Strike 4 mp; press 3 War Cry 4 mp; press 4 Charge 5 mp; press 5 Cleave 5 mp; press + Mend 5 mp; press + Guardian Spirit 7 mp; press + Iron Strike 4 mp; press + Catch Breath 0 mp; press + Arcane Blast 7 mp; press Talents and builds 29; press Warrior POINTS; press + (Thick Skin); press + (Thick Skin); press + (Thick Skin)"
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); press Priest POINTS; press + (Greater Mend); press + (Greater Mend); press + (Greater Mend); press + (Devotion); press + (Devotion); press + (Devotion); press + (Renewal); press + (Renewal); press + (Renewal)"
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press Mage POINTS; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); key Escape; wear Chief's Cleaver 80; enter delve 121; idle"
```

```text
Call 60 of 85, run 8 of 40, about 2.7 hours played
Training hall | Character level 87 | 26 talent points to spend | 36237 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 87 | Slot 1 | Warrior 79 | ✕ | Slot 2 | Priest 76 | ✕ | Slot 3 | Mage 77 | ✕ | Classes | Ability bar | Talents and builds 26 | Last run | Talents · 26 of 29 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Warrior tree · 3 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once t ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 87 [3] Slot 1 Warrior 79 [4] ✕ [5] Slot 2 Priest 76 [6] ✕ [7] Slot 3 Mage 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 26* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS* [16] Priest POINTS [17] Mage POINTS [18] Reset [19] + (Heavy Blows) [20] − (Thick Skin) [21] + (Rallying Cry) [22] + (Battle Rhythm)
```

```text
Call 61 of 85, run 8 of 40, about 2.7 hours played
Training hall | Character level 87 | 11 talent points to spend | 36237 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 87 | Slot 1 | Warrior 79 | ✕ | Slot 2 | Priest 76 | ✕ | Slot 3 | Mage 77 | ✕ | Classes | Ability bar | Talents and builds 11 | Last run | Talents · 11 of 29 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Priest tree · 9 points Reset | Tier 1 | Greater Mend | 3 / 3 | Mend heals 2 more per rank. (+6 healing total) | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 3 / 3 | Heal 1 Health per kill, per rank. (3 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Yours | Mend and Blessing  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 87 [3] Slot 1 Warrior 79 [4] ✕ [5] Slot 2 Priest 76 [6] ✕ [7] Slot 3 Mage 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 11* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Priest POINTS* [17] Mage POINTS [18] Reset [19] − (Greater Mend) [20] − (Devotion) [21] + (Shield of Faith) [22] − (Renewal) [23] + (Deep Mend) [24] + (Martyr) [25] + (Sanctity) [26] + (Shining)
```

```text
Call 62 of 85, run 8 of 40, about 2.7 hours played
You have no "Chief's Cleaver 80" to equip.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 36237 gold | Character level 87 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 65

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "enter delve 121; idle"
```

```text
Call 63 of 85, run 9 of 40, about 3.1 hours played
You fell on floor 200 of the Delve (A Fallen Knight got you), so the run is over: 1225 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 121 down to floor 200, which is level 100 | That's the deepest these classes have got together. | Kept 257,497 experience and 320 of 641 gold | Kept your best find: Staff of Embers | Lost everything else you found since the last landing | Already up in the bucket: 3,751 gold and 44 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 36 worth least for 1,043 gold. | Forgemaster's Maul | Cinderlash | Lucky Boots | Grim Buckler | Solemn Tome | Crooked Chain Shirt | Dusk Ring | Spiteful Amulet | Grim Greataxe | Grim Greataxe | Dusk Bow | and 33 more | What did the work | Damage Arcane Blast 50%, Iron Strike 22%, Gear 20%, Spell Echo 5%, Your weapon 2% | Healing Mend 49%, Lifebond 28%, Kills 9%, Stairs 7%, Potions 7% | Mana Getting hit 65%, Catch Breath 20%, Stairs 8%, Arcane Feedback 6%, Potions 1% | Hits taken by you 54%, Guard 46% | Hurt most by Ash Cultist 18%, Bandit Archer 13%, Fallen Knight 13%
BUTTONS: [1] Back to town
```

### 66

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Same Warrior Mage Priest again at level 87: floor 200, was 176 at level 73. So later builds got about 25 floors from levels and gear alone, I have to judge them against that. Now the same build with Saint Ursel's Rod to see if a unique changes it.; wear Saint Ursel's Rod; enter delve 121; idle"
```

```text
Call 64 of 85, run 10 of 40, about 3.5 hours played
Noted.
You equip Saint Ursel's Rod (level 67) instead of Chief's Cleaver. It needs both hands, so Iron Buckler has come off.
You fell on floor 200 of the Delve (A Fallen Knight got you), so the run is over: 1280 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 121 down to floor 200, which is level 100 | Your deepest is floor 203. | Kept 243,494 experience and 285 of 571 gold | Kept your best find: Ring of the Fox | Lost everything else you found since the last landing | Already up in the bucket: 3,767 gold and 46 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 48 worth least for 1,513 gold. | Shepherd's Bell | Storm Buckler | Hollow Amulet | Moonlit Jerkin | Proud Buckler | Border Greataxe | Borrowed Jerkin | Spiteful Tome | Widow's Staff | Sullen Mace | Mace of Vigor | and 35 more | What did the work | Damage Arcane Blast 65%, Gear 22%, Iron Strike 7%, Spell Echo 4%, Burning 1% | Healing Mend 44%, Lifebond 40%, Kills 7%, Stairs 4%, Potions 4% | Mana Kills 36%, Getting hit 32%, Catch Breath 16%, Arcane Feedback 9%, Stairs 6% | Hits taken by you 54%, Guard 46% | Hurt most by Fallen Knight 42%, Siege Archer 5%, Fire Beetle 5%
BUTTONS: [1] Back to town
```

### 67

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Rod: 200 again, but with no shield and no axe. Arcane Blast went from 50 to 65 percent and Lifebond from 28 to 40. That is a unique that changes how the build plays and it is a good one.; go Training hall; press 4; press 4; press 4; press Classes; press 8; press Put Warrior in slot 1"
```

```text
Call 65 of 85, run 10 of 40, about 3.5 hours played
Noted.
Training hall | Character level 90 | 30 talent points to spend | 46916 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Warrior 83 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 30 | Last run | Classes | Adventurer 90POINTS | always | Warrior 83POINTS | slot 1 | Pyromancer 78 | Mage 81 | Priest 80 | Druid 70 | Rogue 70 | Paladin 73 | Necromancer 70 | Esotericist 73 | Ranger 80 | Apothecary 75 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Warrior 83 | 237 of 61,964 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +6 Health · next point at level 95 | +2 armor | +3 weapon damage · next point at level 97 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 8–10 (130% of your weapon's 6–8) | War Cry ON YOUR BAR 4 mana · 10 turn cooldown | Every enemy you can see w ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Warrior 83 [4] ✕ [5] Classes* [6] Ability bar [7] Talents and builds 30 [8] Last run [9] Adventurer 90POINTS always [10] Warrior 83POINTS slot 1* [11] Pyromancer 78 [12] Mage 81 [13] Priest 80 [14] Druid 70 [15] Rogue 70 [16] Paladin 73 [17] Necromancer 70 [18] Esotericist 73 [19] Ranger 80 [20] Apothecary 75 [21] Take Warrior out
```

### 68

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 16; press Put Paladin in slot 2; press Apothecary 75; press Put Apothecary in slot 3; press Ability bar"
```

```text
Call 66 of 85, run 10 of 40, about 3.5 hours played
Training hall | Character level 90 | 30 talent points to spend | 46916 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Warrior 83 | ✕ | Slot 2 | Paladin 73 | ✕ | Slot 3 | Apothecary 75 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | War Cry | 4 mp | ✕ | 2 | Charge | 5 mp | ✕ | 3 | Cleave | 5 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Iron Strike | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 5 Iron Strike 4 mp | 1 War Cry 4 mp | 2 Charge 5 mp | 3 Cleave 5 mp | Paladin | + Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Apothecary | + Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Warrior 83 [4] ✕ [5] Slot 2 Paladin 73 [6] ✕ [7] Slot 3 Apothecary 75 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Iron Strike 4 mp [23] 1 War Cry 4 mp [24] 2 Charge 5 mp [25] 3 Cleave 5 mp [26] + Holy Strike 3 mp [27] + Lay on Hands 6 mp [28] + Shield Slam 4 mp [29] + Holy Wrath 7 mp [30] + Salve 4 mp [31] + Field Brew 6 mp [32] + Acid Flask 6 mp [33] + Panacea 8 mp
```

### 69

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1 War Cry 4 mp; press 2 Charge 5 mp; press 3 Cleave 5 mp; press 4 Catch Breath 0 mp; press 5 Iron Strike 4 mp; press + Lay on Hands 6 mp; press + Salve 4 mp; press + Acid Flask 6 mp; press + Cleave 5 mp; press + Holy Strike 3 mp; press Talents and builds 30; press Warrior POINTS; press + (Thick Skin); press + (Thick Skin); press + (Thick Skin)"
```

### 70

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence)"
```

### 71

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press Apothecary POINTS; press + (Hardy); press + (Hardy); press + (Hardy); press + (Herbalism); press + (Herbalism); press + (Herbalism); press + (Slow Release); press + (Slow Release); press + (Slow Release); key Escape; wear Chief's Cleaver; wear Iron Buckler"
```

### 72

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "enter delve 121; idle"
```

```text
Call 67 of 85, run 10 of 40, about 3.5 hours played
Training hall | Character level 90 | 27 talent points to spend | 46916 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Warrior 83 | ✕ | Slot 2 | Paladin 73 | ✕ | Slot 3 | Apothecary 75 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Apothecary POINTS | Warrior tree · 3 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Warrior 83 [4] ✕ [5] Slot 2 Paladin 73 [6] ✕ [7] Slot 3 Apothecary 75 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS* [16] Paladin POINTS [17] Apothecary POINTS [18] Reset [19] + (Heavy Blows) [20] − (Thick Skin) [21] + (Rallying Cry) [22] + (Battle Rhythm)
```

```text
Call 68 of 85, run 10 of 40, about 3.5 hours played
Training hall | Character level 90 | 12 talent points to spend | 46916 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Warrior 83 | ✕ | Slot 2 | Paladin 73 | ✕ | Slot 3 | Apothecary 75 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Apothecary POINTS | Paladin tree · 12 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Warrior 83 [4] ✕ [5] Slot 2 Paladin 73 [6] ✕ [7] Slot 3 Apothecary 75 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Paladin POINTS* [17] Apothecary POINTS [18] Reset [19] − (Fortitude) [20] − (Righteous) [21] − (Deep Well) [22] + (Mercy) [23] + (Devotion) [24] − (Benevolence) [25] + (Heavy Shield) [26] + (Gleaming Shield) [27] + (Wrathful) [28] + (Sacred)
```

```text
Call 69 of 85, run 10 of 40, about 3.5 hours played
You equip Chief's Cleaver (level 80) instead of Saint Ursel's Rod. You have another Chief's Cleaver at level 75: say the level to pick that one.
You equip Iron Buckler (level 94). You have another Iron Buckler at level 82: say the level to pick that one.
Millbrook | Biscuit | 46916 gold | Character level 90 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 70 of 85, run 11 of 40, about 4.0 hours played
You fell on floor 210 of the Delve (A Fallen Knight got you), so the run is over: 1430 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 121 down to floor 210, which is level 105 | That's the deepest you've been. It was floor 203. | Kept 443,208 experience and 316 of 632 gold | Kept your best find: Hedge Knight's Buckler | Lost everything else you found since the last landing | Already up in the bucket: 4,339 gold and 48 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 48 worth least for 1,556 gold. | Mire Mother's Locket | Wayfarer's Almanac | Seven-League Shoes | Brother Tam's Hymnal | Brother Tam's Hymnal | Bitter Tome | Storm Maul | Sullen Tome | Harrow Ring | Midnight Jerkin | Iron Leather Cap | and 37 more | What did the work | Damage Holy Strike 28%, Gear 24%, Retribution 17%, Your weapon 11%, Cleave 8% | Healing Salve 51%, Holy Strike 32%, Potions 10%, Lay on Hands 5%, Stairs 2% | Mana Getting hit 87%, Stairs 7%, Potions 4%, Lay on Hands 2% | Hits taken by Guard 78%, you 22% | Hurt most by Bog Witch 24%, Ash Cultist 16%, Fallen Knight 12%
BUTTONS: [1] Back to town
```

### 73

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "press 1; say Warrior Paladin Apothecary again at 90: floor 210. Guard took 78 percent and Retribution did 17 percent without me pressing anything. Still the best.; items; more"
```

```text
Call 71 of 85, run 11 of 40, about 4.0 hours played
Noted.
ON YOU: [ring] Ring of Spite (unique, level 69, ring): Anything that hits you up close takes 12 damage, Your hits do 25% more damage while you're under half Health, +20 Health, +3 armor, It's always a little too tight, and it takes that out on everyone. | [weapon] Chief's Cleaver (unique, level 80, weapon): 16–33 damage, Your hits do 20% more damage to elites and bosses, +15 Health, +3 weapon damage, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Ossuary Coat (unique, level 82, chest): Gain 17 Guard each time you kill something, +14 armor, +23 Health, Every plate is a shoulder blade. Every one of them belonged to someone stubborn. | [helmet] Ram's Brow (unique, level 71, helmet): Your weapon hits do extra damage, 30% of your armor, +6 armor, +21 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Corpse-Candle (unique, level 69, amulet): Whatever you kill bursts, doing 14 damage to everything next to it, Your hits do 20% more damage to Burning enemies, +4 spell power, +13 Health, A stub of grave-wax on a chain. It lights itself. | [boots] Cobbler's Last Hope (unique, level 70, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +13 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Kindling Band (unique, level 72, ring): Your critical hits set enemies Burning for 7 damage a turn, Your hits do 15% more damage to Burning enemies, +6% crit chance, +12 Health, It's warm to the touch, and warmer the closer you get to something on fire. | [offhand] Iron Buckler (rare, level 94, offhand): +12 armor, +7 mana
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Hedge Knight's Buckler (unique, level 101, offhand): You take 7% less damage for each enemy next to you after the first, +12 armor, +18 Health, +5% dodge, There's a dent in it shaped exactly like a goblin. {if equipped: +18 Health, -7 mana} | Short Sword of the Fox (magic, level 101, weapon): 16–24 damage, +5% dodge {if equipped: -7.5 damage, -15 Health} | Bitter Tome (rare, level 101, offhand): +10% spell damage, +9 spell power, +5% dodge {if equipped: -12 armor, -7 mana, +9 spell power} | Storm Maul (rare, level 101, weapon): 28–35 damage, two-handed, +24 Health, +5% crit chance, +7 mana {if equipped: +4 damage, +9 Health, -12 armor} | Boots of Embers (magic, level 100, boots): +2% dodge, +5 spell power {if equipped: -13 Health, +5 spell power} | Mire Mother's Locket (unique, level 100, amulet): Healing past full Health becomes Guard, up to 25% of your Health, Healing is 20% stronger, Potions do 20% more, +23 Health, There's a lock of hair inside. You don't want to know whose. {if equipped: +10 Health, -4 spell power} | Ring of the Fox (magic, level 99, ring): +5% dodge {if equipped: -20 Health, -3 armor} | Leather Cap of Embers (magic, level 99, helmet): +12 Health, +5 spell power {if equipped: -9 Health, -6 armor, +5 spell power} | Staff of Embers (magic, level 98, weapon): 3–5 damage, two-handed, +20% spell damage, +13 spell power, +2 mana each time you kill something {if equipped: -23.5 damage, -15 Health, -12 armor, -7 mana, +13 spell power} | Hand Axe of the Mind (magic, level 98, weapon): 12–31 damage, +7 mana {if equipped: -6 damage, -15 Health, +7 mana} | Chain Shirt of Vigor (magic, level 97, chest): +8 armor, +23 Health {if equipped: -6 armor} | Iron Jerkin (rare, level 97, chest): +19 Health, +5 spell power, +4% dodge, +6 armor {if equipped: -4 Health, -8 armor, +5 spell power} | Gilded Gloves (magic, level 97, gloves): +2% crit chance, +29% gold found {if equipped: -18 Health, -4 spell power} | Heart of the Hollow (unique, level 97, amulet): Crits do 35% more damage, Your hits do 25% more damage to enemies under 30% Health, +4% crit chance, +27 Health, It came out of the deepest dark anyone's been to, and it's still beating. {if equipped: +14 Health, -4 spell power} | Gloves of Embers (magic, level 97, gloves): +2% crit chance, +5 spell power {if equipped: -18 Health, +1 spell power} | Leather Cap of the Scholar (magic, level 97, helmet): +11 Health, +10% XP earned {if equipped: -10 Health, -6 armor} | Harrow Ring (rare, level 97, ring): +5 spell power, +7 mana {if equipped: -20 Health, -3 armor, +7 mana, +5 spell power} | Boots of Vigor (magic, level 97, boots): +2% dodge, +23 Health {if equipped: +10 Health} (and 482 more, lower level)
That was all of it.
Millbrook | Biscuit | 53127 gold | Character level 91 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 74

```text
/home/user/gamerquest/tools/petgamer/trials/laps-70/play "journal Took six class mixes down the Delve on an older save. Warrior with Paladin and Apothecary went furthest, floor 210, mostly by being hit and letting Guard and Retribution answer. Casters with nobody making mana just stood there. Saint Ursel's Rod was the unique that changed how a build played. I got to 210 without ever being nervous, because I was never watching anything but the end card."
```

```text
Call 72 of 85, run 11 of 40, about 4.0 hours played
Written in your journal.
Millbrook | Biscuit | 53127 gold | Character level 91 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

## Report

Biscuit used 72 of 85 calls and 11 of 40 trips, all on Idle from floor 121.

**Read this first:** the floors aren't directly comparable, because level and gear climbed as I went. Warrior/Mage/Priest fell on 176 at level 73 and on 200 at 87.

**Builds (start level: floors, killer)**
- **Warrior, Mage, Priest** (73, 76, 87): 176 Drowned, 175 Fallen Knight, 200 Fallen Knight. Gear and Blast, then mostly Blast. Play again: yes.
- **Mage, Pyromancer, Ranger** (78): 175 Fence, 175 (scroll at 1 HP). Ranger alone; Aimed Shot 50%, Fireball 3-4%, no mana. No.
- **Warrior, Paladin, Apothecary** (81, 90): 198 Skeleton, 210 Fallen Knight. Paladin; Holy Strike plus Retribution, Warrior's mana. Guard took 72-78% of hits. Yes.
- **Pyromancer, Ranger, Apothecary** (83): 190 Mire Mother. Ranger; Salve kept me up; Fireball 1% on 17 max mana. No.
- **Priest, Esotericist, Ranger** (84): 191 Fallen Knight. All three; Litany 23%, Rite 18%, Aimed Shot 18%. Mend and Litany go well. Yes, favourite.
- **Warrior, Pyromancer, Ranger** (85): 203 Kobold Digger. Aimed Shot 44%, Fireball 25% once a Warrior made mana. Cleave never fired. Yes.

**Strongest to weakest:** Paladin, Ranger, Warrior, Esotericist, Priest, Apothecary, Mage, Pyromancer.
- **Paladin:** far too strong. 198 at level 81 beat everything until much later builds, with Guard and Retribution doing the work untouched.
- **Ranger:** carries with one cheap button.
- **Mage:** 50-65% of damage with a Warrior, almost nothing without mana.
- **Pyromancer:** the same, only worse. Firebrand is the talent I'd always take.

I didn't test War Cry, Blink or Disengage properly. I never tuned Tactics board conditions.

**Uniques**
- **Saint Ursel's Rod:** the one that changed a build. Same floor 200 with no axe or shield; Arcane Blast 50% to 65%, Lifebond healing 28% to 40%.
- **Liked:** Ossuary Coat, Ring of Spite, Corpse-Candle, Ram's Brow. Mire Mother's Locket looks made for Paladin (untried).
- **Boring:** Chief's Cleaver and Heart of the Hollow are mostly bigger numbers.
- All read clearly. But the end card lumps them into "Gear" (13-40%), so I can't tell which is working.

**The Delve**
- Deeper than I remember: 15-25 floors past my level, where I'd noted 5-10.
- Idle makes it a long wait, then an end card. I was never nervous before a landing. I'd show or pause at landings, with a "go on or bank it" choice.
- 40-50 items a trip is a chore. The 500-item stash filled. Highlight uniques and auto-sell junk.
- Break "Gear" down by item.
- Fallen Knights still end too many trips (5 of my 10 falls).
- I didn't idle a dungeon, so I can't compare rewards.

```text
{"success":true,"message":"Report delivered to your caller."}
```
