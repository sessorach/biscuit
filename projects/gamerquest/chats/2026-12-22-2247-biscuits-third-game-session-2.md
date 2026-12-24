# Biscuit's third game, session 2

Started 2026-12-22 22:47 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only the `play` command it describes. Don't read or change any other files, and don't run anything else.

This is the second session of your third game. You're level 70, with 7.9 hours on the clock. You cleared the Ashen Bastion, built the causeway, and fell on floor 14 of 28 the first time you tried Sallow Fen. The notes that start with "RUN 3" are from this game. The older ones are from before the later dungeons were reworked, so trust the screen over those.

The designer read everything you said last time, and some of it's in the game already:

- When you fall in a late dungeon you haven't cleared, the screen reminds you what's hard about it.
- The ▲ on a piece of gear goes by your build now. It used to go by rarity and level, and it was often wrong for you.
- About that cap: the smith tells you which piece you've put on, whatever he makes has your name on it, and Sell all leaves it alone.

Carry on however you like. If somewhere stops you, do whatever you'd do in any game like this, and tell us what you tried and why. There's no hurry and no target. You have up to 90 calls and 150 dungeon runs, and there can be another session after it.

Use `say` when a dungeon surprises you, when you change your build (and what made you), when you're stuck and don't know what would help, and when something's fun. Be honest if a place feels unfair, or dull.

One call was already used to open the game, so start with your notes. Before you finish, `remember` two to four things for your next session, starting each with "RUN 3". Then finish with the report your instructions describe, in under 250 words.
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
Call 2 of 90, run 0 of 150, about 7.9 hours played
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
- RUN 2 s4: Causeway and Stair irons done, Fen and Galecrown Spire cleared first try on Idle (Mend, Guardian Spirit, Iron Strike, Catch Breath, Firebolt). Level 84. Repeat is On, idle the Spire.
- RUN 2 s4: Next is Sledge and furs (400 Stormglass, 45 Lenses, 45 Bricks, 50000g). Lenses need a Glassblower with Wild Herbs from a Crop Plot. Stormglass and Bricks nearly done.
- RUN 2 s4: Handcart must be orthogonally beside each workshop, its panel lists them. Leave a walking gap or you cannot enter a building. Take down spare Sawmills for a refund.
- RUN 2 s5: GAME WON. Hollow Gate cleared first try on idle at level 100 with Mend, Guardian Spirit, Iron Strike, Catch Breath, Call Wolf and Druid slot 3. Left: Druid capstone, War drum Hard mode, spend 3 talent points.
- RUN 2 s5: One moved or new building can wall you in or block doors. Take it down if go says no way. Build workshops next to Handcart, Storehouse in front, take them down when the road is bought, or they eat your stock.
- RUN 2 s5: Capstone Roots and Teeth needs Sallow Fen as Druid with Entangle and the Mire Mother Rooted at death. Play floor 28 turn by turn with F Auto off, since fight did not earn it.
- RUN 3: at level 70. Ashen Bastion is farm-safe with Mend, Guardian Spirit, Arcane Blast, Catch Breath, Magic Missile (Warrior, Priest, Mage, talents Mage first, Thick Skin). Iron Strike barely dents knights.
- RUN 3: Causeway is built, Sallow Fen is open. First try fell to a Drowned on floor 14 of 28. Try smith gear (Health), more talents, meals. Repeat is On.
- RUN 3: after ordering from the smith, check items and wear it yourself, or Sell all can sell it.
- RUN 3: Signal bell Repeat is huge, and Storehouses facing workshops plus Handcart keep supplies flowing. Fitter needs Steel and Ingots.
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Old Leather Cap (rare, level 56, helmet): +7 Health, +4% dodge, +7% XP earned, +21% chance of magic or better gear | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Lucky Amulet (rare, level 44, amulet): +12 Health, +3% crit chance, +7% XP earned | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Ring of Vigor (magic, level 46, ring): +13 Health | [offhand] Iron Tome (rare, level 52, offhand): +10% spell damage, +2 spell power, +5 mana, +4% dodge, +14 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Amulet of Embers (magic, level 64, amulet): +3 spell power {if equipped: -12 Health, +3 spell power} | ▲ Mace of Embers (magic, level 59, weapon): 13–15 damage, +3 spell power {if equipped: +2.5 damage, -12 Health, -5 mana, +3 spell power} | ▲ Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power {if equipped: +1 Health, +8 armor, -5 mana, +1 spell power, +12 % of a monster hit turned away} | ▲ Leather Cap of Embers (magic, level 56, helmet): +7 Health, +3 spell power {if equipped: +3 spell power} | Storm Tome (rare, level 64, offhand): +10% spell damage, +6 spell power, +6 mana {if equipped: -14 Health, +1 mana, +4 spell power} | Bright Short Sword (rare, level 64, weapon): 11–16 damage, +2 weapon damage, +6 mana {if equipped: +4 damage, -12 Health, +1 mana} | Bright Greataxe (rare, level 64, weapon): 11–33 damage, two-handed, +2 weapon damage, +3 spell power {if equipped: +12.5 damage, -26 Health, -10 mana, +1 spell power} | Bright Maul (rare, level 64, weapon): 19–25 damage, two-handed, +6 mana, +4% dodge {if equipped: +10.5 damage, -26 Health, -4 mana, -2 spell power} | Chain Shirt of Embers (magic, level 64, chest): +5 armor, +3 spell power {if equipped: -16 Health, -2 armor, +3 spell power, -4 % of a monster hit turned away} | Amulet of the Scholar (magic, level 64, amulet): +8% XP earned {if equipped: -12 Health} | Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | Boots of Embers (magic, level 64, boots): +2% dodge, +3 spell power {if equipped: -12 Health, -3 armor, +3 spell power, -7 % of a monster hit turned away} | Bitter Boots (rare, level 64, boots): +6% dodge, +4 armor {if equipped: -12 Health, +1 armor, +2 % of a monster hit turned away} | Ring of the Fox (magic, level 62, ring): +4% dodge {if equipped: -13 Health} | Executioner's Signet (unique, level 62, ring): Your hits do 20% more damage to enemies under 30% Health, Crits do 15% more damage, A plain black seal. It's only ever pressed into one kind of wax. {if equipped: -13 Health} | Gloves of Vigor (magic, level 60, gloves): +2% crit chance, +16 Health {if equipped: -1 damage, +16 Health} | Sharp Gloves (magic, level 59, gloves): +2% crit chance, +2 weapon damage {if equipped: +1 damage} | Sturdy Leather Cap (magic, level 58, helmet): +8 Health, +4 armor {if equipped: +1 Health, +4 armor, +7 % of a monster hit turned away} (and 419 more, lower level)
Millbrook | Biscuit | 10723 gold | Character level 70 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/play "go Training hall"
```

```text
Call 3 of 90, run 0 of 150, about 7.9 hours played
Training hall | Character level 70 | 1 talent point to spend | 10723 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 70 | Slot 1 | Warrior 67 | ✕ | Slot 2 | Priest 66 | ✕ | Slot 3 | Mage 65 | ✕ | Classes | Ability bar | Talents and builds 1 | Classes | Adventurer 70POINTS | always | Warrior 67POINTS | slot 1 | Pyromancer 1 | Mage 65POINTS | slot 3 | Priest 66POINTS | slot 2 | Druid 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 67 | 5,496 of 13,485 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +5 Health · next point at level 80 | +1 armor · next point at level 73 | +2 weapon damage · next point at level 73 | Iron Strike 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 12–26 (130% of your weapon's 9–20) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see wi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 70 [3] Slot 1 Warrior 67 [4] ✕ [5] Slot 2 Priest 66 [6] ✕ [7] Slot 3 Mage 65 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Adventurer 70POINTS always [13] Warrior 67POINTS slot 1* [14] Pyromancer 1 [15] Mage 65POINTS slot 3 [16] Priest 66POINTS slot 2 [17] Druid 1 [18] Take Warrior out
```

### 4

```text
/home/user/gamerquest/tools/petgamer/play "press 11; more"
```

```text
Call 4 of 90, run 0 of 150, about 7.9 hours played
...thin 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 14–30 (150% of your weapon's 9–20) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 8–18 (90% of your weapon's 9–20) | STILL TO COME | Bloodlust from a quest
Training hall | Character level 70 | 1 talent point to spend | 10723 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 70 | Slot 1 | Warrior 67 | ✕ | Slot 2 | Priest 66 | ✕ | Slot 3 | Mage 65 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 23 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Warrior tree · 3 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 70 [3] Slot 1 Warrior 67 [4] ✕ [5] Slot 2 Priest 66 [6] ✕ [7] Slot 3 Mage 65 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Mage POINTS [17] Reset [18] + (Heavy Blows) [19] − (Thick Skin) [20] + (Rallying Cry) [21] + (Battle Rhythm)
```

### 5

```text
/home/user/gamerquest/tools/petgamer/play "press 16; more"
```

```text
Call 5 of 90, run 0 of 150, about 7.9 hours played
...Tier 4 | Spend 6 more points above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 9 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 12 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 15 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 70 | 1 talent point to spend | 10723 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 70 | Slot 1 | Warrior 67 | ✕ | Slot 2 | Priest 66 | ✕ | Slot 3 | Mage 65 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 23 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Mage tree · 10 points Reset | Tier 1 | Focus | 1 / 3 | Magic Missile does 1 more damage per rank. (+1 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arca ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 70 [3] Slot 1 Warrior 67 [4] ✕ [5] Slot 2 Priest 66 [6] ✕ [7] Slot 3 Mage 65 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Mage POINTS* [17] Reset [18] + (Focus) [19] − (Focus) [20] − (Deep Reserves) [21] − (Arcane Mind) [22] + (Blastcraft) [23] − (Studious) [24] + (Long Blink) [25] + (Far Blink) [26] + (Wellspring)
```

### 6

```text
/home/user/gamerquest/tools/petgamer/play "press 13; more"
```

```text
Call 6 of 90, run 0 of 150, about 7.9 hours played
...ne Feedback | Yours | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Yours | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 2 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 5 more points above, and Mage level 75 | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 8 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 70 | 1 talent point to spend | 10723 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 70 | Slot 1 | Warrior 67 | ✕ | Slot 2 | Priest 66 | ✕ | Slot 3 | Mage 65 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 23 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Adventurer tree · 0 points | Tier 1 | Prospector | 0 / 3 | +10% gold picked up per rank. | + | − | Quick Study | 0 / 3 | +4% XP per rank. | + | − | Tier 2 | Spend 3 more points above | Hardy | 0 / 3 | +3 max Health per rank. | + | − | Keen Eye | 0 / 3 | Magic or better gear is 20% more likely per rank. | + | − | Scout | Milestone | The stairs show on your map as soon as you arrive on a floor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Pockets | 0 / 3 | Start each run with 1 extra Health Potion per rank, on top of what you can carry. They're used first and don't come home. | + | − | Lucky | 0 / 3 | +1% crit and +1% dodge per rank. | + | − | Sling | Milestone | Throw Rock  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 70 [3] Slot 1 Warrior 67 [4] ✕ [5] Slot 2 Priest 66 [6] ✕ [7] Slot 3 Mage 65 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS* [14] Warrior POINTS [15] Priest POINTS [16] Mage POINTS [17] + (Prospector) [18] + (Quick Study)
```

### 7

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; wear Bitter Buckler; wear Sturdy Leather Cap; go Job board"
```

```text
Call 7 of 90, run 0 of 150, about 7.9 hours played
You equip Bitter Buckler (level 59) instead of Iron Tome.
You equip Sturdy Leather Cap (level 58) instead of Old Leather Cap.
Job board | 10723 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (39) | ✓ Put down the Packleader | Reward: 4340 XP, 231 gold | Hand in | ✓ Brought home the Torn Journal Page | Reward: 4650 XP, 248 gold | Hand in | ✓ Brought home the Sealed Letter | Reward: 3100 XP, 165 gold | Hand in | ✓ Helped the Grieving Brother | Reward: 6200 XP, 330 gold | Hand in | ✓ Opened the Paymaster's Chest | Reward: 3100 XP | Hand in | ✓ Opened the Iron-Bound Chest | Reward: 3100 XP | Hand in | ✓ Opened the Forgotten Footlocker | Reward: 3100 XP | Hand in | ✓ Helped the Twitchy Scout | Reward: 108 XP, 24 gold | Hand in | ✓ Helped the Shaken Peddler | Reward: 90 XP, 20 gold | Hand in | ✓ Helped the Woodcutter | Reward: 144 XP, 32 gold | Hand in | ✓ Helped the Nervous Cartographer | Reward: 90 XP, 20 gold | Hand in | ✓ Helped the Lost Trapper | Reward: 90 XP, 20 gold | Hand in | ✓ Brought home the Old Locket | Reward: 90 XP, 20 gold | Hand in | ✓ Opened the Bandit Stash | Reward: 90 XP | Hand in | ✓ Helped the Bored Naturalist | Reward: 3720 XP, 198 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 3100 XP, 165 gold | Hand in | ✓ Helped the Hired Porter | Reward: 3100 XP, 165 gold | Hand in | ✓ Helped the Limping Sellsword | Reward: 4960 XP, 264 gold | Hand in | ✓ Opened the Smuggler's Strongbox | Reward: 3100 XP | Hand in | ✓ Helpe ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (39) [3] Hand in (✓ Put down the Packleader) [4] Hand in (✓ Brought home the Torn Journal Page) [5] Hand in (✓ Brought home the Sealed Letter) [6] Hand in (✓ Helped the Grieving Brother) [7] Hand in (✓ Opened the Paymaster's Chest) [8] Hand in (✓ Opened the Iron-Bound Chest) [9] Hand in (✓ Opened the Forgotten Footlocker) [10] Hand in (✓ Helped the Twitchy Scout) [11] Hand in (✓ Helped the Shaken Peddler) [12] Hand in (✓ Helped the Woodcutter) [13] Hand in (✓ Helped the Nervous Cartographer) [14] Hand in (✓ Helped the Lost Trapper) [15] Hand in (✓ Brought home the Old Locket) [16] Hand in (✓ Opened the Bandit Stash) [17] Hand in (✓ Helped the Bored Naturalist) [18] Hand in (✓ Helped the Fretful Herbalist) [19] Hand in (✓ Helped the Hired Porter) [20] Hand in (✓ Helped the Limping Sellsword) [21] Hand in (✓ Opened the Smuggler's Strongbox) [22] Hand in (✓ Helped the Deserter) [23] Goblin Warren!* [24] Briarwood! [25] Greyvein Mine! [26] Thornwick Grove! [27] Underways! [28] Cinderdeep! [29] Ashen Bastion! [30] Sallow Fen! [31] Take it (Bats in the Belfry) [32] Take it (Back to the Warren)
```

### 8

```text
/home/user/gamerquest/tools/petgamer/play "press 2; say Job board had 39 finished jobs waiting. Huge free XP, lovely to press Hand in all.; go Town Hall"
```

```text
Call 8 of 90, run 0 of 150, about 7.9 hours played
Noted.
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 13989 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | All stamped | Put down the Packleader | Handed in | Brought home the Torn Journal Page | Handed in | Brought home the Sealed Letter | Handed in | Helped the Grieving Brother | Handed in | Opened the Paymaster's Chest | Handed in | Opened the Iron-Bound Chest | Handed in | Opened the Forgotten Footlocker | Handed in | Helped the Twitchy Scout | Handed in | Helped the Shaken Peddler | Handed in | Helped the Woodcutter | Handed in | Helped the Nervous Cartographer | Handed in | Helped the Lost Trapper | Handed in | Brought home the Old Locket | Handed in | Opened the Bandit Stash | Handed in | Helped the Bored Naturalist | Handed in | Helped the Fretful Herbalist | Handed in | Helped the Hired Porter | Handed in | Helped the Limping Sellsword | Handed in | Opened the Smuggler's Strongbox | Handed in | Helped the Deserter | Handed in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil, The Scholar's Test, Cinderdeep, Thornwick Grove | Dungeon jobs | Goblin Warren! ...("more" shows the rest)
BUTTONS: [1] Leave Esc (greyed: All stamped) [2] Goblin Warren!* [3] Briarwood! [4] Greyvein Mine! [5] Thornwick Grove! [6] Underways! [7] Cinderdeep! [8] Ashen Bastion! [9] Sallow Fen! [10] Take it (Bats in the Belfry) [11] Take it (Back to the Warren)
```

### 9

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Town Hall"
```

```text
Call 9 of 90, run 0 of 150, about 7.9 hours played
Town Hall | 13989 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | The desk is full: 5 things waiting. Nothing new comes in until you clear some. | A cough going round · waiting 116 trips | Half the town has a cough, and the other half is about to. Agnes has run out of throat sweets. | Hand out potions | Costs 3 Health Potions. | everyone +3 | Do it | Send herbs to Agnes | Costs 8 Herbs. | Agnes Wick +10, everyone +1 | Do it | It will pass | Costs nothing. | everyone -2 | Do it | A statue of the mayor · waiting 113 trips | The council has voted to put up a statue of you in the square. Somebody has to pay for it. | Pay for it yourself · this will come back | Costs 1520 gold. | Widow Fenwick +10, Pip +5 | Do it | The town pays · this will come back | Costs nothing. | everyone -5 | Do it | No statue, thank you | Costs nothing. | everyone +3 | Do it | A wedding breakfast · waiting 110 trips | Hilde is doing a wedding breakfast for the whole valley, and she's short of eggs. She's very short of eggs. | Send her eggs | Costs 12 Eggs. | Hilde +12, everyone +1 | Do it | Send flour instead | Costs 8 Flour. | Hilde +6 | Do it | She should have planned better | Costs nothing. | Hilde -8 | Do it | A short harvest · waiting 107 trips | Marla's harvest c ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Business (5)* [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger [7] Do it (Hand out potions) (greyed: Do it) [8] Do it (It will pass) [9] Do it (Pay for it yourself) [10] Do it (The town pays) [11] Do it (No statue, thank you) (greyed: Do it) (greyed: Do it) [12] Do it (She should have planned better) [13] Do it (Help her out) [14] Do it (Buy her surplus cheap) [15] Do it (It's not the town's problem) [16] Do it (Send planks for a new one) [17] Do it (Stepping stones) [18] Do it (People can jump)
```

### 10

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Forge; more"
```

```text
Call 10 of 90, run 0 of 150, about 7.9 hours played
...ame in thin, and she's worried about the winter. She isn't asking for charity. She's asking very nearly for charity. | Help her out · this will come back | Costs 570 gold. | Marla Tillwright +15, Garrick +5 | Do it | Buy her surplus cheap | Costs nothing. You get 10 Vegetables. | Marla Tillwright -12, Widow Fenwick -5 | Do it | It's not the town's problem | Costs nothing. | Marla Tillwright -6 | Do it | The footbridge · waiting 104 trips | The footbridge over the stream by Marla's fields has rotted through. People are wading, and they're not happy about it. | Send planks for a new one | Costs 12 Planks. | Marla Tillwright +8, everyone +1 | Do it | Stepping stones | Costs 8 Ore. | Marla Tillwright +3 | Do it | People can jump | Costs nothing. | Marla Tillwright -8, Widow Fenwick -5 | Do it
Millbrook | Biscuit | 13989 gold | Character level 72 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Forge says: "The smith's forge is lit again. The smith takes orders at the market, and the Hooded Pyromancer likes the heat. (Your hits do 10% more damage to Burning enemies.)"
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (2 pieces, at the gear stand). Then clear Sallow Fen (level 59+). Save some gold too: the Stair irons after it cost 36,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 11

```text
/home/user/gamerquest/tools/petgamer/play "items"
```

```text
Call 11 of 90, run 0 of 150, about 7.9 hours played
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Sturdy Leather Cap (magic, level 58, helmet): +8 Health, +4 armor | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Lucky Amulet (rare, level 44, amulet): +12 Health, +3% crit chance, +7% XP earned | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Ring of Vigor (magic, level 46, ring): +13 Health | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Amulet of Embers (magic, level 64, amulet): +3 spell power {if equipped: -12 Health, +3 spell power} | ▲ Mace of Embers (magic, level 59, weapon): 13–15 damage, +3 spell power {if equipped: +2.5 damage, -12 Health, -5 mana, +3 spell power} | Storm Tome (rare, level 64, offhand): +10% spell damage, +6 spell power, +6 mana {if equipped: -15 Health, -8 armor, +6 mana, +3 spell power, -5 % of a monster hit turned away} | Bright Short Sword (rare, level 64, weapon): 11–16 damage, +2 weapon damage, +6 mana {if equipped: +4 damage, -12 Health, +1 mana} | Bright Greataxe (rare, level 64, weapon): 11–33 damage, two-handed, +2 weapon damage, +3 spell power {if equipped: +12.5 damage, -27 Health, -8 armor, -5 mana, -5 % of a monster hit turned away} | Bright Maul (rare, level 64, weapon): 19–25 damage, two-handed, +6 mana, +4% dodge {if equipped: +10.5 damage, -27 Health, -8 armor, +1 mana, -3 spell power, -5 % of a monster hit turned away} | Buckler of Precision (magic, level 64, offhand): +4 armor, +4% crit chance {if equipped: -15 Health, -4 armor, -3 spell power} | Chain Shirt of Embers (magic, level 64, chest): +5 armor, +3 spell power {if equipped: -16 Health, -2 armor, +3 spell power} | Amulet of the Scholar (magic, level 64, amulet): +8% XP earned {if equipped: -12 Health} | Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | Boots of Embers (magic, level 64, boots): +2% dodge, +3 spell power {if equipped: -12 Health, -3 armor, +3 spell power} | Bitter Boots (rare, level 64, boots): +6% dodge, +4 armor {if equipped: -12 Health, +1 armor} | Ring of the Fox (magic, level 62, ring): +4% dodge {if equipped: -13 Health} | Executioner's Signet (unique, level 62, ring): Your hits do 20% more damage to enemies under 30% Health, Crits do 15% more damage, A plain black seal. It's only ever pressed into one kind of wax. {if equipped: -13 Health} | Gloves of Vigor (magic, level 60, gloves): +2% crit chance, +16 Health {if equipped: -1 damage, +16 Health} | Sharp Gloves (magic, level 59, gloves): +2% crit chance, +2 weapon damage {if equipped: +1 damage} | Grim Leather Cap (rare, level 58, helmet): +8 Health, +8% XP earned, +4 armor | Leather Cap of the Mind (magic, level 57, helmet): +8 Health, +5 mana {if equipped: -4 armor, +5 mana} (and 419 more, lower level)
Millbrook | Biscuit | 13989 gold | Character level 72 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Forge says: "The smith's forge is lit again. The smith takes orders at the market, and the Hooded Pyromancer likes the heat. (Your hits do 10% more damage to Burning enemies.)"
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 12

```text
/home/user/gamerquest/tools/petgamer/play "wear Grim Leather Cap; go Market; more"
```

```text
Call 12 of 90, run 0 of 150, about 7.9 hours played
You equip Grim Leather Cap (level 58) instead of Sturdy Leather Cap. You have another Grim Leather Cap at level 11: say the level to pick that one.
That was all of it.
Millbrook | Biscuit | 13989 gold | Character level 72 | 1 talent point to spend at the Training hall | Menu O | Save slots
Message: The market. Walk into a shelf to buy one.
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge, Display stand, Peg, The smith, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings
BUTTONS: [1] Menu O
```

### 13

```text
/home/user/gamerquest/tools/petgamer/play "go The smith; more"
```

```text
Call 13 of 90, run 0 of 150, about 7.9 hours played
That was all of it.
Market | 13989 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 62, going by the deepest dungeon you've cleared | Take a chance · 258g | Order one made · 2,064g | Press a slot to pay, and he brings out something for it, sight unseen. It's always magic or better. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | What you have equipped | Weapon Storm Hand Axe item level 44 | Offhand Bitter Buckler item level 59 | Helmet Grim Leather Cap item level 58 | Chest Ashen Marshal's Plate item level 64 | Gloves Gloves of the Long Grudge item level 26 | Boots Bright Boots item level 44 | Left ring Ashen Ring item level 44 | Right ring Ring of Vigor item level 46 | Amulet Lucky Amulet item level 44
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 258g* [5] Order one made · 2,064g [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet
```

### 14

```text
/home/user/gamerquest/tools/petgamer/play "press 5; press 6; more"
```

```text
Call 14 of 90, run 0 of 150, about 7.9 hours played
That was all of it.
Market | 13989 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 62, going by the deepest dungeon you've cleared | Take a chance · 258g | Order one made · 2,064g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +16 Health | +5 mana | +4% crit chance | +4% dodge | +2 weapon damage | +3 spell power | Order it · 2,064g | What you have equipped | Weapon Storm Hand Axe item level 44 | Offhand Bitter Buckler item level 59 | Helmet Grim Leather Cap item level 58 | Chest Ashen Marshal's Plate item level 64 | Gloves Gloves of the Long Grudge item level 26 | Boots Bright Boots item level 44 | Left ring Ashen Ring item level 44 | Right ring Ring of Vigor item level 46 | Amulet Lucky Amulet item level 44
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 258g [5] Order one made · 2,064g* [6] Weapon* [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] +16 Health [15] +5 mana [16] +4% crit chance [17] +4% dodge [18] +2 weapon damage [19] +3 spell power (greyed: Order it · 2,064g)
```

### 15

```text
/home/user/gamerquest/tools/petgamer/play "press 6; press 14; press Order it"
```

```text
Call 15 of 90, run 0 of 150, about 7.9 hours played
Market | 11925 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 62, going by the deepest dungeon you've cleared | Take a chance · 258g | Order one made · 2,064g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +16 Health | +5 mana | +4% crit chance | +4% dodge | +2 weapon damage | +3 spell power | Order it · 2,064g | He brings out | Biscuit's Greataxe rare · item level 62 | 11–32 damage, two-handed | +16 Health | +5 mana | vs. equipped: damage 9–20 → 14–35 -11 Health -8 armor -3% crit -3 spell power -10% less damage from level 62 foes | Equip | Sell · 37g | Equipped in your main hand | Storm Hand Axe rare · item level 44 | 6–17 damage | +3% crit chance | +12 Health | +5 mana | Equipped in your off hand, which is unequipped too | Bitter Buckler rare · item level 59 | +8 armor | +15 Health | +3 spell power | What you have equipped | Weapon Storm Hand Axe item level 44 | Offhand Bitter Buckler item level 59 | Helmet Grim Leather Cap item level 58 | Chest Ashen Marshal's Plate item level 64 | Gloves Gloves  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 258g [5] Order one made · 2,064g* [6] Weapon* [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] +16 Health* [15] +5 mana [16] +4% crit chance [17] +4% dodge [18] +2 weapon damage [19] +3 spell power [20] Order it · 2,064g [21] Equip [22] Sell · 37g
```

### 16

```text
/home/user/gamerquest/tools/petgamer/play "say Smith gave me a two-handed axe that would eat my buckler. 2064g spent for something I wont wear: a one-hand or two-hand pick on the order would help.; press 11; press Order it; press 12; press Order it; more"
```

```text
Call 16 of 90, run 0 of 150, about 7.9 hours played
Noted.
...of the Long Grudge item level 26 | Boots Bright Boots item level 44 | Left ring Ashen Ring item level 44 | Right ring Ring of Vigor item level 46 | Amulet Lucky Amulet item level 44 | He hands you Biscuit's Greataxe. It's in your cottage.
Market | 7797 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 62, going by the deepest dungeon you've cleared | Take a chance · 258g | Order one made · 2,064g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +16 Health | +5 mana | +4% crit chance | +4% dodge | +3 spell power | +22% gold found | +8% XP earned | +22% chance of magic or better gear | Order it · 2,064g | He brings out | Biscuit's Ring rare · item level 62 | +16 Health | +3 spell power | On left hand: +4 Health +3 spell power -7% XP | On right hand: +3 Health +3 spell power | Equip on left hand | Equip on right hand | Sell · 37g | Equipped on your left hand | Ashen Ring rare · item level 44 | +12 Health | +7% XP earned | Equipped on your right hand | Ring of Vigor magic · item level 46 | +13 Health | What you have equipped | Weapon Storm Hand Axe item level 44 | Offhand Bitter Buckler item level 59 | Helmet Grim Leather Cap item level 58 | Chest Ashen Marshal's Plate item level 64 | Gloves Gloves of the Long Grudge item level 26 | Boots Bri ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 258g [5] Order one made · 2,064g* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring* [13] Amulet [14] +16 Health* [15] +5 mana [16] +4% crit chance [17] +4% dodge [18] +3 spell power [19] +22% gold found [20] +8% XP earned [21] +22% chance of magic or better gear [22] Order it · 2,064g [23] Equip on left hand [24] Equip on right hand [25] Sell · 37g
```

### 17

```text
/home/user/gamerquest/tools/petgamer/play "press 24; press 13; press Order it; more"
```

```text
Call 17 of 90, run 0 of 150, about 7.9 hours played
...ght Boots item level 44 | Left ring Ashen Ring item level 44 | Right ring Ring of Vigor item level 46 | Amulet Lucky Amulet item level 44 | He hands you Biscuit's Ring. It's in your cottage.
Market | 5733 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 62, going by the deepest dungeon you've cleared | Take a chance · 258g | Order one made · 2,064g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +16 Health | +5 mana | +4% crit chance | +4% dodge | +3 spell power | +22% gold found | +8% XP earned | +22% chance of magic or better gear | Order it · 2,064g | He brings out | Biscuit's Amulet rare · item level 62 | +16 Health | +4% dodge | vs. equipped: +4 Health -3% crit +4% dodge -7% XP | Equip | Sell · 37g | Equipped in your amulet slot | Lucky Amulet rare · item level 44 | +12 Health | +3% crit chance | +7% XP earned | What you have equipped | Weapon Storm Hand Axe item level 44 | Offhand Bitter Buckler item level 59 | Helmet Grim Leather Cap item level 58 | Chest Ashen Marshal's Plate item level 64 | Gloves Gloves of the Long Grudge item level 26 | Boots Bright Boots item level 44 | Left ring Ashen Ring item level 44 | Right ring Biscuit's Ring item level 62 | Amulet Lucky Amulet item level ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 258g [5] Order one made · 2,064g* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet* [14] +16 Health* [15] +5 mana [16] +4% crit chance [17] +4% dodge [18] +3 spell power [19] +22% gold found [20] +8% XP earned [21] +22% chance of magic or better gear [22] Order it · 2,064g [23] Equip [24] Sell · 37g
```

### 18

```text
/home/user/gamerquest/tools/petgamer/play "press 23; press 6; press 14; press Order it; more"
```

```text
Call 18 of 90, run 0 of 150, about 7.9 hours played
... 44 | He hands you Biscuit's Amulet. It's in your cottage.
Market | 3669 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 62, going by the deepest dungeon you've cleared | Take a chance · 258g | Order one made · 2,064g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +16 Health | +5 mana | +4% crit chance | +4% dodge | +2 weapon damage | +3 spell power | Order it · 2,064g | He brings out | Biscuit's Greataxe rare · item level 62 | 11–32 damage, two-handed | +16 Health | +4% dodge | +3 spell power | vs. equipped: damage 9–20 → 14–35 -11 Health -5 mana -8 armor -3% crit +4% dodge -10% less damage from level 62 foes | Equip | Sell · 37g | Equipped in your main hand | Storm Hand Axe rare · item level 44 | 6–17 damage | +3% crit chance | +12 Health | +5 mana | Equipped in your off hand, which is unequipped too | Bitter Buckler rare · item level 59 | +8 armor | +15 Health | +3 spell power | What you have equipped | Weapon Storm Hand Axe item level 44 | Offhand Bitter Buckler item level 59 | Helmet Grim Leather Cap item level 58 | Chest Ashen Marshal's Plate item leve ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 258g [5] Order one made · 2,064g* [6] Weapon* [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] +16 Health* [15] +5 mana [16] +4% crit chance [17] +4% dodge [18] +2 weapon damage [19] +3 spell power [20] Order it · 2,064g [21] Equip [22] Sell · 37g
```

### 19

```text
/home/user/gamerquest/tools/petgamer/play "say Second order, second two-handed axe. 4128g for two axes I cant wear with a shield. That felt bad.; press 10; press 14; press Order it; more"
```

```text
Call 19 of 90, run 0 of 150, about 7.9 hours played
Noted.
...l 64 | Gloves Gloves of the Long Grudge item level 26 | Boots Bright Boots item level 44 | Left ring Ashen Ring item level 44 | Right ring Biscuit's Ring item level 62 | Amulet Biscuit's Amulet item level 62 | He hands you Biscuit's Greataxe. It's in your cottage.
Market | 1605 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 62, going by the deepest dungeon you've cleared | Take a chance · 258g | Order one made · 2,064g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +16 Health | +5 mana | +4% crit chance | +4% dodge | +2 weapon damage | +3 spell power | +22% gold found | Order it · 2,064g | He brings out | Biscuit's Gloves rare · item level 62 | +2% crit chance | +16 Health | +3 spell power | vs. equipped: damage 9–20 → 8–19 +16 Health +3 spell power | Equip | Sell · 37g | Equipped in your gloves slot | Gloves of the Long Grudge unique · item level 26 | +2% crit chance | Your hits do 25% more damage while you're under half Health | +1 weapon damage | They remember every hit you've taken, and they want a word about it. | What you have equipped | Weapon Storm Hand Axe item level 44 | Offhand Bitter Buckler item level 59 | Helmet Grim Leather Cap item level 58 | Chest Ashen Marshal's Plate item level 64 | Gloves Gloves of the Long Grudge item level 26 | Boots Bri ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 258g [5] Order one made · 2,064g* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves* [11] Boots [12] Ring [13] Amulet [14] +16 Health* [15] +5 mana [16] +4% crit chance [17] +4% dodge [18] +2 weapon damage [19] +3 spell power [20] +22% gold found (greyed: Order it · 2,064g) [21] Equip [22] Sell · 37g
```

### 20

```text
/home/user/gamerquest/tools/petgamer/play "press 21; key Escape; key Escape; items"
```

```text
Call 20 of 90, run 0 of 150, about 7.9 hours played
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Grim Leather Cap (rare, level 58, helmet): +8 Health, +8% XP earned, +4 armor | [gloves] Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Iron Mace (rare, level 55, weapon): 12–15 damage, +15 Health, +4% dodge {if equipped: +2 damage, +3 Health, -5 mana} | Storm Tome (rare, level 64, offhand): +10% spell damage, +6 spell power, +6 mana {if equipped: -15 Health, -8 armor, +6 mana, +3 spell power, -5 % of a monster hit turned away} | Bright Short Sword (rare, level 64, weapon): 11–16 damage, +2 weapon damage, +6 mana {if equipped: +4 damage, -12 Health, +1 mana} | Bright Greataxe (rare, level 64, weapon): 11–33 damage, two-handed, +2 weapon damage, +3 spell power {if equipped: +12.5 damage, -27 Health, -8 armor, -5 mana, -5 % of a monster hit turned away} | Bright Maul (rare, level 64, weapon): 19–25 damage, two-handed, +6 mana, +4% dodge {if equipped: +10.5 damage, -27 Health, -8 armor, +1 mana, -3 spell power, -5 % of a monster hit turned away} | Buckler of Precision (magic, level 64, offhand): +4 armor, +4% crit chance {if equipped: -15 Health, -4 armor, -3 spell power} | Chain Shirt of Embers (magic, level 64, chest): +5 armor, +3 spell power {if equipped: -16 Health, -2 armor, +3 spell power} | Amulet of the Scholar (magic, level 64, amulet): +8% XP earned {if equipped: -16 Health} | Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | Boots of Embers (magic, level 64, boots): +2% dodge, +3 spell power {if equipped: -12 Health, -3 armor, +3 spell power} | Bitter Boots (rare, level 64, boots): +6% dodge, +4 armor {if equipped: -12 Health, +1 armor} | Amulet of the Mind (magic, level 64, amulet): +6 mana {if equipped: -16 Health, +6 mana} | Ring of the Fox (magic, level 62, ring): +4% dodge {if equipped: -12 Health} | Executioner's Signet (unique, level 62, ring): Your hits do 20% more damage to enemies under 30% Health, Crits do 15% more damage, A plain black seal. It's only ever pressed into one kind of wax. {if equipped: -12 Health} | Gloves of Vigor (magic, level 60, gloves): +2% crit chance, +16 Health {if equipped: -3 spell power} | Sharp Gloves (magic, level 59, gloves): +2% crit chance, +2 weapon damage {if equipped: +2 damage, -16 Health, -3 spell power} | Sturdy Leather Cap (magic, level 58, helmet): +8 Health, +4 armor | Leather Cap of the Mind (magic, level 57, helmet): +8 Health, +5 mana {if equipped: -4 armor, +5 mana} (and 425 more, lower level)
Millbrook | Biscuit | 1605 gold | Character level 72 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then clear Sallow Fen (level 59+). Save some gold too: the Stair irons after it cost 36,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings
BUTTONS: [1] Build B [2] Menu O
```

### 21

```text
/home/user/gamerquest/tools/petgamer/play "wear Iron Mace; wear Biscuit's Boots; go Your cottage; more"
```

```text
Call 21 of 90, run 0 of 150, about 7.9 hours played
You equip Iron Mace (level 55) instead of Storm Hand Axe. You have another Iron Mace at level 64: say the level to pick that one.
You equip Biscuit's Boots (level 62) instead of Bright Boots.
...ght Boots item level 44 | Left ring Ashen Ring item level 44 | Right ring Biscuit's Ring item level 62 | Amulet Biscuit's Amulet item level 62 | He hands you Biscuit's Gloves. It's in your cottage.
Millbrook | Biscuit | 1605 gold | Character level 72 | 1 talent point to spend at the Training hall | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings
BUTTONS: [1] Menu O
```

### 22

```text
/home/user/gamerquest/tools/petgamer/play "go Loot bucket; more"
```

```text
Call 22 of 90, run 0 of 150, about 7.9 hours played
That was all of it.
Loot bucket · 443 in your stash of 500 | 1605 gold | Leave Esc | Sell what's showing | 438 items for 8,773g · 5 left out | Not selling 3 pieces that might beat what you've got on, or what you had made. Click one to change that. | 81 plain, 263 magic, 76 rare, 18 unique | Sell all 438 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 44 | 44 | 26 | 62 | 44 | 46 | 62 | 58 | 56 | 52 | 62 | 64 | 64 | 62 | 62 | 59 | 60 | 58 | 57 | 57 | 57 | 56 | 56 | 55 | 55 | 55 | 54 | 53 | 54 | 52 | 64 | 64 | 63 | 61 | 63 | 60 | 60 | 59 | 58 | 60 | 57 | 56 | 56 | 54 | 53 | 55 | 52 | 64 | 64 | 61 | 62 | 60 | 60 | 58 | 60 | 58 | 57 | 59 | 57 | 58 | 56 | 55 | 54 | 64 | 64 | 61 | 61 | 59 | 59 | 57 | 57 | 56 | 58 | 56 | 56 | 53 | 53 | 52 | 52 | 52 | 64 | 64 | 61 | 62 | 62 | 59 | 59 | 59 | 61 | 59 | 57 | 56 | 58 | 56 | 58 | 55 | 55 | 53 | 54 | 64 | 64 | 61 | 61 | 63 | 62 | 59 | 61 | 59 | 58 | 60 | 58 | 59 | 57 | 57 | 57 | 56 | 56 | 55 | 54 | 54 | 52  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Sell all 438 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Amulet [12] Any rarity* [13] Plain [14] Magic [15] Rare [16] Unique [17] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [18] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [19] Newest* [20] Item level [21] Slot [22] Rarity [23] 44 [24] 44 [25] 26 [26] 62 [27] 44 [28] 46 [29] 62 [30] 58 [31] 56 [32] 52 [33] 62 [34] 64 [35] 64 [36] 62 [37] 62 [38] 59 [39] 60 [40] 58 [41] 57 [42] 57 [43] 57 [44] 56 [45] 56 [46] 55 [47] 55 [48] 55 [49] 54 [50] 53 [51] 54 [52] 52 [53] 64 [54] 64 [55] 63 [56] 61 [57] 63 [58] 60 [59] 60 [60] 59
```

### 23

```text
/home/user/gamerquest/tools/petgamer/play "press 2; press Yes; key Escape; key Escape; go Training hall; press 11; press 16; press Spell Echo"
```

```text
Call 23 of 90, run 0 of 150, about 7.9 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 72 | 1 talent point to spend | 10378 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 72 | Slot 1 | Warrior 69 | ✕ | Slot 2 | Priest 68 | ✕ | Slot 3 | Mage 68 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 23 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Mage tree · 10 points Reset | Tier 1 | Focus | 1 / 3 | Magic Missile does 1 more damage per rank. (+1 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arca ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 72 [3] Slot 1 Warrior 69 [4] ✕ [5] Slot 2 Priest 68 [6] ✕ [7] Slot 3 Mage 68 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Mage POINTS* [17] Reset [18] + (Focus) [19] − (Focus) [20] − (Deep Reserves) [21] − (Arcane Mind) [22] + (Blastcraft) [23] − (Studious) [24] + (Long Blink) [25] + (Far Blink) [26] + (Wellspring)
```

### 24

```text
/home/user/gamerquest/tools/petgamer/play "press 22; key Escape; go Market; go Health Potions; go Health Potions; key Escape; look"
```

### 25

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons"
```

```text
Call 24 of 90, run 0 of 150, about 7.9 hours played
Millbrook | Biscuit | 10348 gold | Character level 72 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: your Ashen Ring is only item level 44. The smith makes level 62 gear for 258 gold a try, or 2,064 for a rare with a bonus you pick. Then clear Sallow Fen (level 59+). Save some gold too: the Stair irons after it cost 36,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 25 of 90, run 0 of 150, about 7.9 hours played
Dungeons | 10348 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 13) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 61× · drops Timber (you have 50) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 26× · drops Ore (you have 75) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 5× · drops Heartwood (you have 13) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay under 10% XP · 15 floors · cleared 4× ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen, Next)
```

### 26

```text
/home/user/gamerquest/tools/petgamer/play "press 9; look; idle"
```

```text
Call 26 of 90, run 1 of 150, about 8.0 hours played
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
You fell on floor 26 of 28 (A Marsh Lurker got you), so the run is over: 349 kills in all. The screen adds: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.
You fell | Back to town | A Marsh Lurker got you | On floor 26 of 28 | Lost all items and gold found this run | Kept 4431 experience gained this run | When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Helped the Eel Fisher done. Hand it in at the job board.
BUTTONS: [1] Back to town
```

### 27

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say Sallow Fen: the Cursed reminder is really useful. Floor 26 of 28, up from 14 last time. So close! Now I know I want Guard.; go Training hall; press 10; more"
```

```text
Call 27 of 90, run 1 of 150, about 8.0 hours played
Noted.
That was all of it.
Training hall | Character level 73 | 1 talent point to spend | 10348 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 69 | ✕ | Slot 2 | Priest 68 | ✕ | Slot 3 | Mage 68 | ✕ | Classes | Ability bar | Talents and builds 1 | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Magic Missile | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Arcane Blast | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | + Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | 3 Magic Missile 3 mp | 5 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 69 [4] ✕ [5] Slot 2 Priest 68 [6] ✕ [7] Slot 3 Mage 68 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] + Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 4 mp [26] + Blessing 4 mp [27] 2 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] 3 Magic Missile 3 mp [31] 5 Arcane Blast 7 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp [34] + Starfall 14 mp
```

### 28

```text
/home/user/gamerquest/tools/petgamer/play "press 30; press 21; press 11; press 16; more"
```

```text
Call 28 of 90, run 1 of 150, about 8.0 hours played
Button 16 was "✕" when you last looked, and it's "Mage POINTS" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 73 | 1 talent point to spend | 10348 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 69 | ✕ | Slot 2 | Priest 68 | ✕ | Slot 3 | Mage 68 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Mage tree · 11 points Reset | Tier 1 | Focus | 1 / 3 | Magic Missile does 1 more damage per rank. (+1 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 1 / 3 | Arcane Blast does 1 more damage per rank. (+1 damage total) | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn soon ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 69 [4] ✕ [5] Slot 2 Priest 68 [6] ✕ [7] Slot 3 Mage 68 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Mage POINTS* [17] Reset [18] + (Focus) [19] − (Focus) [20] − (Deep Reserves) [21] − (Arcane Mind) [22] + (Blastcraft) [23] − (Blastcraft) [24] − (Studious) [25] + (Long Blink) [26] + (Far Blink) [27] + (Wellspring)
```

### 29

```text
/home/user/gamerquest/tools/petgamer/play "press 19; press − (Blastcraft); press Warrior POINTS; press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press Ability bar; more"
```

```text
Call 29 of 90, run 1 of 150, about 8.0 hours played
...er. | + | − | Arcane Feedback | Yours | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Yours | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 1 more point above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 4 more points above, and Mage level 75 | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 7 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 73 | 10348 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 69 | ✕ | Slot 2 | Priest 68 | ✕ | Slot 3 | Mage 68 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Arcane Blast | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 5 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Bulwark comes free with it: All Guard you gain is 25% bigger, from any class.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 69 [4] ✕ [5] Slot 2 Priest 68 [6] ✕ [7] Slot 3 Mage 68 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 4 mp [26] + Blessing 4 mp [27] 2 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] + Magic Missile 3 mp [31] 5 Arcane Blast 7 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp [34] + Starfall 14 mp
```

### 30

```text
/home/user/gamerquest/tools/petgamer/play "say Rebuilt for Cursed: Iron Strike back in for Magic Missile, 3 points into Battle Rhythm to get the free Bulwark (25% more Guard). The free milestone made that an easy call.; key Escape; go Market; go The smith; press Order one made; press Ring; press +16 Health; press Order it; more"
```

```text
Call 30 of 90, run 1 of 150, about 8.0 hours played
Noted.
That was all of it.
Market | 8284 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 62, going by the deepest dungeon you've cleared | Take a chance · 258g | Order one made · 2,064g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +16 Health | +5 mana | +4% crit chance | +4% dodge | +3 spell power | +22% gold found | +8% XP earned | +22% chance of magic or better gear | Order it · 2,064g | He brings out | Biscuit's Ring rare · item level 62 | +16 Health | +4% dodge | +22% gold found | On left hand: +4 Health +4% dodge +22% gold found -7% XP | On right hand: +4% dodge -3 spell power +22% gold found | Equip on left hand | Equip on right hand | Sell · 37g | Equipped on your left hand | Ashen Ring rare · item level 44 | +12 Health | +7% XP earned | Equipped on your right hand | Biscuit's Ring rare · item level 62 | +16 Health | +3 spell power | What you have equipped | Weapon Iron Mace item level 55 | Offhand Bitter Buckler item level 59 | Helmet Grim Leather Cap item level 58 | Chest Ashen Marshal's Plate item level 64 | Gloves ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 258g [5] Order one made · 2,064g* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring* [13] Amulet [14] +16 Health* [15] +5 mana [16] +4% crit chance [17] +4% dodge [18] +3 spell power [19] +22% gold found [20] +8% XP earned [21] +22% chance of magic or better gear [22] Order it · 2,064g [23] Equip on left hand [24] Equip on right hand [25] Sell · 37g
```

### 31

```text
/home/user/gamerquest/tools/petgamer/play "press 23; key Escape; key Escape; go Dungeons; press 9; idle"
```

```text
Call 31 of 90, run 4 of 150, about 8.2 hours played
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Dungeon cleared! The run is over: 366 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 378 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 28 of 28 (A Drowned got you), so the run is over: 355 kills in all.
THE WHOLE STRETCH: 3 runs of Sallow Fen. 2 cleared, fell once. 734 gold, 27,773 XP and 41 items. Gained 53 Peat. Stopped: Smelter (full), 2 × Sawmill (leaving you your Timber), Fitter (out of Ingots).
You fell | Back to town | A Drowned got you | On floor 28 of 28 | Lost all items and gold found this run | Kept 4867 experience gained this run | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board.
BUTTONS: [1] Back to town
```

### 32

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say CLEARED SALLOW FEN, twice! Guard rebuild plus a second ring did it. Falling on 26 first and then winning straight after felt great.; go Job board; press Hand in all; key Escape; go Workshop; more"
```

```text
Call 32 of 90, run 4 of 150, about 8.2 hours played
Noted.
That was all of it.
Workshop | 9678 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 3 | Adventuring 1 | Around town 5 | Your cottage 1 | Built 13 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Card den | Brings Wren, who teaches the Rogue. The quest is in the Underways. | A back room where nobody asks questions. Wren turns up, with a job in the Underways. | While it stands: +10% gold found. | 50 Heartwood, 10 Planks (you have 13 Heartwood, 136 Planks) | 37 Heartwood to go: about 5 more clears of Thornwick Grove, going by your last few. | Build it | Guild Hall | Brings the town classes. You pay their teachers instead of doing a quest. | Teachers who never go underground set up here, for classes you won't find in any dungeon. | While it stands: +5% chance of magic or better gear. | 75 Heartwood, 50 Ore, 25 Scrap, 15 Planks (you have 13 Heartwood, 75 Ore, 13 Scrap, 136 Planks) | 62 Heartwood to go: about 8 more clears of Thornwick Grove, going by your last few. 12 Scrap to go: about 2 more clears of the Goblin Warren ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 3* [3] Adventuring 1 [4] Around town 5 [5] Your cottage 1 [6] Built 13 (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Graveyard) (greyed: Build it) [8] Build it (Library) (greyed: Build it) [9] Build it (Chapel) (greyed: Build it) (greyed: Build it)
```

### 33

```text
/home/user/gamerquest/tools/petgamer/play "press 4; more"
```

```text
Call 33 of 90, run 4 of 150, about 8.2 hours played
..., going by your last few. | Build it | Chapterhouse | Brings Brother Aldric, who teaches the Paladin. The quest is in the Ashen Bastion. | A hall for an old order. Brother Aldric comes looking for someone to carry its banner into the Ashen Bastion. | While it stands: +2 armor. | 65 Cinderstone, 10 Tools (you have 18 Cinderstone, 4 Tools) | 47 Cinderstone to go: about 2 more clears of Cinderdeep, going by your last few. | Build it | Graveyard | Brings Orrin Gale, who teaches the Necromancer. The quest is in Sallow Fen. | Somewhere quiet for the dead. Orrin Gale comes to tend it, and to talk about Sallow Fen. | While it stands: +5% XP earned. | 65 Steel, 12 Fittings (you have 196 Steel, 20 Fittings) | Build it | Observatory | Brings Ilse, who teaches the Esotericist. The quest is in Galecrown Spire, once there's a way in. | A place to watch the sky. Ilse arrives, with a tower called Galecrown she wants climbed. | While it stands: +5% spell damage. | 65 Peat, 15 Bricks (you have 53 Peat, 0 Bricks) | Bricks come from the Kiln. | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capstone. | Library | A library for the Wandering Scholar, so his notebooks stop going missing. | While it stands: +5 mana. | 40 Timber (you have 50 Timber) | Build it | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to drill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 13 Scrap, 50 Timber) | 17 Scrap to go: about 2 more clears of the Goblin Warren, going by your last few. | Build it | Chapel | A small chapel for the Pilgrim. | While it stands: Healing is 5% stronger. | 40 Ore (you have 75 Ore) | Build it | Old oak to level 2 | Builds 
Workshop | 9678 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 3 | Adventuring 1 | Around town 5 | Your cottage 1 | Built 13 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 50 Timber, 9678 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 50 Timber, 13 Scrap, 9678 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 136 Planks, 9678 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 3 [3] Adventuring 1 [4] Around town 5* [5] Your cottage 1 [6] Built 13 [7] Build it (Fishing rod) [8] Build it (Rebuild the tavern) (greyed: Build it) (greyed: Build it) (greyed: Build it) [9] Build it (Build ledger) (greyed: Build it) (greyed: Build it) [10] Build it (Build the museum) [11] Build it (Drafting table)
```

### 34

```text
/home/user/gamerquest/tools/petgamer/play "press 3; more"
```

```text
Call 34 of 90, run 4 of 150, about 8.2 hours played
... (you have 196 Steel, 20 Fittings, 136 Planks, 9678 gold) | Build it | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 13 Heartwood, 136 Planks, 9678 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 75 Ore, 9678 gold) | Build it | Stair irons | Iron rungs set into the Spire's broken stair. Tobin fires the mortar himself. | 400 Peat, 60 Bricks, 30 Fittings, 36000 gold (you have 53 Peat, 0 Bricks, 20 Fittings, 9678 gold) | Bricks come from the Kiln. | 347 Peat to go: about 13 more clears of Sallow Fen, going by your last few. With Tobin's War drum it's about 9, if you can clear it on Hard. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 75 Ore, 18 Cinderstone, 4 Tools, 9678 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 50 Timber, 75 Ore, 13 Scrap, 9678 gold) | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 50 Timber, 136 Planks, 9678 gold) | Build it | ↓ After the fishing rod or the tavern
Workshop | 9678 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 3 | Adventuring 1 | Around town 5 | Your cottage 1 | Built 13 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 75 Ore, 9678 gold) | Build it | Tactics board | Give each Auto ability conditions, like only under half Health or only with three enemies in sight. | 25 Heartwood, 8 Planks, 1200 gold (you have 13 Heartwood, 136 Planks, 9678 gold) | 12 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town 3 [3] Adventuring 1* [4] Around town 5 [5] Your cottage 1 [6] Built 13 [7] Build it (Travel journal) (greyed: Build it)
```

### 35

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Smelter; more"
```

```text
Call 35 of 90, run 4 of 150, about 8.2 hours played
That was all of it.
Smelter | 9678 gold | Leave Esc | Stopped: it's full. It holds 12. Take some out below, or face it into a Storehouse and it won't fill up. | Each batch turns 3 Ore, 1 Timber into 2 Ingots, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Ore 9 of 9 · you have 75 | Put in 3 | Fill | Take back | Timber 3 of 3 · you have 50 | Put in 1 | Fill | Take back | Comes out | Ingots 12 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 3) (greyed: Fill) [2] Take back (Ore) (greyed: Put in 1) (greyed: Fill) [3] Take back (Timber) [4] Take (Ingots) [5] Take what's ready and fill it up
```

### 36

```text
/home/user/gamerquest/tools/petgamer/play "press 5; key Escape; go Fitter; more"
```

```text
Call 36 of 90, run 4 of 150, about 8.2 hours played
That was all of it.
Fitter | 9678 gold | Leave Esc | Waiting. It needs 1 Ingot more to start a batch. | Each batch turns 2 Steel, 1 Ingot into 2 Fittings, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Steel 6 of 6 · you have 196 | Put in 2 | Fill | Take back | Ingots 0 of 3 · you have 12 | Put in 1 | Fill | Take back | Comes out | Fittings 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Storehouse it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Steel) [3] Put in 1 (Ingots) [4] Fill (Ingots) (greyed: Take back) (greyed: Take) [5] Take what's ready and fill it up
```

### 37

```text
/home/user/gamerquest/tools/petgamer/play "press 5; key Escape; go Storehouse; more; key Escape; go Storehouse 2; more"
```

```text
Call 37 of 90, run 4 of 150, about 8.2 hours played
That was all of it.
That was all of it.
Millbrook | Biscuit | 9678 gold | Character level 73 | Build B | Menu O | Save slots
Storehouse says: "Working at 100%. Anything put into it goes straight to your supplies."
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter, 2 Sawmill (?), Handcart, Fitter, 3 Storehouse
Bottom of the screen: Next: your Iron Mace is only item level 55. The smith makes level 72 gear for 298 gold a try, or 2,384 for a rare with a bonus you pick. Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 9 Ingots, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 38

```text
/home/user/gamerquest/tools/petgamer/play "takedown Sawmill; takedown Sawmill; build Kiln next to Handcart; go Kiln; more"
```

```text
Call 38 of 90, run 4 of 150, about 8.2 hours played
You took the Sawmill down and got back 19 Timber, 8 Ore.
You took the Sawmill down and got back 15 Timber, 6 Ore.
You put up a Kiln.
That was all of it.
Kiln | 9678 gold | Leave Esc | Waiting. It needs 2 Peat, 2 Timber to start a batch. | Each batch turns 2 Peat, 2 Timber into 3 Bricks, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Peat 0 of 6 · you have 33 | Put in 2 | Fill | Take back | Timber 0 of 6 · you have 84 | Put in 2 | Fill | Take back | Comes out | Bricks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Peat) [3] Fill (Peat) (greyed: Take back) [4] Put in 2 (Timber) [5] Fill (Timber) (greyed: Take back) (greyed: Take) [6] Take what's ready and fill it up
```

### 39

```text
/home/user/gamerquest/tools/petgamer/play "press 6; key Escape; build Storehouse in front of Kiln; go Handcart; more"
```

```text
Call 39 of 90, run 4 of 150, about 8.2 hours played
You put up a Storehouse, and turned the Kiln to face it.
That was all of it.
Handcart | 9678 gold | Leave Esc | Loads the Smelter, the Fitter and the Kiln from your supplies, up to 6 things a floor. | How much to leave you | Ore you have 89, 39 to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Timber you have 68, all of it for the Kiln | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 196, all of it for the Fitter | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 9, all of it for the Fitter | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Peat you have 27, all of it for the Kiln | Auto: keep 400, for the Stair irons | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Stair irons needs what the Fitter and the Kiln make too, so until there's enough of that, they get all they need. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Steel) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an} [6] Auto: keep 400, for the Stair irons Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300  (Peat) = Auto: keep 400, for the Stair irons of {Auto: keep 400, for the Stair irons / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep }
```

### 40

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; say The Handcart reads my mind: Auto keeps the Peat for the Stair irons. I built a Kiln and a Storehouse in one go and it turned itself the right way. Very nice.; go Dungeons; press 9; idle"
```

```text
Call 40 of 90, run 9 of 150, about 8.7 hours played
Noted.
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Dungeon cleared! The run is over: 380 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 393 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 376 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 347 kills in all.
Repeat sends you straight back in (run 5). You read an Escape Scroll, so the run is over: 368 kills in all.
THE WHOLE STRETCH: 5 runs of Sallow Fen. 4 cleared. 1,580 gold, 52,382 XP (level 73 to 74) and 99 items. Gained 66 Peat, 66 Bricks, 24 Fittings. Used 44 Timber, 24 Steel, 18 Ore, 9 Ingots. Stopped: Smelter (full), Fitter (out of Ingots), Kiln (saving Peat for the Stair irons).
Back in town | Back to town | Reached floor 28 · 368 kills · 10126 XP earned (kept) | Banked 274 gold, 14 Peat and brought home 15 items (see your cottage). | Lowest Health: 17 of 198 · 7 Health Potions and 4 Mana Potions used | A bog crow followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Brought home the Old Locket done. Hand it in at the job board. | Jerkin | Sharp Mace | Corpse-Candle | Staff | Leather Cap | Sullen Hand Axe | Hand Axe of Vigor | Chain Shirt of Embers | Boots of Precision | Boots | Amulet of the Fox | Hand Axe of Precision | Lucky Copper | Tome | Staff of the Mind
BUTTONS: [1] Back to town
```

### 41

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say Four of five Sallow runs cleared on idle. It read an Escape Scroll on the fifth at 17 of 198 Health, so I kept the loot. Good autopilot.; go Smelter; press Take what's ready and fill it up; key Escape; build Storehouse in front of Smelter; go Job board; press Hand in all; key Escape; look"
```

```text
Call 41 of 90, run 9 of 150, about 8.7 hours played
Noted.
You put up a Storehouse, and turned the Smelter to face it.
Millbrook | Biscuit | 12258 gold | Character level 75 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter, Handcart, Fitter (?), 5 Storehouse, Kiln (?)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 14 Timber, 71 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 12 Ingots, 120 Planks, 4 Tools, 172 Steel, 40 Fittings, 93 Peat, 66 Bricks
BUTTONS: [1] Build B [2] Menu O
```

### 42

```text
/home/user/gamerquest/tools/petgamer/play "items"
```

```text
Call 42 of 90, run 9 of 150, about 8.7 hours played
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Iron Mace (rare, level 55, weapon): 12–15 damage, +15 Health, +4% dodge | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Grim Leather Cap (rare, level 58, helmet): +8 Health, +8% XP earned, +4 armor | [gloves] Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Nameless Hand Axe (rare, level 68, weapon): 9–23 damage, +17 Health, +4% dodge, +6 mana {if equipped: +2.5 damage, +2 Health, +6 mana} | ▲ Bitter Boots (rare, level 55, boots): +6% dodge, +4 armor, +4% crit chance {if equipped: -16 Health, +4 armor, -5 mana} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: +1 Health, -4 armor, +6 mana, -3 % of a monster hit turned away} | Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor {if equipped: +1 Health, +1 armor} | Whisperstring (unique, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, Your hits do 30% more damage to enemies that haven't been hurt yet, +5% crit chance, The first arrow is always the quiet one. {if equipped: -30 Health, -8 armor, -3 spell power, -10 % of a monster hit turned away} | Bow of the Fox (magic, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% dodge {if equipped: -30 Health, -8 armor, -3 spell power, -10 % of a monster hit turned away} | Staff of Precision (magic, level 74, weapon): 3–5 damage, two-handed, +20% spell damage, +6 spell power, +2 mana each time you kill something, +4% crit chance {if equipped: -9.5 damage, -30 Health, -8 armor, +3 spell power, -10 % of a monster hit turned away} | Gloves of the Mind (magic, level 74, gloves): +2% crit chance, +6 mana {if equipped: -16 Health, +6 mana, -3 spell power} | Gloves of Precision (magic, level 74, gloves): +6% crit chance {if equipped: -16 Health, -3 spell power} | Bitter Chain Shirt (rare, level 74, chest): +11 armor, +4 spell power, +6 mana {if equipped: -16 Health, +4 armor, +6 mana, +4 spell power} | Honest Chain Shirt (rare, level 74, chest): +6 armor, +18 Health, +4% dodge, +4 spell power {if equipped: +2 Health, -1 armor, +4 spell power} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -16 Health, -5 mana, +4 spell power} | Lucky Ring (rare, level 73, ring): +6 mana, +4 spell power {if equipped: -16 Health, +6 mana, +4 spell power} | Tome of Embers (magic, level 72, offhand): +10% spell damage, +7 spell power {if equipped: -15 Health, -8 armor, +4 spell power, -10 % of a monster hit turned away} | Amulet of Embers (magic, level 72, amulet): +4 spell power {if equipped: -16 Health, +4 spell power} | Ring of Embers (magic, level 72, ring): +4 spell power {if equipped: -16 Health, +4 spell power} | Tome (normal, level 71, offhand): +10% spell damage, +3 spell power {if equipped: -15 Health, -8 armor, -10 % of a monster hit turned away} | Gilded Amulet (magic, level 70, amulet): +24% gold found {if equipped: -16 Health} (and 128 more, lower level)
Millbrook | Biscuit | 12258 gold | Character level 75 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter, Handcart, Fitter (?), 5 Storehouse, Kiln (?)
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 14 Timber, 71 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 12 Ingots, 120 Planks, 4 Tools, 172 Steel, 40 Fittings, 93 Peat, 66 Bricks
BUTTONS: [1] Build B [2] Menu O
```

### 43

```text
/home/user/gamerquest/tools/petgamer/play "wear Nameless Hand Axe; wear Honest Chain Shirt; wear Sturdy Leather Cap 74; go Training hall; press Talents and builds 1; press Warrior POINTS; press + (Iron Skin); key Escape; go Your cottage; go Loot bucket; press 2; press Yes"
```

```text
Call 43 of 90, run 9 of 150, about 8.7 hours played
You equip Nameless Hand Axe (level 68) instead of Iron Mace.
You equip Honest Chain Shirt (level 74) instead of Ashen Marshal's Plate.
You equip Sturdy Leather Cap (level 74) instead of Grim Leather Cap.
Loot bucket · 4 in your stash | 16882 gold | Leave Esc | Sell what's showing | 0 items for 0g · 4 left out | Not selling 2 pieces that might beat what you've got on, or what you had made. Click one to change that. | Nothing to sell. | Sell all 0 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Boots | Ring | Any rarity | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 69 | 62 | 62 | 55 | Sold 142 items for 4,624g.
BUTTONS: [1] Leave Esc (greyed: Sell all 0) [2] All* [3] Weapon [4] Boots [5] Ring [6] Any rarity* [7] Rare [8] Unique [9] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [10] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [11] Newest* [12] Item level [13] Slot [14] Rarity [15] 69 [16] 62 [17] 62 [18] 55
```

### 44

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; go Health Potions; go Health Potions; go Health Potions; key Escape; go Dungeons; press 9; idle"
```

```text
Call 44 of 90, run 19 of 150, about 9.6 hours played
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Dungeon cleared! The run is over: 393 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 381 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 402 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 374 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 370 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 397 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 406 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 354 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 388 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 377 kills in all.
THE WHOLE STRETCH: 10 runs of Sallow Fen. 10 cleared. 4,132 gold, 90,239 XP (level 75 to 76) and 242 items. Gained 214 Peat, 36 Fittings. Used 36 Steel, 12 Ingots, 9 Ore. Stopped: Smelter (leaving you your Timber), Fitter (out of Ingots), Kiln (saving Peat for the Stair irons).
Dungeon cleared | Back to town | Reached floor 28 · 377 kills · 9145 XP earned (kept) | Banked 418 gold, 23 Peat and brought home 23 items (see your cottage). | Lowest Health: 103 of 204 | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Nervous Cartographer done. Hand it in at the job board. | Maul of Precision | Gloves | Mace of the Fox | Leather Cap | Maul of Vigor | Gloves | Bow of the Fox | Sturdy Buckler | Mace of the Fox | Sharp Maul | Bow of the Mind | Bitter Buckler | Bow of the Fox | Mace of the Fox | Boots | Storm Buckler | Bow of Vigor | Bow of the Fox | Jerkin of the Fox | Chain Shirt of Embers | Gallows Hand Axe | Short Sword of Embers | Boots of the Fox
BUTTONS: [1] Back to town
```

### 45

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say Ten clears out of ten, lowest Health 103 of 204. Sallow has gone from a wall to a farm in one session. Peat at about 300 of 400.; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Job board; press Hand in all; key Escape; look"
```

```text
Call 45 of 90, run 19 of 150, about 9.6 hours played
Noted.
Millbrook | Biscuit | 30725 gold | Character level 77 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?)
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 14 Timber, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 76 Fittings, 307 Peat, 66 Bricks
BUTTONS: [1] Build B [2] Menu O
```

### 46

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 9; idle"
```

### 47

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Job board; press Hand in all; key Escape; go Workshop; press 3; more"
```

```text
Call 46 of 90, run 29 of 150, about 10.5 hours played
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Dungeon cleared! The run is over: 391 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 385 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 384 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 415 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 388 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 396 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 373 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 366 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 426 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 405 kills in all.
THE WHOLE STRETCH: 10 runs of Sallow Fen. 10 cleared. 3,914 gold, 68,099 XP (level 77 to 78) and 236 items. Gained 222 Peat. Stopped: Smelter (leaving you your Timber), Fitter (out of Ingots), Kiln (leaving you your Timber).
Dungeon cleared | Back to town | Reached floor 28 · 405 kills · 6221 XP earned (kept) | Banked 343 gold, 26 Peat and brought home 25 items (see your cottage). | Lowest Health: 162 of 204 · 2 Mana Potions used | A bog crow followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Grieving Brother done. Hand it in at the job board. | Buckler | Bright Ring | Gilded Amulet | Maul of the Fox | Old Molar | Hand Axe of Precision | Short Sword of the Mind | Greataxe of Embers | Buckler | Greataxe of the Fox | Short Sword of the Mind | Jerkin of the Fox | Sharp Short Sword | Bow of the Mind | Greataxe of Embers | Hand Axe of the Mind | Chain Shirt of the Mind | Mace of the Mind | Crooked Chain Shirt | Jerkin of the Fox | Sharp Greataxe | Border Leather Cap | Leather Cap | Amulet of the Fox | Raven Maul
BUTTONS: [1] Back to town
```

```text
Call 47 of 90, run 29 of 150, about 10.5 hours played
That was all of it.
Workshop | 44168 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 3 | Adventuring 1 | Around town 4 | Your cottage 1 | Built 13 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 62 Ore, 44168 gold) | Build it | Tactics board | Give each Auto ability conditions, like only under half Health or only with three enemies in sight. | 25 Heartwood, 8 Planks, 1200 gold (you have 13 Heartwood, 120 Planks, 44168 gold) | 12 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town 3 [3] Adventuring 1* [4] Around town 4 [5] Your cottage 1 [6] Built 13 [7] Build it (Travel journal) (greyed: Build it)
```

### 48

```text
/home/user/gamerquest/tools/petgamer/play "press 4; more"
```

```text
Call 48 of 90, run 29 of 150, about 10.5 hours played
That was all of it.
Workshop | 44168 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 3 | Adventuring 1 | Around town 4 | Your cottage 1 | Built 13 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 14 Timber, 44168 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 14 Timber, 13 Scrap, 44168 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 120 Planks, 44168 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 3 [3] Adventuring 1 [4] Around town 4* [5] Your cottage 1 [6] Built 13 [7] Build it (Fishing rod) (greyed: Build it) (greyed: Build it) [8] Build it (War drum) (greyed: Build it) [9] Build it (Build ledger) [10] Build it (Stair irons) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 49

```text
/home/user/gamerquest/tools/petgamer/play "press 10; more"
```

```text
Call 49 of 90, run 29 of 150, about 10.5 hours played
...gold (you have 136 Steel, 76 Fittings, 120 Planks, 44168 gold) | Build it | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 13 Heartwood, 120 Planks, 44168 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 62 Ore, 44168 gold) | Build it | Stair irons | Iron rungs set into the Spire's broken stair. Tobin fires the mortar himself. | 400 Peat, 60 Bricks, 30 Fittings, 36000 gold (you have 529 Peat, 66 Bricks, 76 Fittings, 44168 gold) | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 62 Ore, 18 Cinderstone, 4 Tools, 44168 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 14 Timber, 62 Ore, 13 Scrap, 44168 gold) | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 14 Timber, 120 Planks, 44168 gold) | Build it | ↓ After the fishing rod or the tavern or the footbridge over the brook or the war drum or the pet house, bigger | Better reel | Bites come about a third faster. | Needs the fishing rod first. | Ta
Workshop | 8168 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring 1 | Around town 2 | Your cottage 1 | Built 14 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 14 Timber, 8168 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 14 Timber, 13 Scrap, 8168 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 120 Planks, 8168 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring 1 [4] Around town 2* [5] Your cottage 1 [6] Built 14 [7] Build it (Fishing rod) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [8] Build it (Build ledger) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 50

```text
/home/user/gamerquest/tools/petgamer/play "say Bought the Stair irons. Three Sallow clears of 10 runs paid for it with Peat to spare. Excited for Galecrown Spire.; key Escape; items"
```

```text
Call 50 of 90, run 29 of 150, about 10.5 hours played
Noted.
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Nameless Hand Axe (rare, level 68, weapon): 9–23 damage, +17 Health, +4% dodge, +6 mana | [chest] Honest Chain Shirt (rare, level 74, chest): +6 armor, +18 Health, +4% dodge, +4 spell power | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Gallows Hand Axe (rare, level 71, weapon): 9–24 damage, +18 Health, +4 spell power, +2 weapon damage {if equipped: +2.5 damage, +1 Health, -6 mana, +4 spell power} | ▲ Nameless Boots (rare, level 70, boots): +2% dodge, +18 Health, +4 armor {if equipped: +2 Health, +4 armor, -5 mana} | ▲ Midnight Leather Cap (rare, level 59, helmet): +8 Health, +4% dodge, +4 armor, +3 spell power {if equipped: -1 Health, -1 armor, +3 spell power} | Spiteful Short Sword (rare, level 74, weapon): 12–18 damage, +2 weapon damage, +4% dodge {if equipped: +1 damage, -17 Health, -6 mana} | Mire Mother's Locket (unique, level 74, amulet): Healing is 12% stronger, Potions do 15% more, There's a lock of hair inside. You don't want to know whose. {if equipped: -16 Health} | Border Tome (rare, level 74, offhand): +10% spell damage, +3 spell power, +4% crit chance, +18 Health, +5 armor {if equipped: +3 Health, -3 armor} | Seven-League Shoes (unique, level 74, boots): +3% dodge, +6% XP earned, They're always in a hurry to be somewhere. Try to keep up. {if equipped: -16 Health, -5 mana} | Lucky Copper (unique, level 69, ring): +8% gold found, +4% chance of magic or better gear, +2% crit chance, A bent coin on a loop of wire. It's been lucky for everyone but the last owner. {if equipped: -16 Health} | Biscuit's Greataxe (rare, level 62, weapon): 11–32 damage, two-handed, +16 Health, +5 mana {if equipped: +5.5 damage, -16 Health, -8 armor, -1 mana, -3 spell power, -6 % of a monster hit turned away} | Biscuit's Greataxe (rare, level 62, weapon): 11–32 damage, two-handed, +16 Health, +4% dodge, +3 spell power {if equipped: +5.5 damage, -16 Health, -8 armor, -6 mana, -6 % of a monster hit turned away}
Millbrook | Biscuit | 8168 gold | Character level 79 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then clear Galecrown Spire (level 70+). Save some gold too: the Sledge and furs after it cost 50,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 14 Timber, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 46 Fittings, 129 Peat, 6 Bricks
BUTTONS: [1] Build B [2] Menu O
```

### 51

```text
/home/user/gamerquest/tools/petgamer/play "wear Gallows Hand Axe; wear Nameless Boots; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Job board; press Hand in all; key Escape; go Dungeons; more"
```

```text
Call 51 of 90, run 29 of 150, about 10.5 hours played
You equip Gallows Hand Axe (level 71) instead of Nameless Hand Axe.
You equip Nameless Boots (level 70) instead of Biscuit's Boots.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 8310 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil, The Scholar's Test, Cinderdeep, Thornwick Grove | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Ashen Bastion! | Sallow Fen! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Bats in the Belfry | Bats are nesting in the tunnels and getting into the flour. Nobody's happy about it. Kill 5 Bats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Goblin Warren!* [3] Briarwood! [4] Greyvein Mine! [5] Thornwick Grove! [6] Underways! [7] Cinderdeep! [8] Ashen Bastion! [9] Sallow Fen! [10] Take it (Bats in the Belfry) [11] Take it (Back to the Warren)
```

### 52

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons; more"
```

```text
Call 52 of 90, run 29 of 150, about 10.5 hours played
That was all of it.
Dungeons | 8310 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 13) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 61× · drops Timber (you have 14) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 26× · drops Ore (you have 62) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 5× · drops Heartwood (you have 13) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay under 10% XP · 15 floors · cleared 4×  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown Spire, Next)
```

### 53

```text
/home/user/gamerquest/tools/petgamer/play "press 10; idle"
```

```text
Call 53 of 90, run 39 of 150, about 11.3 hours played
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Dungeon cleared! The run is over: 253 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 240 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 241 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 237 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 230 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 241 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 235 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 245 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 239 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 5,910 gold, 213,219 XP (level 79 to 81) and 207 items. Gained 161 Stormglass, 21 Bricks. Used 14 Timber, 14 Peat. Stopped: Smelter (out of Timber), Fitter (out of Ingots), Kiln (out of Timber).
Dungeon cleared | Back to town | Reached floor 28 · 239 kills · 19992 XP earned (kept) | Banked 333 gold, 21 Stormglass and brought home 16 items (see your cottage). | Lowest Health: 132 of 208 | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Put down the Lightning Rod done. Hand it in at the job board. | Maul of the Mind | Hand Axe of Vigor | Borrowed Tome | Gallows Tome | Boots of Vigor | Gloves of Vigor | Staff of Precision | Jerkin | Staff of the Fox | Staff | Maul of the Fox | Buckler of Vigor | Ring of Fortune | Short Sword of the Fox | Sullen Buckler | Buckler of Precision
BUTTONS: [1] Back to town
```

### 54

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say Galecrown Spire: 10 of 10 on idle, first visit, lowest Health 132 of 208. The warning about ranged monsters never mattered with my build. It felt too easy after how hard Sallow was.; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Job board; press Hand in all; key Escape; build Glassblower next to Handcart; look"
```

```text
Call 54 of 90, run 39 of 150, about 11.3 hours played
Noted.
You put up a Glassblower.
Millbrook | Biscuit | 23513 gold | Character level 82 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?), Glassblower (?)
Bottom of the screen: Next: your Bitter Buckler is only item level 59. The smith makes level 80 gear for 330 gold a try, or 2,640 for a rare with a bonus you pick. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 42 Fittings, 115 Peat, 17 Bricks, 141 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 55

```text
/home/user/gamerquest/tools/petgamer/play "go Glassblower; more; key Escape; build Storehouse in front of Glassblower; press Build B; more"
```

```text
Call 55 of 90, run 39 of 150, about 11.3 hours played
That was all of it.
You can't afford a Storehouse. It costs 10 Timber, 4 Planks.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 23513 gold | Character level 82 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?), Glassblower (?)
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 42 Fittings, 115 Peat, 17 Bricks, 141 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 56

```text
/home/user/gamerquest/tools/petgamer/play "go Glassblower; more"
```

```text
Call 56 of 90, run 39 of 150, about 11.3 hours played
That was all of it.
Glassblower | 23513 gold | Leave Esc | Waiting. It needs 2 Stormglass, 1 Herb to start a batch. | Each batch turns 2 Stormglass, 1 Herb into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 0 of 6 · you have 141 | Put in 2 | Fill | Take back | Herbs 0 of 3 · you have 0, from Wild Herbs in Crop Plots | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Stormglass) [3] Fill (Stormglass) (greyed: Take back) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 57

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; press Build B; more"
```

```text
Call 57 of 90, run 39 of 150, about 11.3 hours played
That was all of it.
Millbrook | Biscuit | 23513 gold | Character level 82 | 2 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?), Glassblower (?)
Bottom of the screen: 23513 gold Scrap 13 Ore 62 Heartwood 13 Contraband 71 Cinderstone 18 Steel 136 Peat 115 Stormglass 141 Tools 4 Fittings 42 Bricks 17 Planks 120 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 1 Workshops 5 Moving and storage Run bonuses 2 Helpers 1 One of a kind Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Sprinkler 4 Ingots, 2 Planks Herb Garden 8 Timber Well 15 Scrap Herbalist 30 Timber, 15 Ore Crop Plot 3 Timber Scarecrow 4 Timber, 2 Scrap Compost Heap 8 Peat, 4 Timber Greenhouse 10 Steel, 6 Stormglass Vegetable Patch, Chicken Coop, Beehive after Rebuild the tavern from Tobin's workshop (Around town tab): 20 Timber, 10 
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 42 Fittings, 115 Peat, 17 Bricks, 141 Stormglass
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 1* [5] Workshops 5 [6] Moving and storage [7] Run bonuses 2 [8] Helpers 1 [9] One of a kind (greyed: Sprinkler 4 Ingots, 2 Planks) (greyed: Herb Garden 8 Timber) (greyed: Well 15 Scrap) (greyed: Herbalist 30 Timber, 15 Ore) (greyed: Crop Plot 3 Timber) (greyed: Scarecrow 4 Timber, 2 Scrap) (greyed: Compost Heap 8 Peat, 4 Timber) [10] Greenhouse 10 Steel, 6 Stormglass
```

### 58

```text
/home/user/gamerquest/tools/petgamer/play "press Done building; go Dungeons; press 3; idle"
```

```text
Call 58 of 90, run 49 of 150, about 11.5 hours played
Dungeon cleared! The run is over: 48 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 55 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 58 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 58 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 62 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 53 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 52 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 62 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 53 kills in all.
THE WHOLE STRETCH: 10 runs of The Briarwood. 10 cleared. 1,194 gold, 561 XP and 109 items. Gained 97 Timber, 33 Bricks, 10 Fittings, 2 Ingots. Used 20 Peat, 12 Ore, 10 Steel, 6 Stormglass. Stopped: Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 4 · 53 kills · 53 XP earned (kept) | Banked 109 gold, 13 Timber and brought home 10 items (see your cottage). | Never got hit · 3 Mana Potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your handcart loaded 2 Peat, 2 Timber, 2 Steel, 1 Ingot into the workshops. | Your farm made 2 Fittings, 2 Ingots, 3 Bricks. | The storehouse sent 2 Fittings, 2 Ingots, 3 Bricks to your supplies. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Nervous Cartographer done. Hand it in at the job board. | Mace of Precision | Sharp Gloves | Hunter's Jerkin | Sharp Hand Axe | Ring of Precision | Sharp Bow | Jerkin of Embers | Short Sword of Precision | Tome of the Mind | Ashen Buckler
BUTTONS: [1] Back to town
```

### 59

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say Ten quick Briarwood runs refilled Timber and the workshops kept turning the whole time. That feels fair.; build Crop Plot; build Crop Plot; build Storehouse in front of Glassblower; go Crop Plot; more"
```

```text
Call 59 of 90, run 49 of 150, about 11.5 hours played
Noted.
You put up a Crop Plot.
You put up a Crop Plot.
There's no free spot for a Storehouse there. The game says: Something already stands there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 24707 gold | Character level 82 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter, Handcart, Fitter, 5 Storehouse, Kiln, Glassblower (?), 2 Crop Plot (+)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then your Bitter Buckler is only item level 59. The smith makes level 80 gear for 330 gold a try, or 2,640 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 90 Timber, 50 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 2 Ingots, 120 Planks, 4 Tools, 126 Steel, 52 Fittings, 95 Peat, 50 Bricks, 135 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 60

```text
/home/user/gamerquest/tools/petgamer/play "go Crop Plot; more"
```

```text
Call 60 of 90, run 49 of 150, about 11.5 hours played
That was all of it.
Crop Plot | 24707 gold | Leave Esc | Pick something to plant. It grows a little for every dungeon floor you clear. | Wheat | The easy one. Four sheaves of Wheat for the Mill. | Seed: 15 gold · grows in 6 floors · gives 4 Wheat | Plant | Wild Herbs | Sage, feverfew and something Hilde won't name. The Apothecary brews them into potions. | Seed: 20 gold · grows in 7 floors · gives 3 Herbs | Plant | Turnips | Quick and forgiving. Vegetables for the tavern. | Seed: 25 gold · grows in 6 floors · gives 3 Vegetables | Plant | Briar Mushrooms | A log of spores from the Briarwood. Mushrooms for the tavern, or bait. | Seed: 30 gold, 1 Timber · grows in 8 floors · gives 3 Briar Mushrooms | Plant | Healroot | A red root that brews itself into a Health Potion if you leave it long enough. | Seed: 60 gold, 2 Ore · grows in 10 floors · gives a Health Potion | Plant | Thornberry Bush | A cutting from Thornwick Grove. It bites, but the berries are worth it. | Seed: 50 gold, 2 Heartwood · grows in 12 floors · gives 3 Thornberries | Plant | Manabloom | A blue flower that hums at night. It ripens into a Mana Potion. | Seed: 90 gold, 3 Heartwood · grows in 14 floors · gives a Mana Potion | Plant | Fire Peppers | Planted in a pinch of Cinderstone. Peppers, and the salt that crusts on them. | Seed: 70 gold, 2 Cinderstone · grows in 10 floors · gives 3 Goblin Peppers and 1 Fire Salt | Plant | Sewer Cres ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Plant (Wheat) [3] Plant (Wild Herbs) [4] Plant (Turnips) [5] Plant (Briar Mushrooms) [6] Plant (Healroot) [7] Plant (Thornberry Bush) [8] Plant (Manabloom) [9] Plant (Fire Peppers) [10] Plant (Sewer Cress) [11] Plant (Golden Wheat) [12] Plant (Wayfern)
```

### 61

```text
/home/user/gamerquest/tools/petgamer/play "press 3; key Escape; go Crop Plot 2; press Plant; more"
```

```text
Call 61 of 90, run 49 of 150, about 11.5 hours played
11 buttons say that: plant (wheat), plant (wild herbs), plant (turnips), plant (briar mushrooms), plant (healroot), plant (thornberry bush). Say which, or use its number.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Crop Plot | 24687 gold | Leave Esc | Pick something to plant. It grows a little for every dungeon floor you clear. | Wheat | The easy one. Four sheaves of Wheat for the Mill. | Seed: 15 gold · grows in 6 floors · gives 4 Wheat | Plant | Wild Herbs | Sage, feverfew and something Hilde won't name. The Apothecary brews them into potions. | Seed: 20 gold · grows in 7 floors · gives 3 Herbs | Plant | Turnips | Quick and forgiving. Vegetables for the tavern. | Seed: 25 gold · grows in 6 floors · gives 3 Vegetables | Plant | Briar Mushrooms | A log of spores from the Briarwood. Mushrooms for the tavern, or bait. | Seed: 30 gold, 1 Timber · grows in 8 floors · gives 3 Briar Mushrooms | Plant | Healroot | A red root that brews itself into a Health Potion if you leave it long enough. | Seed: 60 gold, 2 Ore · grows in 10 floors · gives a Health Potion | Plant | Thornberry Bush | A cutting from Thornwick Grove. It bites, but the berries are worth it. | Seed: 50 gold, 2 Heartwood · grows in 12 floors · gives 3 Thornberries | Plant | Manabloom | A blue flower that hums at night. It ripens into a Mana Potion. | Seed: 90 gold, 3 Heartwood · grows in 14 floors · gives a Mana Potion | Plant | Fire Peppers | Planted in a pinch of Cinderstone. Peppers, and the salt that crusts on them. | Seed: 70 gold, 2 Cinderstone · grows in 10 floors · gives 3 Goblin Peppers and 1 Fire Salt | Plant | Sewer Cres ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Plant (Wheat) [3] Plant (Wild Herbs) [4] Plant (Turnips) [5] Plant (Briar Mushrooms) [6] Plant (Healroot) [7] Plant (Thornberry Bush) [8] Plant (Manabloom) [9] Plant (Fire Peppers) [10] Plant (Sewer Cress) [11] Plant (Golden Wheat) [12] Plant (Wayfern)
```

### 62

```text
/home/user/gamerquest/tools/petgamer/play "press 3; key Escape; go Glassblower; press 2; key Escape; go Job board; press Hand in all; key Escape; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Dungeons; press 10; idle"
```

```text
Call 62 of 90, run 50 of 150, about 11.5 hours played
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Health 208 / 208 | Mana 32 / 32 | Galecrown Spire · floor 1 / 28 | Menu O
No enemies in sight.
Log: You enter Galecrown Spire.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Guardian Spirit 7 mp [13] 3 Iron Strike 4 mp [14] 4 Catch Breath 0 mp [15] 5 Arcane Blast 7 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 63

```text
/home/user/gamerquest/tools/petgamer/play "idle"
```

```text
Call 63 of 90, run 59 of 150, about 12.4 hours played
Dungeon cleared! The run is over: 249 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 226 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 239 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 247 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 237 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 238 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 257 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 261 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 252 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 4,420 gold, 195,731 XP (level 82 to 83) and 216 items. Gained 168 Stormglass, 60 Bricks, 18 Fittings. Used 42 Peat, 40 Timber, 18 Steel, 2 Ingots. Stopped: Smelter (leaving you your Ore), Fitter (out of Ingots), Kiln (leaving you your Timber), Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 28 · 252 kills · 20020 XP earned (kept) | Banked 437 gold, 19 Stormglass and brought home 22 items (see your cottage). | Lowest Health: 148 of 210 · 1 Mana Potion used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Twitchy Scout done. Hand it in at the job board. | Chain Shirt of Vigor | Bow of the Fox | Chain Shirt | Tome of Precision | Leather Cap of Precision | Border Tome | Sharp Hand Axe | Raven Boots | Gravewarden's Hood | Buckler | Buckler | Ring of Fortune | Leather Cap of the Fox | Bow of Embers | Short Sword of the Mind | Weathered Buckler | Chain Shirt | Short Sword of the Mind | Gilded Gloves | Bow of the Mind | Boots of Precision | Maul of the Mind
BUTTONS: [1] Back to town
```

### 64

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Crop Plot; more; key Escape; go Glassblower; more"
```

```text
Call 64 of 90, run 59 of 150, about 12.4 hours played
That was all of it.
That was all of it.
Glassblower | 38388 gold | Leave Esc | Waiting. It needs 1 Herb more to start a batch. | Each batch turns 2 Stormglass, 1 Herb into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 6 of 6 · you have 309 | Put in 2 | Fill | Take back | Herbs 0 of 3 · you have 3 | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Stormglass) [3] Put in 1 (Herbs) [4] Fill (Herbs) (greyed: Take back) (greyed: Take) [5] Take what's ready and fill it up
```

### 65

```text
/home/user/gamerquest/tools/petgamer/play "press 5; key Escape; go Handcart; more; key Escape; look"
```

```text
Call 65 of 90, run 59 of 150, about 12.4 hours played
That was all of it.
Millbrook | Biscuit | 38388 gold | Character level 83 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?), Glassblower, Crop Plot (+), Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 50 Timber, 50 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 108 Steel, 70 Fittings, 53 Peat, 110 Bricks, 309 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 66

```text
/home/user/gamerquest/tools/petgamer/play "build Crop Plot; build Crop Plot; build Storehouse in front of Glassblower; go Crop Plot 2; look"
```

```text
Call 66 of 90, run 59 of 150, about 12.4 hours played
You put up a Crop Plot.
You put up a Crop Plot.
There's no free spot for a Storehouse there. The game says: Something already stands there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 38388 gold | Character level 83 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?), Glassblower, 3 Crop Plot (+), Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 42 Timber, 50 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 108 Steel, 70 Fittings, 53 Peat, 110 Bricks, 309 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 67

```text
/home/user/gamerquest/tools/petgamer/play "go Handcart"
```

```text
Call 67 of 90, run 59 of 150, about 12.4 hours played
Handcart | 38388 gold | Leave Esc | Loads the Smelter, the Fitter, the Kiln and the Glassblower from your supplies, up to 6 things a floor. | How much to leave you | Ore you have 50, none to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Timber you have 42, none to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Steel you have 108, 58 to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Ingots you have 0, none to spare | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Peat you have 53, 3 to spare | Auto: keep 50 | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Stormglass you have 309, all of it for the Glassblower | Auto: keep 400, for the Sledge and furs | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Herbs you have 0, all of it for the Glassblower | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Ore) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [3] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Timber) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [4] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Steel) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [5] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Ingots) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an} [6] Auto: keep 50 Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000 Don (Peat) = Auto: keep 50 of {Auto: keep 50 / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use any} [7] Auto: keep 400, for the Sledge and furs Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep  (Stormglass) = Auto: keep 400, for the Sledge and furs of {Auto: keep 400, for the Sledge and furs / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / K} [8] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Herbs) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 68

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; say The Handcart even loads the Glassblower, once it has Herbs. But Herbs mean walking to each Crop Plot and replanting by hand, which is a chore next to everything else being automatic.; go Crop Plot; press 3; key Escape; go Crop Plot 2; press 3; key Escape; go Crop Plot 3; press 3; key Escape; go Crop Plot 4; press 3; key Escape"
```

```text
Call 68 of 90, run 59 of 150, about 12.4 hours played
Noted.
Millbrook | Biscuit | 38308 gold | Character level 83 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Message: You plant the wild herbs. Clear some dungeon floors and it'll be ready.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?), Glassblower, 4 Crop Plot
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 42 Timber, 50 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 108 Steel, 70 Fittings, 53 Peat, 110 Bricks, 309 Stormglass, 3 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 69

```text
/home/user/gamerquest/tools/petgamer/play "move Glassblower next to Handcart; build Storehouse in front of Glassblower; go Dungeons; press 10; idle"
```

```text
Call 69 of 90, run 59 of 150, about 12.4 hours played
You moved the Glassblower. It costs nothing.
There's no free spot for a Storehouse there. The game says: Something already stands there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 38308 gold | Character level 83 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?), Glassblower, 4 Crop Plot
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 42 Timber, 50 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 108 Steel, 70 Fittings, 53 Peat, 110 Bricks, 309 Stormglass, 3 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 70

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 10"
```

### 71

```text
/home/user/gamerquest/tools/petgamer/play "idle"
```

```text
Call 70 of 90, run 60 of 150, about 12.4 hours played
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Health 210 / 210 | Mana 32 / 32 | Galecrown Spire · floor 1 / 28 | Menu O
No enemies in sight.
Log: You enter Galecrown Spire.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Mend 4 mp [12] 2 Guardian Spirit 7 mp [13] 3 Iron Strike 4 mp [14] 4 Catch Breath 0 mp [15] 5 Arcane Blast 7 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

```text
Call 71 of 90, run 69 of 150, about 13.2 hours played
Dungeon cleared! The run is over: 246 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 223 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 226 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 231 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 245 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 249 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 235 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 261 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 237 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 4,636 gold, 169,206 XP (level 83 to 85) and 190 items. Gained 159 Stormglass. Used 3 Herbs. Stopped: Smelter (leaving you your Ore), Fitter (out of Ingots), Kiln (leaving you your Timber), Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 28 · 237 kills · 14832 XP earned (kept) | Banked 364 gold, 21 Stormglass and brought home 16 items (see your cottage). | Lowest Health: 164 of 210 · 1 Mana Potion used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Brought home the Torn Journal Page done. Hand it in at the job board. | Bow of Precision | Tome | Buckler | Wayward Tome | Amulet of Fortune | Sharp Hand Axe | Staff of Precision | Midnight Gloves | Ring of the Mind | Greataxe of the Mind | Ring of Embers | Leather Cap | Mace of Precision | Ring of Embers | Weathered Buckler | Bow of Precision
BUTTONS: [1] Back to town
```

### 72

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Job board; press Hand in all; key Escape; go Crop Plot; press 3; key Escape; go Crop Plot 2; press 3; key Escape"
```

### 73

```text
/home/user/gamerquest/tools/petgamer/play "go Crop Plot 3; press 3; key Escape; go Crop Plot 4; press 3; key Escape; go Glassblower; press Take what's ready and fill it up; more"
```

```text
Call 72 of 90, run 69 of 150, about 13.2 hours played
Millbrook | Biscuit | 55302 gold | Character level 86 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Message: You plant the wild herbs. Clear some dungeon floors and it'll be ready.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?), Glassblower (!), 2 Crop Plot, 2 Crop Plot (!)
Bottom of the screen: Next: your Bitter Buckler is only item level 59. The smith makes level 80 gear for 330 gold a try, or 2,640 for a rare with a bonus you pick. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 13 Scrap, 42 Timber, 50 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 108 Steel, 70 Fittings, 53 Peat, 110 Bricks, 468 Stormglass, 6 Herbs
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 73 of 90, run 69 of 150, about 13.2 hours played
That was all of it.
Glassblower | 55262 gold | Leave Esc | Working. Makes 2 Lenses in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Stormglass, 1 Herb into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 6 of 6 · you have 468 | Put in 2 | Fill | Take back | Herbs 3 of 3 · you have 9 | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Stormglass) (greyed: Put in 1) (greyed: Fill) [3] Take back (Herbs) (greyed: Take) [4] Take what's ready and fill it up
```

### 74

```text
/home/user/gamerquest/tools/petgamer/play "takedown Kiln; takedown Smelter; takedown Fitter; build Storehouse in front of Glassblower; go Dungeons; press 10; idle"
```

```text
Call 74 of 90, run 69 of 150, about 13.2 hours played
You took the Kiln down and got back 20 Peat, 8 Planks, 4 Fittings.
You took the Smelter down and got back 20 Ore, 10 Scrap.
You took the Fitter down and got back 20 Steel, 10 Planks, 4 Tools.
Close what is open first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Stormglass) (greyed: Put in 1) (greyed: Fill) [3] Take back (Herbs) (greyed: Take) [4] Take what's ready and fill it up
```

### 75

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; build Storehouse in front of Glassblower; go Dungeons; press 10; idle"
```

```text
Call 75 of 90, run 79 of 150, about 14.0 hours played
You put up a Storehouse, and turned the Glassblower to face it.
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Dungeon cleared! The run is over: 242 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 253 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 248 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 238 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 240 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 248 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 255 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 245 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 242 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 4,267 gold, 119,839 XP (level 86 to 87) and 216 items. Gained 159 Stormglass, 24 Lenses. Used 9 Herbs. Stopped: Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 28 · 242 kills · 10967 XP earned (kept) | Banked 394 gold, 17 Stormglass and brought home 25 items (see your cottage). | Lowest Health: 154 of 211 · 2 Mana Potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Fretful Herbalist done. Hand it in at the job board. | Amulet of Precision | Crooked Short Sword | Bow of Precision | Boots of Embers | Ring of Embers | Greataxe of Vigor | Gloves | Harrow Short Sword | Amulet of the Fox | Greataxe of Vigor | Sturdy Chain Shirt | Bow of the Fox | Maul of Embers | Sharp Short Sword | Featherstep Boots | Boots | Short Sword of Vigor | Buckler | Gloves of the Long Grudge | Jerkin | Brother Tam's Hymnal | Sharp Mace | Greataxe of the Mind | Short Sword of the Fox | Stubborn Staff
BUTTONS: [1] Back to town
```

### 76

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Crop Plot; press 3; key Escape; go Crop Plot 2; press 3; key Escape; go Crop Plot 3; press 3; key Escape; go Crop Plot 4; press 3; key Escape; look"
```

```text
Call 76 of 90, run 79 of 150, about 14.0 hours played
Millbrook | Biscuit | 59449 gold | Character level 87 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Message: You plant the wild herbs. Clear some dungeon floors and it'll be ready.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 110 Bricks, 627 Stormglass, 12 Herbs, 36 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 77

```text
/home/user/gamerquest/tools/petgamer/play "go Job board; press Hand in all; key Escape; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Dungeons; press 10; idle"
```

```text
Call 77 of 90, run 89 of 150, about 14.8 hours played
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Dungeon cleared! The run is over: 245 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 232 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 254 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 229 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 232 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 259 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 243 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 242 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 244 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 3,791 gold, 96,719 XP (level 87 to 88) and 207 items. Gained 167 Stormglass, 24 Lenses. Used 12 Herbs. Stopped: Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 28 · 244 kills · 9591 XP earned (kept) | Banked 421 gold, 30 Stormglass and brought home 21 items (see your cottage). | Lowest Health: 165 of 211 · 1 Mana Potion used | A stormling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Ring of the Scholar | Bow of Precision | Leather Cap of Precision | Gloves | Sturdy Leather Cap | Short Sword of Vigor | Jerkin | Gloves of the Fox | Gloves of Precision | Ring of the Mind | Gloves of Vigor | Greataxe of Precision | Border Buckler | Tome of the Mind | Mace of Embers | Dusk Buckler | Wayward Mace | Maul of Embers | Patient Boots | Sharp Greataxe | Maul of Precision
BUTTONS: [1] Back to town
```

### 78

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Workshop; press Around town; more"
```

```text
Call 78 of 90, run 89 of 150, about 14.8 hours played
That was all of it.
Workshop | 74184 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 4 | Adventuring 1 | Around town 7 | Your cottage 1 | Built 14 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 36 Timber, 74184 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 36 Timber, 23 Scrap, 74184 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 134 Planks, 74184 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 4 [3] Adventuring 1 [4] Around town 7* [5] Your cottage 1 [6] Built 14 [7] Build it (Fishing rod) [8] Build it (Rebuild the tavern) (greyed: Build it) [9] Build it (War drum) (greyed: Build it) [10] Build it (Build ledger) [11] Build it (Sledge and furs) (greyed: Build it) [12] Build it (Build the museum) [13] Build it (Drafting table)
```

### 79

```text
/home/user/gamerquest/tools/petgamer/play "press 11; key Escape; say Bought Sledge and furs: Frostfang Pass is open. Six expedition loops of Spire on idle never once dipped under half Health, so the Spire itself got dull by the end.; items"
```

```text
Call 79 of 90, run 89 of 150, about 14.8 hours played
Noted.
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Gallows Hand Axe (rare, level 71, weapon): 9–24 damage, +18 Health, +4 spell power, +2 weapon damage | [chest] Honest Chain Shirt (rare, level 74, chest): +6 armor, +18 Health, +4% dodge, +4 spell power | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Nameless Boots (rare, level 70, boots): +2% dodge, +18 Health, +4 armor | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Wayward Boots (rare, level 81, boots): +6% dodge, +5 armor, +20 Health {if equipped: +2 Health, +1 armor} | ▲ Moonlit Chain Shirt (rare, level 79, chest): +11 armor, +4% dodge, +19 Health {if equipped: +1 Health, +5 armor, -4 spell power} | ▲ Midnight Leather Cap (rare, level 59, helmet): +8 Health, +4% dodge, +4 armor, +3 spell power {if equipped: -1 Health, -1 armor, +3 spell power} | Stormglass Tome (unique, level 82, offhand): +10% spell damage, +3 spell power, +13 mana, The pages crackle when you turn them, and your hair stands up. {if equipped: -15 Health, -8 armor, +13 mana} | Gravewarden's Hood (unique, level 82, helmet): +10 Health, Heal 5 Health each time you kill something, +4% XP earned, It smells of turned earth and lamp oil, and the dead never argue with it. {if equipped: +1 Health, -5 armor} | Cobbler's Last Hope (unique, level 82, boots): +7% dodge, +10 Health, Somebody walked out of the Warren in these. Nobody else did. {if equipped: -8 Health, -4 armor} | Amulet of Embers (magic, level 82, amulet): +4 spell power {if equipped: -16 Health, +4 spell power} | Raven Greataxe (rare, level 82, weapon): 13–40 damage, two-handed, +20 Health, +4 spell power {if equipped: +8 damage, -13 Health, -8 armor, -3 spell power} | Buckler of Precision (magic, level 82, offhand): +5 armor, +4% crit chance {if equipped: -15 Health, -3 armor, -3 spell power} | Solemn Short Sword (rare, level 82, weapon): 13–20 damage, +6 mana, +4% dodge, +3 weapon damage {if equipped: +1 damage, -18 Health, +6 mana, -4 spell power} | Amulet of Fortune (magic, level 82, amulet): +26% chance of magic or better gear {if equipped: -16 Health} | Faithful Mace (rare, level 82, weapon): 17–20 damage, +4% dodge, +4 spell power {if equipped: -18 Health} | Quiet Ring (rare, level 82, ring): +4 spell power, +26% gold found, +9% XP earned {if equipped: -16 Health, +4 spell power} | Jerkin of the Fox (magic, level 82, chest): +17 Health, +4% dodge {if equipped: -1 Health, -6 armor, -4 spell power} | Greataxe of the Fox (magic, level 82, weapon): 13–40 damage, two-handed, +4% dodge {if equipped: +8 damage, -33 Health, -8 armor, -7 spell power} | Gilded Gloves (magic, level 82, gloves): +2% crit chance, +26% gold found {if equipped: -16 Health, -3 spell power} | Gloves of the Long Grudge (unique, level 81, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +3 weapon damage, They remember every hit you've taken, and they want a word about it. {if equipped: +3 damage, -16 Health, -3 spell power} | Band of First Blood (unique, level 79, ring): Your hits do 20% more damage to enemies that haven't been hurt yet, +2% crit chance, Whoever strikes first strikes hardest. The ring insists on it. {if equipped: -16 Health} (and 203 more, lower level)
Millbrook | Biscuit | 24184 gold | Character level 88 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then clear Frostfang Pass (level 77+). Save some gold too: the Vault lift after it costs 70,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 80

```text
/home/user/gamerquest/tools/petgamer/play "wear Wayward Boots; wear Moonlit Chain Shirt; wear Gravewarden's Hood; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Dungeons; press Set out (Frostfang Pass, Next); idle"
```

```text
Call 80 of 90, run 99 of 150, about 15.9 hours played
You equip Wayward Boots (level 81) instead of Nameless Boots.
You equip Moonlit Chain Shirt (level 79) instead of Honest Chain Shirt.
You equip Gravewarden's Hood (level 82) instead of Sturdy Leather Cap.
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Dungeon cleared! The run is over: 1622 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 1624 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 1556 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 1713 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 1597 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 1690 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 1675 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 1712 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 1619 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 1599 kills in all.
THE WHOLE STRETCH: 10 runs of Frostfang Pass. 10 cleared. 5,924 gold, 229,421 XP (level 88 to 89) and 282 items. Gained 288 Rime. Stopped: Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 36 · 1599 kills · 22007 XP earned (kept) | Banked 358 gold, 34 Rime and brought home 20 items (see your cottage). | Lowest Health: 70 of 215 · 1 Health Potion and 6 Mana Potions used | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Twitchy Scout done. Hand it in at the job board. | Bow of the Fox | Staff of the Mind | Hand Axe of the Mind | Boots | Leather Cap of the Mind | Jerkin | Bow of Embers | Jerkin | Ring of Embers | Ring of the Scholar | Buckler | Gloves | Mace of Embers | Tome of Vigor | Short Sword of Precision | Staff | Short Sword of Precision | Boots of the Fox | Nameless Leather Cap | Bow of the Mind
BUTTONS: [1] Back to town
```

### 81

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say Frostfang Pass: 10 of 10 on idle, first visit, about 1600 kills a run, and Arcane Blast mows the wolf packs. Great fun to read. Lowest Health 70 was the first time in ages I looked twice.; go Job board; press Hand in all; key Escape; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Workshop; press Around town; more"
```

```text
Call 81 of 90, run 99 of 150, about 15.9 hours played
Noted.
That was all of it.
Workshop | 51777 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 4 | Adventuring 1 | Around town 6 | Your cottage 1 | Built 15 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 36 Timber, 51777 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 36 Timber, 23 Scrap, 51777 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 13 Heartwood, 134 Planks, 51777 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 4 [3] Adventuring 1 [4] Around town 6* [5] Your cottage 1 [6] Built 15 [7] Build it (Fishing rod) [8] Build it (Rebuild the tavern) (greyed: Build it) [9] Build it (War drum) (greyed: Build it) [10] Build it (Build ledger) (greyed: Build it) (greyed: Build it) [11] Build it (Build the museum) [12] Build it (Drafting table)
```

### 82

```text
/home/user/gamerquest/tools/petgamer/play "press 7; key Escape; go Pond; look; press Build B; press Workshops; more"
```

```text
Call 82 of 90, run 99 of 150, about 15.9 hours played
...gold (you have 134 Steel, 74 Fittings, 134 Planks, 51777 gold) | Build it | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 13 Heartwood, 134 Planks, 51777 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 70 Ore, 51777 gold) | Build it | Vault lift | A cage and a winch to get you down the Deepvault shaft, and back up. | 450 Rime, 45 Cold Stores, 45 Fittings, 70000 gold (you have 288 Rime, 0 Cold Stores, 74 Fittings, 51777 gold) | Cold Stores come from the Icehouse. | 162 Rime to go: about 6 more clears of Frostfang Pass, going by your last few. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 70 Ore, 18 Cinderstone, 8 Tools, 51777 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 36 Timber, 70 Ore, 23 Scrap, 51777 gold) | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 36 Timber, 134 Planks, 51777 gold) | Build it | ↓ After the fishing rod or the tavern or the footbridge over the brook or the 
BANNER: New: Fishing - Walk into the pond by the tavern to cast. The Fisher has challenges once you've caught a few.
Millbrook | Biscuit | 51677 gold | Character level 89 | 5 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: 51677 gold Scrap 23 Timber 32 Ore 70 Heartwood 13 Contraband 71 Cinderstone 18 Steel 134 Peat 79 Stormglass 394 Rime 288 Tools 8 Fittings 74 Bricks 65 Lenses 15 Planks 134 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 8 Workshops 9 Moving and storage 6 Run bonuses 6 Helpers 1 One of a kind 1 Workshops turn one supply into another as you clear floors: Wheat into Flour, Timber into Planks, Herbs into potions. Each puts what it makes into the building it faces, so a chain runs itself. A Thresher picks the plots around it. Bakery 8 Planks, 4 Ore Toolworks 10 Planks, 6 Ingots Fitter 20 Steel, 10 Planks, 4 Tools Kiln 20 Peat, 8 Planks, 4 Fittings Glassblower 26 Stormglass, 13 Bricks, 6 Fittings · 1 up I
Supplies: 23 Scrap, 32 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 288 Rime
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 8 [5] Workshops 9* [6] Moving and storage 6 [7] Run bonuses 6 [8] Helpers 1 [9] One of a kind 1 [10] Bakery 8 Planks, 4 Ore (greyed: Toolworks 10 Planks, 6 Ingots) [11] Fitter 20 Steel, 10 Planks, 4 Tools [12] Kiln 20 Peat, 8 Planks, 4 Fittings [13] Glassblower 26 Stormglass, 13 Bricks, 6 Fittings · 1 up [14] Icehouse 20 Rime, 10 Bricks, 10 Planks (greyed: Thresher 6 Planks, 3 Ingots) [15] Mill 12 Timber, 6 Scrap [16] Sawmill 15 Timber, 6 Ore (greyed: Mint 30 Ingots, 20 Planks, 250) [17] Smelter 20 Ore, 10 Scrap [18] Apothecary 6 Planks, 6 Ore (greyed: Still 4 Ingots, 4 Planks)
```

### 83

```text
/home/user/gamerquest/tools/petgamer/play "press Done building; go Pond; look; more"
```

```text
Call 83 of 90, run 99 of 150, about 15.9 hours played
...war drum or the pet house, bigger | Better reel | Bites come about a third faster. | Needs the fishing rod first. | Tavern kitchen | A proper kitchen, so Hilde can keep two meals going at once and cook Smoked Eel, Cinder Chili and the Adventurer's Feast. | Needs the tavern first. | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | Needs the footbridge over the brook first. | Challenge board | A board by the north road with three more ways to make a late dungeon harder: a dry run (no potions), lights out (you see 3 tiles) and a swarm (twice the monsters). Clearing one earns its boss trophy for the museum. | Needs the war drum first. | Pet house, grand | An upstairs, a scratching post and a window seat. Room for 3. | Needs the pet house, bigger first. | ↓ After the better reel or the hedgerow or the pet house, grand | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel first. | Spinning lure | Less junk on the hook, and rare fish bite half again as often. | Needs the better reel first. | Drain the bottom field | Digs drains through the boggy field in the far corner, past the gap in the east hedge. It's the last land south of town. | Needs the hedgerow first. | Pet house, palatial | A conservatory, a heated floor and a bell on a rope that nobody's allowed to ring. Room for 4, and that's the lot. | Needs the pet house, grand first. | ↓ After the tackle box or the spinning lure | Keepnet | Every fishing spot in a dungeon gives you one more cast before the fish scatter. | Needs the tackle box first. | Golden hook | Rare fish bite twice as often, and everything comes in a little heavier. The Fisher is jealous. | Needs the spinning lure first. | Tobin has 1 more idea
Millbrook | Biscuit | 51677 gold | Character level 89 | 5 talent points to spend at the Training hall | Build B | Menu O | Save slots
Message: You reel in and pack up the rod.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: Next: equip the better gear in your cottage (3 pieces, at the gear stand). Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 23 Scrap, 32 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 288 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 84

```text
/home/user/gamerquest/tools/petgamer/play "go Training hall; press Talents and builds; press Adventurer POINTS; press + (Prospector); press + (Prospector); press + (Prospector); press Warrior POINTS; press + (Iron Skin); press + (Iron Skin); key Escape; go Dungeons; press Set out (Frostfang Pass); idle"
```

```text
Call 84 of 90, run 109 of 150, about 16.9 hours played
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Dungeon cleared! The run is over: 1604 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 1581 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 1674 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 1658 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 1600 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 1567 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 1594 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 1642 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 1601 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 1642 kills in all.
THE WHOLE STRETCH: 10 runs of Frostfang Pass. 10 cleared. 6,962 gold, 212,778 XP (level 89 to 90) and 301 items. Gained 232 Rime. Stopped: Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 36 · 1642 kills · 20665 XP earned (kept) | Banked 466 gold, 14 Rime and brought home 28 items (see your cottage). | Lowest Health: 150 of 215 · 4 Mana Potions used | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Fretful Herbalist done. Hand it in at the job board. | Greataxe of the Mind | Ring of Embers | Bow of the Mind | Sharp Mace | Maul of Embers | Gloves | Ring of the Fox | Chain Shirt of the Mind | Buckler of the Mind | Bow of Precision | Gloves of Vigor | Bow of the Fox | Gilded Ring | Mace of the Mind | Widow's Ring | Sharp Bow | Sturdy Jerkin | Tome | Leather Cap | Gloves | Hand Axe of Precision | Staff | Gloves of Precision | Amulet of Embers | Mace of Precision | White Stag Bow | Bitter Hand Axe | Leather Cap of Fortune
BUTTONS: [1] Back to town
```

### 85

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Hand in all; key Escape; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; items"
```

```text
Call 85 of 90, run 109 of 150, about 16.9 hours played
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Gallows Hand Axe (rare, level 71, weapon): 9–24 damage, +18 Health, +4 spell power, +2 weapon damage | [chest] Moonlit Chain Shirt (rare, level 79, chest): +11 armor, +4% dodge, +19 Health | [helmet] Gravewarden's Hood (unique, level 82, helmet): +10 Health, Heal 5 Health each time you kill something, +4% XP earned, It smells of turned earth and lamp oil, and the dead never argue with it. | [gloves] Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Wayward Boots (rare, level 81, boots): +6% dodge, +5 armor, +20 Health | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power {if equipped: +5 Health, +4 spell power} | ▲ Raven Mace (rare, level 87, weapon): 17–21 damage, +21 Health, +7 mana, +4 spell power {if equipped: +0.5 damage, +3 Health, +7 mana} | ▲ Hollow Tome (rare, level 86, offhand): +10% spell damage, +7 spell power, +5 armor, +21 Health {if equipped: +6 Health, -3 armor, +4 spell power} | ▲ Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power {if equipped: +3 damage, +5 Health, +1 spell power} | Wayfarer's Almanac (unique, level 87, offhand): +10% spell damage, +3 spell power, +6% XP earned, +6% chance of magic or better gear, +11 mana, Tide tables, star charts, and a pressed flower from somewhere you've never been. {if equipped: -15 Health, -8 armor, +11 mana} | Mudlark Waders (unique, level 87, boots): +2% dodge, +8% gold found, +6% chance of magic or better gear, They leak, but somehow only coins ever get in. {if equipped: -20 Health, -5 armor} | Kindling Band (unique, level 87, ring): Your hits do 10% more damage to Burning enemies, +3% crit chance, It's warm to the touch, and warmer the closer you get to something on fire. {if equipped: -16 Health} | Hollow Chain Shirt (rare, level 87, chest): +12 armor, +4 spell power, +4% crit chance {if equipped: -19 Health, +1 armor, +4 spell power} | Cinderlash (unique, level 84, weapon): 10–27 damage, Your weapon hits set enemies Burning for 7 damage a turn, Whatever you kill bursts, doing 7 damage to everything next to it, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. {if equipped: -18 Health, -4 spell power} | Shepherd's Bell (unique, level 82, amulet): Heal 3 Health each time you kill something, Gain 3 Guard each time you kill something, It rings when something's lost, and when something's found. {if equipped: -16 Health} | Gloves of the Long Grudge (unique, level 81, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +3 weapon damage, They remember every hit you've taken, and they want a word about it. {if equipped: +3 damage, -16 Health, -3 spell power} | Biscuit's Greataxe (rare, level 62, weapon): 11–32 damage, two-handed, +16 Health, +5 mana {if equipped: +3 damage, -17 Health, -8 armor, +5 mana, -7 spell power} | Biscuit's Greataxe (rare, level 62, weapon): 11–32 damage, two-handed, +16 Health, +4% dodge, +3 spell power {if equipped: +3 damage, -17 Health, -8 armor, -4 spell power} | Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana {if equipped: -4 Health, -5 armor, +5 mana}
Millbrook | Biscuit | 72862 gold | Character level 91 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: Next: equip the better gear in your cottage (4 pieces, at the gear stand). Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 23 Scrap, 32 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 520 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 86

```text
/home/user/gamerquest/tools/petgamer/play "wear Ashen Ring 89; wear Raven Mace; wear Hollow Tome; wear Pale Gloves; build Icehouse next to Handcart; go Icehouse; more"
```

```text
Call 86 of 90, run 109 of 150, about 16.9 hours played
You equip Ashen Ring (level 89) instead of Biscuit's Ring.
You equip Raven Mace (level 87) instead of Gallows Hand Axe.
You equip Hollow Tome (level 86) instead of Bitter Buckler.
You equip Pale Gloves (level 85) instead of Biscuit's Gloves.
You put up a Icehouse.
That was all of it.
Icehouse | 72862 gold | Leave Esc | Waiting. It needs 2 Rime, 3 Fish to start a batch. | Each batch turns 2 Rime, 3 Fish into 2 Cold Stores, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Rime 0 of 6 · you have 500 | Put in 2 | Fill | Take back | Fish 0 of 9 · you have 0, from the town pond | Put in 3 | Fill | Take back | Comes out | Cold Stores 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Storehouse it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Rime) [3] Fill (Rime) (greyed: Take back) (greyed: Put in 3) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 87

```text
/home/user/gamerquest/tools/petgamer/play "remember RUN 3 s2 end: level 91. Sallow Fen, Galecrown Spire, Frostfang Pass all cleared on Idle, Repeat On (10 runs). Bar Mend, Guardian Spirit, Iron Strike, Catch Breath, Arcane Blast, plus free Bulwark talent. Iron Strike Guard stops the Sallow curse.; remember RUN 3 next: Vault lift needs only 45 Cold Stores (gold 72k and Rime 500 ready, do not spend). Icehouse is built, takes 3 Fish per batch from the town pond, so about 69 Fish.; remember RUN 3: Handcart loads Glassblower and likely Icehouse from supplies. Put a Storehouse facing each workshop. 16 actions max per call.; say Stopping here: one road left. 45 Cold Stores means about 69 fish, and I have never fished. A big new chore right at the gate felt steep next to the idle farming.; go Pond; look"
```

```text
Call 87 of 90, run 109 of 150, about 16.9 hours played
Written in your notebook.
Written in your notebook.
Written in your notebook.
Noted.
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Put in 2 (Rime) [3] Fill (Rime) (greyed: Take back) (greyed: Put in 3) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 88

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Pond; look; look; more"
```

```text
Call 88 of 90, run 109 of 150, about 16.9 hours played
That was all of it.
Millbrook | Biscuit | 72862 gold | Character level 91 | Build B | Menu O | Save slots
Message: You cast, and now you wait.
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?)
Bottom of the screen: Next: your Biscuit's Amulet is only item level 62. The smith makes level 87 gear for 358 gold a try, or 2,864 for a rare with a bonus you pick. Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 23 Scrap, 32 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 124 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 55 Bricks, 394 Stormglass, 15 Lenses, 500 Rime
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Biscuit, session 2 of game 3** (88 of 90 calls, 109 of 150 runs, 16.9 hours)

**Where I got to:** level 91. Warrior, Priest, Mage. Bar: Mend, Guardian Spirit, Iron Strike, Catch Breath, Arcane Blast. Cleared Sallow Fen, Galecrown Spire and Frostfang Pass. Bought Stair irons and Sledge and furs.

**What I tried at Sallow:** smith gear. My first try fell on floor 26, and the screen explained the Curse. So I swapped Magic Missile for Iron Strike, moved talents to get Bulwark, and ordered a Health ring. It cleared next go.

**Next:** Vault lift. Gold and Rime are ready; I need 45 Cold Stores, about 69 fish. Icehouse is built.

**Best**
1. Sallow going from wall to farm.
2. Handcart keeping what the next road needs.
3. 1,600 kills a run in Frostfang.

**Worst**
1. Two smith orders in a row gave two-handed axes my shield build couldn't use (4,128g).
2. Herbs and Cold Stores mean hand chores (replanting, fishing) in an otherwise automatic game.
3. Spire and Frostfang cleared 10 of 10 first visit, with no real danger.

**Designer features:** the fall reminder directly shaped my fix. Sell all left my smith gear alone.

I'd keep playing: the Deepvault is one road away, though the fishing puts me off a bit.

```text
{"success":true,"message":"Report delivered to your caller."}
```
