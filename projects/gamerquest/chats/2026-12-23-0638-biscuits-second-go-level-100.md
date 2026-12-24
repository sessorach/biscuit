# Biscuit's second go, level 100

Started 2026-12-23 06:38 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer, about to playtest a browser game. Your brief is in a file. Run `cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve2-100.txt` first and do what it says, start to finish. After that and the one other `cat` it asks for, the only command you use is the `play` command it names. Your final message is the report it asks for.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve2-100.txt
```

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: level 100, just after you beat the Patron at the end of your third game, with your own gear on and more in the stash. Every class is trained, and Tobin's ladder goes down to floor 90, so you can start on 91. Your real games are safe.

You've been down the Delve in a few other saves, and what you said has already changed it, so tell us if it's better or worse now. If you need reminding: the bottom has dropped out of the old well by the pond, and it doesn't stop: every floor is one level harder than the last, and each could come from any dungeon you've opened. `go The old well` to look, and `enter delve` to climb down (`enter delve 41` starts from floor 41, if your ladder gets there). Then `idle` or `fight`, like anywhere else. A trip nearly always ends in a fall, and that's normal down there.

It's for finding out what a build can do, so what we'd like is a really wide range of them. You've never tried any of these. Paladin, Rogue and Ranger. Then Priest, Necromancer and Esotericist. Then Warrior, Mage and Rogue, with nobody to heal you. Then Druid, Pyromancer and Paladin. Then just one class, on its own, whichever you think can take it. We'd especially like to know about the gear past floor 100, and what's waiting at a landing the first time you get to it.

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
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "notes; look; items"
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
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Bright Mace (rare, level 90, weapon): 18–22 damage, +3 weapon damage, +22 Health, +4 spell power | [chest] Weathered Chain Shirt (rare, level 97, chest): +8 armor, +5 spell power, +7 mana, +23 Health | [helmet] Raven Leather Cap (rare, level 81, helmet): +30 Health, +4% dodge, +5 armor | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 87, amulet): +21 Health, +27% gold found, +4% crit chance | [boots] Wayward Boots (rare, level 81, boots): +6% dodge, +5 armor, +20 Health | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health | [offhand] Gallows Buckler (rare, level 95, offhand): +12 armor, +22 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Hollow Boots (rare, level 97, boots): +6% dodge, +6 armor, +5 spell power {if equipped: -20 Health, +1 armor, +5 spell power} | ▲ Proud Amulet (rare, level 95, amulet): +22 Health, +4% dodge, +7 mana {if equipped: +1 Health, +7 mana} | Tome of the Fox (magic, level 102, offhand): +10% spell damage, +4 spell power, +5% dodge {if equipped: -22 Health, -12 armor, +4 spell power} | Gloves of the Mind (magic, level 102, gloves): +2% crit chance, +7 mana {if equipped: -3 damage, -21 Health, +7 mana, -4 spell power} | Mace of the Fox (magic, level 99, weapon): 19–23 damage, +5% dodge {if equipped: -2 damage, -22 Health, -4 spell power} | Moonlit Bow (rare, level 99, weapon): 12–23 damage, two-handed, Shoots anything in sight up to 5 tiles away, +23 Health, +5% crit chance {if equipped: -5.5 damage, -21 Health, -12 armor, -4 spell power} | Borrowed Boots (rare, level 99, boots): +2% dodge, +5% crit chance, +5 spell power, +6 armor {if equipped: -20 Health, +1 armor, +5 spell power} | Buckler of the Fox (magic, level 99, offhand): +6 armor, +5% dodge {if equipped: -22 Health, -6 armor} | Ring of Vigor (magic, level 99, ring): +23 Health {if equipped: +2 Health, -4 spell power} | Crooked Leather Cap (rare, level 99, helmet): +12 Health, +30% chance of magic or better gear, +6 armor {if equipped: -18 Health, +1 armor} | Amulet of the Fox (magic, level 99, amulet): +5% dodge {if equipped: -21 Health} | Chain Shirt of the Fox (magic, level 99, chest): +8 armor, +5% dodge {if equipped: -23 Health, -7 mana, -5 spell power} | Ring of Fortune (magic, level 99, ring): +30% chance of magic or better gear {if equipped: -21 Health, -4 spell power} | Old Gloves (rare, level 99, gloves): +7% crit chance, +5% dodge, +3 weapon damage {if equipped: -21 Health, -4 spell power} | Iron Staff (rare, level 99, weapon): 3–5 damage, two-handed, +20% spell damage, +8 spell power, +2 mana each time you kill something, +23 Health, +5% crit chance {if equipped: -19 damage, -21 Health, -12 armor, +4 spell power} | Sturdy Jerkin (magic, level 98, chest): +19 Health, +6 armor {if equipped: -4 Health, -2 armor, -7 mana, -5 spell power} | Leather Cap of the Scholar (magic, level 98, helmet): +12 Health, +10% XP earned {if equipped: -18 Health, -5 armor} | Honest Greataxe (rare, level 98, weapon): 15–46 damage, two-handed, +23 Health, +7 mana {if equipped: +7.5 damage, -21 Health, -12 armor, +7 mana, -4 spell power} (and 542 more, lower level)
Millbrook | Biscuit | 38017 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Chapterhouse, Guild Hall, Library, Chapel, Barracks, Card den, Museum
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: hand in your 26 finished jobs at the job board. Then equip the better gear in your cottage (2 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 71 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 86 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 416 Rime, 23 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "go The old well"
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "key Escape; go Training hall"
```

```text
Call 2 of 70, run 0 of 40, about 0.0 hours played
The old well | 38017 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 91, well under you | Floor 1 | Floor 11 | Floor 21 | Floor 31 | Floor 41 | Floor 51 | Floor 61 | Floor 71 | Floor 81 | Floor 91 | The deepest you've been is floor 90. | Every floor is a level harder than the last, and it could be a floor from any dungeon you've opened up. There's a boss every 10 floors, and past it everything you've found goes up to town in the bucket, so a fall only costs you what you've found since. | You get about two thirds of the XP, gold and gear a dungeon that level gives you, and no supplies. The gear keeps getting better the deeper you go. The first time you get to a landing from floor 30 on, there's a rare by the stairs, and from floor 100 it's a unique. | Auto and Idle work down here. Repeat's on, so on Idle you'll go straight back down after a fall.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down [6] Floor 1 (Start from) [7] Floor 11 (Start from) [8] Floor 21 (Start from) [9] Floor 31 (Start from) [10] Floor 41 (Start from) [11] Floor 51 (Start from) [12] Floor 61 (Start from) [13] Floor 71 (Start from) [14] Floor 81 (Start from) [15] Floor 91 (Start from)*
```

```text
Call 3 of 70, run 0 of 40, about 0.0 hours played
Training hall | Character level 100 | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Mage 96 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 100 | always | Warrior 96 | slot 1 | Pyromancer 96 | Mage 96 | slot 3 | Priest 96 | slot 2 | Druid 96 | Rogue 96 | Paladin 96 | Necromancer 96 | Esotericist 96 | Ranger 96 | Apothecary 96 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 96 | 97,976 of 213,917 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +7 Health | +2 armor | +3 weapon damage · next point at level 97 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 35–40 (130% of your weapon's 27–31) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Mage 96 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 100 always [13] Warrior 96 slot 1* [14] Pyromancer 96 [15] Mage 96 slot 3 [16] Priest 96 slot 2 [17] Druid 96 [18] Rogue 96 [19] Paladin 96 [20] Necromancer 96 [21] Esotericist 96 [22] Ranger 96 [23] Apothecary 96 [24] Take Warrior out
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press 4; press Paladin 96"
```

```text
Call 4 of 70, run 0 of 40, about 0.0 hours played
Training hall | Character level 100 | 6 talent points to spend | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Priest 96 | ✕ | Slot 2 | Mage 96 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 6 | Classes | Adventurer 100POINTS4 FOR YOUR BAR | always | Warrior 96 | Pyromancer 96 | Mage 96POINTS3 FOR YOUR BAR | slot 2 | Priest 96POINTS3 FOR YOUR BAR | slot 1 | Druid 96 | Rogue 96 | Paladin 96 | Necromancer 96 | Esotericist 96 | Ranger 96 | Apothecary 96 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Paladin in slot 3 | Paladin 96 | 0 of 213,917 XP | Stands in the fight and doesn't fall over. Its hits heal, and heals that would go to waste turn into Guard instead. It works with anything, and best next to another healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +5 Health · next point at level 100 | +2 armor | +2 mana | +1 spell power | Holy Strike 3 mana · no cooldown | Hit an adjacent enemy for 120% weapon damage, and heal half the damage you do. | Lay on Hands 6 mana · 15 turn cooldown | Heal 40% of your max Health, plus your spell power. | Shield ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 96 [4] ✕ [5] Slot 2 Mage 96 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 6 [10] Adventurer 100POINTS4 FOR YOUR BAR always [11] Warrior 96 [12] Pyromancer 96 [13] Mage 96POINTS3 FOR YOUR BAR slot 2 [14] Priest 96POINTS3 FOR YOUR BAR slot 1 [15] Druid 96 [16] Rogue 96 [17] Paladin 96* [18] Necromancer 96 [19] Esotericist 96 [20] Ranger 96 [21] Apothecary 96 [22] Put Paladin in slot 3
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press 4; press 4; press Put Paladin in slot; press Rogue 96; press Put Rogue in slot; press Ranger 96; press Put Ranger in slot; press Ability bar"
```

```text
Call 5 of 70, run 0 of 40, about 0.0 hours played
Training hall | Character level 100 | 30 talent points to spend | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Ability bar · 5 / 5 | 1 | Holy Strike | 3 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Shield Slam | 4 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Backstab | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 1 Holy Strike 3 mp | 2 Lay on Hands 6 mp | 3 Shield Slam 4 mp | 4 Holy Wrath 7 mp | Rogue | 5 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] + Catch Breath 0 mp [20] + Power Strike 3 mp [21] 1 Holy Strike 3 mp [22] 2 Lay on Hands 6 mp [23] 3 Shield Slam 4 mp [24] 4 Holy Wrath 7 mp [25] 5 Backstab 2 mp [26] + Shadowstep 3 mp [27] + Mark for Death 3 mp [28] + Killing Spree 6 mp [29] + Aimed Shot 2 mp [30] + Snare Trap 3 mp [31] + Volley 5 mp [32] + Disengage 3 mp
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press 14; press 15; press + Catch Breath; press + Aimed Shot; press Talents and builds; more"
```

```text
Call 6 of 70, run 0 of 40, about 0.0 hours played
That was all of it.
Training hall | Character level 100 | 30 talent points to spend | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots what it hits for ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS [15] Rogue POINTS [16] Ranger POINTS* [17] + (Eagle Eye) [18] + (Steady Hand) [19] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [20] Delete [21] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [22] Delete [23] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [24] Delete [25] Build name [26] Save
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Paladin POINTS; more"
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Rogue POINTS; more"
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Adventurer POINTS; more"
```

```text
Call 7 of 70, run 0 of 40, about 0.0 hours played
... 1 turn. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Deadly Aim | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Fleet | 0 / 3 | Disengage comes back 2 turns sooner per rank. | + | − | Rain of Arrows | Milestone | Volley covers a 5x5 area. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Bodkin Points | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Predator | 0 / 3 | +2% dodge chance per rank. | + | − | Blast Trap | Milestone | Snare Trap also hits everything next to the enemy that sets it off. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Keen Edge | 0 / 3 | +1 weapon damage per rank. | + | − | Fieldcraft | 0 / 3 | +4 max Health per rank. | + | − | Wind Runner | Milestone | Disengage jumps 2 tiles farther and costs no mana. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Ranger level 100, and the Ranger's capstone trial | Deadeye | Milestone | Capstone. Every third hit you land on an enemy 3 or more tiles away is a critical hit. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 30 talent points to spend | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS* [15] Rogue POINTS [16] Ranger POINTS [17] + (Fortitude) [18] + (Righteous) [19] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [20] Delete [21] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [22] Delete [23] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [24] Delete [25] Build name [26] Save
```

```text
Call 8 of 70, run 0 of 40, about 0.0 hours played
... | Milestone | While you have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike costs 2 less mana. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Ready Shield | 0 / 3 | Shield Slam comes back 1 turn sooner per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Paladin level 100, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 30 talent points to spend | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while B ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS [15] Rogue POINTS* [16] Ranger POINTS [17] + (Sharp Edges) [18] + (Ruthless) [19] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [20] Delete [21] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [22] Delete [23] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [24] Delete [25] Build name [26] Save
```

```text
Call 9 of 70, run 0 of 40, about 0.0 hours played
...leeding counts for Cutthroat wherever it is. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Exposed | 0 / 3 | Marked enemies take 10% more damage from you per rank. | + | − | Keen Blades | 0 / 3 | +1 weapon damage per rank. | + | − | Ambush | Milestone | Shadowstep dazes the enemy you step behind for 1 turn. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Deep Cuts | 0 / 3 | Backstab hits 10% harder per rank. | + | − | Swift Death | 0 / 3 | Killing Spree lasts 2 turns longer per rank. | + | − | Open Season | Milestone | Mark for Death costs no mana and comes back 4 turns sooner. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Nimble | 0 / 3 | +2% dodge chance per rank. | + | − | Exploit | 0 / 3 | Every hit on an enemy that isn't paying attention to you does 20% more per rank. | + | − | Ghost Step | Milestone | Shadowstep doesn't take a turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Rogue level 100, and the Rogue's capstone trial | Assassin | Milestone | Capstone. Cutthroat gives double mana, and your first hit after a Shadowstep is always a critical hit. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 30 talent points to spend | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Adventurer tree · 3 points Reset | Tier 1 | Prospector | 3 / 3 | +10% gold picked up per rank. (+30% gold total) | + | − | Quick Study | 0 / 3 | +4% XP per rank. | + | − | Tier 2 | Hardy | 0 / 3 | +3 max Health per rank. | + | − | Keen Eye | 0 / 3 | Magic or better gear is 20% more likely per rank. | + | − | Scout | Yours | The stairs show on your map as soon as you arrive on a floor. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Deep Pockets | 0 / 3 | Start each run with 1 extra Health Potion per rank, on top of what you can carry. They're used first and don't come home. | + | − | Lucky | 0 / 3 | +1% crit and +1% dodge per rank. | + | − | Sling | Milestone | Throw Rock  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Reset all [13] Adventurer POINTS* [14] Paladin POINTS [15] Rogue POINTS [16] Ranger POINTS [17] Reset [18] − (Prospector) [19] + (Quick Study) [20] + (Hardy) [21] + (Keen Eye) [22] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [23] Delete [24] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [25] Delete [26] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [27] Delete [28] Build name [29] Save
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press + (Gleaming Shield); press + (Gleaming Shield); press + (Gleaming Shield); press Rogue POINTS; press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); press + (Ruthless); press + (Ruthless); press + (Ruthless); press + (Opportunist); press + (Opportunist); press + (Opportunist); press Ranger POINTS; press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); press + (Eagle Eye); press + (Eagle Eye); press + (Eagle Eye)"
```

```text
Call 10 of 70, run 0 of 40, about 0.0 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 100 | 15 talent points to spend | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 15 | Talents · 15 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Paladin tree · 15 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (+15% healing t ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS* [15] Rogue POINTS [16] Ranger POINTS [17] Reset [18] − (Fortitude) [19] − (Righteous) [20] − (Deep Well) [21] + (Mercy) [22] + (Devotion) [23] − (Benevolence) [24] + (Heavy Shield) [25] − (Gleaming Shield) [26] + (Wrathful) [27] + (Sacred) [28] + (Unyielding) [29] + (Ready Shield) [30] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [31] Delete [32] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [33] Delete [34] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [35] Delete [36] Build name [37] Save
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Rogue POINTS; press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); press + (Ruthless); press + (Ruthless); press + (Ruthless); press + (Opportunist); press + (Opportunist); press + (Opportunist); press Ranger POINTS; press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); press + (Eagle Eye); press + (Eagle Eye)"
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Eagle Eye); key Escape; go Job board; press Claim all; key Escape; go Your cottage; look"
```

```text
Call 11 of 70, run 0 of 40, about 0.0 hours played
Training hall | Character level 100 | 1 talent point to spend | 38017 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Ranger tree · 5 points Reset | Tier 1 | Eagle Eye | 2 / 3 | Aimed Shot reaches 1 tile farther per rank. (2 tiles farther total) | + | − | Steady Hand | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Tier 2 | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Yours | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 1 more point above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS [15] Rogue POINTS [16] Ranger POINTS* [17] Reset [18] + (Eagle Eye) [19] − (Eagle Eye) [20] − (Steady Hand) [21] + (Strong Snares) [22] + (Leathers) [23] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [24] Delete [25] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [26] Delete [27] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [28] Delete [29] Build name [30] Save
```

```text
Call 12 of 70, run 0 of 40, about 0.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 38017 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (26) | ✓ Helped the Limping Sellsword | Reward: 35920 XP, 512 gold | Hand in | ✓ Opened the Vault Coffer | Reward: 26940 XP | Hand in | ✓ Helped the Lost Trapper | Reward: 22450 XP, 320 gold | Hand in | ✓ Opened the Iron-Bound Chest | Reward: 22450 XP | Hand in | ✓ Helped the Twitchy Scout | Reward: 26940 XP, 384 gold | Hand in | ✓ Brought home the Vault Ledger Leaf | Reward: 22450 XP, 320 gold | Hand in | ✓ Put down the Packleader | Reward: 31430 XP, 448 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 22450 XP, 320 gold | Hand in | ✓ Helped the Shaken Peddler | Reward: 90 XP, 20 gold | Hand in | ✓ Brought home the Torn Journal Page | Reward: 135 XP, 30 gold | Hand in | ✓ Helped the Woodcutter | Reward: 144 XP, 32 gold | Hand in | ✓ Brought home the Old Locket | Reward: 90 XP, 20 gold | Hand in | ✓ Opened the Forgotten Footlocker | Reward: 72100 XP | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | The Unrepeated Climb | Clear Galecrown Spire without using the same ability twice in a row, then go and see Ilse in Millbrook. | Reward: the Esotericist class, 53250 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (26) [3] Hand in (✓ Helped the Limping Sellsword) [4] Hand in (✓ Opened the Vault Coffer) [5] Hand in (✓ Helped the Lost Trapper) [6] Hand in (✓ Opened the Iron-Bound Chest) [7] Hand in (✓ Helped the Twitchy Scout) [8] Hand in (✓ Brought home the Vault Ledger Leaf) [9] Hand in (✓ Put down the Packleader) [10] Hand in (✓ Helped the Fretful Herbalist) [11] Hand in (✓ Helped the Shaken Peddler) [12] Hand in (✓ Brought home the Torn Journal Page) [13] Hand in (✓ Helped the Woodcutter) [14] Hand in (✓ Brought home the Old Locket) [15] Hand in (✓ Opened the Forgotten Footlocker) [16] Take it (Trial by Fire) [17] Take it (Roots and Teeth) [18] Take it (Up Close) [19] Take it (The Unbroken Oath) [20] Take it (The Gathering) [21] Take it (Empty Vessel) [22] Take it (The Long Shot) [23] Goblin Warren!* [24] Briarwood! [25] Greyvein Mine! [26] Thornwick Grove! [27] Underways! [28] Cinderdeep! [29] Ashen Bastion! [30] Sallow Fen! [31] Galecrown Spire! [32] Frostfang Pass! [33] Deepvault! [34] Hollow Gate! [35] Take it (Bats in the Belfry) [36] Take it (Back to the Warren)
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Hand in all; key Escape; go Training hall; press Talents and builds; press Ranger POINTS; press + (Leathers); press Ability bar"
```

```text
Call 13 of 70, run 0 of 40, about 0.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 42879 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 96 | ✕ | Slot 2 | Rogue 96 | ✕ | Slot 3 | Ranger 96 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Paladin | Rogue | Ranger | Ranger tree · 6 points Reset | Tier 1 | Eagle Eye | 3 / 3 | Aimed Shot reaches 1 tile farther per rank. (3 tiles farther total) | + | − | Steady Hand | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Tier 2 | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Yours | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Yours | Aimed Shot Roots what it hits for 1 turn. | Free once tier 3 opens. | Tier 4 | Spend 3 more points abov ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 96 [4] ✕ [5] Slot 2 Rogue 96 [6] ✕ [7] Slot 3 Ranger 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Paladin [15] Rogue [16] Ranger* [17] Reset [18] − (Eagle Eye) [19] − (Steady Hand) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Ability bar; key Escape; enter delve 91; idle"
```

```text
Call 14 of 70, run 3 of 40, about 0.2 hours played
You read an Escape Scroll, so the run is over: 312 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 114 of the Delve (An Antlered Stag got you), so the run is over: 389 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 108 of the Delve (Rustscab the Storm Elemental got you), so the run is over: 294 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 114. 5,055 gold, 396,040 XP and 33 items. Gained 4 Cold Stores, 1 Peat. Used 4 Rime. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | Rustscab the Storm Elemental got you | From floor 91 down to floor 108 | Your deepest is floor 114. | Kept 87,878 experience and 87 of 175 gold | Kept your best find: Iron Staff | Lost everything else you found since the last landing | Already up in the bucket: 215 gold and 5 items | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 6 worth least for 240 gold. | Jerkin of the Fox | Buckler | Sharp Greataxe | Patient Bow | Storm Ring | What did the work | Damage Aimed Shot 94%, Holy Strike 4%, Retribution 2%, Holy Wrath 1% | Healing Lay on Hands 35%, Stairs 28%, Potions 24%, Holy Strike 13% | Mana Critical hits 46%, Catch Breath 27%, Kills 11%, Potions 8%, Stairs 5% | Hits taken by you 66%, Guard 34% | Hurt most by Storm Elemental 49%, Snow Troll 27%, Ashen Marshal 9%
BUTTONS: [1] Back to town
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "say Build 1 Paladin/Rogue/Ranger from 91: fell 114 then 108, to an Antlered Stag and a Storm Elemental. First run ended on an auto Escape Scroll. Aimed Shot did 94 percent, so two of my three classes were basically along for the walk.; press Back to town; press Menu O"
```

```text
Call 15 of 70, run 3 of 40, about 0.2 hours played
Noted.
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Save for the boss | None | 1 of each | 2 of each | Auto drinks what you're carrying whenever it needs to. | Escape Scroll | Never | Under 15% | Under 25% | Once your Health drops under this, Auto reads an Escape Scroll the first moment nothing can see you, drinking Health Potions until then. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Hid ...("more" shows the rest)
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On (Mode)* [6] Careful (Mode) [7] Idle (Mode) [8] Off (Mode) [9] Off (Repeat) [10] On (Repeat)* [11] Never (Health Potion) [12] Under 25% (Health Potion) [13] Under 40% (Health Potion)* [14] Under 60% (Health Potion) [15] Never (Mana Potion) [16] Under 10% (Mana Potion) [17] Under 25% (Mana Potion) [18] Under 50% (Mana Potion)* [19] None (Save for the boss)* [20] 1 of each (Save for the boss) [21] 2 of each (Save for the boss) [22] Never (Escape Scroll) [23] Under 15% (Escape Scroll) [24] Under 25% (Escape Scroll)* [25] Off (Abilities) [26] On (Abilities)* [27] Choose abilities
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Off (Repeat); press Never (Escape Scroll); press Done O; go The old well; press How deep; more"
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "key Escape; items; more"
```

```text
Call 16 of 70, run 3 of 40, about 0.2 hours played
...den pocket (A pocket in your coat that nobody thinks to check).
The old well | 47934 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | The deepest each set of classes has got, and the level you were. The one you've got on is marked. | Floor Classes Your level Trips | 114 Paladin, Rogue, Ranger from floor 91 | usually around 111 100 3
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder [4] How deep*
```

```text
Call 17 of 70, run 3 of 40, about 0.2 hours played
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Bright Mace (rare, level 90, weapon): 18–22 damage, +3 weapon damage, +22 Health, +4 spell power | [chest] Weathered Chain Shirt (rare, level 97, chest): +8 armor, +5 spell power, +7 mana, +23 Health | [helmet] Raven Leather Cap (rare, level 81, helmet): +30 Health, +4% dodge, +5 armor | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 87, amulet): +21 Health, +27% gold found, +4% crit chance | [boots] Wayward Boots (rare, level 81, boots): +6% dodge, +5 armor, +20 Health | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health | [offhand] Gallows Buckler (rare, level 95, offhand): +12 armor, +22 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Proud Amulet (rare, level 95, amulet): +22 Health, +4% dodge, +7 mana {if equipped: +1 Health, +7 mana} | Jerkin (normal, level 113, chest): +22 Health {if equipped: -1 Health, -8 armor, -7 mana, -5 spell power} | Border Chain Shirt (rare, level 112, chest): +9 armor, +8 mana, +5% dodge {if equipped: -23 Health, +1 armor, +1 mana, -5 spell power} | Maul of Precision (magic, level 112, weapon): 30–39 damage, two-handed, +5% crit chance {if equipped: +11.5 damage, -44 Health, -12 armor, -4 spell power} | Mudlark Waders (unique, level 112, boots): +2% dodge, +8% gold found, +6% chance of magic or better gear, They leak, but somehow only coins ever get in. {if equipped: -20 Health, -5 armor} | Honest Buckler (rare, level 111, offhand): +12 armor, +5% dodge, +5 spell power {if equipped: -22 Health, +5 spell power} | Greataxe of the Fox (magic, level 109, weapon): 17–50 damage, two-handed, +5% dodge {if equipped: +10.5 damage, -44 Health, -12 armor, -4 spell power} | Bow of the Mind (magic, level 108, weapon): 13–25 damage, two-handed, Shoots anything in sight up to 5 tiles away, +8 mana {if equipped: -4 damage, -44 Health, -12 armor, +8 mana, -4 spell power} | Buckler (normal, level 106, offhand): +6 armor {if equipped: -22 Health, -6 armor} | Iron Staff (rare, level 106, weapon): 3–5 damage, two-handed, +20% spell damage, +13 spell power, +2 mana each time you kill something, +25 Health {if equipped: -19 damage, -19 Health, -12 armor, +9 spell power} | Gloves of the Mind (magic, level 102, gloves): +2% crit chance, +7 mana {if equipped: -3 damage, -21 Health, +7 mana, -4 spell power} | Gravedigger's Gloves (unique, level 102, gloves): +2% crit chance, +4 weapon damage, +12 Health, They're worn through at the knuckles. He dug a lot, and he argued more. {if equipped: +1 damage, -9 Health, -4 spell power} | Storm Ring (rare, level 102, ring): +10% XP earned, +30% gold found, +7 mana {if equipped: -21 Health, +7 mana, -4 spell power} | Amulet of the Mind (magic, level 101, amulet): +7 mana {if equipped: -21 Health, +7 mana} | Ring of Embers (magic, level 101, ring): +5 spell power {if equipped: -21 Health, +1 spell power} | Borrowed Boots (rare, level 99, boots): +2% dodge, +5% crit chance, +5 spell power, +6 armor {if equipped: -20 Health, +1 armor, +5 spell power} | Crooked Leather Cap (rare, level 99, helmet): +12 Health, +30% chance of magic or better gear, +6 armor {if equipped: -18 Health, +1 armor} | Leather Cap of the Scholar (magic, level 98, helmet): +12 Health, +10% XP earned {if equipped: -18 Health, -5 armor} (and 482 more, lower level)
That was all of it.
Millbrook | Biscuit | 47934 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then the Paladin's last talent. It starts with the Chapterhouse from Tobin (under In town). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 71 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 87 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 412 Rime, 27 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "say The well's records say deepest 114 with usually around 111, and the gear: unique Gravedigger's Gloves (102) and Mudlark Waders (112) are both marked worse than my level 80s rares. A unique that loses 20 Health is not the thrill I wanted.; wear Iron Staff 106; go Training hall; press 4; press 4; press 4; press Priest 96; press Put Priest in slot; press Necromancer 96; press Put Necromancer in slot; press Esotericist 96; press Put Esotericist in slot; press Ability bar"
```

```text
Call 18 of 70, run 3 of 40, about 0.2 hours played
Noted.
You equip Iron Staff (level 106) instead of Bright Mace. It needs both hands, so Gallows Buckler has come off.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 30 talent points to spend | 47934 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 30 | Last run | Ability bar · 1 / 5 | 1 | Empty | 2 | Empty | 3 | Empty | 4 | Empty | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Classes [4] Ability bar 3* [5] Talents and builds 30 [6] Last run [7] ✕ [8] + Throw Rock 2 mp [9] + Bandage 3 mp [10] 5 Catch Breath 0 mp [11] + Power Strike 3 mp
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Classes; press Priest 96; press Put Priest in slot; press Necromancer 96; press Put Necromancer in slot; press Esotericist 96; press Put Esotericist in slot; press Ability bar"
```

```text
Call 19 of 70, run 3 of 40, about 0.2 hours played
Training hall | Character level 100 | 30 talent points to spend | 47934 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Priest 96 | ✕ | Slot 2 | Necromancer 96 | ✕ | Slot 3 | Esotericist 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Blessing | 5 mp | ✕ | 3 | Guardian Spirit | 7 mp | ✕ | 4 | Radiance | 8 mp | ✕ | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 5 mp | 2 Blessing 5 mp | 3 Guardian Spirit 7 mp | 4 Radiance 8 mp | + Consecrate 8 mp | Necromancer | + Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Esotericist | + Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 96 [4] ✕ [5] Slot 2 Necromancer 96 [6] ✕ [7] Slot 3 Esotericist 96 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 5 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Mend 5 mp [23] 2 Blessing 5 mp [24] 3 Guardian Spirit 7 mp [25] 4 Radiance 8 mp [26] + Consecrate 8 mp [27] + Raise Dead 4 mp [28] + Bone Spear 3 mp [29] + Corpse Explosion 4 mp [30] + Army of the Dead 10 mp [31] + Recollection 2 mp [32] + Reprise 4 mp [33] + Litany 6 mp [34] + Forgotten Rite 10 mp
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press 2 Blessing; press 4 Radiance; press 5 Catch Breath; press + Raise Dead; press + Bone Spear; press + Corpse Explosion; press Talents and builds; press Necromancer; more"
```

```text
Call 20 of 70, run 3 of 40, about 0.2 hours played
That was all of it.
Training hall | Character level 100 | 30 talent points to spend | 47934 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Priest 96 | ✕ | Slot 2 | Necromancer 96 | ✕ | Slot 3 | Esotericist 96 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Necromancer POINTS | Esotericist POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons fall ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 96 [4] ✕ [5] Slot 2 Necromancer 96 [6] ✕ [7] Slot 3 Esotericist 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Priest POINTS [16] Necromancer POINTS* [17] Esotericist POINTS [18] + (Dark Pact) [19] + (Grave Dust) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Dark Pact); press + (Dark Pact); press + (Dark Pact); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sharp Bones); press + (Sharp Bones); press + (Sharp Bones); press Priest POINTS; more"
```

```text
Call 21 of 70, run 3 of 40, about 0.2 hours played
...s apart, it bursts for 4 damage, plus your spell power, on every enemy next to it. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Volatile | 0 / 3 | Corpse Explosion does 2 more damage per rank. | + | − | Shallow Graves | 0 / 3 | Corpses last 5 turns longer per rank. | + | − | Bone Archers | Milestone | Your Skeletons shoot at enemies up to 4 tiles away when nothing's next to them. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Sharpened Bone | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Rabble | 0 / 3 | Army of the Dead lasts 3 turns longer per rank. | + | − | Grim Harvest | Milestone | Corpse Explosion heals you 2 for each enemy it hits. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Deathly | 0 / 3 | +5% spell damage per rank. | + | − | Unliving | 0 / 3 | +4 max Health and +2 max mana per rank. | + | − | Bone Prison | Milestone | Bone Spear Roots everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Necromancer level 100, and the Necromancer's capstone trial | Lord of the Dead | Milestone | Capstone. Your summons add your spell power to every hit, and Skeletons from Raise Dead stay until they die. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 21 talent points to spend | 47934 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Priest 96 | ✕ | Slot 2 | Necromancer 96 | ✕ | Slot 3 | Esotericist 96 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Talents · 21 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Necromancer POINTS | Esotericist POINTS | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 96 [4] ✕ [5] Slot 2 Necromancer 96 [6] ✕ [7] Slot 3 Esotericist 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 21* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Priest POINTS* [16] Necromancer POINTS [17] Esotericist POINTS [18] + (Greater Mend) [19] + (Devotion) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Greater Mend); press + (Greater Mend); press + (Greater Mend); press + (Devotion); press + (Devotion); press + (Devotion); press + (Renewal); press + (Renewal); press + (Renewal); press + (Deep Mend); press + (Deep Mend); press + (Deep Mend); press Esotericist POINTS; more"
```

```text
Call 22 of 70, run 3 of 40, about 0.2 hours played
...Mend and Blessing cost 1 less mana. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Sanctity | 0 / 3 | +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Milestone | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes half that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save | That opens a new tier, and Bone Archers comes free with it: Your Skeletons shoot at enemies up to 4 tiles away when nothing's next to them.
Training hall | Character level 100 | 9 talent points to spend | 47934 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Priest 96 | ✕ | Slot 2 | Necromancer 96 | ✕ | Slot 3 | Esotericist 96 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Priest POINTS | Necromancer POINTS | Esotericist POINTS | Esotericist tree · 0 points | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise covers your next tw ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 96 [4] ✕ [5] Slot 2 Necromancer 96 [6] ✕ [7] Slot 3 Esotericist 96 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Priest POINTS [16] Necromancer POINTS [17] Esotericist POINTS* [18] + (Studious) [19] + (Obscure Lore) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Obscure Lore); press + (Obscure Lore); press + (Obscure Lore); press + (Insight); press + (Insight); press + (Insight); press + (Palimpsest); press + (Palimpsest); press + (Palimpsest); key Escape; enter delve 91; idle"
```

```text
Call 23 of 70, run 4 of 40, about 0.2 hours played
You fell on floor 95 of the Delve (An Animated Armor got you), so the run is over: 53 kills in all.
You fell | Back to town | An Animated Armor got you | From floor 91 down to floor 95 | Your deepest is floor 114. | Kept 3,805 experience and 50 of 101 gold | Kept your best find: Jerkin of Embers | Lost everything else you found | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 2 worth least for 80 gold. | What did the work | Damage Bone Spear 54%, Skeleton 19%, Judgment 18%, Corpse Explosion 7%, Your weapon 1% | Healing Potions 43%, Mend 40%, Lifebond 14%, Kills 3% | Mana Not repeating yourself 61%, Kills 31%, Potions 5%, Stairs 3% | Hits taken by you 90%, Skeleton 10% | Hurt most by Animated Armor 78%, Bandit Archer 7%, Initiate 7%
BUTTONS: [1] Back to town
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Back to town; say Build 2 Priest/Necro/Eso fell on 95, four floors in, to Animated Armor (78 percent of the damage I took). Trip gave me 3805 XP and one magic jerkin - pure loss. Skeletons only soaked 10 percent. Surprised how fast.; wear Bright Mace; wear Gallows Buckler; enter delve 91; idle"
```

```text
Call 24 of 70, run 5 of 40, about 0.2 hours played
Noted.
You equip Bright Mace (level 90) instead of Iron Staff.
You equip Gallows Buckler (level 95). You have another Gallows Buckler at level 90: say the level to pick that one.
You fell on floor 94 of the Delve (A Frost Wolf got you), so the run is over: 44 kills in all.
You fell | Back to town | A Frost Wolf got you | From floor 91 down to floor 94 | Your deepest is floor 114. | Kept 746 experience and 29 of 58 gold | Kept your best find: Buckler | Lost everything else you found | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | What did the work | Damage Your weapon 65%, Bone Spear 22%, Judgment 13%, Skeleton 1% | Healing Mend 33%, Potions 31%, Stairs 15%, Kills 12%, Lifebond 8% | Mana Not repeating yourself 75%, Stairs 25% | Hits taken by you 100% | Hurt most by Crossbowman 30%, Frost Wolf 22%, Fire Beetle 19% | Never used Corpse Explosion (not enough mana)
BUTTONS: [1] Back to town
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Back to town; go Training hall; press 4; press 4; press 4; press Classes; press Warrior 96; press Put Warrior in slot; press Mage 96; press Put Mage in slot; press Rogue 96; press Put Rogue in slot; press Ability bar"
```

```text
Call 25 of 70, run 5 of 40, about 0.2 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 30 talent points to spend | 48093 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Mage 96 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 30 | Last run | Classes | Adventurer 100POINTS | always | Warrior 96POINTS | slot 1 | Pyromancer 96 | Mage 96POINTS | slot 2 | Priest 96 | Druid 96 | Rogue 97 | Paladin 97 | Necromancer 96 | Esotericist 96 | Ranger 97 | Apothecary 96 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Mage out | Mage 96 | 0 of 213,917 XP | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +3 spell power | +2 mana | Magic Missile Spell ON YOUR BAR 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 36–39 (4–6 base, +25 spell power, +25% spell damage) | Arcane Blast Spell 7 mana · 2 turn cooldown | Goes off on an enemy up to 6 tiles away and hits everything in a 3x3 area. | Damage 38–41 (5–8 base, +25 spell power,  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Mage 96 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds 30 [10] Last run [11] Adventurer 100POINTS always [12] Warrior 96POINTS slot 1 [13] Pyromancer 96 [14] Mage 96POINTS slot 2* [15] Priest 96 [16] Druid 96 [17] Rogue 97 [18] Paladin 97 [19] Necromancer 96 [20] Esotericist 96 [21] Ranger 97 [22] Apothecary 96 [23] Take Mage out
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Rogue 97; press Put Rogue in slot; press Ability bar"
```

```text
Call 26 of 70, run 5 of 40, about 0.2 hours played
Training hall | Character level 100 | 30 talent points to spend | 48093 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Mage 96 | ✕ | Slot 3 | Rogue 97 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | War Cry | 4 mp | ✕ | 3 | Charge | 5 mp | ✕ | 4 | Cleave | 5 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Iron Strike 4 mp | 2 War Cry 4 mp | 3 Charge 5 mp | 4 Cleave 5 mp | Mage | 5 Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Mage 96 [6] ✕ [7] Slot 3 Rogue 97 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Iron Strike 4 mp [23] 2 War Cry 4 mp [24] 3 Charge 5 mp [25] 4 Cleave 5 mp [26] 5 Magic Missile 3 mp [27] + Arcane Blast 7 mp [28] + Blink 4 mp [29] + Mana Shield 3 mp [30] + Starfall 14 mp [31] + Backstab 2 mp [32] + Shadowstep 3 mp [33] + Mark for Death 3 mp [34] + Killing Spree 6 mp
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press 3 Charge; press 4 Cleave; press + Arcane Blast; press + Catch Breath; press Talents and builds; press Warrior; more; press Mage; more"
```

```text
Call 27 of 70, run 5 of 40, about 0.2 hours played
That was all of it.
That was all of it.
Training hall | Character level 100 | 30 talent points to spend | 48093 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Mage 96 | ✕ | Slot 3 | Rogue 97 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Mage POINTS | Rogue POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Mage 96 [6] ✕ [7] Slot 3 Rogue 97 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Mage POINTS* [17] Rogue POINTS [18] + (Focus) [19] + (Deep Reserves) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Focus); press + (Focus); press + (Focus); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Blastcraft); press + (Blastcraft); press + (Blastcraft); press + (Studious); press + (Studious); press + (Studious); press Warrior POINTS; more"
```

```text
Call 28 of 70, run 5 of 40, about 0.2 hours played
... | Milestone | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Milestone | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Save
Training hall | Character level 100 | 18 talent points to spend | 48093 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Mage 96 | ✕ | Slot 3 | Rogue 97 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Mage POINTS | Rogue POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free onc ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Mage 96 [6] ✕ [7] Slot 3 Rogue 97 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS* [16] Mage POINTS [17] Rogue POINTS [18] + (Heavy Blows) [19] + (Thick Skin) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); press Rogue POINTS; press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); press + (Opportunist); press + (Opportunist); press + (Opportunist)"
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Mage POINTS; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); key Escape; enter delve 91; idle"
```

```text
Call 29 of 70, run 5 of 40, about 0.2 hours played
Training hall | Character level 100 | 3 talent points to spend | 48093 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Mage 96 | ✕ | Slot 3 | Rogue 97 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Mage POINTS | Rogue POINTS | Rogue tree · 6 points Reset | Tier 1 | Sharp Edges | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 3 / 3 | Cutthroat gives 1 more mana per rank. (+3 mana total) | + | − | Quick Hands | Yours | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Yours | An enemy that dies while Bleeding counts ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Mage 96 [6] ✕ [7] Slot 3 Rogue 97 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Mage POINTS [17] Rogue POINTS* [18] Reset [19] + (Ruthless) [20] + (Cold Blood) [21] − (Opportunist) [22] + (Lingering Mark) [23] + (Serrated) [24] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [25] Delete [26] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [27] Delete [28] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [29] Delete [30] Build name [31] Save
```

```text
Call 30 of 70, run 6 of 40, about 0.3 hours played
You fell on floor 110 of the Delve (A Hollow Knight got you), so the run is over: 228 kills in all.
You fell | Back to town | A Hollow Knight got you | From floor 91 down to floor 110 | Your deepest is floor 114. | Kept 92,587 experience and 115 of 230 gold | Kept your best find: Mace of the Fox | Lost everything else you found since the last landing | Already up in the bucket: 224 gold and 5 items | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 6 worth least for 240 gold. | Ring of Precision | Grim Maul | Sturdy Boots | Boots of Precision | Harrow Leather Cap | What did the work | Damage Magic Missile 90%, Spell Echo 7%, Iron Strike 3%, Your weapon 1% | Healing Stairs 69%, Potions 31% | Mana Kills 31%, Critical hits 26%, Catch Breath 17%, Getting hit 17%, Stairs 8% | Hits taken by Guard 56%, you 44% | Hurt most by Patron 24%, Fallen Knight 17%, Hollow Knight 17% | Never used Arcane Blast (Magic Missile always goes first)
BUTTONS: [1] Back to town
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Back to town; say Build 3 Warrior/Mage/Rogue, no healer: 91 to 110, killed by a Hollow Knight. Huge surprise - nearly as good as the Paladin trio. Magic Missile did 90 percent. Arcane Blast was on my bar and never used because Missile always goes first, which I did not know until the end card said so.; say Take home from that trip: a Mace of the Fox, Ring of Precision, Grim Maul, boots, a cap, 92k XP on a level 100 who cannot use it. None of it beats my level 80s rares. I wanted one item that made me go oh.; go Training hall; press 4; press 4; press 4; press Classes; press Druid 96; press Put Druid in slot; press Pyromancer 96; press Put Pyromancer in slot; press Paladin 97; press Put Paladin in slot; press Ability bar"
```

```text
Call 31 of 70, run 6 of 40, about 0.3 hours played
Noted.
Noted.
Training hall | Character level 100 | 30 talent points to spend | 48672 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Pyromancer 96 | ✕ | Slot 3 | Paladin 97 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Thornskin | 5 mp | ✕ | 3 | Overgrowth | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Druid | 5 Entangle 3 mp | 1 Call Wolf 6 mp | 2 Thornskin 5 mp | 3 Overgrowth 6 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Paladin | + Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Pyromancer 96 [6] ✕ [7] Slot 3 Paladin 97 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Entangle 3 mp [23] 1 Call Wolf 6 mp [24] 2 Thornskin 5 mp [25] 3 Overgrowth 6 mp [26] + Firebolt 3 mp [27] + Fireball 8 mp [28] + Wildfire 6 mp [29] + Flashfire 8 mp [30] + Holy Strike 3 mp [31] + Lay on Hands 6 mp [32] + Shield Slam 4 mp [33] + Holy Wrath 7 mp
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press 2 Thornskin; press 3 Overgrowth; press 5 Entangle; press + Fireball; press + Lay on Hands; press + Holy Strike; press Talents and builds; press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press Pyromancer POINTS; more"
```

```text
Call 32 of 70, run 6 of 40, about 0.3 hours played
That was all of it.
Training hall | Character level 100 | 24 talent points to spend | 48672 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Pyromancer 96 | ✕ | Slot 3 | Paladin 97 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Pyromancer 96 [6] ✕ [7] Slot 3 Paladin 97 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Pyromancer POINTS* [17] Paladin POINTS [18] + (Kindling) [19] + (Hot Hands) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Build name [27] Save
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Kindling); press + (Kindling); press + (Kindling); press + (Pyre); press + (Pyre); press + (Pyre); press + (Searing); press + (Searing); press + (Searing); press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press Paladin POINTS; press + (Deep Well); press + (Deep Well); press + (Deep Well)"
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Benevolence); press + (Benevolence); press + (Benevolence); key Escape; enter delve 91; idle"
```

```text
Call 33 of 70, run 6 of 40, about 0.3 hours played
Training hall | Character level 100 | 9 talent points to spend | 48672 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Druid 96 | ✕ | Slot 2 | Pyromancer 96 | ✕ | Slot 3 | Paladin 97 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Paladin tree · 9 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank.  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Druid 96 [4] ✕ [5] Slot 2 Pyromancer 96 [6] ✕ [7] Slot 3 Paladin 97 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Pyromancer POINTS [17] Paladin POINTS* [18] Reset [19] − (Fortitude) [20] − (Righteous) [21] − (Deep Well) [22] + (Mercy) [23] + (Devotion) [24] + (Benevolence) [25] + (Heavy Shield) [26] + (Gleaming Shield) [27] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [28] Delete [29] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [30] Delete [31] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [32] Delete [33] Build name [34] Save
```

```text
Call 34 of 70, run 7 of 40, about 0.4 hours played
You fell on floor 99 of the Delve (A Fallen Knight got you), so the run is over: 123 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 91 down to floor 99 | Your deepest is floor 114. | Kept 6,441 experience and 94 of 189 gold | Lost everything else you found | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | What did the work | Damage Holy Strike 48%, Retribution 21%, Wolf 13%, Burning 8%, Fireball 6% | Healing Holy Strike 61%, Lay on Hands 17%, Potions 12%, Stairs 11% | Mana Catch Breath 34%, Fire Eater 26%, Kills 25%, Stairs 9%, Lay on Hands 6% | Hits taken by you 42%, Wolf 32%, Guard 26% | Hurt most by Fallen Knight 43%, Storm Elemental 36%, Siege Archer 18%
BUTTONS: [1] Back to town
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Back to town; say Build 4 Druid/Pyro/Paladin: 91 to 99, a Fallen Knight. Surprised me, I thought it would be sturdy. Trip brought home literally nothing but XP and 94 gold, not even a kept find. That is the worst feeling down here.; go Training hall; press 4; press 4; press 4; press Classes; press Paladin 97; press Put Paladin in slot; press Ability bar"
```

```text
Call 35 of 70, run 7 of 40, about 0.4 hours played
Noted.
Training hall | Character level 100 | 30 talent points to spend | 48766 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 97 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Lay on Hands | 6 mp | ✕ | 2 | Shield Slam | 4 mp | ✕ | 3 | Holy Wrath | 7 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Holy Strike | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 5 Holy Strike 3 mp | 1 Lay on Hands 6 mp | 2 Shield Slam 4 mp | 3 Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 97 [4] ✕ [5] Classes [6] Ability bar* [7] Talents and builds 30 [8] Last run [9] ✕ [10] ✕ [11] ✕ [12] ✕ [13] ✕ [14] + Throw Rock 2 mp [15] + Bandage 3 mp [16] 4 Catch Breath 0 mp [17] + Power Strike 3 mp [18] 5 Holy Strike 3 mp [19] 1 Lay on Hands 6 mp [20] 2 Shield Slam 4 mp [21] 3 Holy Wrath 7 mp
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Talents and builds; press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Mercy); press + (Mercy); press + (Mercy); press + (Devotion); press + (Devotion)"
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Devotion); press + (Benevolence); press + (Benevolence); press + (Benevolence); press + (Heavy Shield); press + (Heavy Shield); press + (Heavy Shield); press + (Gleaming Shield); press + (Gleaming Shield); press + (Gleaming Shield); press + (Sacred); press + (Sacred); press + (Sacred); press + (Unyielding); press + (Unyielding); press + (Unyielding)"
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "key Escape; enter delve 91; idle"
```

```text
Call 36 of 70, run 7 of 40, about 0.4 hours played
Training hall | Character level 100 | 16 talent points to spend | 48766 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 97 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 16 | Last run | Talents · 16 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Paladin tree · 14 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 3 / 3 | Lay on Hands comes back 2 turns sooner per rank. (6 turns sooner total) | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 2 / 3 | Lay on Hands heals 3% more of your max Health per rank. (6% more total) | + | − | Benevolence | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 97 [4] ✕ [5] Classes [6] Ability bar [7] Talents and builds 16* [8] Last run [9] Reset all [10] Adventurer POINTS [11] Paladin POINTS* [12] Reset [13] − (Fortitude) [14] − (Righteous) [15] − (Deep Well) [16] − (Mercy) [17] + (Devotion) [18] − (Devotion) [19] + (Benevolence) [20] + (Heavy Shield) [21] + (Gleaming Shield) [22] + (Wrathful) [23] + (Sacred) [24] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [25] Delete [26] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [27] Delete [28] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [29] Delete [30] Build name [31] Save
```

```text
Call 37 of 70, run 7 of 40, about 0.4 hours played
Training hall | Character level 100 | 48766 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 97 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds | Last run | Talents · 0 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Paladin | Paladin tree · 30 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 3 / 3 | Lay on Hands comes back 2 turns sooner per rank. (6 turns sooner total) | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 3 / 3 | Lay on Hands heals 3% more of your max Health per rank. (9% more total) | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 97 [4] ✕ [5] Classes [6] Ability bar [7] Talents and builds* [8] Last run [9] Reset all [10] Adventurer [11] Paladin* [12] Reset [13] − (Fortitude) [14] − (Righteous) [15] − (Deep Well) [16] − (Mercy) [17] − (Devotion) [18] − (Benevolence) [19] − (Heavy Shield) [20] − (Gleaming Shield) [21] − (Sacred) [22] − (Unyielding) [23] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [24] Delete [25] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [26] Delete [27] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [28] Delete [29] Build name [30] Save
```

```text
Call 38 of 70, run 8 of 40, about 0.4 hours played
You fell on floor 92 of the Delve (A Rotwood Treant got you), so the run is over: 15 kills in all.
You fell | Back to town | A Rotwood Treant got you | From floor 91 down to floor 92 | Your deepest is floor 114. | Kept 497 experience and 9 of 18 gold | Lost everything else you found | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | What did the work | Damage Your weapon 63%, Retribution 15%, Holy Strike 8%, Holy Wrath 7%, Shield Slam 6% | Healing Potions 49%, Holy Strike 35%, Stairs 13%, Holy Wrath 2% | Mana Catch Breath 47%, Potions 41%, Stairs 13% | Hits taken by you 78%, Guard 22% | Hurt most by Rotwood Treant 100% | Never used Lay on Hands (not enough mana)
BUTTONS: [1] Back to town
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Back to town; say Solo Paladin fell on 92, one floor in, to a Rotwood Treant (100 percent of damage). 15 kills. Lay on Hands was never used, not enough mana. I picked the class I thought would take it and it could not even pay for its own heal. Trying a Ranger alone too.; wear Moonlit Bow; go Training hall; press 4; press Classes; press Ranger 97; press Put Ranger in slot; press Ability bar"
```

```text
Call 39 of 70, run 8 of 40, about 0.4 hours played
Noted.
You equip Moonlit Bow (level 99) instead of Bright Mace. It needs both hands, so Gallows Buckler has come off.
Training hall | Character level 100 | 30 talent points to spend | 48775 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Ranger 97 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Snare Trap | 3 mp | ✕ | 2 | Volley | 5 mp | ✕ | 3 | Disengage | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Aimed Shot | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Ranger | 5 Aimed Shot 2 mp | 1 Snare Trap 3 mp | 2 Volley 5 mp | 3 Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Ranger 97 [4] ✕ [5] Classes [6] Ability bar* [7] Talents and builds 30 [8] Last run [9] ✕ [10] ✕ [11] ✕ [12] ✕ [13] ✕ [14] + Throw Rock 2 mp [15] + Bandage 3 mp [16] 4 Catch Breath 0 mp [17] + Power Strike 3 mp [18] 5 Aimed Shot 2 mp [19] 1 Snare Trap 3 mp [20] 2 Volley 5 mp [21] 3 Disengage 3 mp
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Talents and builds; press Ranger; press + (Eagle Eye); press + (Eagle Eye); press + (Eagle Eye); press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); press + (Leathers); press + (Leathers); press + (Leathers); press + (Long Shot); press + (Long Shot); press + (Long Shot); press + (Deadly Aim); press + (Deadly Aim)"
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Deadly Aim); press + (Bodkin Points); press + (Bodkin Points); press + (Bodkin Points); press + (Predator); press + (Predator); press + (Predator); press + (Fieldcraft); press + (Fieldcraft); press + (Fieldcraft); press + (Keen Edge); press + (Keen Edge); press + (Keen Edge); key Escape; enter delve 91; idle"
```

```text
Call 40 of 70, run 8 of 40, about 0.4 hours played
Training hall | Character level 100 | 16 talent points to spend | 48775 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Ranger 97 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 16 | Last run | Talents · 16 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Ranger POINTS | Ranger tree · 14 points Reset | Tier 1 | Eagle Eye | 3 / 3 | Aimed Shot reaches 1 tile farther per rank. (3 tiles farther total) | + | − | Steady Hand | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Tier 2 | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 3 / 3 | +1 armor per rank. (+3 armor total) | + | − | Hair Trigger | Yours | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Long Shot | 3 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. (15% more total) | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Ranger 97 [4] ✕ [5] Classes [6] Ability bar [7] Talents and builds 16* [8] Last run [9] Reset all [10] Adventurer POINTS [11] Ranger POINTS* [12] Reset [13] − (Eagle Eye) [14] − (Steady Hand) [15] + (Strong Snares) [16] − (Leathers) [17] − (Long Shot) [18] + (Barbed Arrows) [19] + (Deadly Aim) [20] − (Deadly Aim) [21] + (Fleet) [22] + (Bodkin Points) [23] + (Predator) [24] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [25] Delete [26] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [27] Delete [28] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [29] Delete [30] Build name [31] Save
```

```text
Call 41 of 70, run 9 of 40, about 0.4 hours played
You fell on floor 95 of the Delve (A Vault Guardian got you), so the run is over: 76 kills in all.
You fell | Back to town | A Vault Guardian got you | From floor 91 down to floor 95 | Your deepest is floor 114. | Kept 1,082 experience and 52 of 104 gold | Lost everything else you found | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 1 worth least for 41 gold. | What did the work | Damage Your weapon 66%, Aimed Shot 21%, Talents and gear 6%, Volley 6% | Healing Potions 61%, Stairs 39% | Mana Catch Breath 87%, Stairs 13% | Hits taken by you 100% | Hurt most by Vault Guardian 71%, Ice Archer 9%, Ash Cultist 8%
BUTTONS: [1] Back to town
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Back to town; say Solo Ranger: 91 to 95, Vault Guardian. Better than the solo Paladin but no heal. Solo at 100 is just not a thing down here, and Catch Breath was 87 percent of my mana.; wear Bright Mace; wear Gallows Buckler 95; go The old well; press How deep; more; key Escape; items"
```

```text
Call 42 of 70, run 9 of 40, about 0.4 hours played
Noted.
You equip Bright Mace (level 90) instead of Moonlit Bow.
You equip Gallows Buckler (level 95).
That was all of it.
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Bright Mace (rare, level 90, weapon): 18–22 damage, +3 weapon damage, +22 Health, +4 spell power | [chest] Weathered Chain Shirt (rare, level 97, chest): +8 armor, +5 spell power, +7 mana, +23 Health | [helmet] Raven Leather Cap (rare, level 81, helmet): +30 Health, +4% dodge, +5 armor | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 87, amulet): +21 Health, +27% gold found, +4% crit chance | [boots] Wayward Boots (rare, level 81, boots): +6% dodge, +5 armor, +20 Health | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health | [offhand] Gallows Buckler (rare, level 95, offhand): +12 armor, +22 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Biscuit's Chain Shirt (rare, level 87, chest): +12 armor, +21 Health, +7 mana {if equipped: -2 Health, +4 armor, -5 spell power} | Jerkin (normal, level 113, chest): +22 Health {if equipped: -1 Health, -8 armor, -7 mana, -5 spell power} | Maul of Precision (magic, level 112, weapon): 30–39 damage, two-handed, +5% crit chance {if equipped: +11.5 damage, -44 Health, -12 armor, -4 spell power} | Mudlark Waders (unique, level 112, boots): +2% dodge, +8% gold found, +6% chance of magic or better gear, They leak, but somehow only coins ever get in. {if equipped: -20 Health, -5 armor} | Honest Buckler (rare, level 111, offhand): +12 armor, +5% dodge, +5 spell power {if equipped: -22 Health, +5 spell power} | Mace of the Fox (magic, level 110, weapon): 21–25 damage, +5% dodge {if equipped: -22 Health, -4 spell power} | Greataxe of the Fox (magic, level 109, weapon): 17–50 damage, two-handed, +5% dodge {if equipped: +10.5 damage, -44 Health, -12 armor, -4 spell power} | Bow of the Mind (magic, level 108, weapon): 13–25 damage, two-handed, Shoots anything in sight up to 5 tiles away, +8 mana {if equipped: -4 damage, -44 Health, -12 armor, +8 mana, -4 spell power} | Buckler (normal, level 106, offhand): +6 armor {if equipped: -22 Health, -6 armor} | Gloves of the Mind (magic, level 102, gloves): +2% crit chance, +7 mana {if equipped: -3 damage, -21 Health, +7 mana, -4 spell power} | Gravedigger's Gloves (unique, level 102, gloves): +2% crit chance, +4 weapon damage, +12 Health, They're worn through at the knuckles. He dug a lot, and he argued more. {if equipped: +1 damage, -9 Health, -4 spell power} | Storm Ring (rare, level 102, ring): +10% XP earned, +30% gold found, +7 mana {if equipped: -21 Health, +7 mana, -4 spell power} | Sturdy Boots (magic, level 102, boots): +2% dodge, +6 armor {if equipped: -20 Health, +1 armor} | Harrow Leather Cap (rare, level 102, helmet): +12 Health, +5 spell power, +7 mana, +30% chance of magic or better gear {if equipped: -18 Health, -5 armor, +7 mana, +5 spell power} | Amulet of the Mind (magic, level 101, amulet): +7 mana {if equipped: -21 Health, +7 mana} | Ring of Embers (magic, level 101, ring): +5 spell power {if equipped: -21 Health, +1 spell power} | Crooked Leather Cap (rare, level 99, helmet): +12 Health, +30% chance of magic or better gear, +6 armor {if equipped: -18 Health, +1 armor} | Amulet of the Fox (magic, level 99, amulet): +5% dodge {if equipped: -21 Health} (and 481 more, lower level)
Millbrook | Biscuit | 48868 gold | Character level 100 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: you have an empty class slot. Put the Warrior in it at the training hall. Then your Raven Leather Cap is only item level 81. The smith makes level 100 gear for 410 gold a try, or 3,280 for a rare with a bonus you pick. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 71 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 87 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 412 Rime, 27 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "go Training hall; press 4; press Classes; press Paladin 97; press Put Paladin in slot; press Rogue 97; press Put Rogue in slot; press Ranger 97; press Put Ranger in slot; press Ability bar"
```

```text
Call 43 of 70, run 9 of 40, about 0.4 hours played
Training hall | Character level 100 | 30 talent points to spend | 48868 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 97 | ✕ | Slot 2 | Rogue 97 | ✕ | Slot 3 | Ranger 97 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Lay on Hands | 6 mp | ✕ | 2 | Shield Slam | 4 mp | ✕ | 3 | Holy Wrath | 7 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Holy Strike | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 5 Holy Strike 3 mp | 1 Lay on Hands 6 mp | 2 Shield Slam 4 mp | 3 Holy Wrath 7 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 97 [4] ✕ [5] Slot 2 Rogue 97 [6] ✕ [7] Slot 3 Ranger 97 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Holy Strike 3 mp [23] 1 Lay on Hands 6 mp [24] 2 Shield Slam 4 mp [25] 3 Holy Wrath 7 mp [26] + Backstab 2 mp [27] + Shadowstep 3 mp [28] + Mark for Death 3 mp [29] + Killing Spree 6 mp [30] + Aimed Shot 2 mp [31] + Snare Trap 3 mp [32] + Volley 5 mp [33] + Disengage 3 mp
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press 2 Shield Slam; press + Aimed Shot; press Talents and builds; press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence)"
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Gleaming Shield); press + (Gleaming Shield); press + (Gleaming Shield); press Rogue POINTS; press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); press + (Opportunist); press + (Opportunist); press + (Opportunist); press Ranger POINTS; press + (Eagle Eye); press + (Eagle Eye); press + (Eagle Eye); press + (Steady Hand); press + (Steady Hand)"
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press + (Steady Hand); press + (Long Shot); press + (Long Shot); press + (Long Shot); key Escape; press Menu O; press On (Repeat); press Done O; enter delve 91; idle"
```

```text
Call 44 of 70, run 9 of 40, about 0.4 hours played
Training hall | Character level 100 | 18 talent points to spend | 48868 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 97 | ✕ | Slot 2 | Rogue 97 | ✕ | Slot 3 | Ranger 97 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Paladin tree · 12 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (+15 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 97 [4] ✕ [5] Slot 2 Rogue 97 [6] ✕ [7] Slot 3 Ranger 97 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS* [16] Rogue POINTS [17] Ranger POINTS [18] Reset [19] − (Fortitude) [20] − (Righteous) [21] − (Deep Well) [22] + (Mercy) [23] + (Devotion) [24] − (Benevolence) [25] + (Heavy Shield) [26] + (Gleaming Shield) [27] + (Wrathful) [28] + (Sacred) [29] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [30] Delete [31] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [32] Delete [33] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [34] Delete [35] Build name [36] Save
```

```text
Call 45 of 70, run 9 of 40, about 0.4 hours played
Training hall | Character level 100 | 4 talent points to spend | 48868 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 97 | ✕ | Slot 2 | Rogue 97 | ✕ | Slot 3 | Ranger 97 | ✕ | Classes | Ability bar | Talents and builds 4 | Last run | Talents · 4 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Ranger POINTS | Ranger tree · 5 points Reset | Tier 1 | Eagle Eye | 3 / 3 | Aimed Shot reaches 1 tile farther per rank. (3 tiles farther total) | + | − | Steady Hand | 2 / 3 | +2% crit chance per rank. (+4% crit chance total) | + | − | Tier 2 | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Yours | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 1 more point above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aime ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 97 [4] ✕ [5] Slot 2 Rogue 97 [6] ✕ [7] Slot 3 Ranger 97 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 4* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Rogue POINTS [17] Ranger POINTS* [18] Reset [19] − (Eagle Eye) [20] + (Steady Hand) [21] − (Steady Hand) [22] + (Strong Snares) [23] + (Leathers) [24] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [25] Delete [26] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [27] Delete [28] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [29] Delete [30] Build name [31] Save
```

```text
Call 46 of 70, run 12 of 40, about 0.6 hours played
You fell on floor 110 of the Delve (The Forgemaster got you), so the run is over: 352 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 110 of the Delve (A Frost Wolf got you), so the run is over: 357 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 102 of the Delve (A Snow Troll got you), so the run is over: 150 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 110. 2,030 gold, 234,571 XP and 25 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | A Snow Troll got you | From floor 91 down to floor 102 | Your deepest is floor 114. | Kept 84,860 experience and 25 of 50 gold | Kept your best find: Border Mace | Lost everything else you found since the last landing | Already up in the bucket: 285 gold and 7 items | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 8 worth least for 328 gold. | Honest Tome | Widow's Jerkin | Leech Ring | Amulet of the Mind | Solemn Staff | Solemn Staff | Pale Buckler | What did the work | Damage Aimed Shot 91%, Holy Strike 4%, Retribution 3%, Your weapon 2%, Holy Wrath 1% | Healing Holy Strike 30%, Stairs 28%, Potions 21%, Lay on Hands 21% | Mana Critical hits 56%, Catch Breath 23%, Kills 12%, Stairs 6%, Lay on Hands 2% | Hits taken by you 56%, Guard 44% | Hurt most by Vault Guardian 54%, Snow Troll 46%
BUTTONS: [1] Back to town
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Back to town; say Paladin/Rogue/Ranger again, three trips: 110, 110, 102. So 114 was a good day. The Forgemaster, a Frost Wolf, a Snow Troll. To meet the floor 121 landing I would need a much better trip than any of those.; say One upgrade candidate: Maul of Precision from floor 112, 30-39 damage against my mace 18-22, but the game does not mark it up because it costs 44 Health. Trying it, since Aimed Shot is 91 percent of my damage.; wear Maul of Precision; enter delve 91; idle"
```

```text
Call 47 of 70, run 15 of 40, about 0.7 hours played
Noted.
Noted.
You equip Maul of Precision (level 112) instead of Bright Mace. It needs both hands, so Gallows Buckler has come off. You have another Maul of Precision at level 97 and 94 and 93 and 93: say the level to pick that one.
You fell on floor 110 of the Delve (An Initiate got you), so the run is over: 353 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 111 of the Delve (Bloodtooth the Crossbowman got you), so the run is over: 369 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 110 of the Delve (The Patron got you), so the run is over: 243 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 111. 2,142 gold, 326,311 XP and 23 items. Stopped: Glassblower (out of Herbs), Icehouse (out of Fish), Smelter (out of Ore), Restorer (out of Tools), Toolworks (out of Ingots).
You fell | Back to town | The Patron got you | From floor 91 down to floor 110 | Your deepest is floor 114. | Kept 120,269 experience and 129 of 259 gold | Kept your best find: Bright Chain Shirt | Lost everything else you found since the last landing | Already up in the bucket: 209 gold and 5 items | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 6 worth least for 241 gold. | Boots | Boots | Borrowed Jerkin | Amulet of the Fox | Faithful Staff | What did the work | Damage Aimed Shot 93%, Holy Strike 5%, Retribution 1%, Your weapon 1% | Healing Holy Strike 38%, Potions 26%, Lay on Hands 19%, Stairs 17% | Mana Critical hits 44%, Catch Breath 31%, Kills 16%, Stairs 6%, Lay on Hands 2% | Hits taken by you 63%, Guard 37% | Hurt most by Goblin 48%, Patron 25%, Hollow Seer 17%
BUTTONS: [1] Back to town
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "press Back to town; say Maul trips: 110, 111, 110. The steadiest run of the day, even with 44 less Health, so the ▲ marker was too cautious about it. It is the first Delve-level item that visibly mattered.; go The old well; press How deep"
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "more; key Escape; items"
```

```text
Call 48 of 70, run 15 of 40, about 0.7 hours played
Noted.
The old well | 53040 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | The deepest each set of classes has got, and the level you were. The one you've got on is marked. | Floor Classes Your level Trips | 114 Paladin, Rogue, Ranger from floor 91 | usually around 109 100 9 | 110 Warrior, Mage, Rogue from floor 91 100 1 | 99 Druid, Pyromancer, Paladin from floor 91 100 1 | 95 Priest, Necromancer, Esotericist from floor 91 | usually around 95 100 2 | 95 Ranger from floor 91 100 1 | 92 Paladin from floor 91 100 1
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder [4] How deep*
```

```text
Call 49 of 70, run 15 of 40, about 0.7 hours played
That was all of it.
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Maul of Precision (magic, level 112, weapon): 30–39 damage, two-handed, +5% crit chance | [chest] Weathered Chain Shirt (rare, level 97, chest): +8 armor, +5 spell power, +7 mana, +23 Health | [helmet] Raven Leather Cap (rare, level 81, helmet): +30 Health, +4% dodge, +5 armor | [gloves] Pale Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +21 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 87, amulet): +21 Health, +27% gold found, +4% crit chance | [boots] Wayward Boots (rare, level 81, boots): +6% dodge, +5 armor, +20 Health | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Winter Maul (rare, level 102, weapon): 28–36 damage, two-handed, +24 Health, +5% dodge, +7 mana {if equipped: -2.5 damage, +24 Health, +7 mana} | ▲ Proud Amulet (rare, level 95, amulet): +22 Health, +4% dodge, +7 mana {if equipped: +1 Health, +7 mana} | Jerkin (normal, level 113, chest): +22 Health {if equipped: -1 Health, -8 armor, -7 mana, -5 spell power, -12 % of a monster hit turned away} | Border Chain Shirt (rare, level 112, chest): +9 armor, +8 mana, +5% dodge {if equipped: -23 Health, +1 armor, +1 mana, -5 spell power} | Mudlark Waders (unique, level 112, boots): +2% dodge, +8% gold found, +6% chance of magic or better gear, They leak, but somehow only coins ever get in. {if equipped: -20 Health, -5 armor, -6 % of a monster hit turned away} | Leather Cap of the Scholar (magic, level 112, helmet): +13 Health, +11% XP earned {if equipped: -17 Health, -5 armor, -6 % of a monster hit turned away} | Wayward Gloves (rare, level 112, gloves): +2% crit chance, +5% dodge, +5 spell power {if equipped: -3 damage, -21 Health, +1 spell power} | Pale Leather Cap (rare, level 112, helmet): +13 Health, +5 spell power, +6 armor {if equipped: -17 Health, +1 armor, +5 spell power} | Honest Buckler (rare, level 111, offhand): +12 armor, +5% dodge, +5 spell power {if equipped: -30.5 damage, +12 armor, +5 spell power} | Mace of the Fox (magic, level 110, weapon): 21–25 damage, +5% dodge {if equipped: -11.5 damage} | Tome of the Fox (magic, level 110, offhand): +10% spell damage, +4 spell power, +5% dodge {if equipped: -30.5 damage, +4 spell power} | Greataxe of the Fox (magic, level 109, weapon): 17–50 damage, two-handed, +5% dodge {if equipped: -1 damage} | Bow of the Mind (magic, level 108, weapon): 13–25 damage, two-handed, Shoots anything in sight up to 5 tiles away, +8 mana {if equipped: -15.5 damage, +8 mana} | Gloves of the Mind (magic, level 102, gloves): +2% crit chance, +7 mana {if equipped: -3 damage, -21 Health, +7 mana, -4 spell power} | Storm Ring (rare, level 102, ring): +10% XP earned, +30% gold found, +7 mana {if equipped: -21 Health, +7 mana, -4 spell power} | Sturdy Boots (magic, level 102, boots): +2% dodge, +6 armor {if equipped: -20 Health, +1 armor} | Leech Ring (unique, level 102, ring): Your weapon hits heal you for 3% of the damage, +8 Health, A coiled silver leech, biting its own tail. It's fine. It's fed. {if equipped: -13 Health, -4 spell power} | Pale Amulet (rare, level 102, amulet): +24 Health, +30% chance of magic or better gear {if equipped: +3 Health} (and 482 more, lower level)
Millbrook | Biscuit | 53040 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then the Rogue's last talent. It starts with the Card den from Tobin (under In town). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 71 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 87 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 412 Rime, 27 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/delve2-100/play "say Makes sense: the end card (damage shares, never used, who hurt me) is the best page down there. Confusing: the How deep list does not say what killed each set, and the trip card never says what was waiting at a landing.; say Would I go back? Yes for the record, no for the loot. Wish: a unique that beats a rare, a landing reward that says out loud what it was, and something to spend 53000 gold on that helps down there.; journal Took six kinds of build down the Delve from floor 91. Paladin, Rogue and Ranger reached 114, but Aimed Shot did over 90 percent of the damage, and Warrior, Mage and Rogue with no healer got to 110, which I did not expect. Solo classes barely got off the stairs. The record list is what made me want one more go; the loot never did, except a floor 112 Maul that steadied me at 110 and 111. Read Never used on the end card."
```

```text
Call 50 of 70, run 15 of 40, about 0.7 hours played
Noted.
Noted.
Written in your journal.
Millbrook | Biscuit | 53040 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Kennel, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 71 Contraband, 18 Cinderstone, 90 Planks, 69 Steel, 11 Fittings, 87 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 412 Rime, 27 Cold Stores, 6 Goblin Peppers, 234 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Biscuit's Delve report** (15 trips, all from floor 91)

| Build | Fell on | What got me | Again? |
|---|---|---|---|
| Paladin, Rogue, Ranger (mace, buckler) | 114, 108; 110, 110, 102. One trip ended on an auto Escape Scroll | Stag, Storm Elemental, Forgemaster, Frost Wolf, Snow Troll | Yes |
| Same, floor 112 Maul | 110, 111, 110 | Initiate, Crossbowman, Patron | Yes |
| Priest, Necromancer, Esotericist | 95, 94 | Animated Armor, Frost Wolf; ran short of mana | No |
| Warrior, Mage, Rogue | 110 | Hollow Knight | Yes, big surprise |
| Druid, Pyromancer, Paladin | 99 | Fallen Knight (expected sturdier) | No |
| Paladin alone | 92 | Treant; never had mana for Lay on Hands | No |
| Ranger alone (bow) | 95 | Vault Guardian | No |

**Rewards:** not worth it over idling a dungeon, for gear. Mostly magic or plain pieces that lose to my level 80s to 90s rares. Uniques (Gravedigger's Gloves, Waders, Leech Ring) cost Health and weren't marked better. The level 112 Maul steadied me, though ▲ never flagged it. Lots of XP is useless at 100. Two falls kept no find.

**Fun?** The record list is: it made me want one more go. The loot is just a number. I never reached the floor 121 landing, and no end card told me what a landing had given. I didn't open The ladder, so can't judge its price.

**Page:** the end card is great, especially "Never used". Arcane Blast never fired because Magic Missile always went first. Aimed Shot did over 90% of the trio's damage, so its partners felt like passengers.

**I'd change:**
- Make uniques beat rares, or do something worth losing Health for.
- Announce the landing reward.
- Show what stopped each set on How deep.
- Give XP and gold a use at 100.

I'd go back tomorrow to beat 114.

```text
{"success":true,"message":"Report delivered to your caller."}
```
