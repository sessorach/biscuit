# Biscuit run 2, session 4

Started 2026-12-22 09:07 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only the `play` command it describes. Don't read or change any other files, and don't run anything else.

This is session 4 of your second game. You're level 71 at 6.6 hours, with the Ashen Bastion cleared 21 times and no falls last session. You got there in half the time it took you before. Your notes from this game start with "RUN 2" in your notebook. Read it first; one call was already used to open it.

What changed since you played, mostly because of what you said:
- The Build menu says what opens the buildings you can't put up yet. You wanted the Handcart, so see if you can work out how to get one from what the game tells you, and say whether it was clear.
- The results card says when a workshop ran dry during the run, and what it's out of.
- A button number now sticks to its button for the whole call, so `press 17; press 17` presses the same one twice. The Menu's buttons say which setting they belong to, like "On (Repeat)".

You've got 3 talent points to spend and better gear at home. Then it's the causeway to Sallow Fen: 36 Fittings and 120 Planks. You called that bill a chore, and you were filling six workshops by hand. Get them feeding themselves if you can, leave Idle running, and tell us honestly whether it's still a chore. Then carry on as far as you can get. You have up to 90 calls and 150 dungeon runs.

Use `say` when knowing something from last time saved you trouble, when your old advice turned out wrong, and when something's still confusing even though you've seen it before. Be honest about what's fun the second time and what isn't.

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
Call 2 of 90, run 0 of 150, about 6.6 hours played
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
- RUN 2 route that works: Job board first and take every job (they pay more XP than runs), Loot bucket then Sell all, Waymarkers, Practice dummy, Potion belt. Idle by about 45 minutes.
- RUN 2 gear: the forge plus one ordered weapon (+1 damage) is what let Idle clear Thornwick Grove at level 32. Gloves of the Long Grudge and Ring of Spite are good.
- RUN 2 next: build Old oak (40 Ore, 25 Timber) for the Druid, try the Old Ridge towers and pet house early, see the Hooded Pyromancer and the Trader (!), Card den needs 50 Heartwood and 10 Planks, so build the Sawmill.
- RUN 2 warning: fight and idle only say The run is over, even when you died. Check the Job board or items. Only 16 actions per call.
- RUN 2 s2: Cinderdeep is DONE (Idle, level 53). Bar Mend, Guardian Spirit, Iron Strike, Catch Breath, War Cry, Health gear. Next: mayor at the town hall, hand in the Coin Purse, then Siege ladders for Ashen Bastion (300 Cinderstone, 36 Tools, 90 Planks, 16000g), so start a Sawmill early.
- RUN 2 s2: pet Mossy loves the BALL. Feed, brush, play each trip. A second pet room lets the ember bat stay.
- RUN 2 s2: Sheep Lane 1 and 2 held with 6 plain slingers on the lower pads (y=6). Level 3 is armoured, get Bolt throwers. Place one tower per call or recheck the button numbers.
- RUN 2 s2: smith rings and wear replace only the LEFT ring, so check after. Druid and Pyromancer are unlocked but still unused.
- RUN 2 s3: Ashen Bastion idles safely (20 runs, no falls) with Mend, Guardian Spirit, Iron Strike, Catch Breath, Firebolt and Pyromancer in slot 3. Level 70.
- RUN 2 s3: Next is Causeway (300 Steel done 422, gold done 31k). Need 36 Fittings and 120 Planks. Fitter needs Ingots: farm Greyvein Ore for the Smelter, Briarwood Timber for 3 Sawmills.
- RUN 2 s3: Menu button number 10 is Repeat On
- RUN 2 s3: in the Menu the second On button is Repeat (number 10), pressing the text On hits Mode instead. Also never put a semicolon inside a note. Still to do: Druid, Firestorm job, spend talent points.
Millbrook | Biscuit | 31659 gold | Character level 71 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (!), Fitter (?)
Bottom of the screen: (same as before)
Supplies: 16 Scrap, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 18 Planks, 2 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/play "go Training hall; more"
```

### 4

```text
/home/user/gamerquest/tools/petgamer/play "items; press Build B; more"
```

```text
Call 3 of 90, run 0 of 150, about 6.6 hours played
That was all of it.
Training hall | Character level 71 | 3 talent points to spend | 31659 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 71 | Slot 1 | Warrior 68 | ✕ | Slot 2 | Priest 67 | ✕ | Slot 3 | Pyromancer 64 | ✕ | Classes | Ability bar | Talents and builds 3 | Classes | Adventurer 71POINTS | always | Warrior 68POINTS | slot 1 | Pyromancer 64POINTS | slot 3 | Mage 48 | Priest 67POINTS | slot 2 | Druid 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 68 | 4,310 of 14,834 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +5 Health · next point at level 80 | +1 armor · next point at level 73 | +2 weapon damage · next point at level 73 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 160% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 27–30 (160% of your weapon's 17–19) | War Cry 4 mana · 10 turn cooldown | Every ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 71 [3] Slot 1 Warrior 68 [4] ✕ [5] Slot 2 Priest 67 [6] ✕ [7] Slot 3 Pyromancer 64 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 3 [12] Adventurer 71POINTS always [13] Warrior 68POINTS slot 1* [14] Pyromancer 64POINTS slot 3 [15] Mage 48 [16] Priest 67POINTS slot 2 [17] Druid 1 [18] Take Warrior out
```

```text
Call 4 of 90, run 0 of 150, about 6.6 hours played
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Bitter Mace (rare, level 64, weapon): 14–16 damage, +6 mana, +16 Health | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Iron Leather Cap (rare, level 64, helmet): +24 Health, +8% XP earned, +4% dodge | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Lucky Amulet (rare, level 44, amulet): +12 Health, +3% crit chance, +7% XP earned | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Grim Ring (rare, level 54, ring): +5 mana, +4% dodge, +14 Health | [offhand] Sturdy Buckler (magic, level 39, offhand): +6 armor
IN YOUR STASH, highest level first: Hand Axe of the Mind (magic, level 64, weapon): 8–22 damage, +6 mana {if equipped: -16 Health} | Greataxe of Precision (magic, level 64, weapon): 11–33 damage, two-handed, +4% crit chance {if equipped: +7 damage, -16 Health, -6 armor, -6 mana, -10 % of a monster hit turned away} | Boots of Precision (magic, level 64, boots): +2% dodge, +4% crit chance {if equipped: -12 Health, -3 armor, -4 % of a monster hit turned away} | Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | Hollow Mace (rare, level 64, weapon): 14–16 damage, +4% dodge, +6 mana {if equipped: -16 Health} | Jerkin of Vigor (magic, level 64, chest): +30 Health {if equipped: +14 Health, -7 armor, -12 % of a monster hit turned away} | Sharp Greataxe (magic, level 64, weapon): 11–33 damage, two-handed, +2 weapon damage {if equipped: +9 damage, -16 Health, -6 armor, -6 mana, -10 % of a monster hit turned away} | Sturdy Leather Cap (magic, level 64, helmet): +8 Health, +4 armor {if equipped: -16 Health, +4 armor, +2 % of a monster hit turned away} | Bitter Boots (rare, level 64, boots): +2% dodge, +3 spell power, +6 mana {if equipped: -12 Health, -3 armor, +6 mana, +3 spell power, -4 % of a monster hit turned away} | Leather Cap of the Scholar (magic, level 64, helmet): +8 Health, +8% XP earned {if equipped: -16 Health} | Bright Amulet (rare, level 64, amulet): +8% XP earned, +6 mana, +23% chance of magic or better gear {if equipped: -12 Health, +6 mana} | Tome of Precision (magic, level 64, offhand): +10% spell damage, +3 spell power, +4% crit chance {if equipped: -6 armor, +3 spell power, -10 % of a monster hit turned away} | Hollow Gloves (rare, level 64, gloves): +2% crit chance, +2 weapon damage, +16 Health, +4% dodge {if equipped: +1 damage, +16 Health} | Gloves of Vigor (magic, level 64, gloves): +2% crit chance, +16 Health {if equipped: -1 damage, +16 Health} | Gilded Amulet (magic, level 64, amulet): +23% gold found {if equipped: -12 Health} | Sturdy Buckler (magic, level 64, offhand): +8 armor {if equipped: +2 armor, +2 % of a monster hit turned away} | Ring of the Mind (magic, level 63, ring): +6 mana {if equipped: -12 Health, +6 mana} | Ring of the Scholar (magic, level 63, ring): +8% XP earned {if equipped: -12 Health} (and 482 more, lower level)
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 71 [3] Slot 1 Warrior 68 [4] ✕ [5] Slot 2 Priest 67 [6] ✕ [7] Slot 3 Pyromancer 64 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 3 [12] Adventurer 71POINTS always [13] Warrior 68POINTS slot 1* [14] Pyromancer 64POINTS slot 3 [15] Mage 48 [16] Priest 67POINTS slot 2 [17] Druid 1 [18] Take Warrior out
```

### 5

```text
/home/user/gamerquest/tools/petgamer/play "wear Sturdy Buckler; wear Hollow Gloves; press Talents and builds; more"
```

```text
Call 5 of 90, run 0 of 150, about 6.6 hours played
You equip Sturdy Buckler instead of Sturdy Buckler.
You equip Hollow Gloves instead of Gloves of the Long Grudge.
... enemy you can see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 26–29 (150% of your weapon's 17–19) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 15–17 (90% of your weapon's 17–19) | Bloodlust 6 mana · 12 turn cooldown | For 6 turns, every hit you land heals 2 Health and gives you 1 mana.
Training hall | Character level 71 | 3 talent points to spend | 31659 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 71 | Slot 1 | Warrior 68 | ✕ | Slot 2 | Priest 67 | ✕ | Slot 3 | Pyromancer 64 | ✕ | Classes | Ability bar | Talents and builds 3 | Talents · 3 of 23 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Warrior tree · 8 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 2 / 3 | +1 mana each time an attack hits you, per rank. Any class can spend it. (+2 mana a hit total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 71 [3] Slot 1 Warrior 68 [4] ✕ [5] Slot 2 Priest 67 [6] ✕ [7] Slot 3 Pyromancer 64 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Pyromancer POINTS [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin) [20] + (Rallying Cry) [21] + (Battle Rhythm) [22] − (Battle Rhythm) [23] + (Wide Cleave) [24] + (Iron Skin)
```

### 6

```text
/home/user/gamerquest/tools/petgamer/play "press 15; more"
```

```text
Call 6 of 90, run 0 of 150, about 6.6 hours played
...opens. | Tier 4 | Spend 1 more point above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 4 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 7 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 10 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 71 | 3 talent points to spend | 31659 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 71 | Slot 1 | Warrior 68 | ✕ | Slot 2 | Priest 67 | ✕ | Slot 3 | Pyromancer 64 | ✕ | Classes | Ability bar | Talents and builds 3 | Talents · 3 of 23 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Priest tree · 7 points Reset | Tier 1 | Greater Mend | 3 / 3 | Mend heals 2 more per rank. (+6 healing total) | + | − | Devotion | 2 / 3 | Healing from any class's abilities is 5% stronger per rank. (10% stronger total) | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 2 / 3 | Heal 1 Health per kill, per rank. (2 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Each time you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Yours | Mend and Blessing cost 1 les ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 71 [3] Slot 1 Warrior 68 [4] ✕ [5] Slot 2 Priest 67 [6] ✕ [7] Slot 3 Pyromancer 64 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS* [16] Pyromancer POINTS [17] Reset [18] − (Greater Mend) [19] + (Devotion) [20] − (Devotion) [21] + (Shield of Faith) [22] + (Renewal) [23] − (Renewal) [24] + (Deep Mend) [25] + (Martyr)
```

### 7

```text
/home/user/gamerquest/tools/petgamer/play "press 19; press 22; press 24; key Escape; press Build B; more; say The talent screen still says tiers open every 3 points and I still have to work out which tree to feed. I remembered from last time that Warrior point 9 is Blood Price, which saved me, so the new three went into Priest."
```

```text
Call 7 of 90, run 0 of 150, about 6.6 hours played
...s mana. | Free once tier 3 opens. | Tier 4 | Spend 2 more points above | Sanctity | 0 / 3 | +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Milestone | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 5 more points above | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 8 more points above, and Priest level 75 | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 11 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Noted.
Millbrook | Biscuit | 31659 gold | Character level 71 | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (!), Fitter (?)
Bottom of the screen: 31659 gold Scrap 16 Ore 1 Heartwood 13 Contraband 86 Cinderstone 500 Steel 422 Tools 2 Planks 18 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 1 Workshops Moving and storage Run bonuses 1 Helpers 1 One of a kind Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Herb Garden 8 Timber Well 15 Scrap Herbalist 30 Timber, 15 Ore +3 more after Hoe and seed tray Tobin's workshop, Around town tab: 4 Timber, 3 Scrap, 60 gold +3 more after Rebuild the tavern Tobin's workshop, Around town tab: 20 Timber, 10 Scrap, 400 gold +1 more after Fishing rod Tobin's workshop, Around town tab: 4 Timber, 100 gold +2 more later
Supplies: 16 Scrap, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 18 Planks, 2 Tools, 422 Steel
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 1* [5] Workshops [6] Moving and storage [7] Run bonuses 1 [8] Helpers 1 [9] One of a kind (greyed: Herb Garden 8 Timber) [10] Well 15 Scrap (greyed: Herbalist 30 Timber, 15 Ore)
```

### 8

```text
/home/user/gamerquest/tools/petgamer/play "press Moving and storage; more"
```

```text
Call 8 of 90, run 0 of 150, about 6.6 hours played
That was all of it.
Millbrook | Biscuit | 31659 gold | Character level 71 | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (!), Fitter (?)
Bottom of the screen: 31659 gold Scrap 16 Ore 1 Heartwood 13 Contraband 86 Cinderstone 500 Steel 422 Tools 2 Planks 18 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 1 Workshops Moving and storage Run bonuses 1 Helpers 1 One of a kind Hoppers and Long Arms take from one building and put into another. Wooden Chutes slide goods along a line. Crates and Big Chests hold goods, the Storehouse sends them to your supplies, a Handcart loads workshops from your supplies, and the Shipping Bin sells what you put in it. +9 more after Hoe and seed tray Tobin's workshop, Around town tab: 4 Timber, 3 Scrap, 60 gold
Supplies: 16 Scrap, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 18 Planks, 2 Tools, 422 Steel
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 1 [5] Workshops [6] Moving and storage* [7] Run bonuses 1 [8] Helpers 1 [9] One of a kind
```

### 9

```text
/home/user/gamerquest/tools/petgamer/play "press Done building; say Handcart: the Moving and storage tab names it in the blurb, then says +9 more after Hoe and seed tray at Tobin's Around town tab. I could work it out, but it never says the Handcart is one of the nine, and a hoe opening a cart is odd.; go Workshop; press Around town; more"
```

```text
Call 9 of 90, run 0 of 150, about 6.6 hours played
Noted.
That was all of it.
Workshop | 31659 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage 1 | Built 11 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 0 Timber, 31659 gold) | Timber comes from The Briarwood. | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 0 Timber, 16 Scrap, 31659 gold) | Timber comes from The Briarwood. | 20 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 18 Planks, 31659 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own leve ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring [4] Around town* [5] Your cottage 1 [6] Built 11 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 10

```text
/home/user/gamerquest/tools/petgamer/play "more; key Escape; items"
```

```text
Call 10 of 90, run 0 of 150, about 6.6 hours played
...l, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 422 Steel, 0 Fittings, 18 Planks, 31659 gold) | Fittings come from the Fitter. | Build it | Hoe and seed tray | Lets you build Crop Plots out in the fields. Plant seeds in them and they grow a little for every dungeon floor you clear. Later dungeons bring better seeds. | 4 Timber, 3 Scrap, 60 gold (you have 0 Timber, 16 Scrap, 31659 gold) | Timber comes from The Briarwood. | Build it | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 13 Heartwood, 18 Planks, 31659 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 1 Ore, 31659 gold) | 24 Ore to go: about 3 more clears of Greyvein Mine, going by your last few. | Build it | Causeway | Planks and iron pins laid across the bog, so you reach the Fen with both boots. | 300 Steel, 36 Fittings, 120 Planks, 24000 gold (you have 422 Steel, 0 Fittings, 18 Planks, 31659 gold) | Fittings come from the Fitter. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 1 Ore, 500 Cinderstone, 2 Tools, 31659 gold) | 59 Ore to go: about 6 more clears of Greyvein Mine, going by your last few. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (yo
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Bitter Mace (rare, level 64, weapon): 14–16 damage, +6 mana, +16 Health | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Iron Leather Cap (rare, level 64, helmet): +24 Health, +8% XP earned, +4% dodge | [gloves] Hollow Gloves (rare, level 64, gloves): +2% crit chance, +2 weapon damage, +16 Health, +4% dodge | [amulet] Lucky Amulet (rare, level 44, amulet): +12 Health, +3% crit chance, +7% XP earned | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Grim Ring (rare, level 54, ring): +5 mana, +4% dodge, +14 Health | [offhand] Sturdy Buckler (magic, level 64, offhand): +8 armor
IN YOUR STASH, highest level first: Hand Axe of the Mind (magic, level 64, weapon): 8–22 damage, +6 mana {if equipped: -16 Health} | Greataxe of Precision (magic, level 64, weapon): 11–33 damage, two-handed, +4% crit chance {if equipped: +7 damage, -16 Health, -8 armor, -6 mana, -12 % of a monster hit turned away} | Boots of Precision (magic, level 64, boots): +2% dodge, +4% crit chance {if equipped: -12 Health, -3 armor, -3 % of a monster hit turned away} | Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | Hollow Mace (rare, level 64, weapon): 14–16 damage, +4% dodge, +6 mana {if equipped: -16 Health} | Jerkin of Vigor (magic, level 64, chest): +30 Health {if equipped: +14 Health, -7 armor, -10 % of a monster hit turned away} | Sharp Greataxe (magic, level 64, weapon): 11–33 damage, two-handed, +2 weapon damage {if equipped: +9 damage, -16 Health, -8 armor, -6 mana, -12 % of a monster hit turned away} | Sturdy Leather Cap (magic, level 64, helmet): +8 Health, +4 armor {if equipped: -16 Health, +4 armor} | Bitter Boots (rare, level 64, boots): +2% dodge, +3 spell power, +6 mana {if equipped: -12 Health, -3 armor, +6 mana, +3 spell power, -3 % of a monster hit turned away} | Leather Cap of the Scholar (magic, level 64, helmet): +8 Health, +8% XP earned {if equipped: -16 Health} | Bright Amulet (rare, level 64, amulet): +8% XP earned, +6 mana, +23% chance of magic or better gear {if equipped: -12 Health, +6 mana} | Tome of Precision (magic, level 64, offhand): +10% spell damage, +3 spell power, +4% crit chance {if equipped: -8 armor, +3 spell power, -12 % of a monster hit turned away} | Gloves of Vigor (magic, level 64, gloves): +2% crit chance, +16 Health {if equipped: -2 damage} | Gilded Amulet (magic, level 64, amulet): +23% gold found {if equipped: -12 Health} | Buckler of Embers (magic, level 64, offhand): +4 armor, +3 spell power {if equipped: -4 armor, +3 spell power, -5 % of a monster hit turned away} | Gilded Gloves (magic, level 64, gloves): +2% crit chance, +23% gold found {if equipped: -2 damage, -16 Health} | Ring of the Mind (magic, level 63, ring): +6 mana {if equipped: -12 Health, +6 mana} | Ring of the Scholar (magic, level 63, ring): +8% XP earned {if equipped: -12 Health} (and 482 more, lower level)
Millbrook | Biscuit | 31659 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (!), Fitter (?)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Causeway from Tobin (under Around town) opens the way to Sallow Fen. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 16 Scrap, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 18 Planks, 2 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 11

```text
/home/user/gamerquest/tools/petgamer/play "go Job board; more"
```

### 12

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Smelter; more; key Escape; go Toolworks; more; key Escape; go Fitter; more; key Escape; go Sawmill; more; key Escape; go Your cottage; go Gear stand; more"
```

```text
Call 11 of 90, run 0 of 150, about 6.6 hours played
...u have 0 Timber, 1 Ore, 16 Scrap, 31659 gold) | Timber comes from The Briarwood. | 25 Timber to go: about 2 more clears of the Briarwood, going by your last few. 19 Ore to go: about 2 more clears of Greyvein Mine, going by your last few. | Build it | ↓ After the fishing rod or the tavern or the footbridge over the brook or the war drum or the hoe and seed tray or the pet house, bigger | Better reel | Bites come about a third faster. | Needs the fishing rod first. | Tavern kitchen | A proper kitchen, so Hilde can keep two meals going at once and cook Smoked Eel, Cinder Chili and the Adventurer's Feast. | Needs the tavern first. | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | Needs the footbridge over the brook first. | Challenge board | A board by the north road with three more ways to make a late dungeon harder: a dry run (no potions), lights out (you see 3 tiles) and a swarm (twice the monsters). Clearing one earns its boss trophy for the museum. | Needs the war drum first. | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | Needs the hoe and seed tray first. | Pet house, grand | An upstairs, a scratching post and a window seat. Room for 3. | Needs the pet house, bigger first. | ↓ After the better reel | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel first. | Spinning lure | Less junk on the hook, and rare fish bite half again as often. | Needs the better reel first. | ↓ After the tackle box 
Job board | 31659 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Trial by Fire | Reward: Firestorm | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil, The Scholar's Test, Cinderdeep, Iron Will, Thornwick Grove | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Ashen Bastion! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Bats in the Belfry | Bats are nesting in the tunnels and getting into the flour. Nobody's happy about it. Kill 5 Bats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ Trial by Fire) [3] Goblin Warren!* [4] Briarwood! [5] Greyvein Mine! [6] Thornwick Grove! [7] Underways! [8] Cinderdeep! [9] Ashen Bastion! [10] Take it (Bats in the Belfry) [11] Take it (Back to the Warren)
```

```text
Call 12 of 90, run 0 of 150, about 6.6 hours played
That was all of it.
That was all of it.
That was all of it.
That was all of it.
That was all of it.
Your gear · 500 in your stash of 500 | 31659 gold | Leave Esc | Bitter Mace | WEAPON | Sturdy Buckler | OFFHAND | Iron Leather Cap | HELMET | Ashen Marshal's Plate | CHEST | Hollow Gloves | GLOVES | Bright Boots | BOOTS | Ashen Ring | LEFT RING | Lucky Amulet | AMULET | Grim Ring | RIGHT RING | Biscuit | Biscuit, at character level 71 | Health | 186 | Mana | 28 | Weapon damage | 18–20 | Armor | 20 (40% off hits from level 71 foes) | Crit | 18.4% | Dodge | 18.2% | Spell power | +2 | Against Burning enemies | +25% damage | XP earned | +21.3% | Adventurer 71 | 28,382 of 39,488 XP | Warrior 68 | 4,310 of 14,834 XP | Priest 67 | 4,189 of 13,485 XP | Pyromancer 64 | 6,588 of 10,131 XP | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | ▲ is better than what you've got on. | That's a lot of gear. Your loot bucket sells it in bulk. | 55 | ▲ | 26 | 39 | 64 | 64 | 64 | 61 | 61 | 63 | 60 | 60 | 60 | 62 | 60 | 62 | 61 | 60 | 57 | 55 | 55 | 54 | 64 | 64 | 62 | 61 | 63 | 63 | 61 | 60 | 60 | 60 | 59 | 61 | 59 | 58 | 57 | 56 | 58 | 56 | 56 | 55 | 53 | 52 | 64 | 64 | 64 | 61 | 63 | 63 | 60 | 60 | 60 | 57 | 57 | 57 | 56 | 58 | 54 | 52 | 52 | 64 | 64 | 61 | 61 | 62 | 60 | 59 | 59 | 59 | 58 | 57 | 57 | 59 | 59 | 57 | 58 | 56 | 54 | 53 | 53 | 54 | 52 | 52 | 64 | 64 | 64 | 61 | 61 | 63 | 61 | 59 | 60 | 59 | 58 | 57 | 57 | 55 | 54 | 56 | 53 | 53 | 64 | 64 | 64 | 63 | 61 | 63  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Bitter Mace WEAPON [3] Sturdy Buckler OFFHAND [4] Iron Leather Cap HELMET [5] Ashen Marshal's Plate CHEST [6] Hollow Gloves GLOVES [7] Bright Boots BOOTS [8] Ashen Ring LEFT RING [9] Lucky Amulet AMULET [10] Grim Ring RIGHT RING [11] All* [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] 55 ▲ [21] 26 [22] 39 [23] 64 [24] 64 [25] 64 [26] 61 [27] 61 [28] 63 [29] 60 [30] 60 [31] 60 [32] 62 [33] 60 [34] 62 [35] 61 [36] 60 [37] 57 [38] 55 [39] 55 [40] 54 [41] 64 [42] 64 [43] 62 [44] 61 [45] 63 [46] 63 [47] 61 [48] 60 [49] 60 [50] 60 [51] 59 [52] 61 [53] 59 [54] 58 [55] 57 [56] 56 [57] 58 [58] 56 [59] 56 [60] 55
```

### 13

```text
/home/user/gamerquest/tools/petgamer/play "press 20; more"
```

```text
Call 13 of 90, run 0 of 150, about 6.6 hours played
...| 62 | 60 | 60 | 59 | 59 | 59 | 60 | 57 | 55 | 54 | 54 | 54 | 64 | 64 | 61 | 61 | 60 | 60 | 62 | 59 | 58 | 58 | 57 | 59 | 57 | 57 | 57 | 56 | 56 | 58 | 55 | 56 | 53 | 53 | 53 | 55 | 53 | 52 | 54 | 52 | 52 | 52 | 62 | 64 | 64 | 61 | 61 | 58 | 57 | 56 | 56 | 56 | 57 | 56 | 54 | 54 | 55 | 54 | 52 | 52 | 64 | 64 | 62 | 61 | 60 | 60 | 61 | 59 | 58 | 58 | 59 | 57 | 59 | 55 | 55 | 57 | 55 | 54 | 54 | 52 | 52 | 64 | 64 | 62 | 61 | 61 | 60 | 60 | 59 | 59 | 57 | 57 | 54 | 53 | 52 | 56 | 37 | 62 | 64 | 64 | 64 | 61 | 63 | 61 | 61 | 60 | 60 | 58 | 58 | 58 | 60 | 57 | 59 | 57 | 57 | 59 | 56 | 56 | 57 | 55 | 54 | 52 | 52 | 64 | 64 | 62 | 60 | 60 | 58 | 57 | 56 | 57 | 55 | 55 | 55 | 56 | 54 | 54 | 56 | 53 | 54 | 62 | 64 | 64 | 62 | 61 | 63 | 61 | 61 | 59 | 59 | 59 | 60 | 57 | 56 | 55 | 54 | 54 | 53 | 52 | 52 | 64 | 64 | 61 | 61 | 60 | 59 | 59 | 56 | 58 | 53 | 55 | 52 | 64 | 64 | 61 | 61 | 62 | 60 | 59 | 59 | 59 | 58 | 60 | 58 | 56 | 56 | 58 | 53 | 55 | 64 | 64 | 62 | 61 | 61 | 60 | 62 | 61 | 60 | 60 | 58 | 57 | 59 | 58 | 56 | 56 | 55 | 55 | 54 | 54 | 64 | 64 | 62 | 63 | 60 | 60 | 58 | 57 | 57 | 58 | 57 | 55 | 56 | 54 | 54 | 54 | 54 | 53 | 53 | 54 | 52 | 52 | 62 | 64 | 64 | 64 | 61 | 61 | 61 | 60 | 57 | 59 | 57 | 58 | 55 | 54 | 56 | 54 | 53 | 52 | 64 | 64 | 63 | 61 | 62 | 60 | 55 | 54 | 64 | 60 | 60 | 59 | 58 | 57 | 57 | 56 | 58 | 57 | 55 | 56 | 64 | 64 | 61 | 61 | 60 | 62 | 58 | 58 | 55 | 54 | 53 | 54 | 18 | 18 | 62 | 64 | 64 | 61 | 59 | 59 | 56 | 55 | 54 | 46 | 56 | 56 | 54 | 47 | 56 | 56 | 54 | 54 | 53 | 55 | 50 | 46 | 56 | 56 | 47 | 46 | 45 | 44 | 42 | 56 | 56 | 49 | 47 | 44 | 44 | 43 | 56 | 56 | 55 | 52 | 47 | 45 | 56 | 56 | 56 | 50 | 50 | 56 | 56 | 54 | 55 | 54 | 52 | 54 | 52 | 51 | 44 | 56 | 56 | 48 | 50 | 49 | 45 | 46 | 56 | 54 | 56 | 54 | 53 | 52 | 51 | 56 | 56 | 56 | 55 | 54 
Your gear · 500 in your stash of 500 | 31659 gold | Leave Esc | Bitter Mace | WEAPON | Sturdy Buckler | OFFHAND | Iron Leather Cap | HELMET | Ashen Marshal's Plate | CHEST | Hollow Gloves | GLOVES | Bright Boots | BOOTS | Ashen Ring | LEFT RING | Lucky Amulet | AMULET | Grim Ring | RIGHT RING | Biscuit | Biscuit, at character level 71 | Health | 186 | Mana | 28 | Weapon damage | 18–20 | Armor | 20 (40% off hits from level 71 foes) | Crit | 18.4% | Dodge | 18.2% | Spell power | +2 | Against Burning enemies | +25% damage | XP earned | +21.3% | Adventurer 71 | 28,382 of 39,488 XP | Warrior 68 | 4,310 of 14,834 XP | Priest 67 | 4,189 of 13,485 XP | Pyromancer 64 | 6,588 of 10,131 XP | From your stash | Storm Ring rare · item level 55 | +3 spell power | +15 Health | +7% XP earned | On left hand: +3 Health +3 spell power +1% XP | On right hand: +1 Health -5 mana -4% dodge +3 spell power +7% XP | Equip on left hand | Equip on right hand | Sell · 35g | Equipped on your left hand | Ashen Ring rare · item level 44 | +12 Health | +7% XP earned | Equipped on your right hand | Grim Ring rare · item level 54 | +5 mana | +4% dodge | +14 Health | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | ▲ is better than what you've got on. | That's a lot of gear. Your loot bucket sells it in bulk. | 55 | ▲ | 26 | 39 | 64 | 64 | 64 | 61 | 61 | 63 | 60 | 60 | 60 | 62 | 60 | 62 | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Bitter Mace WEAPON [3] Sturdy Buckler OFFHAND [4] Iron Leather Cap HELMET [5] Ashen Marshal's Plate CHEST [6] Hollow Gloves GLOVES [7] Bright Boots BOOTS [8] Ashen Ring LEFT RING [9] Lucky Amulet AMULET [10] Grim Ring RIGHT RING [11] Equip on left hand [12] Equip on right hand [13] Sell · 35g [14] All* [15] Weapon [16] Offhand [17] Helmet [18] Chest [19] Gloves [20] Boots [21] Ring [22] Amulet [23] 55 ▲* [24] 26 [25] 39 [26] 64 [27] 64 [28] 64 [29] 61 [30] 61 [31] 63 [32] 60 [33] 60 [34] 60 [35] 62 [36] 60 [37] 62 [38] 61 [39] 60 [40] 57 [41] 55 [42] 55 [43] 54 [44] 64 [45] 64 [46] 62 [47] 61 [48] 63 [49] 63 [50] 61 [51] 60 [52] 60 [53] 60 [54] 59 [55] 61 [56] 59 [57] 58 [58] 57 [59] 56 [60] 58
```

### 14

```text
/home/user/gamerquest/tools/petgamer/play "press 11; key Escape; go Loot bucket; more"
```

### 15

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key Escape; go Toolworks"
```

```text
Call 14 of 90, run 0 of 150, about 6.6 hours played
... 61 | 60 | 57 | 55 | 55 | 54 | 64 | 64 | 62 | 61 | 63 | 63 | 61 | 60 | 60 | 60 | 59 | 61 | 59 | 58 | 57 | 56 | 58 | 56 | 56 | 55 | 53 | 52 | 64 | 64 | 64 | 61 | 63 | 63 | 60 | 60 | 60 | 57 | 57 | 57 | 56 | 58 | 54 | 52 | 52 | 64 | 64 | 61 | 61 | 62 | 60 | 59 | 59 | 59 | 58 | 57 | 57 | 59 | 59 | 57 | 58 | 56 | 54 | 53 | 53 | 54 | 52 | 52 | 64 | 64 | 64 | 61 | 61 | 63 | 61 | 59 | 60 | 59 | 58 | 57 | 57 | 55 | 54 | 56 | 53 | 53 | 64 | 64 | 64 | 63 | 61 | 63 | 62 | 60 | 60 | 59 | 59 | 59 | 60 | 57 | 55 | 54 | 54 | 54 | 64 | 64 | 61 | 61 | 60 | 60 | 62 | 59 | 58 | 58 | 57 | 59 | 57 | 57 | 57 | 56 | 56 | 58 | 55 | 56 | 53 | 53 | 53 | 55 | 53 | 52 | 54 | 52 | 52 | 52 | 62 | 64 | 64 | 61 | 61 | 58 | 57 | 56 | 56 | 56 | 57 | 56 | 54 | 54 | 55 | 54 | 52 | 52 | 64 | 64 | 62 | 61 | 60 | 60 | 61 | 59 | 58 | 58 | 59 | 57 | 59 | 55 | 55 | 57 | 55 | 54 | 54 | 52 | 52 | 64 | 64 | 62 | 61 | 61 | 60 | 60 | 59 | 59 | 57 | 57 | 54 | 53 | 52 | 56 | 37 | 62 | 64 | 64 | 64 | 61 | 63 | 61 | 61 | 60 | 60 | 58 | 58 | 58 | 60 | 57 | 59 | 57 | 57 | 59 | 56 | 56 | 57 | 55 | 54 | 52 | 52 | 64 | 64 | 62 | 60 | 60 | 58 | 57 | 56 | 57 | 55 | 55 | 55 | 56 | 54 | 54 | 56 | 53 | 54 | 62 | 64 | 64 | 62 | 61 | 63 | 61 | 61 | 59 | 59 | 59 | 60 | 57 | 56 | 55 | 54 | 54 | 53 | 52 | 52 | 64 | 64 | 61 | 61 | 60 | 59 | 59 | 56 | 58 | 53 | 55 | 52 | 64 | 64 | 61 | 61 | 62 | 60 | 59 | 59 | 59 | 58 | 60 | 58 | 56 | 56 | 58 | 53 | 55 | 64 | 64 | 62 | 61 | 61 | 60 | 62 | 61 | 60 | 60 | 58 | 57 | 59 | 58 | 56 | 56 | 55 | 55 | 54 | 54 | 64 | 64 | 62 | 63 | 60 | 60 | 58 | 57 | 57 | 58 | 57 | 55 | 56 | 54 | 54 | 54 | 54 | 53 | 53 | 54 | 52 | 52 | 62 | 64 | 64 | 64 | 61 | 61 | 61 | 60 | 57 | 59 | 57 | 58 | 55 | 54 | 56 | 54 | 53 | 52 | 64 | 64 | 63 | 61 | 62 | 60 | 55 | 54 | 64 | 60 | 60 | 59 | 58 | 57 | 57 | 56 | 58 | 57 |
Loot bucket · 500 in your stash of 500 | 31659 gold | Leave Esc | Sell what's showing | 497 items for 15,371g · 3 left out | Not selling 3 pieces better than what you've got on. Click one to change that. | 18 plain, 326 magic, 124 rare, 29 unique | Sell all 497 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Sort | Newest | Item level | Slot | Rarity | 44 | 26 | 39 | 64 | 64 | 64 | 61 | 61 | 63 | 60 | 60 | 60 | 62 | 60 | 62 | 61 | 60 | 57 | 55 | 55 | 54 | 64 | 64 | 62 | 61 | 63 | 63 | 61 | 60 | 60 | 60 | 59 | 61 | 59 | 58 | 57 | 56 | 58 | 56 | 56 | 55 | 53 | 52 | 64 | 64 | 64 | 61 | 63 | 63 | 60 | 60 | 60 | 57 | 57 | 57 | 56 | 58 | 54 | 52 | 52 | 64 | 64 | 61 | 61 | 62 | 60 | 59 | 59 | 59 | 58 | 57 | 57 | 59 | 59 | 57 | 58 | 56 | 54 | 53 | 53 | 54 | 52 | 52 | 64 | 64 | 64 | 61 | 61 | 63 | 61 | 59 | 60 | 59 | 58 | 57 | 57 | 55 | 54 | 56 | 53 | 53 | 64 | 64 | 64 | 63 | 61 | 63 | 62 | 60 | 60 | 59 | 59 | 59 | 60 | 57 | 55 | 54 | 54 | 54 | 64 | 64 | 61 | 61 | 60 | 60 | 62 | 59 | 58 | 58 | 57 | 59 | 57 | 57 | 57 | 56 | 56 | 58 | 55 | 56 | 53 | 53 | 53 | 55 | 53 | 52 | 54 | 52 | 52 | 52 | 62 | 64 | 64 | 61 | 61 | 58 | 57 | 56 | 56 | 56 | 57 | 56 | 54 | 54 | 55 | 54 | 52 | 52 | 64 | 64 | 62 | 61 | 60 | 60 | 61 | 59 | 58 | 58 | 59 | 57 | 59 | 55 | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Sell all 497 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Amulet [12] Any rarity* [13] Plain [14] Magic [15] Rare [16] Unique [17] Newest* [18] Item level [19] Slot [20] Rarity [21] 44 [22] 26 [23] 39 [24] 64 [25] 64 [26] 64 [27] 61 [28] 61 [29] 63 [30] 60 [31] 60 [32] 60 [33] 62 [34] 60 [35] 62 [36] 61 [37] 60 [38] 57 [39] 55 [40] 55 [41] 54 [42] 64 [43] 64 [44] 62 [45] 61 [46] 63 [47] 63 [48] 61 [49] 60 [50] 60 [51] 60 [52] 59 [53] 61 [54] 59 [55] 58 [56] 57 [57] 56 [58] 58 [59] 56 [60] 56
```

```text
Call 15 of 90, run 0 of 150, about 6.6 hours played
Toolworks | 31659 gold | Leave Esc | Waiting. It needs 2 Planks, 1 Ingot to start a batch. | Each batch turns 2 Planks, 1 Ingot into 2 Tools, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Planks 0 of 6 · you have 18 | Put in 2 | Fill | Take back | Ingots 0 of 3 · you have 0, from the Smelter | Put in 1 | Fill | Take back | Comes out | Tools 6 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Planks) [3] Fill (Planks) (greyed: Take back) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) [4] Take (Tools) [5] Take what's ready and fill it up
```

### 16

```text
/home/user/gamerquest/tools/petgamer/play "press 5; key Escape; go Loot bucket; press Sell all 497; press Yes; key Escape; key Escape; go Smelter"
```

```text
Call 16 of 90, run 0 of 150, about 6.6 hours played
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 31659 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (?), Fitter (?)
Bottom of the screen: Next: your Bright Boots is only item level 44. The smith makes level 62 gear for 258 gold a try, or 2,064 for a rare with a bonus you pick. Then Causeway from Tobin (under Around town) opens the way to Sallow Fen. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 16 Scrap, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 12 Planks, 8 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 17

```text
/home/user/gamerquest/tools/petgamer/play "go Your cottage; go Loot bucket; press Sell all; press Yes; key Escape; key Escape; go Smelter"
```

```text
Call 17 of 90, run 0 of 150, about 6.6 hours played
Smelter | 47030 gold | Leave Esc | Waiting. It needs 1 Timber more to start a batch. | Each batch turns 3 Ore, 1 Timber into 2 Ingots, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Ore 9 of 9 · you have 1 | Put in 3 | Fill | Take back | Timber 0 of 3 · you have 0, from The Briarwood | Put in 1 | Fill | Take back | Comes out | Ingots 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Fitter it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 3) (greyed: Fill) [2] Take back (Ore) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

### 18

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Fitter"
```

### 19

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Sawmill; press Take what's ready; key Escape; go Sawmill 2; press Take what's ready; key Escape; go Sawmill 3; press Take what's ready"
```

```text
Call 18 of 90, run 0 of 150, about 6.6 hours played
Fitter | 47030 gold | Leave Esc | Waiting. It needs 1 Ingot more to start a batch. | Each batch turns 2 Steel, 1 Ingot into 2 Fittings, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Steel 6 of 6 · you have 422 | Put in 2 | Fill | Take back | Ingots 0 of 3 · you have 0, from the Smelter | Put in 1 | Fill | Take back | Comes out | Fittings 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Steel) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

```text
Call 19 of 90, run 0 of 150, about 6.6 hours played
Sawmill | 47030 gold | Leave Esc | Waiting. It needs 2 Timber more to start a batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 2 of 12 · you have 0 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | It faces the Smelter, which has no use for Planks, so what it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) (greyed: Take) [3] Take what's ready and fill it up
```

### 20

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; press Menu O; more"
```

```text
Call 20 of 90, run 0 of 150, about 6.6 hours played
That was all of it.
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Escape Scroll | Never | Under 15% | Under 25% | Once your Health drops under this, Auto reads an Escape Scroll the first moment nothing can see you, drinking Health Potions until then. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight).
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On (Mode)* [6] Careful (Mode) [7] Idle (Mode) [8] Off (Mode) [9] Off (Repeat) [10] On (Repeat)* [11] Never (Health Potion) [12] Under 25% (Health Potion) [13] Under 40% (Health Potion)* [14] Under 60% (Health Potion) [15] Never (Mana Potion) [16] Under 10% (Mana Potion) [17] Under 25% (Mana Potion) [18] Under 50% (Mana Potion)* [19] Never (Escape Scroll) [20] Under 15% (Escape Scroll)* [21] Under 25% (Escape Scroll) [22] Off (Abilities) [23] On (Abilities)* [24] Choose abilities
```

### 21

```text
/home/user/gamerquest/tools/petgamer/play "press Done O; go Dungeons; more; say The Menu buttons saying On (Repeat) is a real fix. I didn't have to guess which On was which."
```

```text
Call 21 of 90, run 0 of 150, about 6.6 hours played
That was all of it.
Noted.
Dungeons | 47030 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 16) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 33× · drops Timber | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 18× · drops Ore (you have 1) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 5× · drops Heartwood (you have 13) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay under 10% XP · 15 floors · cleared 5× · drops Contra ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine1 JOB HERE) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion)
```

### 22

```text
/home/user/gamerquest/tools/petgamer/play "press Leave; press Menu O; press Off (Repeat); press Done O; go Dungeons; press 3; idle"
```

```text
Call 22 of 90, run 1 of 150, about 6.7 hours played
Dungeon cleared! The run is over: 55 kills in all.
Dungeon cleared | Reached floor 4 · 55 kills · 55 XP earned (kept) | Banked 87 gold, 6 Timber and brought home 11 items (see your cottage). | Never got hit · 5 potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Bored Naturalist done. Hand it in at the job board. | Ashen Ring | Iron Buckler | Tome | Hand Axe of the Fox | Lucky Bow | Chain Shirt of the Mind | Ring of the Mind | Tome of the Mind | Mace of Vigor | Mace of the Fox | Short Sword of Embers | Back to town
BUTTONS: [1] Back to town
```

### 23

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say The results card said Never got hit · 5 potions used. Both can't be true unless potions means something else. Confusing.; go Workshop; press Around town; press Build it; more"
```

```text
Call 23 of 90, run 1 of 150, about 6.7 hours played
Noted.
That was all of it.
BANNER: New: Fishing - Walk into the pond by the tavern to cast. The Fisher has challenges once you've caught a few.
Workshop | 47017 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage 1 | Built 12 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 2 Timber, 1 Ore, 47017 gold) | 13 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 2 Timber, 16 Scrap, 47017 gold) | 18 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 12 Planks, 47017 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring [4] Around town* [5] Your cottage 1 [6] Built 12 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 24

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; press Build B; press Moving and storage; more"
```

```text
Call 24 of 90, run 1 of 150, about 6.7 hours played
...quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 422 Steel, 0 Fittings, 12 Planks, 47017 gold) | Fittings come from the Fitter. | Build it | Hoe and seed tray | Lets you build Crop Plots out in the fields. Plant seeds in them and they grow a little for every dungeon floor you clear. Later dungeons bring better seeds. | 4 Timber, 3 Scrap, 60 gold (you have 2 Timber, 16 Scrap, 47017 gold) | Build it | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 13 Heartwood, 12 Planks, 47017 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 1 Ore, 47017 gold) | 24 Ore to go: about 3 more clears of Greyvein Mine, going by your last few. | Build it | Causeway | Planks and iron pins laid across the bog, so you reach the Fen with both boots. | 300 Steel, 36 Fittings, 120 Planks, 24000 gold (you have 422 Steel, 0 Fittings, 12 Planks, 47017 gold) | Fittings come from the Fitter. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 1 Ore, 500 Cinderstone, 8 Tools, 47017 gold) | 59 Ore to go: about 6 more clears of Greyvein Mine, going by your last few. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 2 Timber, 1 Ore, 16 Scrap, 47017 gold) | 23 Timber to go: about 3 more clears of the Briarwood, going by you
Millbrook | Biscuit | 47017 gold | Character level 71 | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (?), Fitter (?)
Bottom of the screen: 47017 gold Scrap 16 Timber 2 Ore 1 Heartwood 13 Contraband 86 Cinderstone 500 Steel 422 Tools 8 Planks 12 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 1 Workshops Moving and storage Run bonuses 1 Helpers 1 One of a kind Hoppers and Long Arms take from one building and put into another. Wooden Chutes slide goods along a line. Crates and Big Chests hold goods, the Storehouse sends them to your supplies, a Handcart loads workshops from your supplies, and the Shipping Bin sells what you put in it. +9 more after Hoe and seed tray Tobin's workshop, Around town tab: 4 Timber, 3 Scrap, 60 gold
Supplies: 16 Scrap, 2 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 12 Planks, 8 Tools, 422 Steel
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 1 [5] Workshops [6] Moving and storage* [7] Run bonuses 1 [8] Helpers 1 [9] One of a kind
```

### 25

```text
/home/user/gamerquest/tools/petgamer/play "press Done building; say My own slip: press Build it hit the first one and I bought a Fishing rod instead of the Hoe. The build tab also keeps saying +9 more after Hoe, which is how I noticed.; go Dungeons; press 3; idle; press Back to town; go Workshop; press Around town"
```

```text
Call 25 of 90, run 2 of 150, about 6.7 hours played
Noted.
Dungeon cleared! The run is over: 59 kills in all.
Workshop | 47149 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town 1 | Your cottage 1 | Built 12 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 10 Timber, 1 Ore, 47149 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 10 Timber, 16 Scrap, 47149 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 12 Planks, 47149 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 422 Steel, 0 Fittings, 12 Planks, 47149 gold) | Fittings come from the Fitter. |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring [4] Around town 1* [5] Your cottage 1 [6] Built 12 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Hoe and seed tray) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 26

```text
/home/user/gamerquest/tools/petgamer/play "press 7; key Escape; press Build B; press Moving and storage; more"
```

```text
Call 26 of 90, run 2 of 150, about 6.7 hours played
...Build it | Hoe and seed tray | Lets you build Crop Plots out in the fields. Plant seeds in them and they grow a little for every dungeon floor you clear. Later dungeons bring better seeds. | 4 Timber, 3 Scrap, 60 gold (you have 10 Timber, 16 Scrap, 47149 gold) | Build it | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 13 Heartwood, 12 Planks, 47149 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 1 Ore, 47149 gold) | 24 Ore to go: about 3 more clears of Greyvein Mine, going by your last few. | Build it | Causeway | Planks and iron pins laid across the bog, so you reach the Fen with both boots. | 300 Steel, 36 Fittings, 120 Planks, 24000 gold (you have 422 Steel, 0 Fittings, 12 Planks, 47149 gold) | Fittings come from the Fitter. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 1 Ore, 500 Cinderstone, 8 Tools, 47149 gold) | 59 Ore to go: about 6 more clears of Greyvein Mine, going by your last few. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 10 Timber, 1 Ore, 16 Scrap, 47149 gold) | 15 Timber to go: about 2 more clears of the Briarwood, going by your last few. 19 Ore to go: about 2 more clears of Greyvein Mine, going by your last few. | Build it | ↓ After the better reel or the tavern or the footbridge
Millbrook | Biscuit | 47089 gold | Character level 71 | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (?), Fitter (?)
Bottom of the screen: 47089 gold Scrap 13 Timber 6 Ore 1 Heartwood 13 Contraband 86 Cinderstone 500 Steel 422 Tools 8 Planks 12 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 3 Workshops Moving and storage 4 Run bonuses 1 Helpers 1 One of a kind Hoppers and Long Arms take from one building and put into another. Wooden Chutes slide goods along a line. Crates and Big Chests hold goods, the Storehouse sends them to your supplies, a Handcart loads workshops from your supplies, and the Shipping Bin sells what you put in it. Storehouse 10 Timber, 4 Planks Handcart 12 Planks, 4 Tools Hopper 4 Planks, 2 Ingots Chute Fork 6 Timber, 2 Planks Wooden Chute 3 Timber Long Arm 6 Planks, 4 Ingots Big Chest 10 Planks, 3 Ingots Storage C
Supplies: 13 Scrap, 6 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 12 Planks, 8 Tools, 422 Steel
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 3 [5] Workshops [6] Moving and storage 4* [7] Run bonuses 1 [8] Helpers 1 [9] One of a kind (greyed: Storehouse 10 Timber, 4 Planks) [10] Handcart 12 Planks, 4 Tools (greyed: Hopper 4 Planks, 2 Ingots) [11] Chute Fork 6 Timber, 2 Planks [12] Wooden Chute 3 Timber (greyed: Long Arm 6 Planks, 4 Ingots) (greyed: Big Chest 10 Planks, 3 Ingots) (greyed: Storage Crate 8 Timber) [13] Shipping Bin 6 Timber, 2 Scrap
```

### 27

```text
/home/user/gamerquest/tools/petgamer/play "press Done building; build Handcart next to Smelter; go Handcart; more; say Found it: once the Hoe was built the Moving tab just listed Handcart 12 Planks 4 Tools. Easy. Only the hop via Hoe and seed tray was not obvious."
```

```text
Call 27 of 90, run 2 of 150, about 6.7 hours played
You put up a Handcart.
... over the brook or the war drum or the hoe and seed tray or the pet house, bigger | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel first. | Spinning lure | Less junk on the hook, and rare fish bite half again as often. | Needs the better reel first. | Tavern kitchen | A proper kitchen, so Hilde can keep two meals going at once and cook Smoked Eel, Cinder Chili and the Adventurer's Feast. | Needs the tavern first. | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | Needs the footbridge over the brook first. | Challenge board | A board by the north road with three more ways to make a late dungeon harder: a dry run (no potions), lights out (you see 3 tiles) and a swarm (twice the monsters). Clearing one earns its boss trophy for the museum. | Needs the war drum first. | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | Needs the hoe and seed tray first. | Pet house, grand | An upstairs, a scratching post and a window seat. Room for 3. | Needs the pet house, bigger first. | ↓ After the tackle box | Keepnet | Every fishing spot in a dungeon gives you one more cast before the fish scatter. | Needs the tackle box first. | Tobin has 7 more ideas here for later, starting with supplies from Sallow Fen. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
Noted.
Handcart | 47089 gold | Leave Esc | Loads the Sawmill, the Smelter and the Fitter from your supplies, up to 6 things a floor. | How much to leave you | Timber you have 6, all of it for the Sawmill | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ore you have 1, none to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 422, all of it for the Fitter | Auto: keep 300, for the Causeway | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Causeway needs what the Sawmill and the Fitter make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 28

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; move Sawmill 2 next to Handcart; move Sawmill 3 next to Handcart; go Handcart"
```

```text
Call 28 of 90, run 2 of 150, about 6.7 hours played
You moved the Sawmill. It costs nothing.
You moved the Sawmill. It costs nothing.
Handcart | 47089 gold | Leave Esc | Loads the Sawmill, the Sawmill, the Smelter and the Fitter from your supplies, up to 6 things a floor. | How much to leave you | Timber you have 6, all of it for the Sawmill and the Sawmill | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ore you have 1, none to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 422, all of it for the Fitter | Auto: keep 300, for the Causeway | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Causeway needs what the Sawmill, the Sawmill and the Fitter make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 29

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; say The Handcart panel is excellent: it lists exactly which workshops it touches, what goes where, and what Auto keeps back for the Causeway. I no longer have to guess which one it is missing.; go Dungeons; press 3; idle"
```

```text
Call 29 of 90, run 3 of 150, about 6.7 hours played
Noted.
Dungeon cleared! The run is over: 73 kills in all.
Dungeon cleared | Reached floor 4 · 73 kills · 73 XP earned (kept) | Banked 145 gold, 21 Timber and brought home 18 items (see your cottage). | Never got hit · 10 potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your handcart loaded 24 Timber into the workshops. | Your farm made 12 Planks. | The pet house is filthy. No stray will move in until you muck it out. | Your workshops need you: Sawmill (out of Timber). | Opened the Bandit Stash done. Hand it in at the job board. | Maul of Precision | Jerkin of Vigor | Boots | Storm Staff | Gloves of the Mind | Sharp Gloves | Gloves | Bitter Gloves | Boots | Bow of Embers | Gloves of Vigor | Grim Jerkin | Sharp Bow | Grim Bow | Buckler of the Fox | Boots of Fortune | Boots of Vigor | The Captain's Tricorn | Back to town
BUTTONS: [1] Back to town
```

### 30

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say The results card line Your workshops need you: Sawmill (out of Timber) is exactly the thing I wanted. But it still says Never got hit and 10 potions used.; go Sawmill"
```

```text
Call 30 of 90, run 3 of 150, about 6.7 hours played
Noted.
Sawmill | 47234 gold | Leave Esc | Waiting. It needs 4 Timber to start a batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 0 of 12 · you have 3 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you. | To keep it going through a long Idle: put a Handcart next to it to load it from your supplies, and face it into a Storehouse.
BUTTONS: [1] Leave Esc [2] Put in 4 (Timber) [3] Fill (Timber) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 31

```text
/home/user/gamerquest/tools/petgamer/play "press 1; go Sawmill 2"
```

### 32

```text
/home/user/gamerquest/tools/petgamer/play "press 1; look"
```

```text
Call 31 of 90, run 3 of 150, about 6.7 hours played
Sawmill | 47234 gold | Leave Esc | Working. Makes 3 Planks in 2 floors of dungeon. It has enough for 1 batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 6 of 12 · you have 3 | Put in 4 | Fill | Take back | Comes out | Planks 6 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 4 (Timber) [3] Fill (Timber) [4] Take back (Timber) [5] Take (Planks) [6] Take what's ready and fill it up
```

```text
Call 32 of 90, run 3 of 150, about 6.7 hours played
Millbrook | Biscuit | 47234 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Sawmill (?), 2 Sawmill (!), Smelter (?), Toolworks (?), Fitter (?), Handcart
Bottom of the screen: Next: your Bright Boots is only item level 44. The smith makes level 62 gear for 258 gold a try, or 2,064 for a rare with a bonus you pick. Then Causeway from Tobin (under Around town) opens the way to Sallow Fen. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 3 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 33

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill 2; press 5; press 1; go Sawmill 3"
```

```text
Call 33 of 90, run 3 of 150, about 6.7 hours played
Sawmill | 47234 gold | Leave Esc | Working. Makes 3 Planks in 2 floors of dungeon. It has enough for 1 batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 4 of 12 · you have 3 | Put in 4 | Fill | Take back | Comes out | Planks 6 ready | Take | Take what's ready and fill it up | It faces the Smelter, which has no use for Planks, so what it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 4 (Timber) [3] Fill (Timber) [4] Take back (Timber) [5] Take (Planks) [6] Take what's ready and fill it up
```

### 34

```text
/home/user/gamerquest/tools/petgamer/play "press 5; press 1; go Handcart"
```

```text
Call 34 of 90, run 3 of 150, about 6.7 hours played
Handcart | 47234 gold | Leave Esc | Loads the Sawmill, the Sawmill, the Smelter and the Fitter from your supplies, up to 6 things a floor. | How much to leave you | Timber you have 3, all of it for the Sawmill and the Sawmill | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ore you have 1, none to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 422, all of it for the Fitter | Auto: keep 300, for the Causeway | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Causeway needs what the Sawmill, the Sawmill and the Fitter make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 35

```text
/home/user/gamerquest/tools/petgamer/play "press 1; go Sawmill 2; press 4; press 1; build Storehouse in front of Sawmill 2; face Sawmill 3 to Storehouse; go Sawmill 3"
```

```text
Call 35 of 90, run 3 of 150, about 6.7 hours played
You can't afford a Storehouse. It costs 10 Timber, 4 Planks.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 47234 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 2 Sawmill (?), Sawmill, Smelter (?), Toolworks (?), Fitter (?), Handcart
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 9 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 12 Planks, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 36

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill 3; press 4; press 1; build Storehouse in front of Sawmill 2; face Sawmill 3 to Storehouse; go Storehouse"
```

```text
Call 36 of 90, run 3 of 150, about 6.7 hours played
You put up a Storehouse, and turned the Sawmill to face it.
There's no "storehouse" right beside the Sawmill (up, right, down or left of it, not a corner). Try: move storehouse in front of Sawmill.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 47234 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 3 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 8 Planks, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 37

```text
/home/user/gamerquest/tools/petgamer/play "go Storehouse; more"
```

```text
Call 37 of 90, run 3 of 150, about 6.7 hours played
That was all of it.
Millbrook | Biscuit | 47234 gold | Character level 71 | Build B | Menu O | Save slots
Storehouse says: "Working at 100%. Anything put into it goes straight to your supplies."
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 3 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 8 Planks, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 38

```text
/home/user/gamerquest/tools/petgamer/play "move Sawmill 3 next to Storehouse; face Sawmill 3 to Storehouse; go Handcart"
```

```text
Call 38 of 90, run 3 of 150, about 6.7 hours played
You moved the Sawmill. It costs nothing.
The Sawmill faces down now, into the Storehouse.
Handcart | 47234 gold | Leave Esc | Loads the Sawmill, the Smelter and the Fitter from your supplies, up to 6 things a floor. | How much to leave you | Timber you have 3, all of it for the Sawmill | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ore you have 1, none to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 422, all of it for the Fitter | Auto: keep 300, for the Causeway | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Causeway needs what the Sawmill and the Fitter make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 39

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; move Sawmill next to Handcart; move Sawmill 3 next to Handcart; go Handcart"
```

```text
Call 39 of 90, run 3 of 150, about 6.7 hours played
You moved the Sawmill. It costs nothing.
You moved the Sawmill. It costs nothing.
Handcart | 47234 gold | Leave Esc | Loads the Sawmill, the Sawmill, the Sawmill, the Smelter and the Fitter from your supplies, up to 6 things a floor. | How much to leave you | Timber you have 3, all of it for the Sawmill, the Sawmill and the Sawmill | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ore you have 1, none to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 422, all of it for the Fitter | Auto: keep 300, for the Causeway | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Causeway needs what the Sawmill, the Sawmill, the Sawmill and the Fitter make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 40

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; face Sawmill to Storehouse; face Sawmill 2 to Storehouse; face Sawmill 3 to Storehouse"
```

```text
Call 40 of 90, run 3 of 150, about 6.7 hours played
There's no "storehouse" right beside the Sawmill (up, right, down or left of it, not a corner). Try: move storehouse in front of Sawmill.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 47234 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 3 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 8 Planks, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 41

```text
/home/user/gamerquest/tools/petgamer/play "face Sawmill 2 to Storehouse; face Sawmill 3 to Storehouse"
```

```text
Call 41 of 90, run 3 of 150, about 6.7 hours played
The Sawmill faces left now, into the Storehouse.
There's no "storehouse" right beside the Sawmill (up, right, down or left of it, not a corner). Try: move storehouse in front of Sawmill.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 47234 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill (?), Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 3 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 8 Planks, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 42

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 3; idle; press Back to town; build Storehouse in front of Sawmill; face Sawmill 3 to Storehouse"
```

```text
Call 42 of 90, run 4 of 150, about 6.7 hours played
Dungeon cleared! The run is over: 60 kills in all.
You can't afford a Storehouse. It costs 10 Timber, 4 Planks.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 47336 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Sawmill (!), 2 Sawmill (?), Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: Next: hand in your 5 finished jobs at the job board. Then your Bright Boots is only item level 44. The smith makes level 62 gear for 258 gold a try, or 2,064 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 8 Planks, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 43

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill"
```

```text
Call 43 of 90, run 4 of 150, about 6.7 hours played
Sawmill | 47336 gold | Leave Esc | Waiting. It needs 4 Timber to start a batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 0 of 12 · you have 0, from The Briarwood | Put in 4 | Fill | Take back | Comes out | Planks 6 ready | Take | Take what's ready and fill it up | It faces the Smelter, which has no use for Planks, so what it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) (greyed: Take back) [2] Take (Planks) [3] Take what's ready and fill it up
```

### 44

```text
/home/user/gamerquest/tools/petgamer/play "press 2; key Escape; go Handcart; choose 2 Keep 25; key Escape; go Dungeons; press 3; idle; press Back to town; build Storehouse in front of Sawmill; face Sawmill 3 to Storehouse; go Handcart; choose 2 Auto"
```

```text
Call 44 of 90, run 4 of 150, about 6.7 hours played
No such option.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Handcart | 47336 gold | Leave Esc | Loads the Sawmill, the Sawmill, the Sawmill, the Smelter and the Fitter from your supplies, up to 6 things a floor. | How much to leave you | Timber you have 0, all of it for the Sawmill, the Sawmill and the Sawmill | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ore you have 1, none to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 422, all of it for the Fitter | Auto: keep 300, for the Causeway | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Causeway needs what the Sawmill, the Sawmill, the Sawmill and the Fitter make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 45

```text
/home/user/gamerquest/tools/petgamer/play "choose 2 3; say choose 2 Keep 25 on the Handcart said No such option, though Keep 25 is printed right there."
```

```text
Call 45 of 90, run 4 of 150, about 6.7 hours played
No such option.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Noted.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 46

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons; press 3; idle; press Back to town; go Sawmill 3"
```

```text
Call 46 of 90, run 5 of 150, about 6.7 hours played
Dungeon cleared! The run is over: 61 kills in all.
Sawmill | 47447 gold | Leave Esc | Waiting. It needs 4 Timber to start a batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 0 of 12 · you have 0, from The Briarwood | Put in 4 | Fill | Take back | Comes out | Planks 6 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) (greyed: Take back) [2] Take (Planks) [3] Take what's ready and fill it up
```

### 47

```text
/home/user/gamerquest/tools/petgamer/play "press 2; press 1; go Sawmill; press Take what's ready; press 1; go Sawmill 2; press 1; go Storehouse"
```

```text
Call 47 of 90, run 5 of 150, about 6.7 hours played
You can't find a way there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 47447 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 2 Sawmill (?), Sawmill, Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: Next: hand in your 6 finished jobs at the job board. Then your Bright Boots is only item level 44. The smith makes level 62 gear for 258 gold a try, or 2,064 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 26 Planks, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 48

```text
/home/user/gamerquest/tools/petgamer/play "say You can't find a way there: once the cart and sawmills were packed together I could not walk to one of my own Sawmills. A click on it should be enough.; go Handcart; choose 3 Use it all"
```

```text
Call 48 of 90, run 5 of 150, about 6.7 hours played
Noted.
No such option.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Handcart | 47447 gold | Leave Esc | Loads the Sawmill, the Sawmill, the Sawmill, the Smelter and the Fitter from your supplies, up to 6 things a floor. | How much to leave you | Timber you have 0, all of it for the Sawmill, the Sawmill and the Sawmill | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ore you have 1, none to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 422, all of it for the Fitter | Auto: keep 300, for the Causeway | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Causeway needs what the Sawmill, the Sawmill, the Sawmill and the Fitter make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 49

```text
/home/user/gamerquest/tools/petgamer/play "press 3; key ArrowDown; key Enter; look"
```

```text
Call 49 of 90, run 5 of 150, about 6.7 hours played
That is a dropdown: use  choose <number> <option>.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 50

```text
/home/user/gamerquest/tools/petgamer/play "say The dropdowns on the Handcart would not take choose: Use it all gives No such option, so I could not tell the cart to spend ore. Auto keeps 50 Ore back even though the Causeway needs Ingots made from it.; key Escape; go Job board; press Hand in all; look"
```

```text
Call 50 of 90, run 5 of 150, about 6.7 hours played
Noted.
Job board | 47523 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | All stamped | ✓ Trial by Fire | Reward: Firestorm | Hand in | Helped the Bored Naturalist | Handed in | Opened the Iron-Bound Chest | Handed in | Opened the Bandit Stash | Handed in | Helped the Fretful Herbalist | Handed in | Helped the Woodcutter | Handed in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil, The Scholar's Test, Cinderdeep, Iron Will, Thornwick Grove | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Ashen Bastion! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Bats in the Belfry | Bats are nesting in the tunnels and getting into the flour. Nobody's happy about it. Kill 5 Bats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | 5 jobs stamped DONE.  ...("more" shows the rest)
BUTTONS: [1] Leave Esc (greyed: All stamped) [2] Hand in (✓ Trial by Fire) [3] Goblin Warren!* [4] Briarwood! [5] Greyvein Mine! [6] Thornwick Grove! [7] Underways! [8] Cinderdeep! [9] Ashen Bastion! [10] Take it (Bats in the Belfry) [11] Take it (Back to the Warren)
```

### 51

```text
/home/user/gamerquest/tools/petgamer/play "press 2; key Escape; press Menu O; press 10; press Done O; go Dungeons; press 3; idle"
```

```text
Call 51 of 90, run 15 of 150, about 6.9 hours played
Dungeon cleared! The run is over: 52 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 53 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 63 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 74 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 54 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 53 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 71 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 50 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 65 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 57 kills in all.
Dungeon cleared | Reached floor 4 · 57 kills · 57 XP earned (kept) | Banked 100 gold, 9 Timber and brought home 10 items (see your cottage). | Never got hit · 5 potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your handcart loaded 4 Timber into the workshops. | Your farm made 3 Planks. | The storehouse sent 3 Planks to your supplies. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Fretful Herbalist done. Hand it in at the job board. | Bright Greataxe | Buckler of Precision | Staff | Bright Maul | Staff | Chain Shirt of Precision | Leather Cap of the Scholar | Bright Short Sword | Short Sword of the Mind | Ring of the Scholar | Back to town
BUTTONS: [1] Back to town
```

### 52

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Sawmill; press Take what's ready; press 1; go Sawmill 3; press Take what's ready; press 1; go Sawmill 2; press 1; go Handcart"
```

```text
Call 52 of 90, run 15 of 150, about 6.9 hours played
You can't find a way there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 48658 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill, Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then your Bright Boots is only item level 44. The smith makes level 62 gear for 258 gold a try, or 2,064 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 12 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 86 Planks, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 53

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill 3; press Take what's ready; press 1; go Sawmill 2; press Take what's ready; press 1; go Handcart"
```

```text
Call 53 of 90, run 15 of 150, about 6.9 hours played
You can't find a way there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 48658 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 3 Sawmill, Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 12 Timber, 1 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 86 Planks, 4 Tools, 422 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 54

```text
/home/user/gamerquest/tools/petgamer/play "move Sawmill 3; go Sawmill 3"
```

```text
Call 54 of 90, run 15 of 150, about 6.9 hours played
You moved the Sawmill. It costs nothing.
Sawmill | 48658 gold | Leave Esc | Working. Makes 3 Planks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 12 of 12 · you have 12 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you. | To keep it going through a long Idle: put a Handcart next to it to load it from your supplies, and face it into a Storehouse.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) (greyed: Take) [3] Take what's ready and fill it up
```

### 55

```text
/home/user/gamerquest/tools/petgamer/play "press 2; press 1; go Smelter; press Take what's ready; press 1; move Sawmill 3 next to Handcart; go Dungeons; press 4; idle"
```

```text
Call 55 of 90, run 25 of 150, about 7.1 hours played
You moved the Sawmill. It costs nothing.
Dungeon cleared! The run is over: 66 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 59 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 56 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 63 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 68 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 70 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 66 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 65 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 63 kills in all.
Dungeon cleared | Reached floor 5 · 63 kills · 63 XP earned (kept) | Banked 156 gold, 16 Ore and brought home 11 items (see your cottage). | Lowest Health: 188 of 189 · 7 potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Brought home the Sealed Letter done. Hand it in at the job board. | Maul of the Fox | Gloves | Leather Cap | Mace of the Fox | Mace of Precision | Bitter Hand Axe | Greataxe of Embers | Bow of the Mind | Boots of the Mind | Abbot's Censer | Maul of Embers | Back to town
BUTTONS: [1] Back to town
```

### 56

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Fitter; press Take what's ready; press 1; go Smelter; press Take what's ready; press 1; go Handcart"
```

```text
Call 56 of 90, run 25 of 150, about 7.1 hours played
Handcart | 50285 gold | Leave Esc | Loads the Sawmill, the Sawmill, the Sawmill, the Smelter and the Fitter from your supplies, up to 6 things a floor. | How much to leave you | Timber you have 0, all of it for the Sawmill, the Sawmill and the Sawmill | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ore you have 131, 81 to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 410, all of it for the Fitter | Auto: keep 300, for the Causeway | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Causeway needs what the Sawmill, the Sawmill, the Sawmill and the Fitter make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 300, for the Causeway Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Kee (Steel) = Auto: keep 300, for the Causeway of {Auto: keep 300, for the Causeway / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 100} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 57

```text
/home/user/gamerquest/tools/petgamer/play "press 1; go Fitter; press Take what's ready; press 1; go Smelter"
```

### 58

```text
/home/user/gamerquest/tools/petgamer/play "press 1; look"
```

```text
Call 57 of 90, run 25 of 150, about 7.1 hours played
Smelter | 50285 gold | Leave Esc | Waiting. It needs 1 Timber more to start a batch. | Each batch turns 3 Ore, 1 Timber into 2 Ingots, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Ore 9 of 9 · you have 131 | Put in 3 | Fill | Take back | Timber 0 of 3 · you have 0, from The Briarwood | Put in 1 | Fill | Take back | Comes out | Ingots 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Fitter it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 3) (greyed: Fill) [2] Take back (Ore) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

```text
Call 58 of 90, run 25 of 150, about 7.1 hours played
Millbrook | Biscuit | 50285 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 2 Sawmill (!), Sawmill (?), Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: Next: hand in your 20 finished jobs at the job board. Then your Bright Boots is only item level 44. The smith makes level 62 gear for 258 gold a try, or 2,064 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 131 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 98 Planks, 4 Tools, 410 Steel, 12 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 59

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill; press Take what's ready; press 1; go Sawmill 2; press Take what's ready; press 1; look"
```

```text
Call 59 of 90, run 25 of 150, about 7.1 hours played
You can't find a way there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 50285 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 2 Sawmill (?), Sawmill (!), Smelter (?), Toolworks (?), Fitter (?), Handcart, Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 131 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 110 Planks, 4 Tools, 410 Steel, 12 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 60

```text
/home/user/gamerquest/tools/petgamer/play "go Sawmill 3; press Take what's ready; press 1; go Job board; press Hand in all; key Escape; go Dungeons; press 3; idle"
```

```text
Call 60 of 90, run 35 of 150, about 7.3 hours played
Dungeon cleared! The run is over: 61 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 61 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 52 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 67 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 58 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 65 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 51 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 63 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 67 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 71 kills in all.
Dungeon cleared | Reached floor 4 · 71 kills · 71 XP earned (kept) | Banked 126 gold, 16 Timber and brought home 10 items (see your cottage). | Lowest Health: 188 of 189 · 5 potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your handcart loaded 16 Timber, 2 Steel into the workshops. | Your farm made 6 Planks, 2 Fittings, 2 Ingots. | The storehouse sent 6 Planks to your supplies. | The pet house is filthy. No stray will move in until you muck it out. | Your workshops need you: 2 × Sawmill (full), Sawmill (out of Timber). | Helped the Woodcutter done. Hand it in at the job board. | Bow of the Mind | Gloves of Precision | Staff of Embers | Greataxe of Embers | Sturdy Jerkin | Bow of Vigor | Boots of Vigor | Sturdy Buckler | Buckler of Precision | Chain Shirt of the Mind | Back to town
BUTTONS: [1] Back to town
```

### 61

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Fitter; press Take what's ready; press 1; go Sawmill 3; press Take what's ready; press 1; go Sawmill; press Take what's ready; press 1; go Sawmill 2; press Take what's ready; press 1; look"
```

```text
Call 61 of 90, run 35 of 150, about 7.3 hours played
You can't find a way there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 52057 gold | Character level 71 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: 2 Sawmill, Sawmill (?), Smelter (!), Toolworks (?), Fitter, Handcart, Storehouse
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then your Bright Boots is only item level 44. The smith makes level 62 gear for 258 gold a try, or 2,064 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 39 Timber, 119 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 167 Planks, 4 Tools, 400 Steel, 22 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 62

```text
/home/user/gamerquest/tools/petgamer/play "go Smelter; press Take what's ready; press 1; go Fitter; press Take what's ready; press 1; go Job board; press Hand in all; key Escape; go Dungeons; press 8; idle"
```

```text
Call 62 of 90, run 45 of 150, about 8.4 hours played
Dungeon cleared! The run is over: 306 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 306 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 288 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 313 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 302 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 291 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 305 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 316 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 312 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 291 kills in all.
Dungeon cleared | Reached floor 21 · 291 kills · 2771 XP earned (kept) | Banked 181 gold, 14 Steel and brought home 15 items (see your cottage). | Lowest Health: 162 of 189 · 2 potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 15 worth least for 135 gold. | Helped the Fretful Herbalist done. Hand it in at the job board. | Mace of Precision | Bow of Vigor | Ashen Bow | Tome | Bow of the Fox | Quiet Greataxe | Jerkin of Precision | Ring of Vigor | Boots | Maul of the Fox | Quiet Hand Axe | Chain Shirt of Vigor | Amulet of the Fox | Chain Shirt of Embers | Bitter Maul | Back to town
BUTTONS: [1] Back to town
```

### 63

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Workshop; press Around town; press Causeway; look"
```

```text
Call 63 of 90, run 45 of 150, about 8.4 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Workshop | 56085 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring 1 | Around town 6 | Your cottage 1 | Built 13 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 37 Timber, 107 Ore, 56085 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 37 Timber, 13 Scrap, 56085 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 167 Planks, 56085 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 552 Steel, 22 Fittings, 167 Planks, 56085 gold) | Build it | Pet house, bi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring 1 [4] Around town 6* [5] Your cottage 1 [6] Built 13 [7] Build it (Better reel) [8] Build it (Rebuild the tavern) (greyed: Build it) [9] Build it (War drum) (greyed: Build it) [10] Build it (Build ledger) (greyed: Build it) (greyed: Build it) [11] Build it (Build the museum) [12] Build it (Drafting table)
```

### 64

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Fitter; press Take what's ready"
```

```text
Call 64 of 90, run 45 of 150, about 8.4 hours played
Fitter | 56085 gold | Leave Esc | Working. Makes 2 Fittings in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Steel, 1 Ingot into 2 Fittings, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Steel 6 of 6 · you have 552 | Put in 2 | Fill | Take back | Ingots 3 of 3 · you have 1 | Put in 1 | Fill | Take back | Comes out | Fittings 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Steel) (greyed: Put in 1) (greyed: Fill) [3] Take back (Ingots) (greyed: Take) [4] Take what's ready and fill it up
```

### 65

```text
/home/user/gamerquest/tools/petgamer/play "press 1; go Smelter; press Take what's ready; press 1; go Dungeons; press 8; idle"
```

```text
Call 65 of 90, run 55 of 150, about 9.4 hours played
Dungeon cleared! The run is over: 293 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 300 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 311 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 300 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 317 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 301 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 314 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 319 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 286 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 328 kills in all.
Dungeon cleared | Reached floor 21 · 328 kills · 2742 XP earned (kept) | Banked 316 gold, 31 Steel and brought home 23 items (see your cottage). | Lowest Health: 163 of 189 | A hound pup followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 23 worth least for 318 gold. | Brought home the Sealed Letter done. Hand it in at the job board. | Short Sword of the Fox | Ring of Fortune | Buckler | Staff | Bow of Embers | Staff of Embers | Tome of Vigor | Bow of the Mind | Bow of Precision | Tome | Ring of Vigor | Maul of the Fox | Staff | Greataxe of Embers | Jerkin | Buckler | Sturdy Leather Cap | Leather Cap | Boots | Jerkin of Embers | Ring of Embers | Staff of the Fox | Ashen Marshal's Plate | Back to town
BUTTONS: [1] Back to town
```

### 66

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Fitter; press Take what's ready; press 1; go Workshop; press Around town; more"
```

```text
Call 66 of 90, run 55 of 150, about 9.4 hours played
That was all of it.
Workshop | 61826 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring 1 | Around town 7 | Your cottage 1 | Built 13 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 34 Timber, 98 Ore, 61826 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 34 Timber, 13 Scrap, 61826 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 167 Planks, 61826 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 756 Steel, 46 Fittings, 167 Planks, 61826 gold) | Build it | Pet house, big ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring 1 [4] Around town 7* [5] Your cottage 1 [6] Built 13 [7] Build it (Better reel) [8] Build it (Rebuild the tavern) (greyed: Build it) [9] Build it (War drum) (greyed: Build it) [10] Build it (Build ledger) [11] Build it (Causeway) (greyed: Build it) [12] Build it (Build the museum) [13] Build it (Drafting table)
```

### 67

```text
/home/user/gamerquest/tools/petgamer/play "press 11; key Escape; say Causeway built. Honest verdict on the chore: much less. With the cart and Idle, 36 Fittings and 46 to spare arrived by themselves; the fiddling was at setup and collecting from three Sawmills I had walled in.; look; go Dungeons; more"
```

```text
Call 67 of 90, run 55 of 150, about 9.4 hours played
Noted.
...ger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 13 Heartwood, 167 Planks, 61826 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 98 Ore, 61826 gold) | Build it | Causeway | Planks and iron pins laid across the bog, so you reach the Fen with both boots. | 300 Steel, 36 Fittings, 120 Planks, 24000 gold (you have 756 Steel, 46 Fittings, 167 Planks, 61826 gold) | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 98 Ore, 500 Cinderstone, 4 Tools, 61826 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 34 Timber, 98 Ore, 13 Scrap, 61826 gold) | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 34 Timber, 167 Planks, 61826 gold) | Build it | ↓ After the better reel or the tavern or the footbridge over the brook or the war drum or the pet house, bigger | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel first. | Spinning lure | Less junk on the hook, and rare fish b
Dungeons | 37826 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 13) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 58× · drops Timber (you have 34) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 28× · drops Ore (you have 98) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 5× · drops Heartwood (you have 13) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay under 10% XP · 15 floors · cleared 5× ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine1 JOB HERE) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion) [9] Set out (Sallow FenNEXT)
```

### 68

```text
/home/user/gamerquest/tools/petgamer/play "press Leave; press Menu O; press 9; press Done O; go Dungeons; press 9; idle"
```

```text
Call 68 of 90, run 56 of 150, about 9.5 hours played
Dungeon cleared! The run is over: 456 kills in all.
Dungeon cleared | Reached floor 28 · 456 kills · 12774 XP earned (kept) | Banked 328 gold, 33 Peat, 84 catches from the water and brought home 30 items (see your cottage). | Lowest Health: 97 of 189 · 2 potions used | A bog crow followed you home, took one sniff at the pet house and left. It needs mucking out. | The road on to Galecrown Spire is blocked. Tobin can build the stair irons to get you through. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your handcart loaded 10 Steel, 2 Ingots into the workshops. | Your farm made 10 Fittings. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 31 worth least for 463 gold. | Your workshops need you: Fitter (out of Ingots). | Helped the Twitchy Scout done. Hand it in at the job board. | The Fisher has heard about your catch: The Fisher's old stool. Sit by the pond and you keep casting until you move. | The Fisher has heard about your catch: Better bait. Fish bite about twice as fast, and you pull up less junk. | The Fisher has heard about your catch: A trophy wall. Mount rare fish on the wall in your cottage. Each one gives your runs a small bonus. | The Fisher has heard about your catch: The Fisher's Hat. The hat is in your cottage stash. | Bright Hand Axe | Maul of Vigor | Amulet of the Mind | Chain S ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 69

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say Sallow Fen cleared first try on Idle, 28 floors, lowest Health 97 of 189. Remembering last time: stair irons next, so I kept the Fittings chain running.; go Workshop; press Around town; more"
```

```text
Call 69 of 90, run 56 of 150, about 9.5 hours played
Noted.
...hirt of Precision | Hand Axe of Vigor | Bitter Hand Axe | Sharp Short Sword | Hand Axe of the Mind | Hollow Leather Cap | Short Sword of Vigor | Old Greataxe | Ring of the Mind | Staff | Chain Shirt of the Mind | Jerkin | Iron Boots | Sturdy Buckler | Bow of the Fox | Boots of Vigor | Amulet of the Mind | Boots of Embers | Buckler of Vigor | Buckler | Chain Shirt of Embers | Greataxe of the Mind | Gloves of the Mind | Amulet of Fortune | Tome | Hollow Jerkin | Grim Tome | Back to town
Workshop | 38617 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring 1 | Around town 5 | Your cottage 1 | Built 14 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 34 Timber, 98 Ore, 38617 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 34 Timber, 13 Scrap, 38617 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 47 Planks, 38617 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 446 Steel, 10 Fittings, 47 Planks, 38617 gold) | Build it | Pet house, bigge ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring 1 [4] Around town 5* [5] Your cottage 1 [6] Built 14 [7] Build it (Better reel) [8] Build it (Rebuild the tavern) (greyed: Build it) (greyed: Build it) (greyed: Build it) [9] Build it (Build ledger) (greyed: Build it) (greyed: Build it) [10] Build it (Build the museum) [11] Build it (Drafting table)
```

### 70

```text
/home/user/gamerquest/tools/petgamer/play "press Adventuring; more"
```

```text
Call 70 of 90, run 56 of 150, about 9.5 hours played
...r | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 13 Heartwood, 47 Planks, 38617 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 98 Ore, 38617 gold) | Build it | Stair irons | Iron rungs set into the Spire's broken stair. Tobin fires the mortar himself. | 400 Peat, 60 Bricks, 30 Fittings, 36000 gold (you have 56 Peat, 0 Bricks, 10 Fittings, 38617 gold) | Bricks come from the Kiln. | 344 Peat to go: about 11 more clears of Sallow Fen, going by your last few. With Tobin's War drum it's about 7, if you can clear it on Hard. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 98 Ore, 500 Cinderstone, 4 Tools, 38617 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 34 Timber, 98 Ore, 13 Scrap, 38617 gold) | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 34 Timber, 47 Planks, 38617 gold) | Build it | ↓ After the better reel or the tavern or the footbridge over the brook or the war drum or the pet house, bigger | Tackl
Workshop | 38617 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring 1 | Around town 5 | Your cottage 1 | Built 14 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 98 Ore, 38617 gold) | Build it | Tactics board | Give each Auto ability conditions, like only under half Health or only with three enemies in sight. | 25 Heartwood, 8 Planks, 1200 gold (you have 13 Heartwood, 47 Planks, 38617 gold) | 12 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring 1* [4] Around town 5 [5] Your cottage 1 [6] Built 14 [7] Build it (Travel journal) (greyed: Build it)
```

### 71

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; takedown Sawmill 3; takedown Sawmill 2; press Build B; press Workshops; more"
```

```text
Call 71 of 90, run 56 of 150, about 9.5 hours played
You took the Sawmill down and got back 24 Timber, 10 Ore.
You took the Sawmill down and got back 19 Timber, 8 Ore.
That was all of it.
Millbrook | Biscuit | 38617 gold | Character level 73 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Sawmill (!), Smelter (?), Toolworks (?), Fitter (!), Handcart, Storehouse
Bottom of the screen: 38617 gold Scrap 13 Timber 79 Ore 116 Heartwood 13 Contraband 86 Cinderstone 500 Steel 446 Peat 56 Fish 160 Tools 4 Fittings 10 Planks 56 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 6 Workshops 6 Moving and storage 5 Run bonuses 6 Helpers 1 One of a kind 1 Workshops turn one supply into another as you clear floors: Wheat into Flour, Timber into Planks, Herbs into potions. Each puts what it makes into the building it faces, so a chain runs itself. A Thresher picks the plots around it. Bakery 8 Planks, 4 Ore Toolworks 13 Planks, 8 Ingots · 1 up Fitter 26 Steel, 13 Planks, 6 Tools · 1 up Kiln 20 Peat, 8 Planks, 4 Fittings Thresher 6 Planks, 3 Ingots Mill 12 Timber, 6 Scrap Sawmill 19 Timber, 8 Ore 
Supplies: 13 Scrap, 79 Timber, 116 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 56 Planks, 4 Tools, 446 Steel, 10 Fittings, 56 Peat, 160 Fish
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 6 [5] Workshops 6* [6] Moving and storage 5 [7] Run bonuses 6 [8] Helpers 1 [9] One of a kind 1 [10] Bakery 8 Planks, 4 Ore (greyed: Toolworks 13 Planks, 8 Ingots ) (greyed: Fitter 26 Steel, 13 Planks, 6 ) [11] Kiln 20 Peat, 8 Planks, 4 Fittings (greyed: Thresher 6 Planks, 3 Ingots) [12] Mill 12 Timber, 6 Scrap [13] Sawmill 19 Timber, 8 Ore · 1 up (greyed: Mint 30 Ingots, 20 Planks, 250) [14] Smelter 25 Ore, 13 Scrap · 1 up [15] Apothecary 6 Planks, 6 Ore (greyed: Still 4 Ingots, 4 Planks)
```

### 72

```text
/home/user/gamerquest/tools/petgamer/play "press Done building; build Kiln next to Handcart; build Storehouse in front of Kiln; go Kiln"
```

```text
Call 72 of 90, run 56 of 150, about 9.5 hours played
You put up a Kiln.
You put up a Storehouse, and turned the Kiln to face it.
You can't find a way there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 38617 gold | Character level 73 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Sawmill (!), Smelter (?), Toolworks (?), Fitter (!), Handcart, 2 Storehouse, Kiln (?)
Bottom of the screen: Next: hand in your 20 finished jobs at the job board. Then your Bright Boots is only item level 44. The smith makes level 72 gear for 298 gold a try, or 2,384 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 69 Timber, 116 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 44 Planks, 4 Tools, 446 Steel, 6 Fittings, 36 Peat, 160 Fish
BUTTONS: [1] Build B [2] Menu O
```

### 73

```text
/home/user/gamerquest/tools/petgamer/play "takedown Sawmill; go Fitter; press Take what's ready; press 1; go Smelter; press Take what's ready; press 1; go Handcart"
```

```text
Call 73 of 90, run 56 of 150, about 9.5 hours played
You took the Sawmill down and got back 15 Timber, 6 Ore.
Handcart | 38617 gold | Leave Esc | Loads the Smelter, the Fitter and the Kiln from your supplies, up to 6 things a floor. | How much to leave you | Ore you have 122, 72 to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Timber you have 81, all of it for the Kiln | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 446, all of it for the Fitter | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Peat you have 36, all of it for the Kiln | Auto: keep 400, for the Stair irons | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Stair irons needs what the Fitter and the Kiln make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Steel) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an} [6] Auto: keep 400, for the Stair irons Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300  (Peat) = Auto: keep 400, for the Stair irons of {Auto: keep 400, for the Stair irons / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep }
```

### 74

```text
/home/user/gamerquest/tools/petgamer/play "press 1; go Training hall; press Talents and builds; press Priest POINTS; press 24; key Escape; go Job board; press Hand in all; key Escape; press Menu O; press 10; press Done O; go Dungeons; press 9; idle"
```

```text
Call 74 of 90, run 66 of 150, about 10.4 hours played
Dungeon cleared! The run is over: 427 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 460 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 457 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 463 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 447 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 450 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 460 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 487 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 448 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 459 kills in all.
Dungeon cleared | Reached floor 28 · 459 kills · 10540 XP earned (kept) | Banked 275 gold, 25 Peat, 92 catches from the water and brought home 25 items (see your cottage). | Lowest Health: 159 of 190 · 3 potions used | A bog crow followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 25 worth least for 674 gold. | Helped the Bored Naturalist done. Hand it in at the job board. | Ashen Amulet | Leather Cap | Maul of Vigor | Jerkin of Embers | Storm Chain Shirt | Maul of Precision | Bow of Vigor | Amulet of Fortune | Gloves of Precision | Buckler of Vigor | Amulet of the Mind | Jerkin | Lucky Buckler | Maul of the Fox | Maul of the Fox | Leather Cap | Mace of the Fox | Short Sword of Precision | Chain Shirt | Boots of Precision | Hand Axe of Precision | Sharp Maul | Bow of Vigor | Staff of Vigor | Jerkin of Precision | Back to town
BUTTONS: [1] Back to town
```

### 75

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Kiln; press Take what's ready; press 1; go Fitter; press Take what's ready; press 1; go Workshop; press Adventuring; look"
```

```text
Call 75 of 90, run 66 of 150, about 10.4 hours played
You can't find a way there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 50447 gold | Character level 76 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), Toolworks (?), Fitter (!), Handcart, 2 Storehouse, Kiln (?)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 29 Timber, 92 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 53 Planks, 4 Tools, 434 Steel, 16 Fittings, 472 Peat, 1856 Fish, 66 Bricks
BUTTONS: [1] Build B [2] Menu O
```

### 76

```text
/home/user/gamerquest/tools/petgamer/play "go Fitter; press Take what's ready; press 1; go Smelter; press Take what's ready; press 1; look"
```

```text
Call 76 of 90, run 66 of 150, about 10.4 hours played
Millbrook | Biscuit | 50447 gold | Character level 76 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter, Toolworks (?), Fitter, Handcart, 2 Storehouse, Kiln (?)
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 27 Timber, 92 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 53 Planks, 11 Ingots, 4 Tools, 434 Steel, 28 Fittings, 472 Peat, 1856 Fish, 66 Bricks
BUTTONS: [1] Build B [2] Menu O
```

### 77

```text
/home/user/gamerquest/tools/petgamer/play "go Fitter; press Take what's ready; press 1; go Job board; press Hand in all; key Escape; wear Ashen Amulet; go Dungeons; press 9; idle"
```

```text
Call 77 of 90, run 76 of 150, about 11.4 hours played
You equip Ashen Amulet instead of Lucky Amulet.
Dungeon cleared! The run is over: 448 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 458 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 457 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 451 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 460 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 464 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 447 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 446 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 427 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 420 kills in all.
Dungeon cleared | Reached floor 28 · 420 kills · 7400 XP earned (kept) | Banked 255 gold, 14 Peat, 80 catches from the water and brought home 21 items (see your cottage). | Lowest Health: 165 of 178 · 1 potion used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 21 worth least for 618 gold. | Brought home the Torn Journal Page done. Hand it in at the job board. | Storm Greataxe | Greataxe of the Mind | Bow of Precision | Boots | Hand Axe of the Fox | Leather Cap | Mace of Embers | Storm Ring | Buckler | Short Sword of Precision | Briar Hook | Iron Mace | Bonefire Codex | Iron Staff | Maul of the Mind | Hollow Amulet | Maul of Vigor | Grim Tome | Leather Cap of the Fox | Grim Hand Axe | Hollow Mace | Back to town
BUTTONS: [1] Back to town
```

### 78

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Fitter; press Take what's ready; press 1; go Workshop; press Adventuring; look"
```

```text
Call 78 of 90, run 76 of 150, about 11.4 hours played
Workshop | 63166 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 3 | Adventuring 1 | Around town 7 | Your cottage 1 | Built 14 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 83 Ore, 63166 gold) | Build it | Tactics board | Give each Auto ability conditions, like only under half Health or only with three enemies in sight. | 25 Heartwood, 8 Planks, 1200 gold (you have 13 Heartwood, 53 Planks, 63166 gold) | 12 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town 3 [3] Adventuring 1* [4] Around town 7 [5] Your cottage 1 [6] Built 14 [7] Build it (Travel journal) (greyed: Build it)
```

### 79

```text
/home/user/gamerquest/tools/petgamer/play "press Around town; more"
```

```text
Call 79 of 90, run 76 of 150, about 11.4 hours played
That was all of it.
Workshop | 63166 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 3 | Adventuring 1 | Around town 7 | Your cottage 1 | Built 14 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 27 Timber, 83 Ore, 63166 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 27 Timber, 13 Scrap, 63166 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 53 Planks, 63166 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 422 Steel, 40 Fittings, 53 Planks, 63166 gold) | Build it | Pet house, bigge ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 3 [3] Adventuring 1 [4] Around town 7* [5] Your cottage 1 [6] Built 14 [7] Build it (Better reel) [8] Build it (Rebuild the tavern) (greyed: Build it) [9] Build it (War drum) (greyed: Build it) [10] Build it (Build ledger) [11] Build it (Stair irons) (greyed: Build it) [12] Build it (Build the museum) [13] Build it (Drafting table)
```

### 80

```text
/home/user/gamerquest/tools/petgamer/play "press 11; key Escape; wear Lucky Amulet; say Stair irons bought. Kiln and Fitter loaded by cart while the Fen idled: 66 Bricks and 40 Fittings without a single hand fill. That bill was not a chore at all.; press Menu O; press 9; press Done O; go Dungeons; press Set out (The Galecrown Spire); idle"
```

```text
Call 80 of 90, run 76 of 150, about 11.4 hours played
You equip Lucky Amulet instead of Ashen Amulet.
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Dungeons | 27166 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Iron Buckler (level 74), Storm Leather Cap (level 74), Bitter Mace (level 74). | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 13) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 58× · drops Timber (you have 27) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 28× · drops Ore (you have 83) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 5× · drops Heartwood (you have 13) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Som ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine1 JOB HERE) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown SpireNEXT)
```

### 81

```text
/home/user/gamerquest/tools/petgamer/play "wear Iron Buckler; wear Storm Leather Cap; wear Bitter Mace; press Leave; go Training hall; press Talents and builds; press Adventurer POINTS; more"
```

```text
Call 81 of 90, run 76 of 150, about 11.4 hours played
You equip Iron Buckler instead of Sturdy Buckler.
You equip Storm Leather Cap instead of Iron Leather Cap.
You equip Bitter Mace instead of Bitter Mace.
...ething sick sits at the heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay under 10% XP · 15 floors · cleared 5× · drops Contraband (you have 86) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep | Set out | Levels 42-54, well under you, kills pay under 10% XP · 21 floors · cleared 27× · drops Cinderstone (you have 500) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | The Ashen Bastion | Set out | Levels 52-62, well under you, kills pay 14% XP · 21 floors · cleared 42× · drops Steel (you have 422) | A border fortress that fell in one night. Its knights still hold the walls against anyone who comes, you included. | Sallow Fen | Set out | Levels 59-72, well under you, kills pay 72% XP · 28 floors · cleared 21× · drops Peat (you have 525) | A drowned village in a marsh. The dead don't stay down here, and somebody's been raising them on purpose. | Galecrown SpireNEXT | Set out | Levels 70-80, your level · 28 floors · not cleared yet · drops Stormglass | A tower on a sea cliff, home to an order that studies everything exactly once. Lightning hits it so often it's started to like it. | LATER | Frostfang Pass | Clear Galecrown Spire first | Levels 77-87 · 36 floors · drops Rime | The Deepvault | Clear Frostfang Pass first | Levels 85-95 · 40 floors · drops Relics | The Hollow Gate | Clear The Deepvault first | Levels 92-100 · 40 floors · drops Void Shards
Training hall | Character level 78 | 2 talent points to spend | 27166 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 78 | Slot 1 | Warrior 75 | ✕ | Slot 2 | Priest 74 | ✕ | Slot 3 | Pyromancer 73 | ✕ | Classes | Ability bar | Talents and builds 2 | Talents · 2 of 26 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Adventurer tree · 0 points | Tier 1 | Prospector | 0 / 3 | +10% gold picked up per rank. | + | − | Quick Study | 0 / 3 | +4% XP per rank. | + | − | Tier 2 | Spend 3 more points above | Hardy | 0 / 3 | +3 max Health per rank. | + | − | Keen Eye | 0 / 3 | Magic or better gear is 20% more likely per rank. | + | − | Scout | Milestone | The stairs show on your map as soon as you arrive on a floor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Pockets | 0 / 3 | Start each run with 1 extra Health Potion per rank, on top of what you can carry. They're used first and don't come home. | + | − | Lucky | 0 / 3 | +1% crit and +1% dodge per rank. | + | − | Sling | Milestone  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 78 [3] Slot 1 Warrior 75 [4] ✕ [5] Slot 2 Priest 74 [6] ✕ [7] Slot 3 Pyromancer 73 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2* [12] Reset all [13] Adventurer POINTS* [14] Warrior POINTS [15] Priest POINTS [16] Pyromancer POINTS [17] + (Prospector) [18] + (Quick Study)
```

### 82

```text
/home/user/gamerquest/tools/petgamer/play "press Priest POINTS; press 24; press 24; key Escape; go Dungeons; press 10; idle"
```

```text
Call 82 of 90, run 77 of 150, about 11.4 hours played
Dungeon cleared! The run is over: 256 kills in all.
Dungeon cleared | Reached floor 28 · 256 kills · 27261 XP earned (kept) | Banked 837 gold, 22 Stormglass and brought home 21 items (see your cottage). | Lowest Health: 132 of 178 · 4 potions used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | The road on to Frostfang Pass is blocked. Tobin can build the sledge and furs to get you through. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your handcart loaded 20 Timber, 12 Steel, 6 Ingots, 14 Peat into the workshops. | Your farm made 12 Fittings, 24 Bricks. | The storehouse sent 24 Bricks to your supplies. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 21 worth least for 630 gold. | Your workshops need you: Fitter (full). | Opened the Forgotten Footlocker done. Hand it in at the job board. | Amulet of Vigor | Lucky Bow | Bow of Vigor | Staff of Precision | Buckler of Vigor | Ring of Precision | Gloves | Buckler of Vigor | Buckler of Embers | Bright Jerkin | Sturdy Buckler | Old Leather Cap | Gloves of Vigor | Hand Axe of Vigor | Greataxe of the Mind | Greataxe of Precision | Sharp Short Sword | Ring of the Mind | Chain Shirt of the Mind | Short Sword of the Mind | Bow of Precision | Back to town
BUTTONS: [1] Back to town
```

### 83

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say Galecrown Spire cleared first try on Idle, lowest Health 132 of 178. Last time it took me five tries. My old advice said Priest plus Rogue was needed; Pyromancer did fine, so that was wrong or at least not needed.; go Workshop; press Around town; more"
```

```text
Call 83 of 90, run 77 of 150, about 11.4 hours played
Noted.
That was all of it.
Workshop | 28633 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring 1 | Around town 1 | Your cottage 1 | Built 15 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 7 Timber, 83 Ore, 28633 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 7 Timber, 13 Scrap, 28633 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 53 Planks, 28633 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 410 Steel, 10 Fittings, 53 Planks, 28633 gold) | Build it | Pet house, bigger  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring 1 [4] Around town 1* [5] Your cottage 1 [6] Built 15 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Build ledger) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 84

```text
/home/user/gamerquest/tools/petgamer/play "more"
```

```text
Call 84 of 90, run 77 of 150, about 11.4 hours played
...| Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 13 Heartwood, 53 Planks, 28633 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 83 Ore, 28633 gold) | Build it | Sledge and furs | A sledge for the climb, furs for the cold, and a lantern that doesn't freeze. | 400 Stormglass, 45 Lenses, 45 Bricks, 50000 gold (you have 22 Stormglass, 0 Lenses, 30 Bricks, 28633 gold) | Lenses come from the Glassblower. | 378 Stormglass to go: about 18 more clears of Galecrown Spire, going by your last few. With Tobin's War drum it's about 12, if you can clear it on Hard. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 83 Ore, 500 Cinderstone, 4 Tools, 28633 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 7 Timber, 83 Ore, 13 Scrap, 28633 gold) | 18 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 7 Timber, 53 Planks, 28633 gold) | Build it | ↓ After the
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring 1 [4] Around town 1* [5] Your cottage 1 [6] Built 15 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Build ledger) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 85

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; press Menu O; press 10; press Done O; go Dungeons; press 10; idle"
```

```text
Call 85 of 90, run 87 of 150, about 12.2 hours played
Dungeon cleared! The run is over: 250 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 240 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 253 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 244 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 244 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 230 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 226 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 231 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 233 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 244 kills in all.
Dungeon cleared | Reached floor 28 · 244 kills · 23807 XP earned (kept) | Banked 803 gold, 18 Stormglass and brought home 26 items (see your cottage). | Lowest Health: 158 of 178 · 2 potions used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 26 worth least for 830 gold. | Opened the Forgotten Footlocker done. Hand it in at the job board. | Amulet of the Fox | Gilded Amulet | Tome | Gloves of Embers | Ring of the Fox | Amulet of Embers | Sturdy Boots | Greataxe of Precision | Short Sword of Precision | Leather Cap of Fortune | Sharp Short Sword | Boots of Vigor | Ring of the Scholar | Old Gloves | Old Tome | Leather Cap | Leather Cap | Leather Cap of Fortune | Mace of Embers | Greataxe of the Mind | Leather Cap | Ashen Buckler | Jerkin of Embers | Boots of Embers | Maul of Embers | Hand Axe of the Mind | Back to town
BUTTONS: [1] Back to town
```

### 86

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Hand in all; key Escape; go Dungeons; press 10; idle"
```

```text
Call 86 of 90, run 97 of 150, about 13.0 hours played
Dungeon cleared! The run is over: 242 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 255 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 252 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 232 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 241 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 246 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 253 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 242 kills in all.
Dungeon cleared | Reached floor 28 · 242 kills · 19511 XP earned (kept) | Banked 286 gold, 19 Stormglass and brought home 14 items (see your cottage). | Lowest Health: 167 of 180 · 4 potions used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 14 worth least for 470 gold. | Helped the Twitchy Scout done. Hand it in at the job board. | Quiet Mace | Bright Amulet | Gilded Gloves | Greataxe of the Fox | Bow of Vigor | Tome | Ring of Precision | Mace of Precision | Amulet of the Fox | Iron Hand Axe | Tome | Staff of the Mind | Bow of the Mind | Bright Tome | Back to town
BUTTONS: [1] Back to town
```

### 87

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; look"
```

```text
Call 87 of 90, run 97 of 150, about 13.0 hours played
Millbrook | Biscuit | 51816 gold | Character level 84 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Toolworks (?), Fitter (!), Handcart, 2 Storehouse, Kiln (?)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then equip the better gear in your cottage (2 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 83 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 53 Planks, 5 Ingots, 4 Tools, 410 Steel, 10 Fittings, 499 Peat, 3410 Fish, 45 Bricks, 383 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 88

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 10; idle"
```

```text
Call 88 of 90, run 107 of 150, about 13.8 hours played
Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 247 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 235 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 250 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 250 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 239 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 243 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 246 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 255 kills in all.
Dungeon cleared | Reached floor 28 · 255 kills · 16683 XP earned (kept) | Banked 420 gold, 23 Stormglass and brought home 20 items (see your cottage). | Lowest Health: 155 of 180 · 5 potions used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 20 worth least for 690 gold. | Helped the Grieving Brother done. Hand it in at the job board. | Boots of Vigor | Leather Cap of Embers | Hand Axe of Vigor | Buckler of Vigor | Tome | Greataxe of the Mind | Lucky Bow | Leather Cap of the Scholar | Quiet Staff | Buckler of the Fox | Ring of the Scholar | Tome of Embers | Leather Cap of Fortune | Bright Mace | Boots of Vigor | Mace of the Mind | Hand Axe of the Fox | Lucky Staff | Mace of Vigor | Maul of Precision | Back to town
BUTTONS: [1] Back to town
```

### 89

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; remember RUN 2 s4: Causeway and Stair irons done, Fen and Galecrown Spire cleared first try on Idle (Mend, Guardian Spirit, Iron Strike, Catch Breath, Firebolt). Level 84. Repeat is On, idle the Spire.; remember RUN 2 s4: Next is Sledge and furs (400 Stormglass, 45 Lenses, 45 Bricks, 50000g). Lenses need a Glassblower with Wild Herbs from a Crop Plot. Stormglass and Bricks nearly done.; remember RUN 2 s4: Handcart must be orthogonally beside each workshop, its panel lists them. Leave a walking gap or you cannot enter a building. Take down spare Sawmills for a refund.; look"
```

```text
Call 89 of 90, run 107 of 150, about 13.8 hours played
Written in your notebook.
Written in your notebook.
Written in your notebook.
Millbrook | Biscuit | 62315 gold | Character level 86 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Toolworks (?), Fitter (!), Handcart, 2 Storehouse, Kiln (?)
Bottom of the screen: Next: hand in your 20 finished jobs at the job board. Then equip the better gear in your cottage (2 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 83 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 53 Planks, 5 Ingots, 4 Tools, 410 Steel, 10 Fittings, 499 Peat, 3410 Fish, 45 Bricks, 576 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 90

```text
/home/user/gamerquest/tools/petgamer/play "say Second time round the unlock path and Idle are a joy and the cart panel is the best change. What is not fun: dropdowns I cannot pick, buildings I wall myself out of, and the results card only listing the last run of a ten run Repeat.; go Dungeons; press 10; idle"
```

```text
Call 90 of 90, run 117 of 150, about 14.6 hours played
Noted.
Dungeon cleared! The run is over: 245 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 235 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 240 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 244 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 248 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 233 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 243 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 245 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 246 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 242 kills in all.
Dungeon cleared | Reached floor 28 · 242 kills · 14726 XP earned (kept) | Banked 324 gold, 12 Stormglass and brought home 19 items (see your cottage). | Lowest Health: 159 of 180 · 3 potions used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 19 worth least for 663 gold. | Put down the Lightning Rod done. Hand it in at the job board. | Staff of the Fox | Boots of Fortune | Iron Bow | Jerkin of Embers | Hand Axe of the Mind | Hand Axe of the Mind | Leather Cap of Fortune | Ring of Vigor | Leather Cap | Ashen Leather Cap | Staff of Precision | Boots of the Mind | Leather Cap of Fortune | Hand Axe of Vigor | Iron Bow | Ashen Greataxe | Stormglass Tome | Sharp Short Sword | Gilded Ring | Back to town
BUTTONS: [1] Back to town
```

## Report

**Biscuit, RUN 2 session 4.** 90/90 calls, 117/150 runs, 14.6 hours. Level 86 before the last ten runs. Warrior, Priest, Pyromancer (Mend, Guardian Spirit, Iron Strike, Catch Breath, Firebolt).

Causeway and Stair irons built. Sallow Fen and Galecrown Spire cleared first try on Idle (Spire took five tries last game). Repeat is On; I kept idling the Spire.

**Handcart:** mostly clear. Moving and storage says "+9 more after Hoe and seed tray" without naming it; after the Hoe, it's listed. Its panel is excellent.

**Chore?** No, once set up. Fittings and Bricks arrived while I idled. Setup was fiddly.

**Next:** Sledge and furs. I have the Stormglass, Bricks and gold; only 45 Lenses are missing (Glassblower, Wild Herbs). Also 2 talent points and 2 better gear pieces.

**Best**
- The cart lists what it loads and keeps back.
- "Sawmill (out of Timber)" on the results card.
- Idle carrying two new dungeons.

**Worst**
- I walled off my own Sawmills: "You can't find a way there".
- `choose` said "No such option" on the cart's dropdowns, so I couldn't release Ore.
- "Never got hit · 5 potions used" makes no sense.

My slip: a bare "Build it" bought a Fishing rod.

I'd keep playing: I want Frostfang.

```text
{"success":true,"message":"Report delivered to your caller."}
```
