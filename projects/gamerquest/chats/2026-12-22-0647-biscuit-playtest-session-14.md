# Biscuit playtest session 14

Started 2026-12-22 06:47 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only the `play` command it describes. Don't read or change any other files, and don't run anything else.

This is session 14, and your save is where you left it: level 78, with the Galecrown Spire cleared on your fifth try. You have up to 90 calls and 150 dungeon runs. One was already used to open your notebook, so start by reading your notes and looking around.

What's changed since last time, thanks to you:
- The Next: line says which of Tobin's tabs a road is under.
- Muck out in the pet house works properly. It was cleaning up without telling you.
- "Better gear" looks at both of your rings now.
- `enter Galecrown Spire` works. If a dungeon doesn't open, it tells you why.

What we'd love to see is how deep into the game you can get. There are three dungeons left after the Spire, and the Hollow Gate is the last one. The Sledge and furs are your next road. Get there however you like: which dungeons to farm, what to build, which classes to try. If something takes a long time, say how it feels, and whether you'd stick with it or put the game down. If a dungeon keeps beating you, try something different before you go back to farming.

Use Repeat and `idle` for farming, so your calls last. Put several actions in each call.

Have fun with it! There's no wrong way to play, and falling in a dungeon is fine. Use `say` often, and be honest about what's good and what isn't. Write down what you've learned with `remember`, especially anything you'd want to know if you were starting over.

Finish with the report your instructions describe, in under 250 words.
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
- `items`: what you have equipped, which slots are empty, and what you've found, with what each would change. `wear <item name>` equips something.
- `build <building>` or `build <building> next to <building>`: put up a building in the fields. `move <building>` (or `move <building> next to <building>`) shifts one for free, and `takedown <building>` removes it for a full refund.
- `wait`: on the ridge, watch a tower defense fight to the end.
- `remember <note>`: write something in your notebook for next time. `notes`: read it.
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

Write nothing between calls. Use the longest sensible chain of actions in each call. Read your `notes` in your first call, and before you finish, `remember` two to four things that will help you next time. When you're told the session is over or your runs are used up, stop and reply with a report of under 250 words: where you got to (level, classes, build, dungeons cleared, what you've unlocked), what you'd do next session, the three best and three worst things, and one sentence on whether you'd keep playing.
```

### 2

```text
/home/user/gamerquest/tools/petgamer/play "notes; look; items"
```

```text
Call 2 of 90, run 0 of 150, about 13.9 hours played
# Biscuit's notebook

- I cleared the Warren and the Briarwood. Greyvein Mine floor 2 got me twice.
- I went in with old gear and no helmet. Check items before a new dungeon.
- I still want Auto and Idle. The Next: line at the bottom of town might know.
- I can swap abilities on my bar at the training hall. A full bar needs something taken off first.
- Trail map is built. Potion belt needs 400 gold, Waymarkers and Travel journal need Ore from Greyvein Mine.
- Dungeons: go Dungeons then press The Briarwood. 'Set out' in the list is the label, and the Escape key leaves the whole hall.
- Priest class is the reward for The Lost Pilgrim at Greyvein floor 3-4 shrine. Warrior died twice to floor 2-3 slingers with no potions.
- Health potions cost 15 at the Market, walk into the shelf. Stock up to about 10 before a run.
- Only 3 Health Potions come into a dungeon, so buying more in town does nothing extra. Found potions count too.
- Escape Scrolls can't be read with enemies in sight, so they're no help in a fight. Greyvein floor 3 killed me twice.
- Briarwood is where the gold and XP are. Greyvein floor 3 (slingers, skeleton packs) is not for a Warrior at level 22-26 yet.
- Greyvein floor 3 with no potions is a death trap, stock up before going down
- the death screen is clean now
- Potion belt built, Auto abilities on, Priest in slot 2 with Mend
- Greyvein floor 4 ghouls beat me with 3 potions, so go down with a full belt
- the Next line alternates between cottage gear and the dummy
- the death screen reads well, keep it
- Forge built at the workshop, 600 gold. Thick Skin talent taken, 3 of 3. Waymarkers need 12 Ore and 900 gold; Greyvein gives about 4 Ore a clear. Farm Greyvein for ore and gold, then build Waymarkers for Idle
- Iron Chain Shirt and Storm Maul are equipped for armor and damage
- Thornwick floor 5 killed idle, so play it by hand
- Thornwick Grove floor 10 killed me by hand with 0 potions; only 3 potions come in, so the Grove is too hard for this warrior right now
- Idle works: go Dungeons, press Set out, then idle. The Waymarkers and Travel journal are built; the Forge smith is 114g a try and is a gamble; Sheep Lane is open at the Ridge, level 1 Market day; the Grove killed me by hand on floor 10 with no potions, so go back when I have a stash of potions
- Grove idle died on floor 7 with Warrior 35, Health 75, Vigor gloves and boots
- Death screen is clear and keeps XP
- Grim Buckler is an offhand, but the Greataxe is two-handed, so wearing it empties the weapon slot. Check items after any offhand swap
- Gear stand in the cottage lists slots that are empty
- Greyvein on idle is the farm: about 65 kills and 250 XP a clear, 14 Ore
- Idle clears Thornwick Grove now (floor 12, 165 kills, no death) with the Hand Axe of Vigor and Mace in the bar.
- The Old oak (40 Ore, 25 Timber) is the Druid build. Build it before the Card den.
- Sheep Lane level 2 (Stampede) lost after 3 waves with 5 towers. Try more towers or upgrades before the next try.
- Greyvein on Idle is 59 kills, floor 5, with light loot. The Grove pays better.
- Grove Warden quest: kill the Heartrot at the bottom of Thornwick Grove, then report back. Check whether Idle counts as killing it.
- Greyvein on idle gives about 36 Ore over two clears; Ore is no longer the bottleneck. Signal bell needs 10 Planks from the Sawmill, so farm while it works
- Signal bell (Repeat on in Menu, Auto and Idle) did not send me straight back in after a clear; I still had to press Back to town and enter again
- Thornwick Grove on idle with Repeat on clears about every run; the Sawmill planks pile up in town, so visit it before you spend
- Cinderdeep floors 12 to 15 drain 3 Health Potions and the 10 at home are only used on the next set out, so stock up to 30 before going in
- Auto Careful takes one turn per press once enemies are in sight, and Abilities On is needed for Mend and War Cry to fire
- Iron Strike asks for an arrow key direction, and the Bag has no button for Escape Scroll
- the stash is full at 500 but Sell all in the loot bucket cleared 499 items for 10,313g
- Trader's Executioner's Signet (3,900g, unique) is worth it: 20 percent more damage under 30 percent health. Ring slots: wear swaps the left ring, so check items after
- Next line flagged the Fox ring correctly
- smith gamble button sits right above Order it, so pick slot and bonus carefully
- Cinderdeep floor 11 death on Idle with no reason shown, and Grove idle is 5 clears this session
- Cinderdeep reached floor 21 (boss) with rare smith gear, Crab Boil, Bar = Mend, Bandage, Iron Strike, Catch Breath, War Cry. Drink Mana Potions by hand with key m.
- Keep Warrior talents at 8 points or less: 9 gives Blood Price, which makes abilities eat Health.
- Try Cinderdeep again at level 52+ with Crab Boil or The Mayor special; beating it unlocks Pyromancer. Muck out the pet house; Little bell is Captain favourite.
- Cinderdeep and Underways are cleared and idle-easy at level 61. Bar: Mend, Bandage, Iron Strike, Catch Breath, Magic Missile. Slots: Priest, Warrior, Mage. Moving a class out refunds its talents.
- Plan: spend talent points, try Rogue and Starfall and Bloodlust, buy Chapel (40 Ore) and Old oak level 2. Farm Briarwood for Timber to feed the Sawmill (40 planks now about 30, ladders need 90).
- BLOCKER: Siege ladders need 36 Tools from a Toolworks (10 Planks, 6 Ingots from a Smelter) but the field has no free spot and I found no take-down button. Cinderstone 488 and gold 21000 are ready.
- Sallow Fen and Ashen Bastion cleared first try on idle. Next is Galecrown Spire: stair irons need 400 Peat, 60 Bricks (Kiln), 30 Fittings, 36000 gold.
- Go Workshop names only reach one of two same buildings, so keep one of each. Take down Toolworks or Fitter after use for a refund.
- Bar now Mend, Iron Strike, Catch Breath, Backstab, Bloodlust with Rogue in slot 3. 2 or more talent points unspent. Stash is full.
- FRESH START 1: follow the Next: line at the bottom of town. Get Auto and Idle early (Waymarkers, Travel journal at the Workshop, Ore from Greyvein). Each new class building opens the next dungeon. Warrior plus Priest (Mend, Renewal) is the safe idle build; Rogue Bloodlust slot 3.
- FRESH START 2: farm with a chain: Sallow or newest dungeon on idle, and restock workshops each trip (Take whats ready and fill it up). Sawmill makes Planks from Briarwood Timber; Kiln Bricks from Peat and Timber; Smelter Ingots from Ore and Timber; Fitter Fittings from Steel and Ingots. Build them facing what they feed.
- FRESH START 3: gold: Loot bucket Sell all then press Yes, about 15000 for a full stash. Smith Order one made with +18 Health is good; Take a chance was a waste. Workshop Around town tab holds the road items (Stair irons, Sledge and furs). Clears-to-go estimate is shown.
- Galecrown Spire CLEARED on 5th try at level 77: bar Mend, Bloodlust, Guardian Spirit, Catch Breath, Iron Strike, Health gear, talents Deep Pockets for 3 extra potions. Enter it with go Dungeons then press 10, not enter.
- One go Dungeons press Set out, idle works; chain idle
ON YOU: [gloves] Bright Gloves (rare, level 74, gloves): +2% crit chance, +4 spell power, +4% dodge | [chest] Bright Chain Shirt (rare, level 72, chest): +6 armor, +18 Health, +4 spell power | [boots] Grim Boots (rare, level 72, boots): +2% dodge, +18 Health, +4 spell power | [ring] Iron Ring (rare, level 72, ring): +18 Health, +6 mana | [helmet] Storm Leather Cap (rare, level 72, helmet): +27 Health, +4% crit chance | [amulet] Old Amulet (rare, level 64, amulet): +16 Health, +3 spell power | [offhand] Sturdy Buckler (magic, level 64, offhand): +8 armor | [weapon] Hollow Mace (rare, level 74, weapon): 15–18 damage, +4% dodge, +2 weapon damage | [ring2] Quiet Ring (rare, level 44, ring): +12 Health, +3 spell power, +3% dodge
IN YOUR STASH, highest level first: Sharp Mace (magic, level 82, weapon): 17–20 damage, +3 weapon damage {if equipped: +3 damage} | Lucky Gloves (rare, level 82, gloves): +6% crit chance, +4 spell power, +3 weapon damage {if equipped: +3 damage} | Boots of Vigor (magic, level 82, boots): +2% dodge, +20 Health {if equipped: +2 Health, -4 spell power} | Stormglass Tome (unique, level 82, offhand): +10% spell damage, +3 spell power, +13 mana, The pages crackle when you turn them, and your hair stands up. {if equipped: -8 armor, +13 mana, +3 spell power, -16 % of a monster hit turned away} | Staff of the Mind (magic, level 80, weapon): 3–5 damage, two-handed, +20% spell damage, +7 spell power, +2 mana each time you kill something, +6 mana {if equipped: -14.5 damage, -8 armor, +6 mana, +7 spell power, -16 % of a monster hit turned away} | Sharp Maul (magic, level 80, weapon): 23–29 damage, two-handed, +3 weapon damage {if equipped: +10.5 damage, -8 armor, -16 % of a monster hit turned away} | Amulet of the Fox (magic, level 79, amulet): +4% dodge {if equipped: -16 Health, -3 spell power} | Ashen Greataxe (rare, level 78, weapon): 13–38 damage, two-handed, +6 mana, +4% dodge {if equipped: +7 damage, -8 armor, +6 mana, -16 % of a monster hit turned away} | Grim Chain Shirt (rare, level 78, chest): +11 armor, +4% crit chance, +6 mana {if equipped: -19 Health, +5 armor, +6 mana, -4 spell power, +3 % of a monster hit turned away} | Amulet of Embers (magic, level 78, amulet): +4 spell power {if equipped: -16 Health, +1 spell power} | Gloves (normal, level 77, gloves): +2% crit chance {if equipped: -4 spell power} | Sturdy Buckler (magic, level 77, offhand): +10 armor {if equipped: +2 armor, +3 % of a monster hit turned away} | Jerkin of the Mind (magic, level 75, chest): +15 Health, +6 mana {if equipped: -3 Health, -6 armor, +6 mana, -4 spell power, -11 % of a monster hit turned away} | Ring of Fortune (magic, level 72, ring): +24% chance of magic or better gear {if equipped: -19 Health, -6 mana} | Ring of Precision (magic, level 71, ring): +4% crit chance {if equipped: -19 Health, -6 mana} | Mudlark Waders (unique, level 58, boots): +2% dodge, +8% gold found, +6% chance of magic or better gear, They leak, but somehow only coins ever get in. {if equipped: -19 Health, -4 spell power} (and 17 more, lower level)
Millbrook | Biscuit | 1933 gold | Character level 78 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 5 Timber, 1 Ore, 53 Heartwood, 6 Planks, 122 Thornberries, 365 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 17 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Ingots, 2 Tools, 3 Steel, 2 Fittings, 20 Peat, 3 Bricks, 21 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/play "say Back for session 14. Level 78, Spire down. Checking the Next line and the Sledge and furs.; go Workshop; press Around town; more"
```

```text
Call 3 of 90, run 0 of 150, about 13.9 hours played
Noted.
That was all of it.
Workshop | 1933 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage 2 | Built 23 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 5 Timber, 1 Ore, 1933 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 3 Steel, 2 Fittings, 6 Planks, 1933 gold) | 117 Steel to go: about 8 more clears of the Ashen Bastion, going by your last few. | Build it | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | 30 Cinderstone, 8 Tools, 4000 gold (you have 188 Cinderstone, 2 Tools, 1933 gold) | Build it | Pet house, grand | An upstairs, a scratching post and a window seat. Room for 3. | 20 Steel, 20 Cinderstone, 6000 gold (you have 3 Steel, 188 Cinderstone, 1933 gold) | 17 Steel to go: about 2 more clears of the Ashen Bastion, going by your last few. | Build it  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring [4] Around town* [5] Your cottage 2 [6] Built 23 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 4

```text
/home/user/gamerquest/tools/petgamer/play "press In town; more; press Adventuring; more"
```

```text
Call 4 of 90, run 0 of 150, about 13.9 hours played
...| Sledge and furs | A sledge for the climb, furs for the cold, and a lantern that doesn't freeze. | 400 Stormglass, 45 Lenses, 45 Bricks, 50000 gold (you have 21 Stormglass, 0 Lenses, 3 Bricks, 1933 gold) | Lenses come from the Glassblower. | 379 Stormglass to go: about 19 more clears of Galecrown Spire, going by your last few. With Tobin's War drum it's about 13, if you can clear it on Hard. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 1 Ore, 188 Cinderstone, 2 Tools, 1933 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 5 Timber, 1 Ore, 35 Scrap, 1933 gold) | 20 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 5 Timber, 6 Planks, 1933 gold) | 15 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | ↓ After the better reel or the war drum or the hedgerow or the pet house, grand | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel first. | Spinning lure | Less junk on the hook, and rare fish b
...ite half again as often. | Needs the better reel first. | Challenge board | A board by the north road with three more ways to make a late dungeon harder: a dry run (no potions), lights out (you see 3 tiles) and a swarm (twice the monsters). Clearing one earns its boss trophy for the museum. | Needs the war drum first. | Drain the bottom field | Digs drains through the boggy field in the far corner, past the gap in the east hedge. It's the last land south of town. | Needs the hedgerow first. | Pet house, palatial | A conservatory, a heated floor and a bell on a rope that nobody's allowed to ring. Room for 4, and that's the lot. | Needs the pet house, grand first. | ↓ After the tackle box or the spinning lure | Keepnet | Every fishing spot in a dungeon gives you one more cast before the fish scatter. | Needs the tackle box first. | Golden hook | Rare fish bite twice as often, and everything comes in a little heavier. The Fisher is jealous. | Needs the spinning lure first. | Tobin has 2 more ideas here for later, starting with supplies from Frostfang Pass. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
Workshop | 1933 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage 2 | Built 23 | Nothing left to build here for now. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring* [4] Around town [5] Your cottage 2 [6] Built 23
```

### 5

```text
/home/user/gamerquest/tools/petgamer/play "say Sledge and furs: 400 Stormglass, 45 Lenses, 45 Bricks, 50000 gold, and I have 21 glass and 1933 gold. The 19-clears estimate is useful, though 19 is a lot.; key Escape; wear Lucky Gloves; wear Sharp Mace; key b; more"
```

```text
Call 5 of 90, run 0 of 150, about 13.9 hours played
Noted.
You equip Lucky Gloves instead of Bright Gloves.
You equip Sharp Mace instead of Hollow Mace.
That was all of it.
Millbrook | Biscuit | 1933 gold | Character level 78 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (!)
Bottom of the screen: 1933 gold Scrap 35 Timber 5 Ore 1 Heartwood 53 Contraband 162 Cinderstone 188 Steel 3 Peat 20 Stormglass 21 Vegetables 17 Tools 2 Fittings 2 Bricks 3 Planks 6 Ingots 6 Goblin Peppers 32 Briar Mushrooms 365 Cave Crabs 1 Thornberries 122 Sewer Snails 127 Fire Salt 365 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 5 Workshops 2 Moving and storage 3 Run bonuses 1 Helpers 1 One of a kind Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Sprinkler 4 Ingots, 2 Planks Herb Garden 8 Timber Well 15 Scrap Herbalist 30 Timber, 15 Ore Vegetable Patch 6 Timber · 1 up Chicken Coop 10 Timber, 4 Scrap Beehive 8 Timber, 4 Ore Crop Plot 3 Timbe
Supplies: 35 Scrap, 5 Timber, 1 Ore, 53 Heartwood, 6 Planks, 122 Thornberries, 365 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 17 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Ingots, 2 Tools, 3 Steel, 2 Fittings, 20 Peat, 3 Bricks, 21 Stormglass
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 5* [5] Workshops 2 [6] Moving and storage 3 [7] Run bonuses 1 [8] Helpers 1 [9] One of a kind [10] Sprinkler 4 Ingots, 2 Planks (greyed: Herb Garden 8 Timber) [11] Well 15 Scrap (greyed: Herbalist 30 Timber, 15 Ore) (greyed: Vegetable Patch 6 Timber · 1 u) (greyed: Chicken Coop 10 Timber, 4 Scra) (greyed: Beehive 8 Timber, 4 Ore) [12] Crop Plot 3 Timber [13] Scarecrow 4 Timber, 2 Scrap [14] Compost Heap 8 Peat, 4 Timber (greyed: Greenhouse 10 Steel, 6 Stormgl) (greyed: Crab Pot 6 Timber, 4 Scrap)
```

### 6

```text
/home/user/gamerquest/tools/petgamer/play "press Workshops; more; key b"
```

```text
Call 6 of 90, run 0 of 150, about 13.9 hours played
That was all of it.
Millbrook | Biscuit | 1933 gold | Character level 78 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (!)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 5 Timber, 1 Ore, 53 Heartwood, 6 Planks, 122 Thornberries, 365 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 17 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Ingots, 2 Tools, 3 Steel, 2 Fittings, 20 Peat, 3 Bricks, 21 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 7

```text
/home/user/gamerquest/tools/petgamer/play "items; key b; press Workshops"
```

```text
Call 7 of 90, run 0 of 150, about 13.9 hours played
ON YOU: [gloves] Lucky Gloves (rare, level 82, gloves): +6% crit chance, +4 spell power, +3 weapon damage | [chest] Bright Chain Shirt (rare, level 72, chest): +6 armor, +18 Health, +4 spell power | [boots] Grim Boots (rare, level 72, boots): +2% dodge, +18 Health, +4 spell power | [ring] Iron Ring (rare, level 72, ring): +18 Health, +6 mana | [helmet] Storm Leather Cap (rare, level 72, helmet): +27 Health, +4% crit chance | [amulet] Old Amulet (rare, level 64, amulet): +16 Health, +3 spell power | [offhand] Sturdy Buckler (magic, level 64, offhand): +8 armor | [weapon] Sharp Mace (magic, level 82, weapon): 17–20 damage, +3 weapon damage | [ring2] Quiet Ring (rare, level 44, ring): +12 Health, +3 spell power, +3% dodge
IN YOUR STASH, highest level first: Boots of Vigor (magic, level 82, boots): +2% dodge, +20 Health {if equipped: +2 Health, -4 spell power} | Stormglass Tome (unique, level 82, offhand): +10% spell damage, +3 spell power, +13 mana, The pages crackle when you turn them, and your hair stands up. {if equipped: -8 armor, +13 mana, +3 spell power, -16 % of a monster hit turned away} | Staff of the Mind (magic, level 80, weapon): 3–5 damage, two-handed, +20% spell damage, +7 spell power, +2 mana each time you kill something, +6 mana {if equipped: -17.5 damage, -8 armor, +6 mana, +7 spell power, -16 % of a monster hit turned away} | Sharp Maul (magic, level 80, weapon): 23–29 damage, two-handed, +3 weapon damage {if equipped: +7.5 damage, -8 armor, -16 % of a monster hit turned away} | Amulet of the Fox (magic, level 79, amulet): +4% dodge {if equipped: -16 Health, -3 spell power} | Ashen Greataxe (rare, level 78, weapon): 13–38 damage, two-handed, +6 mana, +4% dodge {if equipped: +4 damage, -8 armor, +6 mana, -16 % of a monster hit turned away} | Staff (normal, level 78, weapon): 3–5 damage, two-handed, +20% spell damage, +6 spell power, +2 mana each time you kill something {if equipped: -17.5 damage, -8 armor, +6 spell power, -16 % of a monster hit turned away} | Grim Chain Shirt (rare, level 78, chest): +11 armor, +4% crit chance, +6 mana {if equipped: -19 Health, +5 armor, +6 mana, -4 spell power, +3 % of a monster hit turned away} | Amulet of Embers (magic, level 78, amulet): +4 spell power {if equipped: -16 Health, +1 spell power} | Gloves (normal, level 77, gloves): +2% crit chance {if equipped: -3 damage, -4 spell power} | Sturdy Buckler (magic, level 77, offhand): +10 armor {if equipped: +2 armor, +3 % of a monster hit turned away} | Gloves of Embers (magic, level 76, gloves): +2% crit chance, +4 spell power {if equipped: -3 damage} | Jerkin of the Mind (magic, level 75, chest): +15 Health, +6 mana {if equipped: -3 Health, -6 armor, +6 mana, -4 spell power, -11 % of a monster hit turned away} | Ring of Fortune (magic, level 72, ring): +24% chance of magic or better gear {if equipped: -19 Health, -6 mana} | Ring of Precision (magic, level 71, ring): +4% crit chance {if equipped: -19 Health, -6 mana} | Mudlark Waders (unique, level 58, boots): +2% dodge, +8% gold found, +6% chance of magic or better gear, They leak, but somehow only coins ever get in. {if equipped: -19 Health, -4 spell power} (and 17 more, lower level)
Millbrook | Biscuit | 1933 gold | Character level 78 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (!)
Bottom of the screen: 1933 gold Scrap 35 Timber 5 Ore 1 Heartwood 53 Contraband 162 Cinderstone 188 Steel 3 Peat 20 Stormglass 21 Vegetables 17 Tools 2 Fittings 2 Bricks 3 Planks 6 Ingots 6 Goblin Peppers 32 Briar Mushrooms 365 Cave Crabs 1 Thornberries 122 Sewer Snails 127 Fire Salt 365 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 5 Workshops 2 Moving and storage 3 Run bonuses 1 Helpers 1 One of a kind Workshops turn one supply into another as you clear floors: Wheat into Flour, Timber into Planks, Herbs into potions. Each puts what it makes into the building it faces, so a chain runs itself. A Thresher picks the plots around it. Bakery 8 Planks, 4 Ore Toolworks 10 Planks, 6 Ingots Preserver 6 Planks, 8 Timber Pie Ov
Supplies: 35 Scrap, 5 Timber, 1 Ore, 53 Heartwood, 6 Planks, 122 Thornberries, 365 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 17 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Ingots, 2 Tools, 3 Steel, 2 Fittings, 20 Peat, 3 Bricks, 21 Stormglass
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 5 [5] Workshops 2* [6] Moving and storage 3 [7] Run bonuses 1 [8] Helpers 1 [9] One of a kind (greyed: Bakery 8 Planks, 4 Ore) (greyed: Toolworks 10 Planks, 6 Ingots) (greyed: Preserver 6 Planks, 8 Timber) (greyed: Pie Oven 10 Planks, 4 Ingots, ) (greyed: Fitter 26 Steel, 13 Planks, 6 ) (greyed: Kiln 26 Peat, 11 Planks, 6 Fit) (greyed: Glassblower 20 Stormglass, 10 ) [10] Thresher 6 Planks, 3 Ingots (greyed: Mill 12 Timber, 6 Scrap) (greyed: Sawmill 19 Timber, 8 Ore · 1 u) (greyed: Mint 30 Ingots, 20 Planks, 250) (greyed: Smelter 25 Ore, 13 Scrap · 1 u) (greyed: Apothecary 6 Planks, 6 Ore) [11] Still 4 Ingots, 4 Planks
```

### 8

```text
/home/user/gamerquest/tools/petgamer/play "more; more"
```

```text
Call 8 of 90, run 0 of 150, about 13.9 hours played
That was all of it.
That was all of it.
Millbrook | Biscuit | 1933 gold | Character level 78 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 5 Timber, 1 Ore, 53 Heartwood, 6 Planks, 122 Thornberries, 365 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 17 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Ingots, 2 Tools, 3 Steel, 2 Fittings, 20 Peat, 3 Bricks, 21 Stormglass
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 5 [5] Workshops 2* [6] Moving and storage 3 [7] Run bonuses 1 [8] Helpers 1 [9] One of a kind (greyed: Bakery 8 Planks, 4 Ore) (greyed: Toolworks 10 Planks, 6 Ingots) (greyed: Preserver 6 Planks, 8 Timber) (greyed: Pie Oven 10 Planks, 4 Ingots, ) (greyed: Fitter 26 Steel, 13 Planks, 6 ) (greyed: Kiln 26 Peat, 11 Planks, 6 Fit) (greyed: Glassblower 20 Stormglass, 10 ) [10] Thresher 6 Planks, 3 Ingots (greyed: Mill 12 Timber, 6 Scrap) (greyed: Sawmill 19 Timber, 8 Ore · 1 u) (greyed: Mint 30 Ingots, 20 Planks, 250) (greyed: Smelter 25 Ore, 13 Scrap · 1 u) (greyed: Apothecary 6 Planks, 6 Ore) [11] Still 4 Ingots, 4 Planks
```

### 9

```text
/home/user/gamerquest/tools/petgamer/play "key b; wear Sturdy Buckler; go Sawmill; look; key Escape; go Kiln; key Escape; go Fitter"
```

```text
Call 9 of 90, run 0 of 150, about 13.9 hours played
You equip Sturdy Buckler instead of Sturdy Buckler.
Fitter | 1933 gold | Leave Esc | Waiting. It needs 2 Steel, 1 Ingots to start a batch. | Each batch turns 2 Steel, 1 Ingots into 2 Fittings, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Steel 0 of 6 · you have 3 | Put in 2 | Fill | Take back | Ingots 0 of 3 · you have 6 | Put in 1 | Fill | Take back | Comes out | Fittings 6 ready | Take | Take what's ready and fill it up | It faces the Smelter, which has no use for Fittings, so what it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Steel) [3] Fill (Steel) (greyed: Take back) [4] Put in 1 (Ingots) [5] Fill (Ingots) (greyed: Take back) [6] Take (Fittings) [7] Take what's ready and fill it up
```

### 10

```text
/home/user/gamerquest/tools/petgamer/play "press 7; key Escape; go Sawmill; look"
```

```text
Call 10 of 90, run 0 of 150, about 13.9 hours played
Sawmill | 1933 gold | Leave Esc | Waiting. It needs 4 Timber to start a batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 0 of 12 · you have 5 | Put in 4 | Fill | Take back | Comes out | Planks 9 ready | Take | Take what's ready and fill it up | It faces the Kiln, which has no use for Planks, so what it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 4 (Timber) [3] Fill (Timber) (greyed: Take back) [4] Take (Planks) [5] Take what's ready and fill it up
```

### 11

```text
/home/user/gamerquest/tools/petgamer/play "press 5; key Escape; go Kiln; press Take what's ready and fill it up; look; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; go Vegetable Patch; look"
```

```text
Call 11 of 90, run 0 of 150, about 13.9 hours played
Millbrook | Biscuit | 1933 gold | Character level 78 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Vegetable Patch says: "You take out 12 Vegetables."
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch, Kiln (?), Fitter, Smelter (?)
Bottom of the screen: Next: your Quiet Ring is only item level 44. The smith makes level 80 gear for 330 gold a try. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 53 Heartwood, 15 Planks, 122 Thornberries, 365 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 8 Fittings, 14 Peat, 12 Bricks, 21 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 12

```text
/home/user/gamerquest/tools/petgamer/play "go Your cottage; look"
```

```text
Call 12 of 90, run 0 of 150, about 13.9 hours played
Millbrook | Biscuit | 1933 gold | Character level 78 | 1 talent point to spend at the Training hall | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Creel and trophies, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 35 Scrap, 53 Heartwood, 15 Planks, 122 Thornberries, 365 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 8 Fittings, 14 Peat, 12 Bricks, 21 Stormglass
BUTTONS: [1] Menu O
```

### 13

```text
/home/user/gamerquest/tools/petgamer/play "go Loot bucket; press Sell all; press Yes; look"
```

```text
Call 13 of 90, run 0 of 150, about 13.9 hours played
Loot bucket · 3 in your stash | 3103 gold | Leave Esc | Sell what's showing | 0 items for 0g · 3 left out | Not selling 3 pieces better than what you've got on. Click one to change that. | Nothing to sell. | Sell all 0 | Click an item for a closer look, or to leave it out of the sale. | All | Chest | Ring | Amulet | Any rarity | Rare | Unique | Sort | Newest | Item level | Slot | Rarity | 78 | 68 | 74 | Sold 30 items for 1170g.
BUTTONS: [1] Leave Esc (greyed: Sell all 0) [2] All* [3] Chest [4] Ring [5] Amulet [6] Any rarity* [7] Rare [8] Unique [9] Newest* [10] Item level [11] Slot [12] Rarity [13] 78 [14] 68 [15] 74
```

### 14

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key Escape; go Job board; look"
```

```text
Call 14 of 90, run 0 of 150, about 13.9 hours played
Job board | 3103 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (8) | ✓ Brought home the Old Locket | Reward: 4200 XP, 200 gold | Hand in | ✓ Helped the Eel Fisher | Reward: 5460 XP, 260 gold | Hand in | ✓ Put down the Packleader | Reward: 5880 XP, 280 gold | Hand in | ✓ Opened the Smuggler's Strongbox | Reward: 4200 XP | Hand in | ✓ Brought home the Torn Journal Page | Reward: 6300 XP, 300 gold | Hand in | ✓ Helped the Nervous Cartographer | Reward: 8550 XP, 245 gold | Hand in | ✓ Brought home the Scattered Coin Purse | Reward: 8550 XP, 245 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | NEW | Trial by Fire | Clear the Ashen Bastion as a Pyromancer, and make sure the Ashen Marshal is Burning when it falls, or that a fire spell lands the killing blow. | Reward: Firestorm | Take it | Roots and Teeth | Clear Sallow Fen as a Druid, with the Mire Mother Rooted when she falls. | Reward: Grove Guardian | Take it | Up Close | Clear Galecrown Spire as a Rogue, and be standing next to the Storm Warden when it falls. | Reward: Execute | Take it | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, Cinderdeep, The Vigil, Thornwick Grove, Iron Will, The Sc ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (8) [3] Hand in (✓ Brought home the Old Locket) [4] Hand in (✓ Helped the Eel Fisher) [5] Hand in (✓ Put down the Packleader) [6] Hand in (✓ Opened the Smuggler's Strongbox) [7] Hand in (✓ Brought home the Torn Journal Page) [8] Hand in (✓ Helped the Nervous Cartographer) [9] Hand in (✓ Brought home the Scattered Coin Purse) [10] Take it (Trial by Fire) [11] Take it (Roots and Teeth) [12] Take it (Up Close) [13] Goblin Warren!* [14] Briarwood! [15] Greyvein Mine! [16] Thornwick Grove! [17] Underways! [18] Cinderdeep! [19] Ashen Bastion! [20] Sallow Fen! [21] Galecrown Spire! [22] Take it (Bats in the Belfry) [23] Take it (Back to the Warren)
```

### 15

```text
/home/user/gamerquest/tools/petgamer/play "press Hand in all (8); look; key Escape; go Town Hall; look"
```

```text
Call 15 of 90, run 0 of 150, about 13.9 hours played
Town Hall | 4893 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | The desk is full: 5 things waiting. Nothing new comes in until you clear some. | Peg's storeroom · waiting 93 trips | Peg's out of room. Her potions are stacked on the stairs, and she's already lost one customer down them. | Send Tobin with planks | Costs 15 Planks. | Peg +15, Tobin +5 | Do it | She'll have to manage | Costs nothing. | Peg -5 | Do it | Hilde's cat, again · follows on · waiting 92 trips | Hilde's cat is missing again. Pip has already asked whether the reward still stands. | Put up the reward again · this will come back | Costs 138 gold. | Pip +5, Hilde +5 | Do it | Ask Pip where the cat is | Costs nothing. | Pip -10, Hilde +5 | Do it | Let Hilde look herself | Costs nothing. | Hilde -5, Garrick -5 | Do it | Talk in the square · waiting 90 trips | Widow Fenwick has been telling the whole square that you sleep in your boots. You do, but that's not the point. | Have her round for tea | Costs 184 gold. | Widow Fenwick +20 | Do it | Start a rumour about her | Costs nothing. | Widow Fenwick -15, Peg +5 | Do it | Let it blow over | Costs nothing. | Widow Fenwick -5 | Do it | A statue of the mayor · waiting 87 trips | The council has voted to put up a statue of you i ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Business (5)* [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger [7] Do it (Send Tobin with planks) [8] Do it (She'll have to manage) [9] Do it (Put up the reward again) [10] Do it (Ask Pip where the cat is) [11] Do it (Let Hilde look herself) [12] Do it (Have her round for tea) [13] Do it (Start a rumour about her) [14] Do it (Let it blow over) [15] Do it (Pay for it yourself) [16] Do it (The town pays) [17] Do it (No statue, thank you) [18] Do it (Hilde's wins) [19] Do it (Peg's wins) [20] Do it (Marla's wins) [21] Do it (A three-way tie, and a prize each)
```

### 16

```text
/home/user/gamerquest/tools/petgamer/play "say Job board paid out 8 at once with Hand in all. Lovely button.; key Escape; go Training hall; look"
```

```text
Call 16 of 90, run 0 of 150, about 13.9 hours played
Noted.
Training hall | Character level 78 | 1 talent point to spend | 4893 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Priest 74 | ✕ | Slot 2 | Warrior 74 | ✕ | Slot 3 | Rogue 71 | ✕ | Classes | Ability bar | Talents and builds 1 | Classes | Adventurer 78POINTS | always | Warrior 74POINTS | slot 2 | Pyromancer 49 | Mage 43 | Priest 74POINTS | slot 1 | Druid 45 | Rogue 71POINTS | slot 3 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Priest out | Its talent points come back to you to spend again. | Priest 74 | 18,068 of 26,278 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | +2 mana · next point at level 76 | +1 spell power | Mend ON YOUR BAR 5 mana · no cooldown | Heal 16 Health, plus your spell power. | Heals 47 (16 base, +19 spell power, +35% healing) | Blessing 5 mana · 8 turn cooldown | Gain 11 Guard, plus your spell power. Guard takes hits before your Health does. | Guard 30  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Priest 74 [4] ✕ [5] Slot 2 Warrior 74 [6] ✕ [7] Slot 3 Rogue 71 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Adventurer 78POINTS always [13] Warrior 74POINTS slot 2 [14] Pyromancer 49 [15] Mage 43 [16] Priest 74POINTS slot 1* [17] Druid 45 [18] Rogue 71POINTS slot 3 [19] Take Priest out
```

### 17

```text
/home/user/gamerquest/tools/petgamer/play "press Talents and builds 1; look; more"
```

```text
Call 17 of 90, run 0 of 150, about 13.9 hours played
...(11 base, +19 spell power) | Guardian Spirit ON YOUR BAR 7 mana · 25 turn cooldown | For 10 turns, a hit that would kill you heals you to half your Health instead. | Radiance 8 mana · 6 turn cooldown | Heal 6 Health, plus 3 for each enemy within 2 tiles. They're dazed for 1 turn. | Heals 34 (6 base, +19 spell power, +35% healing) | Consecrate 8 mana · 10 turn cooldown | Bless the 3x3 patch of ground around you for 5 turns. Any enemy standing on it takes 3 holy damage a turn, plus your spell power.
Training hall | Character level 78 | 1 talent point to spend | 4893 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Priest 74 | ✕ | Slot 2 | Warrior 74 | ✕ | Slot 3 | Rogue 71 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 26 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Warrior POINTS | Rogue POINTS | Priest tree · 11 points Reset | Tier 1 | Greater Mend | 1 / 3 | Mend heals 2 more per rank. (+2 healing total) | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 1 / 3 | Blessing gives 3 more Guard per rank. (+3 Guard total) | + | − | Renewal | 3 / 3 | Heal 1 Health per kill, per rank. (3 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 3 / 3 | Mend heals 2 more per rank. (+6 total) | + | − | Martyr | 0 / 3 | Each time you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Yours | Mend and Bl ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Priest 74 [4] ✕ [5] Slot 2 Warrior 74 [6] ✕ [7] Slot 3 Rogue 71 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Priest POINTS* [15] Warrior POINTS [16] Rogue POINTS [17] Reset [18] + (Greater Mend) [19] − (Greater Mend) [20] − (Devotion) [21] + (Shield of Faith) [22] − (Shield of Faith) [23] − (Renewal) [24] − (Deep Mend) [25] + (Martyr) [26] + (Sanctity) [27] + (Shining) [28] Build name [29] Save
```

### 18

```text
/home/user/gamerquest/tools/petgamer/play "press 25; key Escape; go Dungeons; look; more"
```

```text
Call 18 of 90, run 0 of 150, about 13.9 hours played
...essing cost 1 less mana. | Free once tier 3 opens. | Tier 4 | Sanctity | 0 / 3 | +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Yours | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 1 more point above | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 4 more points above, and Priest level 75 | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 7 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | No builds yet. Save one and your classes, talents and ability bar are kept under a name, so you can switch back in one click. | Save
Dungeons | 4893 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 11× · drops Scrap (you have 35), and Goblin Peppers for the tavern (you have 32) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 58× · drops Timber, and Briar Mushrooms for the tavern (you have 365) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 30× · drops Ore, and Cave Crabs for the tavern (you have 1) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 33× · drops Heartwood (you have 53), and Thornberries for the tavern (you have 122) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine1 JOB HERE) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown Spire)
```

### 19

```text
/home/user/gamerquest/tools/petgamer/play "press 10; look; idle"
```

```text
Call 19 of 90, run 1 of 150, about 14.0 hours played
The run is over: 230 kills in all.
Dungeon cleared | Reached floor 28 · 230 kills · 22592 XP earned (kept) | Banked 215 gold, 12 Stormglass and brought home 12 items (see your cottage). | Lowest Health: 131 of 187 · 3 potions used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your farm made 3 Planks, 2 Fittings, 3 Vegetables. | The pet house is filthy. No stray will move in until you muck it out. | Short Sword of the Fox | Ring of Embers | Staff | Jerkin | Mace of the Fox | Maul of the Mind | Boots of Fortune | Sharp Bow | Sharp Bow | Hand Axe of the Fox | Sharp Greataxe | Tome | Back to town
BUTTONS: [1] Back to town
```

### 20

```text
/home/user/gamerquest/tools/petgamer/play "say Spire idled first try now, 12 Stormglass a run, lowest HP 131 of 187. Five tries to beat it and now it is a nap.; press Back to town; key o; look"
```

```text
Call 20 of 90, run 1 of 150, about 14.0 hours played
Noted.
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | Idle stops when the dungeon is done. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Escape Scroll | Never | Under 15% | Under 25% | Auto never reads one. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On* [6] Careful [7] Idle [8] Off [9] Off* [10] On [11] Never [12] Under 25% [13] Under 40% [14] Under 60%* [15] Never [16] Under 10% [17] Under 25%* [18] Under 50% [19] Never* [20] Under 15% [21] Under 25% [22] Off [23] On* [24] Choose abilities
```

### 21

```text
/home/user/gamerquest/tools/petgamer/play "press 10; key Escape; go Dungeons; press 10; idle"
```

```text
Call 21 of 90, run 11 of 150, about 14.7 hours played
The run is over: 248 kills in all.
Repeat sends you straight back in (run 2). The run is over: 255 kills in all.
Repeat sends you straight back in (run 3). The run is over: 253 kills in all.
Repeat sends you straight back in (run 4). The run is over: 248 kills in all.
Repeat sends you straight back in (run 5). The run is over: 251 kills in all.
Repeat sends you straight back in (run 6). The run is over: 265 kills in all.
Repeat sends you straight back in (run 7). The run is over: 245 kills in all.
Repeat sends you straight back in (run 8). The run is over: 258 kills in all.
Repeat sends you straight back in (run 9). The run is over: 251 kills in all.
Repeat sends you straight back in (run 10). The run is over: 240 kills in all.
Dungeon cleared | Reached floor 28 · 240 kills · 21242 XP earned (kept) | Banked 228 gold, 15 Stormglass and brought home 15 items (see your cottage). | Lowest Health: 135 of 187 · 1 potion used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Dizzy Apprentice done. Hand it in at the job board. | Chain Shirt | Amulet of the Fox | Mace of the Fox | Quiet Jerkin | Amulet of Precision | Lucky Buckler | Staff | Ashen Leather Cap | Iron Jerkin | Mace of the Mind | Maul of Embers | Staff of Precision | Sharp Mace | Stormglass Tome | Gloves of Precision | Back to town
BUTTONS: [1] Back to town
```

### 22

```text
/home/user/gamerquest/tools/petgamer/play "say WOW. Repeat on means one idle press did 10 runs. I thought the Signal bell did nothing last time, it was just switched Off in Menu.; press Back to town; go Dungeons; press 10; idle; press Back to town; look"
```

```text
Call 22 of 90, run 21 of 150, about 15.5 hours played
Noted.
The run is over: 269 kills in all.
Repeat sends you straight back in (run 2). The run is over: 250 kills in all.
Repeat sends you straight back in (run 3). The run is over: 236 kills in all.
Repeat sends you straight back in (run 4). The run is over: 268 kills in all.
Repeat sends you straight back in (run 5). The run is over: 260 kills in all.
Repeat sends you straight back in (run 6). The run is over: 245 kills in all.
Repeat sends you straight back in (run 7). The run is over: 252 kills in all.
Repeat sends you straight back in (run 8). The run is over: 240 kills in all.
Repeat sends you straight back in (run 9). The run is over: 253 kills in all.
Repeat sends you straight back in (run 10). The run is over: 249 kills in all.
Millbrook | Biscuit | 13495 gold | Character level 83 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (?), Fitter (!), Smelter (?)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 53 Heartwood, 15 Planks, 122 Thornberries, 365 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 8 Fittings, 14 Peat, 12 Bricks, 383 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 23

```text
/home/user/gamerquest/tools/petgamer/play "say 383 Stormglass after only 21 runs. The estimate said 19 clears and it was spot on. Gold and Bricks and Lenses are what is left.; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; build Glassblower"
```

```text
Call 23 of 90, run 21 of 150, about 15.5 hours played
Noted.
You put up a Glassblower.
Millbrook | Biscuit | 28040 gold | Character level 83 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (?), Fitter (!), Smelter (?), Glassblower (?)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 53 Heartwood, 15 Planks, 122 Thornberries, 365 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 14 Peat, 2 Bricks, 363 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 24

```text
/home/user/gamerquest/tools/petgamer/play "go Glassblower; look; key Escape; go Kiln; look"
```

```text
Call 24 of 90, run 21 of 150, about 15.5 hours played
Kiln | 28040 gold | Leave Esc | Waiting. It needs 2 Timber more to start a batch. | Each batch turns 2 Peat, 2 Timber into 3 Bricks, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Peat 6 of 6 · you have 14 | Put in 2 | Fill | Take back | Timber 0 of 6 · you have 0 | Put in 2 | Fill | Take back | Comes out | Bricks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Peat) (greyed: Put in 2) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

### 25

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Glassblower"
```

```text
Call 25 of 90, run 21 of 150, about 15.5 hours played
Glassblower | 28040 gold | Leave Esc | Waiting. It needs 2 Stormglass, 1 Herbs to start a batch. | Each batch turns 2 Stormglass, 1 Herbs into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 0 of 6 · you have 363 | Put in 2 | Fill | Take back | Herbs 0 of 3 · you have 0 | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Stormglass) [3] Fill (Stormglass) (greyed: Take back) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 26

```text
/home/user/gamerquest/tools/petgamer/play "say Built the Glassblower with one build command. It wants Herbs, and I have none, so a quick Briarwood trip for Timber then a Herb Garden.; key Escape; go Dungeons; press 3; idle; press Back to town; look"
```

```text
Call 26 of 90, run 22 of 150, about 15.5 hours played
Noted.
You see nothing left to do on this floor. (nothing)
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 48 | Health 188 / 188 | Mana 24 / 25 | The Briarwood · floor 4 / 4 | Menu O
No enemies in sight.
Log: Critical! You hit the Wolf for 96. / The Wolf dies. (+1 XP) / Catch Breath. / You pick up 8 gold. / You pick up 6 gold.
Objectives: Objectives ▾ J | Helped the Nervous Cartographer Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Iron Strike 4 mp [16] H 9 [17] M 2 [18] T 1 [19] B Bag 7 [20] Spc Wait (greyed: Enter Use)
```

### 27

```text
/home/user/gamerquest/tools/petgamer/play "key Enter; look"
```

```text
Call 27 of 90, run 22 of 150, about 15.5 hours played
Guard 48 | Health 188 / 188 | Mana 24 / 25 | The Briarwood · floor 4 / 4 | Menu O
No enemies in sight.
Log: Catch Breath. / You pick up 8 gold. / You pick up 6 gold.
Objectives: Objectives ▾ J | Helped the Nervous Cartographer Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Iron Strike 4 mp [16] H 9 [17] M 2 [18] T 1 [19] B Bag 7 [20] Spc Wait (greyed: Enter Use)
```

### 28

```text
/home/user/gamerquest/tools/petgamer/play "say Stuck: Briarwood floor 4 with no enemies, idle says nothing left to do, and Enter does nothing. Trying the town portal.; key t; look"
```

```text
Call 28 of 90, run 22 of 150, about 15.5 hours played
Noted.
Guard 48 | Health 188 / 188 | Mana 24 / 25 | The Briarwood · floor 4 / 4 | Menu O
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (?), Fitter (!), Smelter (?), Glassblower (?)
Bottom of the screen: F Auto Mode On Careful Idle Repeat Off On Abilities Off On Choose… 1 Mend 4 mp 2 Bloodlust 6 mp 3 Guardian Spirit 7 mp 4 Catch Breath 0 mp 3 kills 5 Iron Strike 4 mp H 6 M 2 T 0 B Bag 7 Spc Wait Enter Use
Supplies: 35 Scrap, 6 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 372 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 14 Peat, 2 Bricks, 363 Stormglass
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Iron Strike 4 mp [16] H 6 [17] M 2 [18] T 0 [19] B Bag 7 [20] Spc Wait (greyed: Enter Use)
```

### 29

```text
/home/user/gamerquest/tools/petgamer/play "look"
```

```text
Call 29 of 90, run 22 of 150, about 15.5 hours played
Back in town | Reached floor 4 · 63 kills · 63 XP earned (kept) | Banked 98 gold, 6 Timber, 7 Briar Mushrooms and brought home 7 items (see your cottage). | Never got hit · 1 potion used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Nervous Cartographer done. Hand it in at the job board. | Gloves | Ring of the Mind | Sharp Hand Axe | Hand Axe of the Mind | Jerkin | Amulet of Precision | Greataxe of Precision | Back to town
BUTTONS: [1] Back to town
```

### 30

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Dungeons; press 3; idle"
```

```text
Call 30 of 90, run 29 of 150, about 15.7 hours played
The run is over: 67 kills in all.
Repeat sends you straight back in (run 2). The run is over: 46 kills in all.
Repeat sends you straight back in (run 3). The run is over: 66 kills in all.
Repeat sends you straight back in (run 4). The run is over: 65 kills in all.
Repeat sends you straight back in (run 5). The run is over: 56 kills in all.
Repeat sends you straight back in (run 6). The run is over: 52 kills in all.
Repeat sends you straight back in (run 7). !You see nothing left to do on this floor. (nothing)
Guard 44 | Health 188 / 188 | Mana 25 / 25 | The Briarwood · floor 4 / 4 | Menu O
No enemies in sight.
Log: The Wolf dies. (+1 XP) / You find Hand Axe of the Mind (magic). / You pick up 9 gold. / You pick up 8 gold. / You pick up 10 gold.
Objectives: Objectives ▾ J | Kill Greymuzzle (floor 2).
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp [15] 5 Iron Strike 4 mp [16] H 9 [17] M 2 [18] T 2 [19] B Bag 7 [20] Spc Wait (greyed: Enter Use)
```

### 31

```text
/home/user/gamerquest/tools/petgamer/play "say Idle in Briarwood got stuck again on floor 4 with nothing left to do, twice now. Spire never did this. Repeat stops there too.; key t; press Back to town; look"
```

```text
Call 31 of 90, run 29 of 150, about 15.7 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 44 | Health 188 / 188 | Mana 25 / 25 | The Briarwood · floor 4 / 4 | Menu O
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (?), Fitter (!), Smelter (?), Glassblower (?)
Bottom of the screen: F Auto Mode On Careful Idle Repeat Off On Abilities Off On Choose… 1 Mend 4 mp 2 Bloodlust 6 mp 3 Guardian Spirit 7 mp 4 Catch Breath 0 mp 5 Iron Strike 4 mp H 6 M 2 T 1 B Bag 7 Spc Wait Enter Use
Supplies: 35 Scrap, 96 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 14 Peat, 2 Bricks, 363 Stormglass
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp [15] 5 Iron Strike 4 mp [16] H 6 [17] M 2 [18] T 1 [19] B Bag 7 [20] Spc Wait (greyed: Enter Use)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/play "look; press Back to town; go Kiln; press Take what's ready and fill it up; key Escape; build Herb Garden next to Glassblower; look"
```

```text
Call 32 of 90, run 29 of 150, about 15.7 hours played
You put up a Herb Garden.
Millbrook | Biscuit | 28894 gold | Character level 83 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln, Fitter (!), Smelter (?), Glassblower (?), Herb Garden
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 82 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 14 Peat, 2 Bricks, 363 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 33

```text
/home/user/gamerquest/tools/petgamer/play "go Herb Garden; look; key Escape; go Glassblower; press Take what's ready and fill it up; look"
```

```text
Call 33 of 90, run 29 of 150, about 15.7 hours played
Glassblower | 28894 gold | Leave Esc | Waiting. It needs 1 Herbs more to start a batch. | Each batch turns 2 Stormglass, 1 Herbs into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 6 of 6 · you have 357 | Put in 2 | Fill | Take back | Herbs 0 of 3 · you have 0 | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Stormglass) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

### 34

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key o; press Off; look"
```

```text
Call 34 of 90, run 29 of 150, about 15.7 hours played
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | No Auto button, and F does nothing. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Escape Scroll | Never | Under 15% | Under 25% | Auto never reads one. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On [6] Careful [7] Idle [8] Off* [9] Off [10] On* [11] Never [12] Under 25% [13] Under 40% [14] Under 60%* [15] Never [16] Under 10% [17] Under 25%* [18] Under 50% [19] Never* [20] Under 15% [21] Under 25% [22] Off [23] On* [24] Choose abilities
```

### 35

```text
/home/user/gamerquest/tools/petgamer/play "press 5; press 9; look"
```

```text
Call 35 of 90, run 29 of 150, about 15.7 hours played
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | Idle stops when the dungeon is done. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Escape Scroll | Never | Under 15% | Under 25% | Auto never reads one. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On* [6] Careful [7] Idle [8] Off [9] Off* [10] On [11] Never [12] Under 25% [13] Under 40% [14] Under 60%* [15] Never [16] Under 10% [17] Under 25%* [18] Under 50% [19] Never* [20] Under 15% [21] Under 25% [22] Off [23] On* [24] Choose abilities
```

### 36

```text
/home/user/gamerquest/tools/petgamer/play "say Turning Repeat off to restock workshops between runs. Ten runs at once is great for loot but the Kiln and Glassblower only hold three batches, so most of those floors are wasted for them.; key Escape; go Dungeons; press 9; idle; press Back to town; go Kiln; press Take what's ready and fill it up; key Escape; go Glassblower; press Take what's ready and fill it up; look"
```

```text
Call 36 of 90, run 30 of 150, about 15.8 hours played
Noted.
The run is over: 473 kills in all.
Glassblower | 29185 gold | Leave Esc | Waiting. It needs 1 Herbs more to start a batch. | Each batch turns 2 Stormglass, 1 Herbs into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 6 of 6 · you have 357 | Put in 2 | Fill | Take back | Herbs 0 of 3 · you have 0 | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Stormglass) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

### 37

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Herb Garden; look"
```

```text
Call 37 of 90, run 30 of 150, about 15.8 hours played
Millbrook | Biscuit | 29185 gold | Character level 83 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Herb Garden says: "You take out 1 Health Potion."
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln, Fitter (!), Smelter (?), Glassblower (?), Herb Garden
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 76 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 58 Peat, 11 Bricks, 357 Stormglass, 186 Fish
BUTTONS: [1] Build B [2] Menu O
```

### 38

```text
/home/user/gamerquest/tools/petgamer/play "say The Glassblower wants Herbs and nothing I can see says where Herbs come from. I built a Herb Garden expecting Herbs and got a Health Potion. Trying a Crop Plot.; build Crop Plot next to Glassblower; go Crop Plot; look"
```

```text
Call 38 of 90, run 30 of 150, about 15.8 hours played
Noted.
You put up a Crop Plot.
Crop Plot | 29185 gold | Leave Esc | Pick something to plant. It grows a little for every dungeon floor you clear. | Wheat | The easy one. Four sheaves of Wheat for the Mill. | Seed: 15 gold · grows in 6 floors · gives 4 Wheat | Plant | Wild Herbs | Sage, feverfew and something Hilde won't name. The Apothecary brews them into potions. | Seed: 20 gold · grows in 7 floors · gives 3 Herbs | Plant | Turnips | Quick and forgiving. Vegetables for the tavern. | Seed: 25 gold · grows in 6 floors · gives 3 Vegetables | Plant | Briar Mushrooms | A log of spores from the Briarwood. Mushrooms for the tavern, or bait. | Seed: 30 gold, 1 Timber · grows in 8 floors · gives 3 Briar Mushrooms | Plant | Healroot | A red root that brews itself into a Health Potion if you leave it long enough. | Seed: 60 gold, 2 Ore · grows in 10 floors · gives a Health Potion | Plant | Thornberry Bush | A cutting from Thornwick Grove. It bites, but the berries are worth it. | Seed: 50 gold, 2 Heartwood · grows in 12 floors · gives 3 Thornberries | Plant | Manabloom | A blue flower that hums at night. It ripens into a Mana Potion. | Seed: 90 gold, 3 Heartwood · grows in 14 floors · gives a Mana Potion | Plant | Fire Peppers | Planted in a pinch of Cinderstone. Peppers, and the salt that crusts on them. | Seed: 70 gold, 2 Cinderstone · grows in 10 floors · gives 3 Goblin Peppers and 1 Fire Salt | Plant | Sewer Cres ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Plant (Wheat) [3] Plant (Wild Herbs) [4] Plant (Turnips) [5] Plant (Briar Mushrooms) (greyed: Plant) [6] Plant (Thornberry Bush) [7] Plant (Manabloom) [8] Plant (Fire Peppers) [9] Plant (Sewer Cress) [10] Plant (Golden Wheat) [11] Plant (Wayfern)
```

### 39

```text
/home/user/gamerquest/tools/petgamer/play "press 3; key Escape; build Crop Plot next to Glassblower; go Crop Plot 2; press Plant (Wild Herbs); press 3; key Escape; build Crop Plot next to Glassblower; go Crop Plot 3; press 3; key Escape; go Dungeons; press 10; idle"
```

```text
Call 39 of 90, run 30 of 150, about 15.8 hours played
You put up a Crop Plot.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 29145 gold | Character level 83 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Message: You plant the wild herbs. Clear some dungeon floors and it'll be ready.
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln, Fitter (!), Smelter (?), Glassblower (?), Herb Garden, 2 Crop Plot
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 69 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 58 Peat, 11 Bricks, 357 Stormglass, 186 Fish
BUTTONS: [1] Build B [2] Menu O
```

### 40

```text
/home/user/gamerquest/tools/petgamer/play "go Crop Plot 2; look; key Escape; build Crop Plot next to Glassblower; go Crop Plot 3; press Plant (Wild Herbs); look"
```

```text
Call 40 of 90, run 30 of 150, about 15.8 hours played
You put up a Crop Plot.
Millbrook | Biscuit | 29125 gold | Character level 83 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Message: You plant the wild herbs. Clear some dungeon floors and it'll be ready.
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln, Fitter (!), Smelter (?), Glassblower (?), Herb Garden, 3 Crop Plot
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 65 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 58 Peat, 11 Bricks, 357 Stormglass, 186 Fish
BUTTONS: [1] Build B [2] Menu O
```

### 41

```text
/home/user/gamerquest/tools/petgamer/play "say Herbs come from a Crop Plot, planted as Wild Herbs. Three plots around the Glassblower now. The Glassblower card could say that.; go Dungeons; press 10; idle; press Back to town; go Crop Plot; look"
```

```text
Call 41 of 90, run 31 of 150, about 15.8 hours played
Noted.
The run is over: 254 kills in all.
Millbrook | Biscuit | 29436 gold | Character level 84 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Wild Herbs says: "You pick the wild herbs: 3 Herbs. Walk in again to plant something new."
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (?), Glassblower (?), Herb Garden (!), Crop Plot (+), 2 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 65 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 58 Peat, 11 Bricks, 376 Stormglass, 186 Fish, 3 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 42

```text
/home/user/gamerquest/tools/petgamer/play "go Crop Plot; press 3; key Escape; go Crop Plot 2; go Crop Plot 2; press 3; key Escape; go Crop Plot 3; go Crop Plot 3; press 3; key Escape; go Glassblower; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape; go Dungeons; press 10; idle; press Back to town; look"
```

```text
Call 42 of 90, run 31 of 150, about 15.8 hours played
Kiln | 29376 gold | Leave Esc | Working. Makes 3 Bricks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Peat, 2 Timber into 3 Bricks, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Peat 6 of 6 · you have 52 | Put in 2 | Fill | Take back | Timber 6 of 6 · you have 59 | Put in 2 | Fill | Take back | Comes out | Bricks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Peat) (greyed: Put in 2) (greyed: Fill) [3] Take back (Timber) (greyed: Take) [4] Take what's ready and fill it up
```

### 43

```text
/home/user/gamerquest/tools/petgamer/play "look"
```

```text
Call 43 of 90, run 31 of 150, about 15.8 hours played
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Peat) (greyed: Put in 2) (greyed: Fill) [3] Take back (Timber) (greyed: Take) [4] Take what's ready and fill it up
```

### 44

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons; press 10; idle; press Back to town; look"
```

```text
Call 44 of 90, run 32 of 150, about 15.9 hours played
The run is over: 237 kills in all.
Millbrook | Biscuit | 29600 gold | Character level 84 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (?), Glassblower (!), Herb Garden (!), 3 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 59 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 52 Peat, 20 Bricks, 389 Stormglass, 186 Fish, 6 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 45

```text
/home/user/gamerquest/tools/petgamer/play "go Crop Plot; go Crop Plot; press 3; key Escape; go Crop Plot 2; go Crop Plot 2; press 3; key Escape; go Crop Plot 3; go Crop Plot 3; press 3; key Escape; go Glassblower; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape"
```

### 46

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 10; idle; press Back to town; look"
```

```text
Call 45 of 90, run 32 of 150, about 15.9 hours played
Kiln | 29540 gold | Leave Esc | Waiting. It needs 2 Peat, 2 Timber to start a batch. | Each batch turns 2 Peat, 2 Timber into 3 Bricks, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Peat 0 of 6 · you have 52 | Put in 2 | Fill | Take back | Timber 0 of 6 · you have 59 | Put in 2 | Fill | Take back | Comes out | Bricks 9 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Peat) [3] Fill (Peat) (greyed: Take back) [4] Put in 2 (Timber) [5] Fill (Timber) (greyed: Take back) [6] Take (Bricks) [7] Take what's ready and fill it up
```

```text
Call 46 of 90, run 32 of 150, about 15.9 hours played
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Put in 2 (Peat) [3] Fill (Peat) (greyed: Take back) [4] Put in 2 (Timber) [5] Fill (Timber) (greyed: Take back) [6] Take (Bricks) [7] Take what's ready and fill it up
```

### 47

```text
/home/user/gamerquest/tools/petgamer/play "say Heads up: a call with about 18 actions silently stops at the 16th, with no message saying so.; press 7; look; key Escape; go Dungeons; press 10; idle; press Back to town; look"
```

```text
Call 47 of 90, run 33 of 150, about 16.0 hours played
Noted.
The run is over: 251 kills in all.
Millbrook | Biscuit | 29822 gold | Character level 84 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (?), Glassblower (!), Herb Garden (!), 3 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 53 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 46 Peat, 29 Bricks, 396 Stormglass, 186 Fish, 12 Herbs, 6 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 48

```text
/home/user/gamerquest/tools/petgamer/play "go Glassblower; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape; go Dungeons; press 10; idle; press Back to town; go Crop Plot; go Crop Plot; press 3; key Escape"
```

### 49

```text
/home/user/gamerquest/tools/petgamer/play "go Glassblower; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape; go Dungeons; press 10; idle; press Back to town; go Crop Plot 2; go Crop Plot 2; press 3; key Escape"
```

### 50

```text
/home/user/gamerquest/tools/petgamer/play "go Glassblower; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape; go Dungeons; press 10; idle; press Back to town; go Crop Plot 3; go Crop Plot 3; press 3; key Escape"
```

### 51

```text
/home/user/gamerquest/tools/petgamer/play "say This restocking loop is the chore part: walk to Glassblower, Kiln, three plots, then one Spire run, over and over. The Fill button is nice. A Fill everything button in town would be nicer.; go Glassblower; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape; go Dungeons; press 10; idle; press Back to town; look"
```

```text
Call 48 of 90, run 34 of 150, about 16.1 hours played
You see nothing left to do on this floor. (nothing)
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 19 | Health 175 / 189 | Mana 24 / 25 | Galecrown Spire · floor 28 / 28 | Menu O
No enemies in sight.
Log: You hit the Animated Armor for 37. / The Animated Armor dies. (+67 XP) / Catch Breath. / You pick up 3 gold. / You pick up 2 gold.
Objectives: Objectives ▾ J | Helped the Fretful Herbalist Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Iron Strike 4 mp [16] H 10 [17] M 0 [18] T 1 [19] B Bag 11 [20] Spc Wait (greyed: Enter Use)
```

```text
Call 49 of 90, run 34 of 150, about 16.1 hours played
You can only walk to places in town.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 19 | Health 175 / 189 | Mana 24 / 25 | Galecrown Spire · floor 28 / 28 | Menu O
No enemies in sight.
Log: Catch Breath. / You pick up 3 gold. / You pick up 2 gold.
Objectives: Objectives ▾ J | Helped the Fretful Herbalist Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Iron Strike 4 mp [16] H 10 [17] M 0 [18] T 1 [19] B Bag 11 [20] Spc Wait (greyed: Enter Use)
```

```text
Call 50 of 90, run 34 of 150, about 16.1 hours played
You can only walk to places in town.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 19 | Health 175 / 189 | Mana 24 / 25 | Galecrown Spire · floor 28 / 28 | Menu O
No enemies in sight.
Log: Catch Breath. / You pick up 3 gold. / You pick up 2 gold.
Objectives: Objectives ▾ J | Helped the Fretful Herbalist Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Iron Strike 4 mp [16] H 10 [17] M 0 [18] T 1 [19] B Bag 11 [20] Spc Wait (greyed: Enter Use)
```

```text
Call 51 of 90, run 34 of 150, about 16.1 hours played
Noted.
You can only walk to places in town.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 19 | Health 175 / 189 | Mana 24 / 25 | Galecrown Spire · floor 28 / 28 | Menu O
No enemies in sight.
Log: Catch Breath. / You pick up 3 gold. / You pick up 2 gold.
Objectives: Objectives ▾ J | Helped the Fretful Herbalist Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Iron Strike 4 mp [16] H 10 [17] M 0 [18] T 1 [19] B Bag 11 [20] Spc Wait (greyed: Enter Use)
```

### 52

```text
/home/user/gamerquest/tools/petgamer/play "say Same stuck bug, now on Spire floor 28: cleared floor, idle says nothing left to do, no way down, only a town portal gets me out. Burned 3 calls not noticing.; key t; look"
```

### 53

```text
/home/user/gamerquest/tools/petgamer/play "look; press Back to town; look"
```

```text
Call 52 of 90, run 34 of 150, about 16.1 hours played
Noted.
Guard 19 | Health 175 / 189 | Mana 24 / 25 | Galecrown Spire · floor 28 / 28 | Menu O
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln, Fitter (!), Smelter (?), Glassblower, Herb Garden (!), 3 Crop Plot (!)
Bottom of the screen: F Auto Mode On Careful Idle Repeat Off On Abilities Off On Choose… 1 Mend 4 mp 2 Bloodlust 6 mp 3 Guardian Spirit 7 mp 4 Catch Breath 0 mp 3 kills 5 Iron Strike 4 mp H 7 M 0 T 0 B Bag 11 Spc Wait Enter Use
Supplies: 35 Scrap, 47 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 40 Peat, 38 Bricks, 400 Stormglass, 186 Fish, 9 Herbs, 12 Lenses
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Iron Strike 4 mp [16] H 7 [17] M 0 [18] T 0 [19] B Bag 11 [20] Spc Wait (greyed: Enter Use)
```

```text
Call 53 of 90, run 34 of 150, about 16.1 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 19 | Health 175 / 189 | Mana 24 / 25 | Galecrown Spire · floor 28 / 28 | Menu O
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln, Fitter (!), Smelter (?), Glassblower, Herb Garden (!), 3 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 47 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 40 Peat, 38 Bricks, 400 Stormglass, 186 Fish, 9 Herbs, 12 Lenses
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Iron Strike 4 mp [16] H 7 [17] M 0 [18] T 0 [19] B Bag 11 [20] Spc Wait (greyed: Enter Use)
```

### 54

```text
/home/user/gamerquest/tools/petgamer/play "look"
```

```text
Call 54 of 90, run 34 of 150, about 16.1 hours played
Back in town | Reached floor 28 · 237 kills · 7557 XP earned (kept) | Banked 241 gold, 10 Stormglass and brought home 11 items (see your cottage). | Lowest Health: 162 of 189 · 5 potions used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your farm made 9 Bricks, 6 Lenses, 1 Health Potion. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Fretful Herbalist done. Hand it in at the job board. | Crown of Thistles | Grim Gloves | Greataxe of the Fox | Mace of the Fox | Chain Shirt | Quiet Gloves | Buckler | Buckler | Ring of Embers | Jerkin | Hand Axe of the Fox | Back to town
BUTTONS: [1] Back to town
```

### 55

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; build Glassblower; go Glassblower; press Take what's ready and fill it up; key Escape; go Glassblower 2; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape; go Dungeons; press 10; idle; press Back to town; look"
```

```text
Call 55 of 90, run 34 of 150, about 16.1 hours played
You can't afford a Glassblower. It costs 26 Stormglass, 13 Bricks, 6 Fittings.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 30063 gold | Character level 84 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (?), Glassblower (!), Herb Garden (!), 3 Crop Plot (!)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 47 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 4 Fittings, 40 Peat, 38 Bricks, 400 Stormglass, 186 Fish, 9 Herbs, 12 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 56

```text
/home/user/gamerquest/tools/petgamer/play "go Fitter; press Take what's ready and fill it up; key Escape; build Glassblower; go Glassblower; press Take what's ready and fill it up; key Escape; go Glassblower 2; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape"
```

```text
Call 56 of 90, run 34 of 150, about 16.1 hours played
You put up a Glassblower.
Millbrook | Biscuit | 30063 gold | Character level 84 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln, Fitter (?), Smelter (?), 2 Glassblower, Herb Garden (!), 3 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 41 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 34 Peat, 34 Bricks, 362 Stormglass, 186 Fish, 3 Herbs, 18 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 57

```text
/home/user/gamerquest/tools/petgamer/play "say Built a second Glassblower to double the Lenses. Nice that the game just quotes the price when I cannot afford it.; go Crop Plot; go Crop Plot; press 3; key Escape; go Crop Plot 2; go Crop Plot 2; press 3; key Escape; go Dungeons; press 10; idle; press Back to town; look"
```

```text
Call 57 of 90, run 35 of 150, about 16.1 hours played
Noted.
The run is over: 258 kills in all.
Millbrook | Biscuit | 30383 gold | Character level 84 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (?), Smelter (?), 2 Glassblower (!), Herb Garden (!), 3 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 41 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 34 Peat, 34 Bricks, 385 Stormglass, 186 Fish, 9 Herbs, 18 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 58

```text
/home/user/gamerquest/tools/petgamer/play "go Glassblower; press Take what's ready and fill it up; key Escape; go Glassblower 2; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape; go Dungeons; press 10; idle; press Back to town; look"
```

```text
Call 58 of 90, run 36 of 150, about 16.2 hours played
The run is over: 256 kills in all.
Millbrook | Biscuit | 30699 gold | Character level 84 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (?), Smelter (?), 2 Glassblower (!), Herb Garden (!), 3 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 35 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 28 Peat, 43 Bricks, 392 Stormglass, 186 Fish, 3 Herbs, 30 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 59

```text
/home/user/gamerquest/tools/petgamer/play "go Crop Plot 3; go Crop Plot 3; press 3; key Escape; go Glassblower; press Take what's ready and fill it up; key Escape; go Glassblower 2; press Take what's ready and fill it up; key Escape; go Dungeons; press 10; idle; press Back to town; look"
```

### 60

```text
/home/user/gamerquest/tools/petgamer/play "go Your cottage; go Loot bucket; press Sell all; press Yes; look; key Escape; key Escape; go Glassblower; press Take what's ready and fill it up; key Escape; go Glassblower 2; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up"
```

```text
Call 59 of 90, run 37 of 150, about 16.3 hours played
The run is over: 256 kills in all.
Millbrook | Biscuit | 30987 gold | Character level 84 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (?), Smelter (?), 2 Glassblower (!), Herb Garden (!), 3 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 35 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 28 Peat, 43 Bricks, 399 Stormglass, 186 Fish, 42 Lenses
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 60 of 90, run 37 of 150, about 16.3 hours played
Kiln | 36698 gold | Leave Esc | Working. Makes 3 Bricks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Peat, 2 Timber into 3 Bricks, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Peat 6 of 6 · you have 22 | Put in 2 | Fill | Take back | Timber 6 of 6 · you have 29 | Put in 2 | Fill | Take back | Comes out | Bricks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Peat) (greyed: Put in 2) (greyed: Fill) [3] Take back (Timber) (greyed: Take) [4] Take what's ready and fill it up
```

### 61

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Crop Plot; go Crop Plot; press 3; key Escape; go Glassblower; press Take what's ready and fill it up; key Escape; key o; press 10; look"
```

### 62

```text
/home/user/gamerquest/tools/petgamer/play "say Lenses 42 of 45 and Bricks done, only gold left at 36698 of 50000. Turning Repeat back on to let the Spire pay me.; key Escape; go Job board; press Hand in all (2); key Escape; go Dungeons; press 10; idle; look"
```

```text
Call 61 of 90, run 37 of 150, about 16.3 hours played
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Escape Scroll | Never | Under 15% | Under 25% | Auto never reads one. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On* [6] Careful [7] Idle [8] Off [9] Off [10] On* [11] Never [12] Under 25% [13] Under 40% [14] Under 60%* [15] Never [16] Under 10% [17] Under 25%* [18] Under 50% [19] Never* [20] Under 15% [21] Under 25% [22] Off [23] On* [24] Choose abilities
```

```text
Call 62 of 90, run 37 of 150, about 16.3 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 36678 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (28) | ✓ Opened the Forgotten Footlocker | Reward: 8550 XP | Hand in | ✓ Helped the Dizzy Apprentice | Reward: 11970 XP, 343 gold | Hand in | ✓ Brought home the Old Locket | Reward: 8550 XP, 245 gold | Hand in | ✓ Opened the Smuggler's Strongbox | Reward: 8550 XP | Hand in | ✓ Put down the Lightning Rod | Reward: 15390 XP, 441 gold | Hand in | ✓ Brought home the Sealed Letter | Reward: 8550 XP, 245 gold | Hand in | ✓ Helped the Bored Naturalist | Reward: 10260 XP, 294 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 8550 XP, 245 gold | Hand in | ✓ Helped the Hired Porter | Reward: 8550 XP, 245 gold | Hand in | ✓ Brought home the Scattered Coin Purse | Reward: 8550 XP, 245 gold | Hand in | ✓ Helped the Nervous Cartographer | Reward: 90 XP, 20 gold | Hand in | ✓ Helped the Shaken Peddler | Reward: 90 XP, 20 gold | Hand in | ✓ Helped the Limping Sellsword | Reward: 144 XP, 32 gold | Hand in | ✓ Brought home the Drowned Bell | Reward: 4200 XP, 200 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | NEW | Trial by Fire | Clear the Ashen Bastion as a Pyromancer, and make sure the Ashen Marshal is Burning when it falls, or that a fire spell lands the kill ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (28) [3] Hand in (✓ Opened the Forgotten Footlocker) [4] Hand in (✓ Helped the Dizzy Apprentice) [5] Hand in (✓ Brought home the Old Locket) [6] Hand in (✓ Opened the Smuggler's Strongbox) [7] Hand in (✓ Put down the Lightning Rod) [8] Hand in (✓ Brought home the Sealed Letter) [9] Hand in (✓ Helped the Bored Naturalist) [10] Hand in (✓ Helped the Fretful Herbalist) [11] Hand in (✓ Helped the Hired Porter) [12] Hand in (✓ Brought home the Scattered Coin Purse) [13] Hand in (✓ Helped the Nervous Cartographer) [14] Hand in (✓ Helped the Shaken Peddler) [15] Hand in (✓ Helped the Limping Sellsword) [16] Hand in (✓ Brought home the Drowned Bell) [17] Take it (Trial by Fire) [18] Take it (Roots and Teeth) [19] Take it (Up Close) [20] Goblin Warren!* [21] Briarwood! [22] Greyvein Mine! [23] Thornwick Grove! [24] Underways! [25] Cinderdeep! [26] Ashen Bastion! [27] Sallow Fen! [28] Galecrown Spire! [29] Take it (Bats in the Belfry) [30] Take it (Back to the Warren)
```

### 63

```text
/home/user/gamerquest/tools/petgamer/play "say 28 quests had piled up on the Job board from idling, a fortune in XP. I never looked. A toast for ready quests would help.; press 2; key Escape; go Dungeons; press 10; idle; look"
```

```text
Call 63 of 90, run 47 of 150, about 17.0 hours played
Noted.
The run is over: 255 kills in all.
Repeat sends you straight back in (run 2). The run is over: 249 kills in all.
Repeat sends you straight back in (run 3). The run is over: 256 kills in all.
Repeat sends you straight back in (run 4). The run is over: 243 kills in all.
Repeat sends you straight back in (run 5). The run is over: 237 kills in all.
Repeat sends you straight back in (run 6). The run is over: 253 kills in all.
Repeat sends you straight back in (run 7). The run is over: 246 kills in all.
Repeat sends you straight back in (run 8). The run is over: 257 kills in all.
Repeat sends you straight back in (run 9). The run is over: 246 kills in all.
Repeat sends you straight back in (run 10). The run is over: 262 kills in all.
Dungeon cleared | Reached floor 28 · 262 kills · 13127 XP earned (kept) | Banked 367 gold, 18 Stormglass and brought home 22 items (see your cottage). | Lowest Health: 156 of 190 · 2 potions used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Ashen Greataxe | Sturdy Chain Shirt | Sharp Hand Axe | Short Sword of the Mind | Gloves of Vigor | Leather Cap | Buckler | Sharp Greataxe | Mudlark Waders | Bow of Embers | Amulet of the Mind | Sharp Greataxe | Staff of the Mind | Greataxe of the Fox | Quiet Jerkin | Iron Leather Cap | Bow of Vigor | Leather Cap | Bow of Vigor | Leather Cap of the Scholar | Gloves of the Fox | Stormglass Tome | Back to town
BUTTONS: [1] Back to town
```

### 64

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; look"
```

```text
Call 64 of 90, run 47 of 150, about 17.0 hours played
Millbrook | Biscuit | 52569 gold | Character level 87 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (?), Smelter (?), Glassblower (!), Herb Garden (!), 3 Crop Plot (!), Glassblower (?)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 29 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 22 Peat, 52 Bricks, 567 Stormglass, 186 Fish, 54 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 65

```text
/home/user/gamerquest/tools/petgamer/play "say Everything ready: 567 glass, 54 lenses, 52 bricks, 52569 gold. About 3 hours of game time for the Sledge. Fine, because I set it and walked, but the middle restock loop was dull.; go Workshop; press Around town; press Build it; look"
```

```text
Call 65 of 90, run 47 of 150, about 17.0 hours played
Noted.
Workshop | 2569 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town 1 | Your cottage 2 | Built 24 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 29 Timber, 0 Ore, 2569 gold) | Ore comes from Greyvein Mine. | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 0 Steel, 0 Fittings, 15 Planks, 2569 gold) | Steel comes from The Ashen Bastion. Fittings come from the Fitter. | 120 Steel to go: about 8 more clears of the Ashen Bastion, going by your last few. | Build it | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | 30 Cinderstone, 8 Tools, 4000 gold (you have 188 Cinderstone, 2 Tools, 2569 gold) | Build it | Pet house, grand | An upstairs, a scratching post and a window seat. Room for 3. | 20 Steel, 20 Cinderstone, 6000 gold (you have 0 Steel, 188 Cinderstone, ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring [4] Around town 1* [5] Your cottage 2 [6] Built 24 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Drafting table)
```

### 66

```text
/home/user/gamerquest/tools/petgamer/play "say SLEDGE AND FURS BUILT. Frostfang Pass is open. That felt great, three hours of saving in one click.; key Escape; go Dungeons; more"
```

```text
Call 66 of 90, run 47 of 150, about 17.0 hours played
Noted.
... 2569 gold) | Steel comes from The Ashen Bastion. | 20 Steel to go: about 2 more clears of the Ashen Bastion, going by your last few. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 0 Ore, 188 Cinderstone, 2 Tools, 2569 gold) | Ore comes from Greyvein Mine. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 29 Timber, 0 Ore, 35 Scrap, 2569 gold) | Ore comes from Greyvein Mine. | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 29 Timber, 15 Planks, 2569 gold) | Build it | ↓ After the better reel or the war drum or the hedgerow or the pet house, grand | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel first. | Spinning lure | Less junk on the hook, and rare fish bite half again as often. | Needs the better reel first. | Challenge board | A board by the north road with three more ways to make a late dungeon harder: a dry run (no potions), lights out (you see 3 tiles) and a swarm (twice the monsters). Clearing one earns its boss trophy for the museum. | Needs the war drum first. | Drain the bottom field | Digs drain
Dungeons | 2569 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Grim Chain Shirt (level 82). | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 11× · drops Scrap (you have 35), and Goblin Peppers for the tavern (you have 32) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 64× · drops Timber (you have 29), and Briar Mushrooms for the tavern (you have 442) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 30× · drops Ore, and Cave Crabs for the tavern (you have 1) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 33× · drops Heartwood (you have 53), and Thornberries for the tavern (you have 1 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine1 JOB HERE) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown Spire) [11] Set out (Frostfang PassNEXT)
```

### 67

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; wear Grim Chain Shirt; items"
```

```text
Call 67 of 90, run 47 of 150, about 17.0 hours played
You equip Grim Chain Shirt instead of Bright Chain Shirt.
ON YOU: [gloves] Lucky Gloves (rare, level 82, gloves): +6% crit chance, +4 spell power, +3 weapon damage | [chest] Grim Chain Shirt (rare, level 82, chest): +12 armor, +20 Health | [boots] Grim Boots (rare, level 72, boots): +2% dodge, +18 Health, +4 spell power | [ring] Iron Ring (rare, level 72, ring): +18 Health, +6 mana | [helmet] Storm Leather Cap (rare, level 72, helmet): +27 Health, +4% crit chance | [amulet] Old Amulet (rare, level 64, amulet): +16 Health, +3 spell power | [offhand] Sturdy Buckler (magic, level 77, offhand): +10 armor | [weapon] Sharp Mace (magic, level 82, weapon): 17–20 damage, +3 weapon damage | [ring2] Quiet Ring (rare, level 44, ring): +12 Health, +3 spell power, +3% dodge
IN YOUR STASH, highest level first: Featherstep Boots (unique, level 82, boots): +5% dodge, When you dodge an attack up close, hit back for 8, Light as a dance step, and just as rude. {if equipped: -18 Health, -4 spell power} | Crown of Thistles (unique, level 82, helmet): +13 Health, Anything that hits you up close takes 7 damage, It hurts to wear. It hurts more to hit. {if equipped: -14 Health} | Lucky Copper (unique, level 81, ring): +8% gold found, +4% chance of magic or better gear, +2% crit chance, A bent coin on a loop of wire. It's been lucky for everyone but the last owner. {if equipped: -18 Health, -6 mana} | Mire Mother's Locket (unique, level 74, amulet): Healing is 12% stronger, Potions do 15% more, There's a lock of hair inside. You don't want to know whose. {if equipped: -16 Health, -3 spell power} | Bright Chain Shirt (rare, level 72, chest): +6 armor, +18 Health, +4 spell power {if equipped: -2 Health, -6 armor, +4 spell power}
Millbrook | Biscuit | 2569 gold | Character level 87 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (?), Smelter (?), Glassblower (!), Herb Garden (!), 3 Crop Plot (!), Glassblower (?)
Bottom of the screen: Next: your Quiet Ring is only item level 44. The smith makes level 80 gear for 330 gold a try. Then clear Frostfang Pass (level 77+). Save some gold too: the Vault lift after it costs 70,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 29 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 22 Peat, 7 Bricks, 167 Stormglass, 186 Fish, 9 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 68

```text
/home/user/gamerquest/tools/petgamer/play "go Training hall; press Talents and builds 3; press Priest POINTS; look"
```

```text
Call 68 of 90, run 47 of 150, about 17.0 hours played
Training hall | Character level 87 | 3 talent points to spend | 2569 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 87 | Slot 1 | Priest 83 | ✕ | Slot 2 | Warrior 83 | ✕ | Slot 3 | Rogue 81 | ✕ | Classes | Ability bar | Talents and builds 3 | Talents · 3 of 29 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Warrior POINTS | Rogue POINTS | Priest tree · 12 points Reset | Tier 1 | Greater Mend | 1 / 3 | Mend heals 2 more per rank. (+2 healing total) | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 1 / 3 | Blessing gives 3 more Guard per rank. (+3 Guard total) | + | − | Renewal | 3 / 3 | Heal 1 Health per kill, per rank. (3 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 3 / 3 | Mend heals 2 more per rank. (+6 total) | + | − | Martyr | 1 / 3 | Each time you're hit with no Guard up, gain 2 Guard per rank. (2 Guard total) | + | − | Serenity | Yo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 87 [3] Slot 1 Priest 83 [4] ✕ [5] Slot 2 Warrior 83 [6] ✕ [7] Slot 3 Rogue 81 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Reset all [13] Adventurer POINTS [14] Priest POINTS* [15] Warrior POINTS [16] Rogue POINTS [17] Reset [18] + (Greater Mend) [19] − (Greater Mend) [20] − (Devotion) [21] + (Shield of Faith) [22] − (Shield of Faith) [23] − (Renewal) [24] − (Deep Mend) [25] + (Martyr) [26] − (Martyr) [27] + (Sanctity) [28] + (Shining) [29] + (Faithful) [30] + (Quick Prayers) [31] Build name [32] Save
```

### 69

```text
/home/user/gamerquest/tools/petgamer/play "press 27; press 27; press 27; key Escape; key o; press 9; key Escape; go Dungeons; press 11; idle"
```

```text
Call 69 of 90, run 48 of 150, about 17.1 hours played
The run is over: 618 kills in all.
Dungeon cleared | Reached floor 36 · 618 kills · 24577 XP earned (kept) | Banked 304 gold, 24 Rime and brought home 20 items (see your cottage). | Lowest Health: 92 of 204 · 4 potions used | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | The road on to the Deepvault is blocked. Tobin can build the vault lift to get you through. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Fretful Herbalist done. Hand it in at the job board. | Staff of Vigor | Buckler | Maul of the Mind | Short Sword of the Mind | Ring of Vigor | Hand Axe of Embers | Bright Bow | Sharp Gloves | Hand Axe of the Fox | Amulet of the Fox | Maul of Embers | Hand Axe of Embers | Jerkin | Leather Cap of the Fox | Amulet of Fortune | Gilded Amulet | Staff | Bow of Embers | Sharp Maul | Mace of Precision | Back to town
BUTTONS: [1] Back to town
```

### 70

```text
/home/user/gamerquest/tools/petgamer/play "say FROSTFANG PASS cleared first try on idle! Lowest HP 92 of 204, the first time it felt close in a while. No wall at all after 3 hours of saving, a little anticlimactic.; press Back to town; go Workshop; press Around town; look"
```

```text
Call 70 of 90, run 48 of 150, about 17.1 hours played
Noted.
Workshop | 2873 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town 1 | Your cottage 2 | Built 24 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 29 Timber, 0 Ore, 2873 gold) | Ore comes from Greyvein Mine. | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 0 Steel, 0 Fittings, 15 Planks, 2873 gold) | Steel comes from The Ashen Bastion. Fittings come from the Fitter. | 120 Steel to go: about 8 more clears of the Ashen Bastion, going by your last few. | Build it | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | 30 Cinderstone, 8 Tools, 4000 gold (you have 188 Cinderstone, 2 Tools, 2873 gold) | Build it | Pet house, grand | An upstairs, a scratching post and a window seat. Room for 3. | 20 Steel, 20 Cinderstone, 6000 gold (you have 0 Steel, 188 Cinderstone, ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring [4] Around town 1* [5] Your cottage 2 [6] Built 24 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Drafting table)
```

### 71

```text
/home/user/gamerquest/tools/petgamer/play "press Adventuring; more"
```

```text
Call 71 of 90, run 48 of 150, about 17.1 hours played
... 2873 gold) | Steel comes from The Ashen Bastion. | 20 Steel to go: about 2 more clears of the Ashen Bastion, going by your last few. | Build it | Vault lift | A cage and a winch to get you down the Deepvault shaft, and back up. | 450 Rime, 45 Cold Stores, 45 Fittings, 70000 gold (you have 24 Rime, 0 Cold Stores, 0 Fittings, 2873 gold) | Cold Stores come from the Icehouse. Fittings come from the Fitter. | 426 Rime to go: about 18 more clears of Frostfang Pass, going by your last few. With Tobin's War drum it's about 12, if you can clear it on Hard. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 0 Ore, 188 Cinderstone, 2 Tools, 2873 gold) | Ore comes from Greyvein Mine. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 29 Timber, 0 Ore, 35 Scrap, 2873 gold) | Ore comes from Greyvein Mine. | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 29 Timber, 15 Planks, 2873 gold) | Build it | ↓ After the better reel or the war drum or the hedgerow or the pet house, grand | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel
Workshop | 2873 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town 1 | Your cottage 2 | Built 24 | Nothing left to build here for now. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring* [4] Around town 1 [5] Your cottage 2 [6] Built 24
```

### 72

```text
/home/user/gamerquest/tools/petgamer/play "say Vault lift: 450 Rime, 45 Cold Stores, 45 Fittings, 70000 gold. Another bigger bill right after the last one. This is where I would start asking whether I want to keep going.; key Escape; build Icehouse"
```

```text
Call 72 of 90, run 48 of 150, about 17.1 hours played
Noted.
You can't afford a Icehouse. It costs 20 Rime, 10 Bricks, 10 Planks.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 2873 gold | Character level 87 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (?), Smelter (?), Glassblower (!), Herb Garden (!), 3 Crop Plot (!), Glassblower (?)
Bottom of the screen: Next: your Quiet Ring is only item level 44. The smith makes level 87 gear for 358 gold a try. Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 29 Timber, 53 Heartwood, 15 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 22 Peat, 7 Bricks, 167 Stormglass, 186 Fish, 9 Lenses, 24 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 73

```text
/home/user/gamerquest/tools/petgamer/play "takedown Glassblower; takedown Glassblower; go Kiln; press Take what's ready and fill it up; key Escape; build Icehouse; go Icehouse; look"
```

```text
Call 73 of 90, run 48 of 150, about 17.1 hours played
You took the Glassblower down and got back 26 Stormglass, 13 Bricks, 6 Fittings.
You took the Glassblower down and got back 20 Stormglass, 10 Bricks, 4 Fittings.
You put up a Icehouse.
Icehouse | 2873 gold | Leave Esc | Waiting. It needs 2 Rime, 3 Fish to start a batch. | Each batch turns 2 Rime, 3 Fish into 2 Cold Stores, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Rime 0 of 6 · you have 4 | Put in 2 | Fill | Take back | Fish 0 of 9 · you have 186 | Put in 3 | Fill | Take back | Comes out | Cold Stores 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Rime) [3] Fill (Rime) (greyed: Take back) [4] Put in 3 (Fish) [5] Fill (Fish) (greyed: Take back) (greyed: Take) [6] Take what's ready and fill it up
```

### 74

```text
/home/user/gamerquest/tools/petgamer/play "say Took the two Glassblowers down and got every Fitting, Brick and Stormglass back. Full refunds are the best thing in the building system.; press Fill (Rime); press Fill (Fish); key Escape; key o; press 10; key Escape; go Dungeons; press 11; idle"
```

```text
Call 74 of 90, run 58 of 150, about 18.1 hours played
Noted.
The run is over: 619 kills in all.
Repeat sends you straight back in (run 2). The run is over: 636 kills in all.
Repeat sends you straight back in (run 3). The run is over: 608 kills in all.
Repeat sends you straight back in (run 4). The run is over: 632 kills in all.
Repeat sends you straight back in (run 5). The run is over: 642 kills in all.
Repeat sends you straight back in (run 6). The run is over: 633 kills in all.
Repeat sends you straight back in (run 7). The run is over: 618 kills in all.
Repeat sends you straight back in (run 8). The run is over: 626 kills in all.
Repeat sends you straight back in (run 9). The run is over: 631 kills in all.
Repeat sends you straight back in (run 10). The run is over: 659 kills in all.
Dungeon cleared | Reached floor 36 · 659 kills · 25022 XP earned (kept) | Banked 382 gold, 28 Rime and brought home 31 items (see your cottage). | Lowest Health: 129 of 204 · 1 potion used | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Nervous Cartographer done. Hand it in at the job board. | Leather Cap | Ring of the Fox | Sharp Greataxe | Chain Shirt | Buckler | Ring of Fortune | Tome of the Fox | Sharp Short Sword | Bow of the Mind | Old Buckler | Bow of the Mind | Lucky Ring | Tome of the Fox | Buckler of the Fox | Mace of the Fox | Hand Axe of the Mind | Sharp Bow | Ring of Embers | Leather Cap of the Fox | Short Sword of the Fox | Greataxe of the Mind | Bow of the Mind | Ashen Ring | Gloves | Ring of the Mind | Boots of Precision | Sharp Hand Axe | Tome | Ashen Jerkin | Iron Maul | White Stag Bow | Back to town
BUTTONS: [1] Back to town
```

### 75

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; go Job board; press 2; key Escape; go Icehouse; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 75 of 90, run 58 of 150, about 18.1 hours played
Millbrook | Biscuit | 22528 gold | Character level 89 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter (?), Smelter (?), Herb Garden (!), 3 Crop Plot (!), Icehouse
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 23 Timber, 53 Heartwood, 5 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 10 Fittings, 16 Peat, 29 Bricks, 219 Stormglass, 171 Fish, 15 Lenses, 212 Rime, 4 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

### 76

```text
/home/user/gamerquest/tools/petgamer/play "go Smelter; look; key Escape; go Fitter; press Fill (Ingots); look"
```

```text
Call 76 of 90, run 58 of 150, about 18.1 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Fitter | 22528 gold | Leave Esc | Waiting. It needs 1 Steel more to start a batch. | Each batch turns 2 Steel, 1 Ingots into 2 Fittings, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Steel 1 of 6 · you have 0 | Put in 2 | Fill | Take back | Ingots 3 of 3 · you have 8 | Put in 1 | Fill | Take back | Comes out | Fittings 0 ready | Take | Take what's ready and fill it up | It faces the Smelter, which has no use for Fittings, so what it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Steel) (greyed: Put in 1) (greyed: Fill) [3] Take back (Ingots) (greyed: Take) [4] Take what's ready and fill it up
```

### 77

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Sawmill; press Take what's ready and fill it up; key Escape; build Icehouse; build Icehouse; go Icehouse 2; press Take what's ready and fill it up; key Escape; go Icehouse 3; press Take what's ready and fill it up; key Escape; go Smelter"
```

```text
Call 77 of 90, run 58 of 150, about 18.1 hours played
You can't afford a Icehouse. It costs 26 Rime, 13 Bricks, 13 Planks.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 22528 gold | Character level 89 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Kiln (!), Fitter (?), Smelter (?), Herb Garden (!), 3 Crop Plot (!), Icehouse
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 12 Timber, 53 Heartwood, 8 Planks, 122 Thornberries, 442 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 10 Fittings, 16 Peat, 29 Bricks, 219 Stormglass, 171 Fish, 15 Lenses, 212 Rime, 4 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

### 78

```text
/home/user/gamerquest/tools/petgamer/play "go Smelter; look"
```

```text
Call 78 of 90, run 58 of 150, about 18.1 hours played
Smelter | 22528 gold | Leave Esc | Waiting. It needs 2 Ore, 1 Timber more to start a batch. | Each batch turns 3 Ore, 1 Timber into 2 Ingots, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Ore 1 of 9 · you have 0 | Put in 3 | Fill | Take back | Timber 0 of 3 · you have 12 | Put in 1 | Fill | Take back | Comes out | Ingots 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 3) (greyed: Fill) [2] Take back (Ore) [3] Put in 1 (Timber) [4] Fill (Timber) (greyed: Take back) (greyed: Take) [5] Take what's ready and fill it up
```

### 79

```text
/home/user/gamerquest/tools/petgamer/play "press Fill (Timber); key Escape; go Dungeons; press 4; idle; press Back to town; go Smelter; press Take what's ready and fill it up; key Escape; go Dungeons; press 8; idle"
```

```text
Call 79 of 90, run 78 of 150, about 19.3 hours played
The run is over: 60 kills in all.
Repeat sends you straight back in (run 2). The run is over: 66 kills in all.
Repeat sends you straight back in (run 3). The run is over: 68 kills in all.
Repeat sends you straight back in (run 4). The run is over: 57 kills in all.
Repeat sends you straight back in (run 5). The run is over: 64 kills in all.
Repeat sends you straight back in (run 6). The run is over: 62 kills in all.
Repeat sends you straight back in (run 7). The run is over: 56 kills in all.
Repeat sends you straight back in (run 8). The run is over: 63 kills in all.
Repeat sends you straight back in (run 9). The run is over: 67 kills in all.
Repeat sends you straight back in (run 10). The run is over: 63 kills in all.
The run is over: 345 kills in all.
Repeat sends you straight back in (run 2). The run is over: 332 kills in all.
Repeat sends you straight back in (run 3). The run is over: 343 kills in all.
Repeat sends you straight back in (run 4). The run is over: 322 kills in all.
Repeat sends you straight back in (run 5). The run is over: 323 kills in all.
Repeat sends you straight back in (run 6). The run is over: 319 kills in all.
Repeat sends you straight back in (run 7). The run is over: 302 kills in all.
Repeat sends you straight back in (run 8). The run is over: 333 kills in all.
Repeat sends you straight back in (run 9). The run is over: 325 kills in all.
Repeat sends you straight back in (run 10). The run is over: 305 kills in all.
Dungeon cleared | Reached floor 21 · 305 kills · 397 XP earned (kept) | Banked 196 gold, 20 Steel and brought home 13 items (see your cottage). | Lowest Health: 193 of 204 · 2 potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Bow of the Fox | Tome | Hand Axe of Vigor | Bow of Embers | Ring of the Fox | Hollow Buckler | Ring of the Fox | Gloves | Tome of Vigor | Chain Shirt | Jerkin | Ring of Precision | Maul of Precision | Back to town
BUTTONS: [1] Back to town
```

### 80

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; go Sawmill; press Take what's ready and fill it up; key Escape; go Fitter; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 80 of 90, run 78 of 150, about 19.3 hours played
Millbrook | Biscuit | 34957 gold | Character level 89 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Kiln (!), Fitter, Smelter (!), Herb Garden (!), 3 Crop Plot (!), Icehouse (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 128 Ore, 53 Heartwood, 17 Planks, 122 Thornberries, 442 Briar Mushrooms, 94 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 205 Steel, 10 Fittings, 16 Peat, 29 Bricks, 219 Stormglass, 171 Fish, 15 Lenses, 212 Rime, 4 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

### 81

```text
/home/user/gamerquest/tools/petgamer/play "go Smelter; press Take what's ready and fill it up; key Escape; build Fitter; go Fitter 2; press Take what's ready and fill it up; key Escape; go Icehouse; press Take what's ready and fill it up; key Escape; go Kiln; press Take what's ready and fill it up; key Escape"
```

### 82

```text
/home/user/gamerquest/tools/petgamer/play "say The bills cascade: the lift needs Fittings and Cold Stores, those need Steel, Ingots, Fish, Rime, so it is three dungeons and four buildings. I can follow it but it is homework.; go Dungeons; press 11; idle; press Back to town"
```

```text
Call 81 of 90, run 78 of 150, about 19.3 hours played
You can't afford a Fitter. It costs 26 Steel, 13 Planks, 6 Tools.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 34957 gold | Character level 89 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Kiln (!), Fitter, Smelter (?), Herb Garden (!), 3 Crop Plot (!), Icehouse (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 119 Ore, 53 Heartwood, 17 Planks, 122 Thornberries, 442 Briar Mushrooms, 94 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 14 Ingots, 2 Tools, 205 Steel, 10 Fittings, 16 Peat, 29 Bricks, 219 Stormglass, 171 Fish, 15 Lenses, 212 Rime, 4 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 82 of 90, run 79 of 150, about 19.4 hours played
Noted.
You see nothing left to do on this floor. (nothing)
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 23 | Health 204 / 204 | Mana 35 / 35 | Frostfang Pass · floor 36 / 36 | Menu O
No enemies in sight.
Log: The Frost Wolf dies. (+25 XP) / The Frost Wolf dies. (+25 XP) / You hit the Frost Wolf for 30. / The Frost Wolf dies. (+25 XP) / You pick up a Mana Potion.
Objectives: Objectives ▾ J | Helped the Snowbound Courier Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp [15] 5 Iron Strike 4 mp [16] H 9 [17] M 3 [18] T 1 [19] B Bag 22 [20] Spc Wait (greyed: Enter Use)
```

### 83

```text
/home/user/gamerquest/tools/petgamer/play "say Third time the floor-cleared stall, this time Frostfang floor 36, and it kills Repeat. That is the worst bug I hit today.; key t; look; press Back to town; go Dungeons; press 11; idle"
```

```text
Call 83 of 90, run 79 of 150, about 19.4 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Guard 23 | Health 204 / 204 | Mana 35 / 35 | Frostfang Pass · floor 36 / 36 | Menu O
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Kiln (!), Fitter, Smelter (?), Herb Garden (!), 3 Crop Plot (!), Icehouse (!)
Bottom of the screen: F Auto Mode On Careful Idle Repeat Off On Abilities Off On Choose… 1 Mend 4 mp 2 Bloodlust 6 mp 3 Guardian Spirit 7 mp 4 Catch Breath 0 mp 5 Iron Strike 4 mp H 7 M 3 T 0 B Bag 22 Spc Wait Enter Use
Supplies: 35 Scrap, 119 Ore, 53 Heartwood, 17 Planks, 122 Thornberries, 442 Briar Mushrooms, 94 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 14 Ingots, 2 Tools, 205 Steel, 10 Fittings, 16 Peat, 29 Bricks, 219 Stormglass, 171 Fish, 15 Lenses, 235 Rime, 4 Cold Stores
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bloodlust 6 mp [13] 3 Guardian Spirit 7 mp [14] 4 Catch Breath 0 mp [15] 5 Iron Strike 4 mp [16] H 7 [17] M 3 [18] T 0 [19] B Bag 22 [20] Spc Wait (greyed: Enter Use)
```

### 84

```text
/home/user/gamerquest/tools/petgamer/play "look"
```

### 85

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Fitter; press Take what's ready and fill it up; key Escape; go Icehouse; press Take what's ready and fill it up; key Escape; build Icehouse; go Icehouse 2; press Take what's ready and fill it up; key Escape; go Dungeons; press 11; idle"
```

```text
Call 84 of 90, run 79 of 150, about 19.4 hours played
Back in town | Reached floor 36 · 628 kills · 12069 XP earned (kept) | Banked 317 gold, 23 Rime and brought home 22 items (see your cottage). | Lowest Health: 119 of 204 · 2 potions used | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your farm made 6 Planks, 6 Fittings. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Snowbound Courier done. Hand it in at the job board. | Staff | Bow of Vigor | Old Greataxe | Tome of the Fox | Greataxe of the Fox | Sturdy Boots | Gloves | Amulet of the Scholar | Leather Cap | Staff of the Mind | Staff of the Fox | Gloves | Short Sword of Vigor | Hand Axe of Precision | Mace of Embers | Chain Shirt of Embers | Bitter Mace | Buckler | Amulet of the Fox | Tome of Vigor | Bow of Embers | Staff | Back to town
BUTTONS: [1] Back to town
```

```text
Call 85 of 90, run 89 of 150, about 20.3 hours played
You put up a Icehouse.
The run is over: 632 kills in all.
Repeat sends you straight back in (run 2). The run is over: 632 kills in all.
Repeat sends you straight back in (run 3). The run is over: 676 kills in all.
Repeat sends you straight back in (run 4). The run is over: 660 kills in all.
Repeat sends you straight back in (run 5). The run is over: 676 kills in all.
Repeat sends you straight back in (run 6). The run is over: 616 kills in all.
Repeat sends you straight back in (run 7). The run is over: 646 kills in all.
Repeat sends you straight back in (run 8). The run is over: 647 kills in all.
Repeat sends you straight back in (run 9). The run is over: 627 kills in all.
Repeat sends you straight back in (run 10). The run is over: 630 kills in all.
Dungeon cleared | Reached floor 36 · 630 kills · 22422 XP earned (kept) | Banked 998 gold, 22 Rime and brought home 36 items (see your cottage). | Lowest Health: 154 of 204 | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Opened the Forgotten Footlocker done. Hand it in at the job board. | Gilded Amulet | Grim Buckler | Amulet of Precision | Chain Shirt | Ashen Gloves | Sturdy Boots | Jerkin of Precision | Quiet Jerkin | Gloves of Vigor | Sharp Gloves | Short Sword of Vigor | Storm Jerkin | Jerkin of Precision | Mace of Vigor | Storm Buckler | Sturdy Jerkin | Bow of Embers | Boots | Staff of the Mind | Sturdy Boots | Amulet of Embers | Maul of Vigor | Gloves | Iron Amulet | Ring of Precision | Amulet of Embers | Bow of the Mind | Maul of Vigor | Maul of Vigor | ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 86

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; go Job board; press 2; key Escape; go Fitter; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 86 of 90, run 89 of 150, about 20.3 hours played
Millbrook | Biscuit | 55791 gold | Character level 91 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Kiln (!), Fitter, Smelter (?), Herb Garden (!), 3 Crop Plot (!), 2 Icehouse (!)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 119 Ore, 53 Heartwood, 4 Planks, 122 Thornberries, 442 Briar Mushrooms, 94 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 193 Steel, 22 Fittings, 16 Peat, 16 Bricks, 219 Stormglass, 153 Fish, 15 Lenses, 447 Rime, 10 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

### 87

```text
/home/user/gamerquest/tools/petgamer/play "go Icehouse; press Take what's ready and fill it up; key Escape; go Icehouse 2; press Take what's ready and fill it up; key Escape; go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 11; idle"
```

```text
Call 87 of 90, run 99 of 150, about 21.3 hours played
The run is over: 621 kills in all.
Repeat sends you straight back in (run 2). The run is over: 611 kills in all.
Repeat sends you straight back in (run 3). The run is over: 634 kills in all.
Repeat sends you straight back in (run 4). The run is over: 650 kills in all.
Repeat sends you straight back in (run 5). The run is over: 660 kills in all.
Repeat sends you straight back in (run 6). The run is over: 626 kills in all.
Repeat sends you straight back in (run 7). The run is over: 610 kills in all.
Repeat sends you straight back in (run 8). The run is over: 629 kills in all.
Repeat sends you straight back in (run 9). The run is over: 624 kills in all.
Repeat sends you straight back in (run 10). The run is over: 657 kills in all.
Dungeon cleared | Reached floor 36 · 657 kills · 17801 XP earned (kept) | Banked 323 gold, 25 Rime and brought home 22 items (see your cottage). | Lowest Health: 151 of 205 | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Snowbound Courier done. Hand it in at the job board. | Short Sword of Vigor | Hand Axe of Vigor | Leather Cap | Sharp Short Sword | Mace of Precision | Ring of Vigor | Greataxe of the Mind | Mace of Embers | Jerkin of the Mind | Bright Amulet | Ring of the Fox | Buckler | Boots of the Fox | Mace of Vigor | Ring of Fortune | Bright Hand Axe | Bright Short Sword | Tome of Embers | Chain Shirt of the Fox | Hand Axe of Precision | Ring of the Fox | Quiet Amulet | Back to town
BUTTONS: [1] Back to town
```

### 88

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; remember START OVER: Waymarkers and Travel journal first (Greyvein Ore), Menu O Repeat ON = one idle does 10 runs; Repeat OFF for single restock runs. Build: Priest+Warrior+Rogue, Mend, Bloodlust, Guardian Spirit, Catch Breath, Iron Strike, Health gear.; remember SPIRE to FROSTFANG: Stormglass idle Spire. Lenses: Glassblower needs Herbs from Crop Plot Wild Herbs (not Herb Garden). Sledge paid by 2x10 runs + loot Sell all. Frostfang idles clean first try at 77+. takedown gives full refund.; remember VAULT LIFT 450 Rime 45 Fittings 45 Cold Stores 70000g: start Fitter (Steel+Ingots, Bastion+Greyvein) and Icehouses (Rime+Fish) EARLY, they only make 3 batches per visit. 10x Frostfang = 240 Rime, 19k g.; remember BUG: idle sometimes stops on the last floor with nothing left to do and kills Repeat: press key t, then look, then Back to town. Hand in all at Job board often. Max 16 actions a call.; look"
```

```text
Call 88 of 90, run 99 of 150, about 21.3 hours played
Written in your notebook.
Written in your notebook.
Written in your notebook.
Written in your notebook.
Millbrook | Biscuit | 70478 gold | Character level 92 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!), Kiln (!), Fitter (!), Smelter (?), Herb Garden (!), 3 Crop Plot (!), 2 Icehouse (!)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 119 Ore, 53 Heartwood, 10 Planks, 122 Thornberries, 442 Briar Mushrooms, 94 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 8 Ingots, 2 Tools, 193 Steel, 22 Fittings, 16 Peat, 16 Bricks, 219 Stormglass, 135 Fish, 15 Lenses, 670 Rime, 22 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

### 89

```text
/home/user/gamerquest/tools/petgamer/play "go Fitter; press Take what's ready and fill it up; key Escape; go Icehouse; press Take what's ready and fill it up; key Escape; go Icehouse 2; press Take what's ready and fill it up; key Escape; say Ending with 670 Rime and 70k gold ready, only Fittings and Cold Stores short. The rich-but-stuck-on-crafting feeling is real.; look"
```

```text
Call 89 of 90, run 99 of 150, about 21.3 hours played
Noted.
Millbrook | Biscuit | 70478 gold | Character level 92 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!), Kiln (!), Fitter, Smelter (?), Herb Garden (!), 3 Crop Plot (!), 2 Icehouse
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 119 Ore, 53 Heartwood, 10 Planks, 122 Thornberries, 442 Briar Mushrooms, 94 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 5 Ingots, 2 Tools, 187 Steel, 28 Fittings, 16 Peat, 16 Bricks, 219 Stormglass, 117 Fish, 15 Lenses, 658 Rime, 34 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

### 90

```text
/home/user/gamerquest/tools/petgamer/play "remember SESSION 14 end: level 92, Frostfang cleared. Saved 70k gold, 670 Rime; Fittings 28/45, Cold Stores 34/45 at Fitter and 2 Icehouses. 2-3 more runs with take and fill, then buy Vault lift (Workshop, Adventuring) and try the Deepvault.; say Great session. Spire farm to Sledge to Frostfang on the first try felt fantastic. I would keep playing, but the lift bill is where I would take a break."
```

```text
Call 90 of 90, run 99 of 150, about 21.3 hours played
Written in your notebook.
Noted.
Millbrook | Biscuit | 70478 gold | Character level 92 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!), Kiln (!), Fitter, Smelter (?), Herb Garden (!), 3 Crop Plot (!), 2 Icehouse
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 119 Ore, 53 Heartwood, 10 Planks, 122 Thornberries, 442 Briar Mushrooms, 94 Cave Crabs, 162 Contraband, 127 Sewer Snails, 29 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 5 Ingots, 2 Tools, 187 Steel, 28 Fittings, 16 Peat, 16 Bricks, 219 Stormglass, 117 Fish, 15 Lenses, 658 Rime, 34 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Biscuit, session 14** (90/90 calls, 99/150 runs)

**Where I got:** level 92, Priest 83+, Warrior 83+, Rogue 81+. Built the Sledge and furs and cleared Frostfang Pass first try on idle. I didn't finish the game: the Deepvault and Hollow Gate remain.

**Build:** Mend, Bloodlust, Guardian Spirit, Catch Breath, Iron Strike, Health gear.

**Next:** Vault lift. I have the 70k gold and 658 Rime (need 450), but only 28/45 Fittings and 34/45 Cold Stores.

**Best**
- Repeat: one idle press does 10 runs.
- Saving for the Sledge, then walking into Frostfang.
- Full refunds on takedown; "Hand in all" paid 28 quests.

**Worst**
- Bug: idle sometimes stalls on a cleared last floor ("nothing left to do"), seen on Briarwood, Spire and Frostfang. It stops Repeat; a town portal (T) gets you out.
- The lift's crafting chain: several dungeons and restocking buildings that hold only 3 batches.
- Glassblower doesn't say Herbs come from Crop Plots; I built a Herb Garden by mistake.

Also, calls with more than about 16 actions seemed to drop the rest silently.

**Keep playing?** Yes, but the lift bill, right after the Sledge bill, is where I'd take a break.

My notebook has start-over tips for a fresh run.

```text
{"success":true,"message":"Report delivered to your caller."}
```
