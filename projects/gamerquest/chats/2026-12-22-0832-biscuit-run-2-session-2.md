# Biscuit run 2, session 2

Started 2026-12-22 08:32 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only the `play` command it describes. Don't read or change any other files, and don't run anything else.

This is session 2 of your second game. You're level 35 with Warrior, Priest and Mage, about 0.9 hours in, and you've cleared up to Thornwick Grove. Last time that took you 3.2 hours. Your notes from session 1 start with "RUN 2" in your notebook. Read it first; one call was already used to open it.

What changed since you played, mostly because of what you said:
- `fight` and `idle` tell you how the run ended: cleared, fell, or home by Escape Scroll. Your note warning about that is out of date.
- Your old note about Idle stopping on the last floor with nothing left to do is out of date too. That bug's fixed.
- The smith's page says what his item level goes by, and how ordering a rare compares with taking chances.
- Keys pressed straight after a fight work the first time now.

You said the Druid, the ridge and a pet still tempt you, so go and have a look at whichever you like. Then carry on down: the Underways and Cinderdeep are next, and Cinderdeep is where you fell six times last time. We'd love to know if you do anything differently there. You have up to 90 calls and 150 dungeon runs.

Tell us with `say` when knowing something from last time saved you trouble, when your old advice turned out wrong, and when something's still confusing even though you've seen it before. Be honest about what's fun the second time and what isn't.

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
/home/user/gamerquest/tools/petgamer/play "notes; look; items"
```

```text
Call 2 of 90, run 0 of 150, about 0.9 hours played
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
ON YOU: [ring] Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. | [weapon] Bright Hand Axe (rare, level 26, weapon): 4–12 damage, +1 weapon damage, +4 mana, +2 spell power | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Leather Cap of Vigor (magic, level 18, helmet): +11 Health | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [offhand] Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Grim Boots (rare, level 28, boots): +2% dodge, +9 Health, +4 mana | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -9 Health, +4 mana} | Hand Axe of the Fox (magic, level 39, weapon): 6–15 damage, +3% dodge {if equipped: +1.5 damage, -4 mana, -2 spell power} | Bramblegrip (unique, level 37, gloves): +2% crit chance, 8% chance a weapon hit Roots the enemy for 2 turns, Your hits do 15% more damage to Rooted enemies, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage} | Bitter Staff (rare, level 37, weapon): 3–5 damage, two-handed, +20% spell damage, +6 spell power, +2 mana each time you kill something, +3% crit chance {if equipped: -5 damage, -7 Health, -4 mana, +1 spell power} | Ring of Embers (magic, level 36, ring): +2 spell power {if equipped: +2 spell power} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Quiet Bow (rare, level 36, weapon): 5–11 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 spell power, +11 Health {if equipped: -1 damage, +4 Health, -4 mana, -3 spell power} | Chain Shirt of Embers (magic, level 36, chest): +4 armor, +2 spell power {if equipped: -11 Health, -4 mana, +2 spell power} | Maul of Vigor (magic, level 35, weapon): 12–16 damage, two-handed, +11 Health {if equipped: +5 damage, +4 Health, -4 mana, -5 spell power} | Gloves of the Fox (magic, level 34, gloves): +2% crit chance, +3% dodge {if equipped: -1 damage} | Tome of the Mind (magic, level 31, offhand): +10% spell damage, +2 spell power, +4 mana {if equipped: -7 Health, +4 mana, -1 spell power} | Gilded Ring (magic, level 30, ring): +16% gold found | Lucky Tome (rare, level 29, offhand): +10% spell damage, +4 spell power, +2 armor {if equipped: -7 Health, +2 armor, +1 spell power, +7 % of a monster hit turned away} | Jerkin of the Fox (magic, level 28, chest): +8 Health, +3% dodge {if equipped: -3 Health, -4 armor, -4 mana, -21 % of a monster hit turned away} | Boots (normal, level 28, boots): +2% dodge {if equipped: -9 Health, -4 mana} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -7 Health} (and 9 more, lower level)
Millbrook | Biscuit | 1460 gold | Character level 35 | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 1 Timber, 70 Ore, 19 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/play "say Reading my old RUN 2 note: the warning that fight and idle never say how it ended is apparently fixed now, good.; go Job board"
```

```text
Call 3 of 90, run 0 of 150, about 0.9 hours played
Noted.
Job board | 1460 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 8 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Goblin Warren!* [3] Briarwood! [4] Greyvein Mine! [5] Thornwick Grove! [6] Underways! [7] Take it (Rat Problem) [8] Take it (Back to the Warren)
```

### 4

```text
/home/user/gamerquest/tools/petgamer/play "press Take it; press Take it; press Underways!; press Take it; press Take it; press Take it; press Thornwick Grove!; press Take it; press Take it; say Old trick still works: empty the job board first, the XP is better than grinding runs."
```

```text
Call 4 of 90, run 0 of 150, about 0.9 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Noted.
Job board | 1460 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil | Dungeon jobs | Goblin Warren | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Light Fingers | Half the market's been robbed this month, and the other half is accusing each other. Find the real culprits. Kill 11 Cutpurses in the Underways. 0 / 11 | Reward: 1100 XP, 120 gold | Taken | BIG JOB | Clear the Underways once and there'll be work clearing it again. | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Goblin Warren [3] Briarwood! [4] Greyvein Mine! [5] Thornwick Grove! [6] Underways*
```

### 5

```text
/home/user/gamerquest/tools/petgamer/play "press Thornwick Grove!; press Take it; press Take it; look"
```

```text
Call 5 of 90, run 0 of 150, about 0.9 hours played
Job board | 1460 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil | Dungeon jobs | Goblin Warren | Briarwood! | Greyvein Mine! | Thornwick Grove | Underways | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Antlers Down | Something with antlers flattened the trapper's fence, then came back to flatten the new one. Kill 7 Antlered Stags in Thornwick Grove. 0 / 7 | Reward: 190 XP, 85 gold | Taken | BIG JOB | Weed the Grove | The rot at the grove's heart grows back if you let it. Go cut it out again. Clear Thornwick Grove. | Reward: 370 XP, 155 gold | Taken | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Goblin Warren [3] Briarwood! [4] Greyvein Mine! [5] Thornwick Grove* [6] Underways
```

### 6

```text
/home/user/gamerquest/tools/petgamer/play "press Briarwood!; press Take it; press Take it; press Greyvein Mine!; press Take it; press Take it; key Escape; go Trader"
```

```text
Call 6 of 90, run 0 of 150, about 0.9 hours played
The Trader | 1460 gold | Leave Esc | Sabine, and everything that fits on one cart. | On the cart | Crates | 3,500 gold · here for 4 trips home | "Somebody very important wants this back, so I'd buy it today." | Cobbler's Last Hope unique · item level 37 | +5% dodge | +6 Health | Somebody walked out of the Warren in these. Nobody else did. | vs. equipped: -3 Health -4 mana +3% dodge | Buy · 3,500g | Hold it for me | Equipped in your boots slot | Grim Boots rare · item level 28 | +2% dodge | +9 Health | +4 mana | Holding it is free, and she'll keep it until you decide.
BUTTONS: [1] Leave Esc [2] On the cart* [3] Crates (greyed: Buy · 3,500g) [4] Hold it for me
```

### 7

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Training hall"
```

```text
Call 7 of 90, run 0 of 150, about 0.9 hours played
Training hall | Character level 35 | 1460 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 35 | Slot 1 | Warrior 34 | ✕ | Slot 2 | Priest 30 | ✕ | Slot 3 | Mage 27 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 35 | always | Warrior 34 | slot 1 | Mage 27 | slot 3 | Priest 30 | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 34 | 443 of 580 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +2 Health · next point at level 37 | Armor · first point at level 37 | +1 weapon damage · next point at level 49 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 160% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 11–24 (160% of your weapon's 7–15) | War Cry ON YOUR BAR 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 6 turns. | Charge 5 mana · 5 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 35 [3] Slot 1 Warrior 34 [4] ✕ [5] Slot 2 Priest 30 [6] ✕ [7] Slot 3 Mage 27 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 35 always [13] Warrior 34 slot 1* [14] Mage 27 slot 3 [15] Priest 30 slot 2 [16] Take Warrior out
```

### 8

```text
/home/user/gamerquest/tools/petgamer/play "press Talents and builds; more"
```

```text
Call 8 of 90, run 0 of 150, about 0.9 hours played
... turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 11–23 (150% of your weapon's 7–15) | STILL TO COME | Cleave at level 40 | Bloodlust from a quest
Training hall | Character level 35 | 1460 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 35 | Slot 1 | Warrior 34 | ✕ | Slot 2 | Priest 30 | ✕ | Slot 3 | Mage 27 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 10 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Warrior tree · 9 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 1 / 3 | War Cry's weakening lasts 1 turn longer per rank. (1 turn longer total) | + | − | Battle Rhythm | 2 / 3 | +1 mana each time an attack hits you, per rank. Any class can spend it. (+2 mana a hit total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | Tier 4 | Warrior level 35 | Weapon Mast ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 35 [3] Slot 1 Warrior 34 [4] ✕ [5] Slot 2 Priest 30 [6] ✕ [7] Slot 3 Mage 27 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior* [15] Priest [16] Mage [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin) [20] − (Rallying Cry) [21] − (Battle Rhythm)
```

### 9

```text
/home/user/gamerquest/tools/petgamer/play "more; press Ability bar; more"
```

```text
Call 9 of 90, run 0 of 150, about 0.9 hours played
...er | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above, and Warrior level 50 | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
Training hall | Character level 35 | 1460 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 35 | Slot 1 | Warrior 34 | ✕ | Slot 2 | Priest 30 | ✕ | Slot 3 | Mage 27 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Magic Missile | 3 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | 5 War Cry 4 mp | + Charge 5 mp | Priest | 1 Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Consecrate 8 mp | Mage | 2 Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 35 [3] Slot 1 Warrior 34 [4] ✕ [5] Slot 2 Priest 30 [6] ✕ [7] Slot 3 Mage 27 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] 5 War Cry 4 mp [23] + Charge 5 mp [24] 1 Mend 5 mp [25] + Blessing 5 mp [26] + Guardian Spirit 7 mp [27] + Consecrate 8 mp [28] 2 Magic Missile 3 mp [29] + Arcane Blast 7 mp [30] + Blink 4 mp
```

### 10

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Dungeons"
```

```text
Call 10 of 90, run 0 of 150, about 0.9 hours played
Dungeons | 1460 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren2 JOBS HERE | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 2× · drops Scrap | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood2 JOBS HERE | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 3× · drops Timber (you have 1) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine3 JOBS HERE | Set out | Levels 16-26, well under you, kills pay 44% XP · 5 floors · cleared 7× · drops Ore (you have 70) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove2 JOBS HERE | Set out | Levels 26-37, your level · 12 floors · cleared 2× · drops Heartwood (you have 19) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The UnderwaysNEXT2 JOBS HERE | Set out | Levels 34-44, your level · 15 floors · not cleared yet · drops Contraband | Smug ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren2 JOBS HERE) [3] Set out (The Briarwood2 JOBS HERE) [4] Set out (Greyvein Mine3 JOBS HERE) [5] Set out (Thornwick Grove2 JOBS HERE) [6] Set out (The UnderwaysNEXT2 JOBS HERE)
```

### 11

```text
/home/user/gamerquest/tools/petgamer/play "press 6; idle"
```

```text
Call 11 of 90, run 1 of 150, about 1.0 hours played
You fell, so the run is over: 192 kills in all.
You fell | Cindernose the Crossbowman got you | On floor 12 of 15 | Lost all items and gold found this run | Kept 1283 experience gained this run | Light Fingers done. Hand it in at the job board. | Back to town
BUTTONS: [1] Back to town
```

### 12

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Underways; look"
```

```text
Call 12 of 90, run 1 of 150, about 1.0 hours played
Job board | 1460 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Light Fingers | Reward: 1100 XP, 120 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil | Dungeon jobs | Goblin Warren | Briarwood | Greyvein Mine | Thornwick Grove | Underways! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Light Fingers | Half the market's been robbed this month, and the other half is accusing each other. Find the real culprits. Kill 10 Cutpurses in the Underways. | Reward: 1100 XP, 120 gold | Take it | BIG JOB | Clear the Underways once and there'll be work clearing it again. | FOUND INSIDE | The Sealed Letter | Find the Sealed Letter on floor 8 and bring it back to town. | Reward: 830 XP, 95 gold
BUTTONS: [1] Leave Esc [2] Hand in (✓ Light Fingers) [3] Goblin Warren [4] Briarwood [5] Greyvein Mine [6] Thornwick Grove [7] Underways!* [8] Take it (Light Fingers)
```

### 13

```text
/home/user/gamerquest/tools/petgamer/play "press Hand in; press Take it; key Escape; say Falling on floor 12 of the Underways told me who got me (Cindernose the Crossbowman), what I lost and what I kept. Much better than last time's mystery.; items"
```

```text
Call 13 of 90, run 1 of 150, about 1.0 hours played
Noted.
ON YOU: [ring] Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. | [weapon] Bright Hand Axe (rare, level 26, weapon): 4–12 damage, +1 weapon damage, +4 mana, +2 spell power | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Leather Cap of Vigor (magic, level 18, helmet): +11 Health | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [offhand] Old Tome (rare, level 18, offhand): +10% spell damage, +3 spell power, +7 Health, +3% dodge | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Grim Boots (rare, level 28, boots): +2% dodge, +9 Health, +4 mana | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -9 Health, +4 mana} | Hand Axe of the Fox (magic, level 39, weapon): 6–15 damage, +3% dodge {if equipped: +1.5 damage, -4 mana, -2 spell power} | Bramblegrip (unique, level 37, gloves): +2% crit chance, 8% chance a weapon hit Roots the enemy for 2 turns, Your hits do 15% more damage to Rooted enemies, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage} | Bitter Staff (rare, level 37, weapon): 3–5 damage, two-handed, +20% spell damage, +6 spell power, +2 mana each time you kill something, +3% crit chance {if equipped: -5 damage, -7 Health, -4 mana, +1 spell power} | Ring of Embers (magic, level 36, ring): +2 spell power {if equipped: +2 spell power} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Quiet Bow (rare, level 36, weapon): 5–11 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 spell power, +11 Health {if equipped: -1 damage, +4 Health, -4 mana, -3 spell power} | Chain Shirt of Embers (magic, level 36, chest): +4 armor, +2 spell power {if equipped: -11 Health, -4 mana, +2 spell power} | Maul of Vigor (magic, level 35, weapon): 12–16 damage, two-handed, +11 Health {if equipped: +5 damage, +4 Health, -4 mana, -5 spell power} | Gloves of the Fox (magic, level 34, gloves): +2% crit chance, +3% dodge {if equipped: -1 damage} | Tome of the Mind (magic, level 31, offhand): +10% spell damage, +2 spell power, +4 mana {if equipped: -7 Health, +4 mana, -1 spell power} | Gilded Ring (magic, level 30, ring): +16% gold found | Lucky Tome (rare, level 29, offhand): +10% spell damage, +4 spell power, +2 armor {if equipped: -7 Health, +2 armor, +1 spell power, +7 % of a monster hit turned away} | Jerkin of the Fox (magic, level 28, chest): +8 Health, +3% dodge {if equipped: -3 Health, -4 armor, -4 mana, -21 % of a monster hit turned away} | Boots (normal, level 28, boots): +2% dodge {if equipped: -9 Health, -4 mana} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -7 Health} (and 9 more, lower level)
Millbrook | Biscuit | 1580 gold | Character level 37 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 1 Timber, 70 Ore, 19 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 14

```text
/home/user/gamerquest/tools/petgamer/play "wear Maul of Vigor; go Forge"
```

```text
Call 14 of 90, run 1 of 150, about 1.0 hours played
You equip Maul of Vigor instead of Bright Hand Axe. It needs both hands, so Old Tome has come off.
Millbrook | Biscuit | 1580 gold | Character level 37 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Forge says: "The smith's forge is lit again. The smith takes orders at the market, and the Hooded Pyromancer likes the heat. (Your hits do 10% more damage to Burning enemies.)"
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: your Leather Cap of Vigor is only item level 18. The smith makes level 37 gear for 158 gold a try, or 1,264 for a rare with a bonus you pick. Then clear The Underways (level 34+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 1 Timber, 70 Ore, 19 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 15

```text
/home/user/gamerquest/tools/petgamer/play "go Market"
```

```text
Call 15 of 90, run 1 of 150, about 1.0 hours played
Millbrook | Biscuit | 1580 gold | Character level 37 | 1 talent point to spend at the Training hall | Menu O | Save slots
Message: The market. Walk into a shelf to buy one.
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge, Display stand, Peg, The smith, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 1 Timber, 70 Ore, 19 Heartwood
BUTTONS: [1] Menu O
```

### 16

```text
/home/user/gamerquest/tools/petgamer/play "go The smith"
```

```text
Call 16 of 90, run 1 of 150, about 1.0 hours played
Market | 1580 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 37, going by the deepest dungeon you've cleared | Take a chance · 158g | Order one made · 1,264g | Press a slot to pay, and he brings out something for it, sight unseen. It's always magic or better. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Equipped. Whatever it replaced is in your cottage. | What you have equipped | Weapon Maul of Vigor item level 35 | Offhand nothing | Helmet Leather Cap of Vigor item level 18 | Chest Quiet Chain Shirt item level 37 | Gloves Gloves of the Long Grudge item level 26 | Boots Grim Boots item level 28 | Left ring Ring of Spite item level 25 | Right ring Ring of the Scholar item level 20 | Amulet Amulet of Vigor item level 28
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 158g* [5] Order one made · 1,264g [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet
```

### 17

```text
/home/user/gamerquest/tools/petgamer/play "say The smith page now says item level goes by my deepest cleared dungeon. That answers it at a glance, and my old rule of skip the gamble and order the Health rare still looks right.; press Order one made; press Helmet"
```

```text
Call 17 of 90, run 1 of 150, about 1.0 hours played
Noted.
Market | 1580 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 37, going by the deepest dungeon you've cleared | Take a chance · 158g | Order one made · 1,264g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +11 Health | +4 mana | +3% crit chance | +3% dodge | +3 armor | +2 spell power | +6% XP earned | +17% chance of magic or better gear | Order it · 1,264g | Equipped. Whatever it replaced is in your cottage. | What you have equipped | Weapon Maul of Vigor item level 35 | Offhand nothing | Helmet Leather Cap of Vigor item level 18 | Chest Quiet Chain Shirt item level 37 | Gloves Gloves of the Long Grudge item level 26 | Boots Grim Boots item level 28 | Left ring Ring of Spite item level 25 | Right ring Ring of the Scholar item level 20 | Amulet Amulet of Vigor item level 28
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 158g [5] Order one made · 1,264g* [6] Weapon [7] Offhand [8] Helmet* [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] +11 Health [15] +4 mana [16] +3% crit chance [17] +3% dodge [18] +3 armor [19] +2 spell power [20] +6% XP earned [21] +17% chance of magic or better gear (greyed: Order it · 1,264g)
```

### 18

```text
/home/user/gamerquest/tools/petgamer/play "press +11 Health; press Order it · 1,264g; items"
```

```text
Call 18 of 90, run 1 of 150, about 1.0 hours played
ON YOU: [ring] Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. | [weapon] Maul of Vigor (magic, level 35, weapon): 12–16 damage, two-handed, +11 Health | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Leather Cap of Vigor (magic, level 18, helmet): +11 Health | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Grim Boots (rare, level 28, boots): +2% dodge, +9 Health, +4 mana | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -9 Health, +4 mana} | Hand Axe of the Fox (magic, level 39, weapon): 6–15 damage, +3% dodge {if equipped: -3.5 damage, -11 Health} | Bramblegrip (unique, level 37, gloves): +2% crit chance, 8% chance a weapon hit Roots the enemy for 2 turns, Your hits do 15% more damage to Rooted enemies, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage} | Bitter Staff (rare, level 37, weapon): 3–5 damage, two-handed, +20% spell damage, +6 spell power, +2 mana each time you kill something, +3% crit chance {if equipped: -10 damage, -11 Health, +6 spell power} | Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned {if equipped: +6 Health} | Ring of Embers (magic, level 36, ring): +2 spell power {if equipped: +2 spell power} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Quiet Bow (rare, level 36, weapon): 5–11 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 spell power, +11 Health {if equipped: -6 damage, +2 spell power} | Chain Shirt of Embers (magic, level 36, chest): +4 armor, +2 spell power {if equipped: -11 Health, -4 mana, +2 spell power} | Gloves of the Fox (magic, level 34, gloves): +2% crit chance, +3% dodge {if equipped: -1 damage} | Staff of Embers (magic, level 33, weapon): 3–5 damage, two-handed, +20% spell damage, +5 spell power, +2 mana each time you kill something {if equipped: -10 damage, -11 Health, +5 spell power} | Tome of the Mind (magic, level 31, offhand): +10% spell damage, +2 spell power, +4 mana {if equipped: -10 damage, -11 Health, +4 mana, +2 spell power} | Gilded Ring (magic, level 30, ring): +16% gold found | Lucky Tome (rare, level 29, offhand): +10% spell damage, +4 spell power, +2 armor {if equipped: -10 damage, -11 Health, +2 armor, +4 spell power, +7 % of a monster hit turned away} | Jerkin of the Fox (magic, level 28, chest): +8 Health, +3% dodge {if equipped: -3 Health, -4 armor, -4 mana, -21 % of a monster hit turned away} | Boots (normal, level 28, boots): +2% dodge {if equipped: -9 Health, -4 mana} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -7 Health} (and 10 more, lower level)
Market | 316 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 37, going by the deepest dungeon you've cleared | Take a chance · 158g | Order one made · 1,264g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +11 Health | +4 mana | +3% crit chance | +3% dodge | +3 armor | +2 spell power | +6% XP earned | +17% chance of magic or better gear | Order it · 1,264g | He brings out | Old Leather Cap rare · item level 37 | +17 Health | +17% chance of magic or better gear | +6% XP earned | vs. equipped: +6 Health +6% XP +17% magic find | Equip | Sell · 27g | Equipped in your helmet slot | Leather Cap of Vigor magic · item level 18 | +11 Health | What you have equipped | Weapon Maul of Vigor item level 35 | Offhand nothing | Helmet Leather Cap of Vigor item level 18 | Chest Quiet Chain Shirt item level 37 | Gloves Gloves of the Long Grudge item level 26 | Boots Grim Boots item level 28 | Left ring Ring of Spite item level 25 | Right ring Ring of the Scholar item level 20 | Amulet Amulet of Vigor item level 28 | He ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 158g [5] Order one made · 1,264g* [6] Weapon [7] Offhand [8] Helmet* [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] +11 Health* [15] +4 mana [16] +3% crit chance [17] +3% dodge [18] +3 armor [19] +2 spell power [20] +6% XP earned [21] +17% chance of magic or better gear (greyed: Order it · 1,264g) [22] Equip [23] Sell · 27g
```

### 19

```text
/home/user/gamerquest/tools/petgamer/play "press Equip; key Escape; key Escape; go Training hall; press Talents and builds; more"
```

```text
Call 19 of 90, run 1 of 150, about 1.0 hours played
... hands you Old Leather Cap. It's in your cottage.
Training hall | Character level 37 | 1 talent point to spend | 316 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 37 | Slot 1 | Warrior 36 | ✕ | Slot 2 | Priest 32 | ✕ | Slot 3 | Mage 29 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 11 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Warrior tree · 9 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 1 / 3 | War Cry's weakening lasts 1 turn longer per rank. (1 turn longer total) | + | − | Battle Rhythm | 2 / 3 | +1 mana each time an attack hits you, per rank. Any class can spend it. (+2 mana a hit total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 37 [3] Slot 1 Warrior 36 [4] ✕ [5] Slot 2 Priest 32 [6] ✕ [7] Slot 3 Mage 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Mage POINTS [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin) [20] + (Rallying Cry) [21] − (Rallying Cry) [22] + (Battle Rhythm) [23] − (Battle Rhythm) [24] + (Wide Cleave) [25] + (Iron Skin) [26] + (Weapon Master) [27] + (Intimidate)
```

### 20

```text
/home/user/gamerquest/tools/petgamer/play "more"
```

```text
Call 20 of 90, run 1 of 150, about 1.0 hours played
...tier 3 opens. | Tier 4 | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Yours | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above, and Warrior level 50 | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 37 [3] Slot 1 Warrior 36 [4] ✕ [5] Slot 2 Priest 32 [6] ✕ [7] Slot 3 Mage 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Mage POINTS [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin) [20] + (Rallying Cry) [21] − (Rallying Cry) [22] + (Battle Rhythm) [23] − (Battle Rhythm) [24] + (Wide Cleave) [25] + (Iron Skin) [26] + (Weapon Master) [27] + (Intimidate)
```

### 21

```text
/home/user/gamerquest/tools/petgamer/play "press 21; say Old advice still holds: once Warrior hit level 35, Blood Price switched itself on for free. I took a point back out to drop to 8 so my abilities never eat Health.; press Priest POINTS; more"
```

```text
Call 21 of 90, run 1 of 150, about 1.0 hours played
Noted.
...tier 3 opens. | Tier 4 | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Yours | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above, and Warrior level 50 | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 37 | 2 talent points to spend | 316 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 37 | Slot 1 | Warrior 36 | ✕ | Slot 2 | Priest 32 | ✕ | Slot 3 | Mage 29 | ✕ | Classes | Ability bar | Talents and builds 2 | Talents · 2 of 11 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Priest tree · 1 point Reset | Tier 1 | Greater Mend | 1 / 3 | Mend heals 2 more per rank. (+2 healing total) | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 2 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 5 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Each time you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing cost 1 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 37 [3] Slot 1 Warrior 36 [4] ✕ [5] Slot 2 Priest 32 [6] ✕ [7] Slot 3 Mage 29 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS* [16] Mage POINTS [17] Reset [18] + (Greater Mend) [19] − (Greater Mend) [20] + (Devotion)
```

### 22

```text
/home/user/gamerquest/tools/petgamer/play "press 18; press 18; key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Underways; idle"
```

```text
Call 22 of 90, run 2 of 150, about 1.1 hours played
You fell, so the run is over: 196 kills in all.
You fell | A Cutpurse got you | On floor 15 of 15 | Lost all items and gold found this run | Kept 1392 experience gained this run | Light Fingers done. Hand it in at the job board. | Back to town
BUTTONS: [1] Back to town
```

### 23

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Underways!; press Hand in; press Take it; key Escape; key o; look"
```

```text
Call 23 of 90, run 2 of 150, about 1.1 hours played
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | Auto never drinks one. | Escape Scroll | Never | Under 15% | Under 25% | Auto never reads one. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Signal bell (Repeat).
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On* [6] Careful [7] Idle [8] Off [9] Never [10] Under 25% [11] Under 40%* [12] Under 60% [13] Never* [14] Under 10% [15] Under 25% [16] Under 50% [17] Never* [18] Under 15% [19] Under 25% [20] Off [21] On* [22] Choose abilities
```

### 24

```text
/home/user/gamerquest/tools/petgamer/play "press 16; press 18; key o; enter Thornwick Grove; idle"
```

```text
Call 24 of 90, run 3 of 150, about 1.1 hours played
Dungeon cleared! The run is over: 158 kills in all.
Dungeon cleared | Reached floor 12 · 158 kills · 437 XP earned (kept) | Banked 157 gold, 7 Heartwood and brought home 14 items (see your cottage). | Lowest Health: 80 of 111 · 7 potions used | Antlers Down done. Hand it in at the job board. | Helped the Grove Tender done. Hand it in at the job board. | Weed the Grove done. Hand it in at the job board. | Iron Greataxe | Maul of the Mind | Short Sword of Precision | Hollow Buckler | Hand Axe of the Fox | Lucky Chain Shirt | Leather Cap of Precision | Staff of the Mind | Buckler | Buckler | Old Amulet | Gloves | Sturdy Buckler | Tome of Embers | Back to town
BUTTONS: [1] Back to town
```

### 25

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Thornwick Grove!; press Hand in; press Hand in; press Hand in; press Take it; press Take it; key Escape; items"
```

```text
Call 25 of 90, run 3 of 150, about 1.1 hours played
ON YOU: [ring] Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. | [weapon] Maul of Vigor (magic, level 35, weapon): 12–16 damage, two-handed, +11 Health | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Grim Boots (rare, level 28, boots): +2% dodge, +9 Health, +4 mana | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -9 Health, +4 mana} | Hand Axe of the Fox (magic, level 39, weapon): 6–15 damage, +3% dodge {if equipped: -3.5 damage, -11 Health} | Sturdy Buckler (magic, level 39, offhand): +6 armor {if equipped: -10 damage, -11 Health, +6 armor, +16 % of a monster hit turned away} | Tome of Embers (magic, level 39, offhand): +10% spell damage, +4 spell power {if equipped: -10 damage, -11 Health, +4 spell power} | Bramblegrip (unique, level 37, gloves): +2% crit chance, 8% chance a weapon hit Roots the enemy for 2 turns, Your hits do 15% more damage to Rooted enemies, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage} | Bitter Staff (rare, level 37, weapon): 3–5 damage, two-handed, +20% spell damage, +6 spell power, +2 mana each time you kill something, +3% crit chance {if equipped: -10 damage, -11 Health, +6 spell power} | Gloves (normal, level 37, gloves): +2% crit chance {if equipped: -1 damage} | Ring of Embers (magic, level 36, ring): +2 spell power {if equipped: +2 spell power} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Quiet Bow (rare, level 36, weapon): 5–11 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 spell power, +11 Health {if equipped: -6 damage, +2 spell power} | Chain Shirt of Embers (magic, level 36, chest): +4 armor, +2 spell power {if equipped: -11 Health, -4 mana, +2 spell power} | Leather Cap of Precision (magic, level 34, helmet): +5 Health, +3% crit chance {if equipped: -12 Health} | Staff of the Mind (magic, level 34, weapon): 3–5 damage, two-handed, +20% spell damage, +3 spell power, +2 mana each time you kill something, +4 mana {if equipped: -10 damage, -11 Health, +4 mana, +3 spell power} | Lucky Chain Shirt (rare, level 33, chest): +3 armor, +4 mana, +2 spell power, +3% crit chance {if equipped: -11 Health, -1 armor, +2 spell power, -4 % of a monster hit turned away} | Gilded Ring (magic, level 30, ring): +16% gold found | Boots (normal, level 28, boots): +2% dodge {if equipped: -9 Health, -4 mana} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -13 Health} (and 24 more, lower level)
Millbrook | Biscuit | 879 gold | Character level 39 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: your Ring of the Scholar is only item level 20. The smith makes level 37 gear for 158 gold a try. Then clear The Underways (level 34+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 1 Timber, 70 Ore, 26 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 26

```text
/home/user/gamerquest/tools/petgamer/play "go Training hall; press Talents and builds; press Priest; press + (Renewal); key Escape; enter Underways; idle"
```

```text
Call 26 of 90, run 4 of 150, about 1.2 hours played
Dungeon cleared! The run is over: 214 kills in all.
Dungeon cleared | Reached floor 15 · 214 kills · 2375 XP earned (kept) | Banked 384 gold, 22 Contraband and brought home 15 items (see your cottage). | Lowest Health: 39 of 111 · 6 potions used | Light Fingers done. Hand it in at the job board. | Brought home the Sealed Letter done. Hand it in at the job board. | The Scholar's Test done. Hand it in at the job board. | Hollow Bow | Ring of Vigor | Greataxe of Embers | Chain Shirt of the Mind | Ring of Fortune | Greataxe of Vigor | Boots of Fortune | Chain Shirt of the Fox | Storm Hand Axe | Jerkin | Short Sword of the Fox | Mace of Embers | Bright Short Sword | Buckler of the Fox | The Fence's Gloves | Back to town
BUTTONS: [1] Back to town
```

### 27

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Underways!; press Hand in; press Hand in; press Hand in; press Take it; press Take it; press Cinderdeep; look; key Escape; say Underways down on the third go, and the clear screen listing lowest Health and potions used is great for judging how close it was.; items"
```

```text
Call 27 of 90, run 4 of 150, about 1.2 hours played
Noted.
ON YOU: [ring] Ring of Spite (unique, level 25, ring): Anything that hits you up close takes 2 damage, Your hits do 15% more damage while you're under half Health, It's always a little too tight, and it takes that out on everyone. | [weapon] Maul of Vigor (magic, level 35, weapon): 12–16 damage, two-handed, +11 Health | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Grim Boots (rare, level 28, boots): +2% dodge, +9 Health, +4 mana | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned
IN YOUR STASH, highest level first: Bright Short Sword (rare, level 46, weapon): 9–13 damage, +3 spell power, +3% dodge, +13 Health {if equipped: -3 damage, +2 Health, +3 spell power} | Buckler of the Fox (magic, level 46, offhand): +3 armor, +3% dodge {if equipped: -10 damage, -11 Health, +3 armor, +9 % of a monster hit turned away} | The Fence's Gloves (unique, level 46, gloves): +4% crit chance, +10% gold found, They're fingerless for counting, and a little sticky for everything else. {if equipped: -1 damage} | Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana {if equipped: -2.5 damage, +1 Health, +5 mana} | Short Sword of the Fox (magic, level 44, weapon): 8–12 damage, +3% dodge {if equipped: -4 damage, -11 Health} | Mace of Embers (magic, level 44, weapon): 10–12 damage, +3 spell power {if equipped: -3 damage, -11 Health, +3 spell power} | Jerkin (normal, level 43, chest): +10 Health {if equipped: -1 Health, -4 armor, -4 mana, -19 % of a monster hit turned away} | Chain Shirt of the Fox (magic, level 42, chest): +4 armor, +3% dodge {if equipped: -11 Health, -4 mana} | Boots of Fortune (magic, level 41, boots): +2% dodge, +18% chance of magic or better gear {if equipped: -9 Health, -4 mana} | Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -9 Health, +4 mana} | Sturdy Buckler (magic, level 39, offhand): +6 armor {if equipped: -10 damage, -11 Health, +6 armor, +16 % of a monster hit turned away} | Ring of Fortune (magic, level 39, ring): +18% chance of magic or better gear | Bramblegrip (unique, level 37, gloves): +2% crit chance, 8% chance a weapon hit Roots the enemy for 2 turns, Your hits do 15% more damage to Rooted enemies, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage} | Ring of Vigor (magic, level 37, ring): +11 Health {if equipped: +11 Health} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Leather Cap of Precision (magic, level 34, helmet): +5 Health, +3% crit chance {if equipped: -12 Health} | Boots (normal, level 28, boots): +2% dodge {if equipped: -9 Health, -4 mana} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -13 Health} (and 38 more, lower level)
BANNER: New: The empty plinth - The council thinks you've earned the plinth in the square. You'd be paying for the statue, of course.
Millbrook | Biscuit | 1478 gold | Character level 41 | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then clear Cinderdeep (level 42+). Save some gold too: the Siege ladders after it cost 16,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 1 Timber, 70 Ore, 26 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 28

```text
/home/user/gamerquest/tools/petgamer/play "wear Storm Hand Axe; wear Sturdy Buckler; wear Ring of Vigor; items"
```

```text
Call 28 of 90, run 4 of 150, about 1.2 hours played
You equip Storm Hand Axe instead of Maul of Vigor.
You equip Sturdy Buckler.
You equip Ring of Vigor instead of Ring of Spite.
ON YOU: [ring] Ring of Vigor (magic, level 37, ring): +11 Health | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Grim Boots (rare, level 28, boots): +2% dodge, +9 Health, +4 mana | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned | [offhand] Sturdy Buckler (magic, level 39, offhand): +6 armor
IN YOUR STASH, highest level first: Bright Short Sword (rare, level 46, weapon): 9–13 damage, +3 spell power, +3% dodge, +13 Health {if equipped: -0.5 damage, +1 Health, -5 mana, +3 spell power} | Buckler of the Fox (magic, level 46, offhand): +3 armor, +3% dodge {if equipped: -3 armor, -7 % of a monster hit turned away} | The Fence's Gloves (unique, level 46, gloves): +4% crit chance, +10% gold found, They're fingerless for counting, and a little sticky for everything else. {if equipped: -1 damage} | Short Sword of the Fox (magic, level 44, weapon): 8–12 damage, +3% dodge {if equipped: -1.5 damage, -12 Health, -5 mana} | Mace of Embers (magic, level 44, weapon): 10–12 damage, +3 spell power {if equipped: -0.5 damage, -12 Health, -5 mana, +3 spell power} | Jerkin (normal, level 43, chest): +10 Health {if equipped: -1 Health, -4 armor, -4 mana, -10 % of a monster hit turned away} | Chain Shirt of the Fox (magic, level 42, chest): +4 armor, +3% dodge {if equipped: -11 Health, -4 mana} | Boots of Fortune (magic, level 41, boots): +2% dodge, +18% chance of magic or better gear {if equipped: -9 Health, -4 mana} | Greataxe of Embers (magic, level 40, weapon): 8–23 damage, two-handed, +2 spell power {if equipped: +4 damage, -12 Health, -6 armor, -5 mana, +2 spell power, -16 % of a monster hit turned away} | Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -9 Health, +4 mana} | Tome of Embers (magic, level 39, offhand): +10% spell damage, +4 spell power {if equipped: -6 armor, +4 spell power, -16 % of a monster hit turned away} | Ring of Fortune (magic, level 39, ring): +18% chance of magic or better gear {if equipped: -11 Health} | Bramblegrip (unique, level 37, gloves): +2% crit chance, 8% chance a weapon hit Roots the enemy for 2 turns, Your hits do 15% more damage to Rooted enemies, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage} | Ring of Embers (magic, level 36, ring): +2 spell power {if equipped: -11 Health, +2 spell power} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Leather Cap of Precision (magic, level 34, helmet): +5 Health, +3% crit chance {if equipped: -12 Health} | Boots (normal, level 28, boots): +2% dodge {if equipped: -9 Health, -4 mana} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -13 Health} (and 37 more, lower level)
Millbrook | Biscuit | 1478 gold | Character level 41 | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: your Ring of the Scholar is only item level 20. The smith makes level 44 gear for 186 gold a try. Then clear Cinderdeep (level 42+). Save some gold too: the Siege ladders after it cost 16,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 1 Timber, 70 Ore, 26 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 29

```text
/home/user/gamerquest/tools/petgamer/play "go The Old Ridge; look; more"
```

```text
Call 29 of 90, run 4 of 150, about 1.2 hours played
That was all of it.
The Old Ridge | 1478 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (0) | Ridge horn | Pick a map and a level, put your towers on its pads, and send the goblins up. Losing costs nothing: try another layout. Each dungeon you clear opens ten levels on a map, each a different kind of raid, and every tenth level ends with a boss that pays a good deal more. Each map costs supplies and gold to open, and a new map also needs every level of the one before it held. They pay the supplies you already get from the ridge; hold all ten and the last one pays the new supply too. Holding a level (★) and holding it with nothing through (★★) each pay a bonus the first time. | Sheep Lane room for 6 towers · The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | Open the map: 25 Ore, 20 Timber, 800 gold | The Stile: opens once all of Sheep Lane is held, then costs 40 Contraband, 20 Ore, 3,000 gold · room for 10 towers | Badger Hollow: opens after The Ashen Bastion and once all of The Stile is held, then costs 40 Steel, 30 Cinderstone, 8,000 gold · room for 15 towers | The Gap: opens after Galecrown Spire and once all of Badger Hollow is held, then costs 40 Stormglass, 30 Peat, 15,000 gold · room for 20 towers
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (0) [4] Ridge horn (greyed: Open the map: 25 Ore, 20 Timbe)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Workshop; more"
```

```text
Call 30 of 90, run 4 of 150, about 1.2 hours played
That was all of it.
Workshop | 1478 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring 1 | Around town 2 | Your cottage | Built 6 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Old oak | Brings the Grove Warden, who teaches the Druid. The quest is in Thornwick Grove. | Bring the old oak back to life. The Grove Warden comes to town to see it. Talk to her there about a job in Thornwick Grove, and a new class. | While it stands: +2% dodge. | 40 Ore, 25 Timber (you have 70 Ore, 1 Timber) | 24 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Card den | Brings Wren, who teaches the Rogue. The quest is in The Underways. | A back room where nobody asks questions. Wren turns up, with a job in the Underways. | While it stands: +10% gold found. | 50 Heartwood, 10 Planks (you have 26 Heartwood, 0 Planks) | Planks come from the Sawmill. | 24 Heartwood to go: about 3 more clears of Thornwick Grove, going by your last few. | Build it | Guild Hall | Brings the town classes. You ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1* [3] Adventuring 1 [4] Around town 2 [5] Your cottage [6] Built 6 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Chapel) (greyed: Build it)
```

### 31

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; say Nice touch on the workshop: it says how many more clears of which dungeon I need for the Old oak. Last time I guessed.; enter Briarwood; idle; press Back to town; enter Briarwood; idle; press Back to town; go Workshop"
```

```text
Call 31 of 90, run 6 of 150, about 1.2 hours played
Noted.
Dungeon cleared! The run is over: 62 kills in all.
Dungeon cleared! The run is over: 55 kills in all.
Workshop | 1664 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring 1 | Around town 3 | Your cottage | Built 6 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Old oak | Brings the Grove Warden, who teaches the Druid. The quest is in Thornwick Grove. | Bring the old oak back to life. The Grove Warden comes to town to see it. Talk to her there about a job in Thornwick Grove, and a new class. | While it stands: +2% dodge. | 40 Ore, 25 Timber (you have 70 Ore, 20 Timber) | Build it | Card den | Brings Wren, who teaches the Rogue. The quest is in The Underways. | A back room where nobody asks questions. Wren turns up, with a job in the Underways. | While it stands: +10% gold found. | 50 Heartwood, 10 Planks (you have 26 Heartwood, 0 Planks) | Planks come from the Sawmill. | 24 Heartwood to go: about 3 more clears of Thornwick Grove, going by your last few. | Build it | Guild Hall | Brings the town classes. You pay their teachers instead of doing a quest. | Teachers who never go undergroun ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1* [3] Adventuring 1 [4] Around town 3 [5] Your cottage [6] Built 6 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Chapel) (greyed: Build it)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; enter Briarwood; idle; press Back to town; go Workshop; press Build it; press Around town; more"
```

```text
Call 32 of 90, run 7 of 150, about 1.2 hours played
Dungeon cleared! The run is over: 60 kills in all.
...d set up here, for classes you won't find in any dungeon. | While it stands: +5% chance of magic or better gear. | 75 Heartwood, 50 Ore, 25 Scrap, 15 Planks (you have 26 Heartwood, 70 Ore, 0 Scrap, 0 Planks) | Scrap comes from The Goblin Warren. Planks come from the Sawmill. | 49 Heartwood to go: about 6 more clears of Thornwick Grove, going by your last few. 25 Scrap to go: about 5 more clears of the Goblin Warren, going by your last few. | Build it | Chapterhouse | Brings Brother Aldric, who teaches the Paladin. The quest is in The Ashen Bastion. | A hall for an old order. Brother Aldric comes looking for someone to carry its banner into the Ashen Bastion. | While it stands: +2 armor. | 65 Cinderstone, 10 Tools (you have 0 Cinderstone, 0 Tools) | Cinderstone comes from Cinderdeep. Tools come from the Toolworks. | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capstone. | Library | A library for the Wandering Scholar, so his notebooks stop going missing. | While it stands: +5 mana. | 40 Timber (you have 20 Timber) | 20 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to drill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 0 Scrap, 20 Timber) | Scrap comes from The Goblin Warren. | 30 Scrap to go: about 6 more clears of the Goblin Warren, going by your last few. | Build it | Chapel | A small chapel for the Pilgrim. | While it stands: Healing is 5% stronger. | 40 Ore (you have 70 Ore) | Build it | Forge to level 2 | Builds the Forge up. Its bonus doubles. | Adds: Your hits do 10% more damage to Burning enemies. | 80 Cin
Workshop | 1772 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 1 | Around town 3 | Your cottage | Built 7 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 9 Timber, 1772 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 9 Timber, 0 Scrap, 1772 gold) | Scrap comes from The Goblin Warren. | 10 Scrap to go: about 2 more clears of the Goblin Warren, going by your last few. | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 26 Heartwood, 0 Planks, 1772 gold) | Planks come from the Sawmill. | Build it | Hoe and seed tray | Lets you build Crop Plots out in the fields. Plant seeds in them and they grow a little for every dungeon floor you clear. Later dungeons bring better seeds. | 4 Timber, 3 Scrap, 60 gold ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 1 [4] Around town 3* [5] Your cottage [6] Built 7 [7] Build it (Fishing rod) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [8] Build it (Captain's stamp) [9] Build it (Build ledger) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 33

```text
/home/user/gamerquest/tools/petgamer/play "press Your cottage; more"
```

```text
Call 33 of 90, run 7 of 150, about 1.2 hours played
... (you have 9 Timber, 0 Scrap, 1772 gold) | Scrap comes from The Goblin Warren. | Build it | Build a pet house | A little house by your cottage for strays. Once it's up, now and then a stray turns up in a dungeon: walk into it and it follows you home. Room for 1. | 20 Timber, 15 Scrap, 400 gold (you have 9 Timber, 0 Scrap, 1772 gold) | Scrap comes from The Goblin Warren. | 15 Scrap to go: about 3 more clears of the Goblin Warren, going by your last few. | Build it | Captain's stamp | A big wooden stamp that says DONE. It puts a Hand in all button on the job board, for when you come home to a pile of finished jobs. | 8 Ore, 500 gold (you have 30 Ore, 1772 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 30 Ore, 1772 gold) | Build it | Siege ladders | The Bastion's gate has been shut for a century. These get you over the wall. | 300 Cinderstone, 36 Tools, 90 Planks, 16000 gold (you have 0 Cinderstone, 0 Tools, 0 Planks, 1772 gold) | Cinderstone comes from Cinderdeep. Tools come from the Toolworks. Planks come from the Sawmill. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 30 Ore, 0 Cinderstone, 0 Tools, 1772 gold) | Cinderstone comes from Cinderdeep. Tools come from the Toolworks. | 30 Ore to go: about 3 more clears of Greyvein Mine, going by your last few. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 
Workshop | 1772 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 1 | Around town 3 | Your cottage | Built 7 | Switchboard | A wall of brass levers in your cottage, one for everything that works for you while you're out: Tobin's gadgets, your gear rules, Auto and Idle, and your deputy once you're mayor. Every gadget he makes after this gets a lever here. | 20 Heartwood, 20 Ore, 10 Planks, 800 gold (you have 26 Heartwood, 30 Ore, 0 Planks, 1772 gold) | Planks come from the Sawmill. | Build it | Storage chest | Adds Saved items to your cottage, for gear you mean to keep. Nothing in the chest is ever sold. | 15 Heartwood, 6 Planks, 900 gold (you have 26 Heartwood, 0 Planks, 1772 gold) | Planks come from the Sawmill. | Build it | Appraiser's lens | Filter the loot bucket and Saved items by a stat, like gold found or spell power. | 25 Contraband, 2 Tools, 300 gold (you have 22 Contraband, 0 Tools, 1772 gold) | Tools come from the Toolworks. | Build it | ↓ After the switchboard or the storage chest | Clockwork valet | A brass valet that equips the best piece from your stash in any slot you have nothing in. | Needs the switchboard first. | Order bell | A bell wired to Peg's counter. Ring it as ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 1 [4] Around town 3 [5] Your cottage* [6] Built 7 (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 34

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; look"
```

```text
Call 34 of 90, run 7 of 150, about 1.2 hours played
Millbrook | Biscuit | 1772 gold | Character level 41 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: hand in your 5 finished jobs at the job board. Then your Ring of the Scholar is only item level 20. The smith makes level 44 gear for 186 gold a try, or 1,488 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 9 Timber, 30 Ore, 26 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 35

```text
/home/user/gamerquest/tools/petgamer/play "go Old oak; look; go Job board; press Briarwood!; press Hand in; press Hand in; press Hand in; press Hand in; press Hand in"
```

```text
Call 35 of 90, run 7 of 150, about 1.2 hours played
Job board | 1928 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Tobin can make you a stamp that does these all at once (Around town tab). | Wolf Cull | Handed in | Helped the Bored Naturalist | Handed in | Clear the Road | Handed in | Brought home the Old Locket | Handed in | Helped the Woodcutter | Handed in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil, The Scholar's Test | Dungeon jobs | Goblin Warren | Briarwood! | Greyvein Mine | Thornwick Grove | Underways! | Cinderdeep! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Wolf Cull | Lately the wolves have gotten bold enough to come right up to the fences at night. Kill 12 Wolves in the Briarwood. | Reward: 110 XP, 30 gold | Take it | BIG JOB | Clear the Road | The merchants want the road open by market day. Clear the Briarwood. ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Goblin Warren [3] Briarwood!* [4] Greyvein Mine [5] Thornwick Grove [6] Underways! [7] Cinderdeep! [8] Take it (Wolf Cull) [9] Take it (Clear the Road)
```

### 36

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; look"
```

```text
Call 36 of 90, run 7 of 150, about 1.2 hours played
Millbrook | Biscuit | 1928 gold | Character level 42 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: your Ring of the Scholar is only item level 20. The smith makes level 44 gear for 186 gold a try, or 1,488 for a rare with a bonus you pick. Then clear Cinderdeep (level 42+). Save some gold too: the Siege ladders after it cost 16,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 9 Timber, 30 Ore, 26 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 37

```text
/home/user/gamerquest/tools/petgamer/play "go Old oak"
```

```text
Call 37 of 90, run 7 of 150, about 1.2 hours played
Millbrook | Biscuit | 1928 gold | Character level 42 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Old oak says: "An old oak Tobin fenced and tended. The Grove Warden sleeps under it, she says. (+2% dodge.)"
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 9 Timber, 30 Ore, 26 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 38

```text
/home/user/gamerquest/tools/petgamer/play "go Training hall; press Talents and builds; press Priest; press + (Renewal); key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; go Mana Potions; go Mana Potions; go Mana Potions; key Escape; say Trying Cinderdeep differently: first a plain Idle run to see where it breaks, instead of assuming it needs my hands.; enter Cinderdeep; idle"
```

```text
Call 38 of 90, run 8 of 150, about 1.2 hours played
Noted.
You fell, so the run is over: 151 kills in all.
You fell | An Ash Cultist got you | On floor 12 of 21 | Lost all items and gold found this run | Kept 1271 experience gained this run | Helped the Nervous Cartographer done. Hand it in at the job board. | Back to town
BUTTONS: [1] Back to town
```

### 39

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Cinderdeep!; press Hand in; press Take it; press Take it; key Escape; go Market; go The smith; press Order one made; press Boots"
```

```text
Call 39 of 90, run 8 of 150, about 1.2 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 1968 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Helped the Nervous Cartographer | Handed in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil, The Scholar's Test | Dungeon jobs | Goblin Warren | Briarwood! | Greyvein Mine | Thornwick Grove | Underways! | Cinderdeep | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Ash and Ashes | The Ash Cult's been leaving pamphlets on doorsteps. On fire. Kill 11 Ash Cultists in Cinderdeep. 0 / 11 | Reward: 1700 XP, 160 gold | Taken | BIG JOB | Clear Cinderdeep once and there'll be work clearing it again. | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Nervous Cartographer: 130 gold, 1300 XP. Adventurer reaches level 43! Warrior reaches level 41! Priest reaches level 38!
BUTTONS: [1] Leave Esc [2] Goblin Warren [3] Briarwood! [4] Greyvein Mine [5] Thornwick Grove [6] Underways! [7] Cinderdeep*
```

### 40

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Market; go The smith; press Order one made; press Boots; press +3 armor; press Order it · 1,488g; press Equip; key Escape; key Escape; items"
```

```text
Call 40 of 90, run 8 of 150, about 1.2 hours played
ON YOU: [ring] Ring of Vigor (magic, level 37, ring): +11 Health | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned | [offhand] Sturdy Buckler (magic, level 39, offhand): +6 armor
IN YOUR STASH, highest level first: Bright Short Sword (rare, level 46, weapon): 9–13 damage, +3 spell power, +3% dodge, +13 Health {if equipped: -0.5 damage, +1 Health, -5 mana, +3 spell power} | Buckler of the Fox (magic, level 46, offhand): +3 armor, +3% dodge {if equipped: -3 armor, -6 % of a monster hit turned away} | The Fence's Gloves (unique, level 46, gloves): +4% crit chance, +10% gold found, They're fingerless for counting, and a little sticky for everything else. {if equipped: -1 damage} | Short Sword of the Fox (magic, level 44, weapon): 8–12 damage, +3% dodge {if equipped: -1.5 damage, -12 Health, -5 mana} | Mace of Embers (magic, level 44, weapon): 10–12 damage, +3 spell power {if equipped: -0.5 damage, -12 Health, -5 mana, +3 spell power} | Jerkin (normal, level 43, chest): +10 Health {if equipped: -1 Health, -4 armor, -4 mana, -8 % of a monster hit turned away} | Chain Shirt of the Fox (magic, level 42, chest): +4 armor, +3% dodge {if equipped: -11 Health, -4 mana} | Boots of Fortune (magic, level 41, boots): +2% dodge, +18% chance of magic or better gear {if equipped: -12 Health, -3 armor, -6 % of a monster hit turned away} | Greataxe of Embers (magic, level 40, weapon): 8–23 damage, two-handed, +2 spell power {if equipped: +4 damage, -12 Health, -6 armor, -5 mana, +2 spell power, -13 % of a monster hit turned away} | Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -9 Health, +4 mana} | Tome of Embers (magic, level 39, offhand): +10% spell damage, +4 spell power {if equipped: -6 armor, +4 spell power, -13 % of a monster hit turned away} | Ring of Fortune (magic, level 39, ring): +18% chance of magic or better gear {if equipped: -11 Health} | Bramblegrip (unique, level 37, gloves): +2% crit chance, 8% chance a weapon hit Roots the enemy for 2 turns, Your hits do 15% more damage to Rooted enemies, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage} | Ring of Embers (magic, level 36, ring): +2 spell power {if equipped: -11 Health, +2 spell power} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Leather Cap of Precision (magic, level 34, helmet): +5 Health, +3% crit chance {if equipped: -12 Health} | Boots (normal, level 28, boots): +2% dodge {if equipped: -12 Health, -3 armor, -6 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -13 Health} (and 70 more, lower level)
Millbrook | Biscuit | 480 gold | Character level 43 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden (!), Wandering Scholar
Bottom of the screen: Next: the Grove Warden has a job for you in town, by the old oak. Then clear Cinderdeep (level 42+). Save some gold too: the Siege ladders after it cost 16,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 9 Timber, 30 Ore, 26 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 41

```text
/home/user/gamerquest/tools/petgamer/play "go Grove Warden"
```

```text
Call 41 of 90, run 8 of 150, about 1.2 hours played
Millbrook | Biscuit | 480 gold | Character level 43 | Build B | Menu O | Save slots
Grove Warden says: "Sit a moment. No? Young ones never do.

There's a grove north of the Briarwood that's gone bad from the root up. Trees walking about, deer that don't run. Something called the Heartrot is sitting at the bottom of it, eating the roots of everything. I'm too old to go and cut it out.

You aren't. Kill it, come back and tell me, and I'll show you how to talk to the wild things."
Message: New quest: Thornwick Grove.
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: clear Cinderdeep (level 42+). Save some gold too: the Siege ladders after it cost 16,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 9 Timber, 30 Ore, 26 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 42

```text
/home/user/gamerquest/tools/petgamer/play "enter Thornwick Grove; idle; press Back to town; go Grove Warden"
```

```text
Call 42 of 90, run 9 of 150, about 1.3 hours played
Dungeon cleared! The run is over: 167 kills in all.
BANNER: New class: Druid - Set up your classes at the training hall.
Millbrook | Biscuit | 655 gold | Character level 44 | Build B | Menu O | Save slots
Grove Warden says: "You smell like the bottom of a pond. Good, that means it's dead.

Now. Hold still and listen past the noise. Everything out there is talking. Most of it's saying "food". Some of it will come when you call."
Message: Thornwick Grove done. Reward: the Druid class, 2550 XP. Adventurer reaches level 44! Warrior reaches level 42! Priest reaches level 39! Mage reaches level 38!
Places: Dungeons, Old oak, Market, Forge, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 9 Timber, 30 Ore, 38 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 43

```text
/home/user/gamerquest/tools/petgamer/play "say Got the Druid with one Idle run: the Grove Warden appeared after the next dungeon trip, and Idle killing the Heartrot counted. I had wondered last time.; go Job board; press Thornwick Grove!; press Hand in; press Hand in; press Hand in; key Escape; go Training hall; press Druid; more"
```

```text
Call 43 of 90, run 9 of 150, about 1.3 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 44 | 965 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 44 | Slot 1 | Warrior 42 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Mage 38 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 13 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Priest tree · 5 points Reset | Tier 1 | Greater Mend | 3 / 3 | Mend heals 2 more per rank. (+6 healing total) | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 2 / 3 | Heal 1 Health per kill, per rank. (2 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 1 more point above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Each time you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing cost 1 less mana. | Free once tier 3 opens. | Tier 4 | Spend 4 more poi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 44 [3] Slot 1 Warrior 42 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Mage 38 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior [15] Priest* [16] Mage [17] Reset [18] − (Renewal)
```

### 44

```text
/home/user/gamerquest/tools/petgamer/play "press Classes; more; press Druid 1; more"
```

```text
Call 44 of 90, run 9 of 150, about 1.3 hours played
...nts above | Sanctity | 0 / 3 | +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Milestone | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 7 more points above, and Priest level 50 | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 10 more points above, and Priest level 75 | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 13 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
Training hall | Character level 44 | 965 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 44 | Slot 1 | Warrior 42 | ✕ | Slot 2 | Priest 39 | ✕ | Slot 3 | Mage 38 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 44 | always | Warrior 42 | slot 1 | Mage 38 | slot 3 | Priest 39 | slot 2 | Druid 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Your slots are full. Swap it in for | Warrior (8 points) | Priest (5 points) | Mage | Whoever you take out, their talent points come back to you to spend again. | Druid 1 | 0 of 25 XP | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush to hide in. You bring it for one or two of those, not all of them. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | Health · first point at level 8 | Mana · first point at level 23 | Spell power · first point at level 73 | Entangle 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can still shoot. | STILL TO COME | Call Wolf at level 10 | Thornskin at  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 44 [3] Slot 1 Warrior 42 [4] ✕ [5] Slot 2 Priest 39 [6] ✕ [7] Slot 3 Mage 38 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 44 always [13] Warrior 42 slot 1 [14] Mage 38 slot 3 [15] Priest 39 slot 2 [16] Druid 1* [17] Warrior (8 points) [18] Priest (5 points) [19] Mage
```

### 45

```text
/home/user/gamerquest/tools/petgamer/play "say Druid is level 1 with only Entangle, so swapping it in before Cinderdeep would be a straight downgrade. It's a trophy for now.; key Escape; go Job board"
```

```text
Call 45 of 90, run 9 of 150, about 1.3 hours played
Noted.
Job board | 965 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil, The Scholar's Test, Thornwick Grove | Dungeon jobs | Goblin Warren | Briarwood! | Greyvein Mine | Thornwick Grove! | Underways! | Cinderdeep | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Bramble Season | The herbalist went up to the grove for mushrooms and came back wearing half a hedge. She'd like the rest of it dealt with. Kill 13 Bramble Crawlers in Thornwick Grove. | Reward: 190 XP, 85 gold | Take it | BIG JOB | Weed the Grove | The rot at the grove's heart grows back if you let it. Go cut it out again. Clear Thornwick Grove. | Reward: 370 XP, 155 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Goblin Warren [3] Briarwood! [4] Greyvein Mine [5] Thornwick Grove!* [6] Underways! [7] Cinderdeep [8] Take it (Bramble Season) [9] Take it (Weed the Grove)
```

### 46

```text
/home/user/gamerquest/tools/petgamer/play "press Take it; press Take it; key Escape; go Training hall; press Ability bar; press 2 Magic Missile 3 mp; press + Guardian Spirit 7 mp; key Escape; enter Cinderdeep; idle"
```

```text
Call 46 of 90, run 10 of 150, about 1.3 hours played
You fell, so the run is over: 236 kills in all.
You fell | An Ash Cultist got you | On floor 19 of 21 | Lost all items and gold found this run | Kept 2129 experience gained this run | Helped the Bored Naturalist done. Hand it in at the job board. | Ash and Ashes done. Hand it in at the job board. | Back to town
BUTTONS: [1] Back to town
```

### 47

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Cinderdeep!; press Hand in; press Hand in; press Hand in; press Take it; press Take it; key Escape; say Swapping Magic Missile for Guardian Spirit on the bar took Idle from floor 12 to floor 19 of Cinderdeep. Last time I never thought to do that before falling six times.; go Training hall"
```

```text
Call 47 of 90, run 10 of 150, about 1.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Noted.
Job board | 1281 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Helped the Bored Naturalist | Handed in | Ash and Ashes | Handed in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil, The Scholar's Test, Thornwick Grove | Dungeon jobs | Goblin Warren | Briarwood! | Greyvein Mine | Thornwick Grove | Underways! | Cinderdeep! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Ash and Ashes | The Ash Cult's been leaving pamphlets on doorsteps. On fire. Kill 12 Ash Cultists in Cinderdeep. | Reward: 1700 XP, 160 gold | Take it | BIG JOB | Clear Cinderdeep once and there'll be work clearing it again. | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Ash and Ashes: 160 gold, 1700 XP. Adventurer reaches level 46! Priest reaches level 41! Mage reaches level 40! New ability:  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Goblin Warren [3] Briarwood! [4] Greyvein Mine [5] Thornwick Grove [6] Underways! [7] Cinderdeep!* [8] Take it (Ash and Ashes)
```

### 48

```text
/home/user/gamerquest/tools/petgamer/play "more; key Escape; go Training hall; press Talents and builds; press Warrior; more"
```

```text
Call 48 of 90, run 10 of 150, about 1.3 hours played
...Mana Shield.
That was all of it.
Training hall | Character level 46 | 1 talent point to spend | 1281 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 46 | Slot 1 | Warrior 43 | ✕ | Slot 2 | Priest 41 | ✕ | Slot 3 | Mage 40 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 14 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Warrior tree · 8 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 2 / 3 | +1 mana each time an attack hits you, per rank. Any class can spend it. (+2 mana a hit total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | Tier  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 46 [3] Slot 1 Warrior 43 [4] ✕ [5] Slot 2 Priest 41 [6] ✕ [7] Slot 3 Mage 40 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Mage POINTS [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin) [20] + (Rallying Cry) [21] + (Battle Rhythm) [22] − (Battle Rhythm) [23] + (Wide Cleave) [24] + (Iron Skin)
```

### 49

```text
/home/user/gamerquest/tools/petgamer/play "press Adventurer POINTS; more"
```

```text
Call 49 of 90, run 10 of 150, about 1.3 hours played
...4 | Spend 1 more point above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 4 more points above, and Warrior level 50 | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 7 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 10 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 46 | 1 talent point to spend | 1281 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 46 | Slot 1 | Warrior 43 | ✕ | Slot 2 | Priest 41 | ✕ | Slot 3 | Mage 40 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 14 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Adventurer tree · 0 points | Tier 1 | Prospector | 0 / 3 | +10% gold picked up per rank. | + | − | Quick Study | 0 / 3 | +4% XP per rank. | + | − | Tier 2 | Spend 3 more points above | Hardy | 0 / 3 | +3 max Health per rank. | + | − | Keen Eye | 0 / 3 | Magic or better gear is 20% more likely per rank. | + | − | Scout | Milestone | The stairs show on your map as soon as you arrive on a floor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Pockets | 0 / 3 | Start each run with 1 extra Health Potion per rank, on top of what you can carry. They're used first and don't come home. | + | − | Lucky | 0 / 3 | +1% crit and +1% dodge per rank. | + | − | Sling | Milestone | Throw Rock r ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 46 [3] Slot 1 Warrior 43 [4] ✕ [5] Slot 2 Priest 41 [6] ✕ [7] Slot 3 Mage 40 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS* [14] Warrior POINTS [15] Priest POINTS [16] Mage POINTS [17] + (Prospector) [18] + (Quick Study)
```

### 50

```text
/home/user/gamerquest/tools/petgamer/play "press Priest POINTS; press + (Devotion); key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; go Mana Potions; go Mana Potions; key Escape; enter Cinderdeep; idle"
```

```text
Call 50 of 90, run 11 of 150, about 1.4 hours played
You fell, so the run is over: 197 kills in all.
You fell | An Ash Cultist got you | On floor 15 of 21 | Lost all items and gold found this run | Kept 1879 experience gained this run | Helped the Twitchy Scout done. Hand it in at the job board. | Back to town
BUTTONS: [1] Back to town
```

### 51

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Cinderdeep!; press Hand in; press Hand in; key Escape; items"
```

```text
Call 51 of 90, run 11 of 150, about 1.4 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 1362 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Helped the Twitchy Scout | Handed in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim, The Vigil, The Scholar's Test, Thornwick Grove | Dungeon jobs | Goblin Warren | Briarwood! | Greyvein Mine | Thornwick Grove | Underways! | Cinderdeep! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Ash and Ashes | The Ash Cult's been leaving pamphlets on doorsteps. On fire. Kill 12 Ash Cultists in Cinderdeep. | Reward: 1700 XP, 160 gold | Take it | BIG JOB | Clear Cinderdeep once and there'll be work clearing it again. | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Twitchy Scout: 156 gold, 1560 XP. Adventurer reaches level 47! Mage reaches level 41!
BUTTONS: [1] Leave Esc [2] Goblin Warren [3] Briarwood! [4] Greyvein Mine [5] Thornwick Grove [6] Underways! [7] Cinderdeep!* [8] Take it (Ash and Ashes)
```

### 52

```text
/home/user/gamerquest/tools/petgamer/play "press Take it; key Escape; items"
```

```text
Call 52 of 90, run 11 of 150, about 1.4 hours played
ON YOU: [ring] Ring of Vigor (magic, level 37, ring): +11 Health | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Amulet of Vigor (magic, level 28, amulet): +9 Health | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned | [offhand] Sturdy Buckler (magic, level 39, offhand): +6 armor
IN YOUR STASH, highest level first: Bright Short Sword (rare, level 46, weapon): 9–13 damage, +3 spell power, +3% dodge, +13 Health {if equipped: -0.5 damage, +1 Health, -5 mana, +3 spell power} | Buckler of the Fox (magic, level 46, offhand): +3 armor, +3% dodge {if equipped: -3 armor, -6 % of a monster hit turned away} | The Fence's Gloves (unique, level 46, gloves): +4% crit chance, +10% gold found, They're fingerless for counting, and a little sticky for everything else. {if equipped: -1 damage} | Short Sword of the Fox (magic, level 44, weapon): 8–12 damage, +3% dodge {if equipped: -1.5 damage, -12 Health, -5 mana} | Mace of Embers (magic, level 44, weapon): 10–12 damage, +3 spell power {if equipped: -0.5 damage, -12 Health, -5 mana, +3 spell power} | Jerkin (normal, level 43, chest): +10 Health {if equipped: -1 Health, -4 armor, -4 mana, -8 % of a monster hit turned away} | Chain Shirt of the Fox (magic, level 42, chest): +4 armor, +3% dodge {if equipped: -11 Health, -4 mana} | Boots of Fortune (magic, level 41, boots): +2% dodge, +18% chance of magic or better gear {if equipped: -12 Health, -3 armor, -6 % of a monster hit turned away} | Greataxe of Embers (magic, level 40, weapon): 8–23 damage, two-handed, +2 spell power {if equipped: +4 damage, -12 Health, -6 armor, -5 mana, +2 spell power, -13 % of a monster hit turned away} | Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -9 Health, +4 mana} | Tome of Embers (magic, level 39, offhand): +10% spell damage, +4 spell power {if equipped: -6 armor, +4 spell power, -13 % of a monster hit turned away} | Ring of Fortune (magic, level 39, ring): +18% chance of magic or better gear {if equipped: -11 Health} | Boots of the Mind (magic, level 39, boots): +2% dodge, +4 mana {if equipped: -12 Health, -3 armor, +4 mana, -6 % of a monster hit turned away} | Bramblegrip (unique, level 37, gloves): +2% crit chance, 8% chance a weapon hit Roots the enemy for 2 turns, Your hits do 15% more damage to Rooted enemies, They're living vines, laced through the fingers, and they grab back. {if equipped: -1 damage} | Ring of Embers (magic, level 36, ring): +2 spell power {if equipped: -11 Health, +2 spell power} | Gilded Amulet (magic, level 36, amulet): +17% gold found {if equipped: -9 Health} | Leather Cap of Precision (magic, level 34, helmet): +5 Health, +3% crit chance {if equipped: -12 Health} | Leather Cap of Fortune (magic, level 25, helmet): +4 Health, +15% chance of magic or better gear {if equipped: -13 Health} (and 91 more, lower level)
Millbrook | Biscuit | 1362 gold | Character level 47 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: your Ring of the Scholar is only item level 20. The smith makes level 44 gear for 186 gold a try. Then clear Cinderdeep (level 42+). Save some gold too: the Siege ladders after it cost 16,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 9 Timber, 30 Ore, 38 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 53

```text
/home/user/gamerquest/tools/petgamer/play "go Your cottage; look"
```

```text
Call 53 of 90, run 11 of 150, about 1.4 hours played
Millbrook | Biscuit | 1362 gold | Character level 47 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 9 Timber, 30 Ore, 38 Heartwood, 22 Contraband
BUTTONS: [1] Menu O
```

### 54

```text
/home/user/gamerquest/tools/petgamer/play "go Loot bucket"
```

```text
Call 54 of 90, run 11 of 150, about 1.4 hours played
Loot bucket · 109 in your stash | 1362 gold | Leave Esc | Sell what's showing | 105 items for 1,794g · 4 left out | Not selling 4 pieces better than what you've got on. Click one to change that. | 18 plain, 64 magic, 20 rare, 3 unique | Sell all 105 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Sort | Newest | Item level | Slot | Rarity | 39 | 39 | 37 | 35 | 36 | 34 | 33 | 33 | 32 | 31 | 33 | 31 | 30 | 30 | 30 | 29 | 28 | 29 | 27 | 26 | 26 | 28 | 18 | 18 | 16 | 13 | 13 | 11 | 9 | 9 | 9 | 6 | 6 | 6 | 16 | 18 | 18 | 13 | 9 | 9 | 6 | 6 | 18 | 18 | 16 | 16 | 16 | 15 | 13 | 9 | 9 | 6 | 6 | 6 | 25 | 35 | 46 | 46 | 46 | 44 | 44 | 43 | 42 | 41 | 40 | 39 | 39 | 40 | 35 | 39 | 37 | 36 | 35 | 35 | 34 | 34 | 33 | 31 | 31 | 28 | 29 | 26 | 18 | 18 | 26 | 39 | 39 | 37 | 36 | 37 | 36 | 33 | 32 | 34 | 31 | 30 | 30 | 29 | 29 | 31 | 28 | 27 | 26 | 16 | 36 | 36 | 28 | 25 | 26
BUTTONS: [1] Leave Esc [2] Sell all 105 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Amulet [12] Any rarity* [13] Plain [14] Magic [15] Rare [16] Unique [17] Newest* [18] Item level [19] Slot [20] Rarity [21] 39 [22] 39 [23] 37 [24] 35 [25] 36 [26] 34 [27] 33 [28] 33 [29] 32 [30] 31 [31] 33 [32] 31 [33] 30 [34] 30 [35] 30 [36] 29 [37] 28 [38] 29 [39] 27 [40] 26 [41] 26 [42] 28 [43] 18 [44] 18 [45] 16 [46] 13 [47] 13 [48] 11 [49] 9 [50] 9 [51] 9 [52] 6 [53] 6 [54] 6 [55] 16 [56] 18 [57] 18 [58] 13 [59] 9 [60] 9
```

### 55

```text
/home/user/gamerquest/tools/petgamer/play "press Sell all 105; press Yes; key Escape; key Escape; go Market; go The smith; press Order one made; press Amulet; press +11 Health; press Order it · 1,488g; press Equip; press Ring; press +11 Health; press Order it · 1,488g; press Equip"
```

```text
Call 55 of 90, run 11 of 150, about 1.4 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Market | 3156 gold | Leave Esc | Where your gold goes. Peg sells potions and scrolls at the front. Out back, the smith will make you something for any slot you like, though what comes out is up to him. | Potions and scrolls | The smith | The smith · item level 44, going by the deepest dungeon you've cleared | Take a chance · 186g | Order one made · 1,488g | Always a rare. You pick the slot and one bonus, and the rest is up to him. Taking chances until you get a rare costs about the same, but you don't get to pick. | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | +12 Health | +5 mana | +3% crit chance | +3% dodge | +3 spell power | +19% gold found | +7% XP earned | +19% chance of magic or better gear | Order it · 1,488g | Equipped. Whatever it replaced is in your cottage. | What you have equipped | Weapon Storm Hand Axe item level 44 | Offhand Sturdy Buckler item level 39 | Helmet Old Leather Cap item level 37 | Chest Quiet Chain Shirt item level 37 | Gloves Gloves of the Long Grudge item level 26 | Boots Bright Boots item level 44 | Left ring Ring of Vigor item level 37 | Right ring Ring of the Scholar item level 20 | Amulet Amulet of Vigor item level 28
BUTTONS: [1] Leave Esc [2] Potions and scrolls [3] The smith* [4] Take a chance · 186g [5] Order one made · 1,488g* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet* [14] +12 Health [15] +5 mana [16] +3% crit chance [17] +3% dodge [18] +3 spell power [19] +19% gold found [20] +7% XP earned [21] +19% chance of magic or better gear (greyed: Order it · 1,488g)
```

### 56

```text
/home/user/gamerquest/tools/petgamer/play "press +12 Health; press Order it · 1,488g; press Equip; press Ring; press +12 Health; press Order it · 1,488g; press Equip; key Escape; key Escape; items"
```

```text
Call 56 of 90, run 11 of 150, about 1.4 hours played
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Lucky Amulet (rare, level 44, amulet): +12 Health, +3% crit chance, +7% XP earned | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned | [offhand] Sturdy Buckler (magic, level 39, offhand): +6 armor
IN YOUR STASH, highest level first: Buckler of the Fox (magic, level 46, offhand): +3 armor, +3% dodge {if equipped: -3 armor, -6 % of a monster hit turned away} | The Fence's Gloves (unique, level 46, gloves): +4% crit chance, +10% gold found, They're fingerless for counting, and a little sticky for everything else. {if equipped: -1 damage} | Ashen Amulet (rare, level 39, amulet): +3% dodge, +4 mana, +18% chance of magic or better gear {if equipped: -12 Health, +4 mana} | Ring of Fortune (magic, level 39, ring): +18% chance of magic or better gear {if equipped: -12 Health} | Ring of Vigor (magic, level 37, ring): +11 Health {if equipped: -1 Health} | Amulet of Vigor (magic, level 28, amulet): +9 Health {if equipped: -3 Health}
Millbrook | Biscuit | 180 gold | Character level 47 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then clear Cinderdeep (level 42+). Save some gold too: the Siege ladders after it cost 16,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 9 Timber, 30 Ore, 38 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 57

```text
/home/user/gamerquest/tools/petgamer/play "say Ordering a ring from the smith replaced my good LEFT ring (Vigor, level 37) and left the weak level-20 ring on the right. wear only swaps the left too, same annoyance as last time. I expected the worst ring to go.; enter Cinderdeep; idle"
```

```text
Call 57 of 90, run 12 of 150, about 1.4 hours played
Noted.
You fell, so the run is over: 200 kills in all.
You fell | An Ash Cultist got you | On floor 16 of 21 | Lost all items and gold found this run | Kept 1756 experience gained this run | Helped the Twitchy Scout done. Hand it in at the job board. | Ash and Ashes done. Hand it in at the job board. | Back to town
BUTTONS: [1] Back to town
```

### 58

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Cinderdeep!; press Hand in; press Hand in; press Take it; key Escape; look"
```

```text
Call 58 of 90, run 12 of 150, about 1.4 hours played
Millbrook | Biscuit | 496 gold | Character level 48 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 9 Timber, 30 Ore, 38 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 59

```text
/home/user/gamerquest/tools/petgamer/play "go Training hall; press Talents and builds; press Priest; press + (Devotion); key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; go Mana Potions; go Mana Potions; key Escape; enter Cinderdeep; idle"
```

```text
Call 59 of 90, run 13 of 150, about 1.5 hours played
You fell, so the run is over: 290 kills in all.
You fell | A Fire Beetle got you | On floor 21 of 21 | Lost all items and gold found this run | Kept 5088 experience gained this run | Ash and Ashes done. Hand it in at the job board. | Cinderdeep done. Report back to the Hooded Pyromancer in Millbrook. | Back to town
BUTTONS: [1] Back to town
```

### 60

```text
/home/user/gamerquest/tools/petgamer/play "say Confusing: the screen says I FELL on floor 21 (a Fire Beetle), and also that Cinderdeep is done and to report back. So did I beat the Forgemaster and then die to a beetle? A line saying the boss was already dead would clear that up.; press Back to town; go Hooded Pyromancer; look"
```

```text
Call 60 of 90, run 13 of 150, about 1.5 hours played
Noted.
BANNER: New class: Pyromancer - Set up your classes at the training hall.
Millbrook | Biscuit | 421 gold | Character level 51 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Hooded Pyromancer says: "You smell like a forge. Good, that means it went well.

Now, hold your hand out flat. Don't think about the fire, think about where you want it to go. It'll do the rest."
Message: Cinderdeep done. Reward: the Pyromancer class, 7150 XP. Adventurer reaches level 51! Warrior reaches level 48! Priest reaches level 46! Mage reaches level 46!
Places: Dungeons, Old oak, Market, Forge, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 9 Timber, 30 Ore, 38 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 61

```text
/home/user/gamerquest/tools/petgamer/play "say Cinderdeep done at about 1.5 hours and only 6 attempts, all on Idle, no hand play. Last time I fell six times there and needed Crab Boil. Gear plus a heal on the bar did it.; enter Goblin Warren; idle; press Back to town; enter Goblin Warren; idle; press Back to town; enter Goblin Warren; idle; press Back to town; enter Briarwood; idle; press Back to town; enter Briarwood; idle; press Back to town; look"
```

```text
Call 61 of 90, run 18 of 150, about 1.6 hours played
Noted.
Dungeon cleared! The run is over: 24 kills in all.
Dungeon cleared! The run is over: 20 kills in all.
Dungeon cleared! The run is over: 26 kills in all.
Dungeon cleared! The run is over: 62 kills in all.
Dungeon cleared! The run is over: 53 kills in all.
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Millbrook | Biscuit | 793 gold | Character level 51 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: hand in your 6 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 41 Scrap, 40 Timber, 30 Ore, 38 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 62

```text
/home/user/gamerquest/tools/petgamer/play "go Job board; press Briarwood!; press Hand in; press Hand in; press Hand in; press Goblin Warren!; press Hand in; press Hand in; press Hand in; key Escape; look"
```

```text
Call 62 of 90, run 18 of 150, about 1.6 hours played
Millbrook | Biscuit | 1023 gold | Character level 51 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then you can afford a Sawmill for your fields, and Tobin will want its Planks later. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 41 Scrap, 40 Timber, 30 Ore, 38 Heartwood, 22 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 63

```text
/home/user/gamerquest/tools/petgamer/play "go Workshop; press Around town"
```

```text
Call 63 of 90, run 18 of 150, about 1.6 hours played
Workshop | 1023 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring 1 | Around town 6 | Your cottage | Built 7 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 40 Timber, 1023 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 40 Timber, 41 Scrap, 1023 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 38 Heartwood, 0 Planks, 1023 gold) | Planks come from the Sawmill. | Build it | Hoe and seed tray | Lets you build Crop Plots out in the fields. Plant seeds in them and they grow a little for every dungeon floor you clear. Later dungeons bring better seeds. | 4 Timber, 3 Scrap, 60 gold (you have 40 Timber, 41 Scrap, 1023 gold) | Build it | Build a pet house | A little house by your cottage for strays ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring 1 [4] Around town 6* [5] Your cottage [6] Built 7 [7] Build it (Fishing rod) [8] Build it (Rebuild the tavern) (greyed: Build it) [9] Build it (Hoe and seed tray) [10] Build it (Build a pet house) [11] Build it (Captain's stamp) (greyed: Build it) (greyed: Build it) (greyed: Build it) [12] Build it (Build the museum)
```

### 64

```text
/home/user/gamerquest/tools/petgamer/play "press 10; key Escape; look; go The Old Ridge; look"
```

```text
Call 64 of 90, run 18 of 150, about 1.6 hours played
BANNER: New: The pet house - Strays from the dungeons can follow you home now. Keep them happy for a small bonus.
The Old Ridge | 623 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (0) | Ridge horn | Pick a map and a level, put your towers on its pads, and send the goblins up. Losing costs nothing: try another layout. Each dungeon you clear opens ten levels on a map, each a different kind of raid, and every tenth level ends with a boss that pays a good deal more. Each map costs supplies and gold to open, and a new map also needs every level of the one before it held. They pay the supplies you already get from the ridge; hold all ten and the last one pays the new supply too. Holding a level (★) and holding it with nothing through (★★) each pay a bonus the first time. | Sheep Lane room for 6 towers · The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | Open the map: 25 Ore, 20 Timber, 800 gold | The Stile: opens once all of Sheep Lane is held, then costs 40 Contraband, 20 Ore, 3,000 gold · room for 10 towers | Badger Hollow: opens after The Ashen Bastion and once all of The Stile is held, then costs 40 Steel, 30 Cinderstone, 8,000 gold · room for 15 towers | The Gap: opens after Galecrown Spire and once all of Badger Hollow is held, then costs 40 Stormglass, 30 Peat, 15,000 gold · room for 20 towers
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (0) [4] Ridge horn (greyed: Open the map: 25 Ore, 20 Timbe)
```

### 65

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; say Pet house is up, but the stray only turns up down a dungeon, so there is nothing to play with yet. Hoping one follows me home.; enter Underways; idle; press Back to town; go The Old Ridge; press Ridge horn; look"
```

```text
Call 65 of 90, run 19 of 150, about 1.6 hours played
Noted.
Dungeon cleared! The run is over: 217 kills in all.
The Old Ridge | 1064 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (0) | Ridge horn | Tobin can make you a Ridge horn for your switchboard. A lookout holds one map for you at your best level there, and sends its supplies down every 10 floors you clear.
BUTTONS: [1] Leave Esc [2] Maps [3] Towers (0) [4] Ridge horn*
```

### 66

```text
/home/user/gamerquest/tools/petgamer/play "press Maps; press Open the map: 25 Ore, 20 Timber, 800 gold; look"
```

```text
Call 66 of 90, run 19 of 150, about 1.6 hours played
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (0) | Ridge horn | Pick a map and a level, put your towers on its pads, and send the goblins up. Losing costs nothing: try another layout. Each dungeon you clear opens ten levels on a map, each a different kind of raid, and every tenth level ends with a boss that pays a good deal more. Each map costs supplies and gold to open, and a new map also needs every level of the one before it held. They pay the supplies you already get from the ridge; hold all ten and the last one pays the new supply too. Holding a level (★) and holding it with nothing through (★★) each pay a bonus the first time. | Sheep Lane room for 6 towers · The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | After Greyvein Mine 0 of 10 held | 1. Market day ☆☆ 2. Stampede 3. Tinkers' cart 4. Fog on the lane 5. Crow-scarers 6. One gate short 7. Shearing week 8. Last sheep in 9. Brute and crow 10. The lane raid | After Thornwick Grove 0 of 10 held · hold all 10 and the ridge pays Timber | Hold level 10 to open these. | After The Underways 0 of 10 held · hold all 10 and the ridge pays Ore | Hold level 20 to open these. | After Cinderdeep 0 of 10 held | Opens after Cinderdeep. ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (0) [4] Ridge horn [5] 1. Market day ☆☆ (Sheep Lane)
```

### 67

```text
/home/user/gamerquest/tools/petgamer/play "press 5; look; more"
```

```text
Call 67 of 90, run 19 of 150, about 1.6 hours played
... | The Stile: opens once all of Sheep Lane is held, then costs 40 Contraband, 20 Ore, 3,000 gold · room for 10 towers | Badger Hollow: opens after The Ashen Bastion and once all of The Stile is held, then costs 40 Steel, 30 Cinderstone, 8,000 gold · room for 15 towers | The Gap: opens after Galecrown Spire and once all of Badger Hollow is held, then costs 40 Stormglass, 30 Peat, 15,000 gold · room for 20 towers | Sheep Lane is open.
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (0) | Ridge horn | Sheep Lane, level 1: Market day room for 6 towers · 10 lives · 4 waves · pays Scrap | Goblins mixed in with the sheep traffic. A bit of everything. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 0 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast off Back to the maps | Your towers | You don't own any towers yet. Buy some on the Towers tab. | Sheep Lane is open.
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (0) [4] Ridge horn [5] pad 2,2 [6] pad 5,2 [7] pad 8,2 [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 [13] pad 5,6 [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 [17] pad 13,6 [18] Send them up the hill [19] Fast off [20] Back to the maps
```

### 68

```text
/home/user/gamerquest/tools/petgamer/play "press Towers (0); more"
```

```text
Call 68 of 90, run 19 of 150, about 1.6 hours played
That was all of it.
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (0) | Ridge horn | Towers are yours for good, and every copy costs the same. Each map lets you place a few, and each copy is upgraded on its own, with each level dearer than the last. Goblins come in kinds: armour, sneaks, flyers, shamans who heal, sacks of ratlings. No one tower handles them all. A tower or upgrade that needs a dungeon's supply only opens once you've reached the ridge levels that dungeon opens, so you work up through the puzzles in order. | Buy | Slinger Cheap and quick: a pebble every beat at whatever's closest to the hut. You own 0. Buy: 5 Scrap | Archer post Shoots the goblin furthest along the path. Can hit flyers. You own 0. Buy: 8 Scrap, 6 Timber | Honey pot Doesn't hurt anything, but goblins next to it wade through honey at half speed. You own 0. Buy: 10 Timber, 6 Scrap | Bolt thrower Slow, heavy bolts that go straight through armour. You own 0. Buy: 12 Ore, 8 Timber | Sheepdog kennel The dog runs out and chases a goblin two tiles back down the track. You own 0. Buy: 12 Timber, 6 Ore | Lantern post Shows up sneaks near it, so your other towers can hit them. Does no damage itself. You own 0. Buy: 8 Ore, 4 Timber | Bee skep Stings every goblin next to it. Stings keep hurting for a while an ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Maps [3] Towers (0)* [4] Ridge horn [5] Buy: 5 Scrap (Slinger) (greyed: Buy: 8 Scrap, 6 Timber) (greyed: Buy: 10 Timber, 6 Scrap) (greyed: Buy: 12 Ore, 8 Timber) (greyed: Buy: 12 Timber, 6 Ore) (greyed: Buy: 8 Ore, 4 Timber)
```

### 69

```text
/home/user/gamerquest/tools/petgamer/play "press 5; press 5; press 5; press 5; press 5; press Maps; press 1. Market day; press pad 2,2; press pad 2,2; look"
```

```text
Call 69 of 90, run 19 of 150, about 1.6 hours played
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (5) | Ridge horn | Sheep Lane, level 1: Market day room for 6 towers · 10 lives · 4 waves · pays Scrap | Goblins mixed in with the sheep traffic. A bit of everything. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 0 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast off Back to the maps | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Pick a tower from your list first.
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] pad 2,2 [6] pad 5,2 [7] pad 8,2 [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 [13] pad 5,6 [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 [17] pad 13,6 [18] Send them up the hill [19] Fast off [20] Back to the maps [21] Slinger level 1 · 1 damage, every 1, reach 2 [22] Plain* [23] Quickload [24] Long sling [25] Slinger level 1 · 1 damage, every 1, reach 2 [26] Plain* [27] Quickload [28] Long sling [29] Slinger level 1 · 1 damage, every 1, reach 2 [30] Plain* [31] Quickload [32] Long sling [33] Slinger level 1 · 1 damage, every 1, reach 2 [34] Plain* [35] Quickload [36] Long sling [37] Slinger level 1 · 1 damage, every 1, reach 2 [38] Plain* [39] Quickload [40] Long sling
```

### 70

```text
/home/user/gamerquest/tools/petgamer/play "press 21; press pad 3,6; press 25; press pad 5,6; press 29; press pad 7,6; press 33; press pad 9,6; press 37; press pad 11,6; press Send them up the hill; wait; look"
```

```text
Call 70 of 90, run 19 of 150, about 1.6 hours played
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (5) | Ridge horn | Sheep Lane, level 1: Market day room for 6 towers · 10 lives · 4 waves · pays Scrap | Goblins mixed in with the sheep traffic. A bit of everything. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | The goblins got into the lanes after 2 waves. Try another layout: it costs nothing. | Got through: 5 × Goblin runner, 3 × Armoured brute, 2 × Goblin. | Paid: 4 Scrap. | Fast on Back to the maps Try again (same layout) | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] Fast on* [6] Back to the maps [7] Try again (same layout) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling)
```

### 71

```text
/home/user/gamerquest/tools/petgamer/play "say My fault partly: I queued five towers but only one got placed, because button numbers move after each placement.; press Back to the maps; press 1. Market day; look"
```

```text
Call 71 of 90, run 19 of 150, about 1.6 hours played
Noted.
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (5) | Ridge horn | Sheep Lane, level 1: Market day room for 6 towers · 10 lives · 4 waves · pays Scrap | Goblins mixed in with the sheep traffic. A bit of everything. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 0 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast on Back to the maps | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] pad 2,2 [6] pad 5,2 [7] pad 8,2 [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 [13] pad 5,6 [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 [17] pad 13,6 [18] Send them up the hill [19] Fast on* [20] Back to the maps [21] Slinger level 1 · 1 damage, every 1, reach 2 [22] Plain* [23] Quickload [24] Long sling [25] Slinger level 1 · 1 damage, every 1, reach 2 [26] Plain* [27] Quickload [28] Long sling [29] Slinger level 1 · 1 damage, every 1, reach 2 [30] Plain* [31] Quickload [32] Long sling [33] Slinger level 1 · 1 damage, every 1, reach 2 [34] Plain* [35] Quickload [36] Long sling [37] Slinger level 1 · 1 damage, every 1, reach 2 [38] Plain* [39] Quickload [40] Long sling
```

### 72

```text
/home/user/gamerquest/tools/petgamer/play "press 21; press pad 3,6; look"
```

```text
Call 72 of 90, run 19 of 150, about 1.6 hours played
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (5) | Ridge horn | Sheep Lane, level 1: Market day room for 6 towers · 10 lives · 4 waves · pays Scrap | Goblins mixed in with the sheep traffic. A bit of everything. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 1 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast on Back to the maps | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] pad 2,2 [6] pad 5,2 [7] pad 8,2 [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 (tower on it) [13] pad 5,6 [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 [17] pad 13,6 [18] Send them up the hill [19] Fast on* [20] Back to the maps (greyed: Slinger level 1 · 1 damage, ev) [21] Plain* [22] Quickload [23] Long sling [24] Slinger level 1 · 1 damage, every 1, reach 2 [25] Plain* [26] Quickload [27] Long sling [28] Slinger level 1 · 1 damage, every 1, reach 2 [29] Plain* [30] Quickload [31] Long sling [32] Slinger level 1 · 1 damage, every 1, reach 2 [33] Plain* [34] Quickload [35] Long sling [36] Slinger level 1 · 1 damage, every 1, reach 2 [37] Plain* [38] Quickload [39] Long sling
```

### 73

```text
/home/user/gamerquest/tools/petgamer/play "press 24; press pad 5,6; press 27; press pad 7,6; press 30; press pad 9,6; press 33; press pad 11,6; press Send them up the hill; wait"
```

```text
Call 73 of 90, run 19 of 150, about 1.6 hours played
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (5) | Ridge horn | Sheep Lane, level 1: Market day room for 6 towers · 10 lives · 4 waves · pays Scrap | Goblins mixed in with the sheep traffic. A bit of everything. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | Held, and not one got through! | Paid: 8 Scrap. | First hold of Sheep Lane level 1: 3 Scrap. | Not one through on level 1: 4 Scrap. | Fast on Back to the maps Try again (same layout) Level 2 | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] Fast on* [6] Back to the maps [7] Try again (same layout) [8] Level 2 (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling)
```

### 74

```text
/home/user/gamerquest/tools/petgamer/play "say Sheep Lane level 1 held with nothing through, using five cheap slingers in the middle of the hairpin. That felt great. Losing costing nothing makes me happy to experiment.; press 8; look"
```

```text
Call 74 of 90, run 19 of 150, about 1.6 hours played
Noted.
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (5) | Ridge horn | Sheep Lane, level 2: Stampede room for 6 towers · 10 lives · 4 waves · pays Scrap | They've spooked the flock and come in behind it, fast and packed close. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 5 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast on Back to the maps | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] pad 2,2 [6] pad 5,2 [7] pad 8,2 [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 (tower on it) [13] pad 5,6 (tower on it) [14] pad 7,6 (tower on it) [15] pad 9,6 (tower on it) [16] pad 11,6 (tower on it) [17] pad 13,6 [18] Send them up the hill [19] Fast on* [20] Back to the maps (greyed: Slinger level 1 · 1 damage, ev) [21] Plain* [22] Quickload [23] Long sling (greyed: Slinger level 1 · 1 damage, ev) [24] Plain* [25] Quickload [26] Long sling (greyed: Slinger level 1 · 1 damage, ev) [27] Plain* [28] Quickload [29] Long sling (greyed: Slinger level 1 · 1 damage, ev) [30] Plain* [31] Quickload [32] Long sling (greyed: Slinger level 1 · 1 damage, ev) [33] Plain* [34] Quickload [35] Long sling
```

### 75

```text
/home/user/gamerquest/tools/petgamer/play "press Towers (5); press Buy: 5 Scrap; press Maps; press 2. Stampede; look"
```

```text
Call 75 of 90, run 19 of 150, about 1.6 hours played
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (6) | Ridge horn | Sheep Lane, level 2: Stampede room for 6 towers · 10 lives · 4 waves · pays Scrap | They've spooked the flock and come in behind it, fast and packed close. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 0 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast on Back to the maps | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | A new Slinger is yours to place.
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (6) [4] Ridge horn [5] pad 2,2 [6] pad 5,2 [7] pad 8,2 [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 [13] pad 5,6 [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 [17] pad 13,6 [18] Send them up the hill [19] Fast on* [20] Back to the maps [21] Slinger level 1 · 1 damage, every 1, reach 2 [22] Plain* [23] Quickload [24] Long sling [25] Slinger level 1 · 1 damage, every 1, reach 2 [26] Plain* [27] Quickload [28] Long sling [29] Slinger level 1 · 1 damage, every 1, reach 2 [30] Plain* [31] Quickload [32] Long sling [33] Slinger level 1 · 1 damage, every 1, reach 2 [34] Plain* [35] Quickload [36] Long sling [37] Slinger level 1 · 1 damage, every 1, reach 2 [38] Plain* [39] Quickload [40] Long sling [41] Slinger level 1 · 1 damage, every 1, reach 2 [42] Plain* [43] Quickload [44] Long sling
```

### 76

```text
/home/user/gamerquest/tools/petgamer/play "press 21; press pad 3,6; press 24; press pad 5,6; press 27; press pad 7,6; press 30; press pad 9,6; press 33; press pad 11,6; press 36; press pad 13,6; press Send them up the hill; wait"
```

```text
Call 76 of 90, run 19 of 150, about 1.6 hours played
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (6) | Ridge horn | Sheep Lane, level 2: Stampede room for 6 towers · 10 lives · 4 waves · pays Scrap | They've spooked the flock and come in behind it, fast and packed close. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | Held! | Paid: 8 Scrap. | First hold of Sheep Lane level 2: 3 Scrap. | Fast on Back to the maps Try again (same layout) Level 3 | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (6) [4] Ridge horn [5] Fast on* [6] Back to the maps [7] Try again (same layout) [8] Level 3 (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling)
```

### 77

```text
/home/user/gamerquest/tools/petgamer/play "say Stampede, the level I left unbeaten last time, held first try with six plain slingers. Cheap swarm towers beat fast packs; I wish I had known that.; press 8; press 21; press pad 3,6; press 24; press pad 5,6; press 27; press pad 7,6; press 30; press pad 9,6; press 33; press pad 11,6; press 36; press pad 13,6; press Send them up the hill; wait"
```

```text
Call 77 of 90, run 19 of 150, about 1.6 hours played
Noted.
The Old Ridge | 264 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | Maps | Towers (6) | Ridge horn | Sheep Lane, level 3: Tinkers' cart room for 6 towers · 10 lives · 4 waves · pays Scrap | An armoured column, pushing a cart up the lane. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 0 of 6 towers placed. Now click a pad. | Send them up the hill Fast on Back to the maps | Your towers | Slinger Long sling level 1 · 0.8 damage, every 1, reach 4 | PlainQuickloadLong sling | Slinger Quickload level 1 · 1.4 damage, every 1, reach 1 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger Long sling level 1 · 0.8 damage, every 1, reach 4 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Place at least one tower first.
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (6) [4] Ridge horn [5] pad 2,2 [6] pad 5,2 [7] pad 8,2 [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 [13] pad 5,6 [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 [17] pad 13,6 [18] Send them up the hill [19] Fast on* [20] Back to the maps [21] Slinger Long sling level 1 · 0.8 damage, every 1, reach 4 [22] Plain [23] Quickload [24] Long sling* [25] Slinger Quickload level 1 · 1.4 damage, every 1, reach 1 [26] Plain [27] Quickload* [28] Long sling [29] Slinger level 1 · 1 damage, every 1, reach 2 [30] Plain* [31] Quickload [32] Long sling [33] Slinger Long sling level 1 · 0.8 damage, every 1, reach 4* [34] Plain [35] Quickload [36] Long sling* [37] Slinger level 1 · 1 damage, every 1, reach 2 [38] Plain* [39] Quickload [40] Long sling [41] Slinger level 1 · 1 damage, every 1, reach 2 [42] Plain* [43] Quickload [44] Long sling
```

### 78

```text
/home/user/gamerquest/tools/petgamer/play "say Level 3 armoured column is where my slingers stop; bolt throwers want Timber I spent on the map and pet house. Leaving it for next time.; key Escape; enter Underways; idle; press Back to town; enter Underways; idle; press Back to town; enter Thornwick Grove; idle; press Back to town; look"
```

```text
Call 78 of 90, run 22 of 150, about 1.8 hours played
Noted.
Dungeon cleared! The run is over: 226 kills in all.
Dungeon cleared! The run is over: 222 kills in all.
Dungeon cleared! The run is over: 153 kills in all.
Millbrook | Biscuit | 1381 gold | Character level 52 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board (?), Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost, Pet house
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: hand in your 7 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 79

```text
/home/user/gamerquest/tools/petgamer/play "go Job board; press Thornwick Grove!; press Hand in; press Hand in; press Hand in; press Underways!; press Hand in; press Hand in; press Hand in; press Hand in; key Escape; go Pet house"
```

```text
Call 79 of 90, run 22 of 150, about 1.8 hours played
Pet house | 2115 gold | Leave Esc | Strays you've brought home from the dungeons. Feed them, play with them, brush them. They don't do much. That's fine. | Every so often a stray turns up on a dungeon floor, marked with a little ♥: walk into it and it follows you home. Each pet does a tiny something for your runs, more the happier it is. Mostly, though, they're just nice to have. | 1 of 1 pets. The house is full: Tobin can build on another room. Happiness drops as you clear floors. Feed, brush and play each trip home: each pet has a favourite toy, and finding it makes their day. Now and then a stray is a rare one, in its own colours, with a bigger bonus. | Mess: 3 of 100 Muck out Every pet makes a mess as you clear floors. Past 50, they get glum twice as fast; at 100, no stray will move in. | Mossy Sapling sprite · content | Grows a leaf when it's happy. It has three. Happiness 66 of 100 · +0.7% XP earned. | Feed (1 Vegetables) Brush Play with: BallStickBit of stringLittle bell | Rename · Let Mossy go
BUTTONS: [1] Leave Esc [2] Muck out (greyed: Feed (1 Vegetables)) [3] Brush (Mossy) [4] Ball (Mossy) [5] Stick (Mossy) [6] Bit of string (Mossy) [7] Little bell (Mossy) [8] Rename (Mossy) [9] Let Mossy go
```

### 80

```text
/home/user/gamerquest/tools/petgamer/play "press 3; press Muck out; press Ball; press Stick; press Bit of string; press Little bell; look"
```

```text
Call 80 of 90, run 22 of 150, about 1.8 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Pet house | 2115 gold | Leave Esc | Strays you've brought home from the dungeons. Feed them, play with them, brush them. They don't do much. That's fine. | Every so often a stray turns up on a dungeon floor, marked with a little ♥: walk into it and it follows you home. Each pet does a tiny something for your runs, more the happier it is. Mostly, though, they're just nice to have. | 1 of 1 pets. The house is full: Tobin can build on another room. Happiness drops as you clear floors. Feed, brush and play each trip home: each pet has a favourite toy, and finding it makes their day. Now and then a stray is a rare one, in its own colours, with a bigger bonus. | Mess: 0 of 100 Muck out Every pet makes a mess as you clear floors. Past 50, they get glum twice as fast; at 100, no stray will move in. | Mossy goes wild for the ball! That's the favourite. | Mossy Sapling sprite · delighted | Grows a leaf when it's happy. It has three. Happiness 100 of 100 · +1% XP earned. | Feed (1 Vegetables) Brushed Played already this trip. BallStickBit of stringLittle bell | Rename · Let Mossy go
BUTTONS: [1] Leave Esc (greyed: Muck out) (greyed: Feed (1 Vegetables)) (greyed: Brushed) (greyed: Ball) (greyed: Stick) (greyed: Bit of string) (greyed: Little bell) [2] Rename (Mossy) [3] Let Mossy go
```

### 81

```text
/home/user/gamerquest/tools/petgamer/play "say Mossy the sapling sprite followed me home from an idle run, and the ball was the favourite first try. +1% XP is tiny but Grows a leaf when happy made me smile.; say The clear screens of three idle runs gave me no hint a pet had joined, I only saw it because a Pet house place appeared in town.; key Escape; items"
```

```text
Call 81 of 90, run 22 of 150, about 1.8 hours played
Noted.
Noted.
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Quiet Chain Shirt (rare, level 37, chest): +4 armor, +11 Health, +3% dodge, +4 mana | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Lucky Amulet (rare, level 44, amulet): +12 Health, +3% crit chance, +7% XP earned | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned | [offhand] Sturdy Buckler (magic, level 39, offhand): +6 armor
IN YOUR STASH, highest level first: Buckler of the Fox (magic, level 46, offhand): +3 armor, +3% dodge {if equipped: -3 armor, -6 % of a monster hit turned away} | The Fence's Gloves (unique, level 46, gloves): +4% crit chance, +10% gold found, They're fingerless for counting, and a little sticky for everything else. {if equipped: -1 damage} | Bow of the Mind (magic, level 46, weapon): 6–13 damage, two-handed, Shoots anything in sight up to 5 tiles away, +5 mana {if equipped: -2 damage, -12 Health, -6 armor, -13 % of a monster hit turned away} | Mace of Embers (magic, level 46, weapon): 11–13 damage, +3 spell power {if equipped: +0.5 damage, -12 Health, -5 mana, +3 spell power} | Ring of Vigor (magic, level 46, ring): +13 Health {if equipped: +1 Health} | Bright Chain Shirt (rare, level 46, chest): +4 armor, +13 Health, +3% dodge {if equipped: +2 Health, -4 mana} | The Fence's Gloves (unique, level 46, gloves): +4% crit chance, +10% gold found, They're fingerless for counting, and a little sticky for everything else. {if equipped: -1 damage} | Hand Axe of the Mind (magic, level 46, weapon): 6–17 damage, +5 mana {if equipped: -12 Health} | Storm Boots (rare, level 46, boots): +2% dodge, +13 Health, +5 mana, +3 spell power {if equipped: +1 Health, -3 armor, +5 mana, +3 spell power, -6 % of a monster hit turned away} | Gilded Amulet (magic, level 44, amulet): +19% gold found {if equipped: -12 Health} | Chain Shirt (normal, level 44, chest): +4 armor {if equipped: -11 Health, -4 mana} | Mace of the Fox (magic, level 43, weapon): 10–12 damage, +3% dodge {if equipped: -0.5 damage, -12 Health, -5 mana} | Buckler of Vigor (magic, level 43, offhand): +3 armor, +12 Health {if equipped: +12 Health, -3 armor, -6 % of a monster hit turned away} | Boots of Precision (magic, level 43, boots): +2% dodge, +3% crit chance {if equipped: -12 Health, -3 armor, -6 % of a monster hit turned away} | Amulet of the Fox (magic, level 41, amulet): +3% dodge {if equipped: -12 Health} | Ring of Vigor (magic, level 40, ring): +12 Health | Leather Cap of the Scholar (magic, level 40, helmet): +6 Health, +6% XP earned {if equipped: -11 Health} | Leather Cap (normal, level 39, helmet): +6 Health {if equipped: -11 Health} (and 97 more, lower level)
Millbrook | Biscuit | 2115 gold | Character level 53 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost, Pet house
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then clear Cinderdeep (level 42+). Save some gold too: the Siege ladders after it cost 16,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 82

```text
/home/user/gamerquest/tools/petgamer/play "wear Ring of Vigor; wear Bright Chain Shirt; items; go Dungeons; more"
```

```text
Call 82 of 90, run 22 of 150, about 1.8 hours played
You equip Ring of Vigor instead of Ashen Ring.
You equip Bright Chain Shirt instead of Quiet Chain Shirt.
ON YOU: [ring] Ring of Vigor (magic, level 46, ring): +13 Health | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Bright Chain Shirt (rare, level 46, chest): +4 armor, +13 Health, +3% dodge | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Lucky Amulet (rare, level 44, amulet): +12 Health, +3% crit chance, +7% XP earned | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned | [offhand] Sturdy Buckler (magic, level 39, offhand): +6 armor
IN YOUR STASH, highest level first: Buckler of the Fox (magic, level 46, offhand): +3 armor, +3% dodge {if equipped: -3 armor, -6 % of a monster hit turned away} | The Fence's Gloves (unique, level 46, gloves): +4% crit chance, +10% gold found, They're fingerless for counting, and a little sticky for everything else. {if equipped: -1 damage} | Bow of the Mind (magic, level 46, weapon): 6–13 damage, two-handed, Shoots anything in sight up to 5 tiles away, +5 mana {if equipped: -2 damage, -12 Health, -6 armor, -13 % of a monster hit turned away} | Mace of Embers (magic, level 46, weapon): 11–13 damage, +3 spell power {if equipped: +0.5 damage, -12 Health, -5 mana, +3 spell power} | The Fence's Gloves (unique, level 46, gloves): +4% crit chance, +10% gold found, They're fingerless for counting, and a little sticky for everything else. {if equipped: -1 damage} | Hand Axe of the Mind (magic, level 46, weapon): 6–17 damage, +5 mana {if equipped: -12 Health} | Storm Boots (rare, level 46, boots): +2% dodge, +13 Health, +5 mana, +3 spell power {if equipped: +1 Health, -3 armor, +5 mana, +3 spell power, -6 % of a monster hit turned away} | Gilded Amulet (magic, level 44, amulet): +19% gold found {if equipped: -12 Health} | Chain Shirt (normal, level 44, chest): +4 armor {if equipped: -13 Health} | Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned {if equipped: -1 Health} | Mace of the Fox (magic, level 43, weapon): 10–12 damage, +3% dodge {if equipped: -0.5 damage, -12 Health, -5 mana} | Buckler of Vigor (magic, level 43, offhand): +3 armor, +12 Health {if equipped: +12 Health, -3 armor, -6 % of a monster hit turned away} | Boots of Precision (magic, level 43, boots): +2% dodge, +3% crit chance {if equipped: -12 Health, -3 armor, -6 % of a monster hit turned away} | Amulet of the Fox (magic, level 41, amulet): +3% dodge {if equipped: -12 Health} | Ring of Vigor (magic, level 40, ring): +12 Health {if equipped: -1 Health} | Leather Cap of the Scholar (magic, level 40, helmet): +6 Health, +6% XP earned {if equipped: -11 Health} | Leather Cap (normal, level 39, helmet): +6 Health {if equipped: -11 Health} | Chain Shirt (normal, level 38, chest): +4 armor {if equipped: -13 Health} (and 97 more, lower level)
That was all of it.
Dungeons | 2115 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Ashen Ring (level 44). | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 26) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 8× · drops Timber | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine3 JOBS HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 7× · drops Ore (you have 5) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay 14% XP · 12 floors · cleared 5× · drops Heartwood (you have 43) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44,  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine3 JOBS HERE) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (CinderdeepNEXT1 JOB HERE)
```

### 83

```text
/home/user/gamerquest/tools/petgamer/play "wear Ashen Ring; more; key Escape; say Cinderdeep still shows NEXT with no clear counted, although the quest paid out after I fell on floor 21. Going back to clear it properly.; enter Cinderdeep; idle"
```

```text
Call 83 of 90, run 22 of 150, about 1.8 hours played
You equip Ashen Ring instead of Ring of Vigor.
...well under you, kills pay 44% XP · 15 floors · cleared 4× · drops Contraband (you have 71) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | CinderdeepNEXT1 JOB HERE | Set out | Levels 42-54, your level · 21 floors · not cleared yet · drops Cinderstone | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | LATER | The Ashen Bastion | Clear Cinderdeep first | Levels 52-62 · 21 floors · drops Steel | Sallow Fen | Clear The Ashen Bastion first | Levels 59-72 · 28 floors · drops Peat | Galecrown Spire | Clear Sallow Fen first | Levels 70-80 · 28 floors · drops Stormglass | Frostfang Pass | Clear Galecrown Spire first | Levels 77-87 · 36 floors · drops Rime | The Deepvault | Clear Frostfang Pass first | Levels 85-95 · 40 floors · drops Relics | The Hollow Gate | Clear The Deepvault first | Levels 92-100 · 40 floors · drops Void Shards
Noted.
Set out was pressed, but you are not in a dungeon yet. Look at the screen: it may be asking you something.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 2115 gold | Character level 53 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Empty plinth (!), Your cottage, The Old Ridge, Signpost, Pet house
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband
BUTTONS: [1] Build B [2] Menu O
```

### 84

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 7; look"
```

```text
Call 84 of 90, run 23 of 150, about 1.8 hours played
Health 136 / 136 | Mana 22 / 22 | Cinderdeep · floor 1 / 21 | Menu O
No enemies in sight.
Log: You enter Cinderdeep.
Objectives: Objectives ▾ J | Iron Will Clear Cinderdeep as a Warrior, without drinking a potion. | Find the Scattered Coin Purses (floor 11) and bring them back to town. 0 / 3
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Mend 4 mp [10] 2 Guardian Spirit 7 mp [11] 3 Iron Strike 4 mp [12] 4 Catch Breath 0 mp [13] 5 War Cry 4 mp [14] H 3 [15] M 2 [16] T 1 [17] B Bag 0 [18] Spc Wait (greyed: Enter Use)
```

### 85

```text
/home/user/gamerquest/tools/petgamer/play "idle"
```

```text
Call 85 of 90, run 23 of 150, about 1.9 hours played
Dungeon cleared! The run is over: 269 kills in all.
Dungeon cleared | Reached floor 21 · 269 kills · 4629 XP earned (kept) | Banked 210 gold, 26 Cinderstone and brought home 18 items (see your cottage). | Lowest Health: 60 of 136 · 4 potions used | A ember bat followed you home, but the pet house is full. It wandered off again. | A ember bat followed you home, but the pet house is full. It wandered off again. | The road on to the Ashen Bastion is blocked. Tobin can build the siege ladders to get you through. | The council has named you mayor of Millbrook. The town clerk is waiting at the town hall with the first bit of business. | Marla Tillwright pinned something new on the notice board. | Ysolde Marsh, a herbalist, has asked to move to Millbrook. The dossier's at the town hall. | Brought home the Scattered Coin Purse done. Hand it in at the job board. | Boots | Tome | Maul of the Fox | Tome | Tome of Embers | Lucky Gloves | Amulet of Fortune | Jerkin of Precision | Greataxe of Vigor | Gloves | Old Staff | Grim Gloves | Ring of Fortune | Buckler of the Mind | Buckler | Iron Gloves | Jerkin of Vigor | Forgemaster's Maul | Back to town
BUTTONS: [1] Back to town
```

### 86

```text
/home/user/gamerquest/tools/petgamer/play "say Cinderdeep cleared on Idle with 4 potions, lowest 60 of 136, and now I am mayor. Huge payoff. Small typo: A ember bat should be An, and the pet-full line showed twice.; remember RUN 2 s2: Cinderdeep is DONE (Idle, level 53). Bar Mend, Guardian Spirit, Iron Strike, Catch Breath, War Cry, Health gear. Next: mayor at the town hall, hand in the Coin Purse, then Siege ladders for Ashen Bastion (300 Cinderstone, 36 Tools, 90 Planks, 16000g), so start a Sawmill early.; remember RUN 2 s2: pet Mossy loves the BALL. Feed, brush, play each trip. A second pet room lets the ember bat stay.; remember RUN 2 s2: Sheep Lane 1 and 2 held with 6 plain slingers on the lower pads (y=6). Level 3 is armoured, get Bolt throwers. Place one tower per call or recheck the button numbers.; remember RUN 2 s2: smith rings and wear replace only the LEFT ring, so check after. Druid and Pyromancer are unlocked but still unused."
```

```text
Call 86 of 90, run 23 of 150, about 1.9 hours played
Noted.
Written in your notebook.
Written in your notebook.
Written in your notebook.
Written in your notebook.
(The panel looks the same as last turn.)
BUTTONS: [1] Back to town
```

## Report

Biscuit, session 2: level 53, 86 of 90 calls, 23 runs, about 1.9 hours. Warrior, Priest, Mage in slots; Druid and Pyromancer unlocked, unused. Underways and Cinderdeep cleared. Pet house with Mossy (loves the ball). Sheep Lane 1-2 held. I'm mayor.

Cinderdeep was all Idle: falls on floors 12, 19, 15, 16 and 21, then a clear. Last time I fell six times and leaned on cooking. Better gear, levels and Guardian Spirit on the bar did it.

Next: town hall, hand in the Coin Purses, start a Sawmill for the siege ladders.

Best:
- Death and clear screens now explain the run.
- Stampede, unbeaten last time, held first try.
- A stray following me home.

Worst:
- I fell on floor 21, yet the Cinderdeep quest paid out while the dungeon stayed "not cleared".
- Smith rings and `wear` still replace the left ring, even when the right is far weaker.
- The clear screens I saw when Mossy joined (first lines only) didn't mention it; I noticed a new place in town.

Old advice: avoiding Blood Price and ordering Health rares still held. "Play Cinderdeep by hand" wasn't needed. Small typo: "A ember bat", printed twice.

I'd keep playing: the second time is faster and still fun.

```text
{"success":true,"message":"Report delivered to your caller."}
```
