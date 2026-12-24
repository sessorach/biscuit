# Biscuit tries late short versions

Started 2026-12-23 02:31 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/short-late/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: you'd just reached the Hollow Gate, level 100. Your real game is safe and carries on later.

You've met the Showground, the place off the west road where you fight by hand. It has a second tab now, `Short versions`: a whole dungeon squeezed onto one packed floor, with three ringleaders on it. Each ringleader gives everything on the floor an edge until they're down, and once all three are down you've won. Nothing notices you until you're within 4 squares or you hit it. It's a first version, and the designer wants to know if it's any good.

What we'd like you to do:

- `go showground; press Short versions` and have a look. Say what you make of it before you press anything.
- Try these, in any order: Frostfang Pass, the Galecrown Spire and the Hollow Gate. Give each one a few goes. Losing costs nothing.
- Before you move, look at the map and say who you're going for first and why. Then say afterwards if it was the right call.
- Play it yourself, a few turns at a time. `walk <x,y>` crosses open floor and stops when there's something to see.
- Change your gear, your bar or your talents between tries if you think it'd help, and say what made you.

What we'd love to know, using `say` as it happens: did it matter who you went for first? Could you pick your fights, or did everything land on you at once? Was it clear what killed you? Is it more fun than the bosses, or less? Too easy, too long, unfair? How does the pay feel next to idling the dungeon it's from? When something makes you laugh or swear, say that too.

There's no target and no rush. You have up to 110 calls. If you've had enough of one, move on and say why. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 300 words: for each one, how many tries and wins, who you went for first and whether it mattered, and what you'd change. End with whether you'd rather do this, a boss act, or leave a dungeon idling, and when.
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
/home/user/gamerquest/tools/petgamer/trials/short-late/play "notes; go showground; press Short versions"
```

```text
Call 1 of 110, run 0 of 10, about 0.0 hours played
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
The Showground | 83305 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | New | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | 44 | The Underways | New | 54 | Cinderdeep | New | 62 | The Ashen Bastion | New | 72 | Sallow Fen | New | 80 | Galecrown Spire | New | 87 | Frostfang Pass | New | 95 | The Deepvault | New | 100 | The Hollow Gate | New | Just Inside the Hollow Gate | Go in | "Don't look at the sky in there. Don't ask me why there's a sky in there." | From The Hollow Gate · level 100, about your level | One packed floor and three ringleaders. Each one gives everything on it an edge until you beat them, and once all three are down you're done. | The Drummer Everything hits a quarter harder. | The Armorer Everything takes a quarter less damage. | The Hexer Healing only does half as much for you. | Pays 160 Void Shards and 1800 gold. That's double, for the first win. A quarter more if you're out in 100 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New [12] 80 Galecrown Spire New [13] 87 Frostfang Pass New [14] 95 The Deepvault New [15] 100 The Hollow Gate New* [16] Go in
```

### 3

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "say First look at Short versions: love that it says up front what each ringleader does and that losing costs nothing. Healing halved by the Hexer sounds like the one I will hate. Double pay for a first win and a turn bonus are a nice carrot.; press 87 Frostfang; press 80 Galecrown; key Escape; key Escape; items"
```

```text
Call 2 of 110, run 0 of 10, about 0.0 hours played
Noted.
ON YOU: [ring] Storm Ring (rare, level 55, ring): +3 spell power, +15 Health, +7% XP earned | [weapon] Briar Hook (unique, level 81, weapon): 10–26 damage, 12% chance a weapon hit Roots the enemy for 2 turns, +3 weapon damage, Thorns grow back along the haft every spring, whatever you do. | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Storm Leather Cap (rare, level 74, helmet): +27 Health, +5 armor, +6 mana | [gloves] Quiet Gloves (rare, level 82, gloves): +2% crit chance, +3 weapon damage, +20 Health, +4% dodge | [amulet] Iron Amulet (rare, level 82, amulet): +4 spell power, +20 Health, +4% dodge | [boots] Bitter Boots (rare, level 89, boots): +2% dodge, +4% crit chance, +5 armor, +21 Health | [ring2] Grim Ring (rare, level 54, ring): +5 mana, +4% dodge, +14 Health | [offhand] Iron Buckler (rare, level 74, offhand): +10 armor, +4 spell power, +4% dodge
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Hollow Leather Cap (rare, level 93, helmet): +33 Health, +6 armor, +4% crit chance {if equipped: +6 Health, +1 armor, -6 mana} | ▲ Grim Ring (rare, level 83, ring): +4 spell power, +20 Health, +4% dodge {if equipped: +6 Health, -5 mana, +4 spell power} | Amulet of the Mind (magic, level 102, amulet): +7 mana {if equipped: -20 Health, +7 mana, -4 spell power} | Hand Axe of Embers (magic, level 101, weapon): 12–32 damage, +5 spell power {if equipped: +1 damage, +5 spell power} | Greataxe of the Fox (magic, level 99, weapon): 16–47 damage, two-handed, +5% dodge {if equipped: +10.5 damage, -10 armor, -4 spell power} | Bitter Short Sword (rare, level 99, weapon): 16–23 damage, +3 weapon damage, +5% dodge, +23 Health {if equipped: +1.5 damage, +23 Health} | Boots of the Mind (magic, level 98, boots): +2% dodge, +7 mana {if equipped: -21 Health, -5 armor, +7 mana} | Short Sword of Embers (magic, level 98, weapon): 15–23 damage, +5 spell power {if equipped: -2 damage, +5 spell power} | Ring of Fortune (magic, level 98, ring): +30% chance of magic or better gear {if equipped: -14 Health, -5 mana} | Chain Shirt of the Fox (magic, level 97, chest): +8 armor, +4% dodge {if equipped: -16 Health, +1 armor} | Jerkin of Embers (magic, level 97, chest): +19 Health, +5 spell power {if equipped: +3 Health, -7 armor, +5 spell power} | Leather Cap of the Mind (magic, level 97, helmet): +11 Health, +7 mana {if equipped: -16 Health, -5 armor, +1 mana} | Amulet of the Mind (magic, level 97, amulet): +7 mana {if equipped: -20 Health, +7 mana, -4 spell power} | Tome of Precision (magic, level 97, offhand): +10% spell damage, +4 spell power, +4% crit chance {if equipped: -10 armor} | Buckler of Embers (magic, level 97, offhand): +6 armor, +5 spell power {if equipped: -4 armor, +1 spell power} | Gloves of the Mind (magic, level 97, gloves): +2% crit chance, +7 mana {if equipped: -3 damage, -20 Health, +7 mana} | Gloves of Precision (magic, level 97, gloves): +6% crit chance {if equipped: -3 damage, -20 Health} | Sturdy Boots (magic, level 97, boots): +2% dodge, +6 armor {if equipped: -21 Health, +1 armor} (and 482 more, lower level)
Millbrook | Biscuit | 83305 gold | Character level 100 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (2 pieces, at the gear stand). Then the Warrior's last talent. It starts with the Barracks from Tobin (under In town). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 23 Scrap, 61 Timber, 46 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 39 Planks, 6 Ingots, 364 Steel, 53 Fittings, 829 Peat, 961 Fish, 33 Bricks, 547 Stormglass, 11 Lenses, 46 Rime, 193 Cold Stores, 57 Relics, 40 Restored Relics, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "wear Hollow Leather Cap; wear Grim Ring 83; go Training hall"
```

```text
Call 3 of 110, run 0 of 10, about 0.0 hours played
You equip Hollow Leather Cap (level 93) instead of Storm Leather Cap. You have another Hollow Leather Cap at level 80: say the level to pick that one.
You equip Grim Ring (level 83) instead of Grim Ring.
Training hall | Character level 100 | 3 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Druid 93 | ✕ | Classes | Ability bar | Talents and builds 3 | Classes | Adventurer 100POINTS | always | Warrior 96POINTS | slot 1 | Pyromancer 81 | Mage 48 | Priest 96POINTS | slot 2 | Druid 93POINTS | slot 3 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 96 | 128,085 of 213,917 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +7 Health | +2 armor | +3 weapon damage · next point at level 97 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 160% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 30–56 (160% of your weapon's 19–35) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softe ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Druid 93 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 3 [12] Adventurer 100POINTS always [13] Warrior 96POINTS slot 1* [14] Pyromancer 81 [15] Mage 48 [16] Priest 96POINTS slot 2 [17] Druid 93POINTS slot 3 [18] Take Warrior out
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press Talents and builds; more"
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press Ability bar; more"
```

```text
Call 4 of 110, run 0 of 10, about 0.0 hours played
...r for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 29–53 (150% of your weapon's 19–35) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 17–32 (90% of your weapon's 19–35) | Bloodlust 6 mana · 12 turn cooldown | For 6 turns, every hit you land heals 2 Health and gives you 1 mana.
Training hall | Character level 100 | 3 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Druid 93 | ✕ | Classes | Ability bar | Talents and builds 3 | Talents · 3 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Druid POINTS | Warrior tree · 8 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 2 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. (+2 mana total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3 o ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Druid 93 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Druid POINTS [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin) [20] + (Rallying Cry) [21] + (Battle Rhythm) [22] − (Battle Rhythm) [23] + (Wide Cleave) [24] + (Iron Skin)
```

```text
Call 5 of 110, run 0 of 10, about 0.0 hours played
...pens. | Tier 4 | Spend 1 more point above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 4 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 7 more points above | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 10 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 100 | 3 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Druid 93 | ✕ | Classes | Ability bar | Talents and builds 3 | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | + Bloodlust 6 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Druid | 5 Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Druid 93 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 3 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] + Bloodlust 6 mp [26] 1 Mend 4 mp [27] + Blessing 4 mp [28] 2 Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] 5 Entangle 3 mp [32] + Call Wolf 6 mp [33] + Thornskin 5 mp [34] + Overgrowth 6 mp
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press Talents and builds; press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); key Escape; go showground; press Short versions; press 87 Frostfang"
```

```text
Call 6 of 110, run 0 of 10, about 0.0 hours played
The Showground | 83305 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | New | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | 44 | The Underways | New | 54 | Cinderdeep | New | 62 | The Ashen Bastion | New | 72 | Sallow Fen | New | 80 | Galecrown Spire | New | 87 | Frostfang Pass | New | 95 | The Deepvault | New | 100 | The Hollow Gate | New | Every Wolf in Frostfang | Go in | "I asked for some wolves. Nobody told me how many was some." | From Frostfang Pass · level 87, well under you | One packed floor and three ringleaders. Each one gives everything on it an edge until you beat them, and once all three are down you're done. | The Crier Another pack turns up every 25 turns. | The Lookout Wake one pack and the ones near it come too. | The Drummer Everything hits a quarter harder. | Pays 160 Rime and 1600 gold. That's double, for the first win. A quarter more if you're out in 100 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New [12] 80 Galecrown Spire New [13] 87 Frostfang Pass New* [14] 95 The Deepvault New [15] 100 The Hollow Gate New [16] Go in
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "say Frostfang card: the Crier spawns a pack every 25 turns, the Lookout chains packs, the Drummer hits harder. It reads clearly and I can already plan from it.; press Go in"
```

```text
Call 7 of 110, run 1 of 10, about 0.0 hours played
Noted.
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 9  ######..........
10  ######...#......
11  ######...###....
12  #####...####....
13  ####...######...
14  ####...######...
15  ###....#######..
16  ###...#########.
17  ###.@.##########
18  ###...##########
19  ################
20  ################
21  ################
22  ################
23  ################
@ you at 4,17. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,2, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
You: 233/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: Every Wolf in Frostfang. / "I asked for some wolves. Nobody told me how many was some." / Three ringleaders. Beat all of them and you're done.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "say Plan: Thornspine the Lookout first. It is the closest, and with packs not joining in I can choose my fights. Then the Crier before he floods the floor, Drummer last.; walk 14,5"
```

```text
Call 8 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 9 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 9  ######..........
10  ######...#......
11  ######...###....
12  #####...####....
13  ####...######...
14  ####...######...
15  ###....#######..
16  ###...#########.
17  ###.@.##########
18  ###...##########
19  ################
20  ################
21  ################
22  ################
23  ################
@ you at 4,17. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,2, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
You: 233/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 8,13"
```

```text
Call 10 of 110, run 1 of 10, about 0.0 hours played
You can't get to that square.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 9  ######..........
10  ######...#......
11  ######...###....
12  #####...####....
13  ####...######...
14  ####...######...
15  ###....#######..
16  ###...#########.
17  ###.@.##########
18  ###...##########
19  ################
20  ################
21  ################
22  ################
23  ################
@ you at 4,17. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,2, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
You: 233/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 10,17"
```

```text
Call 11 of 110, run 1 of 10, about 0.0 hours played
You can't get to that square.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 9  ######..........
10  ######...#......
11  ######...###....
12  #####...####....
13  ####...######...
14  ####...######...
15  ###....#######..
16  ###...#########.
17  ###.@.##########
18  ###...##########
19  ################
20  ################
21  ################
22  ################
23  ################
@ you at 4,17. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,2, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
You: 233/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 12,9"
```

```text
Call 12 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 4  #######.aa.###.....
 5  ########....####...
 6  ########...####....
 7  ########...####....
 8  ########.#...#.....
 9  ######.............
10  ######...#.........
11  ######...###.......
12  #####..@####.......
13  ####...######......
14  ####...######......
15  ###....#######.....
16  ###...#########....
17  ###...#############
18  ###...#############
19  ###################
20  ###################
@ you at 7,12. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,2, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
Asleep: 2 (Frost Wolf), nearest at 9,4, 8 squares off
You: 233/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 12,3"
```

```text
Call 13 of 110, run 1 of 10, about 0.0 hours played
You can't get to that square.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 4  #######.aa.###.....
 5  ########....####...
 6  ########...####....
 7  ########...####....
 8  ########.#...#.....
 9  ######.............
10  ######...#.........
11  ######...###.......
12  #####..@####.......
13  ####...######......
14  ####...######......
15  ###....#######.....
16  ###...#########....
17  ###...#############
18  ###...#############
19  ###################
20  ###################
@ you at 7,12. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,2, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
Asleep: 2 (Frost Wolf), nearest at 9,4, 8 squares off
You: 233/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 14,9"
```

```text
Call 14 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 3  #######.aa.###.....#
 4  #######.aa.###.....#
 5  ########....####....
 6  ########...####.....
 7  ########...####.....
 8  ########.#...#......
 9  ######..............
10  ######...#..........
11  ######..@###........
12  #####...####........
13  ####...######.......
14  ####...######.......
15  ###....#######......
16  ###...#########....#
17  ###...##############
18  ###...##############
19  ####################
@ you at 8,11. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,2, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
Asleep: 4 (Frost Wolf), nearest at 9,4, 7 squares off
You: 233/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 11,8; walk 11,5"
```

```text
Call 15 of 110, run 1 of 10, about 0.0 hours played
They've noticed you.
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####2....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########...####......
 8  ########.#...#.......
 9  ######...@...AA......
10  ######...#...........
11  ######...###.........
12  #####...####.........
13  ####...######..AA....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,2, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 13,9 (100%), Frost Wolf at 14,9 (100%), Frost Wolf at 15,13 (100%), Frost Wolf at 16,13 (100%)
You: 233/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: The Lookout whistles, and the next lot come too.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Entangle; use Guardian Spirit; rest; use Iron Strike; use Iron Strike; step right"
```

```text
Call 16 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 9 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####2....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########...####......
 8  ########.#...#.......
 9  ######...@...A.......
10  ######...#...A.......
11  ######...###.........
12  #####...####.........
13  ####...######..A.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,2, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 13,9 (100%), Frost Wolf at 13,10 (100%), Frost Wolf at 15,13 (100%)
You: 233/233 Health, 18/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: The Frost Wolf is Rooted.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest; rest; use Iron Strike; use Iron Strike; rest"
```

```text
Call 17 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 10 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.2...#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########...####......
 8  ########.#...#.......
 9  ######...@...AB......
10  ######...#...........
11  ######...###A........
12  #####...####.A.......
13  ####...######..B.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 15,3, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 12,11 (100%), Frost Wolf at 13,12 (100%), Frost Wolf at 13,9 (100%), Snow Troll at 14,9 (100%), Snow Troll at 15,13 (100%)
You: 233/233 Health, 18/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest; rest"
```

```text
Call 18 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 11 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###..2..#.
 5  ########....####.....
 6  ########...####......
 7  ########..A####......
 8  ########.#...#.......
 9  ######...@...A.......
10  ######...#.A.B.......
11  ######...###.........
12  #####...####.AB......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 16,4, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 11,10 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 13,12 (100%), Snow Troll at 13,10 (100%), Frost Wolf at 13,9 (100%), Snow Troll at 14,12 (100%)
You: 233/233 Health, 18/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest; use Iron Strike; use Iron Strike; use Entangle; rest; use Iron Strike; rest; use Iron Strike"
```

```text
Call 19 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 12 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####2....
 6  ########...####......
 7  ########..A####......
 8  ########A#A..#.......
 9  ######...@..A..AAA...
10  ######...#A.B........
11  ######...###AB.......
12  #####...####.A.......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 16,5, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,10 (100%), Frost Wolf at 10,8 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 12,11 (100%), Snow Troll at 12,10 (100%), Frost Wolf at 12,9 (100%), Frost Wolf at 13,12 (100%), Snow Troll at 13,11 (100%), Frost Wolf at 15,9 (100%), Frost Wolf at 16,9 (100%), Frost Wolf at 17,9 (100%)
You: 233/233 Health, 18/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "say The whistle message is great, it told me exactly why the second lot came. But my call stops every time more wake, which is fine. Wolves are coming from three sides.; rest; rest; use Iron Strike; use Iron Strike"
```

```text
Call 20 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 21 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 12 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####2....
 6  ########...####......
 7  ########..A####......
 8  ########A#A..#.......
 9  ######...@..A..AAA...
10  ######...#A.B........
11  ######...###AB.......
12  #####...####.A.......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 16,5, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,10 (100%), Frost Wolf at 10,8 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 12,11 (100%), Snow Troll at 12,10 (100%), Frost Wolf at 12,9 (100%), Frost Wolf at 13,12 (100%), Snow Troll at 13,11 (100%), Frost Wolf at 15,9 (100%), Frost Wolf at 16,9 (100%), Frost Wolf at 17,9 (100%)
You: 233/233 Health, 18/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest"
```

```text
Call 22 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 13 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####2.....
 7  ########A.A####......
 8  ########A#AA.#.......
 9  ######...@.B.B.......
10  ######...#AA..AAA....
11  ######...###AB.......
12  #####...####.........
13  ####...######..A.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 15,6, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,10 (100%), Frost Wolf at 10,8 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Snow Troll at 11,9 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Frost Wolf at 12,11 (100%), Snow Troll at 13,11 (100%), Snow Troll at 13,9 (100%), Frost Wolf at 14,10 (100%)
You: 222/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: The Frost Wolf hits you for 5. / Your Guard soaks up the Frost Wolf's hit. / The Frost Wolf hits you for 6.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike"
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike; use Guardian Spirit; rest; use Iron Strike; rest; use Iron Strike; rest; use Iron Strike; use Mend"
```

```text
Call 23 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 14 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####2.....
 8  ########A#BA.#.......
 9  ######...@A..B.AA....
10  ######...#AAB........
11  ######...###BAAA.....
12  #####...####.AA......
13  ####...######..A.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 15,7, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,9 (100%), Snow Troll at 10,8 (100%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Snow Troll at 12,11 (100%), Snow Troll at 12,10 (100%), Frost Wolf at 13,12 (100%), Snow Troll at 13,9 (100%)
You: 225/233 Health, 19/21 mana, 15 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: You hit the Frost Wolf for 35. / The Frost Wolf is down. / You dodge the Frost Wolf's attack. / Your Guard soaks up the Frost Wolf's hit.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 24 of 110, run 1 of 10, about 0.0 hours played
Iron Strike is recharging (2 turns).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 14 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####2.....
 8  ########A#BA.#.......
 9  ######...@A..B.AA....
10  ######...#AAB........
11  ######...###BAAA.....
12  #####...####.AA......
13  ####...######..A.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 15,7, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,9 (100%), Snow Troll at 10,8 (100%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Snow Troll at 12,11 (100%), Snow Troll at 12,10 (100%), Frost Wolf at 13,12 (100%), Snow Troll at 13,9 (100%)
You: 225/233 Health, 19/21 mana, 15 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: Iron Strike is recharging (2 turns).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Guardian Spirit; rest; use Iron Strike; rest; rest; use Iron Strike"
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest; rest; use Iron Strike; rest; rest; use Iron Strike; rest; rest"
```

```text
Call 25 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 15 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#BA.#2......
 9  ######...@AB...A.....
10  ######...#AABAAA.....
11  ######...###BAA......
12  #####...####.AA......
13  ####...######..A.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 14,8, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,9 (100%), Snow Troll at 10,8 (100%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Snow Troll at 11,9 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Snow Troll at 12,11 (100%), Snow Troll at 12,10 (100%), Frost Wolf at 13,12 (100%)
You: 225/233 Health, 18/21 mana, 6 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready in 25, 7 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: Guardian Spirit. / You dodge the Frost Wolf's attack. / You dodge the Snow Troll's attack. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 26 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 16 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#BA.#.......
 9  ######...@ABA2AA.....
10  ######...#AABAAA.....
11  ######...###BA.......
12  #####...####.AA......
13  ####...######..A.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 13,9, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,9 (100%), Snow Troll at 10,8 (100%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Snow Troll at 11,9 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Snow Troll at 12,11 (100%), Snow Troll at 12,10 (100%), Frost Wolf at 12,9 (100%)
You: 216/233 Health, 21/21 mana, 2 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready in 24, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: Your Guard soaks up the Frost Wolf's hit. / The Snow Troll hits you for 9. / You dodge the Frost Wolf's attack. / Your Guard soaks up the Frost Wolf's hit. / Thornspine the Lookout is here. Vampiric: heals for half the damage it deals.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike"
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest; rest; rest; rest; rest"
```

```text
Call 27 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 17 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#BA2#.......
 9  ######...@ABAAAA.....
10  ######...#AABAA......
11  ######...###BAA......
12  #####...####.AA......
13  ####...######..A.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 12,8, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,9 (100%), Snow Troll at 10,8 (39%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Snow Troll at 11,9 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Thornspine the Lookout at 12,8 (100%), Snow Troll at 12,11 (100%), Snow Troll at 12,10 (100%)
You: 216/233 Health, 21/21 mana, 12 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready in 23, 7 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: You hit the Snow Troll for 50. / Your Guard soaks up the Frost Wolf's hit. / You dodge the Snow Troll's attack. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 28 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 22 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#BA2#.......
 9  ######...@ABAAAA.....
10  ######...#AABAA......
11  ######...###BAA......
12  #####...####.AA......
13  ####...######..A.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 12,8, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,9 (100%), Snow Troll at 10,8 (39%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Snow Troll at 11,9 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Thornspine the Lookout at 12,8 (100%), Snow Troll at 12,11 (100%), Snow Troll at 12,10 (100%)
You: 166/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready in 18, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: Your Guard soaks up the Frost Wolf's hit. / The Frost Wolf hits you for 6. / You dodge the Frost Wolf's attack. / The Snow Troll hits you for 5. / Your Guard soaks up the Frost Wolf's hit. / You dodge the Frost Wolf's attack. / You dodge the Frost Wolf's attack. / The Snow Troll hits you for 6. / Your Guard soaks up the Frost Wolf's hit. / The Frost Wolf hits you for 3. / The Frost Wolf hits you for 6. / The Snow Troll hits you for 1. / The Frost Wolf hits you for 4. / The Frost Wolf hits you for 7. / The Frost Wolf hits you for 5. / The Snow Troll hits you for 2. / You dodge the Frost Wolf's attack. / The Frost Wolf hits you for 5.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "say My mistake: rest does nothing for me in here, I was standing still while wolves chewed me. Step into them to swing. Wolves tickle, so this is a long queue more than a danger so far.; use Iron Strike; step right; step right; use Iron Strike; step right; step right; use Iron Strike; step right; step right"
```

```text
Call 29 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike; step right; step right; say Note: rest does nothing for me, I was standing still while wolves chewed me. Stepping into them swings."
```

```text
Call 30 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 31 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 25 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#BA2#.......
 9  ######...@BBAAA......
10  ######...#AAAAA......
11  ######...###AAA......
12  #####...####.A.......
13  ####...######..A.....
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 12,8, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Snow Troll at 10,9 (100%), Snow Troll at 10,8 (100%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Snow Troll at 11,9 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Thornspine the Lookout at 12,8 (100%), Frost Wolf at 12,9 (100%), Frost Wolf at 12,11 (100%)
You: 163/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready in 15, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: You hit the Snow Troll for 51. / The Snow Troll is down. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit. / You dodge the Frost Wolf's attack. / You hit the Frost Wolf for 25. / The Frost Wolf is down. / Your Guard soaks up the Snow Troll's hit. / Your Guard soaks up the Frost Wolf's hit. / You dodge the Frost Wolf's attack. / You hit the Frost Wolf for 29. / The Frost Wolf is down. / The Snow Troll hits you for 10. / Your Guard soaks up the Frost Wolf's hit. / The Frost Wolf hits you for 2. / The Crier shouts for more, and another pack comes running.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike; step right; step right; use Iron Strike; step right; step right; use Iron Strike; step right; step right; use Mend"
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 32 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 30 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#BA2#.......
 9  ######...@BAAAA......
10  ######...#AAAAA......
11  ######...###AAA......
12  #####...####.AA......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 12,8, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Snow Troll at 10,9 (18%), Snow Troll at 10,8 (100%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 11,9 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Thornspine the Lookout at 12,8 (100%), Frost Wolf at 12,9 (100%), Frost Wolf at 12,11 (100%)
You: 109/233 Health, 21/21 mana, 22 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready in 10, 7 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: The Snow Troll hits you for 5. / The Frost Wolf hits you for 4. / The Frost Wolf hits you for 5. / You hit the Snow Troll for 20. / The Snow Troll hits you for 12. / The Snow Troll hits you for 4. / You dodge the Frost Wolf's attack. / The Frost Wolf hits you for 6. / Critical! You hit the Snow Troll for 81. / The Snow Troll is down. / You dodge the Snow Troll's attack. / You dodge the Frost Wolf's attack. / You dodge the Frost Wolf's attack. / You hit the Snow Troll for 25. / Your Guard soaks up the Snow Troll's hit. / Your Guard soaks up the Snow Troll's hit. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 33 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 30 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#BA2#.......
 9  ######...@BAAAA......
10  ######...#AAAAA......
11  ######...###AAA......
12  #####...####.AA......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 12,8, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Snow Troll at 10,9 (18%), Snow Troll at 10,8 (100%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 11,9 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Thornspine the Lookout at 12,8 (100%), Frost Wolf at 12,9 (100%), Frost Wolf at 12,11 (100%)
You: 109/233 Health, 21/21 mana, 22 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready in 10, 7 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Mend; use Catch Breath; step right; use Iron Strike; step right; step right; use Mend; use Iron Strike; step right"
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 34 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Every Wolf in Frostfang | Level 87 · turn 32 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#B2A#.......
 9  ######...@AAAAA......
10  ######...#AAAAA......
11  ######...###AAA......
12  #####...####.AA......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 11,8, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Snow Troll at 10,8 (100%), Frost Wolf at 10,9 (100%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Thornspine the Lookout at 11,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 11,9 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Frost Wolf at 12,9 (100%), Frost Wolf at 12,8 (100%), Frost Wolf at 12,11 (100%)
You: 146/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready in 8, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), Entangle (ready, 3 mana).
Log: The Snow Troll is down. / Mend. / You dodge the Snow Troll's attack. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit. / Catch Breath. / The Snow Troll hits you for 2. / Your Guard soaks up the Frost Wolf's hit. / The Frost Wolf hits you for 4. / The Frost Wolf hits you for 5.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 35 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 32 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#B2A#.......
 9  ######...@AAAAA......
10  ######...#AAAAA......
11  ######...###AAA......
12  #####...####.AA......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout at 11,8, wake one pack and the ones near it come too ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Snow Troll at 10,8 (100%), Frost Wolf at 10,9 (100%), Frost Wolf at 10,10 (100%), Frost Wolf at 8,8 (100%), Thornspine the Lookout at 11,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 11,9 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Frost Wolf at 12,9 (100%), Frost Wolf at 12,8 (100%), Frost Wolf at 12,11 (100%)
You: 146/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready in 8, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (3 kills off, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike at 10,8; step up-right; step up-right; use Iron Strike at 10,8; step up-right; step right; use Iron Strike; step right"
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Mend; step right; step up-right; use Iron Strike; step right; step up-right"
```

```text
Call 36 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 40 | Crier | more keep coming | Lookout | down | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#AAA#.......
 9  ######...@AAAB.......
10  ######...#AAA........
11  ######...###AA.......
12  #####...####.AA......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Ice Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout (down) ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,10 (100%), Frost Wolf at 10,8 (100%), Frost Wolf at 10,9 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 11,9 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Frost Wolf at 12,9 (100%), Frost Wolf at 12,11 (100%), Frost Wolf at 12,10 (100%)
You: 174/233 Health, 21/21 mana. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready in 1, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: Your Guard soaks up the Frost Wolf's hit. / You hit the Frost Wolf for 32. / The Frost Wolf is down. / Your Guard soaks up the Frost Wolf's hit. / You dodge the Frost Wolf's attack. / You dodge the Frost Wolf's attack. / You hit the Frost Wolf for 34. / The Frost Wolf is down. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit. / You hit the Frost Wolf for 31. / The Frost Wolf is down. / The whole crowd is on its feet. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit. / The Frost Wolf hits you for 3. / The Ice Archer shoots you for 3.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 37 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 46 | Crier | more keep coming | Lookout | down | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#AA.#.......
 9  ######...@A..B.......
10  ######...#AAA........
11  ######...###A........
12  #####...####.A.......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Ice Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout (down) ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,10 (100%), Frost Wolf at 10,9 (100%), Frost Wolf at 10,8 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 12,11 (100%), Frost Wolf at 12,10 (100%), Frost Wolf at 13,12 (100%), Ice Archer at 13,9 (100%, shoots)
You: 194/233 Health, 21/21 mana, 4 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: Critical! You hit the Frost Wolf for 84. / The Frost Wolf is down. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Ice Archer's hit. / You hit the Frost Wolf for 35. / The Frost Wolf is down. / You dodge the Frost Wolf's attack. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Frost Wolf's hit. / Your Guard soaks up the Ice Archer's hit. / Critical! You hit the Frost Wolf for 70. / The Frost Wolf is down. / Your Guard soaks up the Frost Wolf's hit. / The Frost Wolf hits you for 4. / Your Guard soaks up the Frost Wolf's hit. / You dodge the Ice Archer's arrow.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "say Lookout down around turn 40 and the crowd stood up, that felt good. He walked straight to me, so going for him first cost nothing. Wolves are no danger to a geared Warrior at all.; use Guardian Spirit; use Iron Strike; step right; step right; use Iron Strike; step right; step right; use Iron Strike; step right"
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 38 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 39 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 46 | Crier | more keep coming | Lookout | down | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#AA.#.......
 9  ######...@A..B.......
10  ######...#AAA........
11  ######...###A........
12  #####...####.A.......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Ice Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout (down) ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,10 (100%), Frost Wolf at 10,9 (100%), Frost Wolf at 10,8 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 8,7 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 12,11 (100%), Frost Wolf at 12,10 (100%), Frost Wolf at 13,12 (100%), Ice Archer at 13,9 (100%, shoots)
You: 194/233 Health, 21/21 mana, 4 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike; step right; step right; use Iron Strike; step right; step right; use Iron Strike; step right; say Lookout went down about turn 40 and the crowd stood up, felt good. He walked right to me, so picking him first cost nothing."
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 40 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 41 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 50 | Crier | more keep coming | Lookout | down | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#AA.#.......
 9  ######...@A..B.......
10  ######...#AA.........
11  ######...###A........
12  #####...####.A.......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Ice Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout (down) ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,10 (100%), Frost Wolf at 10,9 (100%), Frost Wolf at 10,8 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 8,7 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 12,11 (100%), Frost Wolf at 13,12 (100%), Ice Archer at 13,9 (100%, shoots)
You: 191/233 Health, 21/21 mana, 19 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: The Frost Wolf is down. / You dodge the Frost Wolf's attack. / You dodge the Frost Wolf's attack. / Your Guard soaks up the Frost Wolf's hit. / The Ice Archer shoots you for 4. / You hit the Frost Wolf for 22. / The Frost Wolf is down. / Your Guard soaks up the Frost Wolf's hit. / The Frost Wolf hits you for 1. / Your Guard soaks up the Frost Wolf's hit. / The Ice Archer shoots you for 3. / You hit the Frost Wolf for 56. / The Frost Wolf is down. / You dodge the Frost Wolf's attack. / Your Guard soaks up the Frost Wolf's hit. / You dodge the Frost Wolf's attack. / Your Guard soaks up the Ice Archer's hit. / The Crier shouts for more, and another pack comes running.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike; step right; step right; use Iron Strike; step right; step right; use Iron Strike; step right; step right; use Iron Strike; step right; step right; use Iron Strike; step right; step right; use Iron Strike; step right; step right"
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 42 of 110, run 1 of 10, about 0.0 hours played
Iron Strike didn't work.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Every Wolf in Frostfang | Level 87 · turn 50 | Crier | more keep coming | Lookout | down | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#AA.#.......
 9  ######...@A..B.......
10  ######...#AA.........
11  ######...###A........
12  #####...####.A.......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Ice Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout (down) ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,10 (100%), Frost Wolf at 10,9 (100%), Frost Wolf at 10,8 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 8,7 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 12,11 (100%), Frost Wolf at 13,12 (100%), Ice Archer at 13,9 (100%, shoots)
You: 191/233 Health, 21/21 mana, 19 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Log: Iron Strike is recharging (2 turns).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 43 of 110, run 1 of 10, about 0.0 hours played
Every Wolf in Frostfang | Level 87 · turn 50 | Crier | more keep coming | Lookout | down | Drummer | hits harder
    0    5    10   15   20
 1  #####################
 2  #######...####.....##
 3  #######....###.....#.
 4  #######....###.....#.
 5  ########....####.....
 6  ########...####......
 7  ########A.A####......
 8  ########A#AA.#.......
 9  ######...@A..B.......
10  ######...#AA.........
11  ######...###A........
12  #####...####.A.......
13  ####...######........
14  ####...######........
15  ###....#######.......
16  ###...#########....##
17  ###...###############
@ you at 9,9. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf, b Ice Archer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Bilegut the Crier at 28,14, another pack turns up every 25 turns ; 2 Thornspine the Lookout (down) ; 3 Cinderspine the Drummer at 27,2, everything hits a quarter harder
After you: Frost Wolf at 10,10 (100%), Frost Wolf at 10,9 (100%), Frost Wolf at 10,8 (100%), Frost Wolf at 8,8 (100%), Frost Wolf at 11,10 (100%), Frost Wolf at 8,7 (100%), Frost Wolf at 10,7 (100%), Frost Wolf at 11,8 (100%), Frost Wolf at 12,11 (100%), Frost Wolf at 13,12 (100%), Ice Archer at 13,9 (100%, shoots)
You: 191/233 Health, 21/21 mana, 19 Guard. Your bar: Mend (ready, 4 mana), Guardian Spirit (ready, 7 mana), Iron Strike (ready in 2, 4 mana), Catch Breath (ready, 0 mana), Entangle (ready, 3 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "leave; say Leaving Frostfang at turn 50: Lookout dead, never in danger, but twelve wolves in a queue at two hits each is a chore. Crier and Drummer were still across the map.; go showground; press Short versions; press 80 Galecrown"
```

```text
Call 44 of 110, run 0 of 10, about 0.0 hours played
You walk out.
Noted.
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New [12] 80 Galecrown Spire New [13] 87 Frostfang Pass New* [14] 95 The Deepvault New [15] 100 The Hollow Gate New [16] Go in
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press 80 Galecrown"
```

```text
Call 45 of 110, run 0 of 10, about 0.0 hours played
The Showground | 83305 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | New | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | 44 | The Underways | New | 54 | Cinderdeep | New | 62 | The Ashen Bastion | New | 72 | Sallow Fen | New | 80 | Galecrown Spire | New | 87 | Frostfang Pass | New | 95 | The Deepvault | New | 100 | The Hollow Gate | New | One Flight of the Spire | Go in | "There's twenty-eight flights in the real one. My knees gave out at one." | From Galecrown Spire · level 80, well under you | One packed floor and three ringleaders. Each one gives everything on it an edge until you beat them, and once all three are down you're done. | The Drummer Everything hits a quarter harder. | The Lookout Wake one pack and the ones near it come too. | The Miser Finishing off a pack doesn't get you a cheer, so no mana back. | Pays 108 Stormglass and 1120 gold. That's double, for the first win. A quarter more if you're out in 90 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New [12] 80 Galecrown Spire New* [13] 87 Frostfang Pass New [14] 95 The Deepvault New [15] 100 The Hollow Gate New [16] Go in
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "key Escape; key Escape; go Training hall; press ✕; press 8; press Pyromancer 81; press Ability bar"
```

```text
Call 46 of 110, run 0 of 10, about 0.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 11 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Priest 96 | ✕ | Slot 2 | Druid 93 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 11 | Ability bar · 4 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Empty | 4 | Catch Breath | 0 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Druid | 5 Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 96 [4] ✕ [5] Slot 2 Druid 93 [6] ✕ [7] Classes [8] Ability bar 1* [9] Talents and builds 11 [10] ✕ [11] ✕ [12] ✕ [13] ✕ [14] + Throw Rock 2 mp [15] + Bandage 3 mp [16] 4 Catch Breath 0 mp [17] + Power Strike 3 mp [18] 1 Mend 4 mp [19] + Blessing 4 mp [20] 2 Guardian Spirit 7 mp [21] + Radiance 8 mp [22] + Consecrate 8 mp [23] 5 Entangle 3 mp [24] + Call Wolf 6 mp [25] + Thornskin 5 mp [26] + Overgrowth 6 mp
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press Classes; press 6; press Warrior 96; press Pyromancer 81; press Ability bar; more"
```

```text
Call 47 of 110, run 0 of 10, about 0.0 hours played
That was all of it.
Training hall | Character level 100 | 11 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Priest 96 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 11 | Ability bar · 3 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Empty | 4 | Catch Breath | 0 mp | ✕ | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 96 [4] ✕ [5] Classes [6] Ability bar 2* [7] Talents and builds 11 [8] ✕ [9] ✕ [10] ✕ [11] + Throw Rock 2 mp [12] + Bandage 3 mp [13] 4 Catch Breath 0 mp [14] + Power Strike 3 mp [15] 1 Mend 4 mp [16] + Blessing 4 mp [17] 2 Guardian Spirit 7 mp [18] + Radiance 8 mp [19] + Consecrate 8 mp
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press Classes; press Warrior 96; press Pyromancer 81; press Ability bar; more"
```

```text
Call 48 of 110, run 0 of 10, about 0.0 hours played
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 96 [4] ✕ [5] Classes [6] Ability bar 2* [7] Talents and builds 11 [8] ✕ [9] ✕ [10] ✕ [11] + Throw Rock 2 mp [12] + Bandage 3 mp [13] 4 Catch Breath 0 mp [14] + Power Strike 3 mp [15] 1 Mend 4 mp [16] + Blessing 4 mp [17] 2 Guardian Spirit 7 mp [18] + Radiance 8 mp [19] + Consecrate 8 mp
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press 5"
```

```text
Call 49 of 110, run 0 of 10, about 0.0 hours played
Training hall | Character level 100 | 11 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Priest 96 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 11 | Classes | Adventurer 100POINTS3 FOR YOUR BAR | always | Warrior 96 | Pyromancer 81 | Mage 48 | Priest 96POINTS3 FOR YOUR BAR | slot 1 | Druid 93 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Pyromancer in slot 2 | Pyromancer 81 | 46,307 of 51,210 XP | It'll catch up. The XP it takes your Priest to go up one level would take the Pyromancer to level 85. | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +2 spell power | +0% crit per level (+2.2% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 3–5, plus your spell power · Burning 2 a turn for 3 turns | Fireball Spell 8 mana · 3 turn cooldown | Goes o ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Priest 96 [4] ✕ [5] Classes* [6] Ability bar 2 [7] Talents and builds 11 [8] Adventurer 100POINTS3 FOR YOUR BAR always [9] Warrior 96 [10] Pyromancer 81* [11] Mage 48 [12] Priest 96POINTS3 FOR YOUR BAR slot 1 [13] Druid 93 [14] Put Pyromancer in slot 2
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press Put Pyromancer in slot 2; press Warrior 96; press Put Warrior in slot 3; press Ability bar; press ✕; press ✕; press ✕"
```

```text
Call 50 of 110, run 0 of 10, about 0.0 hours played
Training hall | Character level 100 | 24 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 24 | Ability bar · 1 / 5 | 1 | Empty | 2 | Empty | 3 | Empty | 4 | Catch Breath | 0 mp | ✕ | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Classes [4] Ability bar 3* [5] Talents and builds 24 [6] ✕ [7] + Throw Rock 2 mp [8] + Bandage 3 mp [9] 4 Catch Breath 0 mp [10] + Power Strike 3 mp
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press Classes; press Warrior 96; press Put Warrior in slot 1; press Priest 96; press Put Priest in slot 2; press Pyromancer 81; press Put Pyromancer in slot 3; press Ability bar; more"
```

```text
Call 51 of 110, run 0 of 10, about 0.0 hours played
That was all of it.
Training hall | Character level 100 | 24 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Pyromancer 81 | ✕ | Classes | Ability bar | Talents and builds 24 | Ability bar · 5 / 5 | 1 | War Cry | 4 mp | ✕ | 2 | Charge | 5 mp | ✕ | 3 | Cleave | 5 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Iron Strike | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 5 Iron Strike 4 mp | 1 War Cry 4 mp | 2 Charge 5 mp | 3 Cleave 5 mp | + Bloodlust 6 mp | Priest | + Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | + Firestorm 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Pyromancer 81 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 24 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 5 Iron Strike 4 mp [22] 1 War Cry 4 mp [23] 2 Charge 5 mp [24] 3 Cleave 5 mp [25] + Bloodlust 6 mp [26] + Mend 5 mp [27] + Blessing 5 mp [28] + Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] + Firebolt 3 mp [32] + Fireball 8 mp [33] + Wildfire 6 mp [34] + Flashfire 8 mp [35] + Firestorm 14 mp
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press 1 War Cry; press 2 Charge; press 4 Catch Breath; press + Mend; press + Guardian Spirit; press + Fireball; press Talents and builds; press Warrior POINTS"
```

```text
Call 52 of 110, run 0 of 10, about 0.0 hours played
Training hall | Character level 100 | 24 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Pyromancer 81 | ✕ | Classes | Ability bar | Talents and builds 24 | Talents · 24 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Pyromancer 81 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Pyromancer POINTS [17] + (Heavy Blows) [18] + (Thick Skin)
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press + (Heavy Blows); press + (Heavy Blows); press + (Heavy Blows); press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); press Pyromancer POINTS; more"
```

```text
Call 53 of 110, run 0 of 10, about 0.0 hours played
...once tier 3 opens. | Tier 4 | Spend 9 more points above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 100 | 12 talent points to spend | 83305 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 96 | ✕ | Slot 2 | Priest 96 | ✕ | Slot 3 | Pyromancer 81 | ✕ | Classes | Ability bar | Talents and builds 12 | Talents · 12 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | F ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 96 [4] ✕ [5] Slot 2 Priest 96 [6] ✕ [7] Slot 3 Pyromancer 81 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Pyromancer POINTS* [17] + (Kindling) [18] + (Hot Hands)
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press + (Kindling); press + (Kindling); press + (Kindling); press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press + (Pyre); press + (Pyre); press + (Pyre); press + (Searing); press + (Searing); press + (Searing); key Escape; go showground; press Short versions; press 80 Galecrown"
```

```text
Call 54 of 110, run 0 of 10, about 0.0 hours played
The Showground | 83305 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | New | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | 44 | The Underways | New | 54 | Cinderdeep | New | 62 | The Ashen Bastion | New | 72 | Sallow Fen | New | 80 | Galecrown Spire | New | 87 | Frostfang Pass | New | 95 | The Deepvault | New | 100 | The Hollow Gate | New | One Flight of the Spire | Go in | "There's twenty-eight flights in the real one. My knees gave out at one." | From Galecrown Spire · level 80, well under you | One packed floor and three ringleaders. Each one gives everything on it an edge until you beat them, and once all three are down you're done. | The Drummer Everything hits a quarter harder. | The Lookout Wake one pack and the ones near it come too. | The Miser Finishing off a pack doesn't get you a cheer, so no mana back. | Pays 108 Stormglass and 1120 gold. That's double, for the first win. A quarter more if you're out in 90 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New [12] 80 Galecrown Spire New* [13] 87 Frostfang Pass New [14] 95 The Deepvault New [15] 100 The Hollow Gate New [16] Go in
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press Go in"
```

```text
Call 55 of 110, run 1 of 10, about 0.0 hours played
One Flight of the Spire | Level 80 · turn 0 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15
 4  ##########........
 5  ########.........#
 6  #######....###...#
 7  ######.....##.....
 8  ######...#........
 9  #####...###..##..#
10  #####....#..###..#
11  #####....#..##....
12  #####.@..#..##....
13  #####.......###..#
14  #####........##..#
15  ######.....#......
16  ######....###.....
17  #######....###...#
18  ########.........#
19  ##########........
20  ############......
@ you at 6,12. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 18,3, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Log: One Flight of the Spire. / "There's twenty-eight flights in the real one. My knees gave out at one." / Three ringleaders. Beat all of them and you're done.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "say Spire plan: Lookout first again (closest, stops packs joining), Miser second for the mana, Drummer last. This time Fireball, and I will fight in a doorway instead of the middle of a room.; walk 12,7"
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 56 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 57 of 110, run 1 of 10, about 0.0 hours played
One Flight of the Spire | Level 80 · turn 0 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15
 4  ##########........
 5  ########.........#
 6  #######....###...#
 7  ######.....##.....
 8  ######...#........
 9  #####...###..##..#
10  #####....#..###..#
11  #####....#..##....
12  #####.@..#..##....
13  #####.......###..#
14  #####........##..#
15  ######.....#......
16  ######....###.....
17  #######....###...#
18  ########.........#
19  ##########........
20  ############......
@ you at 6,12. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 18,3, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 12,7; say Spire plan: Lookout first again, Miser second for the mana, Drummer last. I bring Fireball this time and will fight in a doorway."
```

```text
Call 58 of 110, run 1 of 10, about 0.0 hours played
You can't get to that square.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 11,12"
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 12,9"
```

```text
Call 59 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
One Flight of the Spire | Level 80 · turn 0 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15   20
 5  ########.........#....
 6  #######....###...####.
 7  ######.....##......##.
 8  ######...#..........#.
 9  #####...###..##..##...
10  #####....#..###..###..
11  #####....#..##....##..
12  #####....#..##....##..
13  #####.....@.###..###..
14  #####........##..##..#
15  ######.....#........##
16  ######....###.........
17  #######....###...###..
18  ########......ab.#....
19  ##########.....a......
20  ############.......3##
21  ######################
@ you at 10,13. The floor's 32 by 24, and you can see all of its layout. a Initiate, b Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 18,3, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
Asleep: 3 (Initiate, Animated Armor), nearest at 14,18, 5 squares off
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 60 of 110, run 1 of 10, about 0.0 hours played
They've noticed you.
One Flight of the Spire | Level 80 · turn 0 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15   20
 2  #######################
 3  ############......2.###
 4  ##########............#
 5  ########.........#.....
 6  #######....###AB.####..
 7  ######.....##..A...##..
 8  ######...#..........#..
 9  #####...###..##..##....
10  #####....#.@###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####.......###..###..#
14  #####........##..##..##
15  ######.....#........###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
@ you at 11,10. The floor's 32 by 24, and you can see all of its layout. a Initiate, b Storm Elemental. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 18,3, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 15,7 (100%, shoots), Initiate at 14,6 (100%, shoots), Storm Elemental at 15,6 (100%, shoots)
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Log: The Lookout whistles, and the next lot come too.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Fireball at 15,6"
```

```text
Call 61 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
One Flight of the Spire | Level 80 · turn 8 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15   20
 2  #######################
 3  ############........###
 4  ##########......A.....#
 5  ########........2#.....
 6  #######....###...####..
 7  ######.....##..B...##..
 8  ######...#..........#..
 9  #####...###..##..##....
10  #####....#.@###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####.......###..###..#
14  #####........##..##..##
15  ######.....#........###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
@ you at 11,10. The floor's 32 by 24, and you can see all of its layout. a Storm Elemental, b Initiate. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 16,5, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 15,7 (100%, shoots), Sludgeeye the Lookout at 16,5 (100%, shoots), Storm Elemental at 16,4 (100%, shoots)
You: 222/227 Health, 16/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (ready, 4 mana).
Log: Fireball explodes! / The Initiate dodges. / Critical! You hit the Initiate for 48. / The Initiate is down. / You hit the Storm Elemental for 23. / The Storm Elemental is down. / The Initiate blasts you for 5. / Sludgeeye the Lookout is here. Swift: moves two tiles a turn.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "step down"
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "step down-left"
```

```text
Call 62 of 110, run 1 of 10, about 0.0 hours played
One Flight of the Spire | Level 80 · turn 9 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15   20
 3  ############........###
 4  ##########............#
 5  ########.........#.....
 6  #######....###...####..
 7  ######.....##.2....##..
 8  ######...#..........#..
 9  #####...###..##..##....
10  #####....#..###..###...
11  #####....#.@##....##..#
12  #####....#..##....##..#
13  #####.......###..###..#
14  #####........##..##..##
15  ######.....#........###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
19  ##########............#
@ you at 11,11. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 14,7, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
You: 222/227 Health, 16/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 2, 8 mana), Iron Strike (ready, 4 mana).
Log: You dodge the Initiate's bolt.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 63 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
One Flight of the Spire | Level 80 · turn 10 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15   20
 4  ##########............
 5  ########.........#....
 6  #######....###...####.
 7  ######.....##......##.
 8  ######...#....2.....#.
 9  #####...###..##..##...
10  #####....#..###..###..
11  #####....#..##....##..
12  #####....#@.##....##..
13  #####.......###..###..
14  #####........##..##..#
15  ######.....#........##
16  ######....###.........
17  #######....###..A###..
18  ########.......b.#....
19  ##########............
20  ############.......3##
@ you at 10,12. The floor's 32 by 24, and you can see all of its layout. a Initiate, b Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 14,8, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 16,17 (100%, shoots)
Asleep: 1 (Animated Armor), nearest at 15,18, 6 squares off
You: 222/227 Health, 16/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 1, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 65

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest"
```

```text
Call 64 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
One Flight of the Spire | Level 80 · turn 11 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15   20
 4  ##########............
 5  ########.........#....
 6  #######....###...####.
 7  ######.....##......##.
 8  ######...#...A......#.
 9  #####...###.2##..##...
10  #####....#..###..###..
11  #####....#..##....##..
12  #####....#@.##....##..
13  #####.......###..###..
14  #####........##..##..#
15  ######.....#........##
16  ######....###.........
17  #######....###.A.###..
18  ########.......b.#....
19  ##########............
20  ############.......3##
@ you at 10,12. The floor's 32 by 24, and you can see all of its layout. a Initiate, b Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 12,9, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Sludgeeye the Lookout at 12,9 (100%, shoots), Initiate at 13,8 (100%, shoots), Initiate at 15,17 (100%, shoots)
Asleep: 1 (Animated Armor), nearest at 15,18, 6 squares off
You: 222/227 Health, 16/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 66

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Fireball at 12,9"
```

```text
Call 65 of 110, run 1 of 10, about 0.0 hours played
One Flight of the Spire | Level 80 · turn 12 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15   20
 4  ##########............
 5  ########.........#....
 6  #######....###...####.
 7  ######.....##......##.
 8  ######...#...A......#.
 9  #####...###.2##..##...
10  #####....#..###..###..
11  #####....#..##....##..
12  #####....#@.##....##..
13  #####.......###..###..
14  #####........##..##..#
15  ######.....#........##
16  ######....###.........
17  #######....###.B.###..
18  ########.......a.#....
19  ##########............
20  ############.......3##
@ you at 10,12. The floor's 32 by 24, and you can see all of its layout. a Animated Armor, b Initiate. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 12,9, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Sludgeeye the Lookout at 12,9 (48%, shoots), Animated Armor at 13,8 (53%), Initiate at 15,17 (100%, shoots)
Asleep: 1 (Animated Armor), nearest at 15,18, 6 squares off
You: 217/227 Health, 11/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (ready, 4 mana).
Log: Fireball explodes! / You hit Sludgeeye the Lookout for 22. / You hit the Animated Armor for 14. / You hit the Initiate for 23. / The Initiate is down. / That's the whole pack, but nobody's cheering while the Miser's about. / You dodge Sludgeeye the Lookout's bolt. / The Initiate blasts you for 5.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 67

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "step up-right; step up; use Iron Strike at 12,9; step up-right; step up-right; use Iron Strike; step up-right"
```

### 68

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 66 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
One Flight of the Spire | Level 80 · turn 14 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15   20
 2  #######################
 3  ############........###
 4  ##########............#
 5  ########.........#.....
 6  #######...2###.A.####..
 7  ######.....##.B....##..
 8  ######...#...C......#..
 9  #####...###.B##..##....
10  #####....#.@###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####.......###..###..#
14  #####........##..##..##
15  ######.....#........###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
@ you at 11,10. The floor's 32 by 24, and you can see all of its layout. a Storm Elemental, b Animated Armor, c Initiate. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 10,6, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Animated Armor at 12,9 (18%), Initiate at 13,8 (100%, shoots), Animated Armor at 14,7 (100%), Sludgeeye the Lookout at 10,6 (20%, shoots), Storm Elemental at 15,6 (100%, shoots)
You: 217/227 Health, 13/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 1, 8 mana), Iron Strike (ready, 4 mana).
Log: You dodge Sludgeeye the Lookout's bolt. / Sludgeeye the Lookout blinks away.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 67 of 110, run 1 of 10, about 0.0 hours played
One Flight of the Spire | Level 80 · turn 14 | Drummer | hits harder | Lookout | packs join in | Miser | no cheers
    0    5    10   15   20
 2  #######################
 3  ############........###
 4  ##########............#
 5  ########.........#.....
 6  #######...2###.A.####..
 7  ######.....##.B....##..
 8  ######...#...C......#..
 9  #####...###.B##..##....
10  #####....#.@###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####.......###..###..#
14  #####........##..##..##
15  ######.....#........###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
@ you at 11,10. The floor's 32 by 24, and you can see all of its layout. a Storm Elemental, b Animated Armor, c Initiate. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout at 10,6, wake one pack and the ones near it come too ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Animated Armor at 12,9 (18%), Initiate at 13,8 (100%, shoots), Animated Armor at 14,7 (100%), Sludgeeye the Lookout at 10,6 (20%, shoots), Storm Elemental at 15,6 (100%, shoots)
You: 217/227 Health, 13/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 1, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 69

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike; use Fireball at 10,6"
```

### 70

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 68 of 110, run 1 of 10, about 0.0 hours played
One Flight of the Spire | Level 80 · turn 16 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 2  #######################
 3  ############........###
 4  ##########............#
 5  ########.........#.....
 6  #######....###.A.####..
 7  ######.....##.C....##..
 8  ######...#...B......#..
 9  #####...###..##..##....
10  #####....#.@###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####.......###..###..#
14  #####.......B##..##..##
15  ######.....#........###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
@ you at 11,10. The floor's 32 by 24, and you can see all of its layout. a Storm Elemental, b Initiate, c Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 13,8 (100%, shoots), Animated Armor at 14,7 (100%), Storm Elemental at 15,6 (100%, shoots), Initiate at 12,14 (100%, shoots)
You: 227/227 Health, 17/19 mana, 1 Guard. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (ready in 1, 4 mana).
Log: You hit the Animated Armor for 31. / The Animated Armor is down. / Your Guard soaks up Sludgeeye the Lookout's hit. / You dodge the Storm Elemental's bolt. / Your Guard soaks up the Initiate's hit. / Fireball explodes! / You hit Sludgeeye the Lookout for 24. / Sludgeeye the Lookout is down. / Sludgeeye the Lookout is down, so the packs are on their own now. 2 to go. / The roar nearly takes the tent down. / You dodge the Storm Elemental's bolt. / Your Guard soaks up the Initiate's hit. / You dodge the Initiate's bolt.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 69 of 110, run 1 of 10, about 0.0 hours played
One Flight of the Spire | Level 80 · turn 16 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 2  #######################
 3  ############........###
 4  ##########............#
 5  ########.........#.....
 6  #######....###.A.####..
 7  ######.....##.C....##..
 8  ######...#...B......#..
 9  #####...###..##..##....
10  #####....#.@###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####.......###..###..#
14  #####.......B##..##..##
15  ######.....#........###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
@ you at 11,10. The floor's 32 by 24, and you can see all of its layout. a Storm Elemental, b Initiate, c Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 13,8 (100%, shoots), Animated Armor at 14,7 (100%), Storm Elemental at 15,6 (100%, shoots), Initiate at 12,14 (100%, shoots)
You: 227/227 Health, 17/19 mana, 1 Guard. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (ready in 1, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 71

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 11,13; say Two Fireballs and the Lookout was gone by turn 16, the tent roared. Best thing so far. Same pick worked, he runs at you so he is cheap to take."
```

### 72

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike; use Fireball; use Iron Strike"
```

```text
Call 70 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 71 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
One Flight of the Spire | Level 80 · turn 16 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 2  #######################
 3  ############........###
 4  ##########............#
 5  ########.........#.....
 6  #######....###.A.####..
 7  ######.....##.C....##..
 8  ######...#...B......#..
 9  #####...###..##..##....
10  #####....#.@###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####.......###..###..#
14  #####.......B##..##..##
15  ######.....#........###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
@ you at 11,10. The floor's 32 by 24, and you can see all of its layout. a Storm Elemental, b Initiate, c Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 13,8 (100%, shoots), Animated Armor at 14,7 (100%), Storm Elemental at 15,6 (100%, shoots), Initiate at 12,14 (100%, shoots)
You: 227/227 Health, 17/19 mana, 1 Guard. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (ready in 1, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 73

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "step down; step down; use Iron Strike; step down-right; use Iron Strike; step down-right"
```

### 74

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Fireball; look"
```

```text
Call 72 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
One Flight of the Spire | Level 80 · turn 18 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 4  ##########............#
 5  ########.........#.....
 6  #######....###...####..
 7  ######.....##......##..
 8  ######...#..........#..
 9  #####...###..##..##....
10  #####....#..###..###...
11  #####....#..##....##..#
12  #####....#.@##....##..#
13  #####.......###..###..#
14  #####........##..##..##
15  ######.....#........###
16  ######....###A.........
17  #######....###...###...
18  ########.........#.....
19  ##########............#
20  ############.......3###
@ you at 11,12. The floor's 32 by 24, and you can see all of its layout. a Initiate. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 13,16 (100%, shoots)
You: 222/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 1, 8 mana), Iron Strike (ready, 4 mana).
Log: The Initiate blasts you for 5.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 73 of 110, run 1 of 10, about 0.0 hours played
Fireball is recharging (1 turns).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
One Flight of the Spire | Level 80 · turn 18 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 4  ##########............#
 5  ########.........#.....
 6  #######....###...####..
 7  ######.....##......##..
 8  ######...#..........#..
 9  #####...###..##..##....
10  #####....#..###..###...
11  #####....#..##....##..#
12  #####....#.@##....##..#
13  #####.......###..###..#
14  #####........##..##..##
15  ######.....#........###
16  ######....###A.........
17  #######....###...###...
18  ########.........#.....
19  ##########............#
20  ############.......3###
@ you at 11,12. The floor's 32 by 24, and you can see all of its layout. a Initiate. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 13,16 (100%, shoots)
You: 222/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 1, 8 mana), Iron Strike (ready, 4 mana).
Log: Fireball is recharging (1 turns).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 75

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest; use Fireball"
```

### 76

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 17,19"
```

```text
Call 74 of 110, run 1 of 10, about 0.0 hours played
One Flight of the Spire | Level 80 · turn 20 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 4  ##########............#
 5  ########.........#.....
 6  #######....###...####..
 7  ######.....##......##..
 8  ######...#..........#..
 9  #####...###..##..##....
10  #####....#..###..###...
11  #####....#..##....##..#
12  #####....#.@##....##..#
13  #####.......###..###..#
14  #####........##..##..##
15  ######.....#A.......###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
19  ##########............#
20  ############.......3###
@ you at 11,12. The floor's 32 by 24, and you can see all of its layout. a Initiate. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 12,15 (100%, shoots)
You: 222/227 Health, 13/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (ready, 4 mana).
Log: Fireball explodes! / You hit the Storm Elemental for 24. / The Storm Elemental is down. / That's the whole pack, but nobody's cheering while the Miser's about. / The Initiate dodges. / The Initiate dodges. / Critical! You hit the Animated Armor for 38. / The Animated Armor burns up. / The Animated Armor is down.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 75 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
One Flight of the Spire | Level 80 · turn 20 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 4  ##########............#
 5  ########.........#.....
 6  #######....###...####..
 7  ######.....##......##..
 8  ######...#..........#..
 9  #####...###..##..##....
10  #####....#..###..###...
11  #####....#..##....##..#
12  #####....#.@##....##..#
13  #####.......###..###..#
14  #####........##..##..##
15  ######.....#A.......###
16  ######....###..........
17  #######....###...###...
18  ########.........#.....
19  ##########............#
20  ############.......3###
@ you at 11,12. The floor's 32 by 24, and you can see all of its layout. a Initiate. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 12,15 (100%, shoots)
You: 222/227 Health, 13/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 77

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "step down; step down; use Iron Strike"
```

### 78

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike; walk 15,18"
```

```text
Call 76 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
One Flight of the Spire | Level 80 · turn 21 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 5  ########.........#.....
 6  #######....###...####..
 7  ######.....##......##..
 8  ######...#..A.......#..
 9  #####...###.A##..##....
10  #####....#..###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####......@###..###..#
14  #####........##..##..##
15  ######.....#A.......###
16  ######....###..........
17  #######....###...###...
18  ########......ab.#.....
19  ##########.....a......#
20  ############.......3###
21  #######################
@ you at 11,13. The floor's 32 by 24, and you can see all of its layout. a Initiate, b Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 12,15 (100%, shoots), Initiate at 12,9 (100%, shoots), Initiate at 12,8 (100%, shoots)
Asleep: 3 (Initiate, Animated Armor), nearest at 14,18, 5 squares off
You: 217/227 Health, 18/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 2, 8 mana), Iron Strike (ready, 4 mana).
Log: The Initiate blasts you for 5.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 77 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
One Flight of the Spire | Level 80 · turn 21 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 5  ########.........#.....
 6  #######....###...####..
 7  ######.....##......##..
 8  ######...#..A.......#..
 9  #####...###.A##..##....
10  #####....#..###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####......@###..###..#
14  #####........##..##..##
15  ######.....#A.......###
16  ######....###..........
17  #######....###...###...
18  ########......ab.#.....
19  ##########.....a......#
20  ############.......3###
21  #######################
@ you at 11,13. The floor's 32 by 24, and you can see all of its layout. a Initiate, b Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 12,15 (100%, shoots), Initiate at 12,9 (100%, shoots), Initiate at 12,8 (100%, shoots)
Asleep: 3 (Initiate, Animated Armor), nearest at 14,18, 5 squares off
You: 217/227 Health, 18/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 2, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 79

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 15,18"
```

### 80

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "step down; step down-right; step down-right; use Fireball at 15,18"
```

```text
Call 78 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
One Flight of the Spire | Level 80 · turn 21 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 5  ########.........#.....
 6  #######....###...####..
 7  ######.....##......##..
 8  ######...#..A.......#..
 9  #####...###.A##..##....
10  #####....#..###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####......@###..###..#
14  #####........##..##..##
15  ######.....#A.......###
16  ######....###..........
17  #######....###...###...
18  ########......ab.#.....
19  ##########.....a......#
20  ############.......3###
21  #######################
@ you at 11,13. The floor's 32 by 24, and you can see all of its layout. a Initiate, b Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 12,15 (100%, shoots), Initiate at 12,9 (100%, shoots), Initiate at 12,8 (100%, shoots)
Asleep: 3 (Initiate, Animated Armor), nearest at 14,18, 5 squares off
You: 217/227 Health, 18/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 2, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 79 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
One Flight of the Spire | Level 80 · turn 22 | Drummer | hits harder | Lookout | down | Miser | no cheers
    0    5    10   15   20
 6  #######....###...####..
 7  ######.....##......##..
 8  ######...#.A........#..
 9  #####...###..##..##....
10  #####....#.A###..###...
11  #####....#..##....##..#
12  #####....#..##....##..#
13  #####.......###..###..#
14  #####......@.##..##..##
15  ######.....#........###
16  ######....###..........
17  #######....###...###...
18  ########.......B.#.....
19  ##########.....A......#
20  ############.......3###
21  #######################
22  #######################
@ you at 11,14. The floor's 32 by 24, and you can see all of its layout. a Initiate, b Animated Armor. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Gnarlgut the Drummer at 24,12, everything hits a quarter harder ; 2 Sludgeeye the Lookout (down) ; 3 Dreadknuckle the Miser at 19,20, finishing off a pack doesn't get you a cheer, so no mana back
After you: Initiate at 11,10 (100%, shoots), Animated Armor at 15,18 (100%), Initiate at 15,19 (100%, shoots), Initiate at 11,8 (100%, shoots)
You: 217/227 Health, 18/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 1, 8 mana), Iron Strike (ready, 4 mana).
Log: You dodge the Initiate's bolt. / The Initiate blinks away.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 81

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "leave; go showground; press Short versions; press 100 The Hollow Gate"
```

```text
Call 80 of 110, run 0 of 10, about 0.0 hours played
You walk out.
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New [12] 80 Galecrown Spire New* [13] 87 Frostfang Pass New [14] 95 The Deepvault New [15] 100 The Hollow Gate New [16] Go in
```

### 82

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press 100 The Hollow Gate; press Go in"
```

```text
Call 81 of 110, run 1 of 10, about 0.0 hours played
Just Inside the Hollow Gate | Level 100 · turn 0 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 7  ######......#.....
 8  ######......##....
 9  #######.##.###....
10  #######.##.###....
11  #######.##...##.#.
12  ######..####.##.##
13  ######.#####.#..##
14  ###......###...###
15  ###...@....#..####
16  ###...##.#.....###
17  ##########.....###
18  ##########........
19  ##########.....###
20  ##################
21  ##################
22  ##################
23  ##################
@ you at 6,15. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Moldbelly the Drummer at 21,6, everything hits a quarter harder ; 2 Sootchin the Armorer at 21,17, everything takes a quarter less damage ; 3 Rusttooth the Hexer at 11,4, healing only does half as much for you
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Log: Just Inside the Hollow Gate. / "Don't look at the sky in there. Don't ask me why there's a sky in there." / Three ringleaders. Beat all of them and you're done.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 83

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 7,9; say Gate plan: Hexer first. Healing halved hurts a Priest build most and he is closest. Then Drummer, Armorer last because he only makes it longer."
```

### 84

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 9,8"
```

```text
Call 82 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 83 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
Just Inside the Hollow Gate | Level 100 · turn 0 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 5  ######aa.##.######
 6  ######........####
 7  ######......#.....
 8  ######......##....
 9  #######.##.###....
10  #######.##.###....
11  #######.##...##.#.
12  ######..####.##.##
13  ######@#####.#..##
14  ###......###...###
15  ###........#..####
16  ###...##.#.....###
17  ##########.....###
18  ##########........
19  ##########.....###
20  ##################
21  ##################
@ you at 6,13. The floor's 32 by 24, and you can see all of its layout. a Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldbelly the Drummer at 21,6, everything hits a quarter harder ; 2 Sootchin the Armorer at 21,17, everything takes a quarter less damage ; 3 Rusttooth the Hexer at 11,4, healing only does half as much for you
Asleep: 2 (Hollow Seer), nearest at 6,5, 8 squares off
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 85

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 7,8"
```

```text
Call 84 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
Just Inside the Hollow Gate | Level 100 · turn 0 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 4  ######bb...3#######
 5  ######bb.##.#######
 6  ######........#####
 7  ######......#......
 8  ######......##.....
 9  #######.##.###....#
10  #######.##.###ab...
11  #######.##...##a#..
12  ######.@####.##.##.
13  ######.#####.#..##.
14  ###......###...###.
15  ###........#..#####
16  ###...##.#.....###.
17  ##########.....###.
18  ##########.........
19  ##########.....###.
20  ###################
@ you at 7,12. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith, b Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldbelly the Drummer at 21,6, everything hits a quarter harder ; 2 Sootchin the Armorer at 21,17, everything takes a quarter less damage ; 3 Rusttooth the Hexer at 11,4, healing only does half as much for you
Asleep: 3 (Gate Wraith, Hollow Seer), nearest at 14,10, 7 squares off
Asleep: 4 (Hollow Seer), nearest at 6,5, 7 squares off
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 86

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "step up; use Fireball at 7,6"
```

```text
Call 85 of 110, run 1 of 10, about 0.0 hours played
There's nothing to hit at 7,6.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Just Inside the Hollow Gate | Level 100 · turn 4 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 3  ###################
 4  ######aa..a3#######
 5  ######aa.##.#######
 6  ######........#####
 7  ######......#......
 8  ######......##.....
 9  #######.##.###....#
10  #######.##.###ba...
11  #######@##...##b#..
12  ######..####.##.##.
13  ######.#####.#..##.
14  ###......###...###.
15  ###........#..#####
16  ###...##.#.....###.
17  ##########.....###.
18  ##########.........
19  ##########.....###.
@ you at 7,11. The floor's 32 by 24, and you can see all of its layout. a Hollow Seer, b Gate Wraith. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldbelly the Drummer at 21,6, everything hits a quarter harder ; 2 Sootchin the Armorer at 21,17, everything takes a quarter less damage ; 3 Rusttooth the Hexer at 11,4, healing only does half as much for you
Asleep: 2 (Rusttooth the Hexer, Hollow Seer), nearest at 11,4, 7 squares off
Asleep: 3 (Gate Wraith, Hollow Seer), nearest at 14,10, 7 squares off
Asleep: 4 (Hollow Seer), nearest at 6,5, 6 squares off
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Log: Rusttooth the Hexer is here. Stoneskin: shrugs off part of every hit.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 87

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "step up; step up; use Fireball at 7,5"
```

```text
Call 86 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Just Inside the Hollow Gate | Level 100 · turn 6 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 1  ###################
 2  ###################
 3  ###################
 4  ######AA..a3#######
 5  ######AA.##.#######
 6  ######........#####
 7  ######......#..a...
 8  ######......##.a...
 9  #######@##.###....#
10  #######.##.###ba...
11  #######.##...##b#..
12  ######..####.##.##.
13  ######.#####.#..##.
14  ###......###...###.
15  ###........#..#####
16  ###...##.#.....###.
17  ##########.....###.
@ you at 7,9. The floor's 32 by 24, and you can see all of its layout. a Hollow Seer, b Gate Wraith. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldbelly the Drummer at 21,6, everything hits a quarter harder ; 2 Sootchin the Armorer at 21,17, everything takes a quarter less damage ; 3 Rusttooth the Hexer at 11,4, healing only does half as much for you
After you: Hollow Seer at 6,5 (100%, shoots), Hollow Seer at 7,5 (100%, shoots), Hollow Seer at 6,4 (100%, shoots), Hollow Seer at 7,4 (100%, shoots)
Asleep: 2 (Rusttooth the Hexer, Hollow Seer), nearest at 11,4, 5 squares off
Asleep: 2 (Hollow Seer), nearest at 15,7, 8 squares off
Asleep: 3 (Gate Wraith, Hollow Seer), nearest at 14,10, 7 squares off
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 88

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Fireball at 7,5"
```

```text
Call 87 of 110, run 1 of 10, about 0.0 hours played
Just Inside the Hollow Gate | Level 100 · turn 7 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 1  ###################
 2  ###################
 3  ###################
 4  ######AA..a3#######
 5  ######AA.##.#######
 6  ######........#####
 7  ######......#..a...
 8  ######......##.a...
 9  #######@##.###....#
10  #######.##.###ba...
11  #######.##...##b#..
12  ######..####.##.##.
13  ######.#####.#..##.
14  ###......###...###.
15  ###........#..#####
16  ###...##.#.....###.
17  ##########.....###.
@ you at 7,9. The floor's 32 by 24, and you can see all of its layout. a Hollow Seer, b Gate Wraith. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldbelly the Drummer at 21,6, everything hits a quarter harder ; 2 Sootchin the Armorer at 21,17, everything takes a quarter less damage ; 3 Rusttooth the Hexer at 11,4, healing only does half as much for you
After you: Hollow Seer at 6,5 (28%, shoots), Hollow Seer at 7,5 (59%, shoots), Hollow Seer at 6,4 (57%, shoots), Hollow Seer at 7,4 (61%, shoots)
Asleep: 2 (Rusttooth the Hexer, Hollow Seer), nearest at 11,4, 5 squares off
Asleep: 2 (Hollow Seer), nearest at 15,7, 8 squares off
Asleep: 3 (Gate Wraith, Hollow Seer), nearest at 14,10, 7 squares off
You: 163/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (ready, 4 mana).
Log: Fireball explodes! / You hit the Hollow Seer for 19. / You hit the Hollow Seer for 17. / Critical! You hit the Hollow Seer for 36. / You hit the Hollow Seer for 18. / The Hollow Seer blasts you for 17. / You dodge the Hollow Seer's bolt. / The Hollow Seer blasts you for 26. / The Hollow Seer blasts you for 21.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 89

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Guardian Spirit; step up; step up; step up; use Cleave; use Iron Strike at 6,5; step up"
```

### 90

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 88 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Just Inside the Hollow Gate | Level 100 · turn 9 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 0  ###################
 1  ###################
 2  ###################
 3  ###################
 4  ######AA..A3#######
 5  ######AA.##.#######
 6  ######........#####
 7  ######......#..a...
 8  ######.@....##.a...
 9  #######.##.###....#
10  #######.##.###ba...
11  #######.##...##.#..
12  ######..####.##.##.
13  ######.#####.#..##.
14  ###......###...###.
15  ###........#..#####
16  ###...##.#.....###.
@ you at 7,8. The floor's 32 by 24, and you can see all of its layout. a Hollow Seer, b Gate Wraith. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldbelly the Drummer at 21,6, everything hits a quarter harder ; 2 Sootchin the Armorer at 21,17, everything takes a quarter less damage ; 3 Rusttooth the Hexer at 11,4, healing only does half as much for you
After you: Hollow Seer at 6,5 (7%, shoots), Hollow Seer at 7,5 (38%, shoots), Rusttooth the Hexer at 11,4 (100%, shoots), Hollow Seer at 10,4 (100%, shoots), Hollow Seer at 6,4 (37%, shoots), Hollow Seer at 7,4 (40%, shoots)
Asleep: 2 (Hollow Seer), nearest at 15,7, 8 squares off
Asleep: 2 (Gate Wraith, Hollow Seer), nearest at 14,10, 7 squares off
You: 26/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready in 24, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 1, 8 mana), Iron Strike (ready, 4 mana).
Log: Guardian Spirit. / The Hollow Seer blasts you for 24. / You dodge the Hollow Seer's bolt. / You dodge the Hollow Seer's bolt. / The Hollow Seer blasts you for 21. / The Hollow Seer blasts you for 22. / The Hollow Seer blasts you for 19. / The Hollow Seer blasts you for 27. / The Hollow Seer blasts you for 24.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 89 of 110, run 1 of 10, about 0.0 hours played
Just Inside the Hollow Gate | Level 100 · turn 9 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 0  ###################
 1  ###################
 2  ###################
 3  ###################
 4  ######AA..A3#######
 5  ######AA.##.#######
 6  ######........#####
 7  ######......#..a...
 8  ######.@....##.a...
 9  #######.##.###....#
10  #######.##.###ba...
11  #######.##...##.#..
12  ######..####.##.##.
13  ######.#####.#..##.
14  ###......###...###.
15  ###........#..#####
16  ###...##.#.....###.
@ you at 7,8. The floor's 32 by 24, and you can see all of its layout. a Hollow Seer, b Gate Wraith. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldbelly the Drummer at 21,6, everything hits a quarter harder ; 2 Sootchin the Armorer at 21,17, everything takes a quarter less damage ; 3 Rusttooth the Hexer at 11,4, healing only does half as much for you
After you: Hollow Seer at 6,5 (7%, shoots), Hollow Seer at 7,5 (38%, shoots), Rusttooth the Hexer at 11,4 (100%, shoots), Hollow Seer at 10,4 (100%, shoots), Hollow Seer at 6,4 (37%, shoots), Hollow Seer at 7,4 (40%, shoots)
Asleep: 2 (Hollow Seer), nearest at 15,7, 8 squares off
Asleep: 2 (Gate Wraith, Hollow Seer), nearest at 14,10, 7 squares off
You: 26/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready in 24, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 1, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 91

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Mend; step down; step down; step down"
```

### 92

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 90 of 110, run 0 of 10, about 0.0 hours played
You lost this one | Go again | Leave the ring | Rusttooth the Hexer got you. All three of the ringleaders were still up. | You haven't lost anything. Somebody helps you up and hands you your hat. | Ambrose Pike: "The Drummer makes the lot of them hit harder. With him down, it's an ordinary fight." | 10 turns, 0 cheers
BUTTONS: [1] Go again [2] Leave the ring
```

```text
Call 91 of 110, run 0 of 10, about 0.0 hours played
(The panel looks the same as last turn.)
BUTTONS: [1] Go again [2] Leave the ring
```

### 93

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "press Go again; walk 7,9; say Died in about 10 turns. Card says the Hexer got me, but it was four Hollow Seers at 20-odd a bolt that did it; I hardly saw him. That is not clear. This time: fireball, then drag them into the one-wide corridor."
```

### 94

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 92 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 93 of 110, run 1 of 10, about 0.0 hours played
Just Inside the Hollow Gate | Level 100 · turn 0 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 5  #################.3
 6  ############......#
 7  ######....##aa....#
 8  ######....##.a....#
 9  ######....#####..##
10  ######....####....#
11  ########..###..##.#
12  ########..###.###.#
13  ###....@..###.###.#
14  ###............#...
15  ###...........##...
16  #########..........
17  #########......####
18  ###################
19  ###################
20  ###################
21  ###################
@ you at 7,13. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
Asleep: 3 (Gate Wraith), nearest at 13,8, 6 squares off
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Log: Just Inside the Hollow Gate. / "Don't look at the sky in there. Don't ask me why there's a sky in there." / Three ringleaders. Beat all of them and you're done.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 95

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 11,8; say The map changes every try, nice. Hexer is nearest again so he goes first."
```

### 96

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 11,8"
```

```text
Call 94 of 110, run 1 of 10, about 0.0 hours played
You can't get to that square.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 95 of 110, run 1 of 10, about 0.0 hours played
You can't get to that square.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Just Inside the Hollow Gate | Level 100 · turn 0 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 5  #################.3
 6  ############......#
 7  ######....##aa....#
 8  ######....##.a....#
 9  ######....#####..##
10  ######....####....#
11  ########..###..##.#
12  ########..###.###.#
13  ###....@..###.###.#
14  ###............#...
15  ###...........##...
16  #########..........
17  #########......####
18  ###################
19  ###################
20  ###################
21  ###################
@ you at 7,13. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
Asleep: 3 (Gate Wraith), nearest at 13,8, 6 squares off
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 97

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 9,9"
```

```text
Call 96 of 110, run 1 of 10, about 0.0 hours played
You see more of them.
Just Inside the Hollow Gate | Level 100 · turn 0 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 4  #################...
 5  #################.3.
 6  ############......##
 7  ######....##aab...##
 8  ######....##.a....##
 9  ######....#####..###
10  ######....####..b.##
11  ########..###..##.##
12  ########@.###.###.##
13  ###.......###.###.#.
14  ###............#....
15  ###...........##....
16  #########...........
17  #########......#####
18  ####################
19  ####################
20  ####################
@ you at 8,12. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith, b Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
Asleep: 4 (Gate Wraith, Hollow Seer), nearest at 13,8, 5 squares off
Asleep: 1 (Hollow Seer), nearest at 16,10, 8 squares off
You: 227/227 Health, 19/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 98

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Fireball at 13,8"
```

```text
Call 97 of 110, run 1 of 10, about 0.0 hours played
More of them are after you.
Just Inside the Hollow Gate | Level 100 · turn 3 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 4  #################...
 5  #################.3.
 6  ############......##
 7  ######....##.A....##
 8  ######....##.AAB..##
 9  ######....#####..###
10  ######....####..b.##
11  ########..###..##.##
12  ########@.###.###.##
13  ###.......###.###.#.
14  ###............#....
15  ###...........##....
16  #########...........
17  #########......#####
18  ####################
19  ####################
20  ####################
@ you at 8,12. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith, b Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
After you: Gate Wraith at 13,8 (65%), Gate Wraith at 13,7 (100%), Gate Wraith at 14,8 (36%), Hollow Seer at 15,8 (59%, shoots)
Asleep: 1 (Hollow Seer), nearest at 16,10, 8 squares off
You: 227/227 Health, 11/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready, 7 mana), Cleave (ready, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (ready, 4 mana).
Log: Fireball explodes! / Critical! You hit the Gate Wraith for 36. / You hit the Gate Wraith for 17. / The Gate Wraith dodges. / You hit the Hollow Seer for 18.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 99

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Guardian Spirit; rest; rest; use Cleave"
```

### 100

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 98 of 110, run 1 of 10, about 0.0 hours played
No enemies next to you.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Just Inside the Hollow Gate | Level 100 · turn 6 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 4  #################...
 5  #################.3.
 6  ############......##
 7  ######....##.A....##
 8  ######....##......##
 9  ######....#####B.###
10  ######....####AAb.##
11  ########..###..##.##
12  ########@.###.###.##
13  ###.......###.###.#.
14  ###............#....
15  ###...........##....
16  #########...........
17  #########......#####
18  ####################
19  ####################
20  ####################
@ you at 8,12. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith, b Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
After you: Gate Wraith at 13,7 (100%), Gate Wraith at 14,10 (17%), Gate Wraith at 15,10 (47%), Hollow Seer at 15,9 (38%, shoots)
Asleep: 1 (Hollow Seer), nearest at 16,10, 8 squares off
You: 227/227 Health, 4/19 mana. Your bar: Mend (not enough mana, 5 mana), Guardian Spirit (ready in 23, 7 mana), Cleave (not enough mana, 5 mana), Fireball (not enough mana, 8 mana), Iron Strike (ready, 4 mana).
Log: Guardian Spirit. / No enemies next to you.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 99 of 110, run 1 of 10, about 0.0 hours played
Just Inside the Hollow Gate | Level 100 · turn 6 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 4  #################...
 5  #################.3.
 6  ############......##
 7  ######....##.A....##
 8  ######....##......##
 9  ######....#####B.###
10  ######....####AAb.##
11  ########..###..##.##
12  ########@.###.###.##
13  ###.......###.###.#.
14  ###............#....
15  ###...........##....
16  #########...........
17  #########......#####
18  ####################
19  ####################
20  ####################
@ you at 8,12. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith, b Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
After you: Gate Wraith at 13,7 (100%), Gate Wraith at 14,10 (17%), Gate Wraith at 15,10 (47%), Hollow Seer at 15,9 (38%, shoots)
Asleep: 1 (Hollow Seer), nearest at 16,10, 8 squares off
You: 227/227 Health, 4/19 mana. Your bar: Mend (not enough mana, 5 mana), Guardian Spirit (ready in 23, 7 mana), Cleave (not enough mana, 5 mana), Fireball (not enough mana, 8 mana), Iron Strike (ready, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 101

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest; rest; rest; use Iron Strike"
```

### 102

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "rest; rest; use Iron Strike; step right"
```

```text
Call 100 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Just Inside the Hollow Gate | Level 100 · turn 9 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 4  #################...
 5  #################.3.
 6  ############......##
 7  ######....##......##
 8  ######....##...A..##
 9  ######....#####..###
10  ######....####..b.##
11  ########..###B.##.##
12  ########@.###A###.##
13  ###.......###A###.#.
14  ###............#....
15  ###...........##....
16  #########...........
17  #########......#####
18  ####################
19  ####################
20  ####################
@ you at 8,12. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith, b Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
After you: Gate Wraith at 13,13 (17%), Gate Wraith at 13,12 (47%), Hollow Seer at 13,11 (38%, shoots), Gate Wraith at 15,8 (100%)
Asleep: 1 (Hollow Seer), nearest at 16,10, 8 squares off
You: 201/227 Health, 9/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready in 20, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Log: The Hollow Seer blasts you for 26.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 101 of 110, run 1 of 10, about 0.0 hours played
Nothing next to you for Iron Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Just Inside the Hollow Gate | Level 100 · turn 11 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 4  #################...
 5  #################.3.
 6  ############......##
 7  ######....##......##
 8  ######....##......##
 9  ######....#####..###
10  ######....####AAb.##
11  ########..###B.##.##
12  ########@.###.###.##
13  ###.......###.###.#.
14  ###............#....
15  ###..........A##....
16  #########...........
17  #########......#####
18  ####################
19  ####################
20  ####################
@ you at 8,12. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith, b Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
After you: Gate Wraith at 13,15 (17%), Hollow Seer at 13,11 (38%, shoots), Gate Wraith at 14,10 (100%), Gate Wraith at 15,10 (47%)
Asleep: 1 (Hollow Seer), nearest at 16,10, 8 squares off
You: 201/227 Health, 9/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready in 18, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Log: You dodge the Hollow Seer's bolt. / You dodge the Hollow Seer's bolt.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 103

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Fireball at 13,11"
```

### 104

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "walk 13,14"
```

```text
Call 102 of 110, run 1 of 10, about 0.0 hours played
Just Inside the Hollow Gate | Level 100 · turn 12 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 4  #################...
 5  #################.3.
 6  ############......##
 7  ######....##......##
 8  ######....##......##
 9  ######....#####..###
10  ######....####..b.##
11  ########..###.A##.##
12  ########@.###.###.##
13  ###.......###.###.#.
14  ###............#....
15  ###...........##....
16  #########...A.......
17  #########......#####
18  ####################
19  ####################
20  ####################
@ you at 8,12. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith, b Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
After you: Gate Wraith at 12,16 (17%), Gate Wraith at 14,11 (100%)
Asleep: 1 (Hollow Seer), nearest at 16,10, 8 squares off
You: 201/227 Health, 3/19 mana. Your bar: Mend (not enough mana, 5 mana), Guardian Spirit (ready in 17, 7 mana), Cleave (not enough mana, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (not enough mana, 4 mana).
Log: Fireball explodes! / Critical! You hit the Gate Wraith for 38. / The Gate Wraith is down. / The Gate Wraith dodges. / You hit the Hollow Seer for 20. / The Hollow Seer burns up. / The Hollow Seer is down.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 103 of 110, run 1 of 10, about 0.0 hours played
Something's after you. One step at a time.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Just Inside the Hollow Gate | Level 100 · turn 12 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15
 4  #################...
 5  #################.3.
 6  ############......##
 7  ######....##......##
 8  ######....##......##
 9  ######....#####..###
10  ######....####..b.##
11  ########..###.A##.##
12  ########@.###.###.##
13  ###.......###.###.#.
14  ###............#....
15  ###...........##....
16  #########...A.......
17  #########......#####
18  ####################
19  ####################
20  ####################
@ you at 8,12. The floor's 32 by 24, and you can see all of its layout. a Gate Wraith, b Hollow Seer. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
After you: Gate Wraith at 12,16 (17%), Gate Wraith at 14,11 (100%)
Asleep: 1 (Hollow Seer), nearest at 16,10, 8 squares off
You: 201/227 Health, 3/19 mana. Your bar: Mend (not enough mana, 5 mana), Guardian Spirit (ready in 17, 7 mana), Cleave (not enough mana, 5 mana), Fireball (ready in 3, 8 mana), Iron Strike (not enough mana, 4 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 105

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "step down; step down-right; step down-right; step down-right; step down-right; say Luring works great: fireball a pack from 5 squares and only that pack comes. Gate is much more dangerous than the Spire, and mana runs dry fast."
```

### 106

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "look"
```

```text
Call 104 of 110, run 1 of 10, about 0.0 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of undefined (reading 'name')
    at eval (eval at evaluate (:311:30), <anonymous>:1:75)
    at Utili
```

```text
Call 105 of 110, run 1 of 10, about 0.0 hours played
Just Inside the Hollow Gate | Level 100 · turn 17 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15   20
 7  ######....##......##.#
 8  ######....##......##.#
 9  ######....#####.a###.#
10  ######....####..a.##.#
11  ########..###..##b##.#
12  ########..###.###.##.#
13  ###.......###.###a#...
14  ###............#.a..#.
15  ###.......@B..##....#.
16  #########...........#.
17  #########......######.
18  ######################
19  ######################
20  ######################
21  ######################
22  ######################
23  ######################
@ you at 10,15. The floor's 32 by 24, and you can see all of its layout. a Hollow Seer, b Gate Wraith. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
After you: Gate Wraith at 11,15 (100%)
Asleep: 2 (Hollow Seer), nearest at 17,14, 7 squares off
Asleep: 3 (Hollow Seer, Gate Wraith), nearest at 16,9, 6 squares off
You: 154/227 Health, 10/19 mana. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready in 12, 7 mana), Cleave (ready, 5 mana), Fireball (ready, 8 mana), Iron Strike (ready, 4 mana).
Log: The Gate Wraith dodges. / The Gate Wraith's touch curses you. Your healing won't do as much for a while. / The Gate Wraith hits you for 26. / You hit the Gate Wraith for 20. / The Gate Wraith is down. / The Gate Wraith hits you for 21.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 107

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "use Iron Strike; use Mend"
```

### 108

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "leave; say Pay: Gate offers 160 Void Shards and 1800 gold on a first win, and I hold 25 Shards and 83k gold. Shards are tempting, gold means nothing to me. I cannot see what idling pays from here.; say Want: a counter of how many ringleader followers or packs are left, and a note on the death card of what actually hit me. Also long pack queues and the tool crashing on some moves made it slow."
```

```text
Call 106 of 110, run 1 of 10, about 0.0 hours played
Just Inside the Hollow Gate | Level 100 · turn 19 | Drummer | hits harder | Armorer | they take less | Hexer | half healing
    0    5    10   15   20
 7  ######....##......##.#
 8  ######....##......##.#
 9  ######....#####.a###.#
10  ######....####..a.##.#
11  ########..###..##b##.#
12  ########..###.###.##.#
13  ###.......###.###a#...
14  ###............#.a..#.
15  ###.......@B..##....#.
16  #########...........#.
17  #########......######.
18  ######################
19  ######################
20  ######################
21  ######################
22  ######################
23  ######################
@ you at 10,15. The floor's 32 by 24, and you can see all of its layout. a Hollow Seer, b Gate Wraith. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Moldfang the Drummer at 28,7, everything hits a quarter harder ; 2 Bonegrin the Armorer at 25,17, everything takes a quarter less damage ; 3 Murknose the Hexer at 18,5, healing only does half as much for you
After you: Gate Wraith at 11,15 (30%)
Asleep: 2 (Hollow Seer), nearest at 17,14, 7 squares off
Asleep: 3 (Hollow Seer, Gate Wraith), nearest at 16,9, 6 squares off
You: 159/227 Health, 5/19 mana, 9 Guard. Your bar: Mend (ready, 5 mana), Guardian Spirit (ready in 10, 7 mana), Cleave (ready, 5 mana), Fireball (not enough mana, 8 mana), Iron Strike (ready in 1, 4 mana).
Log: You hit the Gate Wraith for 42. / Your Guard soaks up the Gate Wraith's hit. / Mend. / You dodge the Gate Wraith's attack.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

```text
Call 107 of 110, run 0 of 10, about 0.0 hours played
You walk out.
Noted.
Noted.
The Showground | 83305 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | New | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | 44 | The Underways | New | 54 | Cinderdeep | New | 62 | The Ashen Bastion | New | 72 | Sallow Fen | New | 80 | Galecrown Spire | New | 87 | Frostfang Pass | New | 95 | The Deepvault | New | 100 | The Hollow Gate | New | Just Inside the Hollow Gate | Go in | "Don't look at the sky in there. Don't ask me why there's a sky in there." | From The Hollow Gate · level 100, about your level | One packed floor and three ringleaders. Each one gives everything on it an edge until you beat them, and once all three are down you're done. | The Drummer Everything hits a quarter harder. | The Armorer Everything takes a quarter less damage. | The Hexer Healing only does half as much for you. | Pays 160 Void Shards and 1800 gold. That's double, for the first win. A quarter more if you're out in 100 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New [12] 80 Galecrown Spire New [13] 87 Frostfang Pass New [14] 95 The Deepvault New [15] 100 The Hollow Gate New* [16] Go in
```

### 109

```text
/home/user/gamerquest/tools/petgamer/trials/short-late/play "key Escape; journal Tried the Showground short versions on an old level 100 save: no wins in Frostfang, the Spire or the Hollow Gate, but two Lookouts down and a lot of fun doing it. Fireball from five squares pulls one pack at a time, and that was the trick. A pure Warrior just grinds through a queue, and the Gate Seers took me from 163 to 26 in one string of moves, so send short chains when things shoot."
```

```text
Call 108 of 110, run 0 of 10, about 0.0 hours played
Written in your journal.
Millbrook | Biscuit | 83305 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse
Bottom of the screen: Next: your Storm Ring is only item level 55. The smith makes level 100 gear for 410 gold a try, or 3,280 for a rare with a bonus you pick. Then the Warrior's last talent. It starts with the Barracks from Tobin (under In town). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 23 Scrap, 61 Timber, 46 Ore, 13 Heartwood, 86 Contraband, 500 Cinderstone, 39 Planks, 6 Ingots, 364 Steel, 53 Fittings, 829 Peat, 961 Fish, 33 Bricks, 547 Stormglass, 11 Lenses, 46 Rime, 193 Cold Stores, 57 Relics, 40 Restored Relics, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Biscuit on Short versions: 0 wins, 108 of 110 calls.** I didn't manage "a few goes" each.

| Dungeon | Tries / wins | First target | Did it matter? |
|---|---|---|---|
| Frostfang | 1 / 0, left at turn 50 | Lookout | Right call. He walked to me and died. Then a long wolf queue. |
| Spire | 1 / 0, left at turn 22 | Lookout | Right call. Two Fireballs, dead by turn 16, huge cheer. My favourite moment. |
| Hollow Gate | 2 / 0 (one death, one walkout) | Hexer | Never got to hurt him. |

**Build:** Warrior/Priest/Druid for Frostfang. I swapped Druid for Pyromancer for the Spire and Gate, for area damage against shooters.

**Picking fights:** yes, if you pull with Fireball from about five squares. Walking in wakes too much.

**What killed me:** not clear. The card said the Hexer; Hollow Seers bolting for 20-odd did it.

**Feel:** better when packs are shooty and killable. Frostfang was too long, the Gate hard but tempting. Pay: 160 Void Shards looks nice against my 25; 83k gold makes gold pointless. I didn't see idle pay, so can't compare.

**Change**
- Death card: show what hit me and for how much.
- Thinner Frostfang queue.
- Show the whole map; my view cut off to the right.
- Tool: several ring calls crashed with "reading 'name'", especially with `say` first. Some actions still ran.

**Preference:** idle for materials; this when I have ten spare minutes and a ranged build. Against a boss act, I'd try this first for the choosing, though I played no act here to compare.

I wrote the journal entry.

```text
{"success":true,"message":"Report delivered to your caller."}
```
