# Biscuit playtest session 12

Started 2026-12-22 06:34 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only the `play` command it describes. Don't read or change any other files, and don't run anything else.

This is session 12, and your save is where you left it: level 62, Cinderdeep and the Underways cleared, 21,695 gold and 488 Cinderstone. You have up to 90 calls and 150 dungeon runs. One was already used to open your notebook, so start by reading your notes and looking around.

What's changed since last time, thanks to you:
- The field with no free spot was a real bug. Your Sawmill and Vegetable Patch were blocking the only way in. `move Sawmill` opens it up (moving is free), and then there's lots of room.
- `move <building>` and `takedown <building>` work now. Taking one down gives a full refund.
- The training hall tells you when a class's talent points come back to you.

What we'd love to see is how deep into the game you can get. The Siege ladders are your next road, then the Ashen Bastion, then whatever comes after it. Get there however you like: which dungeons to farm, what to build, which classes to try. If something takes a long time, say how it feels, and whether you'd stick with it or put the game down. If you haven't tried the Rogue, Bloodlust or Starfall yet, have a go if they look fun.

Use Repeat and `idle` for farming, so your calls last. Put several actions in each call.

Have fun with it! There's no wrong way to play, and falling in a dungeon is fine. Use `say` often, and be honest about what's good and what isn't.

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
- `go <name>`: in town or in a building, walk to a place, person, building or thing and use it. `key Escape` closes a panel or leaves a building.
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
/home/user/gamerquest/tools/petgamer/play "notes; look"
```

```text
Call 2 of 90, run 0 of 150, about 16.1 hours played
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
Millbrook | Biscuit | 21695 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 154 Ore, 87 Heartwood, 30 Planks, 84 Thornberries, 19 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 12 Vegetables, 488 Cinderstone, 365 Fire Salt
BUTTONS: [1] Build B [2] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/play "say Back again. Great that the field bug was real and move works now; first job is shifting the Sawmill.; move Sawmill; look; go Town Hall"
```

```text
Call 3 of 90, run 0 of 150, about 16.1 hours played
Noted.
You moved the Sawmill. It costs nothing.
Town Hall | 21695 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (1) | Townsfolk | Settlers (1) | Deputy | Ledger | More business turns up in 2 trips home. It waits here until you deal with it. | A wedding · waiting 1 trip | Garrick and Sabine are getting married. Widow Fenwick says she knew before they did. | Why now? Word is your purse is full. | A wedding gift from the mayor | Costs 408 gold. | Garrick +10, Sabine +10, Widow Fenwick +5 | Do it | Bake the cake | Costs 6 Bread, 2 Honey. | Garrick +12, Sabine +12, Hilde +5 | Do it | Send a card | Costs nothing. | Garrick -3, Sabine -3 | Do it | Brewing | Hilde's cat has a look about it.
BUTTONS: [1] Leave Esc [2] Business (1)* [3] Townsfolk [4] Settlers (1) [5] Deputy [6] Ledger [7] Do it (A wedding gift from the mayor) (greyed: Do it) [8] Do it (Send a card)
```

### 4

```text
/home/user/gamerquest/tools/petgamer/play "press 7; key Escape; go Sawmill; look; key Escape; go Vegetable Patch; look"
```

```text
Call 4 of 90, run 0 of 150, about 16.1 hours played
Millbrook | Biscuit | 21287 gold | Character level 62 | Build B | Menu O | Save slots
Vegetable Patch says: "You take out 6 Vegetables."
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall, Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 154 Ore, 87 Heartwood, 30 Planks, 84 Thornberries, 19 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt
BUTTONS: [1] Build B [2] Menu O
```

### 5

```text
/home/user/gamerquest/tools/petgamer/play "press Build B; more"
```

```text
Call 5 of 90, run 0 of 150, about 16.1 hours played
That was all of it.
Millbrook | Biscuit | 21287 gold | Character level 62 | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall, Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch
Bottom of the screen: 21287 gold Scrap 1 Ore 154 Heartwood 87 Contraband 65 Cinderstone 488 Vegetables 18 Planks 30 Briar Mushrooms 19 Cave Crabs 1 Thornberries 84 Sewer Snails 46 Fire Salt 365 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food Workshops 2 Moving and storage Run bonuses Helpers One of a kind 1 Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Sprinkler 4 Ingots, 2 Planks Herb Garden 8 Timber Well 15 Scrap Herbalist 30 Timber, 15 Ore Vegetable Patch 6 Timber · 1 up Chicken Coop 10 Timber, 4 Scrap Beehive 8 Timber, 4 Ore Crop Plot 3 Timber Scarecrow 4 Timber, 2 Scrap +3 more later
Supplies: 1 Scrap, 154 Ore, 87 Heartwood, 30 Planks, 84 Thornberries, 19 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food* [5] Workshops 2 [6] Moving and storage [7] Run bonuses [8] Helpers [9] One of a kind 1 (greyed: Sprinkler 4 Ingots, 2 Planks) (greyed: Herb Garden 8 Timber) (greyed: Well 15 Scrap) (greyed: Herbalist 30 Timber, 15 Ore) (greyed: Vegetable Patch 6 Timber · 1 u) (greyed: Chicken Coop 10 Timber, 4 Scra) (greyed: Beehive 8 Timber, 4 Ore) (greyed: Crop Plot 3 Timber) (greyed: Scarecrow 4 Timber, 2 Scrap)
```

### 6

```text
/home/user/gamerquest/tools/petgamer/play "press Workshops 2; more"
```

```text
Call 6 of 90, run 0 of 150, about 16.1 hours played
That was all of it.
Millbrook | Biscuit | 21287 gold | Character level 62 | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall, Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch
Bottom of the screen: 21287 gold Scrap 1 Ore 154 Heartwood 87 Contraband 65 Cinderstone 488 Vegetables 18 Planks 30 Briar Mushrooms 19 Cave Crabs 1 Thornberries 84 Sewer Snails 46 Fire Salt 365 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food Workshops 2 Moving and storage Run bonuses Helpers One of a kind 1 Workshops turn one supply into another as you clear floors: Wheat into Flour, Timber into Planks, Herbs into potions. Each puts what it makes into the building it faces, so a chain runs itself. A Thresher picks the plots around it. Bakery 8 Planks, 4 Ore Toolworks 10 Planks, 6 Ingots Preserver 6 Planks, 8 Timber Pie Oven 10 Planks, 4 Ingots, 4 Tools Thresher 6 Planks, 3 Ingots Mill 12 Timber, 6 Scrap Sawmill 19 Timber
Supplies: 1 Scrap, 154 Ore, 87 Heartwood, 30 Planks, 84 Thornberries, 19 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food [5] Workshops 2* [6] Moving and storage [7] Run bonuses [8] Helpers [9] One of a kind 1 [10] Bakery 8 Planks, 4 Ore (greyed: Toolworks 10 Planks, 6 Ingots) (greyed: Preserver 6 Planks, 8 Timber) (greyed: Pie Oven 10 Planks, 4 Ingots, ) (greyed: Thresher 6 Planks, 3 Ingots) (greyed: Mill 12 Timber, 6 Scrap) (greyed: Sawmill 19 Timber, 8 Ore · 1 u) (greyed: Mint 30 Ingots, 20 Planks, 250) (greyed: Smelter 20 Ore, 10 Scrap) [11] Apothecary 6 Planks, 6 Ore (greyed: Still 4 Ingots, 4 Planks)
```

### 7

```text
/home/user/gamerquest/tools/petgamer/play "press Done building; go Market; look; more"
```

```text
Call 7 of 90, run 0 of 150, about 16.1 hours played
That was all of it.
Millbrook | Biscuit | 21287 gold | Character level 62 | Menu O | Save slots
Message: The market. Walk into a shelf to buy one.
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge, Display stand, Peg, The smith, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 1 Scrap, 154 Ore, 87 Heartwood, 30 Planks, 84 Thornberries, 19 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt
BUTTONS: [1] Menu O
```

### 8

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons; look; more"
```

```text
Call 8 of 90, run 0 of 150, about 16.1 hours played
That was all of it.
Dungeons | 21287 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Quiet Boots (level 53), Quiet Gloves (level 49). | The Goblin Warren2 JOBS HERE | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 7× · drops Scrap (you have 1), and Goblin Peppers for the tavern | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 25× · drops Timber, and Briar Mushrooms for the tavern (you have 19) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 30× · drops Ore (you have 154), and Cave Crabs for the tavern (you have 1) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 28× · drops Heartwood (you have 87), and Thornberries for the ta ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren2 JOBS HERE) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine1 JOB HERE) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep)
```

### 9

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go The Old Ridge; look; more"
```

```text
Call 9 of 90, run 0 of 150, about 16.1 hours played
...vern (you have 84) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay 10% XP · 15 floors · cleared 3× · drops Contraband (you have 65), and Sewer Snails for the tavern (you have 46) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep | Set out | Levels 42-54, well under you, kills pay 52% XP · 21 floors · cleared 17× · drops Cinderstone (you have 488), and Fire Salt for the tavern (you have 365) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | LATER | The Ashen Bastion | Tobin needs to build the siege ladders | Levels 52-62 · 21 floors · drops Steel | Sallow Fen | Clear The Ashen Bastion first | Levels 59-72 · 28 floors · drops Peat | Galecrown Spire | Clear Sallow Fen first | Levels 70-80 · 28 floors · drops Stormglass | Frostfang Pass | Clear Galecrown Spire first | Levels 77-87 · 36 floors · drops Rime | The Deepvault | Clear Frostfang Pass first | Levels 85-95 · 40 floors · drops Relics | The Hollow Gate | Clear The Deepvault first | Levels 92-100 · 40 floors · drops Void Shards
The Old Ridge | 21287 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (5) | Ridge horn | Pick a map and a level, put your towers on its pads, and send the goblins up. Losing costs nothing: try another layout. Each dungeon you clear opens ten levels on a map, each a different kind of raid, and every tenth level ends with a boss that pays a good deal more. Each map costs supplies and gold to open, and a new map also needs every level of the one before it held. They pay the supplies you already get from the ridge; hold all ten and the last one pays the new supply too. Holding a level (★) and holding it with nothing through (★★) each pay a bonus the first time. | Sheep Lane room for 6 towers · The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | After Greyvein Mine 1 of 10 held | 1. Market day ★☆ 2. Stampede ☆☆ 3. Tinkers' cart 4. Fog on the lane 5. Crow-scarers 6. One gate short 7. Shearing week 8. Last sheep in 9. Brute and crow 10. The lane raid | After Thornwick Grove 0 of 10 held · hold all 10 and the ridge pays Timber | Hold level 10 to open these. | After The Underways 0 of 10 held · hold all 10 and the ridge pays Ore | Hold level 20 to open these. | After Cinderdeep 0 of 10 held | Hold level 30 to o ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] 1. Market day ★☆ (Sheep Lane) [6] 2. Stampede ☆☆ (Sheep Lane)
```

### 10

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Tobin; look; more"
```

```text
Call 10 of 90, run 0 of 150, about 16.1 hours played
...pen these. | The Stile: opens once all of Sheep Lane is held, then costs 40 Contraband, 20 Ore, 3,000 gold · room for 10 towers | Badger Hollow: opens after The Ashen Bastion and once all of The Stile is held, then costs 40 Steel, 30 Cinderstone, 8,000 gold · room for 15 towers | The Gap: opens after Galecrown Spire and once all of Badger Hollow is held, then costs 40 Stormglass, 30 Peat, 15,000 gold · room for 20 towers
Millbrook | Biscuit | 21287 gold | Character level 62 | Build B | Menu O | Save slots
Tobin says: "If it's made of wood, I can build it. If it's made of goblin, I'd rather not."
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall, Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch
Bottom of the screen: Next: equip the better gear in your cottage (2 pieces, at the gear stand). Then Siege ladders from Tobin opens the way to The Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 1 Scrap, 154 Ore, 87 Heartwood, 30 Planks, 84 Thornberries, 19 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt
BUTTONS: [1] Build B [2] Menu O
```

### 11

```text
/home/user/gamerquest/tools/petgamer/play "go Your cottage; items; go Gear stand; look; more"
```

```text
Call 11 of 90, run 0 of 150, about 16.1 hours played
ON YOU: [gloves] Storm Gloves (rare, level 41, gloves): +2% crit chance, +3% dodge, +12 Health, +18% gold found | [chest] Hedgehog Hauberk (unique, level 50, chest): +5 armor, Anything that hits you up close takes 7 damage, Mail with spikes riveted on every ring. Hugs are out of the question. | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +12 Health, +3 armor | [ring] Executioner's Signet (unique, level 44, ring): Your hits do 20% more damage to enemies under 30% Health, Crits do 15% more damage, A plain black seal. It's only ever pressed into one kind of wax. | [helmet] Bright Leather Cap (rare, level 56, helmet): +7 Health, +21% chance of magic or better gear, +4 armor, +4% dodge | [amulet] Quiet Amulet (rare, level 44, amulet): +12 Health, +3% crit chance | [offhand] Grim Buckler (rare, level 56, offhand): +4 armor, +4% dodge, +4% crit chance | [weapon] Ashen Mace (rare, level 53, weapon): 12–14 damage, +14 Health, +4% crit chance, +3 spell power | [ring2] Quiet Ring (rare, level 44, ring): +12 Health, +3 spell power, +3% dodge
IN YOUR STASH, highest level first: Quiet Boots (rare, level 53, boots): +6% dodge, +3 spell power {if equipped: -12 Health, -3 armor, +3 spell power, -4 % of a monster hit turned away} | Quiet Gloves (rare, level 49, gloves): +2% crit chance, +2 weapon damage, +20% gold found {if equipped: +2 damage, -12 Health} | Mace of Vigor (magic, level 46, weapon): 11–13 damage, +13 Health {if equipped: -1 damage, -1 Health, -3 spell power} | Bright Maul (rare, level 46, weapon): 15–19 damage, two-handed, +3 spell power, +3% dodge, +13 Health {if equipped: +4 damage, -1 Health, -4 armor, -6 % of a monster hit turned away} | Sturdy Boots (magic, level 46, boots): +2% dodge, +3 armor {if equipped: -12 Health} | Leather Cap of the Fox (magic, level 46, helmet): +6 Health, +3% dodge {if equipped: -1 Health, -4 armor, -6 % of a monster hit turned away} | Short Sword of Precision (magic, level 45, weapon): 8–13 damage, +3% crit chance {if equipped: -2.5 damage, -14 Health, -3 spell power} | Mace of Embers (magic, level 45, weapon): 11–13 damage, +3 spell power {if equipped: -1 damage, -14 Health} | Leather Cap (normal, level 44, helmet): +6 Health {if equipped: -1 Health, -4 armor, -6 % of a monster hit turned away} | Buckler (normal, level 43, offhand): +3 armor {if equipped: -1 armor, -1 % of a monster hit turned away} | Chain Shirt of Precision (magic, level 43, chest): +4 armor, +3% crit chance {if equipped: -1 armor, -1 % of a monster hit turned away} | Quiet Gloves (rare, level 42, gloves): +2% crit chance, +5 mana, +3% dodge {if equipped: -12 Health, +5 mana} | Tome of Vigor (magic, level 42, offhand): +10% spell damage, +2 spell power, +12 Health {if equipped: +12 Health, -4 armor, +2 spell power, -6 % of a monster hit turned away} | Chain Shirt of Embers (magic, level 42, chest): +4 armor, +3 spell power {if equipped: -1 armor, +3 spell power, -1 % of a monster hit turned away} (and 24 more, lower level)
That was all of it.
Your gear · 38 in your stash | 21287 gold | Leave Esc | Ashen Mace | WEAPON | Grim Buckler | OFFHAND | Bright Leather Cap | HELMET | Hedgehog Hauberk | CHEST | Storm Gloves | GLOVES | Bright Boots | BOOTS | Executioner's Signet | LEFT RING | Quiet Amulet | AMULET | Quiet Ring | RIGHT RING | Biscuit | Biscuit, at character level 62 | Health | 135 | Mana | 17 | Weapon damage | 14–16 | Armor | 18 (40% off hits from level 62 foes) | Crit | 20.5% | Dodge | 20.9% | Spell power | +8 | Spell damage | +20% | Against Burning enemies | +10% damage | Gold found | +28.2% | XP earned | +0.5% | Magic find | +21.2% | Adventurer 62 | 2,395 of 16,746 XP | Priest 57 | 2,773 of 5,199 XP | Warrior 59 | 3,720 of 6,291 XP | Mage 34 | 82 of 580 XP | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | ▲ is better than what you've got on. | 53 | ▲ | 49 | ▲ | 46 | 46 | 44 | 44 | 45 | 43 | 42 | 41 | 42 | 40 | 41 | 39 | 38 | 38 | 39 | 37 | 37 | 35 | 34 | 34 | 46 | 46 | 43 | 45 | 43 | 44 | 42 | 41 | 42 | 39 | 38 | 40 | 38 | 37 | 37 | 35
BUTTONS: [1] Leave Esc [2] Ashen Mace WEAPON [3] Grim Buckler OFFHAND [4] Bright Leather Cap HELMET [5] Hedgehog Hauberk CHEST [6] Storm Gloves GLOVES [7] Bright Boots BOOTS [8] Executioner's Signet LEFT RING [9] Quiet Amulet AMULET [10] Quiet Ring RIGHT RING [11] All* [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] 53 ▲ [19] 49 ▲ [20] 46 [21] 46 [22] 44 [23] 44 [24] 45 [25] 43 [26] 42 [27] 41 [28] 42 [29] 40 [30] 41 [31] 39 [32] 38 [33] 38 [34] 39 [35] 37 [36] 37 [37] 35 [38] 34 [39] 34 [40] 46 [41] 46 [42] 43 [43] 45 [44] 43 [45] 44 [46] 42 [47] 41 [48] 42 [49] 39 [50] 38 [51] 40 [52] 38 [53] 37 [54] 37 [55] 35
```

### 12

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key Escape; say The gear tip says there is better gear, but Quiet Boots cost me 12 Health and 3 armor. For an idle warrior that is not better.; go Workshop; look; more"
```

```text
Call 12 of 90, run 0 of 150, about 16.1 hours played
Noted.
That was all of it.
Workshop | 21287 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring | Around town 1 | Your cottage 2 | Built 18 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Guild Hall | Brings the town classes. You pay their teachers instead of doing a quest. | Teachers who never go underground set up here, for classes you won't find in any dungeon. | While it stands: +5% chance of magic or better gear. | 75 Heartwood, 50 Ore, 25 Scrap, 15 Planks (you have 87 Heartwood, 154 Ore, 1 Scrap, 30 Planks) | Build it | Chapterhouse | Brings Brother Aldric, who teaches the Paladin. The quest is in The Ashen Bastion. | A hall for an old order. Brother Aldric comes looking for someone to carry its banner into the Ashen Bastion. | While it stands: +2 armor. | 65 Cinderstone, 10 Tools (you have 488 Cinderstone, 0 Tools) | Tools comes from the Toolworks. | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capst ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2* [3] Adventuring [4] Around town 1 [5] Your cottage 2 [6] Built 18 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Chapel) [8] Build it (Old oak) (greyed: Build it) (greyed: Build it)
```

### 13

```text
/home/user/gamerquest/tools/petgamer/play "press Adventuring; more; press Around town 1; more; press Built 18; more"
```

```text
Call 13 of 90, run 0 of 150, about 16.1 hours played
...one. | Library | A library for the Wandering Scholar, so his notebooks stop going missing. | While it stands: +5 mana. | 40 Timber (you have 0 Timber) | Timber comes from The Briarwood. | Build it | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to drill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 1 Scrap, 0 Timber) | Timber comes from The Briarwood. | Build it | Chapel | A small chapel for the Pilgrim. | While it stands: Healing is 5% stronger. | 40 Ore (you have 154 Ore) | Build it | Old oak to level 2 | Builds the Old oak up. Its bonus doubles. | Adds: +2% dodge. | 80 Heartwood, 15 Planks, 1500 gold (you have 87 Heartwood, 30 Planks, 21287 gold) | Build it | Card den to level 2 | Builds the Card den up. Its bonus doubles. | Adds: +10% gold found. | 80 Contraband, 8 Tools, 1500 gold (you have 65 Contraband, 0 Tools, 21287 gold) | Tools comes from the Toolworks. | Build it | Forge to level 2 | Builds the Forge up. Its bonus doubles. | Adds: Your hits do 10% more damage to Burning enemies. | 80 Cinderstone, 10 Tools, 1500 gold (you have 488 Cinderstone, 0 Tools, 21287 gold) | Tools comes from the Toolworks. | Build it | Tobin has 3 more ideas here for later, starting with supplies from The Ashen Bastion. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
That was all of it.
That was all of it.
Workshop | 21287 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring | Around town 1 | Your cottage 2 | Built 18 | In town | ✓ Forge level 1 of 3 Get the cold forge behind the market going again, and the smith comes back to work it. Pick a slot, pay him, and he makes you a piece of gear for it: good, bad or very good. A lit forge might draw someone else to town, too. Someone who likes the heat. | ✓ Old oak level 1 of 3 Bring the old oak back to life. The Grove Warden comes to town to see it. Talk to her there about a job in Thornwick Grove, and a new class. | ✓ Card den level 1 of 3 A back room where nobody asks questions. Wren turns up, with a job in the Underways. | Adventuring | ✓ Trail map Auto: hold F or the Auto button and you explore and fight by yourself until you let go. | ✓ Travel journal Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | ✓ Practice dummy Auto uses the abilities on your bar. Reorder them or switch any off in the Menu. | ✓ Potion belt Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | ✓ Tactics board Give each Auto  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring [4] Around town 1 [5] Your cottage 2 [6] Built 18*
```

### 14

```text
/home/user/gamerquest/tools/petgamer/play "press Around town 1; press Build it; press In town 2; press Old oak; key Escape; say Chapel for 40 Ore is cheap and I have Ore to spare. Now I need Scrap for a Smelter, so back to the Warren of all places.; go Dungeons; press 2; idle; look"
```

```text
Call 14 of 90, run 1 of 150, about 16.2 hours played
Noted.
The run is over: 20 kills in all.
Dungeon cleared | Reached floor 3 · 20 kills · 20 XP earned (kept) | Banked 69 gold, 12 Scrap, 7 Goblin Peppers and brought home 7 items (see your cottage). | Never got hit · 2 potions used | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Lost Trapper done. Hand it in at the job board. | Goblin Bounty done. Hand it in at the job board. | Back to the Warren done. Hand it in at the job board. | Gloves | Sharp Hand Axe | Chain Shirt | Bow of the Fox | Old Hand Axe | Chief's Cleaver | Mace of Precision | Back to town
BUTTONS: [1] Back to town
```

### 15

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Dungeons; press 2; idle; press Back to town; go Dungeons; press 2; idle; press Back to town; go Dungeons; press 2; idle; press Back to town; look"
```

```text
Call 15 of 90, run 4 of 150, about 16.3 hours played
The run is over: 20 kills in all.
The run is over: 20 kills in all.
The run is over: 20 kills in all.
Millbrook | Biscuit | 18849 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 129 Ore, 7 Heartwood, 15 Planks, 84 Thornberries, 19 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers
BUTTONS: [1] Build B [2] Menu O
```

### 16

```text
/home/user/gamerquest/tools/petgamer/play "say Warren gave 12 Scrap per 20-second clear. Quick and painless. Now the Smelter.; go Job board; look; more; key Escape; build Smelter next to Sawmill; look"
```

```text
Call 16 of 90, run 4 of 150, about 16.3 hours played
Noted.
That was all of it.
You put up a Smelter.
Millbrook | Biscuit | 18849 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!), Smelter (?)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 109 Ore, 7 Heartwood, 15 Planks, 84 Thornberries, 19 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers
BUTTONS: [1] Build B [2] Menu O
```

### 17

```text
/home/user/gamerquest/tools/petgamer/play "go Smelter; look"
```

### 18

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Job board"
```

```text
Call 17 of 90, run 4 of 150, about 16.3 hours played
Smelter | 18849 gold | Leave Esc | Waiting. It needs 3 Ore, 1 Timber to start a batch. | Each batch turns 3 Ore, 1 Timber into 2 Ingots, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Ore 0 of 9 · you have 109 | Put in 3 | Fill | Take back | Timber 0 of 3 · you have 0 | Put in 1 | Fill | Take back | Comes out | Ingots 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 3 (Ore) [3] Fill (Ore) (greyed: Take back) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

```text
Call 18 of 90, run 4 of 150, about 16.3 hours played
Job board | 18849 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (7) | ✓ Put down Slick Wendel | Reward: 1494 XP, 171 gold | Hand in | ✓ Helped the Lost Trapper | Reward: 45 XP, 10 gold | Hand in | ✓ Goblin Bounty | Reward: 50 XP, 12 gold | Hand in | ✓ Back to the Warren | Reward: 100 XP, 20 gold | Hand in | ✓ Brought home the Sealed Letter | Reward: 45 XP, 10 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 45 XP, 10 gold | Hand in | ✓ Brought home the Scattered Coin Purse | Reward: 45 XP, 10 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, Cinderdeep, The Vigil, Thornwick Grove, Iron Will, The Scholar's Test, Wren's Dare | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Bats in the Belfry | Bats are nesting in the tunnels and getting into the flour. Nobody's happy about it. Kill 7 Bats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the gobli ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (7) [3] Hand in (✓ Put down Slick Wendel) [4] Hand in (✓ Helped the Lost Trapper) [5] Hand in (✓ Goblin Bounty) [6] Hand in (✓ Back to the Warren) [7] Hand in (✓ Brought home the Sealed Letter) [8] Hand in (✓ Helped the Fretful Herbalist) [9] Hand in (✓ Brought home the Scattered Coin Purse) [10] Goblin Warren!* [11] Briarwood! [12] Greyvein Mine! [13] Thornwick Grove! [14] Underways! [15] Cinderdeep! [16] Take it (Bats in the Belfry) [17] Take it (Back to the Warren)
```

### 19

```text
/home/user/gamerquest/tools/petgamer/play "press Hand in all; key Escape; go Workshop; press In town 2; look; more"
```

```text
Call 19 of 90, run 4 of 150, about 16.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Workshop | 19092 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town | Your cottage | Built 19 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Guild Hall | Brings the town classes. You pay their teachers instead of doing a quest. | Teachers who never go underground set up here, for classes you won't find in any dungeon. | While it stands: +5% chance of magic or better gear. | 75 Heartwood, 50 Ore, 25 Scrap, 15 Planks (you have 7 Heartwood, 109 Ore, 35 Scrap, 15 Planks) | Build it | Chapterhouse | Brings Brother Aldric, who teaches the Paladin. The quest is in The Ashen Bastion. | A hall for an old order. Brother Aldric comes looking for someone to carry its banner into the Ashen Bastion. | While it stands: +2 armor. | 65 Cinderstone, 10 Tools (you have 488 Cinderstone, 0 Tools) | Tools comes from the Toolworks. | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capstone. ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1* [3] Adventuring [4] Around town [5] Your cottage [6] Built 19 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Chapel) (greyed: Build it) (greyed: Build it)
```

### 20

```text
/home/user/gamerquest/tools/petgamer/play "more; key Escape; go Job board; press 2; key Escape; go Briarwood; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; look"
```

```text
Call 20 of 90, run 4 of 150, about 16.3 hours played
... | Library | A library for the Wandering Scholar, so his notebooks stop going missing. | While it stands: +5 mana. | 40 Timber (you have 0 Timber) | Timber comes from The Briarwood. | Build it | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to drill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 35 Scrap, 0 Timber) | Timber comes from The Briarwood. | Build it | Chapel | A small chapel for the Pilgrim. | While it stands: Healing is 5% stronger. | 40 Ore (you have 109 Ore) | Build it | Card den to level 2 | Builds the Card den up. Its bonus doubles. | Adds: +10% gold found. | 80 Contraband, 8 Tools, 1500 gold (you have 65 Contraband, 0 Tools, 19092 gold) | Tools comes from the Toolworks. | Build it | Forge to level 2 | Builds the Forge up. Its bonus doubles. | Adds: Your hits do 10% more damage to Burning enemies. | 80 Cinderstone, 10 Tools, 1500 gold (you have 488 Cinderstone, 0 Tools, 19092 gold) | Tools comes from the Toolworks. | Build it | Tobin has 4 more ideas here for later, starting with supplies from The Ashen Bastion. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 19092 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!), Smelter (?)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 109 Ore, 7 Heartwood, 15 Planks, 84 Thornberries, 19 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers
BUTTONS: [1] Build B [2] Menu O
```

### 21

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Smelter; press Fill; press Fill; press 4; look"
```

```text
Call 21 of 90, run 7 of 150, about 16.5 hours played
The run is over: 52 kills in all.
The run is over: 56 kills in all.
The run is over: 70 kills in all.
Smelter | 19553 gold | Leave Esc | Working. Makes 2 Ingots in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 3 Ore, 1 Timber into 2 Ingots, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Ore 9 of 9 · you have 100 | Put in 3 | Fill | Take back | Timber 3 of 3 · you have 49 | Put in 1 | Fill | Take back | Comes out | Ingots 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 3) (greyed: Fill) [2] Take back (Ore) (greyed: Put in 1) (greyed: Fill) [3] Take back (Timber) (greyed: Take) [4] Take what's ready and fill it up
```

### 22

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; say Smelter panel is clear: inputs, ratio, floors per batch. Good.; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Smelter; press 4; look"
```

```text
Call 22 of 90, run 11 of 150, about 16.7 hours played
Noted.
The run is over: 57 kills in all.
The run is over: 52 kills in all.
The run is over: 57 kills in all.
Health 135 / 135 | Mana 17 / 17 | The Briarwood · floor 1 / 4 | Menu O
Enemies in sight: thug, thug
Log: You enter The Briarwood. / You know where the stairs are.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bandage 3 mp [13] 3 Magic Missile 3 mp [14] 4 Catch Breath 0 mp [15] 5 Iron Strike 4 mp [16] H 3 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 23

```text
/home/user/gamerquest/tools/petgamer/play "idle; press Back to town; go Smelter; press 4; look"
```

```text
Call 23 of 90, run 11 of 150, about 16.7 hours played
The run is over: 53 kills in all.
Smelter | 20122 gold | Leave Esc | Waiting. It needs 3 Ore more to start a batch. | Each batch turns 3 Ore, 1 Timber into 2 Ingots, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Ore 0 of 9 · you have 100 | Put in 3 | Fill | Take back | Timber 1 of 3 · you have 98 | Put in 1 | Fill | Take back | Comes out | Ingots 6 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 3 (Ore) [3] Fill (Ore) (greyed: Take back) [4] Put in 1 (Timber) [5] Fill (Timber) [6] Take back (Timber) [7] Take (Ingots) [8] Take what's ready and fill it up
```

### 24

```text
/home/user/gamerquest/tools/petgamer/play "press 8; key Escape; build Toolworks next to Smelter; go Toolworks; look"
```

```text
Call 24 of 90, run 11 of 150, about 16.7 hours played
You put up a Toolworks.
Toolworks | 20122 gold | Leave Esc | Waiting. It needs 2 Planks, 1 Ingots to start a batch. | Each batch turns 2 Planks, 1 Ingots into 2 Tools, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Planks 0 of 6 · you have 5 | Put in 2 | Fill | Take back | Ingots 0 of 3 · you have 0 | Put in 1 | Fill | Take back | Comes out | Tools 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Planks) [3] Fill (Planks) (greyed: Take back) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 25

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Sawmill; look"
```

```text
Call 25 of 90, run 11 of 150, about 16.7 hours played
Sawmill | 20122 gold | Leave Esc | Waiting. It needs 3 Timber more to start a batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 1 of 12 · you have 96 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Smelter it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 4 (Timber) [3] Fill (Timber) [4] Take back (Timber) (greyed: Take) [5] Take what's ready and fill it up
```

### 26

```text
/home/user/gamerquest/tools/petgamer/play "press 3; key Escape; move Sawmill next to Toolworks; go Sawmill; look"
```

```text
Call 26 of 90, run 11 of 150, about 16.7 hours played
You moved the Sawmill. It costs nothing.
Sawmill | 20122 gold | Leave Esc | Working. Makes 3 Planks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 12 of 12 · you have 85 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Smelter it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) (greyed: Take) [3] Take what's ready and fill it up
```

### 27

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; say Which way a workshop faces is a mystery to me. Sawmill says it feeds the Smelter, which has no use for Planks.; go Smelter; look; key Escape; go Toolworks; look; key Escape; press Build B; look"
```

```text
Call 27 of 90, run 11 of 150, about 16.7 hours played
Noted.
Millbrook | Biscuit | 20122 gold | Character level 62 | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Smelter, Toolworks (?)
Bottom of the screen: 20122 gold Scrap 35 Timber 85 Ore 91 Heartwood 7 Contraband 65 Cinderstone 488 Vegetables 18 Planks 5 Goblin Peppers 32 Briar Mushrooms 83 Cave Crabs 1 Thornberries 84 Sewer Snails 46 Fire Salt 365 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 8 Workshops 3 Moving and storage 5 Run bonuses 6 Helpers 1 One of a kind 3 Workshops turn one supply into another as you clear floors: Wheat into Flour, Timber into Planks, Herbs into potions. Each puts what it makes into the building it faces, so a chain runs itself. A Thresher picks the plots around it. Bakery 8 Planks, 4 Ore Toolworks 13 Planks, 8 Ingots · 1 up Preserver 6 Planks, 8 Timber Pie Oven 10 Planks, 4 Ingots, 4 Tools Thresher 6 Planks, 3 Ingots 
Supplies: 35 Scrap, 85 Timber, 91 Ore, 7 Heartwood, 5 Planks, 84 Thornberries, 83 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 8 [5] Workshops 3* [6] Moving and storage 5 [7] Run bonuses 6 [8] Helpers 1 [9] One of a kind 3 (greyed: Bakery 8 Planks, 4 Ore) (greyed: Toolworks 13 Planks, 8 Ingots ) (greyed: Preserver 6 Planks, 8 Timber) (greyed: Pie Oven 10 Planks, 4 Ingots, ) (greyed: Thresher 6 Planks, 3 Ingots) [10] Mill 12 Timber, 6 Scrap [11] Sawmill 19 Timber, 8 Ore · 1 up (greyed: Mint 30 Ingots, 20 Planks, 250) [12] Smelter 25 Ore, 13 Scrap · 1 up (greyed: Apothecary 6 Planks, 6 Ore) (greyed: Still 4 Ingots, 4 Planks)
```

### 28

```text
/home/user/gamerquest/tools/petgamer/play "press Done building; go Smelter; press Fill; press Fill; key Escape; go Toolworks; press Fill; key Escape; go Dungeons; press 5; idle; press Back to town; look"
```

```text
Call 28 of 90, run 12 of 150, about 16.8 hours played
The run is over: 155 kills in all.
Millbrook | Biscuit | 20342 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Smelter (!), Toolworks (?)
Bottom of the screen: Next: equip the better gear in your cottage (2 pieces, at the gear stand). Then Siege ladders from Tobin opens the way to The Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 85 Timber, 91 Ore, 13 Heartwood, 93 Thornberries, 83 Briar Mushrooms, 1 Cave Crabs, 65 Contraband, 46 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers
BUTTONS: [1] Build B [2] Menu O
```

### 29

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill; press Take what's ready and fill it up; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; go Toolworks; press Take what's ready and fill it up; look"
```

```text
Call 29 of 90, run 12 of 150, about 16.8 hours played
Toolworks | 20342 gold | Leave Esc | Working. Makes 2 Tools in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Planks, 1 Ingots into 2 Tools, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Planks 6 of 6 · you have 8 | Put in 2 | Fill | Take back | Ingots 3 of 3 · you have 3 | Put in 1 | Fill | Take back | Comes out | Tools 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Planks) (greyed: Put in 1) (greyed: Fill) [3] Take back (Ingots) (greyed: Take) [4] Take what's ready and fill it up
```

### 30

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; say The loop works: load three buildings, run Underways for 15 floors, collect. But it is a lot of walking between three panels for one chore. A Collect all button would be lovely.; go Dungeons; press 6; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; go Toolworks; press Take what's ready and fill it up; look"
```

```text
Call 30 of 90, run 13 of 150, about 17.0 hours played
Noted.
The run is over: 206 kills in all.
Toolworks | 20987 gold | Leave Esc | Working. Makes 2 Tools in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Planks, 1 Ingots into 2 Tools, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Planks 6 of 6 · you have 11 | Put in 2 | Fill | Take back | Ingots 3 of 3 · you have 6 | Put in 1 | Fill | Take back | Comes out | Tools 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Planks) (greyed: Put in 1) (greyed: Fill) [3] Take back (Ingots) (greyed: Take) [4] Take what's ready and fill it up
```

### 31

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; look"
```

```text
Call 31 of 90, run 13 of 150, about 17.0 hours played
Millbrook | Biscuit | 20987 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Smelter, Toolworks
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 55 Timber, 73 Ore, 13 Heartwood, 11 Planks, 93 Thornberries, 83 Briar Mushrooms, 1 Cave Crabs, 87 Contraband, 62 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Ingots, 6 Tools
BUTTONS: [1] Build B [2] Menu O
```

### 32

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 6; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; go Toolworks; press Take what's ready and fill it up; key Escape; build Toolworks next to Toolworks; go Dungeons; press 6; idle; press Back to town; look"
```

```text
Call 32 of 90, run 15 of 150, about 17.2 hours played
The run is over: 224 kills in all.
You put up a Toolworks.
Health 135 / 135 | Mana 17 / 17 | The Underways · floor 1 / 15 | Menu O
No enemies in sight.
Log: You enter The Underways. / You know where the stairs are.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bandage 3 mp [13] 3 Magic Missile 3 mp [14] 4 Catch Breath 0 mp [15] 5 Iron Strike 4 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 33

```text
/home/user/gamerquest/tools/petgamer/play "idle; look"
```

```text
Call 33 of 90, run 15 of 150, about 17.5 hours played
The run is over: 205 kills in all.
Dungeon cleared | Reached floor 15 · 205 kills · 313 XP earned (kept) | Banked 432 gold, 13 Contraband, 9 Sewer Snails and brought home 18 items (see your cottage). | Lowest Health: 130 of 135 · 2 potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your farm made 9 Planks, 6 Tools, 2 Vegetables, 6 Ingots. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Robbed Merchant done. Hand it in at the job board. | Short Sword of the Mind | Bow of the Mind | Bitter Jerkin | Cobbler's Last Hope | Greataxe of Vigor | Staff | Maul of Precision | Quiet Tome | Hand Axe of the Mind | Ring of Precision | Hand Axe of Embers | Greataxe of Precision | Gloves of Precision | Greataxe of Precision | Amulet of the Mind | Sharp Hand Axe | Maul of Vigor | Leather Cap of Precision | Back to town
BUTTONS: [1] Back to town
```

### 34

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; go Toolworks; press Take what's ready and fill it up; key Escape; go Toolworks 2; press Take what's ready and fill it up; look"
```

```text
Call 34 of 90, run 15 of 150, about 17.5 hours played
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 21960 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Smelter, Toolworks, Toolworks (?)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 25 Timber, 55 Ore, 13 Heartwood, 4 Planks, 93 Thornberries, 83 Briar Mushrooms, 1 Cave Crabs, 113 Contraband, 83 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 4 Ingots, 18 Tools
BUTTONS: [1] Build B [2] Menu O
```

### 35

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill; press Take what's ready and fill it up; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; go Toolworks; press Take what's ready and fill it up; key Escape; go Toolworks (?); press Take what's ready and fill it up; look"
```

```text
Call 35 of 90, run 15 of 150, about 17.5 hours played
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 21960 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Smelter, Toolworks, Toolworks (?)
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 25 Timber, 55 Ore, 13 Heartwood, 4 Planks, 93 Thornberries, 83 Briar Mushrooms, 1 Cave Crabs, 113 Contraband, 83 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 4 Ingots, 18 Tools
BUTTONS: [1] Build B [2] Menu O
```

### 36

```text
/home/user/gamerquest/tools/petgamer/play "say I built a second Toolworks and cannot walk to it by name: there are two, and go Toolworks only ever takes me to one. Numbering them would help. Taking one down, refund is nice.; takedown Toolworks; go Toolworks; press Take what's ready and fill it up; look"
```

```text
Call 36 of 90, run 15 of 150, about 17.5 hours played
Noted.
You took the Toolworks down and got back 13 Planks, 8 Ingots.
Toolworks | 21960 gold | Leave Esc | Working. Makes 2 Tools in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Planks, 1 Ingots into 2 Tools, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Planks 6 of 6 · you have 17 | Put in 2 | Fill | Take back | Ingots 3 of 3 · you have 12 | Put in 1 | Fill | Take back | Comes out | Tools 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Planks) (greyed: Put in 1) (greyed: Fill) [3] Take back (Ingots) (greyed: Take) [4] Take what's ready and fill it up
```

### 37

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons; press 6; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; go Toolworks; press Take what's ready and fill it up; look"
```

```text
Call 37 of 90, run 16 of 150, about 17.7 hours played
The run is over: 225 kills in all.
Toolworks | 22497 gold | Leave Esc | Working. Makes 2 Tools in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Planks, 1 Ingots into 2 Tools, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Planks 6 of 6 · you have 20 | Put in 2 | Fill | Take back | Ingots 3 of 3 · you have 15 | Put in 1 | Fill | Take back | Comes out | Tools 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Planks) (greyed: Put in 1) (greyed: Fill) [3] Take back (Ingots) (greyed: Take) [4] Take what's ready and fill it up
```

### 38

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons; press 6; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; go Toolworks; press Take what's ready and fill it up; key Escape; go Dungeons; press 6; idle; press Back to town; go Toolworks; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 38 of 90, run 18 of 150, about 17.9 hours played
The run is over: 209 kills in all.
Health 135 / 135 | Mana 17 / 17 | The Underways · floor 1 / 15 | Menu O
No enemies in sight.
Log: You enter The Underways. / You know where the stairs are.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Bandage 3 mp [13] 3 Magic Missile 3 mp [14] 4 Catch Breath 0 mp [15] 5 Iron Strike 4 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 39

```text
/home/user/gamerquest/tools/petgamer/play "idle; press Back to town; go Toolworks; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 39 of 90, run 18 of 150, about 18.1 hours played
The run is over: 202 kills in all.
Millbrook | Biscuit | 23582 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Smelter (?), Toolworks
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 37 Ore, 13 Heartwood, 17 Planks, 93 Thornberries, 83 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 15 Ingots, 36 Tools
BUTTONS: [1] Build B [2] Menu O
```

### 40

```text
/home/user/gamerquest/tools/petgamer/play "say 36 Tools in about six Underways clears, no deaths, never below 130 of 135 Health. The farm is nice to watch but the dungeon itself asks nothing of me any more.; go Workshop; look; more"
```

```text
Call 40 of 90, run 18 of 150, about 18.1 hours played
Noted.
That was all of it.
Workshop | 23582 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 3 | Adventuring | Around town 1 | Your cottage 1 | Built 19 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Guild Hall | Brings the town classes. You pay their teachers instead of doing a quest. | Teachers who never go underground set up here, for classes you won't find in any dungeon. | While it stands: +5% chance of magic or better gear. | 75 Heartwood, 50 Ore, 25 Scrap, 15 Planks (you have 13 Heartwood, 37 Ore, 35 Scrap, 17 Planks) | Build it | Chapterhouse | Brings Brother Aldric, who teaches the Paladin. The quest is in The Ashen Bastion. | A hall for an old order. Brother Aldric comes looking for someone to carry its banner into the Ashen Bastion. | While it stands: +2 armor. | 65 Cinderstone, 10 Tools (you have 488 Cinderstone, 36 Tools) | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capstone. | Library | A library for th ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 3* [3] Adventuring [4] Around town 1 [5] Your cottage 1 [6] Built 19 (greyed: Build it) [7] Build it (Chapterhouse) (greyed: Build it) (greyed: Build it) (greyed: Build it) [8] Build it (Card den) [9] Build it (Forge)
```

### 41

```text
/home/user/gamerquest/tools/petgamer/play "press Around town; more"
```

```text
Call 41 of 90, run 18 of 150, about 18.1 hours played
...e Wandering Scholar, so his notebooks stop going missing. | While it stands: +5 mana. | 40 Timber (you have 0 Timber) | Timber comes from The Briarwood. | Build it | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to drill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 35 Scrap, 0 Timber) | Timber comes from The Briarwood. | Build it | Chapel | A small chapel for the Pilgrim. | While it stands: Healing is 5% stronger. | 40 Ore (you have 37 Ore) | Build it | Card den to level 2 | Builds the Card den up. Its bonus doubles. | Adds: +10% gold found. | 80 Contraband, 8 Tools, 1500 gold (you have 162 Contraband, 36 Tools, 23582 gold) | Build it | Forge to level 2 | Builds the Forge up. Its bonus doubles. | Adds: Your hits do 10% more damage to Burning enemies. | 80 Cinderstone, 10 Tools, 1500 gold (you have 488 Cinderstone, 36 Tools, 23582 gold) | Build it | Tobin has 4 more ideas here for later, starting with supplies from The Ashen Bastion. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
Workshop | 23582 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 3 | Adventuring | Around town 1 | Your cottage 1 | Built 19 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 0 Timber, 23582 gold) | Timber comes from The Briarwood. | Build it | Siege ladders | The Bastion's gate has been shut for a century. These get you over the wall. | 300 Cinderstone, 36 Tools, 90 Planks, 16000 gold (you have 488 Cinderstone, 36 Tools, 17 Planks, 23582 gold) | Build it | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | 30 Cinderstone, 8 Tools, 4000 gold (you have 488 Cinderstone, 36 Tools, 23582 gold) | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 37 Ore, 488 Cinderstone, 36 Tools, 23582 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 3 [3] Adventuring [4] Around town 1* [5] Your cottage 1 [6] Built 19 (greyed: Build it) (greyed: Build it) [7] Build it (Clear the hedgerow) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 42

```text
/home/user/gamerquest/tools/petgamer/play "say Ladders want 90 Planks and 16,000 gold. I have 17 Planks. A 12-Timber Sawmill that only does 9 Planks a load is going to be the slow part.; key Escape; takedown Toolworks; takedown Smelter; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; look"
```

```text
Call 42 of 90, run 21 of 150, about 18.3 hours played
Noted.
You took the Toolworks down and got back 10 Planks, 6 Ingots.
You took the Smelter down and got back 20 Ore, 10 Scrap.
The run is over: 61 kills in all.
The run is over: 53 kills in all.
The run is over: 53 kills in all.
Millbrook | Biscuit | 24052 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 48 Timber, 66 Ore, 13 Heartwood, 33 Planks, 93 Thornberries, 121 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 24 Ingots, 36 Tools
BUTTONS: [1] Build B [2] Menu O
```

### 43

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill; press Take what's ready and fill it up; key Escape; go Town Hall; look"
```

```text
Call 43 of 90, run 21 of 150, about 18.3 hours played
Town Hall | 24052 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | The desk is full: 5 things waiting. Nothing new comes in until you clear some. | Peg's storeroom · waiting 19 trips | Peg's out of room. Her potions are stacked on the stairs, and she's already lost one customer down them. | Send Tobin with planks | Costs 15 Planks. | Peg +15, Tobin +5 | Do it | She'll have to manage | Costs nothing. | Peg -5 | Do it | Hilde's cat, again · follows on · waiting 18 trips | Hilde's cat is missing again. Pip has already asked whether the reward still stands. | Put up the reward again · this will come back | Costs 102 gold. | Pip +5, Hilde +5 | Do it | Ask Pip where the cat is | Costs nothing. | Pip -10, Hilde +5 | Do it | Let Hilde look herself | Costs nothing. | Hilde -5, Garrick -5 | Do it | Talk in the square · waiting 16 trips | Widow Fenwick has been telling the whole square that you sleep in your boots. You do, but that's not the point. | Have her round for tea | Costs 136 gold. | Widow Fenwick +20 | Do it | Start a rumour about her | Costs nothing. | Widow Fenwick -15, Peg +5 | Do it | Let it blow over | Costs nothing. | Widow Fenwick -5 | Do it | A statue of the mayor · waiting 13 trips | The council has voted to put up a statue of you  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Business (5)* [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger [7] Do it (Send Tobin with planks) [8] Do it (She'll have to manage) [9] Do it (Put up the reward again) [10] Do it (Ask Pip where the cat is) [11] Do it (Let Hilde look herself) [12] Do it (Have her round for tea) [13] Do it (Start a rumour about her) [14] Do it (Let it blow over) [15] Do it (Pay for it yourself) [16] Do it (The town pays) [17] Do it (No statue, thank you) [18] Do it (Hilde's wins) [19] Do it (Peg's wins) [20] Do it (Marla's wins) [21] Do it (A three-way tie, and a prize each)
```

### 44

```text
/home/user/gamerquest/tools/petgamer/play "say The town hall queue holds 5 things and some have waited 19 trips. I ignore it because nothing there helps with ladders.; key Escape; go Dungeons; press 5; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; look"
```

```text
Call 44 of 90, run 22 of 150, about 18.3 hours played
Noted.
The run is over: 165 kills in all.
Sawmill | 24310 gold | Leave Esc | Working. Makes 3 Planks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 12 of 12 · you have 26 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) (greyed: Take) [3] Take what's ready and fill it up
```

### 45

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons; press 5; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 3; idle; press Back to town; look"
```

```text
Call 45 of 90, run 24 of 150, about 18.5 hours played
The run is over: 162 kills in all.
The run is over: 54 kills in all.
Millbrook | Biscuit | 24795 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 27 Timber, 66 Ore, 35 Heartwood, 57 Planks, 111 Thornberries, 134 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 24 Ingots, 36 Tools
BUTTONS: [1] Build B [2] Menu O
```

### 46

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 5; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 3; idle; press Back to town; look"
```

```text
Call 46 of 90, run 26 of 150, about 18.7 hours played
The run is over: 148 kills in all.
The run is over: 56 kills in all.
Millbrook | Biscuit | 25164 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 19 Timber, 66 Ore, 47 Heartwood, 72 Planks, 120 Thornberries, 148 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 24 Ingots, 36 Tools
BUTTONS: [1] Build B [2] Menu O
```

### 47

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 5; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 47 of 90, run 27 of 150, about 18.8 hours played
The run is over: 144 kills in all.
Millbrook | Biscuit | 25340 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 87 Planks, 122 Thornberries, 148 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 488 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 24 Ingots, 36 Tools
BUTTONS: [1] Build B [2] Menu O
```

### 48

```text
/home/user/gamerquest/tools/petgamer/play "say 87 of 90 Planks. So close. One last trip for four Timber.; go Dungeons; press 3; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 3; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Workshop; press Around town; press 7; look"
```

```text
Call 48 of 90, run 29 of 150, about 18.9 hours played
Noted.
The run is over: 55 kills in all.
The run is over: 45 kills in all.
Workshop | 25607 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 5 | Adventuring | Around town 4 | Your cottage 3 | Built 19 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 16 Timber, 25607 gold) | Build it | Siege ladders | The Bastion's gate has been shut for a century. These get you over the wall. | 300 Cinderstone, 36 Tools, 90 Planks, 16000 gold (you have 488 Cinderstone, 36 Tools, 96 Planks, 25607 gold) | Build it | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | 30 Cinderstone, 8 Tools, 4000 gold (you have 488 Cinderstone, 36 Tools, 25607 gold) | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 66 Ore, 488 Cinderstone, 36 Tools, 25607 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing y ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 5 [3] Adventuring [4] Around town 4* [5] Your cottage 3 [6] Built 19 [7] Build it (Fishing rod) [8] Build it (Siege ladders) [9] Build it (Clear the hedgerow) [10] Build it (Enchanter's bench) (greyed: Build it) (greyed: Build it)
```

### 49

```text
/home/user/gamerquest/tools/petgamer/play "press 8; say SIEGE LADDERS BUILT. That was the big goal and it felt great.; key Escape; go Dungeons; look"
```

```text
Call 49 of 90, run 29 of 150, about 18.9 hours played
Noted.
Dungeons | 9607 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Quiet Boots (level 53), Quiet Gloves (level 49). | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 11× · drops Scrap (you have 45), and Goblin Peppers for the tavern (you have 32) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 39× · drops Timber (you have 16), and Briar Mushrooms for the tavern (you have 168) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 30× · drops Ore (you have 66), and Cave Crabs for the tavern (you have 1) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 33× · drops Heartwood (you have 53), and Thorn ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine1 JOB HERE) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep) [8] Set out (The Ashen BastionNEXT)
```

### 50

```text
/home/user/gamerquest/tools/petgamer/play "press 8; idle; look"
```

```text
Call 50 of 90, run 30 of 150, about 19.3 hours played
The run is over: 286 kills in all.
Dungeon cleared | Reached floor 21 · 286 kills · 8219 XP earned (kept) | Banked 264 gold, 17 Steel and brought home 16 items (see your cottage). | Lowest Health: 68 of 135 · 6 potions used | A hound pup followed you home, took one sniff at the pet house and left. It needs mucking out. | A hound pup followed you home, took one sniff at the pet house and left. It needs mucking out. | The road on to Sallow Fen is blocked. Tobin can build the causeway to get you through. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your farm made 9 Planks. | The pet house is filthy. No stray will move in until you muck it out. | Brought home the Sealed Letter done. Hand it in at the job board. | Jerkin of Vigor | Hand Axe of Vigor | Short Sword of Precision | Gloves of the Fox | Iron Amulet | Hand Axe of Precision | Lucky Mace | Jerkin | Greataxe of Embers | Ring of Precision | Buckler | Staff | Buckler | Bow of Vigor | Hand Axe of the Fox | Greataxe of Vigor | Back to town
BUTTONS: [1] Back to town
```

### 51

```text
/home/user/gamerquest/tools/petgamer/play "say I built the ladders and walked straight through the Ashen Bastion on idle, first try, lowest Health 68. After all that farming I wanted it to push back a little more.; press Back to town; go Workshop; press Around town; more"
```

```text
Call 51 of 90, run 30 of 150, about 19.3 hours played
Noted.
That was all of it.
Workshop | 9871 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring | Around town 1 | Your cottage 1 | Built 20 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 16 Timber, 9871 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 17 Steel, 0 Fittings, 6 Planks, 9871 gold) | Fittings comes from the Fitter. | Build it | Causeway | Planks and iron pins laid across the bog, so you reach the Fen with both boots. | 300 Steel, 36 Fittings, 120 Planks, 24000 gold (you have 17 Steel, 0 Fittings, 6 Planks, 9871 gold) | Fittings comes from the Fitter. | Build it | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | 30 Cinderstone, 8 Tools, 4000 gold (you have 188 Cinderstone, 0 Tools, ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring [4] Around town 1* [5] Your cottage 1 [6] Built 20 [7] Build it (Fishing rod) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 52

```text
/home/user/gamerquest/tools/petgamer/play "say Causeway to Sallow Fen: 300 Steel, 36 Fittings, 120 Planks and 24,000 gold. One Bastion clear gave 17 Steel, so about 18 clears. That is a long road with nothing new on it.; key Escape; press Build B; press 5; more"
```

```text
Call 52 of 90, run 30 of 150, about 19.3 hours played
Noted.
... 9871 gold) | Tools comes from the Toolworks. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 66 Ore, 188 Cinderstone, 0 Tools, 9871 gold) | Tools comes from the Toolworks. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 16 Timber, 66 Ore, 45 Scrap, 9871 gold) | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 16 Timber, 6 Planks, 9871 gold) | Build it | Pet house, grand | An upstairs, a scratching post and a window seat. Room for 3. | 20 Steel, 20 Cinderstone, 6000 gold (you have 17 Steel, 188 Cinderstone, 9871 gold) | Build it | ↓ After the fishing rod or the war drum | Better reel | Bites come about a third faster. | Needs the fishing rod first. | Challenge board | A board by the north road with three more ways to make a late dungeon harder: a dry run (no potions), lights out (you see 3 tiles) and a swarm (twice the monsters). Clearing one earns its boss trophy for the museum. | Needs the war drum first. | ↓ After the better reel | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel first. | Spinning lure | Le
Millbrook | Biscuit | 9871 gold | Character level 62 | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!)
Bottom of the screen: 9871 gold Scrap 45 Timber 16 Ore 66 Heartwood 53 Contraband 162 Cinderstone 188 Steel 17 Vegetables 18 Planks 6 Ingots 24 Goblin Peppers 32 Briar Mushrooms 168 Cave Crabs 1 Thornberries 122 Sewer Snails 127 Fire Salt 365 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 8 Workshops 6 Moving and storage 7 Run bonuses 6 Helpers 1 One of a kind 2 Workshops turn one supply into another as you clear floors: Wheat into Flour, Timber into Planks, Herbs into potions. Each puts what it makes into the building it faces, so a chain runs itself. A Thresher picks the plots around it. Bakery 8 Planks, 4 Ore Toolworks 10 Planks, 6 Ingots Preserver 6 Planks, 8 Timber Pie Oven 10 Planks, 4 Ingots, 4 Tools Fitter 20 St
Supplies: 45 Scrap, 16 Timber, 66 Ore, 53 Heartwood, 6 Planks, 122 Thornberries, 168 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 24 Ingots, 17 Steel
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 8 [5] Workshops 6* [6] Moving and storage 7 [7] Run bonuses 6 [8] Helpers 1 [9] One of a kind 2 (greyed: Bakery 8 Planks, 4 Ore) (greyed: Toolworks 10 Planks, 6 Ingots) [10] Preserver 6 Planks, 8 Timber (greyed: Pie Oven 10 Planks, 4 Ingots, ) (greyed: Fitter 20 Steel, 10 Planks, 4 ) [11] Thresher 6 Planks, 3 Ingots [12] Mill 12 Timber, 6 Scrap (greyed: Sawmill 19 Timber, 8 Ore · 1 u) (greyed: Mint 30 Ingots, 20 Planks, 250) [13] Smelter 20 Ore, 10 Scrap [14] Apothecary 6 Planks, 6 Ore [15] Still 4 Ingots, 4 Planks
```

### 53

```text
/home/user/gamerquest/tools/petgamer/play "press Done building; go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 53 of 90, run 31 of 150, about 19.7 hours played
The run is over: 311 kills in all.
Millbrook | Biscuit | 10128 gold | Character level 63 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: Next: equip the better gear in your cottage (4 pieces, at the gear stand). Then Causeway from Tobin opens the way to Sallow Fen. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 24 Planks, 122 Thornberries, 168 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 24 Ingots, 29 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 54

```text
/home/user/gamerquest/tools/petgamer/play "build Fitter; go Fitter; look; key Escape; go Your cottage; look"
```

```text
Call 54 of 90, run 31 of 150, about 19.7 hours played
You can't afford a Fitter. It costs 20 Steel, 10 Planks, 4 Tools.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 10128 gold | Character level 63 | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 24 Planks, 122 Thornberries, 168 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 24 Ingots, 29 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 55

```text
/home/user/gamerquest/tools/petgamer/play "say The Fitter wants 4 Tools, so the Toolworks I took down goes back up. At least full refunds make this painless.; build Toolworks; go Toolworks; press Fill; press Fill; key Escape; go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 8; idle; press Back to town; go Toolworks; press Take what's ready and fill it up; look"
```

```text
Call 55 of 90, run 32 of 150, about 20.1 hours played
Noted.
You put up a Toolworks.
The run is over: 309 kills in all.
Toolworks | 10483 gold | Leave Esc | Working. Makes 2 Tools in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Planks, 1 Ingots into 2 Tools, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Planks 6 of 6 · you have 5 | Put in 2 | Fill | Take back | Ingots 3 of 3 · you have 12 | Put in 1 | Fill | Take back | Comes out | Tools 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Planks) (greyed: Put in 1) (greyed: Fill) [3] Take back (Ingots) (greyed: Take) [4] Take what's ready and fill it up
```

### 56

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; takedown Toolworks; build Fitter; go Fitter; look"
```

```text
Call 56 of 90, run 32 of 150, about 20.1 hours played
You took the Toolworks down and got back 10 Planks, 6 Ingots.
You put up a Fitter.
Fitter | 10483 gold | Leave Esc | Waiting. It needs 2 Steel, 1 Ingots to start a batch. | Each batch turns 2 Steel, 1 Ingots into 2 Fittings, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Steel 0 of 6 · you have 24 | Put in 2 | Fill | Take back | Ingots 0 of 3 · you have 21 | Put in 1 | Fill | Take back | Comes out | Fittings 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Steel) [3] Fill (Steel) (greyed: Take back) [4] Put in 1 (Ingots) [5] Fill (Ingots) (greyed: Take back) (greyed: Take) [6] Take what's ready and fill it up
```

### 57

```text
/home/user/gamerquest/tools/petgamer/play "press Fill (Steel); press Fill (Ingots); look; key Escape; go Training hall; look; more"
```

```text
Call 57 of 90, run 32 of 150, about 20.1 hours played
That was all of it.
Training hall | Character level 63 | 10483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Priest 59 | ✕ | Slot 2 | Warrior 60 | ✕ | Slot 3 | Mage 43 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 63 | always | Warrior 60 | slot 2 | Pyromancer 49 | Mage 43 | slot 3 | Priest 59 | slot 1 | Druid 45 | Rogue 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Priest out | Its talent points come back to you to spend again. | Priest 59 | 4,179 of 6,291 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | +2 mana · next point at level 76 | Spell power · first point at level 61 | Mend ON YOUR BAR 5 mana · no cooldown | Heal 16 Health, plus your spell power. | Heals 32 (16 base, +8 spell power, +35% healing) | Blessing 5 mana · 8 turn cooldown | Gain 11 Guard, plus your spell power. Guard takes hits before your Health does. | Guard 19 (11 base, +8 spell power) | Guard ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Priest 59 [4] ✕ [5] Slot 2 Warrior 60 [6] ✕ [7] Slot 3 Mage 43 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 63 always [13] Warrior 60 slot 2 [14] Pyromancer 49 [15] Mage 43 slot 3 [16] Priest 59 slot 1* [17] Druid 45 [18] Rogue 1 [19] Take Priest out
```

### 58

```text
/home/user/gamerquest/tools/petgamer/play "press Rogue; look; more"
```

```text
Call 58 of 90, run 32 of 150, about 20.1 hours played
...ian Spirit 7 mana · 25 turn cooldown | For 10 turns, a hit that would kill you heals you to half your Health instead. | Radiance 8 mana · 6 turn cooldown | Heal 6 Health, plus 3 for each enemy within 2 tiles. They're dazed for 1 turn. | Heals 19 (6 base, +8 spell power, +35% healing) | Consecrate 8 mana · 10 turn cooldown | Bless the 3x3 patch of ground around you for 5 turns. Any enemy standing on it takes 3 holy damage a turn, plus your spell power.
Training hall | Character level 63 | 10483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Priest 59 | ✕ | Slot 2 | Warrior 60 | ✕ | Slot 3 | Mage 43 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 63 | always | Warrior 60 | slot 2 | Pyromancer 49 | Mage 43 | slot 3 | Priest 59 | slot 1 | Druid 45 | Rogue 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Your slots are full. Swap it in for | Priest (11 points) | Warrior (5 points) | Mage | Whoever you take out, their talent points come back to you to spend again. | Rogue 1 | 0 of 25 XP | Gets in close, kills things and gets mana for it. It has nothing to heal or protect itself with, so bring a class that does, or kill fast enough that it doesn't matter. | Passive: Gain 4 mana whenever an enemy dies next to you, and the other enemies next to you are dazed for a turn (bosses aren't). A dazed enemy isn't paying attention, so Backstab does double on it. | Stat growth | Weapon damage · first point at level 25 | +0.1% crit per level (+0.1% for you) | Mana · first point at level 37 | Backstab 2 mana · no cooldown | Hit an adjacent enemy fo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Priest 59 [4] ✕ [5] Slot 2 Warrior 60 [6] ✕ [7] Slot 3 Mage 43 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 63 always [13] Warrior 60 slot 2 [14] Pyromancer 49 [15] Mage 43 slot 3 [16] Priest 59 slot 1 [17] Druid 45 [18] Rogue 1* [19] Priest (11 points) [20] Warrior (5 points) [21] Mage
```

### 59

```text
/home/user/gamerquest/tools/petgamer/play "say The hall now says plainly the talent points come back. Good. Swapping Mage for Rogue 1 to try it; 25 XP to level so it should rocket up.; press 21; press Ability bar; look; more"
```

```text
Call 59 of 90, run 32 of 150, about 20.1 hours played
Noted.
...r 140% weapon damage, or double that if it isn't paying attention to you, which means asleep, stunned, Rooted or busy with one of your summons. | STILL TO COME | Shadowstep at level 10 | Mark for Death at level 25 | Killing Spree at level 40 | Execute from a quest
Training hall | Character level 63 | 10483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Priest 59 | ✕ | Slot 2 | Warrior 60 | ✕ | Slot 3 | Rogue 1 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Bandage | 3 mp | ✕ | 3 | Backstab | 2 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Iron Strike | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | 2 Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Warrior | 5 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | + Bloodlust 6 mp | Rogue | 3 Backstab 2 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Priest 59 [4] ✕ [5] Slot 2 Warrior 60 [6] ✕ [7] Slot 3 Rogue 1 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] 2 Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 1 Mend 4 mp [22] + Blessing 4 mp [23] + Guardian Spirit 7 mp [24] + Radiance 8 mp [25] + Consecrate 8 mp [26] 5 Iron Strike 4 mp [27] + War Cry 4 mp [28] + Charge 5 mp [29] + Cleave 5 mp [30] + Bloodlust 6 mp [31] 3 Backstab 2 mp
```

### 60

```text
/home/user/gamerquest/tools/petgamer/play "press 13; press + Bloodlust; press Talents and builds; look; more"
```

```text
Call 60 of 90, run 32 of 150, about 20.1 hours played
That was all of it.
Training hall | Character level 63 | 10483 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Priest 59 | ✕ | Slot 2 | Warrior 60 | ✕ | Slot 3 | Rogue 1 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 20 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Priest | Warrior | Rogue | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above, and Rogue level 10 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above, and Rogue level 20 | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while Bleeding counts for Cutt ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Priest 59 [4] ✕ [5] Slot 2 Warrior 60 [6] ✕ [7] Slot 3 Rogue 1 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Priest [15] Warrior [16] Rogue* [17] Build name [18] Save
```

### 61

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 8; idle; press Back to town; go Fitter; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 61 of 90, run 33 of 150, about 20.5 hours played
The run is over: 297 kills in all.
Millbrook | Biscuit | 10732 gold | Character level 64 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!), Fitter
Bottom of the screen: Next: equip the better gear in your cottage (5 pieces, at the gear stand). Then Causeway from Tobin opens the way to Sallow Fen. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 11 Planks, 122 Thornberries, 168 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 15 Ingots, 2 Tools, 25 Steel, 6 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 62

```text
/home/user/gamerquest/tools/petgamer/play "say Rogue and Bloodlust went straight through the Bastion on idle. Idle play hides what they actually did, so I cannot say if they felt good.; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; look"
```

```text
Call 62 of 90, run 36 of 150, about 20.6 hours played
Noted.
The run is over: 51 kills in all.
The run is over: 52 kills in all.
The run is over: 50 kills in all.
Sawmill | 11209 gold | Leave Esc | Working. Makes 3 Planks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 12 of 12 · you have 24 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Fitter it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) (greyed: Take) [3] Take what's ready and fill it up
```

### 63

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Fitter; press Take what's ready and fill it up; key Escape; look"
```

### 64

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Fitter; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 63 of 90, run 37 of 150, about 21.0 hours played
The run is over: 312 kills in all.
Millbrook | Biscuit | 11607 gold | Character level 64 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Fitter
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 12 Timber, 66 Ore, 53 Heartwood, 20 Planks, 122 Thornberries, 195 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 12 Ingots, 2 Tools, 40 Steel, 12 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 64 of 90, run 38 of 150, about 21.4 hours played
The run is over: 329 kills in all.
Millbrook | Biscuit | 12148 gold | Character level 65 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!), Fitter
Bottom of the screen: Next: equip the better gear in your cottage (6 pieces, at the gear stand). Then Causeway from Tobin opens the way to Sallow Fen. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 29 Planks, 122 Thornberries, 195 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 9 Ingots, 2 Tools, 61 Steel, 18 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 65

```text
/home/user/gamerquest/tools/petgamer/play "say Two Bastion clears gave 36 Steel, better than I feared. Each clear is about 0.4 game hours of watching nothing happen to me.; go Dungeons; press 8; idle; press Back to town; go Fitter; press Take what's ready and fill it up; key Escape; look"
```

### 66

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Fitter; press Take what's ready and fill it up; key Escape; look"
```

### 67

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Fitter; press Take what's ready and fill it up; key Escape; look"
```

### 68

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Fitter; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 65 of 90, run 39 of 150, about 21.8 hours played
Noted.
The run is over: 328 kills in all.
Millbrook | Biscuit | 12643 gold | Character level 65 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Fitter
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 29 Planks, 122 Thornberries, 195 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Ingots, 2 Tools, 74 Steel, 24 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 66 of 90, run 40 of 150, about 22.2 hours played
The run is over: 318 kills in all.
Millbrook | Biscuit | 13146 gold | Character level 65 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Fitter
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 29 Planks, 122 Thornberries, 195 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 3 Ingots, 2 Tools, 89 Steel, 30 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 67 of 90, run 41 of 150, about 22.6 hours played
The run is over: 305 kills in all.
Millbrook | Biscuit | 14020 gold | Character level 66 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Fitter
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 29 Planks, 122 Thornberries, 195 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 2 Tools, 107 Steel, 36 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 68 of 90, run 42 of 150, about 23.0 hours played
The run is over: 320 kills in all.
Millbrook | Biscuit | 14933 gold | Character level 66 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (!), Vegetable Patch (!), Fitter (?)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 29 Planks, 122 Thornberries, 195 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 2 Tools, 118 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 69

```text
/home/user/gamerquest/tools/petgamer/play "takedown Fitter; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; look"
```

```text
Call 69 of 90, run 45 of 150, about 23.2 hours played
You took the Fitter down and got back 20 Steel, 10 Planks, 4 Tools.
The run is over: 53 kills in all.
The run is over: 60 kills in all.
The run is over: 58 kills in all.
Sawmill | 15681 gold | Leave Esc | Working. Makes 3 Planks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 12 of 12 · you have 26 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) (greyed: Take) [3] Take what's ready and fill it up
```

### 70

```text
/home/user/gamerquest/tools/petgamer/play "say Nice touch that taking the Fitter down hands back its 20 Steel, straight into the causeway fund.; key Escape; go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

### 71

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

### 72

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

### 73

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 70 of 90, run 46 of 150, about 23.6 hours played
Noted.
The run is over: 332 kills in all.
Millbrook | Biscuit | 16290 gold | Character level 66 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 14 Timber, 66 Ore, 53 Heartwood, 57 Planks, 122 Thornberries, 228 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 170 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 71 of 90, run 47 of 150, about 24.0 hours played
The run is over: 278 kills in all.
Millbrook | Biscuit | 16718 gold | Character level 66 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 2 Timber, 66 Ore, 53 Heartwood, 66 Planks, 122 Thornberries, 228 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 188 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 72 of 90, run 48 of 150, about 24.4 hours played
The run is over: 288 kills in all.
Millbrook | Biscuit | 17191 gold | Character level 67 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 75 Planks, 122 Thornberries, 228 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 212 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 73 of 90, run 49 of 150, about 24.8 hours played
The run is over: 308 kills in all.
Millbrook | Biscuit | 17655 gold | Character level 67 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 75 Planks, 122 Thornberries, 228 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 225 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 74

```text
/home/user/gamerquest/tools/petgamer/play "say Fifteen Bastion clears in, I would have put the game down around the fifth. Same dungeon, never in danger, and 300 Steel is just a long wait.; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; look"
```

```text
Call 74 of 90, run 52 of 150, about 25.0 hours played
Noted.
The run is over: 58 kills in all.
The run is over: 50 kills in all.
The run is over: 52 kills in all.
Sawmill | 18405 gold | Leave Esc | Working. Makes 3 Planks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 12 of 12 · you have 29 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) (greyed: Take) [3] Take what's ready and fill it up
```

### 75

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Job board; press Hand in all; key Escape; look"
```

### 76

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

### 77

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

### 78

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 75 of 90, run 53 of 150, about 25.4 hours played
The run is over: 320 kills in all.
Millbrook | Biscuit | 21042 gold | Character level 68 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 17 Timber, 66 Ore, 53 Heartwood, 84 Planks, 122 Thornberries, 265 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 242 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 76 of 90, run 54 of 150, about 25.8 hours played
The run is over: 328 kills in all.
Millbrook | Biscuit | 22185 gold | Character level 69 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 5 Timber, 66 Ore, 53 Heartwood, 93 Planks, 122 Thornberries, 265 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 263 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 77 of 90, run 55 of 150, about 26.2 hours played
The run is over: 312 kills in all.
Millbrook | Biscuit | 23383 gold | Character level 69 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 102 Planks, 122 Thornberries, 265 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 284 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 78 of 90, run 56 of 150, about 26.6 hours played
The run is over: 339 kills in all.
Millbrook | Biscuit | 24288 gold | Character level 69 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill (?), Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 66 Ore, 53 Heartwood, 105 Planks, 122 Thornberries, 265 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 304 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 79

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 3; idle; press Back to town; go Dungeons; press 3; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 3; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

### 80

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 79 of 90, run 59 of 150, about 26.8 hours played
The run is over: 52 kills in all.
The run is over: 60 kills in all.
The run is over: 60 kills in all.
Sawmill | 25082 gold | Leave Esc | Working. Makes 3 Planks in 2 floors of dungeon. It has enough for 1 batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 4 of 12 · you have 28 | Put in 4 | Fill | Take back | Comes out | Planks 6 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 4 (Timber) [3] Fill (Timber) [4] Take back (Timber) [5] Take (Planks) [6] Take what's ready and fill it up
```

```text
Call 80 of 90, run 59 of 150, about 26.8 hours played
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Put in 4 (Timber) [3] Fill (Timber) [4] Take back (Timber) [5] Take (Planks) [6] Take what's ready and fill it up
```

### 81

```text
/home/user/gamerquest/tools/petgamer/play "press 6; key Escape; go Dungeons; press 8; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 81 of 90, run 60 of 150, about 27.2 hours played
The run is over: 310 kills in all.
Millbrook | Biscuit | 26132 gold | Character level 69 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: (same as before)
Supplies: 45 Scrap, 8 Timber, 66 Ore, 53 Heartwood, 120 Planks, 122 Thornberries, 293 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 328 Steel, 42 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 82

```text
/home/user/gamerquest/tools/petgamer/play "go Workshop; press Around town; look; more"
```

```text
Call 82 of 90, run 60 of 150, about 27.2 hours played
That was all of it.
Workshop | 26132 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring | Around town 5 | Your cottage 3 | Built 20 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 8 Timber, 26132 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 328 Steel, 42 Fittings, 120 Planks, 26132 gold) | Build it | Causeway | Planks and iron pins laid across the bog, so you reach the Fen with both boots. | 300 Steel, 36 Fittings, 120 Planks, 24000 gold (you have 328 Steel, 42 Fittings, 120 Planks, 26132 gold) | Build it | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | 30 Cinderstone, 8 Tools, 4000 gold (you have 188 Cinderstone, 6 Tools, 26132 gold) | Build it | Enchanter's bench | A bench bes ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring [4] Around town 5* [5] Your cottage 3 [6] Built 20 [7] Build it (Fishing rod) [8] Build it (War drum) [9] Build it (Causeway) (greyed: Build it) [10] Build it (Enchanter's bench) (greyed: Build it) (greyed: Build it) [11] Build it (Pet house, grand)
```

### 83

```text
/home/user/gamerquest/tools/petgamer/play "press 9; say CAUSEWAY BUILT. After twenty-odd Bastion clears that is more relief than joy, but I am dying to see the Fen.; key Escape; go Dungeons; look"
```

```text
Call 83 of 90, run 60 of 150, about 27.2 hours played
Noted.
Dungeons | 2132 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Old Amulet (level 64), Ashen Marshal's Plate (level 64), Ashen Hand Axe (level 64). | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 11× · drops Scrap (you have 45), and Goblin Peppers for the tavern (you have 32) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 51× · drops Timber (you have 8), and Briar Mushrooms for the tavern (you have 293) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 30× · drops Ore (you have 66), and Cave Crabs for the tavern (you have 1) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 33× · drops  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine1 JOB HERE) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion) [9] Set out (Sallow FenNEXT)
```

### 84

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; items"
```

```text
Call 84 of 90, run 60 of 150, about 27.2 hours played
ON YOU: [gloves] Storm Gloves (rare, level 41, gloves): +2% crit chance, +3% dodge, +12 Health, +18% gold found | [chest] Hedgehog Hauberk (unique, level 50, chest): +5 armor, Anything that hits you up close takes 7 damage, Mail with spikes riveted on every ring. Hugs are out of the question. | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +12 Health, +3 armor | [ring] Executioner's Signet (unique, level 44, ring): Your hits do 20% more damage to enemies under 30% Health, Crits do 15% more damage, A plain black seal. It's only ever pressed into one kind of wax. | [helmet] Bright Leather Cap (rare, level 56, helmet): +7 Health, +21% chance of magic or better gear, +4 armor, +4% dodge | [amulet] Quiet Amulet (rare, level 44, amulet): +12 Health, +3% crit chance | [offhand] Grim Buckler (rare, level 56, offhand): +4 armor, +4% dodge, +4% crit chance | [weapon] Ashen Mace (rare, level 53, weapon): 12–14 damage, +14 Health, +4% crit chance, +3 spell power | [ring2] Quiet Ring (rare, level 44, ring): +12 Health, +3 spell power, +3% dodge
IN YOUR STASH, highest level first: Bow of Vigor (magic, level 64, weapon): 8–16 damage, two-handed, Shoots anything in sight up to 5 tiles away, +16 Health {if equipped: -1 damage, +2 Health, -4 armor, -3 spell power, -6 % of a monster hit turned away} | Hand Axe of the Fox (magic, level 64, weapon): 8–22 damage, +4% dodge {if equipped: +2 damage, -14 Health, -3 spell power} | Tome of Precision (magic, level 64, offhand): +10% spell damage, +3 spell power, +4% crit chance {if equipped: -4 armor, +3 spell power, -6 % of a monster hit turned away} | Sturdy Buckler (magic, level 64, offhand): +8 armor {if equipped: +4 armor, +2 % of a monster hit turned away} | Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. {if equipped: +16 Health, +2 armor, +2 % of a monster hit turned away} | Bow of Embers (magic, level 64, weapon): 8–16 damage, two-handed, Shoots anything in sight up to 5 tiles away, +3 spell power {if equipped: -1 damage, -14 Health, -4 armor, -6 % of a monster hit turned away} | Greataxe of Precision (magic, level 64, weapon): 11–33 damage, two-handed, +4% crit chance {if equipped: +9 damage, -14 Health, -4 armor, -3 spell power, -6 % of a monster hit turned away} | Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. {if equipped: +16 Health, +2 armor, +2 % of a monster hit turned away} | Old Amulet (rare, level 64, amulet): +16 Health, +3 spell power {if equipped: +4 Health, +3 spell power} | Amulet of Fortune (magic, level 64, amulet): +23% chance of magic or better gear {if equipped: -12 Health} | Gloves of Precision (magic, level 64, gloves): +6% crit chance {if equipped: -12 Health} | Iron Ring (rare, level 64, ring): +6 mana, +8% XP earned, +3 spell power {if equipped: +6 mana, +3 spell power} | Gloves of Embers (magic, level 64, gloves): +2% crit chance, +3 spell power {if equipped: -12 Health, +3 spell power} | Iron Ring (rare, level 64, ring): +3 spell power, +16 Health, +6 mana {if equipped: +16 Health, +6 mana, +3 spell power} | Boots of Fortune (magic, level 64, boots): +2% dodge, +23% chance of magic or better gear {if equipped: -12 Health, -3 armor, -4 % of a monster hit turned away} | Boots (normal, level 62, boots): +2% dodge {if equipped: -12 Health, -3 armor, -4 % of a monster hit turned away} | Leather Cap of the Mind (magic, level 61, helmet): +8 Health, +5 mana {if equipped: +1 Health, -4 armor, +5 mana, -6 % of a monster hit turned away} | Leather Cap (normal, level 60, helmet): +8 Health {if equipped: +1 Health, -4 armor, -6 % of a monster hit turned away} (and 482 more, lower level)
Millbrook | Biscuit | 2132 gold | Character level 69 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Liesl Brandt, Corwin Ashby
Your buildings: Sawmill, Vegetable Patch (!)
Bottom of the screen: Next: equip the better gear in your cottage (6 pieces, at the gear stand). Then clear Sallow Fen (level 59+). Save some gold too: the Stair irons after it cost 36,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 45 Scrap, 8 Timber, 66 Ore, 53 Heartwood, 122 Thornberries, 293 Briar Mushrooms, 1 Cave Crabs, 162 Contraband, 127 Sewer Snails, 18 Vegetables, 188 Cinderstone, 365 Fire Salt, 32 Goblin Peppers, 6 Tools, 28 Steel, 6 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 85

```text
/home/user/gamerquest/tools/petgamer/play "wear Ashen Marshal's Plate; wear Sturdy Buckler; wear Old Amulet; go Sawmill; press Take what's ready and fill it up; key Escape; go Dungeons; press 9; idle; look"
```

```text
Call 85 of 90, run 61 of 150, about 27.5 hours played
You equip Ashen Marshal's Plate instead of Hedgehog Hauberk.
You equip Sturdy Buckler instead of Grim Buckler.
You equip Old Amulet instead of Quiet Amulet.
The run is over: 488 kills in all.
Dungeon cleared | Reached floor 28 · 488 kills · 13342 XP earned (kept) | Banked 483 gold, 26 Peat and brought home 24 items (see your cottage). | Lowest Health: 74 of 157 · 9 potions used | A bog crow followed you home, took one sniff at the pet house and left. It needs mucking out. | The road on to Galecrown Spire is blocked. Tobin can build the stair irons to get you through. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your farm made 9 Planks. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 24 worth least for 480 gold. | Helped the Grieving Brother done. Hand it in at the job board. | Maul of the Fox | Leather Cap of the Mind | Tome of Vigor | Greataxe of the Fox | Sharp Maul | Ring of the Mind | Chain Shirt of Precision | Gloves | Greataxe of the Fox | Storm Amulet | Short Sword of Precision | Hand Axe of Embers | Amulet of Embers | Short Sword of the Mind | Storm Jerkin | Bow of the Mind | Jerkin | Chain Shirt of Precision | Bitter Bow | Short Sword of Vigor | Chain Shirt | Sharp Greataxe | Ring of the Fox | Short Sword of Precision | Back to town
BUTTONS: [1] Back to town
```

### 86

```text
/home/user/gamerquest/tools/petgamer/play "say Sallow Fen cleared first try, 28 floors and 488 kills, lowest Health 74. 13,342 XP felt great, and the fact it was still safe on idle did not.; press Back to town; go Workshop; press Around town; more"
```

```text
Call 86 of 90, run 61 of 150, about 27.5 hours played
Noted.
That was all of it.
Workshop | 3095 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town 2 | Your cottage 1 | Built 21 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 8 Timber, 3095 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 28 Steel, 6 Fittings, 0 Planks, 3095 gold) | Planks comes from the Sawmill. | Build it | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | 30 Cinderstone, 8 Tools, 4000 gold (you have 188 Cinderstone, 6 Tools, 3095 gold) | Build it | Stair irons | Iron rungs set into the Spire's broken stair. Tobin fires the mortar himself. | 400 Peat, 60 Bricks, 30 Fittings, 36000 gold (you have 26 Peat, 0 Bricks, 6 Fittings, 3095 gold) | Bricks comes from the Ki ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring [4] Around town 2* [5] Your cottage 1 [6] Built 21 [7] Build it (Fishing rod) (greyed: Build it) (greyed: Build it) (greyed: Build it) [8] Build it (Enchanter's bench) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 87

```text
/home/user/gamerquest/tools/petgamer/play "remember Sallow Fen and Ashen Bastion cleared first try on idle. Next is Galecrown Spire: stair irons need 400 Peat, 60 Bricks (Kiln), 30 Fittings, 36000 gold.; remember Go Workshop names only reach one of two same buildings, so keep one of each. Take down Toolworks or Fitter after use for a refund.; remember Bar now Mend, Iron Strike, Catch Breath, Backstab, Bloodlust with Rogue in slot 3. 2 or more talent points unspent. Stash is full.; say If I had to keep farming 400 Peat at 26 a clear I would put the game down here. A faster way to farm a cleared dungeon, or smaller costs, would keep me.; look"
```

```text
Call 87 of 90, run 61 of 150, about 27.5 hours played
Written in your notebook.
Written in your notebook.
Written in your notebook.
Noted.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring [4] Around town 2* [5] Your cottage 1 [6] Built 21 [7] Build it (Fishing rod) (greyed: Build it) (greyed: Build it) (greyed: Build it) [8] Build it (Enchanter's bench) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 88

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Training hall; look"
```

```text
Call 88 of 90, run 61 of 150, about 27.5 hours played
Training hall | Character level 69 | 2 talent points to spend | 3095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 69 | Slot 1 | Priest 65 | ✕ | Slot 2 | Warrior 66 | ✕ | Slot 3 | Rogue 56 | ✕ | Classes | Ability bar | Talents and builds 2 | Talents · 2 of 22 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Warrior POINTS | Rogue POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while Bleedin ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 69 [3] Slot 1 Priest 65 [4] ✕ [5] Slot 2 Warrior 66 [6] ✕ [7] Slot 3 Rogue 56 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2* [12] Reset all [13] Adventurer POINTS [14] Priest POINTS [15] Warrior POINTS [16] Rogue POINTS* [17] + (Sharp Edges) [18] + (Ruthless) [19] Build name [20] Save
```

## Report

**Session 12:** level 62 to 69. Ashen Bastion (ladders) and Sallow Fen (causeway) both cleared first try on idle, no deaths, lowest Health 68 and 74. Priest 65, Warrior 66, Rogue 56 (new). Bar: Mend, Iron Strike, Catch Breath, Backstab, Bloodlust. Starfall untried. 61 of 150 runs, 88 of 90 calls, 3,095 gold.

**Next:** Galecrown's stair irons: 400 Peat (one clear gave 26), 60 Bricks, 30 Fittings, 36,000 gold.

**Best**
- Siege ladders going up, then walking into the Bastion.
- Sallow Fen: 488 kills, 13,342 XP.
- Free move and full-refund takedown made juggling workshops painless.

**Worst**
- About 20 identical Bastion clears for 300 Steel. I'd have quit around the fifth.
- After that farming, idle won both new dungeons comfortably.
- "go Toolworks" reaches only one of two, so the second can't be loaded by name.

**Also:** loading and collecting workshops is a chore (add Collect all). The "better gear" tip flagged Quiet Boots, which cost 12 Health and 3 armor.

**Would I keep playing?** Not through another 400-Peat grind; I'd put it down here unless farming sped up or the new dungeon pushed back.

```text
{"success":true,"message":"Report delivered to your caller."}
```
