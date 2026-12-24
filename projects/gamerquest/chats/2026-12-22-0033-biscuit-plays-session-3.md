# Biscuit plays session 3

Started 2026-12-22 00:33 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first Bash command is `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`: that's who you are and how to play. After that, only use the `play` command it describes. No other tools, files or commands.

Welcome back! Your last session was really useful. Because of you: the "Next:" line and the dungeon list now tell you when there's better gear at home than what you've got on, that mystery skull now says how many kills are left, the talent tab opens on a tree you can spend in, and the market tells you when you've got more potions than you can carry. Falling in Greyvein wasn't your fault.

This session: up to 40 dungeon runs and 90 calls. Start with `notes; look; items`. Have a go at whatever the "Next:" line says and tell us if it makes sense now, then try Greyvein again and see if it feels better. After that, go wherever you like. `enter <dungeon>` is the easy way to set out, and you can string a whole run together in one call, like `enter briarwood; fight; key Enter; fight; key Enter` (it stops by itself if something goes wrong). Tell us everything you think with `say`, especially what's fun. Enjoy!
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
- `fight`: play this floor by hand. You use the abilities on your bar and drink Health Potions when it's going badly. `key Enter` takes the stairs or the way home.
- `idle`: let the game play the whole run by itself with your Auto settings. Only works once you've unlocked it in the game.
- `items`: what you have equipped, which slots are empty, and what you've found, with what each would change. `wear <item name>` equips something.
- `build <building>` or `build <building> next to <building>`: put up a building in the fields.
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
Call 1 of 90, run 0 of 40, about 1.4 hours played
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
ON YOU: [gloves] Gloves of Vigor (magic, level 1, gloves): +2% crit chance, +4 Health | [offhand] Buckler of Embers (magic, level 3, offhand): +1 armor, +1 spell power | [chest] Jerkin of Vigor (magic, level 3, chest): +8 Health | [boots] Boots (normal, level 6, boots): +2% dodge | [ring] Ring of the Mind (magic, level 8, ring): +3 mana | [weapon] Hollow Hand Axe (rare, level 18, weapon): 4–10 damage, +1 weapon damage, +2 spell power | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [amulet] Amulet of the Mind (magic, level 1, amulet): +2 mana
IN YOUR STASH, highest level first: Staff of the Fox (magic, level 18, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +3% dodge {if equipped: -4 damage, -1 armor, -1 spell power} | Tome of Embers (magic, level 18, offhand): +10% spell damage, +3 spell power {if equipped: -1 armor, +2 spell power} | Maul of the Fox (magic, level 18, weapon): 9–11 damage, two-handed, +3% dodge {if equipped: +2 damage, -1 armor, -3 spell power} | Mace of Precision (magic, level 18, weapon): 6–7 damage, +3% crit chance {if equipped: -1.5 damage, -2 spell power} | Storm Maul (rare, level 18, weapon): 9–11 damage, two-handed, +3% crit chance, +3% dodge {if equipped: +2 damage, -1 armor, -3 spell power} | Ring of the Fox (magic, level 16, ring): +3% dodge | Boots (normal, level 16, boots): +2% dodge | Iron Chain Shirt (rare, level 16, chest): +4 armor, +3% crit chance, +3 mana {if equipped: -8 Health, +4 armor, +3 mana} | Buckler (normal, level 16, offhand): +2 armor {if equipped: +1 armor, -1 spell power} | Ring of Fortune (magic, level 15, ring): +13% chance of magic or better gear | Jerkin (normal, level 13, chest): +5 Health {if equipped: -3 Health} | Boots (normal, level 13, boots): +2% dodge | Gloves of Embers (magic, level 9, gloves): +2% crit chance, +1 spell power {if equipped: -4 Health, +1 spell power} | Leather Cap of the Scholar (magic, level 8, helmet): +3 Health, +5% XP earned {if equipped: -1 Health} | Gloves (normal, level 6, gloves): +2% crit chance {if equipped: -4 Health} (and 43 more, lower level)
Millbrook | Biscuit | 134 gold | Character level 23 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Old oak, Forge, Notice board, Museum, Town Hall, Tavern, The Old Ridge, Pet house
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (5 pieces, at the gear stand). Then clear Greyvein Mine (level 16+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/play "say I'm checking the Next line first: equip the better gear in the cottage. The stash has a Staff of the Fox at level 18 and a Tome of Embers that look way better than my hat and axe; say Hollow Hand Axe is 4 to 10 and the Maul of the Fox is 9 to 11, so I'd rather know which is better before I equip; go Your cottage; look"
```

```text
Call 2 of 90, run 0 of 40, about 1.4 hours played
Noted.
Noted.
Millbrook | Biscuit | 134 gold | Character level 23 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket [not yours yet], Storage chest [not yours yet], Shelf, Switchboard [not yours yet], the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/play "go Gear stand; look"
```

```text
Call 3 of 90, run 0 of 40, about 1.4 hours played
Your gear · 58 in your stash | 134 gold | Leave Esc | Hollow Hand Axe | WEAPON | Buckler of Embers | OFFHAND | The Captain's Tricorn | HELMET | Jerkin of Vigor | CHEST | Gloves of Vigor | GLOVES | Boots | BOOTS | Ring of the Mind | LEFT RING | Amulet of the Mind | AMULET | Empty | RIGHT RING | Biscuit | Biscuit, at character level 23 | Health | 64 | Mana | 18 | Weapon damage | 6–12 | Armor | 1 (7% off hits from level 23 foes) | Crit | 7.9% | Dodge | 7.4% | Spell power | +3 | Spell damage | +20% | Gold found | +8% | Adventurer 23 | 121 of 407 XP | Warrior 26 | 114 of 271 XP | Mage 14 | 5 of 87 XP | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | 18 | 18 | 16 | 13 | 13 | 9 | 9 | 6 | 8 | 8 | 16 | 16 | 18 | 18 | 13 | 13 | 9 | 9 | 6 | 18 | 16 | 16 | 16 | 15 | 13 | 13 | 11 | 9 | 11 | 6 | 6 | 6 | 8 | 6 | 3 | 1 | 1 | 8 | 6 | 6 | 3 | 3 | 3 | 3 | 6 | 8 | 6 | 6 | 3 | 3 | 1 | 8 | 6 | 3 | 3 | 1 | 3 | 3 | Tobin can build you a loot bucket, for sorting your stash and selling it in bulk.
BUTTONS: [1] Leave Esc [2] Hollow Hand Axe WEAPON [3] Buckler of Embers OFFHAND [4] The Captain's Tricorn HELMET [5] Jerkin of Vigor CHEST [6] Gloves of Vigor GLOVES [7] Boots BOOTS [8] Ring of the Mind LEFT RING [9] Amulet of the Mind AMULET [10] Empty RIGHT RING [11] All* [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] 18 [20] 18 [21] 16 [22] 13 [23] 13 [24] 9 [25] 9 [26] 6 [27] 8 [28] 8 [29] 16 [30] 16 [31] 18 [32] 18 [33] 13 [34] 13 [35] 9 [36] 9 [37] 6 [38] 18 [39] 16 [40] 16 [41] 16 [42] 15 [43] 13 [44] 13 [45] 11 [46] 9 [47] 11 [48] 6 [49] 6 [50] 6 [51] 8 [52] 6 [53] 3 [54] 1 [55] 1 [56] 8 [57] 6 [58] 6 [59] 3 [60] 3
```

### 5

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; items"
```

```text
Call 4 of 90, run 0 of 40, about 1.4 hours played
ON YOU: [gloves] Gloves of Vigor (magic, level 1, gloves): +2% crit chance, +4 Health | [offhand] Buckler of Embers (magic, level 3, offhand): +1 armor, +1 spell power | [chest] Jerkin of Vigor (magic, level 3, chest): +8 Health | [boots] Boots (normal, level 6, boots): +2% dodge | [ring] Ring of the Mind (magic, level 8, ring): +3 mana | [weapon] Hollow Hand Axe (rare, level 18, weapon): 4–10 damage, +1 weapon damage, +2 spell power | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [amulet] Amulet of the Mind (magic, level 1, amulet): +2 mana
IN YOUR STASH, highest level first: Staff of the Fox (magic, level 18, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +3% dodge {if equipped: -4 damage, -1 armor, -1 spell power} | Tome of Embers (magic, level 18, offhand): +10% spell damage, +3 spell power {if equipped: -1 armor, +2 spell power} | Maul of the Fox (magic, level 18, weapon): 9–11 damage, two-handed, +3% dodge {if equipped: +2 damage, -1 armor, -3 spell power} | Mace of Precision (magic, level 18, weapon): 6–7 damage, +3% crit chance {if equipped: -1.5 damage, -2 spell power} | Storm Maul (rare, level 18, weapon): 9–11 damage, two-handed, +3% crit chance, +3% dodge {if equipped: +2 damage, -1 armor, -3 spell power} | Ring of the Fox (magic, level 16, ring): +3% dodge | Boots (normal, level 16, boots): +2% dodge | Iron Chain Shirt (rare, level 16, chest): +4 armor, +3% crit chance, +3 mana {if equipped: -8 Health, +4 armor, +3 mana} | Buckler (normal, level 16, offhand): +2 armor {if equipped: +1 armor, -1 spell power} | Ring of Fortune (magic, level 15, ring): +13% chance of magic or better gear | Jerkin (normal, level 13, chest): +5 Health {if equipped: -3 Health} | Boots (normal, level 13, boots): +2% dodge | Gloves of Embers (magic, level 9, gloves): +2% crit chance, +1 spell power {if equipped: -4 Health, +1 spell power} | Leather Cap of the Scholar (magic, level 8, helmet): +3 Health, +5% XP earned {if equipped: -1 Health} | Gloves (normal, level 6, gloves): +2% crit chance {if equipped: -4 Health} (and 43 more, lower level)
Millbrook | Biscuit | 134 gold | Character level 23 | Menu O | Save slots
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket [not yours yet], Storage chest [not yours yet], Shelf, Switchboard [not yours yet], the door
Bottom of the screen: (same as before)
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Menu O
```

### 6

```text
/home/user/gamerquest/tools/petgamer/play "go Gear stand; wear Mace of Precision; wear Tome of Embers; items; say Mace of Precision is one-handed and gives crit, and Tome of Embers is +10 percent spell damage, so I'm swapping in both, rather than the two-handed Maul which would stop me using the buckler"
```

```text
Call 5 of 90, run 0 of 40, about 1.4 hours played
You equip Mace of Precision instead of Hollow Hand Axe.
You equip Tome of Embers instead of Buckler of Embers.
ON YOU: [gloves] Gloves of Vigor (magic, level 1, gloves): +2% crit chance, +4 Health | [offhand] Tome of Embers (magic, level 18, offhand): +10% spell damage, +3 spell power | [chest] Jerkin of Vigor (magic, level 3, chest): +8 Health | [boots] Boots (normal, level 6, boots): +2% dodge | [ring] Ring of the Mind (magic, level 8, ring): +3 mana | [weapon] Mace of Precision (magic, level 18, weapon): 6–7 damage, +3% crit chance | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [amulet] Amulet of the Mind (magic, level 1, amulet): +2 mana
IN YOUR STASH, highest level first: Staff of the Fox (magic, level 18, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +3% dodge {if equipped: -2.5 damage, -1 spell power} | Maul of the Fox (magic, level 18, weapon): 9–11 damage, two-handed, +3% dodge {if equipped: +3.5 damage, -3 spell power} | Storm Maul (rare, level 18, weapon): 9–11 damage, two-handed, +3% crit chance, +3% dodge {if equipped: +3.5 damage, -3 spell power} | Hollow Hand Axe (rare, level 18, weapon): 4–10 damage, +1 weapon damage, +2 spell power {if equipped: +1.5 damage, +2 spell power} | Ring of the Fox (magic, level 16, ring): +3% dodge | Boots (normal, level 16, boots): +2% dodge | Iron Chain Shirt (rare, level 16, chest): +4 armor, +3% crit chance, +3 mana {if equipped: -8 Health, +4 armor, +3 mana} | Buckler (normal, level 16, offhand): +2 armor {if equipped: +2 armor, -3 spell power} | Ring of Fortune (magic, level 15, ring): +13% chance of magic or better gear | Jerkin (normal, level 13, chest): +5 Health {if equipped: -3 Health} | Boots (normal, level 13, boots): +2% dodge | Tome of Vigor (magic, level 13, offhand): +10% spell damage, +1 spell power, +6 Health {if equipped: +6 Health, -2 spell power} | Gloves of Embers (magic, level 9, gloves): +2% crit chance, +1 spell power {if equipped: -4 Health, +1 spell power} | Leather Cap of the Scholar (magic, level 8, helmet): +3 Health, +5% XP earned {if equipped: -1 Health} | Gloves (normal, level 6, gloves): +2% crit chance {if equipped: -4 Health} (and 43 more, lower level)
Noted.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Hollow Hand Axe WEAPON [3] Buckler of Embers OFFHAND [4] The Captain's Tricorn HELMET [5] Jerkin of Vigor CHEST [6] Gloves of Vigor GLOVES [7] Boots BOOTS [8] Ring of the Mind LEFT RING [9] Amulet of the Mind AMULET [10] Empty RIGHT RING [11] All* [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] 18 [20] 18 [21] 16 [22] 13 [23] 13 [24] 9 [25] 9 [26] 6 [27] 8 [28] 8 [29] 16 [30] 16 [31] 18 [32] 18 [33] 13 [34] 13 [35] 9 [36] 9 [37] 6 [38] 18 [39] 16 [40] 16 [41] 16 [42] 15 [43] 13 [44] 13 [45] 11 [46] 9 [47] 11 [48] 6 [49] 6 [50] 6 [51] 8 [52] 6 [53] 3 [54] 1 [55] 1 [56] 8 [57] 6 [58] 6 [59] 3 [60] 3
```

### 7

```text
/home/user/gamerquest/tools/petgamer/play "say The Next line worked: it told me to go to the gear stand, and the stand showed the stash and the Mace and Tome comparisons. Gripe: my right ring slot is empty and nothing mentions it. Off to try Greyvein again, carefully this time; key Escape; go Dungeons; look"
```

```text
Call 6 of 90, run 0 of 40, about 1.4 hours played
Noted.
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 134 gold | Character level 23 | Menu O | Save slots
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket [not yours yet], Storage chest [not yours yet], Shelf, Switchboard [not yours yet], the door
Bottom of the screen: (same as before)
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Menu O
```

### 8

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go the door; enter greyvein; look"
```

```text
Call 7 of 90, run 0 of 40, about 1.4 hours played
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 134 gold | Character level 23 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (4 pieces, at the gear stand). Then clear Greyvein Mine (level 16+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 9

```text
/home/user/gamerquest/tools/petgamer/play "enter greyvein; look"
```

```text
Call 8 of 90, run 1 of 40, about 1.4 hours played
Health 64 / 64 | Mana 18 / 18 | Greyvein Mine · floor 1 / 5 | Menu O
No enemies in sight.
Log: You enter Greyvein Mine. / You know where the stairs are.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Say a prayer at the Pilgrim's shrine, on floor 3 or 4 of Greyvein's catacombs. The dead are standing around it now, and killing the Hollow Abbot puts them to rest as well. | Find the Scattered Coin Purses (floor 3) and bring them back to town. 0 / 3
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Throw Rock 2 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 3 [11] M 2 [12] T 1 [13] B Bag 0 [14] Spc Wait (greyed: Enter Use)
```

### 10

```text
/home/user/gamerquest/tools/petgamer/play "fight; key Enter; fight; key Enter; say Floor 1 is easy enough so far; I'm on Careful and Iron Strike, with Bandage ready"
```

```text
Call 9 of 90, run 1 of 40, about 1.4 hours played
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Embers.
Floor explored, 19 kills, 4 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Featherstep Boots, Greataxe of Embers, Sharp Short Sword, Leather Cap of the Fox, Chain Shirt.
Noted.
Health 64 / 64 | Mana 8 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
No enemies in sight.
Log: You hit the Kobold Slinger for 8. / The Kobold Slinger dies. (+5 XP) / Stairs down. Press Enter to take them. / You know where the stairs are. / Floor 3. You catch your breath.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Say a prayer at the Pilgrim's shrine, on floor 3 or 4 of Greyvein's catacombs. The dead are standing around it now, and killing the Hollow Abbot puts them to rest as well. | Find the Scattered Coin Purses (floor 3) and bring them back to town. 0 / 3
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Throw Rock 2 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp [10] H 0 [11] M 5 [12] T 1 [13] B Bag 6 [14] Spc Wait (greyed: Enter Use)
```

### 11

```text
/home/user/gamerquest/tools/petgamer/play "say Floor 2 went smoothly, and the potions are down to zero. Floor 3 is where I died before, so this is the test; fight; look"
```

```text
Call 10 of 90, run 1 of 40, about 1.4 hours played
Noted.
You stop: Health is low (22 of 64), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 22 / 64 | Mana 14 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
Enemies in sight: skeleton, kobold, kobold
Log: The Kobold Digger hits you for 5. / You hit the Skeleton for 7. / The Skeleton hits you for 1. / The Kobold Digger hits you for 5. / The Kobold Digger hits you for 5.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Say a prayer at the Pilgrim's shrine, on floor 3 or 4 of Greyvein's catacombs. The dead are standing around it now, and killing the Hollow Abbot puts them to rest as well. | Find the Scattered Coin Purses (floor 3) and bring them back to town. 0 / 3
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Throw Rock 2 mp 1 [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp 2 [8] 4 Catch Breath 0 mp 3 kills [9] 5 War Cry 4 mp [10] H 0 [11] M 5 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 6 [14] Spc Wait (greyed: Enter Use)
```

### 12

```text
/home/user/gamerquest/tools/petgamer/play "press Bandage; say Health at 22 with no potions and two kobolds on me, so I'm bandaging now; fight; look"
```

```text
Call 11 of 90, run 1 of 40, about 1.4 hours played
Noted.
You stop: Health is low (19 of 64), no Health Potions left, enemies in sight. "fight" again carries on. Gear found: Ring of Vigor.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 19 / 64 | Mana 13 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
Enemies in sight: kobold, kobold, kobold
Log: The Kobold Digger hits you for 5. / Critical! You hit Grithook the Kobold Digger for 13. / Grithook the Kobold Digger dies. (+19 XP) / The Kobold Digger hits you for 5. / The Kobold Digger hits you for 4.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Ready for turn-in | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Throw Rock 2 mp 2 [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp 1 [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 0 [11] M 6 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 7 [14] Spc Wait (greyed: Enter Use)
```

### 13

```text
/home/user/gamerquest/tools/petgamer/play "press Bandage; press Bandage; look"
```

```text
Call 12 of 90, run 1 of 40, about 1.4 hours played
Health 16 / 64 | Mana 16 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
Enemies in sight: slinger, kobold, kobold, kobold
Log: Bandage. / The Kobold Digger hits you for 4. / The Kobold Digger hits you for 4. / The Kobold Digger hits you for 4. / Bandage is recharging (2 turns).
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Ready for turn-in | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Throw Rock 2 mp 1 [6] 2 Bandage 3 mp 2 [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 0 [11] M 6 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 7 [14] Spc Wait (greyed: Enter Use)
```

### 14

```text
/home/user/gamerquest/tools/petgamer/play "press Catch Breath; press Iron Strike; say Down to 16 and four enemies, bandage recharging; I've got Catch Breath and Iron Strike up, and I'm not sure which one is going to save me; look"
```

```text
Call 13 of 90, run 1 of 40, about 1.4 hours played
Noted.
Health 1 / 64 | Mana 18 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
Enemies in sight: slinger, kobold, kobold, kobold
Log: Catch Breath. / The Kobold Slinger pelts you for 3. / The Kobold Digger hits you for 4. / The Kobold Digger hits you for 4. / The Kobold Digger hits you for 4.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Ready for turn-in | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Throw Rock 2 mp [6] 2 Bandage 3 mp 1 [7] 3 Iron Strike 4 mp* [8] 4 Catch Breath 0 mp 3 kills [9] 5 War Cry 4 mp [10] H 0 [11] M 6 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 7 [14] Spc Wait (greyed: Enter Use)
```

### 15

```text
/home/user/gamerquest/tools/petgamer/play "press Iron Strike; look"
```

```text
Call 14 of 90, run 1 of 40, about 1.4 hours played
Health 1 / 64 | Mana 18 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
Enemies in sight: slinger, kobold, kobold, kobold
Log: Catch Breath. / The Kobold Slinger pelts you for 3. / The Kobold Digger hits you for 4. / The Kobold Digger hits you for 4. / The Kobold Digger hits you for 4.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | The Lost Pilgrim Ready for turn-in | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Throw Rock 2 mp [6] 2 Bandage 3 mp 1 [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 3 kills [9] 5 War Cry 4 mp [10] H 0 [11] M 6 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 7 [14] Spc Wait (greyed: Enter Use)
```

### 16

```text
/home/user/gamerquest/tools/petgamer/play "say I'm at 1 HP and my button presses seem to be doing nothing new, the log is the same as the last turn; fight; look"
```

```text
Call 15 of 90, run 1 of 40, about 1.4 hours played
Noted.
The run is over: 46 kills in all.
You fell | On floor 3 of 5 | Lost all items and gold found this run | Kept 240 experience gained this run | The Lost Pilgrim done. Report back to the Pilgrim in Millbrook. | Back to town
BUTTONS: [1] Back to town
```

### 17

```text
/home/user/gamerquest/tools/petgamer/play "say The death screen is much nicer: You fell, floor 3 of 5, lost items, kept 240 XP. That's the right amount of information. Still died on floor 3 with no potions, because I went in with zero potions after floor 2 and the stop-on-low-health means I had to bandage by hand; say that felt fiddly. Back to town; look; remember Greyvein floor 3 with no potions is a death trap, stock up before going down; remember the death screen is clean now"
```

```text
Call 16 of 90, run 1 of 40, about 1.4 hours played
Noted.
Noted.
Written in your notebook.
Written in your notebook.
(The panel looks the same as last turn.)
BUTTONS: [1] Back to town
```

### 18

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; look"
```

```text
Call 17 of 90, run 1 of 40, about 1.4 hours played
Millbrook | Biscuit | 134 gold | Character level 23 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim (?), Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 19

```text
/home/user/gamerquest/tools/petgamer/play "say The Pilgrim has a question mark now, so I'll hand that in; first I'm off to the Market to stock potions, since I've got 134 gold and no potions left; go Market; look"
```

```text
Call 18 of 90, run 1 of 40, about 1.4 hours played
Noted.
Millbrook | Biscuit | 134 gold | Character level 23 | Menu O | Save slots
Message: The market. Walk into a shelf to buy one.
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge [not yours yet], Peg, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Menu O
```

### 20

```text
/home/user/gamerquest/tools/petgamer/play "go Health Potions; press 1; press 1; press 1; press 1; press 1; press 1; press 1; press 1; look"
```

```text
Call 19 of 90, run 1 of 40, about 1.4 hours played
Millbrook | Biscuit | 119 gold | Character level 23 | Menu O | Save slots
Health Potions says: "Bought one for 15 gold. You have 31 now, but you only carry 3 into a dungeon. The rest wait at home for later runs."
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge [not yours yet], Peg, the door
Bottom of the screen: (same as before)
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Menu O
```

### 21

```text
/home/user/gamerquest/tools/petgamer/play "say Oh, I bought only one potion because the shelf wanted a walk per buy, and the shopkeeper says I already have 30 at home. So I'd got that wrong: I'm not short on potions, I'm short on the 3 a run lets me carry. Say the 'you only carry 3' message is the clearest bit of info I've had on this. Escape; go Pilgrim; look"
```

```text
Call 20 of 90, run 1 of 40, about 1.4 hours played
Noted.
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 119 gold | Character level 23 | Menu O | Save slots
Health Potions says: "Bought one for 15 gold. You have 31 now, but you only carry 3 into a dungeon. The rest wait at home for later runs."
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge [not yours yet], Peg, the door
Bottom of the screen: (same as before)
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Menu O
```

### 22

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Pilgrim; look"
```

```text
Call 21 of 90, run 1 of 40, about 1.4 hours played
BANNER: New class: Priest - Set up your classes at the training hall.
Millbrook | Biscuit | 119 gold | Character level 23 | Build B | Menu O | Save slots
Pilgrim says: "It's quiet down there now, isn't it? I felt it, all the way up here. Like somebody opening a window in a stuffy room.

Kneel down a moment. Whatever answered you down there has been waiting a long time for someone to carry it, and I think it's picked you."
Message: The Lost Pilgrim done. Reward: the Priest class.
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (4 pieces, at the gear stand). Then clear Greyvein Mine (level 16+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 10 Scrap, 37 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 23

```text
/home/user/gamerquest/tools/petgamer/play "say Got the Priest class! A healer is exactly what I wanted for idling, so this is a good moment; go Training hall; look"
```

```text
Call 22 of 90, run 1 of 40, about 1.4 hours played
Noted.
Training hall | Character level 23 | 119 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 23 | Slot 1 | Warrior 26 | ✕ | Slot 2 | Mage 15 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Classes | Adventurer 23 | always | Warrior 26 | slot 1 | Mage 15 | slot 2 | Priest 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Warrior 26 | 248 of 271 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +2 Health · next point at level 37 | Armor · first point at level 37 | +1 weapon damage · next point at level 49 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 9–10 (130% of your weapon's 7–8) | War Cry ON YOUR BAR 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 23 [3] Slot 1 Warrior 26 [4] ✕ [5] Slot 2 Mage 15 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds [10] Adventurer 23 always [11] Warrior 26 slot 1* [12] Mage 15 slot 2 [13] Priest 1 [14] Take Warrior out
```

### 24

```text
/home/user/gamerquest/tools/petgamer/play "press Mage 15; press Priest 1; say I'm swapping Mage out for Priest in slot 2, because a level 1 Priest is a healer and I'd rather heal on the idle than blast packs with a Mage I haven't been using; look"
```

```text
Call 23 of 90, run 1 of 40, about 1.4 hours played
Noted.
Training hall | Character level 23 | 119 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 23 | Slot 1 | Warrior 26 | ✕ | Slot 2 | Mage 15 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Classes | Adventurer 23 | always | Warrior 26 | slot 1 | Mage 15 | slot 2 | Priest 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Your slots are full. Swap it in for | Warrior | Mage | Priest 1 | 0 of 25 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | Mana · first point at level 16 | Spell power · first point at level 61 | Mend 5 mana · no cooldown | Heal 8 Health, plus your spell power. | Heals 8 | STILL TO COME | Blessing at level 10 | Guardian Spirit at level 25 | Radiance at level 40 | Consecrate from a quest
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 23 [3] Slot 1 Warrior 26 [4] ✕ [5] Slot 2 Mage 15 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds [10] Adventurer 23 always [11] Warrior 26 slot 1 [12] Mage 15 slot 2 [13] Priest 1* [14] Warrior [15] Mage
```

### 25

```text
/home/user/gamerquest/tools/petgamer/play "press Mage; look"
```

```text
Call 24 of 90, run 1 of 40, about 1.4 hours played
Training hall | Character level 23 | 119 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 23 | Slot 1 | Warrior 26 | ✕ | Slot 2 | Priest 1 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Classes | Adventurer 23 | always | Warrior 26 | slot 1 | Mage 15 | Priest 1 | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Priest out | Priest 1 | 0 of 25 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | Mana · first point at level 16 | Spell power · first point at level 61 | Mend 5 mana · no cooldown | Heal 8 Health, plus your spell power. | Heals 13 (8 base, +3 spell power, +20% healing) | STILL TO COME | Blessing at level 10 | Guardian Spirit at level 25 | Radiance at level 40 | Consecrate from a quest
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 23 [3] Slot 1 Warrior 26 [4] ✕ [5] Slot 2 Priest 1 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds [10] Adventurer 23 always [11] Warrior 26 slot 1 [12] Mage 15 [13] Priest 1 slot 2* [14] Take Priest out
```

### 26

```text
/home/user/gamerquest/tools/petgamer/play "press Ability bar; look"
```

```text
Call 25 of 90, run 1 of 40, about 1.4 hours played
Training hall | Character level 23 | 119 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 23 | Slot 1 | Warrior 26 | ✕ | Slot 2 | Priest 1 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Throw Rock | 2 mp | ✕ | 2 | Bandage | 3 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | 1 Throw Rock 2 mp | 2 Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | 5 War Cry 4 mp | + Charge 5 mp | Priest | + Mend 5 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 23 [3] Slot 1 Warrior 26 [4] ✕ [5] Slot 2 Priest 1 [6] ✕ [7] Classes [8] Ability bar* [9] Talents and builds [10] ✕ [11] ✕ [12] ✕ [13] ✕ [14] ✕ [15] 1 Throw Rock 2 mp [16] 2 Bandage 3 mp [17] 4 Catch Breath 0 mp [18] + Power Strike 3 mp [19] 3 Iron Strike 4 mp [20] 5 War Cry 4 mp [21] + Charge 5 mp [22] + Mend 5 mp
```

### 27

```text
/home/user/gamerquest/tools/petgamer/play "press 1 Throw Rock 2 mp; press Mend 5 mp; say A full bar needs something taken off first, so I took Throw Rock off for Mend. Fair enough, but the screen should say which one to remove; look"
```

```text
Call 26 of 90, run 1 of 40, about 1.4 hours played
Noted.
Training hall | Character level 23 | 119 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 23 | Slot 1 | Warrior 26 | ✕ | Slot 2 | Priest 1 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Mend | 5 mp | ✕ | 2 | Bandage | 3 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | 2 Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | 5 War Cry 4 mp | + Charge 5 mp | Priest | 1 Mend 5 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 23 [3] Slot 1 Warrior 26 [4] ✕ [5] Slot 2 Priest 1 [6] ✕ [7] Classes [8] Ability bar* [9] Talents and builds [10] ✕ [11] ✕ [12] ✕ [13] ✕ [14] ✕ [15] + Throw Rock 2 mp [16] 2 Bandage 3 mp [17] 4 Catch Breath 0 mp [18] + Power Strike 3 mp [19] 3 Iron Strike 4 mp [20] 5 War Cry 4 mp [21] + Charge 5 mp [22] 1 Mend 5 mp
```

### 28

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; enter briarwood; look"
```

```text
Call 27 of 90, run 2 of 40, about 1.4 hours played
Health 64 / 64 | Mana 18 / 18 | The Briarwood · floor 1 / 4 | Menu O
Enemies in sight: wolf, wolf
Log: You enter The Briarwood. / You know where the stairs are.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 3 [11] M 2 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 0 [14] Spc Wait (greyed: Enter Use)
```

### 29

```text
/home/user/gamerquest/tools/petgamer/play "fight; key Enter; fight; key Enter; say Briarwood is nice and easy, and the three potions are in the bag; look"
```

```text
Call 28 of 90, run 2 of 40, about 1.5 hours played
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Tome, Maul of Precision, Boots, Sharp Mace.
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Embers, Ring of the Fox.
Noted.
Guard 5 | Health 64 / 64 | Mana 11 / 18 | The Briarwood · floor 3 / 4 | Menu O
No enemies in sight.
Log: The Wolf dies. (+1 XP) / You pick up a Mana Potion. / Stairs down. Press Enter to take them. / You know where the stairs are. / Floor 3. You catch your breath.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp [10] H 4 [11] M 7 [12] T 2 [13] B Bag 6 [14] Spc Wait (greyed: Enter Use)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/play "fight; key Enter; fight; look"
```

```text
Call 29 of 90, run 2 of 40, about 1.5 hours played
Floor explored, 25 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Precision, Bow of Embers, Staff of the Mind, Boots.
Floor explored, 12 kills. You stand on the way home (key Enter uses it). Gear found: Mace of Precision, Storm Gloves, Grim Mace, Gloves.
Guard 5 | Health 62 / 65 | Mana 14 / 18 | The Briarwood · floor 4 / 4 | Menu O
No enemies in sight.
Log: The Bandit Archer hits you for 1. / You hit the Bandit Archer for 9. / The Bandit Archer dies. (+4 XP) / Priest reaches level 3! / The way home. Press Enter to leave with your loot.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp [10] H 6 [11] M 9 [12] T 3 [13] B Bag 14 [14] Spc Wait [15] Enter Go home
```

### 31

```text
/home/user/gamerquest/tools/petgamer/play "key Enter; say Briarwood cleared, with plenty of loot and the Priest already at level 3. That was fun and quick; the Priest levelling as a side-bench character is a nice touch; look; items"
```

```text
Call 30 of 90, run 2 of 40, about 1.5 hours played
Noted.
ON YOU: [gloves] Gloves of Vigor (magic, level 1, gloves): +2% crit chance, +4 Health | [offhand] Tome of Embers (magic, level 18, offhand): +10% spell damage, +3 spell power | [chest] Jerkin of Vigor (magic, level 3, chest): +8 Health | [boots] Boots (normal, level 6, boots): +2% dodge | [ring] Ring of the Mind (magic, level 8, ring): +3 mana | [weapon] Mace of Precision (magic, level 18, weapon): 6–7 damage, +3% crit chance | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [amulet] Amulet of the Mind (magic, level 1, amulet): +2 mana
IN YOUR STASH, highest level first: Staff of the Fox (magic, level 18, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +3% dodge {if equipped: -2.5 damage, -1 spell power} | Maul of the Fox (magic, level 18, weapon): 9–11 damage, two-handed, +3% dodge {if equipped: +3.5 damage, -3 spell power} | Storm Maul (rare, level 18, weapon): 9–11 damage, two-handed, +3% crit chance, +3% dodge {if equipped: +3.5 damage, -3 spell power} | Hollow Hand Axe (rare, level 18, weapon): 4–10 damage, +1 weapon damage, +2 spell power {if equipped: +1.5 damage, +2 spell power} | Storm Gloves (rare, level 18, gloves): +5% crit chance, +2 spell power {if equipped: -4 Health, +2 spell power} | Ring of the Fox (magic, level 16, ring): +3% dodge | Boots (normal, level 16, boots): +2% dodge | Iron Chain Shirt (rare, level 16, chest): +4 armor, +3% crit chance, +3 mana {if equipped: -8 Health, +4 armor, +3 mana} | Buckler (normal, level 16, offhand): +2 armor {if equipped: +2 armor, -3 spell power} | Gloves (normal, level 16, gloves): +2% crit chance {if equipped: -4 Health} | Ring of Fortune (magic, level 15, ring): +13% chance of magic or better gear | Jerkin (normal, level 13, chest): +5 Health {if equipped: -3 Health} | Boots (normal, level 13, boots): +2% dodge | Tome of Vigor (magic, level 13, offhand): +10% spell damage, +1 spell power, +6 Health {if equipped: +6 Health, -2 spell power} | Leather Cap of the Scholar (magic, level 8, helmet): +3 Health, +5% XP earned {if equipped: -1 Health} (and 57 more, lower level)
Dungeon cleared | Reached floor 4 · 70 kills · 155 XP earned (kept) | Banked 129 gold, 11 Timber and brought home 14 items (see your cottage). | Played by hand: monsters dropped supplies 15% more often this run. | Brought home the Old Locket done. Hand it in at the job board. | Tome | Maul of Precision | Boots | Sharp Mace | Short Sword of Embers | Ring of the Fox | Short Sword of Precision | Bow of Embers | Staff of the Mind | Boots | Mace of Precision | Storm Gloves | Grim Mace | Gloves | Back to town
BUTTONS: [1] Back to town
```

### 32

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; look; say Briarwood loot is good, and Storm Gloves (+5 percent crit, +2 spell power) beats my Vigor gloves, while Ring of the Fox fills my empty ring slot. I'll equip both at the stand"
```

```text
Call 31 of 90, run 2 of 40, about 1.5 hours played
Noted.
Millbrook | Biscuit | 248 gold | Character level 24 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 10 Scrap, 48 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 33

```text
/home/user/gamerquest/tools/petgamer/play "go Your cottage; go the door; go Gear stand; wear Storm Gloves; wear Ring of the Fox; items; key Escape; go Job board; look"
```

```text
Call 32 of 90, run 2 of 40, about 1.5 hours played
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 248 gold | Character level 24 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 10 Scrap, 48 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 34

```text
/home/user/gamerquest/tools/petgamer/play "go Your cottage; look"
```

```text
Call 33 of 90, run 2 of 40, about 1.5 hours played
Millbrook | Biscuit | 248 gold | Character level 24 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket [not yours yet], Storage chest [not yours yet], Shelf, Switchboard [not yours yet], the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 10 Scrap, 48 Timber
BUTTONS: [1] Menu O
```

### 35

```text
/home/user/gamerquest/tools/petgamer/play "go Gear stand; wear Storm Gloves; wear Ring of the Fox; key Escape; say Done, gloves and ring are on; look"
```

```text
Call 34 of 90, run 2 of 40, about 1.5 hours played
You equip Storm Gloves instead of Gloves of Vigor.
You equip Ring of the Fox.
Noted.
Millbrook | Biscuit | 248 gold | Character level 24 | Menu O | Save slots
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket [not yours yet], Storage chest [not yours yet], Shelf, Switchboard [not yours yet], the door
Bottom of the screen: (same as before)
Supplies: 10 Scrap, 48 Timber
BUTTONS: [1] Menu O
```

### 36

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Job board; look"
```

```text
Call 35 of 90, run 2 of 40, about 1.5 hours played
Job board | 248 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Brought home the Old Locket | Reward: 90 XP, 20 gold | Hand in | Special | UNDERWAY | The Greyvein Dig MAIN | The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Reward: 180 gold, 245 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Goblin Bounty | The mill pays per goblin. Don't ask how they count. Kill 4 Goblins in the Goblin Warren. 0 / 4 | Reward: 50 XP, 12 gold | Taken | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ Brought home the Old Locket) [3] Goblin Warren!* [4] Briarwood! [5] Greyvein Mine! [6] Take it (Back to the Warren)
```

### 37

```text
/home/user/gamerquest/tools/petgamer/play "press Hand in; say Handing in the Locket. The job board is clear and kind of nice, the Greyvein Dig is the main job with 180 gold and 245 XP, so that's the next target, and I can't go there yet at 0 of 3 potions per run without caution; look"
```

```text
Call 36 of 90, run 2 of 40, about 1.5 hours played
Noted.
Job board | 268 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Brought home the Old Locket | Handed in | Special | UNDERWAY | The Greyvein Dig MAIN | The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Reward: 180 gold, 245 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Goblin Bounty | The mill pays per goblin. Don't ask how they count. Kill 4 Goblins in the Goblin Warren. 0 / 4 | Reward: 50 XP, 12 gold | Taken | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Brought home the Old Locket: 20 gold, 90 XP. Priest reaches level 4!
BUTTONS: [1] Leave Esc [2] Goblin Warren!* [3] Briarwood! [4] Greyvein Mine! [5] Take it (Back to the Warren)
```

### 38

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; enter warren; fight; key Enter; fight; key Enter; look"
```

```text
Call 37 of 90, run 3 of 40, about 1.6 hours played
Floor explored, 6 kills. You stand on the stairs (key Enter uses it). Gear found: Tome, Jerkin.
Floor explored, 8 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of Precision, Jerkin of the Fox.
Guard 5 | Health 61 / 61 | Mana 3 / 18 | The Goblin Warren · floor 3 / 3 | Menu O
No enemies in sight.
Log: You open the Iron-Bound Chest: 22 gold and Jerkin of the Fox (magic). / Opened the Iron-Bound Chest done. Hand it in at the job board. / You pick up 5 gold. / Stairs down. Press Enter to take them. / Floor 3. You catch your breath.
Objectives: Objectives ▾ J | Bounty: kill 4 Goblins 3 / 4 | Opened the Iron-Bound Chest Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp (dimmed: you can't use it right now) [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp (dimmed: you can't use it right now) [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp (dimmed: you can't use it right now) [10] H 7 [11] M 3 [12] T 2 [13] B Bag 4 [14] Spc Wait (greyed: Enter Use)
```

### 39

```text
/home/user/gamerquest/tools/petgamer/play "fight; key Enter; fight; look"
```

```text
Call 38 of 90, run 3 of 40, about 1.6 hours played
Floor explored, 8 kills. You stand on the way home (key Enter uses it). Gear found: Amulet of Vigor, Bow of the Fox, Sharp Maul, Mace of the Fox.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Dungeon cleared | Reached floor 3 · 22 kills · 29 XP earned (kept) | Banked 72 gold, 4 Scrap and brought home 8 items (see your cottage). | Opened the Iron-Bound Chest done. Hand it in at the job board. | Goblin Bounty done. Hand it in at the job board. | Played by hand: monsters dropped supplies 15% more often this run. | Tome | Jerkin | Boots of Precision | Jerkin of the Fox | Amulet of Vigor | Bow of the Fox | Sharp Maul | Mace of the Fox | Back to town
BUTTONS: [1] Back to town
```

### 40

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; look; say The Goblin Warren was quick and tidy, 22 kills in a few calls, which is the kind of run I like. The Dungeon cleared summary tells me what I banked and what I brought home, that's good"
```

```text
Call 39 of 90, run 3 of 40, about 1.6 hours played
Noted.
Millbrook | Biscuit | 340 gold | Character level 24 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (3 pieces, at the gear stand). Then clear Greyvein Mine (level 16+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 14 Scrap, 48 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 41

```text
/home/user/gamerquest/tools/petgamer/play "go Job board; press Hand in; look"
```

```text
Call 40 of 90, run 3 of 40, about 1.6 hours played
Job board | 340 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Opened the Iron-Bound Chest | Handed in | ✓ Goblin Bounty | Reward: 50 XP, 12 gold | Hand in | Special | UNDERWAY | The Greyvein Dig MAIN | The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Reward: 180 gold, 245 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Bats in the Belfry | Bats are nesting in the tunnels and getting into the flour. Nobody's happy about it. Kill 5 Bats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Opened the Iron-Bound Chest: 45 XP. Priest reaches level 5!
BUTTONS: [1] Leave Esc [2] Hand in (✓ Goblin Bounty) [3] Goblin Warren!* [4] Briarwood! [5] Greyvein Mine! [6] Take it (Bats in the Belfry) [7] Take it (Back to the Warren)
```

### 42

```text
/home/user/gamerquest/tools/petgamer/play "press Hand in; key Escape; say Greyvein Dig is the main job at 180 gold and 245 XP, and I have 340 gold and a Priest at level 5 now, so I'm going back to Greyvein with the Mend on the bar; enter greyvein; fight; key Enter; fight; look"
```

```text
Call 41 of 90, run 4 of 40, about 1.7 hours played
Noted.
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt, Jerkin of the Fox.
Floor explored, 21 kills. You stand on the stairs (key Enter uses it). Gear found: Bitter Greataxe, Leather Cap, Mace of the Fox, Tome of the Mind.
Guard 1 | Health 61 / 61 | Mana 3 / 18 | Greyvein Mine · floor 2 / 5 | Menu O
No enemies in sight.
Log: Adventurer reaches level 25! / You pick up a Health Potion. / You pick up 4 gold. / You find Tome of the Mind (magic). / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Find the Scattered Coin Purses (floor 3) and bring them back to town. 0 / 3
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp (dimmed: you can't use it right now) [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp (dimmed: you can't use it right now) [8] 4 Catch Breath 0 mp 1 kill [9] 5 War Cry 4 mp (dimmed: you can't use it right now) [10] H 4 [11] M 5 [12] T 2 [13] B Bag 6 [14] Spc Wait [15] Enter Descend
```

### 43

```text
/home/user/gamerquest/tools/petgamer/play "press Catch Breath; key Enter; say Mana is only 3 going down to floor 3, where the packs got me last time, so I'm catching my breath first; look"
```

```text
Call 42 of 90, run 4 of 40, about 1.7 hours played
Noted.
Guard 1 | Health 61 / 61 | Mana 6 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
No enemies in sight.
Log: You find Tome of the Mind (magic). / Stairs down. Press Enter to take them. / Catch Breath recharges after 1 more kill. / You know where the stairs are. / Floor 3. You catch your breath.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Find the Scattered Coin Purses (floor 3) and bring them back to town. 0 / 3
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 1 kill [9] 5 War Cry 4 mp [10] H 4 [11] M 5 [12] T 2 [13] B Bag 6 [14] Spc Wait (greyed: Enter Use)
```

### 44

```text
/home/user/gamerquest/tools/petgamer/play "fight; look"
```

```text
Call 43 of 90, run 4 of 40, about 1.8 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap of Fortune, Gloves, Buckler of Embers.
Guard 3 | Health 56 / 61 | Mana 0 / 18 | Greyvein Mine · floor 3 / 5 | Menu O
No enemies in sight.
Log: You hit the Skeleton for 4. / The Skeleton hits you for 2. / You hit the Skeleton for 6. / The Skeleton dies. (+7 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp (dimmed: you can't use it right now) [6] 2 Bandage 3 mp (dimmed: you can't use it right now) [7] 3 Iron Strike 4 mp (dimmed: you can't use it right now) [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp (dimmed: you can't use it right now) [10] H 6 [11] M 5 [12] T 3 [13] B Bag 9 [14] Spc Wait [15] Enter Descend
```

### 45

```text
/home/user/gamerquest/tools/petgamer/play "say Floor 3 went fine this time: the potions and the Priest's Mend mean I'm not at zero, and the Objectives panel says the Coin Purses are in hand. Going to floor 4; key Enter; fight; look"
```

```text
Call 44 of 90, run 4 of 40, about 1.8 hours played
Noted.
You stop: Health is low (24 of 61), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 24 / 61 | Mana 18 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: ghoul, ghoul, ghoul
Log: You dodge the Ghoul's attack. / Mend. / The Ghoul hits you for 8. / The Ghoul hits you for 7. / The Ghoul hits you for 7.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp [10] H 0 [11] M 5 [12] T 3 (dimmed: you can't use it right now) [13] B Bag 9 [14] Spc Wait (greyed: Enter Use)
```

### 46

```text
/home/user/gamerquest/tools/petgamer/play "press War Cry; press Mend; say Three ghouls at 24 HP with no potions. War Cry first, then Mend, and I'm hoping the softer hits hold; look"
```

```text
Call 45 of 90, run 4 of 40, about 1.8 hours played
Noted.
Health 10 / 61 | Mana 18 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: ghoul, ghoul, ghoul
Log: The Ghoul hits you for 4. / Mend. / The Ghoul hits you for 6. / The Ghoul hits you for 4. / The Ghoul hits you for 6.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp 9 [10] H 0 [11] M 5 [12] T 3 (dimmed: you can't use it right now) [13] B Bag 9 [14] Spc Wait (greyed: Enter Use)
```

### 47

```text
/home/user/gamerquest/tools/petgamer/play "press Mend; press Mend; look"
```

```text
Call 46 of 90, run 4 of 40, about 1.8 hours played
Health 25 / 61 | Mana 15 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: ghoul, ghoul, ghoul
Log: The Ghoul hits you for 4. / Mend. / You dodge the Ghoul's attack. / You dodge the Ghoul's attack. / The Ghoul hits you for 4.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp 7 [10] H 0 [11] M 5 [12] T 3 (dimmed: you can't use it right now) [13] B Bag 9 [14] Spc Wait (greyed: Enter Use)
```

### 48

```text
/home/user/gamerquest/tools/petgamer/play "press Iron Strike; press Mend; press Iron Strike; look"
```

```text
Call 47 of 90, run 4 of 40, about 1.8 hours played
Health 32 / 61 | Mana 14 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: ghoul, ghoul, ghoul
Log: The Ghoul hits you for 4. / Mend. / You dodge the Ghoul's attack. / The Ghoul hits you for 5. / The Ghoul hits you for 4.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp 6 [10] H 0 [11] M 5 [12] T 3 (dimmed: you can't use it right now) [13] B Bag 9 [14] Spc Wait (greyed: Enter Use)
```

### 49

```text
/home/user/gamerquest/tools/petgamer/play "say Iron Strike seems to do nothing when I press it here, no log line at all, which is confusing; press Mend; press Mend; look"
```

```text
Call 48 of 90, run 4 of 40, about 1.8 hours played
Noted.
Health 23 / 61 | Mana 16 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: ghoul, ghoul, ghoul
Log: The Ghoul hits you for 7. / Mend. / The Ghoul hits you for 6. / The Ghoul hits you for 6. / The Ghoul hits you for 8.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp 4 [10] H 0 [11] M 5 [12] T 3 (dimmed: you can't use it right now) [13] B Bag 9 [14] Spc Wait (greyed: Enter Use)
```

### 50

```text
/home/user/gamerquest/tools/petgamer/play "press Mend; press Mend; press Mend; look"
```

```text
Call 49 of 90, run 4 of 40, about 1.8 hours played
Health 25 / 61 | Mana 14 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: ghoul, ghoul, ghoul
Log: You dodge the Ghoul's attack. / Mend. / The Ghoul hits you for 6. / The Ghoul hits you for 8. / The Ghoul hits you for 8.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp 2 [10] H 0 [11] M 5 [12] T 3 (dimmed: you can't use it right now) [13] B Bag 9 [14] Spc Wait (greyed: Enter Use)
```

### 51

```text
/home/user/gamerquest/tools/petgamer/play "press Mend; press Mend; press Mend; look"
```

```text
Call 50 of 90, run 4 of 40, about 1.8 hours played
Health 21 / 61 | Mana 15 / 18 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: ghoul, ghoul, ghoul
Log: The Ghoul hits you for 6. / Mend. / The Ghoul hits you for 6. / The Ghoul hits you for 6. / The Ghoul hits you for 7.
Objectives: Objectives ▾ J | The Greyvein Dig The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp [10] H 0 [11] M 5 [12] T 3 (dimmed: you can't use it right now) [13] B Bag 9 [14] Spc Wait (greyed: Enter Use)
```

### 52

```text
/home/user/gamerquest/tools/petgamer/play "say Only one of my three presses seems to go through each call, so the Mend chain is slow and I can't tell which presses worked. That's a real problem in a fight; fight; look"
```

```text
Call 51 of 90, run 4 of 40, about 1.8 hours played
Noted.
The run is over: 46 kills in all.
You fell | On floor 4 of 5 | Lost all items and gold found this run | Kept 222 experience gained this run | Back to town
BUTTONS: [1] Back to town
```

### 53

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; say Greyvein floor 4 killed me: three ghouls hit for 6 to 8 each and Mend heals about 8, so I couldn't keep up. I'd gone down with 3 potions and no reserve. I'm going back to Briarwood to level up and let the Priest grow; look"
```

```text
Call 52 of 90, run 4 of 40, about 1.8 hours played
Noted.
Millbrook | Biscuit | 352 gold | Character level 25 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 14 Scrap, 48 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 54

```text
/home/user/gamerquest/tools/petgamer/play "go Training hall; press Talents and builds; look"
```

```text
Call 53 of 90, run 4 of 40, about 1.8 hours played
Training hall | Character level 25 | 1 talent point to spend | 352 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 25 | Slot 1 | Warrior 28 | ✕ | Slot 2 | Priest 8 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 7 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree draws on the same points. A tier opens once you've spent 3 points per tier above it in that tree, 3 for tier 2 and up to 18 for tier 7, and the class has reached the level it shows. The talent marked Milestone in each tier is free as soon as the tier opens. That's enough to take one tree to its capstone and another five tiers deep, but never two capstones. Changing your mind is free while you're in town. | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above, and Priest level 10 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 25 [3] Slot 1 Warrior 28 [4] ✕ [5] Slot 2 Priest 8 [6] ✕ [7] Classes [8] Ability bar [9] Talents and builds 1* [10] Reset all [11] + (Greater Mend) [12] + (Devotion)
```

### 55

```text
/home/user/gamerquest/tools/petgamer/play "press + (Devotion); say Spending my one point on Devotion, since my heals keep losing to the ghouls and it's the only healing talent I can afford right now; look"
```

```text
Call 54 of 90, run 4 of 40, about 1.8 hours played
Noted.
Training hall | Character level 25 | 352 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 25 | Slot 1 | Warrior 28 | ✕ | Slot 2 | Priest 8 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Talents · 0 of 7 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree draws on the same points. A tier opens once you've spent 3 points per tier above it in that tree, 3 for tier 2 and up to 18 for tier 7, and the class has reached the level it shows. The talent marked Milestone in each tier is free as soon as the tier opens. That's enough to take one tree to its capstone and another five tiers deep, but never two capstones. Changing your mind is free while you're in town. | Priest tree · 1 point Reset | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 1 / 3 | Healing from any class's abilities is 5% stronger per rank. (5% stronger total) | + | − | Tier 2 | Spend 2 more points above, and Priest level 10 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 5 more points above, a ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 25 [3] Slot 1 Warrior 28 [4] ✕ [5] Slot 2 Priest 8 [6] ✕ [7] Classes [8] Ability bar [9] Talents and builds* [10] Reset all [11] Reset [12] − (Devotion)
```

### 56

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; enter briarwood; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 55 of 90, run 5 of 40, about 1.8 hours played
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Vigor.
Floor explored, 20 kills. You stand on the stairs (key Enter uses it). Gear found: Bow of Embers, Buckler.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of Fortune.
Guard 5 | Health 57 / 61 | Mana 7 / 18 | The Briarwood · floor 3 / 4 | Menu O
No enemies in sight.
Log: You dodge the Bandit Archer's attack. / You hit the Bandit Archer for 10. / The Bandit Archer dies. (+2 XP) / You pick up a Health Potion. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Helped the Woodcutter Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Mend 5 mp [6] 2 Bandage 3 mp [7] 3 Iron Strike 4 mp [8] 4 Catch Breath 0 mp 1 kill [9] 5 War Cry 4 mp [10] H 9 [11] M 2 [12] T 2 [13] B Bag 4 [14] Spc Wait [15] Enter Descend
```

### 57

```text
/home/user/gamerquest/tools/petgamer/play "key Enter; fight; key Enter; fight; look"
```

```text
Call 56 of 90, run 5 of 40, about 1.9 hours played
Floor explored, 12 kills. You stand on the way home (key Enter uses it). Gear found: Amulet of Precision, Sharp Short Sword, Hollow Short Sword, Amulet of the Fox, Ring of Embers.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Dungeon cleared | Reached floor 4 · 58 kills · 124 XP earned (kept) | Banked 117 gold, 9 Timber and brought home 9 items (see your cottage). | Helped the Woodcutter done. Hand it in at the job board. | Played by hand: monsters dropped supplies 15% more often this run. | Short Sword of Vigor | Bow of Embers | Buckler | Amulet of Fortune | Amulet of Precision | Sharp Short Sword | Hollow Short Sword | Amulet of the Fox | Ring of Embers | Back to town
BUTTONS: [1] Back to town
```

### 58

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Hand in; key Escape; say Briarwood clean again, 58 kills, and the potions held. The stash is filling up with gear I'm not going to use, so a loot bucket from Tobin is starting to look worth it; look"
```

```text
Call 57 of 90, run 5 of 40, about 1.9 hours played
Noted.
Millbrook | Biscuit | 501 gold | Character level 25 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (4 pieces, at the gear stand). Then get a Practice dummy from Tobin's workshop, so Auto uses your abilities (Adventuring tab). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 14 Scrap, 57 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 59

```text
/home/user/gamerquest/tools/petgamer/play "say Next line says get a Practice dummy from Tobin's workshop so Auto uses abilities. I've got 501 gold, so that's easy; go Workshop; look"
```

```text
Call 58 of 90, run 5 of 40, about 1.9 hours played
Noted.
Workshop | 501 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring 2 | Around town 3 | Your cottage 1 | Built 1 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Forge | Get the cold forge behind the market going again, and the smith comes back to work it. Pick a slot, pay him, and he makes you a piece of gear for it: good, bad or very good. A lit forge might draw someone else to town, too. Someone who likes the heat. | While it stands: Your hits do 10% more damage to Burning enemies. | 8 Timber, 600 gold (you have 57 Timber, 501 gold) | Build it | Old oak | Brings the Grove Warden, who teaches the Druid. The quest is in Thornwick Grove. | Bring the old oak back to life. The Grove Warden comes to see it, and has a job for you in Thornwick Grove. | While it stands: +2% dodge. | 40 Ore, 25 Timber (you have 0 Ore, 57 Timber) | Ore comes from Greyvein Mine. | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level l ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1* [3] Adventuring 2 [4] Around town 3 [5] Your cottage 1 [6] Built 1 (greyed: Build it) (greyed: Build it) [7] Build it (Library) (greyed: Build it) (greyed: Build it)
```

### 60

```text
/home/user/gamerquest/tools/petgamer/play "press Adventuring; look; more"
```

```text
Call 59 of 90, run 5 of 40, about 1.9 hours played
...eads to a class's capstone. | Library | A library for the Wandering Scholar, so his notebooks stop going missing. | While it stands: +5 mana. | 40 Timber (you have 57 Timber) | Build it | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to drill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 14 Scrap, 57 Timber) | Build it | Chapel | A small chapel for the Pilgrim. | While it stands: Healing is 5% stronger. | 40 Ore (you have 0 Ore) | Ore comes from Greyvein Mine. | Build it | Tobin has 6 more ideas here for later, starting with supplies from Greyvein Mine. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
Workshop | 501 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring 2 | Around town 3 | Your cottage 1 | Built 1 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 0 Ore, 501 gold) | Ore comes from Greyvein Mine. | Build it | Practice dummy | Auto uses the abilities you pick, in the order you pick them. | 8 Timber, 400 gold (you have 57 Timber, 501 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 57 Timber, 501 gold) | Build it | Waymarkers | Idle mode: tap Auto once and it plays the whole dungeon by itself, stairs and all, and walks you home at the end. | 12 Ore, 900 gold (you have 0 Ore, 501 gold) | Ore comes from Greyvein Mine. | Build it | Tobin has 2 more ideas here for later, starting with supplies from Greyvein Mine. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring 2* [4] Around town 3 [5] Your cottage 1 [6] Built 1 (greyed: Build it) [7] Build it (Practice dummy) [8] Build it (Potion belt) (greyed: Build it)
```

### 61

```text
/home/user/gamerquest/tools/petgamer/play "press Build it (Practice dummy); say Built the Practice dummy for 400 gold. That leaves 101 gold, so the Potion belt will have to wait; look"
```

```text
Call 60 of 90, run 5 of 40, about 1.9 hours played
Noted.
Workshop | 101 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town 2 | Your cottage | Built 2 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 0 Ore, 101 gold) | Ore comes from Greyvein Mine. | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 49 Timber, 101 gold) | Build it | Waymarkers | Idle mode: tap Auto once and it plays the whole dungeon by itself, stairs and all, and walks you home at the end. | 12 Ore, 900 gold (you have 0 Ore, 101 gold) | Ore comes from Greyvein Mine. | Build it | Tobin has 2 more ideas here for later, starting with supplies from Greyvein Mine. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass. | Tobin builds you the practice dummy. Its settings are in the Menu.
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring* [4] Around town 2 [5] Your cottage [6] Built 2 (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 62

```text
/home/user/gamerquest/tools/petgamer/play "say The workshop's Adventuring tab is clear: each building says what it does, what it costs and what you have. The dummy's settings are in the Menu, so I'm going to check that; key Escape; key Escape; look"
```

```text
Call 61 of 90, run 5 of 40, about 1.9 hours played
Noted.
Millbrook | Biscuit | 101 gold | Character level 25 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (4 pieces, at the gear stand). Then clear Greyvein Mine (level 16+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 14 Scrap, 49 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 63

```text
/home/user/gamerquest/tools/petgamer/play "menu; look"
```

```text
Call 62 of 90, run 5 of 40, about 1.9 hours played
Unknown action. Use: look, go, enter, press, type, choose, key, more, items, wear, build, wait, say, remember, notes, fight, idle.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 101 gold | Character level 25 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 14 Scrap, 49 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 64

```text
/home/user/gamerquest/tools/petgamer/play "say Menu isn't a command I can type, only the button on screen; press Menu O; look"
```

```text
Call 63 of 90, run 5 of 40, about 1.9 hours played
Noted.
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot. These apply to every save slot. | Mode | On | Careful | Off | Hold F or the Auto button, and it plays until you let go. | Abilities | Off | On | Auto only walks and swings your weapon. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Potion belt (Auto drinks potions and reads Escape Scrolls at the Health and mana you choose), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Waymarkers (Idle mode).
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On* [6] Careful [7] Off [8] Off* [9] On [10] Choose abilities
```

### 65

```text
/home/user/gamerquest/tools/petgamer/play "press 9; say The Auto abilities setting is the one that matters for me. I've switched it On so the dummy's abilities actually get used; press Done O; enter briarwood; look"
```

```text
Call 64 of 90, run 6 of 40, about 1.9 hours played
Noted.
Health 61 / 61 | Mana 18 / 18 | The Briarwood · floor 1 / 4 | Menu O
No enemies in sight.
Log: You enter The Briarwood. / You know where the stairs are.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Off [6] On* [7] Choose… [8] 1 Mend 5 mp [9] 2 Bandage 3 mp [10] 3 Iron Strike 4 mp [11] 4 Catch Breath 0 mp [12] 5 War Cry 4 mp [13] H 3 [14] M 2 [15] T 1 [16] B Bag 0 [17] Spc Wait (greyed: Enter Use)
```

### 66

```text
/home/user/gamerquest/tools/petgamer/play "fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 65 of 90, run 6 of 40, about 1.9 hours played
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Mace of Precision, Sharp Short Sword.
Floor explored, 19 kills. You stand on the stairs (key Enter uses it). Gear found: Grim Staff, Tome of the Mind, Chain Shirt, Amulet of Fortune, Sharp Mace.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of the Mind, Jerkin, Staff.
Guard 8 | Health 56 / 61 | Mana 9 / 18 | The Briarwood · floor 3 / 4 | Menu O
No enemies in sight.
Log: You pick up 6 gold. / You pick up 6 gold. / You pick up 4 gold. / You pick up 9 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Helped the Grieving Brother Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Off [6] On* [7] Choose… [8] 1 Mend 5 mp [9] 2 Bandage 3 mp [10] 3 Iron Strike 4 mp [11] 4 Catch Breath 0 mp 1 kill [12] 5 War Cry 4 mp [13] H 8 [14] M 4 [15] T 1 [16] B Bag 10 [17] Spc Wait [18] Enter Descend
```

### 67

```text
/home/user/gamerquest/tools/petgamer/play "key Enter; fight; key Enter; fight; look"
```

```text
Call 66 of 90, run 6 of 40, about 2.0 hours played
Floor explored, 12 kills. You stand on the way home (key Enter uses it). Gear found: Leather Cap of the Scholar, Quiet Staff, Chain Shirt of the Mind, Tome of Vigor.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Dungeon cleared | Reached floor 4 · 63 kills · 129 XP earned (kept) | Banked 112 gold, 15 Timber and brought home 14 items (see your cottage). | Helped the Grieving Brother done. Hand it in at the job board. | Played by hand: monsters dropped supplies 15% more often this run. | Mace of Precision | Sharp Short Sword | Grim Staff | Tome of the Mind | Chain Shirt | Amulet of Fortune | Sharp Mace | Ring of the Mind | Jerkin | Staff | Leather Cap of the Scholar | Quiet Staff | Chain Shirt of the Mind | Tome of Vigor | Back to town
BUTTONS: [1] Back to town
```

### 68

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Hand in; key Escape; say Two clean Briarwood runs in a row, and I'm up to 213 gold towards the 400 Potion belt. The stash is full of Sharp Short Swords and Chain Shirts I'll never wear, so selling them would be nice; look"
```

```text
Call 67 of 90, run 6 of 40, about 2.0 hours played
Noted.
Millbrook | Biscuit | 253 gold | Character level 26 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 14 Scrap, 64 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 69

```text
/home/user/gamerquest/tools/petgamer/play "go Job board; press Hand in; key Escape; say Going back out for another Briarwood run to save toward the Potion belt; key Escape; enter briarwood; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 68 of 90, run 6 of 40, about 2.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Noted.
Job board | 253 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Special | UNDERWAY | The Greyvein Dig MAIN | The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Reward: 180 gold, 245 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Bats in the Belfry | Bats are nesting in the tunnels and getting into the flour. Nobody's happy about it. Kill 5 Bats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Goblin Warren!* [3] Briarwood! [4] Greyvein Mine! [5] Take it (Bats in the Belfry) [6] Take it (Back to the Warren)
```

### 70

```text
/home/user/gamerquest/tools/petgamer/play "say Nothing to hand in at the board, so I'll go straight back to Briarwood to save toward the Potion belt; key Escape; enter briarwood; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 69 of 90, run 7 of 40, about 2.1 hours played
Noted.
Floor explored, 10 kills. You stand on the stairs (key Enter uses it). Gear found: Staff, Gilded Amulet.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Staff, Buckler.
Floor explored, 17 kills. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt, Gilded Ring, Iron Tome, Leather Cap.
Floor explored, 12 kills. You stand on the way home (key Enter uses it). Gear found: Staff of the Mind, The Captain's Tricorn, Gloves of Precision, Hand Axe of Precision.
Guard 5 | Health 59 / 61 | Mana 4 / 18 | The Briarwood · floor 4 / 4 | Menu O
No enemies in sight.
Log: War Cry! / You hit the Bandit Thug for 8. / The Bandit Thug dies. (+3 XP) / You pick up 8 gold. / The way home. Press Enter to leave with your loot.
Objectives: Objectives ▾ J | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Off [6] On* [7] Choose… [8] 1 Mend 5 mp (dimmed: you can't use it right now) [9] 2 Bandage 3 mp [10] 3 Iron Strike 4 mp [11] 4 Catch Breath 0 mp 1 kill [12] 5 War Cry 4 mp [13] H 9 [14] M 6 [15] T 2 [16] B Bag 12 [17] Spc Wait [18] Enter Go home
```

### 71

```text
/home/user/gamerquest/tools/petgamer/play "key Enter; say Four floors of Briarwood in one call, and it worked without a hitch. The Scattered Coin Purses objective is still showing after I've been to Greyvein, so I don't know if I've got them or if they're still in the bag; look"
```

```text
Call 70 of 90, run 7 of 40, about 2.1 hours played
Noted.
Dungeon cleared | Reached floor 4 · 52 kills · 106 XP earned (kept) | Banked 103 gold, 13 Timber and brought home 12 items (see your cottage). | Played by hand: monsters dropped supplies 15% more often this run. | Brought home the Scattered Coin Purse done. Hand it in at the job board. | Staff | Gilded Amulet | Staff | Buckler | Chain Shirt | Gilded Ring | Iron Tome | Leather Cap | Staff of the Mind | The Captain's Tricorn | Gloves of Precision | Hand Axe of Precision | Back to town
BUTTONS: [1] Back to town
```

### 72

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Hand in; look"
```

```text
Call 71 of 90, run 7 of 40, about 2.1 hours played
Job board | 376 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Brought home the Scattered Coin Purse | Handed in | Special | UNDERWAY | The Greyvein Dig MAIN | The Bandit Captain's ledger says half her tolls went to whoever's digging out Greyvein Mine. Go down and find out who that is. | Reward: 180 gold, 245 XP | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Bats in the Belfry | Bats are nesting in the tunnels and getting into the flour. Nobody's happy about it. Kill 5 Bats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Brought home the Scattered Coin Purse: 20 gold, 90 XP.
BUTTONS: [1] Leave Esc [2] Goblin Warren!* [3] Briarwood! [4] Greyvein Mine! [5] Take it (Bats in the Belfry) [6] Take it (Back to the Warren)
```

### 73

```text
/home/user/gamerquest/tools/petgamer/play "say 376 gold and the Potion belt is 400, so one more Briarwood and I'll build it. Hand-in showed the reward cleanly; key Escape; enter briarwood; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; look"
```

```text
Call 72 of 90, run 8 of 40, about 2.2 hours played
Noted.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Staff, Boots, Short Sword of the Fox.
Floor explored, 20 kills. You stand on the stairs (key Enter uses it). Gear found: Bitter Hand Axe, Maul of the Fox, Buckler.
Floor explored, 22 kills. You stand on the stairs (key Enter uses it). Gear found: Gloves of Vigor, Mace of the Fox, Mace of Vigor.
Floor explored, 12 kills. You stand on the way home (key Enter uses it). Gear found: Sharp Mace, Iron Hand Axe, Leather Cap of Vigor, Sturdy Buckler.
Dungeon cleared | Reached floor 4 · 68 kills · 118 XP earned (kept) | Banked 172 gold, 19 Timber and brought home 13 items (see your cottage). | Opened the Smuggler's Strongbox done. Hand it in at the job board. | Played by hand: monsters dropped supplies 15% more often this run. | Staff | Boots | Short Sword of the Fox | Bitter Hand Axe | Maul of the Fox | Buckler | Gloves of Vigor | Mace of the Fox | Mace of Vigor | Sharp Mace | Iron Hand Axe | Leather Cap of Vigor | Sturdy Buckler | Back to town
BUTTONS: [1] Back to town
```

### 74

```text
/home/user/gamerquest/tools/petgamer/play "press Back to town; go Job board; press Hand in; key Escape; go Workshop; press Adventuring; press Build it (Potion belt); say Potion belt is in. Auto can drink potions now; look"
```

```text
Call 73 of 90, run 8 of 40, about 2.2 hours played
Noted.
Workshop | 148 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town 2 | Your cottage | Built 3 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 0 Ore, 148 gold) | Ore comes from Greyvein Mine. | Build it | Waymarkers | Idle mode: tap Auto once and it plays the whole dungeon by itself, stairs and all, and walks you home at the end. | 12 Ore, 900 gold (you have 0 Ore, 148 gold) | Ore comes from Greyvein Mine. | Build it | Tobin has 2 more ideas here for later, starting with supplies from Greyvein Mine. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass. | Tobin builds you the potion belt. Its settings are in the Menu.
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring* [4] Around town 2 [5] Your cottage [6] Built 3 (greyed: Build it) (greyed: Build it)
```

### 75

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; say Potion belt is built, so Auto will drink potions for me now, which is what I'd been missing. Waymarkers (Idle) needs 12 Ore from Greyvein and 900 gold, so Greyvein is the next target; remember Potion belt built, Auto abilities on, Priest in slot 2 with Mend; remember Greyvein floor 4 ghouls beat me with 3 potions, so go down with a full belt; remember the Next line alternates between cottage gear and the dummy; remember the death screen reads well, keep it"
```

```text
Call 74 of 90, run 8 of 40, about 2.2 hours played
Noted.
Written in your notebook.
Written in your notebook.
Written in your notebook.
Written in your notebook.
Millbrook | Biscuit | 148 gold | Character level 27 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 14 Scrap, 90 Timber
BUTTONS: [1] Build B [2] Menu O
```

### 76

```text
/home/user/gamerquest/tools/petgamer/play "say Thanks for the session. I'm at level 27, I've got a Priest, the Potion belt and the Practice dummy, and I'd keep playing: Greyvein for the Ore is the next thing I want, with the belt full this time"
```

```text
Call 75 of 90, run 8 of 40, about 2.2 hours played
Noted.
Millbrook | Biscuit | 148 gold | Character level 27 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board, Training hall, Workshop, Your cottage, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 14 Scrap, 90 Timber
BUTTONS: [1] Build B [2] Menu O
```

## Report

Biscuit's playtest report (about 2.2 hours of game time, 75 of 90 calls, 8 of 40 runs).

Where I got to: character level 27, Adventurer 25 bench, Warrior 28 in slot 1, Priest in slot 2 (Mend on the bar, one Devotion talent point), Millbrook. Cleared Briarwood four times and Goblin Warren once. Died twice in Greyvein Mine (floor 3 with no potions, then floor 4 to three ghouls). Unlocked the Priest class (Lost Pilgrim). Built the Practice dummy and the Potion belt. Still short: Waymarkers (needs 900 gold and 12 Ore from Greyvein).

Changes I made in the game-facing play: none. I only played the game.

Next session I'd: head back to Greyvein with the potion belt full, aim for Ore for Waymarkers, and try the Auto abilities setting.

Three best:
1. The death screen: "You fell, on floor 3 of 5, lost items and gold, kept 240 experience." Clean and clear.
2. "You only carry 3 into a dungeon" message at the Market. It explained the potion confusion at once.
3. The Workshop lists each building with its cost and what you have, and the Practice dummy/Potion belt descriptions were clear.

Three worst:
1. Greyvein floor 3-4 is a wall for this build: only 3 potions come in, Mend heals about 8 against ghouls hitting 6 to 8 each, and I died twice.
2. In combat, multiple presses in one call sometimes only register one action (Mend, Iron Strike), so the fight log doesn't match what I sent. Hard to know what happened.
3. The "Next:" line alternates between two goals and still says "4 pieces" at the gear stand after I'd equipped the new gloves and ring. Also the Menu is only reachable by the on-screen button, not by a command.

Would I keep playing: yes. Briarwood is fun and quick, and the Priest/Warrior pairing is a good start, but Greyvein needs a plan.

```text
{"success":true,"message":"Report delivered to your caller."}
```
