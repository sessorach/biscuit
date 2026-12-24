# Biscuit run 2, session 1

Started 2026-12-22 07:57 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only the `play` command it describes. Don't read or change any other files, and don't run anything else.

You finished GamerQuest last time: level 100, every dungeon cleared, about 28 hours. Congratulations again. This is a brand new game, from nothing, and we're curious how different it is when you already know how things work. Your notebook has the advice you wrote for yourself, with your old notes under it. One call was already used to open it, so read it first.

Some of it's out of date, because the game changed after you wrote it:
- Repeat adds up the whole stretch now: clears, gold, XP, supplies, and which workshops have stopped.
- On Auto, a Handcart gives a workshop everything it needs when Tobin's next road wants what it makes. You don't have to set that yourself.
- Picking a crop goes straight to planting.
- Idle used to get a small supply bonus meant for playing by hand. It doesn't any more.

Play it your way, using what you know. You don't have to follow your old path, and if you'd like to try something you skipped last time (the ridge, the Druid, the pets, whatever looks fun), go ahead. You have up to 90 calls and 150 dungeon runs in this session, and there'll be more sessions after it.

Tell us with `say` when knowing something from last time saved you trouble, when your old advice turned out wrong, and when something's still confusing even though you've seen it before. Those are the most useful remarks you can make. Be honest about what's fun the second time and what isn't.

Before you finish, `remember` two to four things for your next session, starting each with "RUN 2". Then finish with the report your instructions describe, in under 250 words.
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
- `build <building>` or `build <building> next to <building>`: put up a building in the fields. `move <building>` (or `move <building> next to <building>`) shifts one for free, and `takedown <building>` removes it for a full refund. A workshop puts what it makes into the building it faces, so `build <building> in front of <building>` puts it right beside the other one and turns that one to face it (`move ... in front of ...` works too), and `face <building> to <building or up/right/down/left>` turns one.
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
Call 2 of 90, run 0 of 150, about 0.0 hours played
# Dear Biscuit, starting over

In the order you'll need it.

## The first hour
- Read the Next: line at the bottom of town. It's usually right.
- Clear all three Warren floors. Hand in at the job board (build it early).
- Only 3 potions come into a dungeon. Buying 30 doesn't change that.
- Check your slots after every swap. Two-handers and shields push each other off.
- Look at your rings. An empty or ancient one is easy to miss.

## Getting the game to play itself
- Trail map, Practice dummy, Potion belt, then Waymarkers and Travel journal.
- Greyvein is for Ore. The Briarwood is for Timber and early gold.
- Buy the Loot bucket early. Sell all, then press Yes.
- In the Menu: Abilities On, and set when to drink potions.
- When you get Repeat, check it is actually On. Off for restocking or first clears.

## Build
- Warrior plus Priest to stay alive, Rogue third for Bloodlust.
- Bar: Mend, Bloodlust, Guardian Spirit, Catch Breath, Iron Strike.
- Gear for Health. Take Deep Pockets for more potions.
- Watch Warrior talents: tier 4 gave Blood Price, which spends Health.

## Hard fights
- Cook before you blame your gear. Crab Boil needs a Vegetable Patch.
- Use Mana Potions yourself (key m).
- At the smith, order the rare with Health. Skip the gamble.
- The Spire wants Guardian Spirit and Deep Pockets.

## Workshops: start sooner than you think
- Keep Timber, Ore and Planks stocked. Everything cascades from them.
- Sawmill and Smelter first, then Toolworks, Fitter, Icehouse.
- Handcart as soon as you can (12 Planks, 4 Tools). It must TOUCH a workshop.
- Put a Storehouse in front of each, or they seem to stop at about 12 made.
- Set the Handcart's Relics to Use it all when the Restorer needs them.
- Toolworks wasn't touching my cart. Check its list and fill what's left.
- Takedown refunds everything. Move things freely.

## The long bills
- Stair irons: Peat, Bricks, Fittings. Vault lift: Rime, Cold Stores, Fittings.
- Start Fittings and Cold Stores before you need them.
- Lenses need Wild Herbs from a Crop Plot, NOT the Herb Garden.
- Gate wards: Relics, Restored Relics, Lenses, 65,000 gold. Don't spend it first.

## Things you misunderstood for too long
- Potions (see above). The Signal bell (it was Off). Where Herbs come from.
- That you couldn't take buildings down. Check: you can, and move them.

## Skip, unless you want them for fun
- Smith gambles, the 5,000 gold feast, and the rug (it does nothing).
- The statue also does nothing. Buy it anyway. You earned it.

## And
- Play Cinderdeep by hand. Don't let Idle have all the good bits.
- Go back to the ridge. You left Sheep Lane level 2 unbeaten.
- Say hello to the other Biscuit.

# Notes from last time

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
- START OVER: Waymarkers and Travel journal first (Greyvein Ore), Menu O Repeat ON = one idle does 10 runs; Repeat OFF for single restock runs. Build: Priest+Warrior+Rogue, Mend, Bloodlust, Guardian Spirit, Catch Breath, Iron Strike, Health gear.
- SPIRE to FROSTFANG: Stormglass idle Spire. Lenses: Glassblower needs Herbs from Crop Plot Wild Herbs (not Herb Garden). Sledge paid by 2x10 runs + loot Sell all. Frostfang idles clean first try at 77+. takedown gives full refund.
- VAULT LIFT 450 Rime 45 Fittings 45 Cold Stores 70000g: start Fitter (Steel+Ingots, Bastion+Greyvein) and Icehouses (Rime+Fish) EARLY, they only make 3 batches per visit. 10x Frostfang = 240 Rime, 19k g.
- BUG: idle sometimes stops on the last floor with nothing left to do and kills Repeat: press key t, then look, then Back to town. Hand in all at Job board often. Max 16 actions a call.
- SESSION 14 end: level 92, Frostfang cleared. Saved 70k gold, 670 Rime; Fittings 28/45, Cold Stores 34/45 at Fitter and 2 Icehouses. 2-3 more runs with take and fill, then buy Vault lift (Workshop, Adventuring) and try the Deepvault.
- S15: Vault lift bought, Deepvault idles about 9 of 10. Handcart touching workshops feeds them all run
- S15 END: beat the Hollow Gate at level 100, first try on idle. Handcart must touch the workshops (build X next to Handcart). Face workshops into a Storehouse (build Storehouse in front of X) or they seem to stop at about 12 made. Gate wards were 400 Relics, 40 Restored, 40 Lenses, 65000g. Turn Repeat off before a first clear. Left to try: Druid capstone, War drum Hard mode, Void Shards use unknown.
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Message: Welcome to Millbrook. That's your cottage right there, so pop in and tell us who you are.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain (!), Miller, Trader, Fisher
Bottom of the screen: (same as before)
BUTTONS: [1] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/play "say Read my old notes first. Nice to have a Dear Biscuit letter waiting. Plan: same safe Priest and Warrior build, automation early, but this time I want to try the Druid, pets and the ridge.; go Your cottage"
```

```text
Call 3 of 90, run 0 of 150, about 0.0 hours played
Noted.
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket [not yours yet], Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
BUTTONS: [1] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/play "go Mirror"
```

```text
Call 4 of 90, run 0 of 150, about 0.0 hours played
Name and look | 0 gold | Leave Esc | Save
BUTTONS: [1] Leave Esc [2] Your name [3] Save [4] Look 1* [5] Look 2 [6] Look 3 [7] Look 4 [8] Look 5 [9] Look 6 [10] Look 7 [11] Look 8 [12] Look 9 [13] Look 10 [14] Look 11 [15] Look 12 [16] Look 13 [17] Look 14 [18] Look 15 [19] Look 16
```

### 5

```text
/home/user/gamerquest/tools/petgamer/play "press 2; type Biscuit; press 3; look"
```

```text
Call 5 of 90, run 0 of 150, about 0.0 hours played
Name and look | 0 gold | Leave Esc | Save | Nice to meet you, Biscuit.
BUTTONS: [1] Leave Esc [2] Your name = "Biscuit" [3] Save [4] Look 1* [5] Look 2 [6] Look 3 [7] Look 4 [8] Look 5 [9] Look 6 [10] Look 7 [11] Look 8 [12] Look 9 [13] Look 10 [14] Look 11 [15] Look 12 [16] Look 13 [17] Look 14 [18] Look 15 [19] Look 16
```

### 6

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key Escape; go Guard Captain; look"
```

```text
Call 6 of 90, run 0 of 150, about 0.0 hours played
Millbrook | Biscuit | 0 gold | Character level 1 | Menu O | Save slots
Guard Captain says: "Before you start taking jobs off the board, I need to know you can handle yourself out there. Under the old mill, goblins have been digging tunnels and established a small clan, and soon they're going to be a real problem for us. Deal with them, and if you can take out their Chief while you're at it then I can give you a bit of proper training as thanks."
Message: New quest: The Warren. The gate on the north road is open.
Places: Dungeons, Market, Training hall, Your cottage, Signpost (!)
People: Guard Captain, Miller, Trader, Fisher
Bottom of the screen: Next: clear The Goblin Warren (level 1+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
BUTTONS: [1] Menu O
```

### 7

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; look"
```

```text
Call 7 of 90, run 0 of 150, about 0.0 hours played
Dungeons | 0 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin WarrenNEXT1 JOB HERE | Set out | Levels 1-6, your level · 3 floors · not cleared yet · drops Scrap | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | LATER | The Briarwood | Clear The Goblin Warren first | Levels 6-16 · 4 floors · drops Timber | Greyvein Mine | Clear The Briarwood first | Levels 16-26 · 5 floors · drops Ore | Thornwick Grove | Clear Greyvein Mine first | Levels 26-37 · 12 floors · drops Heartwood | The Underways | Clear Thornwick Grove first | Levels 34-44 · 15 floors · drops Contraband | Cinderdeep | Clear The Underways first | Levels 42-54 · 21 floors · drops Cinderstone | The Ashen Bastion | Clear Cinderdeep first | Levels 52-62 · 21 floors · drops Steel | Sallow Fen | Clear The Ashen Bastion first | Levels 59-72 · 28 floors · drops Peat | Galecrown Spire | Clear Sallow Fen first | Levels 70-80 · 28 floors · drops Stormglass | Frostfang Pass | Clear Galecrown Spire first | Levels 77-87 · 36 floors · drops Rime | The Deepvault | Clear Frostfang Pass first | Levels 85-95 · 40 floors · drops Relics | The Hollow Gate | Clear The Deepvault first | Levels 92-100 · 40 floors · drops Void Shards
BUTTONS: [1] Leave Esc [2] Set out (The Goblin WarrenNEXT1 JOB HERE)
```

### 8

```text
/home/user/gamerquest/tools/petgamer/play "press 2; fight; key Enter; fight; key Enter; fight; key Enter; look"
```

```text
Call 8 of 90, run 1 of 150, about 0.1 hours played
Floor explored, 6 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Embers, Maul of Vigor.
Floor explored, 8 kills, 2 Health Potions drunk, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Staff of Vigor, Maul of Embers.
You stop: Health is low (6 of 31), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
BANNER: You found some gear - Press B to open your bag and equip it.
Health 6 / 31 | Mana 0 / 12 | The Goblin Warren · floor 3 / 3 | Menu O
Enemies in sight: rat, rat
Log: The Rat hits you for 2. / The Rat hits you for 3. / You hit the Rat for 5. / The Rat hits you for 3. / The Rat hits you for 4.
Objectives: Objectives ▾ J | The Warren Clear the Goblin Warren. | Opened the Iron-Bound Chest Ready for turn-in
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp (dimmed: you can't use it right now) [3] H 0 [4] M 0 [5] T 2 (dimmed: you can't use it right now) [6] B Bag 4 [7] Spc Wait (greyed: Enter Use)
```

### 9

```text
/home/user/gamerquest/tools/petgamer/play "items"
```

```text
Call 9 of 90, run 1 of 150, about 0.1 hours played
ON YOU: nothing, bare hands
EMPTY SLOTS: weapon, offhand, helmet, chest, gloves, boots, ring, amulet
IN YOUR BAG, highest level first: Staff of Vigor (magic, level 3, weapon): 3–5 damage, two-handed, +20% spell damage, +1 spell power, +2 mana each time you kill something, +4 Health {if equipped: +4 Health, +1 spell power} | Maul of Embers (magic, level 3, weapon): 5–7 damage, two-handed, +1 spell power {if equipped: +2 damage, +1 spell power} | Hand Axe of Embers (magic, level 1, weapon): 2–5 damage, +1 spell power {if equipped: -0.5 damage, +1 spell power} | Maul of Vigor (magic, level 1, weapon): 5–6 damage, two-handed, +4 Health {if equipped: +1.5 damage, +4 Health}
Health 6 / 31 | Mana 0 / 12 | The Goblin Warren · floor 3 / 3 | Menu O
Enemies in sight: rat, rat
Log: You hit the Rat for 5. / The Rat hits you for 3. / The Rat hits you for 4.
Objectives: Objectives ▾ J | The Warren Clear the Goblin Warren. | Opened the Iron-Bound Chest Ready for turn-in
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp (dimmed: you can't use it right now) [3] H 0 [4] M 0 [5] T 2 (dimmed: you can't use it right now) [6] B Bag 4 [7] Spc Wait (greyed: Enter Use)
```

### 10

```text
/home/user/gamerquest/tools/petgamer/play "wear Maul of Embers; fight; key Enter; look"
```

```text
Call 10 of 90, run 1 of 150, about 0.1 hours played
You equip Maul of Embers.
The run is over: 19 kills in all.
Millbrook | Biscuit | 0 gold | Character level 3 | Menu O | Save slots
Places: Dungeons, Market, Training hall, Your cottage, Signpost (!)
People: Guard Captain, Miller, Trader, Fisher
Bottom of the screen: (same as before)
BUTTONS: [1] Menu O
```

### 11

```text
/home/user/gamerquest/tools/petgamer/play "say Knowing that a two-hander is a big jump meant I put the maul on mid-fight at 6 health and walked out alive. Knowing the game saved that run.; go Guard Captain; go Signpost; look"
```

```text
Call 11 of 90, run 1 of 150, about 0.1 hours played
Noted.
Signpost | 0 gold | Leave Esc | Read it if you skipped straight to the dungeons and want to know how things work. | WASD or the arrow keys move you, with Q E Z C for diagonals. You can also click or tap where you want to go. | Walk into an enemy to hit it, or into a person to talk to them. 1–5 use the abilities on your bar, and Space waits a turn. | Enter takes the stairs, the way home or a shrine when you're standing on one. | H drinks a Health Potion, M a Mana Potion, and T reads an Escape Scroll home. | In a dungeon, B opens your bag. In town it opens build mode, once Tobin the carpenter is set up. | New here? Clear the Goblin Warren, then talk to the Guard Captain by the market. Anyone with a ! over their head has something for you. | The guide in the Menu (O) covers the rest, from Auto and Idle to building up the town.
BUTTONS: [1] Leave Esc
```

### 12

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Guard Captain; look; items"
```

```text
Call 12 of 90, run 1 of 150, about 0.1 hours played
ON YOU: nothing, bare hands
EMPTY SLOTS: weapon, offhand, helmet, chest, gloves, boots, ring, amulet
IN YOUR STASH, highest level first: nothing
Millbrook | Biscuit | 0 gold | Character level 3 | Menu O | Save slots
Guard Captain says: "Still here? Their Chief's at the bottom of those tunnels, and he isn't coming up to meet you."
Places: Dungeons, Market, Training hall, Your cottage, Signpost
People: Guard Captain, Miller, Trader, Fisher
Bottom of the screen: (same as before)
BUTTONS: [1] Menu O
```

### 13

```text
/home/user/gamerquest/tools/petgamer/play "say I was wrong just now: I did not walk out alive. The run is over: 19 kills in all does not say I fell, and I only worked it out from empty slots and the Captain.; go Dungeons; press 2; fight; items"
```

```text
Call 13 of 90, run 2 of 150, about 0.1 hours played
Noted.
Floor explored, 6 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of Embers.
ON YOU: nothing, bare hands
EMPTY SLOTS: weapon, offhand, helmet, chest, gloves, boots, ring, amulet
IN YOUR BAG, highest level first: Ring of Embers (magic, level 1, ring): +1 spell power {if equipped: +1 spell power}
Health 23 / 31 | Mana 0 / 12 | The Goblin Warren · floor 1 / 3 | Menu O
No enemies in sight.
Log: The Bat dodges. / You hit the Bat for 4. / The Bat dies. (+5 XP) / You find Ring of Embers (magic). / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | The Warren Clear the Goblin Warren. | Undiscovered
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp (dimmed: you can't use it right now) [3] H 3 [4] M 0 [5] T 0 [6] B Bag 1 [7] Spc Wait [8] Enter Descend
```

### 14

```text
/home/user/gamerquest/tools/petgamer/play "wear Ring of Embers; key Enter; fight; items"
```

```text
Call 14 of 90, run 2 of 150, about 0.1 hours played
You equip Ring of Embers.
Floor explored, 8 kills, 4 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Jerkin, Maul of the Mind, Short Sword of the Mind, Short Sword of the Mind.
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power
EMPTY SLOTS: weapon, offhand, helmet, chest, gloves, boots, amulet
IN YOUR BAG, highest level first: Jerkin (normal, level 3, chest): +4 Health {if equipped: +4 Health} | Maul of the Mind (magic, level 3, weapon): 5–7 damage, two-handed, +3 mana {if equipped: +2 damage, +3 mana} | Short Sword of the Mind (magic, level 3, weapon): 3–4 damage, +3 mana {if equipped: -0.5 damage, +3 mana} | Short Sword of the Mind (magic, level 3, weapon): 3–4 damage, +3 mana {if equipped: -0.5 damage, +3 mana}
Health 15 / 31 | Mana 0 / 12 | The Goblin Warren · floor 2 / 3 | Menu O
No enemies in sight.
Log: You hit the Rat for 4. / The Rat dies. (+4 XP) / You pick up a Health Potion. / You pick up 3 gold. / The Goblin hits you for 2. / You hit the Goblin for 5. / The Goblin hits you for 2. / You hit the Goblin for 5. / The Goblin dies. (+7 XP) / You hit the Rat for 3. / The Rat hits you for 2. / You hit the Rat for 4. / The Rat dies. (+4 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | The Warren Clear the Goblin Warren. | Helped the Miller's Apprentice Ready for turn-in
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp (dimmed: you can't use it right now) [3] H 1 [4] M 0 [5] T 0 [6] B Bag 4 [7] Spc Wait [8] Enter Descend
```

### 15

```text
/home/user/gamerquest/tools/petgamer/play "wear Maul of the Mind; wear Jerkin; key Enter; fight; key Enter; look; items"
```

```text
Call 15 of 90, run 2 of 150, about 0.2 hours played
You equip Maul of the Mind.
You equip Jerkin.
You stop: Health is low (12 of 35), no Health Potions left, enemies in sight. "fight" again carries on. Gear found: Iron Leather Cap, Tome of Embers, Gloves of Embers, Tome.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 12 / 35 | Mana 0 / 15 | The Goblin Warren · floor 3 / 3 | Menu O
Enemies in sight: goblin
Log: The Rat dies. (+5 XP) / The Rat hits you for 3. / Critical! You hit the Rat for 12. / The Rat dies. (+5 XP) / You find Tome of Embers (magic). / You find Gloves of Embers (magic). / The Rat hits you for 4. / You hit the Rat for 7. / The Rat dies. (+5 XP) / You find Tome (normal). / You pick up 7 gold. / The Goblin hits you for 3. / You hit the Goblin for 7. / The Goblin hits you for 3.
Objectives: Objectives ▾ J | The Warren Clear the Goblin Warren. | Helped the Miller's Apprentice Ready for turn-in
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp (dimmed: you can't use it right now) [3] 2 Bandage 3 mp (dimmed: you can't use it right now) [4] H 0 [5] M 0 [6] T 0 (dimmed: you can't use it right now) [7] B Bag 6 [8] Spc Wait (greyed: Enter Use)
```

### 16

```text
/home/user/gamerquest/tools/petgamer/play "wear Iron Leather Cap; wear Gloves of Embers; fight; look"
```

```text
Call 16 of 90, run 2 of 150, about 0.2 hours played
You equip Iron Leather Cap.
You equip Gloves of Embers.
Floor explored, 1 kills. You stand on the way home (key Enter uses it).
Health 12 / 37 | Mana 0 / 15 | The Goblin Warren · floor 3 / 3 | Menu O
No enemies in sight.
Log: You equip Iron Leather Cap. / You equip Gloves of Embers. / You hit the Goblin for 5. / The Goblin dies. (+8 XP) / You pick up a Mana Potion. / The way home. Press Enter to leave with your loot.
Objectives: Objectives ▾ J | The Warren Clear the Goblin Warren. | Helped the Miller's Apprentice Ready for turn-in
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp (dimmed: you can't use it right now) [3] 2 Bandage 3 mp (dimmed: you can't use it right now) [4] H 0 [5] M 1 [6] T 0 [7] B Bag 4 [8] Spc Wait [9] Enter Go home
```

### 17

```text
/home/user/gamerquest/tools/petgamer/play "key Enter; look; go Guard Captain; go Training hall; look"
```

```text
Call 17 of 90, run 2 of 150, about 0.2 hours played
You can only walk to places in town.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Dungeon cleared | Reached floor 3 · 22 kills · 179 XP earned (kept) | Banked 50 gold, 5 Scrap and brought home 4 items (see your cottage). | Lowest Health: 8 of 37 · 6 potions used | Helped the Miller's Apprentice done. You'll be paid once Millbrook has a job board. | Played by hand: monsters dropped supplies 15% more often this run. | The Warren done. Report back to the Guard Captain in Millbrook. | Short Sword of the Mind | Short Sword of the Mind | Tome of Embers | Tome | Back to town
BUTTONS: [1] Back to town
```

### 18

```text
/home/user/gamerquest/tools/petgamer/play "press 1; go Guard Captain; look; go Training hall; look"
```

```text
Call 18 of 90, run 2 of 150, about 0.2 hours played
BANNER: New class: Warrior - Set up your classes at the training hall.
Training hall | Character level 7 | 50 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 7 | Slot 1 | Warrior 3 | ✕ | Slot 2 | Opens after your second dungeon clear | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Classes | Adventurer 7 | always | Warrior 3 | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Warrior 3 | 15 of 30 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | Health · first point at level 8 | Armor · first point at level 37 | Weapon damage · first point at level 25 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 7–9 (130% of your weapon's 5–7) | STILL TO COME | War Cry at level 10 | Charge at level 25 | Cleave at level 40 | Bloodlust from a quest
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 7 [3] Slot 1 Warrior 3 [4] ✕ [5] Classes* [6] Ability bar [7] Talents and builds [8] Adventurer 7 always [9] Warrior 3 slot 1* [10] Take Warrior out
```

### 19

```text
/home/user/gamerquest/tools/petgamer/play "press Talents and builds; more"
```

```text
Call 19 of 90, run 2 of 150, about 0.2 hours played
That was all of it.
Training hall | Character level 7 | 50 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 7 | Slot 1 | Warrior 3 | ✕ | Slot 2 | Opens after your second dungeon clear | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Talents · 0 of 0 points left | Your first point comes at character level 9. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above, and Warrior level 10 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | +1 mana each time an attack hits you, per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above, and Warrior level 20 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | Tier 4 | Spend 9 more points  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 7 [3] Slot 1 Warrior 3 [4] ✕ [5] Classes [6] Ability bar [7] Talents and builds* [8] Adventurer [9] Warrior*
```

### 20

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; look; items; go Your cottage; go Gear stand"
```

```text
Call 20 of 90, run 2 of 150, about 0.2 hours played
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power | [weapon] Maul of the Mind (magic, level 3, weapon): 5–7 damage, two-handed, +3 mana | [chest] Jerkin (normal, level 3, chest): +4 Health | [helmet] Iron Leather Cap (rare, level 6, helmet): +2 Health, +4% XP earned, +3% dodge, +1 spell power | [gloves] Gloves of Embers (magic, level 8, gloves): +2% crit chance, +1 spell power
EMPTY SLOTS: boots, amulet
IN YOUR STASH, highest level first: Tome of Embers (magic, level 8, offhand): +10% spell damage, +2 spell power {if equipped: -2 damage, -3 mana, +2 spell power} | Tome (normal, level 6, offhand): +10% spell damage, +1 spell power {if equipped: -2 damage, -3 mana, +1 spell power} | Short Sword of the Mind (magic, level 3, weapon): 3–4 damage, +3 mana {if equipped: -2.5 damage} | Short Sword of the Mind (magic, level 3, weapon): 3–4 damage, +3 mana {if equipped: -2.5 damage}
Your gear · 4 in your stash | 50 gold | Leave Esc | Maul of the Mind | WEAPON | Empty | OFFHAND | Iron Leather Cap | HELMET | Jerkin | CHEST | Gloves of Embers | GLOVES | Empty | BOOTS | Ring of Embers | LEFT RING | Empty | AMULET | Empty | RIGHT RING | Biscuit | Biscuit, at character level 7 | Health | 38 | Mana | 15 | Weapon damage | 5–7 | Armor | 0 (0% off hits from level 7 foes) | Crit | 7.3% | Dodge | 5.6% | Spell power | +3 | XP earned | +4.4% | Adventurer 7 | 17 of 88 XP | Warrior 3 | 15 of 30 XP | All | Weapon | Offhand | 6 | 8 | 3 | 3
BUTTONS: [1] Leave Esc [2] Maul of the Mind WEAPON [3] Empty OFFHAND [4] Iron Leather Cap HELMET [5] Jerkin CHEST [6] Gloves of Embers GLOVES [7] Empty BOOTS [8] Ring of Embers LEFT RING [9] Empty AMULET [10] Empty RIGHT RING [11] All* [12] Weapon [13] Offhand [14] 6 [15] 8 [16] 3 [17] 3
```

### 21

```text
/home/user/gamerquest/tools/petgamer/play "say Second time round I read the Warren clear screen properly: Helped the Millers Apprentice, paid once there is a job board. Last time that would have meant nothing to me; now I know to build it early.; key Escape; key Escape; go Trader; look"
```

```text
Call 21 of 90, run 2 of 150, about 0.2 hours played
Noted.
Millbrook | Biscuit | 50 gold | Character level 7 | Menu O | Save slots
Trader says: "Nobody takes the forest road alone anymore. Between the wolves and the bandits, I'd take the wolves."
Places: Dungeons, Market, Training hall, Your cottage, Signpost
People: Guard Captain, Tobin (!), Miller, Trader, Fisher
Bottom of the screen: Next: Tobin has a job for you in town. Then clear The Briarwood (level 6+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 5 Scrap
BUTTONS: [1] Menu O
```

### 22

```text
/home/user/gamerquest/tools/petgamer/play "go Tobin; look"
```

```text
Call 22 of 90, run 2 of 150, about 0.2 hours played
Millbrook | Biscuit | 50 gold | Character level 7 | Menu O | Save slots
Tobin says: "New in town. Tobin, carpenter. I'd set up shop on that empty patch above the tavern, but the goblins have had every nail and hinge in Millbrook. They hoard the stuff down in the Warren. Bring me back six Scrap and I'll build you whatever you like."
Message: New quest: Tobin's Workshop. Tobin will see you at his workshop, above the tavern.
Places: Dungeons, Market, Training hall, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher
Bottom of the screen: Next: clear The Briarwood (level 6+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 5 Scrap
BUTTONS: [1] Menu O
```

### 23

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 2; fight; key Enter; fight; key Enter; fight; key Enter; look"
```

```text
Call 23 of 90, run 3 of 150, about 0.3 hours played
Floor explored, 6 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Precision, Staff.
Floor explored, 8 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Grim Gloves.
Floor explored, 8 kills, 1 Health Potion drunk. You stand on the way home (key Enter uses it). Gear found: Staff of the Mind, Sturdy Tome, Chief's Cleaver, Sharp Short Sword.
Dungeon cleared | Reached floor 3 · 22 kills · 164 XP earned (kept) | Banked 48 gold, 5 Scrap and brought home 7 items (see your cottage). | Lowest Health: 14 of 38 · 3 potions used | Helped the Nervous Cartographer done. You'll be paid once Millbrook has a job board. | Played by hand: monsters dropped supplies 15% more often this run. | Short Sword of Precision | Staff | Grim Gloves | Staff of the Mind | Sturdy Tome | Chief's Cleaver | Sharp Short Sword | Back to town
BUTTONS: [1] Back to town
```

### 24

```text
/home/user/gamerquest/tools/petgamer/play "press 1; items; go Tobin; look"
```

```text
Call 24 of 90, run 3 of 150, about 0.3 hours played
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power | [weapon] Maul of the Mind (magic, level 3, weapon): 5–7 damage, two-handed, +3 mana | [chest] Jerkin (normal, level 3, chest): +4 Health | [helmet] Iron Leather Cap (rare, level 6, helmet): +2 Health, +4% XP earned, +3% dodge, +1 spell power | [gloves] Gloves of Embers (magic, level 8, gloves): +2% crit chance, +1 spell power
EMPTY SLOTS: boots, amulet
IN YOUR STASH, highest level first: Tome of Embers (magic, level 8, offhand): +10% spell damage, +2 spell power {if equipped: -2 damage, -3 mana, +2 spell power} | Staff of the Mind (magic, level 8, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +3 mana {if equipped: -2 damage, +2 spell power} | Sturdy Tome (magic, level 8, offhand): +10% spell damage, +1 spell power, +1 armor {if equipped: -2 damage, +1 armor, -3 mana, +1 spell power, +7 % of a monster hit turned away} | Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. {if equipped: +0.5 damage, +4 Health, +2 mana} | Sharp Short Sword (magic, level 6, weapon): 3–5 damage, +1 weapon damage {if equipped: -1 damage, -3 mana} | Short Sword of the Mind (magic, level 3, weapon): 3–4 damage, +3 mana {if equipped: -2.5 damage} | Grim Gloves (rare, level 3, gloves): +2% crit chance, +3% dodge, +3 mana {if equipped: +3 mana, -1 spell power} (and 4 more, lower level)
BANNER: New: Build - Press Build (B) to put up buildings in the fields. For Auto, the forge and the rest, walk into Tobin's workshop above the tavern.
Millbrook | Biscuit | 98 gold | Character level 9 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Tobin says: "That'll do nicely. Come into the workshop, above the tavern, when you want something built. I'd start with a trail map: a bit of timber and some gold, and you can stop doing all the walking yourself."
Message: Tobin's Workshop done. Reward: Tobin's workshop, 95 XP. Adventurer reaches level 9! Warrior reaches level 9!
Places: Dungeons, Market, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin (!), Miller, Trader, Fisher
Bottom of the screen: Next: Tobin has a job for you in town. Then clear The Briarwood (level 6+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 4 Scrap
BUTTONS: [1] Build B [2] Menu O
```

### 25

```text
/home/user/gamerquest/tools/petgamer/play "wear Chief's Cleaver; wear Sturdy Tome; go Training hall; press Talents and builds; press Warrior; press +; look"
```

```text
Call 25 of 90, run 3 of 150, about 0.3 hours played
You equip Chief's Cleaver instead of Maul of the Mind.
You equip Sturdy Tome.
Training hall | Character level 9 | 98 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 9 | Slot 1 | Warrior 9 | ✕ | Slot 2 | Opens after your second dungeon clear | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Talents · 0 of 1 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Warrior tree · 1 point Reset | Tier 1 | Heavy Blows | 1 / 3 | Iron Strike hits 10% harder per rank. (10% harder total) | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 2 more points above, and Warrior level 10 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | +1 mana each time an attack hits you, per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 5 more points above, and Warrior level 20 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class.  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 9 [3] Slot 1 Warrior 9 [4] ✕ [5] Classes [6] Ability bar [7] Talents and builds* [8] Reset all [9] Adventurer [10] Warrior* [11] Reset [12] − (Heavy Blows)
```

### 26

```text
/home/user/gamerquest/tools/petgamer/play "press Reset; look"
```

```text
Call 26 of 90, run 3 of 150, about 0.3 hours played
Training hall | Character level 9 | 1 talent point to spend | 98 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 9 | Slot 1 | Warrior 9 | ✕ | Slot 2 | Opens after your second dungeon clear | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 1 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above, and Warrior level 10 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | +1 mana each time an attack hits you, per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above, and Warrior level 20 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 9 [3] Slot 1 Warrior 9 [4] ✕ [5] Classes [6] Ability bar [7] Talents and builds 1* [8] Adventurer POINTS [9] Warrior POINTS* [10] + (Heavy Blows) [11] + (Thick Skin)
```

### 27

```text
/home/user/gamerquest/tools/petgamer/play "press 11; key Escape; go Workshop; look"
```

```text
Call 27 of 90, run 3 of 150, about 0.3 hours played
Workshop | 98 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage | Built 0 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Forge | Get the cold forge behind the market going again, and the smith comes back to work it. Pick a slot, pay him, and he makes you a piece of gear for it: good, bad or very good. A lit forge might draw someone else to town, too. Someone who likes the heat. | While it stands: Your hits do 10% more damage to Burning enemies. | 8 Timber, 600 gold (you have 0 Timber, 98 gold) | Timber comes from The Briarwood. | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capstone. | Library | A library for the Wandering Scholar, so his notebooks stop going missing. | While it stands: +5 mana. | 40 Timber (you have 0 Timber) | Timber comes from The Briarwood. | Build it | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to dr ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town* [3] Adventuring [4] Around town [5] Your cottage [6] Built 0 (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 28

```text
/home/user/gamerquest/tools/petgamer/play "press Adventuring; more; key Escape; go Tobin; look"
```

```text
Call 28 of 90, run 3 of 150, about 0.3 hours played
...ill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 4 Scrap, 0 Timber) | Timber comes from The Briarwood. | 26 Scrap to go: about 6 more clears of the Goblin Warren, going by your last few. | Build it | Tobin has 8 more ideas here for later, starting with supplies from Greyvein Mine. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
Millbrook | Biscuit | 98 gold | Character level 9 | Build B | Menu O | Save slots
Tobin says: "Right, next job. The Guard Captain wants a proper job board, and so does everyone with work going spare. I've got the planks, but no nails or brackets. Another four Scrap from the Warren and it's yours."
Message: New quest: A Job Board. Tobin will see you at his workshop, above the tavern.
Places: Dungeons, Market, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin (?), Miller, Trader, Fisher
Bottom of the screen: Next: clear The Briarwood (level 6+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 4 Scrap
BUTTONS: [1] Build B [2] Menu O
```

### 29

```text
/home/user/gamerquest/tools/petgamer/play "go Tobin; look; go Workshop; press Around town; more"
```

```text
Call 29 of 90, run 3 of 150, about 0.3 hours played
That was all of it.
BANNER: New: Job board - Pick up jobs by the market. They pay for things you'd do in the dungeons anyway.
Workshop | 98 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage | Built 0 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 0 Timber, 98 gold) | Timber comes from The Briarwood. | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 0 Timber, 0 Scrap, 98 gold) | Timber comes from The Briarwood. Scrap comes from The Goblin Warren. | 10 Scrap to go: about 2 more clears of the Goblin Warren, going by your last few. | Build it | Hoe and seed tray | Lets you build Crop Plots out in the fields. Plant seeds in them and they grow a little for every dungeon floor you clear. Later dungeons bring better seeds. | 4 Timber, 3 Scrap, 60 gold (you have 0 Timber, 0 Scrap, 98 gold) | Timber comes from The Briarwood. Scrap comes from The Goblin Warren. | Build it | Build a pet house | A little house by your cottage for strays. Once it's  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring [4] Around town* [5] Your cottage [6] Built 0 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key Escape; go Job board; look"
```

```text
Call 30 of 90, run 3 of 150, about 0.3 hours played
Job board | 98 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Opened the Iron-Bound Chest | Reward: 45 XP | Hand in | ✓ Helped the Miller's Apprentice | Reward: 45 XP, 10 gold | Hand in | ✓ Helped the Nervous Cartographer | Reward: 45 XP, 10 gold | Hand in | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | Done: The Warren, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 8 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ Opened the Iron-Bound Chest) [3] Hand in (✓ Helped the Miller's Apprentice) [4] Hand in (✓ Helped the Nervous Cartographer) [5] Take it (The Bandit Captain) [6] Goblin Warren!* [7] Briarwood! [8] Take it (Rat Problem) [9] Take it (Back to the Warren)
```

### 31

```text
/home/user/gamerquest/tools/petgamer/play "press Hand in; press Hand in; press Hand in; press Take it; press Briarwood!; look"
```

```text
Call 31 of 90, run 3 of 150, about 0.3 hours played
Job board | 118 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Opened the Iron-Bound Chest | Handed in | Helped the Miller's Apprentice | Handed in | Helped the Nervous Cartographer | Handed in | Special | UNDERWAY | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Done: The Warren, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Wanted: Thugs | The posters are a bit smudged, but the reward's still good. Kill 9 Bandit Thugs in the Briarwood. | Reward: 110 XP, 30 gold | Take it | BIG JOB | Clear the Briarwood once and there'll be work clearing it again. | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Nervous Cartographer: 10 gold, 45 XP. Warrior reaches level 15!
BUTTONS: [1] Leave Esc [2] Goblin Warren! [3] Briarwood!* [4] Take it (Wanted: Thugs)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/play "press 4; key Escape; go Dungeons; look"
```

```text
Call 32 of 90, run 3 of 150, about 0.3 hours played
Dungeons | 118 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay 72% XP · 3 floors · cleared 2× · drops Scrap | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The BriarwoodNEXT2 JOBS HERE | Set out | Levels 6-16, your level · 4 floors · not cleared yet · drops Timber | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | LATER | Greyvein Mine | Clear The Briarwood first | Levels 16-26 · 5 floors · drops Ore | Thornwick Grove | Clear Greyvein Mine first | Levels 26-37 · 12 floors · drops Heartwood | The Underways | Clear Thornwick Grove first | Levels 34-44 · 15 floors · drops Contraband | Cinderdeep | Clear The Underways first | Levels 42-54 · 21 floors · drops Cinderstone | The Ashen Bastion | Clear Cinderdeep first | Levels 52-62 · 21 floors · drops Steel | Sallow Fen | Clear The Ashen Bastion first | Levels 59-72 · 28 floors · drops Peat | Galecrown Spire | Clear Sallow Fen first | Levels 70-80 · 28 floors · drops Stormglass | Frostfang Pass | Clear Galecrown Spire first | Levels 77-87 · 36 floors · drops Rime | The Deepvault | Clear Frostfang Pass first | Levels 85-95 · 40 floors · drops Relics | The  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The BriarwoodNEXT2 JOBS HERE)
```

### 33

```text
/home/user/gamerquest/tools/petgamer/play "say Knowing classes matter, I spent my first talent on Thick Skin and went to the Job board before anything else. It jumped Warrior from 9 to 15 in one go, which felt great.; press 3; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; look"
```

```text
Call 33 of 90, run 4 of 150, about 0.4 hours played
Noted.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Greataxe, Gloves.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Bow of Precision, Short Sword of Vigor.
Floor explored, 19 kills, 1 Health Potion drunk, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Amulet of Fortune, Old Boots, Lucky Jerkin, Leather Cap of the Mind, Tome, Boots.
Floor explored, 12 kills, 1 Health Potion drunk, 1 Mana Potion drunk. You stand on the way home (key Enter uses it). Gear found: Hand Axe of Vigor, Leather Cap of Embers, Maul of the Mind, The Captain's Tricorn.
Dungeon cleared | Reached floor 4 · 58 kills · 343 XP earned (kept) | Banked 119 gold, 16 Timber and brought home 14 items (see your cottage). | Lowest Health: 17 of 49 · 5 potions used | Wanted: Thugs done. Hand it in at the job board. | Helped the Shaken Peddler done. Hand it in at the job board. | The Bandit Captain done. Hand it in at the job board. | Played by hand: monsters dropped supplies 15% more often this run. | The Stolen Notebook done. Report back to the Wandering Scholar in Millbrook. | Sharp Greataxe | Gloves | Bow of Precision | Short Sword of Vigor | Amulet of Fortune | Old Boots | Lucky Jerkin | Leather Cap of the Mind | Tome | Boots | Hand Axe of Vigor | Leather Cap of Embers | Maul of the Mind | The Captain's Tricorn | Back to town
BUTTONS: [1] Back to town
```

### 34

```text
/home/user/gamerquest/tools/petgamer/play "press 1; go Job board; press Hand in; press Hand in; press Hand in; press Hand in; key Escape; go Wandering Scholar; items"
```

```text
Call 34 of 90, run 4 of 150, about 0.4 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
BANNER: New: The Pilgrim - Someone new is in town, by your cottage. The Pilgrim ran from a shrine under Greyvein Mine, and could use your help.
Job board | 387 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | The Bandit Captain | Handed in | Wanted: Thugs | Handed in | Helped the Shaken Peddler | Handed in | Special | UNDERWAY | The Stolen Notebook | Done. Report back to the Wandering Scholar in Millbrook. | Reward: the Mage class | NEW | The Greyvein Dig MAIN | The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Reward: 180 gold, 245 XP | Take it | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Wolf Cull | Lately the wolves have gotten bold enough to come right up to the fences at night. Kill 13 Wolves in the Briarwood. | Reward: 110 XP, 30 gold | Take it | BIG JOB | Clear the Road | The merchants want the road open by market day. Clear the Briarwood. | Reward: 210 XP, 50 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Shaken Peddler: 20 gold, 90 XP.
BUTTONS: [1] Leave Esc [2] Take it (The Greyvein Dig) [3] Goblin Warren! [4] Briarwood!* [5] Greyvein Mine! [6] Take it (Wolf Cull) [7] Take it (Clear the Road)
```

### 35

```text
/home/user/gamerquest/tools/petgamer/play "press Take it; press Clear the Road; key Escape; go Wandering Scholar; look; go Pilgrim; look; items"
```

```text
Call 35 of 90, run 4 of 150, about 0.4 hours played
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power | [weapon] Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Jerkin (normal, level 3, chest): +4 Health | [helmet] Iron Leather Cap (rare, level 6, helmet): +2 Health, +4% XP earned, +3% dodge, +1 spell power | [gloves] Gloves of Embers (magic, level 8, gloves): +2% crit chance, +1 spell power | [offhand] Sturdy Tome (magic, level 8, offhand): +10% spell damage, +1 spell power, +1 armor
EMPTY SLOTS: boots, amulet
IN YOUR STASH, highest level first: Leather Cap of Embers (magic, level 18, helmet): +4 Health, +2 spell power {if equipped: +2 Health, +1 spell power} | Maul of the Mind (magic, level 18, weapon): 9–11 damage, two-handed, +3 mana {if equipped: +3.5 damage, -4 Health, -1 armor, -2 mana, -1 spell power, -7 % of a monster hit turned away} | The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. {if equipped: +2 Health, -1 spell power} | Hand Axe of Vigor (magic, level 16, weapon): 3–9 damage, +7 Health {if equipped: -0.5 damage, +3 Health, -5 mana} | Amulet of Fortune (magic, level 13, amulet): +13% chance of magic or better gear | Old Boots (rare, level 13, boots): +2% dodge, +1 spell power, +3% crit chance {if equipped: +1 spell power} | Lucky Jerkin (rare, level 13, chest): +5 Health, +3% crit chance, +1 spell power {if equipped: +1 Health, +1 spell power} | Tome (normal, level 13, offhand): +10% spell damage, +1 spell power {if equipped: -1 armor, -7 % of a monster hit turned away} | Boots (normal, level 13, boots): +2% dodge | Bow of Precision (magic, level 9, weapon): 3–6 damage, two-handed, Shoots anything in sight up to 5 tiles away, +3% crit chance {if equipped: -2 damage, -4 Health, -1 armor, -5 mana, -1 spell power, -7 % of a monster hit turned away} | Short Sword of Vigor (magic, level 9, weapon): 4–6 damage, +6 Health {if equipped: -1.5 damage, +2 Health, -5 mana} | Tome of Embers (magic, level 8, offhand): +10% spell damage, +2 spell power {if equipped: -1 armor, +1 spell power, -7 % of a monster hit turned away} | Gloves (normal, level 6, gloves): +2% crit chance {if equipped: -1 spell power} | Grim Gloves (rare, level 3, gloves): +2% crit chance, +3% dodge, +3 mana {if equipped: +3 mana, -1 spell power} (and 10 more, lower level)
BANNER: New class: Mage - Set up your classes at the training hall.
Millbrook | Biscuit | 387 gold | Character level 16 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Pilgrim says: "I was praying at my shrine down in Greyvein, in the old abbey under the mine, when the dead in the catacombs got up and stood around it. Just stood there, staring. I ran, which I'm not proud of. Would you go and check on it, and say a prayer there for me? My knees won't make that trip twice."
Message: New quest: The Lost Pilgrim.
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (2 pieces, at the gear stand). Then get Auto with a Trail map from Tobin's workshop (Adventuring tab). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 16 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 36

```text
/home/user/gamerquest/tools/petgamer/play "wear Amulet of Fortune; wear The Captain's Tricorn; wear Lucky Jerkin; wear Old Boots; go Training hall; press Classes; look"
```

```text
Call 36 of 90, run 4 of 150, about 0.4 hours played
You equip Amulet of Fortune.
You equip The Captain's Tricorn instead of Iron Leather Cap.
You equip Lucky Jerkin instead of Jerkin.
You equip Old Boots.
Training hall | Character level 16 | 2 talent points to spend | 387 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 16 | Slot 1 | Warrior 20 | ✕ | Slot 2 | Mage 1 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 2 | Classes | Adventurer 16POINTS | always | Warrior 20POINTS | slot 1 | Mage 1POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 20 | 121 of 153 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +1 Health · next point at level 22 | Armor · first point at level 37 | Weapon damage · first point at level 25 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 5–12 (130% of your weapon's 4–9) | War Cry ON YOUR BAR 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 3 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 16 [3] Slot 1 Warrior 20 [4] ✕ [5] Slot 2 Mage 1 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds 2 [10] Adventurer 16POINTS always [11] Warrior 20POINTS slot 1* [12] Mage 1POINTS slot 2 [13] Take Warrior out
```

### 37

```text
/home/user/gamerquest/tools/petgamer/play "press Talents and builds; press Warrior; press + (Thick Skin); press + (Thick Skin); press Ability bar; look"
```

```text
Call 37 of 90, run 4 of 150, about 0.4 hours played
Training hall | Character level 16 | 387 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 16 | Slot 1 | Warrior 20 | ✕ | Slot 2 | Mage 1 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Throw Rock | 2 mp | ✕ | 2 | Bandage | 3 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | 1 Throw Rock 2 mp | 2 Bandage 3 mp | 4 Catch Breath 0 mp | Warrior | 3 Iron Strike 4 mp | 5 War Cry 4 mp | Mage | + Magic Missile 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Sturdy comes free with it: +1 armor.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 16 [3] Slot 1 Warrior 20 [4] ✕ [5] Slot 2 Mage 1 [6] ✕ [7] Classes [8] Ability bar* [9] Talents and builds [10] ✕ [11] ✕ [12] ✕ [13] ✕ [14] ✕ [15] 1 Throw Rock 2 mp [16] 2 Bandage 3 mp [17] 4 Catch Breath 0 mp [18] 3 Iron Strike 4 mp [19] 5 War Cry 4 mp [20] + Magic Missile 3 mp
```

### 38

```text
/home/user/gamerquest/tools/petgamer/play "press 10; press Magic Missile; key Escape; go Workshop; press Adventuring; look"
```

```text
Call 38 of 90, run 4 of 150, about 0.4 hours played
Workshop | 387 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 1 | Around town 1 | Your cottage 1 | Built 0 | Trail map | Auto: hold F or the Auto button and you explore and fight by yourself until you let go. | 4 Timber, 300 gold (you have 16 Timber, 387 gold) | Build it | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 0 Ore, 387 gold) | Ore comes from Greyvein Mine. | Build it | ↓ After the trail map | Practice dummy | Auto uses the abilities on your bar. Reorder them or switch any off in the Menu. | Needs the trail map first. | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | Needs the trail map first. | Waymarkers | Idle mode: tap Auto once and it plays the whole dungeon by itself, stairs and all, and walks you home at the end. | Needs the trail map first. | Tobin has 2 more ideas here for later, starting with supplies from Greyvein Mine. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 1* [4] Around town 1 [5] Your cottage 1 [6] Built 0 [7] Build it (Trail map) (greyed: Build it)
```

### 39

```text
/home/user/gamerquest/tools/petgamer/play "press 7; key Escape; key Escape; go Dungeons; press Set out (Greyvein); look"
```

```text
Call 39 of 90, run 4 of 150, about 0.4 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Dungeons | 87 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay 38% XP · 3 floors · cleared 2× · drops Scrap | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood1 JOB HERE | Set out | Levels 6-16, your level · 4 floors · cleared 1× · drops Timber (you have 12) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein MineNEXT2 JOBS HERE | Set out | Levels 16-26, your level · 5 floors · not cleared yet · drops Ore | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | LATER | Thornwick Grove | Clear Greyvein Mine first | Levels 26-37 · 12 floors · drops Heartwood | The Underways | Clear Thornwick Grove first | Levels 34-44 · 15 floors · drops Contraband | Cinderdeep | Clear The Underways first | Levels 42-54 · 21 floors · drops Cinderstone | The Ashen Bastion | Clear Cinderdeep first | Levels 52-62 · 21 floors · drops Steel | Sallow Fen | Clear The Ashen Bastion first | Levels 59-72 · 28 floors · drops Peat | Galecrown Spire | Clear Sallow ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood1 JOB HERE) [4] Set out (Greyvein MineNEXT2 JOBS HERE)
```

### 40

```text
/home/user/gamerquest/tools/petgamer/play "press 4; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 40 of 90, run 5 of 150, about 0.5 hours played
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Jerkin of Embers, Tome, Bitter Ring, Hand Axe of the Fox.
Floor explored, 15 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Sturdy Buckler, Greataxe of the Mind.
Floor explored, 13 kills, 2 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Jerkin.
Health 60 / 60 | Mana 18 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
No enemies in sight.
Log: You pick up the Half-Finished Map. / You hand over the Half-Finished Map. Nervous Cartographer: "Oh, thank goodness. Most of it's even still readable. Take this, you've earned it." / Helped the Nervous Cartographer done. Hand it in at the job board. / You pick up 6 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Ready for turn-in | Helped the Nervous Cartographer Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Magic Missile 3 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 3 kills [9] 5 War Cry 4 mp [10] H 7 [11] M 0 [12] T 1 [13] B Bag 7 [14] Spc Wait [15] Enter Descend
```

### 41

```text
/home/user/gamerquest/tools/petgamer/play "say Greyvein was a wall last time (slingers killed me twice with no potions). This time I came in at Warrior 20 with 7 potions and floor 3 did not scratch me. Doing quests and the Job board first is the difference.; key Enter; fight; key Enter; fight; key Enter; look"
```

```text
Call 41 of 90, run 5 of 150, about 0.5 hours played
Noted.
You stop: Health is low (22 of 60), no Health Potions left, enemies in sight. "fight" again carries on. Gear found: Amulet of Vigor.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 22 / 60 | Mana 2 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: skeleton
Log: You drink a Health Potion. It doesn't take a turn. / You hit Bilegrin the Skeleton for 1. Its armor stopped 5. / Bilegrin the Skeleton hits you for 10. / You hit Bilegrin the Skeleton for 1. Its armor stopped 5. / Bilegrin the Skeleton hits you for 8. / You hit Bilegrin the Skeleton for 1. Its armor stopped 5. / Bilegrin the Skeleton hits you for 7. / You drink a Health Potion. It doesn't take a turn. / You hit Bilegrin the Skeleton for 1. Its armor stopped 6. / Bilegrin the Skeleton hits you for 6. / You hit Bilegrin the Skeleton for 1. Its armor stopped 8. / Bilegrin the Skeleton hits you for 7. / You hit Bilegrin the Skeleton for 1. Its armor stopped 6. / Bilegrin the Skeleton hits you for 6.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Ready for turn-in | Helped the Nervous Cartographer Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Magic Missile 3 mp (dimmed: you can't use it right now) [6] 2 Bandage 3 mp (dimmed: you can't use it right now) [7] 3 Iron Strike 4 mp (dimmed: you can't use it right now) [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp (dimmed: you can't use it right now) [10] H 0 [11] M 0 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 8 [14] Spc Wait (greyed: Enter Use)
```

### 42

```text
/home/user/gamerquest/tools/petgamer/play "items"
```

```text
Call 42 of 90, run 5 of 150, about 0.5 hours played
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power | [weapon] Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Lucky Jerkin (rare, level 13, chest): +5 Health, +3% crit chance, +1 spell power | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [gloves] Gloves of Embers (magic, level 8, gloves): +2% crit chance, +1 spell power | [offhand] Sturdy Tome (magic, level 8, offhand): +10% spell damage, +1 spell power, +1 armor | [amulet] Amulet of Fortune (magic, level 13, amulet): +13% chance of magic or better gear | [boots] Old Boots (rare, level 13, boots): +2% dodge, +1 spell power, +3% crit chance
IN YOUR BAG, highest level first: Amulet of Vigor (magic, level 23, amulet): +8 Health {if equipped: +8 Health} | Jerkin (normal, level 21, chest): +7 Health {if equipped: +2 Health, -1 spell power} | Sturdy Buckler (magic, level 20, offhand): +4 armor {if equipped: +3 armor, -1 spell power, +15 % of a monster hit turned away} | Greataxe of the Mind (magic, level 18, weapon): 5–15 damage, two-handed, +3 mana {if equipped: +3.5 damage, -4 Health, -1 armor, -2 mana, -1 spell power, -6 % of a monster hit turned away} | Jerkin of Embers (magic, level 16, chest): +6 Health, +1 spell power {if equipped: +1 Health} | Tome (normal, level 16, offhand): +10% spell damage, +1 spell power {if equipped: -1 armor, -6 % of a monster hit turned away} | Bitter Ring (rare, level 16, ring): +3 mana, +13% gold found {if equipped: +3 mana} | Hand Axe of the Fox (magic, level 16, weapon): 3–9 damage, +3% dodge {if equipped: -0.5 damage, -4 Health, -5 mana}
Health 22 / 60 | Mana 2 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: skeleton
Log: Bilegrin the Skeleton hits you for 7. / You hit Bilegrin the Skeleton for 1. Its armor stopped 6. / Bilegrin the Skeleton hits you for 6.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Ready for turn-in | Helped the Nervous Cartographer Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Magic Missile 3 mp (dimmed: you can't use it right now) [6] 2 Bandage 3 mp (dimmed: you can't use it right now) [7] 3 Iron Strike 4 mp (dimmed: you can't use it right now) [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp (dimmed: you can't use it right now) [10] H 0 [11] M 0 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 8 [14] Spc Wait (greyed: Enter Use)
```

### 43

```text
/home/user/gamerquest/tools/petgamer/play "wear Greataxe of the Mind; wear Amulet of Vigor; fight; look"
```

```text
Call 43 of 90, run 5 of 150, about 0.5 hours played
You equip Greataxe of the Mind instead of Chief's Cleaver. It needs both hands, so Sturdy Tome has come off.
You equip Amulet of Vigor instead of Amulet of Fortune.
The run is over: 52 kills in all.
You fell | A Ghoul got you | On floor 4 of 5 | Lost all items and gold found this run | Kept 318 experience gained this run | The Lost Pilgrim done. Report back to the Pilgrim in Millbrook. | Helped the Nervous Cartographer done. Hand it in at the job board. | Back to town
BUTTONS: [1] Back to town
```

### 44

```text
/home/user/gamerquest/tools/petgamer/play "say Fell to a ghoul on floor 4, after a named skeleton (Bilegrin, armor) ate both my last potions. My fight command only said The run is over: 52 kills, and I had to look to learn I died.; press 1; go Pilgrim; go Job board; press Hand in; items; look"
```

```text
Call 44 of 90, run 5 of 150, about 0.5 hours played
Noted.
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power | [weapon] Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Lucky Jerkin (rare, level 13, chest): +5 Health, +3% crit chance, +1 spell power | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [gloves] Gloves of Embers (magic, level 8, gloves): +2% crit chance, +1 spell power | [offhand] Sturdy Tome (magic, level 8, offhand): +10% spell damage, +1 spell power, +1 armor | [amulet] Amulet of Fortune (magic, level 13, amulet): +13% chance of magic or better gear | [boots] Old Boots (rare, level 13, boots): +2% dodge, +1 spell power, +3% crit chance
IN YOUR STASH, highest level first: Leather Cap of Embers (magic, level 18, helmet): +4 Health, +2 spell power {if equipped: +2 spell power} | Maul of the Mind (magic, level 18, weapon): 9–11 damage, two-handed, +3 mana {if equipped: +3.5 damage, -4 Health, -1 armor, -2 mana, -1 spell power, -6 % of a monster hit turned away} | Hand Axe of Vigor (magic, level 16, weapon): 3–9 damage, +7 Health {if equipped: -0.5 damage, +3 Health, -5 mana} | Leather Cap of the Mind (magic, level 15, helmet): +3 Health, +3 mana {if equipped: -1 Health, +3 mana} | Tome (normal, level 13, offhand): +10% spell damage, +1 spell power {if equipped: -1 armor, -6 % of a monster hit turned away} | Boots (normal, level 13, boots): +2% dodge {if equipped: -1 spell power} | Bow of Precision (magic, level 9, weapon): 3–6 damage, two-handed, Shoots anything in sight up to 5 tiles away, +3% crit chance {if equipped: -2 damage, -4 Health, -1 armor, -5 mana, -1 spell power, -6 % of a monster hit turned away} | Short Sword of Vigor (magic, level 9, weapon): 4–6 damage, +6 Health {if equipped: -1.5 damage, +2 Health, -5 mana} | Tome of Embers (magic, level 8, offhand): +10% spell damage, +2 spell power {if equipped: -1 armor, +1 spell power, -6 % of a monster hit turned away} | Gloves (normal, level 6, gloves): +2% crit chance {if equipped: -1 spell power} | Grim Gloves (rare, level 3, gloves): +2% crit chance, +3% dodge, +3 mana {if equipped: +3 mana, -1 spell power} | Jerkin (normal, level 3, chest): +4 Health {if equipped: -1 Health, -1 spell power} (and 10 more, lower level)
BANNER: New class: Priest - Set up your classes at the training hall.
Job board | 127 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Helped the Nervous Cartographer | Handed in | Special | UNDERWAY | The Greyvein Dig MAIN | The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Reward: 180 gold, 245 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Wolf Cull | Lately the wolves have gotten bold enough to come right up to the fences at night. Kill 13 Wolves in the Briarwood. | Reward: 110 XP, 30 gold | Take it | BIG JOB | Clear the Road | The merchants want the road open by market day. Clear the Briarwood. | Reward: 210 XP, 50 gold | Taken | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Nervous Cartographer: 40 gold, 155 XP. Warrior reaches level 22! Mage reaches level 7!
BUTTONS: [1] Leave Esc [2] Goblin Warren! [3] Briarwood!* [4] Greyvein Mine! [5] Take it (Wolf Cull)
```

### 45

```text
/home/user/gamerquest/tools/petgamer/play "press Take it; key Escape; go Training hall; press Classes; press ✕ (Slot 2); look"
```

```text
Call 45 of 90, run 5 of 150, about 0.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 18 | 1 talent point to spend | 127 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 18 | Slot 1 | Warrior 22 | ✕ | Slot 2 | Mage 7 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Classes | Adventurer 18POINTS | always | Warrior 22POINTS | slot 1 | Mage 7POINTS | slot 2 | Priest 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 22 | 56 of 185 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +2 Health · next point at level 37 | Armor · first point at level 37 | Weapon damage · first point at level 25 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 5–12 (130% of your weapon's 4–9) | War Cry ON YOUR BAR 4 mana · 10 turn cooldown | Every enemy you can see within 3 til ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 18 [3] Slot 1 Warrior 22 [4] ✕ [5] Slot 2 Mage 7 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds 1 [10] Adventurer 18POINTS always [11] Warrior 22POINTS slot 1* [12] Mage 7POINTS slot 2 [13] Priest 1 [14] Take Warrior out
```

### 46

```text
/home/user/gamerquest/tools/petgamer/play "press 6; press Priest; look"
```

```text
Call 46 of 90, run 5 of 150, about 0.5 hours played
Training hall | Character level 18 | 1 talent point to spend | 127 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 18 | Slot 1 | Warrior 22 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar 1 | Talents and builds 1 | Classes | Adventurer 18POINTS1 FOR YOUR BAR | always | Warrior 22POINTS | slot 1 | Mage 7 | Priest 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Priest in slot 2 | Priest 1 | 0 of 25 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | Mana · first point at level 16 | Spell power · first point at level 61 | Mend 5 mana · no cooldown | Heal 8 Health, plus your spell power. | Heals 8 | STILL TO COME | Blessing at level 10 | Guardian Spirit at level 25 | Radiance at level 40 | Consecrate from a quest
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 18 [3] Slot 1 Warrior 22 [4] ✕ [5] Classes* [6] Ability bar 1 [7] Talents and builds 1 [8] Adventurer 18POINTS1 FOR YOUR BAR always [9] Warrior 22POINTS slot 1 [10] Mage 7 [11] Priest 1* [12] Put Priest in slot 2
```

### 47

```text
/home/user/gamerquest/tools/petgamer/play "press 12; press Ability bar; look"
```

```text
Call 47 of 90, run 5 of 150, about 0.5 hours played
Training hall | Character level 18 | 1 talent point to spend | 127 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 18 | Slot 1 | Warrior 22 | ✕ | Slot 2 | Priest 1 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Bandage | 3 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | 2 Bandage 3 mp | 4 Catch Breath 0 mp | Warrior | 3 Iron Strike 4 mp | 5 War Cry 4 mp | Priest | 1 Mend 5 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 18 [3] Slot 1 Warrior 22 [4] ✕ [5] Slot 2 Priest 1 [6] ✕ [7] Classes [8] Ability bar* [9] Talents and builds 1 [10] ✕ [11] ✕ [12] ✕ [13] ✕ [14] ✕ [15] + Throw Rock 2 mp [16] 2 Bandage 3 mp [17] 4 Catch Breath 0 mp [18] 3 Iron Strike 4 mp [19] 5 War Cry 4 mp [20] 1 Mend 5 mp
```

### 48

```text
/home/user/gamerquest/tools/petgamer/play "press Talents and builds; press Warrior; press + (Battle Rhythm); key Escape; wear Amulet of Vigor; go Dungeons; press 4; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 48 of 90, run 5 of 150, about 0.5 hours played
You have no "Amulet of Vigor" to equip.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 127 gold | Character level 18 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: save up for the forge, so the smith can make you gear. Tobin needs 600 gold (you have 127). Then you can afford a Herb Garden for your fields, and it grows Health Potions while you're out. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 12 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 49

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 4; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 49 of 90, run 6 of 150, about 0.5 hours played
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Old Maul, Maul of the Mind, Chain Shirt.
Floor explored, 18 kills, 1 Health Potion drunk, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Precision, Ring of the Scholar, Gloves, Old Tome, Gloves of the Mind.
Floor explored, 10 kills. You stand on the stairs (key Enter uses it). Gear found: Boots.
Guard 2 | Health 42 / 61 | Mana 16 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
No enemies in sight.
Log: You hit the Skeleton for 9. / Your Guard soaks up the Skeleton's hit. / You hit the Skeleton for 5. / The Skeleton dies. (+7 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Helped the Trapped Miner Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 6 [11] M 2 [12] T 2 [13] B Bag 9 [14] Spc Wait [15] Enter Descend
```

### 50

```text
/home/user/gamerquest/tools/petgamer/play "key t; look"
```

```text
Call 50 of 90, run 6 of 150, about 0.6 hours played
Guard 2 | Health 42 / 61 | Mana 16 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: F Auto Mode On Careful 1 Mend 5 mp 2 Bandage 3 mp 3 Iron Strike 4 mp 4 Catch Breath 0 mp 5 War Cry 4 mp H 6 M 2 T 1 B Bag 9 Spc Wait Enter Descend
Supplies: 12 Timber, 5 Ore
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 6 [11] M 2 [12] T 1 [13] B Bag 9 [14] Spc Wait [15] Enter Descend
```

### 51

```text
/home/user/gamerquest/tools/petgamer/play "say Read an Escape Scroll on floor 3 to bank the Ore, something I never used well last time. After it the town screen still showed my dungeon bar and Enter Descend at the bottom, which looked broken.; items; look"
```

```text
Call 51 of 90, run 6 of 150, about 0.6 hours played
Noted.
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power | [weapon] Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Lucky Jerkin (rare, level 13, chest): +5 Health, +3% crit chance, +1 spell power | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [gloves] Gloves of Embers (magic, level 8, gloves): +2% crit chance, +1 spell power | [offhand] Sturdy Tome (magic, level 8, offhand): +10% spell damage, +1 spell power, +1 armor | [amulet] Amulet of Fortune (magic, level 13, amulet): +13% chance of magic or better gear | [boots] Old Boots (rare, level 13, boots): +2% dodge, +1 spell power, +3% crit chance
IN YOUR STASH, highest level first: Boots (normal, level 21, boots): +2% dodge {if equipped: -1 spell power} | Ring of the Scholar (magic, level 20, ring): +5% XP earned | Leather Cap of Embers (magic, level 18, helmet): +4 Health, +2 spell power {if equipped: +2 spell power} | Maul of the Mind (magic, level 18, weapon): 9–11 damage, two-handed, +3 mana {if equipped: +3.5 damage, -4 Health, -1 armor, -2 mana, -1 spell power, -6 % of a monster hit turned away} | Greataxe of Precision (magic, level 18, weapon): 5–15 damage, two-handed, +3% crit chance {if equipped: +3.5 damage, -4 Health, -1 armor, -5 mana, -1 spell power, -6 % of a monster hit turned away} | Gloves (normal, level 18, gloves): +2% crit chance {if equipped: -1 spell power} | Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge {if equipped: +7 Health, -1 armor, +2 spell power, -6 % of a monster hit turned away} | Gloves of the Mind (magic, level 18, gloves): +2% crit chance, +3 mana {if equipped: +3 mana, -1 spell power} | Hand Axe of Vigor (magic, level 16, weapon): 3–9 damage, +7 Health {if equipped: -0.5 damage, +3 Health, -5 mana} | Old Maul (rare, level 16, weapon): 8–10 damage, two-handed, +3% dodge, +3 mana {if equipped: +2.5 damage, -4 Health, -1 armor, -2 mana, -1 spell power, -6 % of a monster hit turned away} | Chain Shirt (normal, level 16, chest): +2 armor {if equipped: -5 Health, +2 armor, -1 spell power, +11 % of a monster hit turned away} | Leather Cap of the Mind (magic, level 15, helmet): +3 Health, +3 mana {if equipped: -1 Health, +3 mana} | Tome (normal, level 13, offhand): +10% spell damage, +1 spell power {if equipped: -1 armor, -6 % of a monster hit turned away} | Boots (normal, level 13, boots): +2% dodge {if equipped: -1 spell power} | Jerkin (normal, level 3, chest): +4 Health {if equipped: -1 Health, -1 spell power} (and 16 more, lower level)
Back in town | Reached floor 3 · 41 kills · 197 XP earned (kept) | Banked 74 gold, 5 Ore and brought home 9 items (see your cottage). | Lowest Health: 23 of 61 · 3 potions used | Helped the Trapped Miner done. Hand it in at the job board. | Played by hand: monsters dropped supplies 15% more often this run. | Old Maul | Maul of the Mind | Chain Shirt | Greataxe of Precision | Ring of the Scholar | Gloves | Old Tome | Gloves of the Mind | Boots | Back to town
BUTTONS: [1] Back to town
```

### 52

```text
/home/user/gamerquest/tools/petgamer/play "press 1; wear Old Tome; wear Chain Shirt; go Job board; press Hand in; key Escape; go Dungeons; press 4; fight; key Enter; fight; key Enter; fight; key t"
```

```text
Call 52 of 90, run 7 of 150, about 0.6 hours played
You equip Old Tome instead of Sturdy Tome.
You equip Chain Shirt instead of Lucky Jerkin.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Staff of Embers.
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Sharp Maul.
Floor explored, 10 kills. You stand on the stairs (key Enter uses it). Gear found: Boots.
Guard 4 | Health 39 / 64 | Mana 14 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: F Auto Mode On Careful 1 Mend 5 mp 2 Bandage 3 mp 3 Iron Strike 4 mp 4 Catch Breath 0 mp 5 War Cry 4 mp H 4 M 4 T 2 B Bag 3 Spc Wait Enter Descend
Supplies: 12 Timber, 6 Ore
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 4 [11] M 4 [12] T 2 [13] B Bag 3 [14] Spc Wait [15] Enter Descend
```

### 53

```text
/home/user/gamerquest/tools/petgamer/play "key Enter; look; go Workshop; press Adventuring; more"
```

```text
Call 53 of 90, run 7 of 150, about 0.6 hours played
That was all of it.
Workshop | 301 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town 1 | Your cottage 1 | Built 1 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 6 Ore, 301 gold) | Build it | Practice dummy | Auto uses the abilities on your bar. Reorder them or switch any off in the Menu. | 8 Timber, 400 gold (you have 12 Timber, 301 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 12 Timber, 301 gold) | Build it | Waymarkers | Idle mode: tap Auto once and it plays the whole dungeon by itself, stairs and all, and walks you home at the end. | 12 Ore, 900 gold (you have 6 Ore, 301 gold) | Build it | Tobin has 2 more ideas here for later, starting with supplies from Greyvein Mine. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring* [4] Around town 1 [5] Your cottage 1 [6] Built 1 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 54

```text
/home/user/gamerquest/tools/petgamer/play "press Your cottage; more; key Escape; go Trader; look"
```

```text
Call 54 of 90, run 7 of 150, about 0.6 hours played
That was all of it.
Millbrook | Biscuit | 301 gold | Character level 20 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Trader says: "With their Captain gone, the carts are rolling on the forest road again. Prices went right back up, of course."
Places: Dungeons, Market, Job board (?), Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: save up for the forge, so the smith can make you gear. Tobin needs 600 gold (you have 301). Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 12 Timber, 6 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 55

```text
/home/user/gamerquest/tools/petgamer/play "go Workshop; press Your cottage"
```

```text
Call 55 of 90, run 7 of 150, about 0.6 hours played
Workshop | 301 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town 1 | Your cottage 1 | Built 1 | Loot bucket | A big bucket to tip your stash into. Filter it by slot and rarity, and sell what's left showing in one go. It also sorts your stash and Saved items by level, slot or rarity. | 12 Timber, 300 gold (you have 12 Timber, 301 gold) | Build it | Order bell | A bell wired to Peg's counter. Ring it as you get home and she tops your potions and scrolls back up to what you carry, out of your gold. | Needs the switchboard first. | Pet sitter | A clockwork sitter for the pet house. Each trip home it brushes every pet and feeds any that are getting unhappy, from your supplies. | Needs the switchboard first. | Clockwork rod | A rod on a spring that casts a line in the pond while you're away, and hands in the Fisher's challenge when it's done. | Needs the switchboard first. | Tobin has 25 more ideas here for later, starting with supplies from Greyvein Mine. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring [4] Around town 1 [5] Your cottage 1* [6] Built 1 [7] Build it (Loot bucket)
```

### 56

```text
/home/user/gamerquest/tools/petgamer/play "say Loot bucket the moment I could, 12 Timber and 300 gold: last time I learned it pays for everything. It is still a great feeling to have exactly enough.; press 7; key Escape; key Escape; go Job board; press Hand in; key Escape; go Your cottage; go Loot bucket; look"
```

```text
Call 56 of 90, run 7 of 150, about 0.6 hours played
Noted.
Loot bucket · 34 in your stash | 41 gold | Leave Esc | Sell what's showing | 32 items for 293g · 2 left out | Not selling 2 pieces better than what you've got on. Click one to change that. | 9 plain, 19 magic, 4 rare | Sell all 32 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Any rarity | Plain | Magic | Rare | Sort | Newest | Item level | Slot | Rarity | 21 | 18 | 16 | 13 | 8 | 21 | 18 | 18 | 20 | 18 | 16 | 16 | 3 | 6 | 18 | 18 | 16 | 13 | 13 | 15 | 9 | 9 | 6 | 6 | 3 | 6 | 8 | 3 | 1 | 1 | 6 | 8 | 3 | 3
BUTTONS: [1] Leave Esc [2] Sell all 32 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Any rarity* [12] Plain [13] Magic [14] Rare [15] Newest* [16] Item level [17] Slot [18] Rarity [19] 21 [20] 18 [21] 16 [22] 13 [23] 8 [24] 21 [25] 18 [26] 18 [27] 20 [28] 18 [29] 16 [30] 16 [31] 3 [32] 6 [33] 18 [34] 18 [35] 16 [36] 13 [37] 13 [38] 15 [39] 9 [40] 9 [41] 6 [42] 6 [43] 3 [44] 6 [45] 8 [46] 3 [47] 1 [48] 1 [49] 6 [50] 8 [51] 3 [52] 3
```

### 57

```text
/home/user/gamerquest/tools/petgamer/play "press Sell all; press Yes; key Escape; items; look"
```

```text
Call 57 of 90, run 7 of 150, about 0.6 hours played
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power | [weapon] Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Chain Shirt (normal, level 16, chest): +2 armor | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [gloves] Gloves of Embers (magic, level 8, gloves): +2% crit chance, +1 spell power | [offhand] Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge | [amulet] Amulet of Fortune (magic, level 13, amulet): +13% chance of magic or better gear | [boots] Old Boots (rare, level 13, boots): +2% dodge, +1 spell power, +3% crit chance
IN YOUR STASH, highest level first: Ring of the Scholar (magic, level 20, ring): +5% XP earned | Gloves of the Mind (magic, level 18, gloves): +2% crit chance, +3 mana {if equipped: +3 mana, -1 spell power}
Millbrook | Biscuit | 334 gold | Character level 21 | 1 talent point to spend at the Training hall | Menu O | Save slots
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 6 Ore
BUTTONS: [1] Menu O
```

### 58

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Training hall; press Talents and builds; press Warrior; press + (Battle Rhythm); key Escape; wear Ring of the Scholar; go Dungeons; press 4; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 58 of 90, run 8 of 150, about 0.7 hours played
You equip Ring of the Scholar.
Floor explored, 11 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Bow of Embers, Sturdy Tome.
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Amulet of Vigor, Boots, Hollow Leather Cap, Mace of Vigor.
Floor explored, 19 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of Embers, Sharp Mace, Amulet of Precision, Maul of Embers, Hollow Mace.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of Fortune, Tome of Vigor.
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Guard 4 | Health 50 / 64 | Mana 12 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
No enemies in sight.
Log: The Skeleton hits you for 5. / You hit the Skeleton for 7. / The Skeleton dies. (+8 XP) / You pick up 8 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Helped the Limping Sellsword Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 7 [11] M 5 [12] T 4 [13] B Bag 13 [14] Spc Wait [15] Enter Descend
```

### 59

```text
/home/user/gamerquest/tools/petgamer/play "key Enter; fight; look"
```

```text
Call 59 of 90, run 8 of 150, about 0.7 hours played
Floor explored, 11 kills. You stand on the way home (key Enter uses it). Gear found: Mace of Embers, Gloves of the Long Grudge, Hedge Knight's Buckler, Old Gloves, Amulet of Vigor.
Guard 5 | Health 47 / 64 | Mana 13 / 18 | Greyvein Mine · floor 5 / 5 | Menu O
No enemies in sight.
Log: You hit the Skeleton for 10. / The Skeleton dies. (+9 XP) / You find Hedge Knight's Buckler (unique). / The way home. Press Enter to leave with your loot. / You find Old Gloves (rare). / Your Guard soaks up the Restless Spirit's hit. / You hit the Restless Spirit for 10. / The Restless Spirit dies. (+8 XP) / Priest reaches level 14! / You find Amulet of Vigor (magic). / You pick up a Health Potion. / You pick up 6 gold. / The way home. Press Enter to leave with your loot. / The way home. Press Enter to leave with your loot.
Objectives: Objectives ▾ J | The Greyvein Dig Ready for turn-in | Helped the Limping Sellsword Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 8 [11] M 6 [12] T 4 [13] B Bag 18 [14] Spc Wait [15] Enter Go home
```

### 60

```text
/home/user/gamerquest/tools/petgamer/play "say Cleared Greyvein on my first full go: level 22ish, Warrior and Priest, 8 potions left over. Last time this mine was my nemesis, so this felt like revenge.; key Enter; press 1; go Job board; press Hand in; press Hand in; press Hand in; key Escape; items; look"
```

```text
Call 60 of 90, run 8 of 150, about 0.7 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
BANNER: New: The Old Ridge - Goblins on the ridge, off the east road. Hold it with towers for supplies, even while you're away.
Job board | 786 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | The Greyvein Dig | Handed in | Helped the Limping Sellsword | Handed in | Special | Nothing special on the board right now. | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood | Greyvein Mine! | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Wolf Cull | Lately the wolves have gotten bold enough to come right up to the fences at night. Kill 13 Wolves in the Briarwood. 0 / 13 | Reward: 110 XP, 30 gold | Taken | BIG JOB | Clear the Road | The merchants want the road open by market day. Clear the Briarwood. | Reward: 210 XP, 50 gold | Taken | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Limping Sellsword: 64 gold, 248 XP. Adventurer reaches level 24! Priest reaches level 16!
BUTTONS: [1] Leave Esc [2] Goblin Warren! [3] Briarwood* [4] Greyvein Mine! [5] Thornwick Grove!
```

### 61

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; items; key Escape; look"
```

```text
Call 61 of 90, run 8 of 150, about 0.7 hours played
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power | [weapon] Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Chain Shirt (normal, level 16, chest): +2 armor | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [gloves] Gloves of Embers (magic, level 8, gloves): +2% crit chance, +1 spell power | [offhand] Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge | [amulet] Amulet of Fortune (magic, level 13, amulet): +13% chance of magic or better gear | [boots] Old Boots (rare, level 13, boots): +2% dodge, +1 spell power, +3% crit chance | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Amulet of Vigor (magic, level 28, amulet): +9 Health {if equipped: +9 Health} | Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. {if equipped: +1 damage, -1 spell power} | Hedge Knight's Buckler (unique, level 26, offhand): +3 armor, +4% dodge, There's a dent in it shaped exactly like a goblin. {if equipped: -7 Health, +3 armor, -3 spell power, +13 % of a monster hit turned away} | Ring of Fortune (magic, level 25, ring): +15% chance of magic or better gear {if equipped: -1 spell power}
Millbrook | Biscuit | 1002 gold | Character level 24 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: you have an empty class slot. Put the Mage in it at the training hall. Then save up for the forge, so the smith can make you gear. Tobin needs 8 Timber (you have 0). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 21 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 62

```text
/home/user/gamerquest/tools/petgamer/play "wear Amulet of Vigor; wear Gloves of the Long Grudge; go Workshop; press Adventuring; look"
```

```text
Call 62 of 90, run 8 of 150, about 0.7 hours played
You equip Amulet of Vigor instead of Amulet of Fortune.
You equip Gloves of the Long Grudge instead of Gloves of Embers.
Workshop | 1002 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 2 | Around town 1 | Your cottage | Built 2 | Practice dummy | Auto uses the abilities on your bar. Reorder them or switch any off in the Menu. | 8 Timber, 400 gold (you have 0 Timber, 1002 gold) | Timber comes from The Briarwood. | Build it | Waymarkers | Idle mode: tap Auto once and it plays the whole dungeon by itself, stairs and all, and walks you home at the end. | 12 Ore, 900 gold (you have 21 Ore, 1002 gold) | Build it | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 21 Ore, 1002 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 0 Timber, 1002 gold) | Timber comes from The Briarwood. | Build it | ↓ After the practice dummy or the waymarkers | Tactics board | Give each Auto ability conditions, like only under half Health or only with three enemies in sight. | Needs the practice dummy first. | Signal bell | Repeat: after a clear, Idle heads home and goes straight  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 2* [4] Around town 1 [5] Your cottage [6] Built 2 (greyed: Build it) [7] Build it (Waymarkers) [8] Build it (Travel journal) (greyed: Build it)
```

### 63

```text
/home/user/gamerquest/tools/petgamer/play "say Bought Waymarkers at run 8, about 40 minutes in. Knowing that Idle is the goal made me go straight for Greyvein Ore and the Loot bucket, and it worked beautifully.; press 7; key Escape; key Escape; go Training hall; press Classes; press Mage; press Put Mage in slot 3; look"
```

```text
Call 63 of 90, run 8 of 150, about 0.7 hours played
Noted.
Training hall | Character level 24 | 1 talent point to spend | 102 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 24 | Slot 1 | Warrior 26 | ✕ | Slot 2 | Priest 16 | ✕ | Slot 3 | Mage 7 | ✕ | Classes | Ability bar | Talents and builds 1 | Classes | Adventurer 24POINTS | always | Warrior 26POINTS | slot 1 | Mage 7POINTS | slot 3 | Priest 16POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Mage out | Mage 7 | 24 of 44 XP | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | Spell power · first point at level 31 | Mana · first point at level 23 | Magic Missile Spell 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 12–14 (4–6 base, +5 spell power, +30% spell damage) | STILL TO COME | Arcane Blast Spell at level 10 | Blink at level 25 | Mana Shield at level 40 | Starfall Spell from a quest
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 24 [3] Slot 1 Warrior 26 [4] ✕ [5] Slot 2 Priest 16 [6] ✕ [7] Slot 3 Mage 7 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Adventurer 24POINTS always [13] Warrior 26POINTS slot 1 [14] Mage 7POINTS slot 3* [15] Priest 16POINTS slot 2 [16] Take Mage out
```

### 64

```text
/home/user/gamerquest/tools/petgamer/play "press Ability bar; press Magic Missile; look"
```

```text
Call 64 of 90, run 8 of 150, about 0.7 hours played
Training hall | Character level 24 | 1 talent point to spend | 102 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 24 | Slot 1 | Warrior 26 | ✕ | Slot 2 | Priest 16 | ✕ | Slot 3 | Mage 7 | ✕ | Classes | Ability bar | Talents and builds 1 | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Bandage | 3 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | 2 Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | 5 War Cry 4 mp | + Charge 5 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | Mage | + Magic Missile 3 mp | Your bar's full. Take something off with its ✕ first, or drag Magic Missile onto the one you want to swap out.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 24 [3] Slot 1 Warrior 26 [4] ✕ [5] Slot 2 Priest 16 [6] ✕ [7] Slot 3 Mage 7 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] 2 Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] 5 War Cry 4 mp [23] + Charge 5 mp [24] 1 Mend 5 mp [25] + Blessing 5 mp [26] + Magic Missile 3 mp
```

### 65

```text
/home/user/gamerquest/tools/petgamer/play "press 13; press Magic Missile; press Talents and builds; press Priest; press +; key Escape; go Dungeons; press 3; idle"
```

```text
Call 65 of 90, run 9 of 150, about 0.7 hours played
The run is over: 58 kills in all.
Dungeon cleared | Reached floor 4 · 58 kills · 141 XP earned (kept) | Banked 118 gold, 13 Timber and brought home 10 items (see your cottage). | Lowest Health: 11 of 74 | Wolf Cull done. Hand it in at the job board. | Brought home the Scattered Coin Purse done. Hand it in at the job board. | Clear the Road done. Hand it in at the job board. | Amulet of the Mind | Tome | Gloves of Embers | Leather Cap | Iron Maul | Greataxe of the Mind | Staff | Iron Chain Shirt | Tome of the Mind | Short Sword of the Mind | Back to town
BUTTONS: [1] Back to town
```

### 66

```text
/home/user/gamerquest/tools/petgamer/play "say First Idle run won, but I finished on 11 of 74 Health in a level 6 to 16 wood because Auto swings without Mend until the Practice dummy and drinks nothing without the Potion belt. I remembered that; a new player might not.; press 1; go Job board; press Hand in; press Hand in; press Hand in; key Escape; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; go Workshop; press Adventuring; look"
```

```text
Call 66 of 90, run 9 of 150, about 0.7 hours played
Noted.
Workshop | 443 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 2 | Around town 1 | Your cottage | Built 3 | Practice dummy | Auto uses the abilities on your bar. Reorder them or switch any off in the Menu. | 8 Timber, 400 gold (you have 13 Timber, 443 gold) | Build it | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 9 Ore, 443 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 13 Timber, 443 gold) | Build it | Signal bell | Repeat: after a clear, Idle heads home and goes straight back into the same dungeon. | 30 Heartwood, 10 Planks, 1800 gold (you have 0 Heartwood, 0 Planks, 443 gold) | Heartwood comes from Thornwick Grove. Planks come from the Sawmill. | Build it | ↓ After the practice dummy | Tactics board | Give each Auto ability conditions, like only under half Health or only with three enemies in sight. | Needs the practice dummy first. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 2* [4] Around town 1 [5] Your cottage [6] Built 3 [7] Build it (Practice dummy) (greyed: Build it) [8] Build it (Potion belt) (greyed: Build it)
```

### 67

```text
/home/user/gamerquest/tools/petgamer/play "press 7; key Escape; key Escape; key O; look"
```

```text
Call 67 of 90, run 9 of 150, about 0.7 hours played
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Potion belt (Auto drinks potions and reads Escape Scrolls at the Health and mana you choose), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Signal bell (Repeat).
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On* [6] Careful [7] Idle [8] Off [9] Off [10] On* [11] Choose abilities
```

### 68

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Job board; press Greyvein; look"
```

```text
Call 68 of 90, run 9 of 150, about 0.7 hours played
Job board | 43 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Special | Nothing special on the board right now. | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Spider Season | The washerwoman found one in her basket. Now she wants all of them gone, everywhere, forever. Kill 12 Tunnel Spiders in Greyvein Mine. | Reward: 200 XP, 50 gold | Take it | BIG JOB | Close the Dig | Something keeps getting the kobolds digging again. Go down and make it stop, again. Clear Greyvein Mine. | Reward: 390 XP, 90 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Goblin Warren! [3] Briarwood! [4] Greyvein Mine!* [5] Thornwick Grove! [6] Take it (Spider Season) [7] Take it (Close the Dig)
```

### 69

```text
/home/user/gamerquest/tools/petgamer/play "press 6; press Close the Dig; key Escape; go Dungeons; press 4; idle; press 1; go Dungeons; press 4; idle; press 1; go Job board; press Hand in; press Hand in; look"
```

```text
Call 69 of 90, run 11 of 150, about 0.8 hours played
The run is over: 65 kills in all.
The run is over: 69 kills in all.
Job board | 499 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Spider Season | Handed in | Helped the Trapped Miner | Handed in | ✓ Close the Dig | Reward: 390 XP, 90 gold | Hand in | ✓ Put down the Foreman | Reward: 279 XP, 72 gold | Hand in | Special | NEW | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Spider Season | The washerwoman found one in her basket. Now she wants all of them gone, everywhere, forever. Kill 15 Tunnel Spiders in Greyvein Mine. | Reward: 200 XP, 50 gold | Take it | BIG JOB | Close the Dig | Something keeps getting the kobolds digging again. Go down and make it stop, again. Clear Greyvein Mine. | Reward: 390 XP, 90 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Trapped Miner: 40 gold, 155 XP. Adventurer reaches level 28! Warrior reaches level 29! Mage reaches level 16!
BUTTONS: [1] Leave Esc [2] Hand in (✓ Close the Dig) [3] Hand in (✓ Put down the Foreman) [4] Take it (The Vigil) [5] Goblin Warren! [6] Briarwood! [7] Greyvein Mine!* [8] Thornwick Grove! [9] Take it (Spider Season) [10] Take it (Close the Dig)
```

### 70

```text
/home/user/gamerquest/tools/petgamer/play "say Job board quests are enormous: one Greyvein job paid 390 XP, about twice a whole dungeon run. Taking them before an Idle run is the best thing I did not do enough last time.; press Hand in; press Hand in; press Take it (Spider Season); press Take it (Close the Dig); key Escape; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; go Workshop; press Adventuring; press Build it (Potion belt); look"
```

```text
Call 70 of 90, run 11 of 150, about 0.8 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Workshop | 1072 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 1 | Around town 2 | Your cottage | Built 4 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 26 Ore, 1072 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 5 Timber, 1072 gold) | Build it | Tactics board | Give each Auto ability conditions, like only under half Health or only with three enemies in sight. | 25 Heartwood, 8 Planks, 1200 gold (you have 0 Heartwood, 0 Planks, 1072 gold) | Heartwood comes from Thornwick Grove. Planks come from the Sawmill. | Build it | Signal bell | Repeat: after a clear, Idle heads home and goes straight back into the same dungeon. | 30 Heartwood, 10 Planks, 1800 gold (you have 0 Heartwood, 0 Planks, 1072 gold) | Heartwood comes from Thornwick Grove. Planks come from the Sawmill. | Build it | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 1* [4] Around town 2 [5] Your cottage [6] Built 4 [7] Build it (Travel journal) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 71

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key Escape; go Dungeons; press 3; idle; press 1; go Workshop; press Adventuring; press Build it (Potion belt); key Escape; key Escape; items; look"
```

```text
Call 71 of 90, run 12 of 150, about 0.8 hours played
The run is over: 59 kills in all.
ON YOU: [ring] Ring of Embers (magic, level 1, ring): +1 spell power | [weapon] Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Chain Shirt (normal, level 16, chest): +2 armor | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [offhand] Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Old Boots (rare, level 13, boots): +2% dodge, +1 spell power, +3% crit chance | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Hedge Knight's Buckler (unique, level 26, offhand): +3 armor, +4% dodge, There's a dent in it shaped exactly like a goblin. {if equipped: -7 Health, +3 armor, -3 spell power, +13 % of a monster hit turned away} | Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. {if equipped: -1 spell power} | Jerkin (normal, level 23, chest): +7 Health {if equipped: +7 Health, -2 armor, -12 % of a monster hit turned away} | Leather Cap of Vigor (magic, level 18, helmet): +11 Health {if equipped: +7 Health} | Leather Cap of Fortune (magic, level 18, helmet): +4 Health, +14% chance of magic or better gear | Mace of Vigor (magic, level 16, weapon): 6–7 damage, +7 Health {if equipped: +3 Health, -5 mana} | Gloves of Embers (magic, level 16, gloves): +2% crit chance, +1 spell power {if equipped: -1 damage, +1 spell power} | Hand Axe of the Fox (magic, level 15, weapon): 3–9 damage, +3% dodge {if equipped: -0.5 damage, -4 Health, -5 mana} | Mudlark Waders (unique, level 13, boots): +2% dodge, +8% gold found, +6% chance of magic or better gear, They leak, but somehow only coins ever get in. {if equipped: -1 spell power} | Sharp Short Sword (magic, level 13, weapon): 4–6 damage, +1 weapon damage {if equipped: -0.5 damage, -4 Health, -5 mana} | Mace of the Mind (magic, level 9, weapon): 5–6 damage, +3 mana {if equipped: -1 damage, -4 Health, -2 mana} | Lucky Chain Shirt (rare, level 6, chest): +2 armor, +1 spell power, +3 mana, +3% dodge {if equipped: +3 mana, +1 spell power} | Ring of the Mind (magic, level 6, ring): +3 mana {if equipped: +3 mana, -1 spell power} (and 2 more, lower level)
Millbrook | Biscuit | 774 gold | Character level 29 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board (?), Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: have Tobin light the forge at his workshop, so you can buy gear (In town tab). Then clear Thornwick Grove (level 26+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 9 Timber, 26 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 72

```text
/home/user/gamerquest/tools/petgamer/play "wear Leather Cap of Vigor; wear Ring of Spite; go Training hall; press Talents and builds; press Warrior; press +; press +; key Escape; go Job board; press Thornwick; look"
```

```text
Call 72 of 90, run 12 of 150, about 0.8 hours played
You equip Leather Cap of Vigor instead of The Captain's Tricorn.
You equip Ring of Spite instead of Ring of Embers.
Job board | 774 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Helped the Hired Porter | Reward: 90 XP, 20 gold | Hand in | Special | NEW | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Bramble Season | The herbalist went up to the grove for mushrooms and came back wearing half a hedge. She'd like the rest of it dealt with. Kill 11 Bramble Crawlers in Thornwick Grove. | Reward: 190 XP, 85 gold | Take it | BIG JOB | Clear Thornwick Grove once and there'll be work clearing it again. | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ Helped the Hired Porter) [3] Take it (The Vigil) [4] Goblin Warren! [5] Briarwood! [6] Greyvein Mine [7] Thornwick Grove!* [8] Take it (Bramble Season)
```

### 73

```text
/home/user/gamerquest/tools/petgamer/play "press 2; press Take it (The Vigil); press Take it (Bramble Season); key Escape; go Dungeons; press 5; idle; press 1; look"
```

```text
Call 73 of 90, run 13 of 150, about 0.8 hours played
The run is over: 132 kills in all.
Millbrook | Biscuit | 794 gold | Character level 29 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board (?), Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 9 Timber, 26 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 74

```text
/home/user/gamerquest/tools/petgamer/play "say Idle runs report only The run is over: 132 kills. I cannot tell a clear from a death without poking around the town. A cleared or fell, plus loot line, would save me calls.; go Job board; look; items"
```

```text
Call 74 of 90, run 13 of 150, about 0.8 hours played
Noted.
ON YOU: [ring] Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. | [weapon] Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Chain Shirt (normal, level 16, chest): +2 armor | [helmet] Leather Cap of Vigor (magic, level 18, helmet): +11 Health | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [offhand] Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Old Boots (rare, level 13, boots): +2% dodge, +1 spell power, +3% crit chance | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Hedge Knight's Buckler (unique, level 26, offhand): +3 armor, +4% dodge, There's a dent in it shaped exactly like a goblin. {if equipped: -7 Health, +3 armor, -3 spell power, +13 % of a monster hit turned away} | Jerkin (normal, level 23, chest): +7 Health {if equipped: +7 Health, -2 armor, -12 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 18, helmet): +4 Health, +14% chance of magic or better gear {if equipped: -7 Health} | The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. {if equipped: -7 Health} | Mace of Vigor (magic, level 16, weapon): 6–7 damage, +7 Health {if equipped: +3 Health, -5 mana} | Gloves of Embers (magic, level 16, gloves): +2% crit chance, +1 spell power {if equipped: -1 damage, +1 spell power} | Hand Axe of the Fox (magic, level 15, weapon): 3–9 damage, +3% dodge {if equipped: -0.5 damage, -4 Health, -5 mana} | Mudlark Waders (unique, level 13, boots): +2% dodge, +8% gold found, +6% chance of magic or better gear, They leak, but somehow only coins ever get in. {if equipped: -1 spell power} | Sharp Short Sword (magic, level 13, weapon): 4–6 damage, +1 weapon damage {if equipped: -0.5 damage, -4 Health, -5 mana} | Mace of the Mind (magic, level 9, weapon): 5–6 damage, +3 mana {if equipped: -1 damage, -4 Health, -2 mana} | Lucky Chain Shirt (rare, level 6, chest): +2 armor, +1 spell power, +3 mana, +3% dodge {if equipped: +3 mana, +1 spell power} | Ring of the Mind (magic, level 6, ring): +3 mana {if equipped: +3 mana} | Ring of Embers (magic, level 1, ring): +1 spell power {if equipped: +1 spell power} (and 2 more, lower level)
Job board | 794 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Bramble Season | Reward: 190 XP, 85 gold | Hand in | ✓ Opened the Iron-Bound Chest | Reward: 150 XP | Hand in | Special | UNDERWAY | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Antlers Down | Something with antlers flattened the trapper's fence, then came back to flatten the new one. Kill 7 Antlered Stags in Thornwick Grove. | Reward: 190 XP, 85 gold | Take it | BIG JOB | Clear Thornwick Grove once and there'll be work clearing it again. | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ Bramble Season) [3] Hand in (✓ Opened the Iron-Bound Chest) [4] Goblin Warren! [5] Briarwood! [6] Greyvein Mine [7] Thornwick Grove!* [8] Take it (Antlers Down)
```

### 75

```text
/home/user/gamerquest/tools/petgamer/play "press 2; press Hand in; press Take it (Antlers Down); press Greyvein; press Take it (Spider Season); press Take it (Close the Dig); key Escape; go Dungeons; press 4; idle; press 1; go Dungeons; press 4; idle; press 1; go Job board; press Hand in; press Hand in; look"
```

```text
Call 75 of 90, run 13 of 150, about 0.8 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Job board | 879 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Bramble Season | Handed in | Opened the Iron-Bound Chest | Handed in | Special | UNDERWAY | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine | Thornwick Grove | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Spider Season | The washerwoman found one in her basket. Now she wants all of them gone, everywhere, forever. Kill 15 Tunnel Spiders in Greyvein Mine. 0 / 15 | Reward: 200 XP, 50 gold | Taken | BIG JOB | Close the Dig | Something keeps getting the kobolds digging again. Go down and make it stop, again. Clear Greyvein Mine. | Reward: 390 XP, 90 gold | Taken | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Opened the Iron-Bound Chest: 150 XP.
BUTTONS: [1] Leave Esc [2] Goblin Warren! [3] Briarwood! [4] Greyvein Mine* [5] Thornwick Grove
```

### 76

```text
/home/user/gamerquest/tools/petgamer/play "say I keep hitting the 16 action limit and failing on Hand in buttons that are not there. That is my pressing, not the game, but two Hand ins in a row on the board is a common trip-up.; key Escape; go Dungeons; press 4; idle; press 1; go Dungeons; press 4; idle; press 1; go Job board; press Hand in; press Hand in; look"
```

```text
Call 76 of 90, run 15 of 150, about 0.9 hours played
Noted.
The run is over: 62 kills in all.
The run is over: 66 kills in all.
Job board | 1284 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Spider Season | Handed in | Brought home the Old Locket | Handed in | ✓ Close the Dig | Reward: 390 XP, 90 gold | Hand in | ✓ Put down the Packleader | Reward: 217 XP, 56 gold | Hand in | Special | UNDERWAY | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Spider Season | The washerwoman found one in her basket. Now she wants all of them gone, everywhere, forever. Kill 11 Tunnel Spiders in Greyvein Mine. | Reward: 200 XP, 50 gold | Take it | BIG JOB | Close the Dig | Something keeps getting the kobolds digging again. Go down and make it stop, again. Clear Greyvein Mine. | Reward: 390 XP, 90 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Brought home the Old Locket: 40 gold, 155 XP. Mage reaches level 22!
BUTTONS: [1] Leave Esc [2] Hand in (✓ Close the Dig) [3] Hand in (✓ Put down the Packleader) [4] Goblin Warren! [5] Briarwood! [6] Greyvein Mine!* [7] Thornwick Grove [8] Take it (Spider Season) [9] Take it (Close the Dig)
```

### 77

```text
/home/user/gamerquest/tools/petgamer/play "press 2; press Hand in; press Take it (Spider Season); press Take it (Close the Dig); key Escape; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; go Workshop; press In town; press Build it (Forge); look"
```

```text
Call 77 of 90, run 15 of 150, about 0.9 hours played
BANNER: New: The forge - The forge behind the market is lit again, and the smith is back. Pay him and he'll bring out something for whichever slot you pick.
Workshop | 1419 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring 1 | Around town 2 | Your cottage | Built 6 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Old oak | Brings the Grove Warden, who teaches the Druid. The quest is in Thornwick Grove. | Bring the old oak back to life. The Grove Warden comes to town to see it. Talk to her there about a job in Thornwick Grove, and a new class. | While it stands: +2% dodge. | 40 Ore, 25 Timber (you have 50 Ore, 1 Timber) | 24 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Card den | Brings Wren, who teaches the Rogue. The quest is in The Underways. | A back room where nobody asks questions. Wren turns up, with a job in the Underways. | While it stands: +10% gold found. | 50 Heartwood, 10 Planks (you have 0 Heartwood, 0 Planks) | Heartwood comes from Thornwick Grove. Planks come from the Sawmill. | Build it | Guild Hall | Brings the town classes. You pay their teachers instead of doing a quest. | T ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1* [3] Adventuring 1 [4] Around town 2 [5] Your cottage [6] Built 6 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Chapel)
```

### 78

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key Escape; go Forge; look"
```

```text
Call 78 of 90, run 15 of 150, about 0.9 hours played
Millbrook | Biscuit | 1419 gold | Character level 32 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Forge says: "The smith's forge is lit again. The smith takes orders at the market, and the Hooded Pyromancer likes the heat. (Your hits do 10% more damage to Burning enemies.)"
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then clear Thornwick Grove (level 26+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 1 Timber, 50 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 79

```text
/home/user/gamerquest/tools/petgamer/play "items; go Market; look"
```

```text
Call 79 of 90, run 15 of 150, about 0.9 hours played
ON YOU: [ring] Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. | [weapon] Chief's Cleaver (unique, level 8, weapon): 4–9 damage, +5 mana, +4 Health, This is the Goblin Chief's own axe. It's still a bit sticky. | [chest] Chain Shirt (normal, level 16, chest): +2 armor | [helmet] Leather Cap of Vigor (magic, level 18, helmet): +11 Health | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [offhand] Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Old Boots (rare, level 13, boots): +2% dodge, +1 spell power, +3% crit chance | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Grim Boots (rare, level 28, boots): +2% dodge, +9 Health, +4 mana {if equipped: +9 Health, +4 mana, -1 spell power} | Hedge Knight's Buckler (unique, level 26, offhand): +3 armor, +4% dodge, There's a dent in it shaped exactly like a goblin. {if equipped: -7 Health, +3 armor, -3 spell power, +13 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -7 Health} | Jerkin (normal, level 23, chest): +7 Health {if equipped: +7 Health, -2 armor, -12 % of a monster hit turned away}
Millbrook | Biscuit | 1419 gold | Character level 32 | 1 talent point to spend at the Training hall | Menu O | Save slots
Message: The market. Walk into a shelf to buy one.
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge, Display stand, Peg, The smith, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 1 Timber, 50 Ore
BUTTONS: [1] Menu O
```

### 80

```text
/home/user/gamerquest/tools/petgamer/play "go The smith; look"
```

```text
Call 80 of 90, run 15 of 150, about 0.9 hours played
Market | 1419 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 26 | Take a chance · 114g | Order one made · 912g | Press a slot to pay, and he brings out something for it, sight unseen. It's always magic or better. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | What you have equipped | Weapon Chief's Cleaver item level 8 | Offhand Old Tome item level 18 | Helmet Leather Cap of Vigor item level 18 | Chest Chain Shirt item level 16 | Gloves Gloves of the Long Grudge item level 26 | Boots Old Boots item level 13 | Left ring Ring of Spite item level 25 | Right ring Ring of the Scholar item level 20 | Amulet Amulet of Vigor item level 28
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 114g* [5] Order one made · 912g [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet
```

### 81

```text
/home/user/gamerquest/tools/petgamer/play "say Smith said item level 26 while I am character level 32, and I cannot tell why. Ordering instead of gambling is from last time: my old weapon is still level 8.; press 5; press Weapon; look"
```

```text
Call 81 of 90, run 15 of 150, about 0.9 hours played
Noted.
Market | 1419 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 26 | Take a chance · 114g | Order one made · 912g | Always a rare. You pick the slot and one bonus, and the rest is up to him. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +9 Health | +4 mana | +3% crit chance | +3% dodge | +1 weapon damage | +2 spell power | Order it · 912g | What you have equipped | Weapon Chief's Cleaver item level 8 | Offhand Old Tome item level 18 | Helmet Leather Cap of Vigor item level 18 | Chest Chain Shirt item level 16 | Gloves Gloves of the Long Grudge item level 26 | Boots Old Boots item level 13 | Left ring Ring of Spite item level 25 | Right ring Ring of the Scholar item level 20 | Amulet Amulet of Vigor item level 28
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 114g [5] Order one made · 912g* [6] Weapon* [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] +9 Health [15] +4 mana [16] +3% crit chance [17] +3% dodge [18] +1 weapon damage [19] +2 spell power (greyed: Order it · 912g)
```

### 82

```text
/home/user/gamerquest/tools/petgamer/play "press 18; press Order it · 912g; look"
```

```text
Call 82 of 90, run 15 of 150, about 0.9 hours played
Market | 507 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 26 | Take a chance · 114g | Order one made · 912g | Always a rare. You pick the slot and one bonus, and the rest is up to him. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +9 Health | +4 mana | +3% crit chance | +3% dodge | +1 weapon damage | +2 spell power | Order it · 912g | He brings out | Bright Hand Axe rare · item level 26 | 4–12 damage | +1 weapon damage | +4 mana | +2 spell power | In main hand: damage 6–11 → 7–15 -4 Health -1 mana +2 spell power | In off hand: damage 6–11 → 8–16 -7 Health +4 mana -3% dodge -1 spell power -10% spell damage | Equip in main hand | Equip in off hand | Sell · 23g | Equipped in your main hand | Chief's Cleaver unique · item level 8 | 4–9 damage | +5 mana | +4 Health | This is the Goblin Chief's own axe. It's still a bit sticky. | Equipped in your off hand | Old Tome rare · item level 18 | +10% spell damage | +3 spell power | +7 Health | +3% dodge | What you have equipped | Weapon Chief's Cleaver item level 8 | Offhand Old Tome item level 18 | Helmet Leather Cap of Vigor item level 18 | Chest Chain Shirt item level 16 | Gloves Gloves of the Long Grudge item leve ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 114g [5] Order one made · 912g* [6] Weapon* [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] +9 Health [15] +4 mana [16] +3% crit chance [17] +3% dodge [18] +1 weapon damage* [19] +2 spell power (greyed: Order it · 912g) [20] Equip in main hand [21] Equip in off hand [22] Sell · 23g
```

### 83

```text
/home/user/gamerquest/tools/petgamer/play "press Equip in main hand; key Escape; key Escape; wear Grim Boots; go Dungeons; press 4; idle; press 1; go Dungeons; press 4; idle; press 1; go Job board; press Hand in; press Hand in; look"
```

```text
Call 83 of 90, run 17 of 150, about 0.9 hours played
You equip Grim Boots instead of Old Boots.
The run is over: 71 kills in all.
The run is over: 61 kills in all.
Job board | 976 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Spider Season | Handed in | Put down the Foreman | Handed in | ✓ Close the Dig | Reward: 390 XP, 90 gold | Hand in | ✓ Brought home the Torn Journal Page | Reward: 233 XP, 60 gold | Hand in | Special | UNDERWAY | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Kobold Trouble | The kobolds have started coming down out of the hills to steal lamp oil. Nobody knows what they want it for. Kill 12 Kobold Diggers in Greyvein Mine. | Reward: 200 XP, 50 gold | Take it | BIG JOB | Close the Dig | Something keeps getting the kobolds digging again. Go down and make it stop, again. Clear Greyvein Mine. | Reward: 390 XP, 90 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Put down the Foreman: 72 gold, 279 XP. Warrior reaches level 3 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in (✓ Close the Dig) [3] Hand in (✓ Brought home the Torn Journal Page) [4] Goblin Warren! [5] Briarwood! [6] Greyvein Mine!* [7] Thornwick Grove [8] Take it (Kobold Trouble) [9] Take it (Close the Dig)
```

### 84

```text
/home/user/gamerquest/tools/petgamer/play "press 2; press Hand in; key Escape; go Training hall; press Talents and builds; press Warrior; press +; press +; key Escape; go Dungeons; press 5; idle; press 1; go Job board; look"
```

```text
Call 84 of 90, run 18 of 150, about 0.9 hours played
The run is over: 168 kills in all.
BANNER: New: The Trader's cart - The Trader by the east road has a named item for sale, and crates of supplies. She changes the item every few trips.
Job board | 1332 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ The Vigil | Reward: Consecrate | Hand in | ✓ Antlers Down | Reward: 190 XP, 85 gold | Hand in | ✓ Brought home the Torn Journal Page | Reward: 225 XP, 105 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | NEW | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Kobold Trouble | The kobolds have started coming down out of the hills to steal lamp oil. Nobody knows what they want it for. Kill 12 Kobold Diggers in Greyvein Mine. | Reward: 200 XP, 50 gold | Take it | BIG JOB | Close the Dig | Something keeps getting the kobolds digging again. Go down and make it stop, again. Clear Greyvein Mine. | Reward: 390 XP, 90 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ The Vigil) [3] Hand in (✓ Antlers Down) [4] Hand in (✓ Brought home the Torn Journal Page) [5] Take it (The Scholar's Test) [6] Goblin Warren! [7] Briarwood! [8] Greyvein Mine!* [9] Thornwick Grove! [10] Underways! [11] Take it (Kobold Trouble) [12] Take it (Close the Dig)
```

### 85

```text
/home/user/gamerquest/tools/petgamer/play "say Wow. Thornwick cleared on Idle first time I brought a smith axe and Grim Boots, and it finished the Vigil too, never below half Health. That was the best moment of the session.; press 2; press Hand in; press Hand in; press Take it (The Scholar's Test); key Escape; go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; items; look"
```

```text
Call 85 of 90, run 18 of 150, about 0.9 hours played
Noted.
ON YOU: [ring] Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. | [weapon] Bright Hand Axe (rare, level 26, weapon): 4–12 damage, +1 weapon damage, +4 mana, +2 spell power | [chest] Chain Shirt (normal, level 16, chest): +2 armor | [helmet] Leather Cap of Vigor (magic, level 18, helmet): +11 Health | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [offhand] Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Grim Boots (rare, level 28, boots): +2% dodge, +9 Health, +4 mana | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Ring of Embers (magic, level 36, ring): +2 spell power {if equipped: +2 spell power} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Jerkin of the Fox (magic, level 28, chest): +8 Health, +3% dodge {if equipped: +8 Health, -2 armor, -12 % of a monster hit turned away} | Hedge Knight's Buckler (unique, level 26, offhand): +3 armor, +4% dodge, There's a dent in it shaped exactly like a goblin. {if equipped: -7 Health, +3 armor, -3 spell power, +13 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -7 Health}
Millbrook | Biscuit | 2434 gold | Character level 34 | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Hooded Pyromancer (!), Wandering Scholar
Bottom of the screen: Next: the Hooded Pyromancer has a job for you in town, by the forge. Then your Chain Shirt is only item level 16. The smith makes level 37 gear for 158 gold a try. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 1 Timber, 70 Ore, 10 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 86

```text
/home/user/gamerquest/tools/petgamer/play "say Still confusing on a second playthrough: the Next line pushes gamble gear at 158g right after I learned to order a rare instead. Which is the better buy?; go Market; go The smith; press Order one made; press Chest; press +9 Health; press Order it; press Equip; look"
```

```text
Call 86 of 90, run 18 of 150, about 0.9 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Market | 2434 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 37 | Take a chance · 158g | Order one made · 1,264g | Always a rare. You pick the slot and one bonus, and the rest is up to him. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +11 Health | +4 mana | +3% crit chance | +3% dodge | +3 armor | +2 spell power | Order it · 1,264g | Equipped. Whatever it replaced is in your cottage. | What you have equipped | Weapon Bright Hand Axe item level 26 | Offhand Old Tome item level 18 | Helmet Leather Cap of Vigor item level 18 | Chest Chain Shirt item level 16 | Gloves Gloves of the Long Grudge item level 26 | Boots Grim Boots item level 28 | Left ring Ring of Spite item level 25 | Right ring Ring of the Scholar item level 20 | Amulet Amulet of Vigor item level 28
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 158g [5] Order one made · 1,264g* [6] Weapon [7] Offhand [8] Helmet [9] Chest* [10] Gloves [11] Boots [12] Ring [13] Amulet [14] +11 Health [15] +4 mana [16] +3% crit chance [17] +3% dodge [18] +3 armor [19] +2 spell power (greyed: Order it · 1,264g)
```

### 87

```text
/home/user/gamerquest/tools/petgamer/play "press 14; press Order it · 1,264g; press Equip; key Escape; key Escape; go Dungeons; press 5; idle; press 1; go Job board; look"
```

```text
Call 87 of 90, run 19 of 150, about 0.9 hours played
The run is over: 163 kills in all.
Job board | 1390 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Brought home the Sealed Letter | Reward: 150 XP, 70 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Kobold Trouble | The kobolds have started coming down out of the hills to steal lamp oil. Nobody knows what they want it for. Kill 12 Kobold Diggers in Greyvein Mine. | Reward: 200 XP, 50 gold | Take it | BIG JOB | Close the Dig | Something keeps getting the kobolds digging again. Go down and make it stop, again. Clear Greyvein Mine. | Reward: 390 XP, 90 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ Brought home the Sealed Letter) [3] Goblin Warren! [4] Briarwood! [5] Greyvein Mine!* [6] Thornwick Grove! [7] Underways! [8] Take it (Kobold Trouble) [9] Take it (Close the Dig)
```

### 88

```text
/home/user/gamerquest/tools/petgamer/play "press 2; remember RUN 2 route that works: Job board first and take every job (they pay more XP than runs), Loot bucket then Sell all, Waymarkers, Practice dummy, Potion belt. Idle by about 45 minutes.; remember RUN 2 gear: the forge plus one ordered weapon (+1 damage) is what let Idle clear Thornwick Grove at level 32. Gloves of the Long Grudge and Ring of Spite are good.; remember RUN 2 next: build Old oak (40 Ore, 25 Timber) for the Druid, try the Old Ridge towers and pet house early, see the Hooded Pyromancer and the Trader (!), Card den needs 50 Heartwood and 10 Planks, so build the Sawmill.; remember RUN 2 warning: fight and idle only say The run is over, even when you died. Check the Job board or items. Only 16 actions per call.; key Escape; go Hooded Pyromancer; look"
```

### 89

```text
/home/user/gamerquest/tools/petgamer/play "say Second time is more fun where I know the plan (bucket, Waymarkers, jobs) and less fun in the early Greyvein farming with identical runs before the Signal bell. No Repeat means one call per clear.; go The Old Ridge; look"
```

```text
Call 88 of 90, run 19 of 150, about 0.9 hours played
Written in your notebook.
Written in your notebook.
Written in your notebook.
Written in your notebook.
Millbrook | Biscuit | 1460 gold | Character level 35 | Build B | Menu O | Save slots
Hooded Pyromancer says: "There's a mine past the river road called Cinderdeep. The miners dug into something hot, then a cult moved in and started feeding it. Their Forgemaster thinks fire is something you worship. It isn't, it's something you use.

Go down there and put him out. Do that, and I'll teach you the rest of what that staff was trying to tell you."
Message: New quest: Cinderdeep.
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: your Old Tome is only item level 18. The smith makes level 37 gear for 158 gold a try. Then clear The Underways (level 34+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 1 Timber, 70 Ore, 19 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 89 of 90, run 19 of 150, about 0.9 hours played
Noted.
The Old Ridge | 1460 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (0) | Ridge horn | Pick a map and a level, put your towers on its pads, and send the goblins up. Losing costs nothing: try another layout. Each dungeon you clear opens ten levels on a map, each a different kind of raid, and every tenth level ends with a boss that pays a good deal more. Each map costs supplies and gold to open, and a new map also needs every level of the one before it held. They pay the supplies you already get from the ridge; hold all ten and the last one pays the new supply too. Holding a level (★) and holding it with nothing through (★★) each pay a bonus the first time. | Sheep Lane room for 6 towers · The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | Open the map: 25 Ore, 20 Timber, 800 gold | The Stile: opens after The Underways and once all of Sheep Lane is held, then costs 40 Contraband, 20 Ore, 3,000 gold · room for 10 towers | Badger Hollow: opens after The Ashen Bastion and once all of The Stile is held, then costs 40 Steel, 30 Cinderstone, 8,000 gold · room for 15 towers | The Gap: opens after Galecrown Spire and once all of Badger Hollow is held, then costs 40 Stormglass, 30 Peat, 15,000 gold · room for 2 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (0) [4] Ridge horn (greyed: Open the map: 25 Ore, 20 Timbe)
```

### 90

```text
/home/user/gamerquest/tools/petgamer/play "say Ran out before the ridge: Sheep Lane needs 25 Ore, 20 Timber, 800 gold to open, and I had 1 Timber because Idle Grove and Greyvein pay no Timber. Next time I start with a couple of Briarwood runs.; key Escape; look"
```

```text
Call 90 of 90, run 19 of 150, about 0.9 hours played
Noted.
Millbrook | Biscuit | 1460 gold | Character level 35 | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 1 Timber, 70 Ore, 19 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Where I got:** level 35, Warrior/Priest/Mage. Cleared Warren, Briarwood, Greyvein, Thornwick. Idle, Practice dummy, Potion belt, Loot bucket and Forge unlocked; no Repeat yet. 19 runs, about 0.9 hours, all 90 calls.

**Knowing helped:** bucket early, straight to Waymarkers, order rather than gamble. Fell in runs 1 and 5, probably also my first Thornwick idle.

**Old advice:** "only 3 potions" looks incomplete; I held 8 mid-dungeon after pickups.

**Next:** Old oak (Druid), Sawmill and Signal bell, open the ridge, pets, Cinderdeep quest.

**Best**
1. Idle clearing Thornwick and finishing the Vigil.
2. Clearing Greyvein first full try.
3. Job board XP.

**Worst**
1. Fight/idle only say "The run is over", win or death.
2. No Repeat: every Greyvein farm is manual.
3. The Next line pushes smith gambles; I can't tell if they beat ordering.

I'd keep playing: the second time is brisker, and the Druid and ridge still tempt me.

```text
{"success":true,"message":"Report delivered to your caller."}
```
