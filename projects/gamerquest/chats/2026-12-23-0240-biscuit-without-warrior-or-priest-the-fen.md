# Biscuit without Warrior or Priest, the Fen

Started 2026-12-23 02:40 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, and a "what if". You're level 61 and you've just cleared the Ashen Bastion. It's your town and your gold, but in this one you never played the Warrior, the Priest or the Mage. The classes you've trained are the Pyromancer, the Druid, the Rogue and the Paladin. Pick any three. Your talent points are all unspent, your bar's empty, you're in ordinary gear and there's a pile more in the stash. Your real game is safe and carries on later.

You've finished this game twice on your Warrior and Priest, and we'd like to know what it's like without them. So:

- Build something from scratch. Read the class pages and the talent trees like you've never seen them, and say what looks fun, what looks weak, and what you can't make sense of.
- Then take it to the Sallow Fen. Read what the dungeon list says first. Try it, change things, try again. An older dungeon is fine for warming up.
- Say when you change your build, and what made you. If something clicks, tell us what.

What we'd love to know: which class did the work, and which came along for the ride? How do you stay alive with no Priest? Did anything run out of mana, or never get used? Is it more fun than your usual, or do you miss Mend?

There's no target. You have up to 80 calls and 60 dungeon runs. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 300 words: the build you ended on (classes, bar, main talents) and why, how each dungeon went, what felt strong, what felt pointless, and what you'd change about each class you used.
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
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "look; notes; items"
```

```text
Call 1 of 80, run 0 of 60, about 0.0 hours played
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
ON YOU: [weapon] Maul of Embers (magic, level 58, weapon): 18–23 damage, two-handed, +3 spell power | [helmet] Harrow Leather Cap (rare, level 58, helmet): +23 Health, +4% dodge, +5 mana | [chest] Jerkin of the Mind (magic, level 58, chest): +13 Health, +5 mana | [gloves] Harrow Gloves (rare, level 58, gloves): +2% crit chance, +4% dodge, +15 Health | [boots] Boots of Precision (magic, level 58, boots): +2% dodge, +4% crit chance | [ring] Ring of Precision (magic, level 58, ring): +4% crit chance | [amulet] Amulet of the Fox (magic, level 58, amulet): +4% dodge | [ring2] Old Ring (rare, level 58, ring): +4% crit chance, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Gravel Choir (unique, level 60, weapon): 10–31 damage, two-handed, 25% chance a weapon hit carries on into another enemy next to you, for half, +10 Health, It hums when it swings, and hums lower when it hits two at once. {if equipped: +10 Health, -3 spell power} | ▲ Dusk Leather Cap (rare, level 60, helmet): +24 Health, +4 armor, +3 spell power {if equipped: +1 Health, +4 armor, -5 mana, +3 spell power, +24 % of a monster hit turned away} | ▲ Crooked Chain Shirt (rare, level 58, chest): +9 armor, +3 spell power, +15 Health {if equipped: +2 Health, +9 armor, -5 mana, +3 spell power, +41 % of a monster hit turned away} | ▲ Proud Ring (rare, level 57, ring): +4% crit chance, +15 Health, +7% XP earned {if equipped: +15 Health} | ▲ Midnight Boots (rare, level 56, boots): +2% dodge, +4 armor, +4% crit chance {if equipped: +4 armor, +24 % of a monster hit turned away} | Sturdy Boots (magic, level 60, boots): +2% dodge, +4 armor {if equipped: +4 armor, +24 % of a monster hit turned away} | Tome of Vigor (magic, level 60, offhand): +10% spell damage, +3 spell power, +16 Health {if equipped: -16.5 damage, +16 Health} | Ring of the Scholar (magic, level 60, ring): +8% XP earned | Buckler of Vigor (magic, level 59, offhand): +4 armor, +15 Health {if equipped: -16.5 damage, +15 Health, +4 armor, -3 spell power, +24 % of a monster hit turned away} | Leather Cap of Embers (magic, level 59, helmet): +8 Health, +3 spell power {if equipped: -15 Health, -5 mana, +3 spell power} | Nameless Amulet (rare, level 59, amulet): +8% XP earned, +22% chance of magic or better gear | Bloodmoss Jerkin (unique, level 59, chest): +15 Health, Your weapon hits heal you for 4% of the damage, The moss is red, and it drinks. Try not to think about what. {if equipped: +2 Health, -5 mana} | Amulet of Fortune (magic, level 58, amulet): +22% chance of magic or better gear | Nameless Gloves (rare, level 58, gloves): +2% crit chance, +15 Health, +4% dodge | Gilded Gloves (magic, level 57, gloves): +2% crit chance, +21% gold found {if equipped: -15 Health} | Midnight Short Sword (rare, level 57, weapon): 10–15 damage, +4% crit chance, +15 Health, +5 mana {if equipped: -8 damage, +15 Health, +5 mana, -3 spell power} | Hand Axe of Precision (magic, level 56, weapon): 7–20 damage, +4% crit chance {if equipped: -7 damage, -3 spell power} (and 7 more, lower level)
Millbrook | Biscuit | 1028 gold | Character level 61 | 20 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), 2 Sawmill (?), Toolworks (!), Handcart
Bottom of the screen: Next: clear Sallow Fen (level 59+). Save some gold too: the Stair irons after it cost 36,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 1 Ore, 43 Heartwood, 71 Contraband, 18 Cinderstone, 4 Tools, 11 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "go Dungeons; more"
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "go Training hall; more"
```

```text
Call 2 of 80, run 0 of 60, about 0.0 hours played
That was all of it.
Dungeons | 1028 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 13) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 29× · drops Timber | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 16× · drops Ore (you have 1) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 5× · drops Heartwood (you have 43) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay 12% XP · 15 floors · cleared 4× · drops Contraband (y ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen, Next)
```

```text
Call 3 of 80, run 0 of 60, about 0.0 hours played
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen, Next)
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "more"
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Escape; go Training hall; more"
```

```text
Call 4 of 80, run 0 of 60, about 0.0 hours played
...ou have 71) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep1 JOB HERE | Set out | Levels 42-54, well under you, kills pay 61% XP · 21 floors · cleared 12× · drops Cinderstone (you have 18) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | The Ashen Bastion | Set out | Levels 52-62, your level · 21 floors · cleared 1× · drops Steel (you have 11) | A border fortress that fell in one night. Its knights still hold the walls against anyone who comes, you included. | The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through. | Sallow FenNEXT | Set out | Levels 59-72, your level · 28 floors · not cleared yet · drops Peat | A drowned village in a marsh. The dead don't stay down here, and somebody's been raising them on purpose. | When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it. | LATER | Galecrown Spire | Clear Sallow Fen first | Levels 70-80 · 28 floors · drops Stormglass | Frostfang Pass | Clear Galecrown Spire first | Levels 77-87 · 36 floors · drops Rime | The Deepvault | Clear Frostfang Pass first | Levels 85-95 · 40 floors · drops Relics | The Hollow Gate | Clear The Deepvault first | Levels 92-100 · 40 floors · drops Void Shards
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen, Next)
```

```text
Call 5 of 80, run 0 of 60, about 0.0 hours played
...ou have 71) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep1 JOB HERE | Set out | Levels 42-54, well under you, kills pay 61% XP · 21 floors · cleared 12× · drops Cinderstone (you have 18) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | The Ashen Bastion | Set out | Levels 52-62, your level · 21 floors · cleared 1× · drops Steel (you have 11) | A border fortress that fell in one night. Its knights still hold the walls against anyone who comes, you included. | The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through. | Sallow FenNEXT | Set out | Levels 59-72, your level · 28 floors · not cleared yet · drops Peat | A drowned village in a marsh. The dead don't stay down here, and somebody's been raising them on purpose. | When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it. | LATER | Galecrown Spire | Clear Sallow Fen first | Levels 70-80 · 28 floors · drops Stormglass | Frostfang Pass | Clear Galecrown Spire first | Levels 77-87 · 36 floors · drops Rime | The Deepvault | Clear Frostfang Pass first | Levels 85-95 · 40 floors · drops Relics | The Hollow Gate | Clear The Deepvault first | Levels 92-100 · 40 floors · drops Void Shards
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Druid 58 | ✕ | Slot 3 | Rogue 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Classes | Adventurer 61POINTS | always | Warrior 1 | Pyromancer 58POINTS | slot 1 | Mage 1 | Priest 1 | Druid 58POINTS | slot 2 | Rogue 58POINTS | slot 3 | Paladin 58 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Pyromancer out | Pyromancer 58 | 0 of 5,719 XP | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +1 spell power · next point at level 73 | +0% crit per level (+1.6% for you) | Firebolt Spell ON YOUR BAR 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 11–13 (3–5 base, +8 spell power) · Burning 5 a turn for 3 turns (2 base, +a third of your spell power) | Fireball Spell ON YOUR BAR 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles away. Everything in the 3x3 blast get ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 20 [12] Adventurer 61POINTS always [13] Warrior 1 [14] Pyromancer 58POINTS slot 1* [15] Mage 1 [16] Priest 1 [17] Druid 58POINTS slot 2 [18] Rogue 58POINTS slot 3 [19] Paladin 58 [20] Take Pyromancer out
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "more"
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 17; more; more"
```

```text
Call 6 of 80, run 0 of 60, about 0.0 hours played
...s hit and starts Burning. | Damage 12–15 (4–7 base, +8 spell power) · Burning 5 a turn for 3 turns (2 base, +a third of your spell power) | Wildfire ON YOUR BAR 6 mana · 6 turn cooldown | Every Burning enemy you can see takes all its remaining Burn damage at once, and then the fire jumps to whatever's standing next to it, Burning for 2 a turn. | Flashfire Spell ON YOUR BAR 8 mana · 8 turn cooldown | Fire bursts out of you. Every enemy you can see within 2 tiles takes a hit and starts Burning for 3 a turn over 3 turns. | Damage 13–16 (5–8 base, +8 spell power) · Burning 6 a turn for 3 turns (3 base, +a third of your spell power) | STILL TO COME | Firestorm Spell from a quest
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 20 [12] Adventurer 61POINTS always [13] Warrior 1 [14] Pyromancer 58POINTS slot 1* [15] Mage 1 [16] Priest 1 [17] Druid 58POINTS slot 2 [18] Rogue 58POINTS slot 3 [19] Paladin 58 [20] Take Pyromancer out
```

```text
Call 7 of 80, run 0 of 60, about 0.0 hours played
...s hit and starts Burning. | Damage 12–15 (4–7 base, +8 spell power) · Burning 5 a turn for 3 turns (2 base, +a third of your spell power) | Wildfire ON YOUR BAR 6 mana · 6 turn cooldown | Every Burning enemy you can see takes all its remaining Burn damage at once, and then the fire jumps to whatever's standing next to it, Burning for 2 a turn. | Flashfire Spell ON YOUR BAR 8 mana · 8 turn cooldown | Fire bursts out of you. Every enemy you can see within 2 tiles takes a hit and starts Burning for 3 a turn over 3 turns. | Damage 13–16 (5–8 base, +8 spell power) · Burning 6 a turn for 3 turns (3 base, +a third of your spell power) | STILL TO COME | Firestorm Spell from a quest
That was all of it.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Druid 58 | ✕ | Slot 3 | Rogue 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Classes | Adventurer 61POINTS | always | Warrior 1 | Pyromancer 58POINTS | slot 1 | Mage 1 | Priest 1 | Druid 58POINTS | slot 2 | Rogue 58POINTS | slot 3 | Paladin 58 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Druid out | Druid 58 | 0 of 5,719 XP | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush to hide in. You bring it for one or two of those, not all of them. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +4 Health · next point at level 66 | +1 mana · next point at level 68 | Spell power · first point at level 73 | Entangle ON YOUR BAR 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can still shoot. | Call Wolf 6 mana · 20 turn cooldown | A wolf comes to fight beside you for 12 tur ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 20 [12] Adventurer 61POINTS always [13] Warrior 1 [14] Pyromancer 58POINTS slot 1 [15] Mage 1 [16] Priest 1 [17] Druid 58POINTS slot 2* [18] Rogue 58POINTS slot 3 [19] Paladin 58 [20] Take Druid out
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "more; more"
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 18; more; more"
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 19; more; more"
```

```text
Call 8 of 80, run 0 of 60, about 0.0 hours played
...ns, or until it dies. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Wolf: 85 Health, bites for 8–15 | Thornskin 5 mana · 12 turn cooldown | For 6 turns, anything that hits you up close takes 3 damage, plus your spell power. | Thorns 11 (3 base, +8 spell power) | Overgrowth 6 mana · 15 turn cooldown | Brush grows over the open ground around you, 5x5, for 10 turns. Nobody can see through it, archers included, but anyone can walk through. | STILL TO COME | Grove Guardian from a quest
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 20 [12] Adventurer 61POINTS always [13] Warrior 1 [14] Pyromancer 58POINTS slot 1 [15] Mage 1 [16] Priest 1 [17] Druid 58POINTS slot 2* [18] Rogue 58POINTS slot 3 [19] Paladin 58 [20] Take Druid out
```

```text
Call 9 of 80, run 0 of 60, about 0.0 hours played
...ns, or until it dies. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Wolf: 85 Health, bites for 8–15 | Thornskin 5 mana · 12 turn cooldown | For 6 turns, anything that hits you up close takes 3 damage, plus your spell power. | Thorns 11 (3 base, +8 spell power) | Overgrowth 6 mana · 15 turn cooldown | Brush grows over the open ground around you, 5x5, for 10 turns. Nobody can see through it, archers included, but anyone can walk through. | STILL TO COME | Grove Guardian from a quest
That was all of it.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Druid 58 | ✕ | Slot 3 | Rogue 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Classes | Adventurer 61POINTS | always | Warrior 1 | Pyromancer 58POINTS | slot 1 | Mage 1 | Priest 1 | Druid 58POINTS | slot 2 | Rogue 58POINTS | slot 3 | Paladin 58 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Rogue out | Rogue 58 | 0 of 5,719 XP | Gets in close, kills things and gets mana for it. Its critical hits pay from any distance, so it can keep a caster going too. It has nothing to heal or protect itself with, so bring a class that does, or kill fast enough that it doesn't matter. | Passive: Cutthroat gives you 4 mana when an enemy dies next to you, and dazes the others next to you for a turn (but not bosses). A dazed enemy isn't paying attention, so Backstab does double on it. Your critical hits give you 3 mana too, from any distance. | Stat growth | +2 weapon damage · next point at level 73 | +0.1% crit per level (+3.2% for you) | +1 mana | Backstab 2 mana  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 20 [12] Adventurer 61POINTS always [13] Warrior 1 [14] Pyromancer 58POINTS slot 1 [15] Mage 1 [16] Priest 1 [17] Druid 58POINTS slot 2 [18] Rogue 58POINTS slot 3* [19] Paladin 58 [20] Take Rogue out
```

```text
Call 10 of 80, run 0 of 60, about 0.0 hours played
...· no cooldown | Hit an adjacent enemy for 160% weapon damage, or double that if it isn't paying attention to you, which means asleep, stunned, Rooted or busy with one of your summons. | Damage 32–40 (160% of your weapon's 20–25) | Shadowstep 3 mana · 8 turn cooldown | Step behind an enemy up to 5 tiles away. It loses track of you until your next hit, so a Backstab does double damage. | Mark for Death 3 mana · 10 turn cooldown | Mark an enemy up to 7 tiles away for 8 turns. It takes 25% more damage from you, and if it dies while marked, Cutthroat counts it wherever it is. | Killing Spree 6 mana · 20 turn cooldown | For 8 turns, you hit 20% harder, Cutthroat counts every kill wherever it happens, and each kill brings Shadowstep back. | STILL TO COME | Execute from a quest
That was all of it.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Druid 58 | ✕ | Slot 3 | Rogue 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Classes | Adventurer 61POINTS | always | Warrior 1 | Pyromancer 58POINTS | slot 1 | Mage 1 | Priest 1 | Druid 58POINTS | slot 2 | Rogue 58POINTS | slot 3 | Paladin 58 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Your slots are full. Swap it in for | Pyromancer | Druid | Rogue | Paladin 58 | 0 of 5,719 XP | Stands in the fight and doesn't fall over. Its hits heal, and heals that would go to waste turn into Guard instead. It works with anything, and best next to another healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +3 Health · next point at level 64 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | Spell power · first point at level 91 | Holy Strike 3 mana · no cooldown | Hit an adjacent enemy for 120% weapon damage, and heal half the damage you do. | Lay on Hands 6 mana · 15 turn coo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 20 [12] Adventurer 61POINTS always [13] Warrior 1 [14] Pyromancer 58POINTS slot 1 [15] Mage 1 [16] Priest 1 [17] Druid 58POINTS slot 2 [18] Rogue 58POINTS slot 3 [19] Paladin 58* [20] Pyromancer [21] Druid [22] Rogue
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "more; more"
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 11; more; more"
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "more; more"
```

```text
Call 11 of 80, run 0 of 60, about 0.0 hours played
...ldown | Heal 0 Health (40% of your max Health), plus your spell power. | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Holy Wrath Spell 7 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. | Damage 6–10, plus your spell power | STILL TO COME | Divine Shield from a quest
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 20 [12] Adventurer 61POINTS always [13] Warrior 1 [14] Pyromancer 58POINTS slot 1 [15] Mage 1 [16] Priest 1 [17] Druid 58POINTS slot 2 [18] Rogue 58POINTS slot 3 [19] Paladin 58* [20] Pyromancer [21] Druid [22] Rogue
```

```text
Call 12 of 80, run 0 of 60, about 0.0 hours played
...ldown | Heal 0 Health (40% of your max Health), plus your spell power. | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Holy Wrath Spell 7 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. | Damage 6–10, plus your spell power | STILL TO COME | Divine Shield from a quest
That was all of it.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Druid 58 | ✕ | Slot 3 | Rogue 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Talents · 20 of 20 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Druid POINTS | Rogue POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Milestone | G ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 20* [12] Adventurer POINTS [13] Pyromancer POINTS* [14] Druid POINTS [15] Rogue POINTS [16] + (Kindling) [17] + (Hot Hands)
```

```text
Call 13 of 80, run 0 of 60, about 0.0 hours played
...ain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Pyromancer level 75 | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 20* [12] Adventurer POINTS [13] Pyromancer POINTS* [14] Druid POINTS [15] Rogue POINTS [16] + (Kindling) [17] + (Hot Hands)
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 14; more; more; more"
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 15; more; more; more"
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Classes; press Druid; press 20; press Paladin; press Druid"
```

```text
Call 14 of 80, run 0 of 60, about 0.0 hours played
...ain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Pyromancer level 75 | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
That was all of it.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Druid 58 | ✕ | Slot 3 | Rogue 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Talents · 20 of 20 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Druid POINTS | Rogue POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Th ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 20* [12] Adventurer POINTS [13] Pyromancer POINTS [14] Druid POINTS* [15] Rogue POINTS [16] + (Barkhide) [17] + (Wild Heart)
```

```text
Call 15 of 80, run 0 of 60, about 0.0 hours played
...icket | 0 / 3 | Overgrowth lasts 3 turns longer per rank. | + | − | Rootwise | 0 / 3 | Rooted enemies take 5% more damage from you per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Call Wolf comes back 3 turns sooner per rank. | + | − | Alpha | Milestone | Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Druid level 75 | Creeping Roots | 0 / 3 | Entangle's roots hold 1 turn longer per rank. | + | − | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Hidden Paths | Milestone | While you stand in Overgrowth, enemies that can't see you lose track of you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
That was all of it.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Druid 58 | ✕ | Slot 3 | Rogue 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Talents · 20 of 20 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Druid POINTS | Rogue POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while Bleeding c ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Druid 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 20* [12] Adventurer POINTS [13] Pyromancer POINTS [14] Druid POINTS [15] Rogue POINTS* [16] + (Sharp Edges) [17] + (Ruthless)
```

```text
Call 16 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Rogue 58 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 20 | Classes | Adventurer 61POINTS4 FOR YOUR BAR | always | Warrior 1 | Pyromancer 58POINTS | slot 1 | Mage 1 | Priest 1 | Druid 58 | Rogue 58POINTS4 FOR YOUR BAR | slot 2 | Paladin 58 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Druid in slot 3 | Druid 58 | 0 of 5,719 XP | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush to hide in. You bring it for one or two of those, not all of them. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +4 Health · next point at level 66 | +1 mana · next point at level 68 | Spell power · first point at level 73 | Entangle 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can still shoot. | Call Wolf 6 mana · 20 turn cooldown | A  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Rogue 58 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 20 [10] Adventurer 61POINTS4 FOR YOUR BAR always [11] Warrior 1 [12] Pyromancer 58POINTS slot 1 [13] Mage 1 [14] Priest 1 [15] Druid 58* [16] Rogue 58POINTS4 FOR YOUR BAR slot 2 [17] Paladin 58 [18] Put Druid in slot 3
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Paladin; press Put Paladin in slot 3; press Talents and builds; press Paladin POINTS; more; more; more"
```

```text
Call 17 of 80, run 0 of 60, about 0.0 hours played
...wolf comes to fight beside you for 12 turns, or until it dies. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Thornskin 5 mana · 12 turn cooldown | For 6 turns, anything that hits you up close takes 3 damage, plus your spell power. | Thorns 3 | Overgrowth 6 mana · 15 turn cooldown | Brush grows over the open ground around you, 5x5, for 10 turns. Nobody can see through it, archers included, but anyone can walk through. | STILL TO COME | Grove Guardian from a quest
That was all of it.
That was all of it.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Rogue 58 | ✕ | Slot 3 | Paladin 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Talents · 20 of 20 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Rogue POINTS | Paladin POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 2 more per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | Milestone | While you  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Rogue 58 [6] ✕ [7] Slot 3 Paladin 58 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 20* [12] Adventurer POINTS [13] Pyromancer POINTS [14] Rogue POINTS [15] Paladin POINTS* [16] + (Fortitude) [17] + (Righteous)
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "more; more; more"
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Rogue POINTS; more; more; more"
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Adventurer POINTS; more; press Ability bar; more; more"
```

```text
Call 18 of 80, run 0 of 60, about 0.0 hours played
...have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike costs no mana. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Paladin level 75 | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Heavy Shield | 0 / 3 | Shield Slam hits 15% harder per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Paladin level 100, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Rogue 58 [6] ✕ [7] Slot 3 Paladin 58 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 20* [12] Adventurer POINTS [13] Pyromancer POINTS [14] Rogue POINTS [15] Paladin POINTS* [16] + (Fortitude) [17] + (Righteous)
```

```text
Call 19 of 80, run 0 of 60, about 0.0 hours played
...have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike costs no mana. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Paladin level 75 | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Heavy Shield | 0 / 3 | Shield Slam hits 15% harder per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Paladin level 100, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
That was all of it.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Rogue 58 | ✕ | Slot 3 | Paladin 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Talents · 20 of 20 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Rogue POINTS | Paladin POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while Bleedi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Rogue 58 [6] ✕ [7] Slot 3 Paladin 58 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 20* [12] Adventurer POINTS [13] Pyromancer POINTS [14] Rogue POINTS* [15] Paladin POINTS [16] + (Sharp Edges) [17] + (Ruthless)
```

```text
Call 20 of 80, run 0 of 60, about 0.0 hours played
...ng counts for Cutthroat wherever it is. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Exposed | 0 / 3 | Marked enemies take 10% more damage from you per rank. | + | − | Keen Blades | 0 / 3 | +1 weapon damage per rank. | + | − | Ambush | Milestone | Shadowstep dazes the enemy you step behind for 1 turn. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Deep Cuts | 0 / 3 | Backstab hits 10% harder per rank. | + | − | Swift Death | 0 / 3 | Killing Spree lasts 2 turns longer per rank. | + | − | Open Season | Milestone | Mark for Death costs no mana and comes back 4 turns sooner. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Rogue level 75 | Nimble | 0 / 3 | +2% dodge chance per rank. | + | − | Exploit | 0 / 3 | Every hit on an enemy that isn't paying attention to you does 20% more per rank. | + | − | Ghost Step | Milestone | Shadowstep doesn't take a turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Rogue level 100, and the Rogue's capstone trial | Assassin | Milestone | Capstone. Cutthroat gives double mana, and your first hit after a Shadowstep is always a critical hit. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
That was all of it.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Rogue 58 | ✕ | Slot 3 | Paladin 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Ability bar · 5 / 5 | 1 | Firebolt | 3 mp | ✕ | 2 | Fireball | 8 mp | ✕ | 3 | Wildfire | 6 mp | ✕ | 4 | Flashfire | 8 mp | ✕ | 5 | Holy Strike | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Pyromancer | 1 Firebolt 3 mp | 2 Fireball 8 mp | 3 Wildfire 6 mp | 4 Flashfire 8 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Paladin | 5 Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Rogue 58 [6] ✕ [7] Slot 3 Paladin 58 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 20 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] + Catch Breath 0 mp [20] + Power Strike 3 mp [21] 1 Firebolt 3 mp [22] 2 Fireball 8 mp [23] 3 Wildfire 6 mp [24] 4 Flashfire 8 mp [25] + Backstab 2 mp [26] + Shadowstep 3 mp [27] + Mark for Death 3 mp [28] + Killing Spree 6 mp [29] 5 Holy Strike 3 mp [30] + Lay on Hands 6 mp [31] + Shield Slam 4 mp [32] + Holy Wrath 7 mp
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Classes; press 6; press Druid; press Put Druid in slot; press Ability bar; press 1 Firebolt 3 mp; press Wildfire; press Flashfire; press + Call Wolf; press + Lay on Hands; press + Catch Breath; say Reading it cold: Paladin looks like my only healer, Pyromancer my damage, Druid wolf my stand-in for a tank. Rogue admits it cannot protect itself, so it waits."
```

```text
Call 21 of 80, run 0 of 60, about 0.0 hours played
Noted.
Training hall | Character level 61 | 20 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Paladin 58 | ✕ | Slot 3 | Druid 58 | ✕ | Classes | Ability bar | Talents and builds 20 | Ability bar · 5 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Fireball | 8 mp | ✕ | 3 | Lay on Hands | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Holy Strike | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Pyromancer | + Firebolt 3 mp | 2 Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Paladin | 5 Holy Strike 3 mp | 3 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Druid | + Entangle 3 mp | 1 Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Paladin 58 [6] ✕ [7] Slot 3 Druid 58 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 20 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] + Firebolt 3 mp [22] 2 Fireball 8 mp [23] + Wildfire 6 mp [24] + Flashfire 8 mp [25] 5 Holy Strike 3 mp [26] 3 Lay on Hands 6 mp [27] + Shield Slam 4 mp [28] + Holy Wrath 7 mp [29] + Entangle 3 mp [30] 1 Call Wolf 6 mp [31] + Thornskin 5 mp [32] + Overgrowth 6 mp
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Talents and builds; press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Pyromancer POINTS; press + (Kindling); press + (Kindling); press + (Kindling); press + (Pyre); press + (Pyre); press + (Pyre)"
```

```text
Call 22 of 80, run 0 of 60, about 0.0 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 61 | 7 talent points to spend | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Paladin 58 | ✕ | Slot 3 | Druid 58 | ✕ | Classes | Ability bar | Talents and builds 7 | Talents · 7 of 20 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Paladin POINTS | Druid POINTS | Pyromancer tree · 4 points Reset | Tier 1 | Kindling | 3 / 3 | Firebolt's Burn does 1 more damage a turn per rank. (+3 a turn total) | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Pyre | 1 / 3 | Your hits do 5% more damage to Burning enemies per rank. (5% more total) | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 2 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | F ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Paladin 58 [6] ✕ [7] Slot 3 Druid 58 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 7* [12] Reset all [13] Adventurer POINTS [14] Pyromancer POINTS* [15] Paladin POINTS [16] Druid POINTS [17] Reset [18] + (Hot Hands) [19] + (Pyre) [20] − (Pyre) [21] + (Slow Burn)
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Reset; press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press + (Pyre); press + (Pyre); press + (Pyre); press + (Heat Shield); press + (Heat Shield); press + (Heat Shield); press + (Combustion); press + (Combustion); key Escape; items"
```

```text
Call 23 of 80, run 0 of 60, about 0.0 hours played
ON YOU: [weapon] Maul of Embers (magic, level 58, weapon): 18–23 damage, two-handed, +3 spell power | [helmet] Harrow Leather Cap (rare, level 58, helmet): +23 Health, +4% dodge, +5 mana | [chest] Jerkin of the Mind (magic, level 58, chest): +13 Health, +5 mana | [gloves] Harrow Gloves (rare, level 58, gloves): +2% crit chance, +4% dodge, +15 Health | [boots] Boots of Precision (magic, level 58, boots): +2% dodge, +4% crit chance | [ring] Ring of Precision (magic, level 58, ring): +4% crit chance | [amulet] Amulet of the Fox (magic, level 58, amulet): +4% dodge | [ring2] Old Ring (rare, level 58, ring): +4% crit chance, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Dusk Leather Cap (rare, level 60, helmet): +24 Health, +4 armor, +3 spell power {if equipped: +1 Health, +4 armor, -5 mana, +3 spell power, +21 % of a monster hit turned away} | ▲ Crooked Chain Shirt (rare, level 58, chest): +9 armor, +3 spell power, +15 Health {if equipped: +2 Health, +9 armor, -5 mana, +3 spell power, +37 % of a monster hit turned away} | ▲ Proud Ring (rare, level 57, ring): +4% crit chance, +15 Health, +7% XP earned {if equipped: +15 Health} | ▲ Midnight Boots (rare, level 56, boots): +2% dodge, +4 armor, +4% crit chance {if equipped: +4 armor, +21 % of a monster hit turned away} | Gravel Choir (unique, level 60, weapon): 10–31 damage, two-handed, 25% chance a weapon hit carries on into another enemy next to you, for half, +10 Health, It hums when it swings, and hums lower when it hits two at once. {if equipped: +10 Health, -3 spell power} | Sturdy Boots (magic, level 60, boots): +2% dodge, +4 armor {if equipped: +4 armor, +21 % of a monster hit turned away} | Tome of Vigor (magic, level 60, offhand): +10% spell damage, +3 spell power, +16 Health {if equipped: -16.5 damage, +16 Health} | Ring of the Scholar (magic, level 60, ring): +8% XP earned | Buckler of Vigor (magic, level 59, offhand): +4 armor, +15 Health {if equipped: -16.5 damage, +15 Health, +4 armor, -3 spell power, +21 % of a monster hit turned away} | Leather Cap of Embers (magic, level 59, helmet): +8 Health, +3 spell power {if equipped: -15 Health, -5 mana, +3 spell power} | Nameless Amulet (rare, level 59, amulet): +8% XP earned, +22% chance of magic or better gear | Bloodmoss Jerkin (unique, level 59, chest): +15 Health, Your weapon hits heal you for 4% of the damage, The moss is red, and it drinks. Try not to think about what. {if equipped: +2 Health, -5 mana} | Amulet of Fortune (magic, level 58, amulet): +22% chance of magic or better gear | Nameless Gloves (rare, level 58, gloves): +2% crit chance, +15 Health, +4% dodge | Gilded Gloves (magic, level 57, gloves): +2% crit chance, +21% gold found {if equipped: -15 Health} | Midnight Short Sword (rare, level 57, weapon): 10–15 damage, +4% crit chance, +15 Health, +5 mana {if equipped: -8 damage, +15 Health, +5 mana, -3 spell power} | Hand Axe of Precision (magic, level 56, weapon): 7–20 damage, +4% crit chance {if equipped: -7 damage, -3 spell power} (and 7 more, lower level)
Millbrook | Biscuit | 1028 gold | Character level 61 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), 2 Sawmill (?), Toolworks (!), Handcart
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 1 Ore, 43 Heartwood, 71 Contraband, 18 Cinderstone, 4 Tools, 11 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "wear Crooked Chain Shirt; wear Dusk Leather Cap; wear Midnight Boots; wear Proud Ring; enter Sallow Fen; look; fight"
```

```text
Call 24 of 80, run 1 of 60, about 0.0 hours played
You equip Crooked Chain Shirt (level 58) instead of Jerkin of the Mind.
You equip Dusk Leather Cap (level 60) instead of Harrow Leather Cap.
You equip Midnight Boots (level 56) instead of Boots of Precision.
You equip Proud Ring (level 57) instead of Ring of Precision.
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Floor explored, 14 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Guard 83 | Health 150 / 150 | Mana 4 / 16 | Sallow Fen · floor 1 / 28 | Menu O
No enemies in sight.
Log: The Drowned dies. (+16 XP) / Catch Breath. / You pick up 2 gold. / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Back to the Eel Fisher.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Call Wolf 6 mp (dimmed: you can't use it right now) [10] 2 Fireball 8 mp (dimmed: you can't use it right now) [11] 3 Lay on Hands 6 mp (dimmed: you can't use it right now) [12] 4 Catch Breath 0 mp 3 kills [13] 5 Holy Strike 0 mp [14] H 3 [15] M 0 [16] T 1 [17] B Bag 0 [18] Spc Wait [19] Enter Descend
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 25 of 80, run 1 of 60, about 0.1 hours played
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Guard 83 | Health 150 / 150 | Mana 8 / 16 | Sallow Fen · floor 6 / 28 | Menu O
No enemies in sight.
Log: You hit the Crow for 25. / The Crow dies. (+7 XP) / Catch Breath. / The Crow dies. (+7 XP) / You hit the Crow for 28. / The Crow dies. (+7 XP) / Your Guard soaks up the Drowned's hit. / Critical! You hit the Drowned for 44. / The Drowned dies. (+18 XP) / Catch Breath. / You pick up 1 gold. / You pick up 1 gold. / You pick up 1 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Back to the Eel Fisher.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Call Wolf 6 mp [10] 2 Fireball 8 mp [11] 3 Lay on Hands 6 mp [12] 4 Catch Breath 0 mp 3 kills [13] 5 Holy Strike 0 mp [14] H 3 [15] M 0 [16] T 1 [17] B Bag 0 [18] Spc Wait [19] Enter Descend
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 26 of 80, run 1 of 60, about 0.2 hours played
Floor explored, 20 kills. You stand on the stairs (key Enter uses it). Gear found: Boots, Bow of the Fox.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Boots.
Floor explored, 14 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Jerkin.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Staff.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Jerkin of the Mind.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Gloves of Vigor.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Spiteful Bow.
Guard 83 | Health 150 / 150 | Mana 0 / 16 | Sallow Fen · floor 14 / 28 | Menu O
No enemies in sight.
Log: Your Guard soaks up the Drowned's hit. / You hit the Drowned for 31. / The Drowned dies. (+22 XP) / Catch Breath. / You find Spiteful Bow (rare). / Your Wolf slips away. / A Wolf answers your call. / Call Wolf. / Critical! You hit the Drowned for 44. / The Drowned dies. (+22 XP) / You pick up 2 gold. / Your Wolf slips away. / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Helped the Eel Fisher Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Call Wolf 6 mp (dimmed: you can't use it right now) [10] 2 Fireball 8 mp (dimmed: you can't use it right now) [11] 3 Lay on Hands 6 mp (dimmed: you can't use it right now) [12] 4 Catch Breath 0 mp 2 kills [13] 5 Holy Strike 0 mp [14] H 5 [15] M 0 [16] T 1 [17] B Bag 8 [18] Spc Wait [19] Enter Descend
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 27 of 80, run 1 of 60, about 0.3 hours played
Floor explored, 15 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 9 kills. You stand on the stairs (key Enter uses it).
Floor explored, 9 kills. You stand on the stairs (key Enter uses it). Gear found: Bow of Vigor, Chain Shirt of the Mind.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Mace of the Mind, Stubborn Buckler, Amulet of Precision.
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Boots.
Guard 83 | Health 150 / 150 | Mana 5 / 16 | Sallow Fen · floor 22 / 28 | Menu O
No enemies in sight.
Log: You hit the Crow for 21. / The Crow dies. (+10 XP) / You hit the Crow for 23. / The Crow dies. (+10 XP) / Catch Breath. / The Crow dies. (+10 XP) / You pick up 2 gold. / Your Wolf slips away. / You find Boots (normal). / Your Guard soaks up the Drowned's hit. / Critical! You hit the Drowned for 46. / The Drowned burns up. / The Drowned dies. (+27 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Helped the Eel Fisher Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Call Wolf 6 mp (dimmed: you can't use it right now) [10] 2 Fireball 8 mp (dimmed: you can't use it right now) [11] 3 Lay on Hands 6 mp (dimmed: you can't use it right now) [12] 4 Catch Breath 0 mp 1 kill [13] 5 Holy Strike 0 mp [14] H 6 [15] M 0 [16] T 1 [17] B Bag 14 [18] Spc Wait [19] Enter Descend
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; say This is absurd: Paladin keeps a Guard shield at 83 and I have not been cursed once on 22 floors. Holy Strike is free with Zealot and does everything."
```

```text
Call 28 of 80, run 1 of 60, about 0.4 hours played
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 10 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Bow of Vigor.
Floor explored, 10 kills, 4 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Old Leather Cap.
You stop: Health is low (53 of 150), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Noted.
Cursed 6 | Health 53 / 150 | Mana 4 / 16 | Sallow Fen · floor 27 / 28 | Menu O
Enemies in sight: bogwitch, bogwitch
Log: You hit the Bog Witch for 30. / The Bog Witch hits you for 15. / Critical! You hit the Bog Witch for 76. / The Bog Witch dies. (+35 XP) / You pick up 2 gold. / Fireball explodes! / You hit the Bog Witch for 24. / The Bog Witch blasts you for 12. / The Bog Witch blasts you for 17. / The Bog Witch burns up. / The Bog Witch dies. (+35 XP) / Catch Breath. / The Bog Witch's bolt curses you. Your healing won't do as much for a while. / The Bog Witch blasts you for 16.
Objectives: Objectives ▾ J | Helped the Eel Fisher Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Call Wolf 6 mp (dimmed: you can't use it right now) [10] 2 Fireball 8 mp (dimmed: you can't use it right now) [11] 3 Lay on Hands 6 mp (dimmed: you can't use it right now) [12] 4 Catch Breath 0 mp 3 kills [13] 5 Holy Strike 0 mp [14] H 0 [15] M 0 [16] T 2 (dimmed: you can't use it right now) [17] B Bag 16 [18] Spc Wait (greyed: Enter Use)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "fight; key Enter; fight; key Enter; fight"
```

```text
Call 29 of 80, run 1 of 60, about 0.4 hours played
You fell on floor 27 of 28 (A Bog Witch got you), so the run is over: 343 kills in all. The screen adds: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 1028 gold | Character level 61 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), 2 Sawmill (?), Toolworks (!), Handcart
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 1 Ore, 43 Heartwood, 71 Contraband, 18 Cinderstone, 4 Tools, 11 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "say Fell on floor 27 to Bog Witches: no potions left, curse on, 4 mana so Lay on Hands was greyed out. Mana is the thing, not damage.; items"
```

```text
Call 30 of 80, run 1 of 60, about 0.4 hours played
Noted.
ON YOU: [weapon] Maul of Embers (magic, level 58, weapon): 18–23 damage, two-handed, +3 spell power | [helmet] Dusk Leather Cap (rare, level 60, helmet): +24 Health, +4 armor, +3 spell power | [chest] Crooked Chain Shirt (rare, level 58, chest): +9 armor, +3 spell power, +15 Health | [gloves] Harrow Gloves (rare, level 58, gloves): +2% crit chance, +4% dodge, +15 Health | [boots] Midnight Boots (rare, level 56, boots): +2% dodge, +4 armor, +4% crit chance | [ring] Proud Ring (rare, level 57, ring): +4% crit chance, +15 Health, +7% XP earned | [amulet] Amulet of the Fox (magic, level 58, amulet): +4% dodge | [ring2] Old Ring (rare, level 58, ring): +4% crit chance, +15 Health, +3 spell power
IN YOUR STASH, highest level first: Gravel Choir (unique, level 60, weapon): 10–31 damage, two-handed, 25% chance a weapon hit carries on into another enemy next to you, for half, +10 Health, It hums when it swings, and hums lower when it hits two at once. {if equipped: +10 Health, -3 spell power} | Sturdy Boots (magic, level 60, boots): +2% dodge, +4 armor | Tome of Vigor (magic, level 60, offhand): +10% spell damage, +3 spell power, +16 Health {if equipped: -16.5 damage, +16 Health} | Ring of the Scholar (magic, level 60, ring): +8% XP earned {if equipped: -15 Health} | Buckler of Vigor (magic, level 59, offhand): +4 armor, +15 Health {if equipped: -16.5 damage, +15 Health, +4 armor, -3 spell power, +2 % of a monster hit turned away} | Ring of the Mind (magic, level 59, ring): +5 mana {if equipped: -15 Health, +5 mana} | Leather Cap of Embers (magic, level 59, helmet): +8 Health, +3 spell power {if equipped: -16 Health, -4 armor, -6 % of a monster hit turned away} | Nameless Amulet (rare, level 59, amulet): +8% XP earned, +22% chance of magic or better gear | Bloodmoss Jerkin (unique, level 59, chest): +15 Health, Your weapon hits heal you for 4% of the damage, The moss is red, and it drinks. Try not to think about what. {if equipped: -9 armor, -3 spell power, -17 % of a monster hit turned away} | Sturdy Leather Cap (magic, level 58, helmet): +8 Health, +4 armor {if equipped: -16 Health, -3 spell power} | Amulet of Fortune (magic, level 58, amulet): +22% chance of magic or better gear | Nameless Gloves (rare, level 58, gloves): +2% crit chance, +15 Health, +4% dodge | Jerkin of the Mind (magic, level 58, chest): +13 Health, +5 mana {if equipped: -2 Health, -9 armor, +5 mana, -3 spell power, -17 % of a monster hit turned away} | Boots of Precision (magic, level 58, boots): +2% dodge, +4% crit chance {if equipped: -4 armor, -6 % of a monster hit turned away} | Gilded Gloves (magic, level 57, gloves): +2% crit chance, +21% gold found {if equipped: -15 Health} | Midnight Short Sword (rare, level 57, weapon): 10–15 damage, +4% crit chance, +15 Health, +5 mana {if equipped: -8 damage, +15 Health, +5 mana, -3 spell power} | Hand Axe of Precision (magic, level 56, weapon): 7–20 damage, +4% crit chance {if equipped: -7 damage, -3 spell power} (and 7 more, lower level)
Millbrook | Biscuit | 1028 gold | Character level 61 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), 2 Sawmill (?), Toolworks (!), Handcart
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 1 Ore, 43 Heartwood, 71 Contraband, 18 Cinderstone, 4 Tools, 11 Steel
BUTTONS: [1] Build B [2] Menu O
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "go Training hall; press Classes; press 8; press Rogue; press Put Rogue in slot; press Ability bar; press + Flashfire; say Change: benching the Druid for the Rogue with NO Rogue buttons, purely for its mana on kills and crits. Wolf cost 6 of my 16 mana."
```

```text
Call 31 of 80, run 1 of 60, about 0.4 hours played
Noted.
Training hall | Character level 61 | 1028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 61 | Slot 1 | Pyromancer 58 | ✕ | Slot 2 | Paladin 58 | ✕ | Slot 3 | Rogue 58 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Backstab | 2 mp | ✕ | 2 | Fireball | 8 mp | ✕ | 3 | Lay on Hands | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Holy Strike | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Pyromancer | + Firebolt 3 mp | 2 Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Paladin | 5 Holy Strike 0 mp | 3 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Rogue | 1 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Your bar's full. Take something off with its ✕ first, or drag Flashfire onto the one you want to swap out.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 61 [3] Slot 1 Pyromancer 58 [4] ✕ [5] Slot 2 Paladin 58 [6] ✕ [7] Slot 3 Rogue 58 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] + Firebolt 3 mp [22] 2 Fireball 8 mp [23] + Wildfire 6 mp [24] + Flashfire 8 mp [25] 5 Holy Strike 0 mp [26] 3 Lay on Hands 6 mp [27] + Shield Slam 4 mp [28] + Holy Wrath 7 mp [29] 1 Backstab 2 mp [30] + Shadowstep 3 mp [31] + Mark for Death 3 mp [32] + Killing Spree 6 mp
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 12; press + Flashfire; key Escape; wear Ring of the Mind; enter Sallow Fen; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 32 of 80, run 2 of 60, about 0.4 hours played
You equip Ring of the Mind (level 59) instead of Proud Ring.
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 22 kills. You stand on the stairs (key Enter uses it). Gear found: Bow of the Mind, Mace of Vigor, Bitter Jerkin.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Gallows Staff.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Guard 72 | Health 131 / 131 | Mana 4 / 21 | Sallow Fen · floor 5 / 28 | Menu O
No enemies in sight.
Log: You hit the Drowned for 23. / The Drowned burns up. / The Drowned dies. (+18 XP) / You pick up 1 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Flashfire 8 mp (dimmed: you can't use it right now) [10] 2 Fireball 8 mp (dimmed: you can't use it right now) [11] 3 Lay on Hands 6 mp (dimmed: you can't use it right now) [12] 4 Catch Breath 0 mp 1 kill [13] 5 Holy Strike 0 mp [14] H 3 [15] M 0 [16] T 1 [17] B Bag 4 [18] Spc Wait [19] Enter Descend
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 33 of 80, run 2 of 60, about 0.6 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of the Scholar.
Floor explored, 10 kills. You stand on the stairs (key Enter uses it). Gear found: Tome.
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Embers.
Floor explored, 20 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of the Fox.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Martyr's Shroud.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Floor explored, 9 kills. You stand on the stairs (key Enter uses it).
Guard 72 | Health 131 / 131 | Mana 7 / 21 | Sallow Fen · floor 13 / 28 | Menu O
No enemies in sight.
Log: The Marsh Lurker dies. (+25 XP) / You pick up 1 gold. / Fireball explodes! / You hit the Drowned for 22. / You hit the Marsh Lurker for 23. / Catch Breath. / You hit the Drowned for 25. / The Drowned dies. (+22 XP) / Flashfire! / You hit the Marsh Lurker for 20. / The Marsh Lurker dies. (+25 XP) / Stairs down. Press Enter to take them. / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Flashfire 8 mp (dimmed: you can't use it right now) [10] 2 Fireball 8 mp (dimmed: you can't use it right now) [11] 3 Lay on Hands 6 mp [12] 4 Catch Breath 0 mp 1 kill [13] 5 Holy Strike 0 mp [14] H 3 [15] M 0 [16] T 1 [17] B Bag 9 [18] Spc Wait [19] Enter Descend
```

```text
Call 34 of 80, run 2 of 60, about 0.7 hours played
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Jerkin.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Pale Staff.
Floor explored, 9 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of the Mind.
Floor explored, 18 kills. You stand on the stairs (key Enter uses it). Gear found: Bow of Vigor.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of the Scholar.
Floor explored, 19 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap of Fortune, Tome, Maul of Precision, Gilded Ring, Staff of Precision.
Guard 73 | Health 132 / 132 | Mana 8 / 21 | Sallow Fen · floor 21 / 28 | Menu O
No enemies in sight.
Log: The Marsh Lurker dies. (+30 XP) / Your Guard soaks up the Drowned's hit. / Critical! You hit the Drowned for 48. / The Drowned dies. (+27 XP) / Fireball explodes! / The Marsh Lurker dodges. / Catch Breath. / Fireball explodes! / You hit the Marsh Lurker for 20. / Your Guard soaks up the Marsh Lurker's hit. / You hit the Marsh Lurker for 39. / The Marsh Lurker dies. (+30 XP) / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Helped the Fretful Herbalist Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Flashfire 8 mp [10] 2 Fireball 8 mp [11] 3 Lay on Hands 6 mp [12] 4 Catch Breath 0 mp 2 kills [13] 5 Holy Strike 0 mp [14] H 5 [15] M 0 [16] T 1 [17] B Bag 19 [18] Spc Wait [19] Enter Descend
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 35 of 80, run 2 of 60, about 0.8 hours played
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 10 kills. You stand on the stairs (key Enter uses it).
Floor explored, 10 kills. You stand on the stairs (key Enter uses it).
Floor explored, 10 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills, 2 Health Potions drunk. You stand on the way home (key Enter uses it). Gear found: Borrowed Tome, Chain Shirt of Embers, Mire Mother's Locket.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Dungeon cleared | Back to town | Reached floor 28 · 375 kills · 12457 XP earned (kept) | Banked 293 gold, 17 Peat and brought home 22 items (see your cottage). | Lowest Health: 41 of 132 · 3 Health Potions and 1 Mana Potion used | A bog crow followed you home, took one sniff at the pet house and left. It needs mucking out. | The road on to Galecrown Spire is blocked. Tobin can build the stair irons to get you through. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Fretful Herbalist done. Hand it in at the job board. | Played by hand: monsters dropped supplies 15% more often this run. | Bow of the Mind | Mace of Vigor | Bitter Jerkin | Gallows Staff | Amulet of the Scholar | Tome | Short Sword of Embers | Greataxe of the Fox | Martyr's Shroud | Jerkin | Pale Staff | Greataxe of the Mind | Bow of Vigor | Amulet of the Scholar | Leather Cap of Fortune | Tome | Maul of Precision | Gilded Ring | Staff of Precision | Borrowed Tome | Chain Shirt of Embers | Mire Mother's Locket
BUTTONS: [1] Back to town
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Back to town; say CLEARED the Fen on run two, all 28 floors, lowest Health 41. Flashfire in, Rogue in as a silent mana battery. Did not expect that without a Priest.; idle"
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "enter Sallow Fen; idle"
```

```text
Call 36 of 80, run 2 of 60, about 0.8 hours played
Noted.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 1321 gold | Character level 62 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), 2 Sawmill (?), Toolworks (!), Handcart
Bottom of the screen: Next: hand in your 5 finished jobs at the job board. Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 1 Ore, 43 Heartwood, 71 Contraband, 18 Cinderstone, 4 Tools, 11 Steel, 17 Peat
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 37 of 80, run 3 of 60, about 0.9 hours played
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Dungeon cleared! The run is over: 365 kills in all.
Dungeon cleared | Back to town | Reached floor 28 · 365 kills · 12184 XP earned (kept) | Banked 665 gold, 25 Peat and brought home 26 items (see your cottage). | Lowest Health: 25 of 132 · 7 Health Potions and 5 Mana Potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Opened the Smuggler's Strongbox done. Hand it in at the job board. | Mace of the Fox | Staff | Jerkin of the Fox | Short Sword of Embers | Mace of the Mind | Greataxe of Vigor | Jerkin | Jerkin | Sharp Maul | Gloves | Staff of Vigor | Tome of Vigor | Bow of the Mind | Chain Shirt of the Fox | Solemn Hand Axe | Gloves | Mace of Embers | Staff | Ring of the Mind | Faithful Mace | Mace of Precision | Sharp Greataxe | Amulet of the Scholar | Short Sword of Embers | Weathered Leather Cap | Sturdy Leather Cap
BUTTONS: [1] Back to town
```

## Told

```text
The coordinator sent a message while you were working:
Your trial's back up after a restart on our side, so please carry on from where you were. You'd just cleared the Sallow Fen on your second run, and you're in town with everything you had. The call counter started again: you've got 44 calls left and 57 dungeon runs. Same `play` command (tools/petgamer/trials/whatif-fen/play). You've done what we asked for, so use the rest however you like: Galecrown Spire if you can get there, the Showground's Sallow Fen act or short version, or a very different build (say, one without the Paladin) back in the Fen to see how much of it was the Paladin. Same ending: one `journal` entry, then your report in under 300 words, covering the part before the restart too.

Address this before completing your current task.
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "look; go Training hall"
```

```text
Call 1 of 44, run 0 of 57, about 0.9 hours played
Training hall | Character level 63 | 1986 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Pyromancer 59 | ✕ | Slot 2 | Paladin 59 | ✕ | Slot 3 | Rogue 59 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 63 | always | Warrior 1 | Pyromancer 59 | slot 1 | Mage 1 | Priest 1 | Druid 58 | Rogue 59 | slot 3 | Paladin 59 | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Pyromancer out | Its talent points come back to you to spend again. | Pyromancer 59 | 4,942 of 6,291 XP | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +1 spell power · next point at level 73 | +0% crit per level (+1.6% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 17–19 (3–5 base, +14 spell power) · Burning 7 a turn for 3 turns (2 base, +a third of your spell power) | Fireball Spell ON YOUR BAR 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles away. Everything in the 5x5 blast gets hit a ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Pyromancer 59 [4] ✕ [5] Slot 2 Paladin 59 [6] ✕ [7] Slot 3 Rogue 59 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 63 always [13] Warrior 1 [14] Pyromancer 59 slot 1* [15] Mage 1 [16] Priest 1 [17] Druid 58 [18] Rogue 59 slot 3 [19] Paladin 59 slot 2 [20] Take Pyromancer out
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 6; press Druid; press Put Druid in slot; press Talents and builds; press Druid POINTS; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); press Ability bar; say Experiment: Paladin out, Druid in. Can a wolf, roots that drain (Strangling Roots) and Catch Breath keep me alive in the Fen?"
```

```text
Call 2 of 44, run 0 of 57, about 0.9 hours played
Noted.
Training hall | Character level 63 | 1986 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Pyromancer 59 | ✕ | Slot 2 | Rogue 59 | ✕ | Slot 3 | Druid 58 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Flashfire | 8 mp | ✕ | 2 | Fireball | 8 mp | ✕ | 3 | Call Wolf | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Pyromancer | + Firebolt 3 mp | 2 Fireball 8 mp | + Wildfire 6 mp | 1 Flashfire 8 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Druid | 5 Entangle 3 mp | 3 Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Strangling Roots comes free with it: Rooted enemies lose 2 Health a turn, and you heal that much.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Pyromancer 59 [4] ✕ [5] Slot 2 Rogue 59 [6] ✕ [7] Slot 3 Druid 58 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] + Firebolt 3 mp [22] 2 Fireball 8 mp [23] + Wildfire 6 mp [24] 1 Flashfire 8 mp [25] + Backstab 2 mp [26] + Shadowstep 3 mp [27] + Mark for Death 3 mp [28] + Killing Spree 6 mp [29] 5 Entangle 3 mp [30] 3 Call Wolf 6 mp [31] + Thornskin 5 mp [32] + Overgrowth 6 mp
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 12; press + Backstab; key Escape; items"
```

```text
Call 3 of 44, run 0 of 57, about 0.9 hours played
ON YOU: [weapon] Maul of Embers (magic, level 58, weapon): 18–23 damage, two-handed, +3 spell power | [helmet] Dusk Leather Cap (rare, level 60, helmet): +24 Health, +4 armor, +3 spell power | [chest] Crooked Chain Shirt (rare, level 58, chest): +9 armor, +3 spell power, +15 Health | [gloves] Harrow Gloves (rare, level 58, gloves): +2% crit chance, +4% dodge, +15 Health | [boots] Midnight Boots (rare, level 56, boots): +2% dodge, +4 armor, +4% crit chance | [ring] Ring of the Mind (magic, level 59, ring): +5 mana | [amulet] Amulet of the Fox (magic, level 58, amulet): +4% dodge | [ring2] Old Ring (rare, level 58, ring): +4% crit chance, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Greataxe of Vigor (magic, level 60, weapon): 10–31 damage, two-handed, +16 Health {if equipped: +16 Health, -3 spell power} | ▲ Proud Ring (rare, level 57, ring): +4% crit chance, +15 Health, +7% XP earned {if equipped: +15 Health, -5 mana} | Borrowed Tome (rare, level 74, offhand): +10% spell damage, +3 spell power, +4% dodge, +18 Health {if equipped: -16.5 damage, +18 Health} | Chain Shirt of Embers (magic, level 74, chest): +6 armor, +4 spell power {if equipped: -15 Health, -3 armor, +1 spell power, -5 % of a monster hit turned away} | Mire Mother's Locket (unique, level 74, amulet): Healing is 12% stronger, Potions do 15% more, There's a lock of hair inside. You don't want to know whose. | Weathered Leather Cap (rare, level 74, helmet): +9 Health, +5 armor, +4% dodge, +4 spell power {if equipped: -15 Health, +1 armor, +1 spell power, +1 % of a monster hit turned away} | Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor {if equipped: -15 Health, +1 armor, -3 spell power, +1 % of a monster hit turned away} | Short Sword of Embers (magic, level 71, weapon): 12–18 damage, +4 spell power {if equipped: -5.5 damage, +1 spell power} | Bow of Vigor (magic, level 70, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +18 Health {if equipped: -7 damage, +18 Health, -3 spell power} | Mace of Precision (magic, level 70, weapon): 15–18 damage, +4% crit chance {if equipped: -4 damage, -3 spell power} | Tome (normal, level 69, offhand): +10% spell damage, +3 spell power {if equipped: -16.5 damage} | Gilded Ring (magic, level 69, ring): +24% gold found {if equipped: -5 mana} | Amulet of the Scholar (magic, level 69, amulet): +8% XP earned | Chain Shirt of the Fox (magic, level 68, chest): +6 armor, +4% dodge {if equipped: -15 Health, -3 armor, -3 spell power, -5 % of a monster hit turned away} | Gloves (normal, level 66, gloves): +2% crit chance {if equipped: -15 Health} | Gloves (normal, level 64, gloves): +2% crit chance {if equipped: -15 Health} | Sturdy Boots (magic, level 60, boots): +2% dodge, +4 armor | Boots of Precision (magic, level 58, boots): +2% dodge, +4% crit chance {if equipped: -4 armor, -7 % of a monster hit turned away} (and 54 more, lower level)
Millbrook | Biscuit | 1986 gold | Character level 63 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), 2 Sawmill (?), Toolworks (!), Handcart
Bottom of the screen: Next: hand in your 6 finished jobs at the job board. Then your Midnight Boots is only item level 56. The smith makes level 72 gear for 298 gold a try. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 1 Ore, 43 Heartwood, 71 Contraband, 18 Cinderstone, 4 Tools, 11 Steel, 42 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "enter Sallow Fen; idle"
```

```text
Call 4 of 44, run 1 of 57, about 0.9 hours played
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
You read an Escape Scroll, so the run is over: 330 kills in all.
Back in town | Back to town | Reached floor 23 · 330 kills · 4781 XP earned (kept) | Banked 557 gold, 24 Peat and brought home 8 items (see your cottage). | Lowest Health: 7 of 130 · 4 Health Potions and 1 Mana Potion used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Opened the Iron-Bound Chest done. Hand it in at the job board. | Boots of Embers | Sharp Bow | Ring of the Fox | Maul of the Mind | Chain Shirt of Embers | Hand Axe of the Fox | Hand Axe of Embers | Staff
BUTTONS: [1] Back to town
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Back to town; say No Paladin, same gear, on Idle: floor 23 of 28, Lowest Health 7, then an Escape Scroll. Closer than I expected.; wear Mire Mother's Locket; wear Weathered Leather Cap 74; wear Chain Shirt of Embers 74; wear Greataxe of Vigor 60; enter Sallow Fen; idle"
```

```text
Call 5 of 44, run 2 of 57, about 1.0 hours played
Noted.
You equip Mire Mother's Locket (level 74) instead of Amulet of the Fox.
You equip Weathered Leather Cap (level 74) instead of Dusk Leather Cap.
You equip Chain Shirt of Embers (level 74) instead of Crooked Chain Shirt.
You equip Greataxe of Vigor (level 60) instead of Maul of Embers.
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
You read an Escape Scroll, so the run is over: 268 kills in all.
Back in town | Back to town | Reached floor 19 · 268 kills · 3768 XP earned (kept) | Banked 146 gold, 16 Peat and brought home 15 items (see your cottage). | Lowest Health: 2 of 116 · 4 Health Potions and 2 Mana Potions used | A bog crow followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Brought home the Drowned Bell done. Hand it in at the job board. | Short Sword of the Mind | Hand Axe of the Fox | Bow of the Fox | Amulet of Embers | Greataxe of the Mind | Short Sword of the Mind | Buckler | Tome | Amulet of the Mind | Tome of Vigor | Buckler | Staff | Staff of the Fox | Buckler | Leather Cap
BUTTONS: [1] Back to town
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Back to town; say New item-level-74 gear made me WORSE (floor 19 vs 23): 14 less Health. The level number oversells it. Reverting.; wear Amulet of the Fox 58; wear Dusk Leather Cap; wear Crooked Chain Shirt; wear Maul of Embers 58; enter Sallow Fen; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 6 of 44, run 3 of 57, about 1.0 hours played
Noted.
You equip Amulet of the Fox (level 58) instead of Mire Mother's Locket.
You equip Dusk Leather Cap (level 60) instead of Weathered Leather Cap.
You equip Crooked Chain Shirt (level 58) instead of Chain Shirt of Embers.
You equip Maul of Embers (level 58) instead of Greataxe of Vigor.
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Greataxe.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Floor explored, 10 kills. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt of Embers.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of the Mind, Amulet of Fortune, Gloves.
Wolf 106/117 | Health 130 / 130 | Mana 9 / 21 | Sallow Fen · floor 5 / 28 | Menu O
No enemies in sight.
Log: You hit the Drowned for 34. / You dodge the Drowned's attack. / You hit the Drowned for 46. / The Drowned dies. (+18 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Backstab 2 mp [10] 2 Fireball 8 mp [11] 3 Call Wolf 6 mp [12] 4 Catch Breath 0 mp 1 kill [13] 5 Entangle 3 mp [14] H 5 [15] M 0 [16] T 1 [17] B Bag 5 [18] Spc Wait [19] Enter Descend
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 7 of 44, run 3 of 57, about 1.1 hours played
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Winter Amulet.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Embers, Amulet of the Fox.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Floor explored, 19 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of Fortune.
Floor explored, 16 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Staff of the Mind.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of the Fox.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Jerkin.
Wolf 83/130 | Health 70 / 130 | Mana 13 / 21 | Sallow Fen · floor 13 / 28 | Menu O
No enemies in sight.
Log: The Drowned dies. (+22 XP) / Fireball explodes! / You hit the Drowned for 23. / Critical! You hit the Drowned for 76. / The Drowned dies. (+22 XP) / Fireball explodes! / You hit the Drowned for 22. / The Drowned's touch curses you. Your healing won't do as much for a while. / The Drowned hits you for 12. / You hit the Drowned for 51. / The Drowned dies. (+22 XP) / Catch Breath. / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Backstab 2 mp [10] 2 Fireball 8 mp [11] 3 Call Wolf 6 mp [12] 4 Catch Breath 0 mp 3 kills [13] 5 Entangle 3 mp [14] H 5 [15] M 0 [16] T 1 [17] B Bag 12 [18] Spc Wait [19] Enter Descend
```

```text
Call 8 of 44, run 3 of 57, about 1.3 hours played
Floor explored, 13 kills. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Ring of Fortune, Leather Cap of the Fox.
Floor explored, 15 kills. You stand on the stairs (key Enter uses it). Gear found: Grim Amulet.
Floor explored, 15 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of the Fox.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap.
Floor explored, 11 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Amulet of the Fox.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of the Fox.
Wolf 68/143 | Health 96 / 130 | Mana 8 / 21 | Sallow Fen · floor 21 / 28 | Menu O
No enemies in sight.
Log: Catch Breath. / You pick up 3 gold. / You pick up 2 gold. / Fireball explodes! / You hit the Drowned for 22. / Critical! You hit the Drowned for 108. / The Drowned dies. (+27 XP) / Fireball explodes! / You hit the Marsh Lurker for 22. / The Marsh Lurker hits you for 23. / You hit the Marsh Lurker for 46. / The Marsh Lurker dies. (+30 XP) / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Helped the Fretful Herbalist Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Backstab 2 mp [10] 2 Fireball 8 mp [11] 3 Call Wolf 6 mp [12] 4 Catch Breath 0 mp 1 kill [13] 5 Entangle 3 mp [14] H 4 [15] M 0 [16] T 1 [17] B Bag 19 [18] Spc Wait [19] Enter Descend
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 9 of 44, run 3 of 57, about 1.3 hours played
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it).
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Buckler of the Mind.
Floor explored, 10 kills, 3 Health Potions drunk. You stand on the stairs (key Enter uses it).
You stop: Health is low (32 of 130), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Cursed 6 | Wolf 91/150 | Health 32 / 130 | Mana 0 / 21 | Sallow Fen · floor 26 / 28 | Menu O
Enemies in sight: bogwitch, lurker, drowned, drowned, bogwitch, drowned
Log: The Bog Witch is Rooted. / The Bog Witch's bolt curses you. Your healing won't do as much for a while. / The Bog Witch blasts you for 10. / The Bog Witch blasts you for 14. / The Bog Witch blasts you for 15. / The Bog Witch blasts you for 15. / The potion lifts the curse. / You drink a Health Potion. It doesn't take a turn. / The Bog Witch's bolt curses you. Your healing won't do as much for a while. / The Bog Witch blasts you for 12. / The Bog Witch blasts you for 14. / The Bog Witch blasts you for 10. / The Bog Witch blasts you for 21. / The Bog Witch blasts you for 14.
Objectives: Objectives ▾ J | Helped the Fretful Herbalist Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Backstab 2 mp (dimmed: you can't use it right now) [10] 2 Fireball 8 mp (dimmed: you can't use it right now) [11] 3 Call Wolf 6 mp 11 (dimmed: you can't use it right now) [12] 4 Catch Breath 0 mp 2 kills [13] 5 Entangle 3 mp (dimmed: you can't use it right now) [14] H 0 [15] M 0 [16] T 1 (dimmed: you can't use it right now) [17] B Bag 20 [18] Spc Wait (greyed: Enter Use)
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "fight; key Enter; fight; key Enter; fight"
```

```text
Call 10 of 44, run 3 of 57, about 1.3 hours played
You fell on floor 26 of 28 (A Bog Witch got you), so the run is over: 338 kills in all.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 2689 gold | Character level 63 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), 2 Sawmill (?), Toolworks (!), Handcart
Bottom of the screen: Next: hand in your 9 finished jobs at the job board. Then your Midnight Boots is only item level 56. The smith makes level 72 gear for 298 gold a try, or 2,384 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 1 Ore, 43 Heartwood, 71 Contraband, 18 Cinderstone, 4 Tools, 11 Steel, 82 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "go Training hall; press 4; press Paladin; press Put Paladin in slot; press Talents and builds; press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Rogue POINTS"
```

```text
Call 11 of 44, run 3 of 57, about 1.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 63 | 11 talent points to spend | 2689 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Rogue 60 | ✕ | Slot 2 | Druid 59 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 11 | Ability bar · 4 / 5 | 1 | Backstab | 2 mp | ✕ | 2 | Empty | 3 | Call Wolf | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Rogue | 1 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Druid | 5 Entangle 3 mp | 3 Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Rogue 60 [4] ✕ [5] Slot 2 Druid 59 [6] ✕ [7] Classes [8] Ability bar 1* [9] Talents and builds 11 [10] ✕ [11] ✕ [12] ✕ [13] ✕ [14] + Throw Rock 2 mp [15] + Bandage 3 mp [16] 4 Catch Breath 0 mp [17] + Power Strike 3 mp [18] 1 Backstab 2 mp [19] + Shadowstep 3 mp [20] + Mark for Death 3 mp [21] + Killing Spree 6 mp [22] 5 Entangle 3 mp [23] 3 Call Wolf 6 mp [24] + Thornskin 5 mp [25] + Overgrowth 6 mp
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Classes; press Paladin; press Put Paladin in slot; press Ability bar; press + Holy Strike; press Talents and builds; press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence)"
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Rogue POINTS; press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); press + (Opportunist); press + (Opportunist); press Ability bar"
```

```text
Call 12 of 44, run 3 of 57, about 1.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 63 | 11 talent points to spend | 2689 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Rogue 60 | ✕ | Slot 2 | Druid 59 | ✕ | Slot 3 | Paladin 59 | ✕ | Classes | Ability bar | Talents and builds 11 | Ability bar · 5 / 5 | 1 | Backstab | 2 mp | ✕ | 2 | Holy Strike | 3 mp | ✕ | 3 | Call Wolf | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Rogue | 1 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Druid | 5 Entangle 3 mp | 3 Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Paladin | 2 Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Rogue 60 [4] ✕ [5] Slot 2 Druid 59 [6] ✕ [7] Slot 3 Paladin 59 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 11 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 1 Backstab 2 mp [22] + Shadowstep 3 mp [23] + Mark for Death 3 mp [24] + Killing Spree 6 mp [25] 5 Entangle 3 mp [26] 3 Call Wolf 6 mp [27] + Thornskin 5 mp [28] + Overgrowth 6 mp [29] 2 Holy Strike 3 mp [30] + Lay on Hands 6 mp [31] + Shield Slam 4 mp [32] + Holy Wrath 7 mp
```

```text
Call 13 of 44, run 3 of 57, about 1.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Rogue 60 [4] ✕ [5] Slot 2 Druid 59 [6] ✕ [7] Slot 3 Paladin 59 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 11 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 1 Backstab 2 mp [22] + Shadowstep 3 mp [23] + Mark for Death 3 mp [24] + Killing Spree 6 mp [25] 5 Entangle 3 mp [26] 3 Call Wolf 6 mp [27] + Thornskin 5 mp [28] + Overgrowth 6 mp [29] 2 Holy Strike 3 mp [30] + Lay on Hands 6 mp [31] + Shield Slam 4 mp [32] + Holy Wrath 7 mp
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 16; press + Lay on Hands; press Talents and builds; press Rogue POINTS; press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); press + (Opportunist); press + (Opportunist); press + (Serrated); press + (Serrated); press + (Serrated); press + (Ruthless); press + (Ruthless); press + (Ruthless)"
```

```text
Call 14 of 44, run 3 of 57, about 1.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 63 | 6 talent points to spend | 2689 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Rogue 60 | ✕ | Slot 2 | Druid 59 | ✕ | Slot 3 | Paladin 59 | ✕ | Classes | Ability bar | Talents and builds 6 | Talents · 6 of 20 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Druid POINTS | Paladin POINTS | Rogue tree · 5 points Reset | Tier 1 | Sharp Edges | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 2 / 3 | Cutthroat gives 1 more mana per rank. (+2 mana total) | + | − | Quick Hands | Yours | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 1 more point above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies wh ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Rogue 60 [4] ✕ [5] Slot 2 Druid 59 [6] ✕ [7] Slot 3 Paladin 59 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Reset all [13] Adventurer POINTS [14] Rogue POINTS* [15] Druid POINTS [16] Paladin POINTS [17] Reset [18] + (Ruthless) [19] + (Cold Blood) [20] + (Opportunist) [21] − (Opportunist)
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press + (Opportunist); press + (Serrated); press + (Serrated); press + (Serrated); press + (Ruthless); press + (Ruthless); press Ability bar"
```

```text
Call 15 of 44, run 3 of 57, about 1.3 hours played
Training hall | Character level 63 | 2689 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Rogue 60 | ✕ | Slot 2 | Druid 59 | ✕ | Slot 3 | Paladin 59 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Backstab | 1 mp | ✕ | 2 | Holy Strike | 3 mp | ✕ | 3 | Call Wolf | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Lay on Hands | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Rogue | 1 Backstab 1 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Druid | + Entangle 3 mp | 3 Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Paladin | 2 Holy Strike 3 mp | 5 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Rogue 60 [4] ✕ [5] Slot 2 Druid 59 [6] ✕ [7] Slot 3 Paladin 59 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 1 Backstab 1 mp [22] + Shadowstep 3 mp [23] + Mark for Death 3 mp [24] + Killing Spree 6 mp [25] + Entangle 3 mp [26] 3 Call Wolf 6 mp [27] + Thornskin 5 mp [28] + Overgrowth 6 mp [29] 2 Holy Strike 3 mp [30] 5 Lay on Hands 6 mp [31] + Shield Slam 4 mp [32] + Holy Wrath 7 mp
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Talents and builds; press Druid POINTS; press Reset; press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Ability bar"
```

```text
Call 16 of 44, run 3 of 57, about 1.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 63 | 2689 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 63 | Slot 1 | Rogue 60 | ✕ | Slot 2 | Druid 59 | ✕ | Slot 3 | Paladin 59 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 20 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Rogue | Druid | Paladin | Rogue tree · 11 points Reset | Tier 1 | Sharp Edges | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Ruthless | 2 / 3 | Backstab hits 15% harder per rank. (30% harder total) | + | − | Tier 2 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 3 / 3 | Cutthroat gives 1 more mana per rank. (+3 mana total) | + | − | Quick Hands | Yours | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 3 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. (3 damage a turn total) | + | − | Bloodletting | Yours | An enemy that dies while Bleeding counts for Cutthroat wherever i ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 63 [3] Slot 1 Rogue 60 [4] ✕ [5] Slot 2 Druid 59 [6] ✕ [7] Slot 3 Paladin 59 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Rogue* [15] Druid [16] Paladin [17] Reset [18] − (Sharp Edges) [19] − (Ruthless) [20] − (Opportunist) [21] − (Serrated)
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Druid; press Reset; press Paladin; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Ability bar; key Escape; say No Pyromancer now: Rogue for real (Backstab while the wolf keeps them busy), Paladin keeping me up, Druid for the wolf only."
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "enter Sallow Fen; idle"
```

```text
Call 17 of 44, run 3 of 57, about 1.3 hours played
Noted.
Millbrook | Biscuit | 2689 gold | Character level 63 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), 2 Sawmill (?), Toolworks (!), Handcart
Bottom of the screen: Next: hand in your 9 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 1 Ore, 43 Heartwood, 71 Contraband, 18 Cinderstone, 4 Tools, 11 Steel, 82 Peat
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 18 of 44, run 4 of 57, about 1.4 hours played
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
You read an Escape Scroll, so the run is over: 337 kills in all.
Back in town | Back to town | Reached floor 27 · 337 kills · 5969 XP earned (kept) | Banked 212 gold, 24 Peat and brought home 15 items (see your cottage). | Lowest Health: 14 of 136 · 6 Health Potions and 3 Mana Potions used | A bog crow followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Helped the Lost Trapper done. Hand it in at the job board. | Bow of Vigor | Gloves | Amulet of Precision | Buckler | Greataxe of Vigor | Jerkin | Boots | Jerkin | Jerkin | Sharp Short Sword | Short Sword of the Mind | Short Sword of Precision | Buckler | Hollow Jerkin | Leather Cap of Vigor
BUTTONS: [1] Back to town
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Back to town; say No Pyromancer on Idle: floor 27 of 28, Lowest 14. So Paladin plus anything nearly clears it; the Pyromancer is the difference between nearly and done.; go The Showground; more"
```

```text
Call 19 of 44, run 4 of 57, about 1.4 hours played
Noted.
That was all of it.
The Showground | 2901 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | Goblin Chief | New | 34 | Bandit Captain | New | 36 | Hollow Abbot | New | 38 | Heartrot | New | 44 | Fence | New | 54 | Forgemaster | New | 62 | Ashen Marshal | New | 72 | Mire Mother | New | Clear Galecrown Spire | Clear Frostfang Pass | Clear The Deepvault | Clear The Hollow Gate | Mother of the Mire | Step into the ring | "The front two rows may get wet. The front two rows may get worse than wet." | From Sallow Fen · level 72, 8 levels above you | They aren't coming for you. | Pays 60 Peat and 340 gold. That's double, for the first win. A quarter more if nothing marked on the floor catches you. | You fight every act by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts* [3] Short versions [4] 32 Goblin Chief New [5] 34 Bandit Captain New [6] 36 Hollow Abbot New [7] 38 Heartrot New [8] 44 Fence New [9] 54 Forgemaster New [10] 62 Ashen Marshal New [11] 72 Mire Mother New* (greyed: Clear Galecrown Spire) (greyed: Clear Frostfang Pass) (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [12] Step into the ring
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Short versions; more"
```

```text
Call 20 of 44, run 4 of 57, about 1.4 hours played
That was all of it.
The Showground | 2901 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | New | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | 44 | The Underways | New | 54 | Cinderdeep | New | 62 | The Ashen Bastion | New | 72 | Sallow Fen | New | Clear Galecrown Spire | Clear Frostfang Pass | Clear The Deepvault | Clear The Hollow Gate | The Sallow Fen, Without the Walk | Go in | "It's all here: the crows, the witches, the smell. I cut the walk." | From Sallow Fen · level 72, 8 levels above you | One packed floor and three ringleaders. Beat all three and you're done. Nothing notices you until you're within 4 squares, or you hit it. | Until you beat each one: | The Hexer Healing only does half as much for you. | The Cook Anything you've hurt heals a bit every turn. | The Crier Another pack turns up every 25 turns. | Pays 120 Peat and 840 gold. That's double, for the first win. A quarter more if you're out in 90 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New* (greyed: Clear Galecrown Spire) (greyed: Clear Frostfang Pass) (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [12] Go in
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "key Escape; go Training hall; press 6; press Classes; press Pyromancer; press Put Pyromancer in slot; press Talents and builds; press Rogue; press Reset; press Pyromancer; press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press + (Pyre); press + (Pyre); press + (Pyre)"
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press + (Heat Shield); press + (Heat Shield); press + (Heat Shield); press + (Combustion); press + (Combustion); press Ability bar"
```

```text
Call 21 of 44, run 4 of 57, about 1.4 hours played
Training hall | Character level 64 | 6 talent points to spend | 2901 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 64 | Slot 1 | Rogue 60 | ✕ | Slot 2 | Paladin 60 | ✕ | Slot 3 | Pyromancer 60 | ✕ | Classes | Ability bar | Talents and builds 6 | Talents · 6 of 21 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Paladin POINTS | Pyromancer POINTS | Pyromancer tree · 6 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 3 / 3 | Your hits do 5% more damage to Burning enemies per rank. (15% more total) | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Yours | Gain 2 mana wh ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 64 [3] Slot 1 Rogue 60 [4] ✕ [5] Slot 2 Paladin 60 [6] ✕ [7] Slot 3 Pyromancer 60 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Reset all [13] Adventurer POINTS [14] Rogue POINTS [15] Paladin POINTS [16] Pyromancer POINTS* [17] Reset [18] + (Kindling) [19] − (Pyre) [20] + (Slow Burn) [21] + (Searing) [22] + (Heat Shield)
```

```text
Call 22 of 44, run 4 of 57, about 1.4 hours played
Training hall | Character level 64 | 1 talent point to spend | 2901 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 64 | Slot 1 | Rogue 60 | ✕ | Slot 2 | Paladin 60 | ✕ | Slot 3 | Pyromancer 60 | ✕ | Classes | Ability bar | Talents and builds 1 | Ability bar · 5 / 5 | 1 | Backstab | 2 mp | ✕ | 2 | Holy Strike | 0 mp | ✕ | 3 | Firebolt | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Lay on Hands | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Rogue | 1 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Paladin | 2 Holy Strike 0 mp | 5 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Pyromancer | 3 Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 64 [3] Slot 1 Rogue 60 [4] ✕ [5] Slot 2 Paladin 60 [6] ✕ [7] Slot 3 Pyromancer 60 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 1 Backstab 2 mp [22] + Shadowstep 3 mp [23] + Mark for Death 3 mp [24] + Killing Spree 6 mp [25] 2 Holy Strike 0 mp [26] 5 Lay on Hands 6 mp [27] + Shield Slam 4 mp [28] + Holy Wrath 7 mp [29] 3 Firebolt 3 mp [30] + Fireball 8 mp [31] + Wildfire 6 mp [32] + Flashfire 8 mp
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press 12; press + Fireball; press 14; press + Flashfire; key Escape; go The Showground; press Short versions; press 11; press Go in; look"
```

```text
Call 23 of 44, run 5 of 57, about 1.4 hours played
The Sallow Fen, Without the Walk | Level 72 · turn 0 | Hexer | half healing | Cook | they heal | Crier | more keep coming
    0    5    10   15
 5  ####......##.......
 6  ###................
 7  ###.#...#..........
 8  ###................
 9  ###................
10  ##.................
11  ##...........#.....
12  ##...............#.
13  ###....@...........
14  ###..........##....
15  ###................
16  ###................
17  ####.............#.
18  #####....#...#...##
19  ##########.......##
20  ###########.....###
21  ###################
@ you at 7,13. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Thornclaw the Hexer at 29,15, healing only does half as much for you ; 2 Moldbelly the Cook at 23,4, anything you've hurt heals a bit every turn ; 3 Moldknuckle the Crier at 20,18, another pack turns up every 25 turns
You: 132/132 Health, 22/22 mana, 13 Guard. Your bar: Fireball (ready, 8 mana), Holy Strike (ready, 0 mana), Flashfire (ready, 8 mana), Catch Breath (ready, 0 mana), Lay on Hands (ready, 6 mana).
Log: The Sallow Fen, Without the Walk. / "It's all here: the crows, the witches, the smell. I cut the walk." / Three ringleaders, all on your map. Beat them and you're done.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "walk 20,18"
```

```text
Call 24 of 44, run 5 of 57, about 1.4 hours played
You see more of them.
The Sallow Fen, Without the Walk | Level 72 · turn 0 | Hexer | half healing | Cook | they heal | Crier | more keep coming
    0    5    10   15
 6  ###.................
 7  ###.#...#...........
 8  ###................#
 9  ###.................
10  ##..................
11  ##...........#......
12  ##..............a#..
13  ###.............b...
14  ###.....@....##.....
15  ###.................
16  ###.................
17  ####.............#..
18  #####....#...#...###
19  ##########.......###
20  ###########.....####
21  ####################
22  ####################
@ you at 8,14. The floor's 32 by 24, and you can see all of its layout. a Bog Witch, b Drowned. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Thornclaw the Hexer at 29,15, healing only does half as much for you ; 2 Moldbelly the Cook at 23,4, anything you've hurt heals a bit every turn ; 3 Moldknuckle the Crier at 20,18, another pack turns up every 25 turns
Asleep: 2 (Bog Witch, Drowned), nearest at 16,12, 8 squares off
You: 132/132 Health, 22/22 mana, 13 Guard. Your bar: Fireball (ready, 8 mana), Holy Strike (ready, 0 mana), Flashfire (ready, 8 mana), Catch Breath (ready, 0 mana), Lay on Hands (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "walk 12,13; use Fireball; use Holy Strike; use Holy Strike; use Holy Strike"
```

```text
Call 25 of 44, run 5 of 57, about 1.4 hours played
You see more of them.
The Sallow Fen, Without the Walk | Level 72 · turn 0 | Hexer | half healing | Cook | they heal | Crier | more keep coming
    0    5    10   15   20
 6  ###....................
 7  ###.#...#..............
 8  ###................#...
 9  ###....................
10  ##.....................
11  ##...........#.........
12  ##..............a#.....
13  ###.............b......
14  ###........@.##........
15  ###....................
16  ###....................
17  ####.............#.....
18  #####....#...#...###3##
19  ##########.......######
20  ###########.....#######
21  #######################
22  #######################
@ you at 11,14. The floor's 32 by 24, and you can see all of its layout. a Bog Witch, b Drowned. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Thornclaw the Hexer at 29,15, healing only does half as much for you ; 2 Moldbelly the Cook at 23,4, anything you've hurt heals a bit every turn ; 3 Moldknuckle the Crier at 20,18, another pack turns up every 25 turns
Asleep: 2 (Bog Witch, Drowned), nearest at 16,12, 5 squares off
You: 132/132 Health, 22/22 mana, 13 Guard. Your bar: Fireball (ready, 8 mana), Holy Strike (ready, 0 mana), Flashfire (ready, 8 mana), Catch Breath (ready, 0 mana), Lay on Hands (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "use Fireball at 16,13; rest; use Holy Strike; use Holy Strike; use Holy Strike; use Catch Breath"
```

```text
Call 26 of 44, run 5 of 57, about 1.4 hours played
You can't reach anything with Fireball from here: something solid's in the way.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Sallow Fen, Without the Walk | Level 72 · turn 0 | Hexer | half healing | Cook | they heal | Crier | more keep coming
    0    5    10   15   20
 6  ###....................
 7  ###.#...#..............
 8  ###................#...
 9  ###....................
10  ##.....................
11  ##...........#.........
12  ##..............a#.....
13  ###.............b......
14  ###........@.##........
15  ###....................
16  ###....................
17  ####.............#.....
18  #####....#...#...###3##
19  ##########.......######
20  ###########.....#######
21  #######################
22  #######################
@ you at 11,14. The floor's 32 by 24, and you can see all of its layout. a Bog Witch, b Drowned. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Thornclaw the Hexer at 29,15, healing only does half as much for you ; 2 Moldbelly the Cook at 23,4, anything you've hurt heals a bit every turn ; 3 Moldknuckle the Crier at 20,18, another pack turns up every 25 turns
Asleep: 2 (Bog Witch, Drowned), nearest at 16,12, 5 squares off
You: 132/132 Health, 22/22 mana, 13 Guard. Your bar: Fireball (ready, 8 mana), Holy Strike (ready, 0 mana), Flashfire (ready, 8 mana), Catch Breath (ready, 0 mana), Lay on Hands (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 65

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "walk 14,12; use Fireball; use Holy Strike; use Holy Strike; use Holy Strike"
```

```text
Call 27 of 44, run 5 of 57, about 1.4 hours played
They've noticed you.
The Sallow Fen, Without the Walk | Level 72 · turn 0 | Hexer | half healing | Cook | they heal | Crier | more keep coming
        5    10   15   20
 6  ##.....................
 7  ##.#...#..............#
 8  ##................#....
 9  ##.....................
10  #......................
11  #...........#..........
12  #..............A#......
13  ##.....................
14  ##.........@##.........
15  ##.....................
16  ##.....................
17  ###.............#......
18  ####....#...#...###3###
19  #########.......#######
20  ##########.....########
21  #######################
22  #######################
@ you at 12,14. The floor's 32 by 24, and you can see all of its layout. a Bog Witch. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Thornclaw the Hexer at 29,15, healing only does half as much for you ; 2 Moldbelly the Cook at 23,4, anything you've hurt heals a bit every turn ; 3 Moldknuckle the Crier at 20,18, another pack turns up every 25 turns
After you: Bog Witch at 16,12 (100%, shoots)
You: 132/132 Health, 22/22 mana, 13 Guard. Your bar: Fireball (ready, 8 mana), Holy Strike (ready, 0 mana), Flashfire (ready, 8 mana), Catch Breath (ready, 0 mana), Lay on Hands (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 66

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "use Fireball at 16,12; use Fireball at 16,12; rest; use Holy Strike"
```

```text
Call 28 of 44, run 5 of 57, about 1.4 hours played
You can't reach anything with Fireball from here: something solid's in the way.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The Sallow Fen, Without the Walk | Level 72 · turn 0 | Hexer | half healing | Cook | they heal | Crier | more keep coming
        5    10   15   20
 6  ##.....................
 7  ##.#...#..............#
 8  ##................#....
 9  ##.....................
10  #......................
11  #...........#..........
12  #..............A#......
13  ##.....................
14  ##.........@##.........
15  ##.....................
16  ##.....................
17  ###.............#......
18  ####....#...#...###3###
19  #########.......#######
20  ##########.....########
21  #######################
22  #######################
@ you at 12,14. The floor's 32 by 24, and you can see all of its layout. a Bog Witch. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Thornclaw the Hexer at 29,15, healing only does half as much for you ; 2 Moldbelly the Cook at 23,4, anything you've hurt heals a bit every turn ; 3 Moldknuckle the Crier at 20,18, another pack turns up every 25 turns
After you: Bog Witch at 16,12 (100%, shoots)
You: 132/132 Health, 22/22 mana, 13 Guard. Your bar: Fireball (ready, 8 mana), Holy Strike (ready, 0 mana), Flashfire (ready, 8 mana), Catch Breath (ready, 0 mana), Lay on Hands (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 67

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "rest; rest; rest; use Holy Strike; use Holy Strike; use Holy Strike; say The ring wants line of sight and reach; my Paladin has to walk to every archer."
```

```text
Call 29 of 44, run 5 of 57, about 1.4 hours played
1 more after you.
Noted.
The Sallow Fen, Without the Walk | Level 72 · turn 6 | Hexer | half healing | Cook | they heal | Crier | more keep coming
        5    10   15   20
 6  ##.....................
 7  ##.#...#..............#
 8  ##................#....
 9  ##.....................
10  #......................
11  #...........#..........
12  #..............A#......
13  ##.....................
14  ##.........@##.........
15  ##.....................
16  ##.....................
17  ###.............#......
18  ####....#...#...###3###
19  #########.......#######
20  ##########.....########
21  #######################
22  #######################
@ you at 12,14. The floor's 32 by 24, and you can see all of its layout. a Bog Witch. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Thornclaw the Hexer at 29,15, healing only does half as much for you ; 2 Moldbelly the Cook at 23,4, anything you've hurt heals a bit every turn ; 3 Moldknuckle the Crier at 20,18, another pack turns up every 25 turns
After you: Bog Witch at 16,12 (100%, shoots)
You: 128/132 Health, 22/22 mana. Your bar: Fireball (ready, 8 mana), Holy Strike (ready, 0 mana), Flashfire (ready, 8 mana), Catch Breath (ready, 0 mana), Lay on Hands (ready, 6 mana).
Log: The Bog Witch's bolt curses you. Your healing won't do as much for a while. / The Bog Witch blasts you for 4.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 68

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "walk 16,11; use Fireball"
```

```text
Call 30 of 44, run 5 of 57, about 1.4 hours played
They've noticed you.
The Sallow Fen, Without the Walk | Level 72 · turn 6 | Hexer | half healing | Cook | they heal | Crier | more keep coming
       5    10   15   20
 5  ##......##.........#..#
 6  #..............a.......
 7  #.#...#.........a....#.
 8  #................#.....
 9  #......................
10  .......................
11  ...........#...........
12  ..............A#.......
13  #..........@BA........#
14  #..........##.A........
15  #......................
16  #......................
17  ##.............#.......
18  ###....#...#...###3####
19  ########.......########
20  #########.....#########
21  #######################
@ you at 13,13. The floor's 32 by 24, and you can see all of its layout. a Bog Witch, b Drowned. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Thornclaw the Hexer at 29,15, healing only does half as much for you ; 2 Moldbelly the Cook at 23,4, anything you've hurt heals a bit every turn ; 3 Moldknuckle the Crier at 20,18, another pack turns up every 25 turns
After you: Drowned at 14,13 (100%), Bog Witch at 15,13 (100%, shoots), Bog Witch at 16,12 (100%, shoots), Bog Witch at 16,14 (100%, shoots)
Asleep: 2 (Bog Witch), nearest at 18,7, 6 squares off
You: 115/132 Health, 22/22 mana. Your bar: Fireball (ready, 8 mana), Holy Strike (ready, 0 mana), Flashfire (ready, 8 mana), Catch Breath (ready, 0 mana), Lay on Hands (ready, 6 mana).
Log: The Bog Witch blasts you for 13.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 69

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "use Flashfire; use Fireball; use Holy Strike; use Holy Strike; use Holy Strike; use Holy Strike; use Holy Strike"
```

```text
Call 31 of 44, run 5 of 57, about 1.4 hours played
2 more after you.
The Sallow Fen, Without the Walk | Level 72 · turn 8 | Hexer | half healing | Cook | they heal | Crier | more keep coming
       5    10   15   20
 5  ##......##.........#..#
 6  #..............a.......
 7  #.#...#.........a....#.
 8  #................#.....
 9  #......................
10  .......................
11  ...........#...........
12  ..............A#.......
13  #..........@B.........#
14  #..........##.A........
15  #......................
16  #......................
17  ##.............#.......
18  ###....#...#...###3####
19  ########.......########
20  #########.....#########
21  #######################
@ you at 13,13. The floor's 32 by 24, and you can see all of its layout. a Bog Witch, b Drowned. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Thornclaw the Hexer at 29,15, healing only does half as much for you ; 2 Moldbelly the Cook at 23,4, anything you've hurt heals a bit every turn ; 3 Moldknuckle the Crier at 20,18, another pack turns up every 25 turns
After you: Drowned at 14,13 (40%), Bog Witch at 16,12 (100%, shoots), Bog Witch at 16,14 (100%, shoots)
Asleep: 2 (Bog Witch), nearest at 18,7, 6 squares off
You: 70/132 Health, 17/22 mana. Your bar: Fireball (ready, 8 mana), Holy Strike (ready, 0 mana), Flashfire (ready in 8, 8 mana), Catch Breath (ready, 0 mana), Lay on Hands (ready, 6 mana).
Log: Flashfire! / You hit the Bog Witch for 21. / You hit the Drowned for 22. / The Bog Witch burns up. / The Bog Witch is down. / The Bog Witch blasts you for 14. / The Bog Witch blasts you for 12. / The Drowned hits you for 19.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 70

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "use Holy Strike; use Lay on Hands; use Catch Breath; use Fireball; use Holy Strike"
```

```text
Call 32 of 44, run 4 of 57, about 1.4 hours played
You lost this one | Go again | Leave the ring | A Bog Witch got you. All three of the ringleaders were still up. | Your last three turns cost you 90 Health. | You haven't lost anything. Somebody helps you up and hands you your hat. | Ambrose Pike: "Your healing does half with the Hexer about. Do your fighting near him first and save the long ones for after." | 10 turns, 0 cheers
BUTTONS: [1] Go again [2] Leave the ring
```

### 71

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-fen/play "press Leave the ring; say Ring: my Paladin walked into three witches with a Hexer halving my heals and fell in 10 turns. The dungeon build does not travel to the ring.; journal What-if at 61 with no Warrior, Priest or Mage: Paladin, Pyromancer and a Rogue with no Rogue buttons cleared Sallow Fen on the second run. Zealot makes Holy Strike free and overheal becomes Guard, so the curse rarely lands. I did not miss Mend. Without the Paladin I still reached floor 26, and without the Pyromancer floor 27. The Showground short Fen flattened me: three archers, halved healing, no potions."
```

```text
Call 33 of 44, run 4 of 57, about 1.4 hours played
Noted.
Written in your journal.
The Showground | 2901 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | New | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | 44 | The Underways | New | 54 | Cinderdeep | New | 62 | The Ashen Bastion | New | 72 | Sallow Fen | New | Clear Galecrown Spire | Clear Frostfang Pass | Clear The Deepvault | Clear The Hollow Gate | The Sallow Fen, Without the Walk | Go in | "It's all here: the crows, the witches, the smell. I cut the walk." | From Sallow Fen · level 72, 8 levels above you | One packed floor and three ringleaders. Beat all three and you're done. Nothing notices you until you're within 4 squares, or you hit it. | Until you beat each one: | The Hexer Healing only does half as much for you. | The Cook Anything you've hurt heals a bit every turn. | The Crier Another pack turns up every 25 turns. | Pays 120 Peat and 840 gold. That's double, for the first win. A quarter more if you're out in 90 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New* (greyed: Clear Galecrown Spire) (greyed: Clear Frostfang Pass) (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [12] Go in
```

## Report

**Build:** Paladin, Pyromancer, Rogue. Holy Strike, Fireball, Flashfire, Lay on Hands, Catch Breath. Paladin 9 (Fortitude, Deep Well, Benevolence), Pyromancer 11 (Hot Hands, Pyre, Heat Shield, Combustion 2). Zealot makes Holy Strike free and overheal becomes Guard, so the curse rarely lands. Changed from Druid after mana left Lay on Hands greyed out.

**Sallow Fen** (single runs, so rough):
- Paladin/Pyro/Druid, by hand: floor 27, Bog Witch.
- Winning build: cleared by hand (lowest 41/132), then on Idle (25).
- No Paladin: Idle 23; newer gear 19; by hand 26.
- No Pyromancer: Idle 27.
- Showground short Fen: dead in 10 turns (archers, halved healing, no potions).

**Who worked:** Paladin, then Pyromancer. Druid rode along. Rogue only supplied mana. I didn't miss Mend; more fun than expected.

**Strong:** Guard, Zealot. **Pointless:** Rogue buttons in the winning build; Kindling without Firebolt. Mana (16-21) constantly ran dry.

**Changes:**
- Paladin: tone down, or make the others' defence better.
- Pyromancer: cheaper Fireball.
- Druid: cheaper wolf.
- Rogue: some self-protection.

**Confusing:**
- Lay on Hands reads "Heal 0 Health" on the class page before you take Paladin.
- The Paladin tree has two talents named Heavy Shield.

```text
{"success":true,"message":"Report delivered to your caller."}
```
