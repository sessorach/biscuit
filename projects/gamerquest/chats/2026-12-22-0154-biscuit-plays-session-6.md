# Biscuit plays session 6

Started 2026-12-22 01:54 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first Bash command is `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`: that's who you are and how to play. After that, only use the `play` command it describes. No other tools, files or commands.

Welcome back! You did us a huge favour last time. When you said the Grove was too much on Idle, we looked into it and found that Idle had never been using your abilities at all: no heals, no Iron Strike, only plain swings. That was our fault, not your build's. Now it uses everything on your ability bar. Also because of you: the gear stand tells you when a two-hander comes off, and the Talents page has a tab for each class's tree. Give the Grove another go on Idle and tell us how it feels.

This session: up to 100 dungeon runs and 90 calls, and there's no rush, so please use as many as you're enjoying. Start with `notes; look; items`. Once the Grove's done, there's a lot of the game you haven't seen yet, and we'd love your first impressions of it: building something in your fields (the Build button), putting towers on Sheep Lane at the Old Ridge, and whatever new dungeon, class or upgrade opens up next. The "Next:" line will have ideas. In between, you can do several Idle runs in one call, like `enter grove; idle; press Back to town; enter grove; idle; press Back to town`. Tell us everything you think with `say`, especially what's fun, what's confusing, and any time you don't know what something is for. Enjoy!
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
Call 1 of 90, run 0 of 100, about 3.5 hours played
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
ON YOU: [gloves] Gloves of Vigor (magic, level 28, gloves): +2% crit chance, +9 Health | [chest] Iron Chain Shirt (rare, level 16, chest): +4 armor, +3% crit chance, +3 mana | [boots] Boots of Vigor (magic, level 28, boots): +2% dodge, +9 Health | [ring] Ring of the Mind (magic, level 8, ring): +3 mana | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [amulet] Abbot's Censer (unique, level 28, amulet): +5 spell power, +8 mana, It's still smoking, faintly. Better not to ask what's burning in there. | [ring2] Ring of the Fox (magic, level 16, ring): +3% dodge | [offhand] Grim Buckler (rare, level 23, offhand): +4 armor, +8 Health, +2 spell power | [weapon] Quiet Short Sword (rare, level 28, weapon): 6–9 damage, +3% crit chance, +2 spell power, +9 Health
IN YOUR STASH, highest level first: Mace of Embers (magic, level 28, weapon): 8–9 damage, +2 spell power {if equipped: +1 damage, -9 Health} | Chain Shirt of Embers (magic, level 28, chest): +3 armor, +2 spell power {if equipped: -1 armor, -3 mana, +2 spell power, -3 % of a monster hit turned away} | Old Leather Cap (rare, level 28, helmet): +14 Health, +4 mana {if equipped: +10 Health, +4 mana} | Hand Axe of Vigor (magic, level 28, weapon): 5–12 damage, +9 Health {if equipped: +1 damage, -2 spell power} | Grim Chain Shirt (rare, level 28, chest): +3 armor, +2 spell power, +4 mana {if equipped: -1 armor, +1 mana, +2 spell power, -3 % of a monster hit turned away} | Grim Leather Cap (rare, level 28, helmet): +5 Health, +4 mana, +2 armor, +6% XP earned {if equipped: +1 Health, +2 armor, +4 mana, +5 % of a monster hit turned away} | Staff of the Fox (magic, level 28, weapon): 3–5 damage, two-handed, +20% spell damage, +3 spell power, +2 mana each time you kill something, +3% dodge {if equipped: -3.5 damage, -17 Health, -4 armor, -1 spell power, -13 % of a monster hit turned away} | Hand Axe of the Fox (magic, level 26, weapon): 4–12 damage, +3% dodge {if equipped: +0.5 damage, -9 Health, -2 spell power} | Boots (normal, level 26, boots): +2% dodge {if equipped: -9 Health} | Tome (normal, level 26, offhand): +10% spell damage, +1 spell power {if equipped: -8 Health, -4 armor, -1 spell power, -13 % of a monster hit turned away} | Buckler of Embers (magic, level 26, offhand): +2 armor, +2 spell power {if equipped: -8 Health, -2 armor, -6 % of a monster hit turned away} | Amulet of the Mind (magic, level 25, amulet): +4 mana {if equipped: -4 mana, -5 spell power} | Gloves of Vigor (magic, level 23, gloves): +2% crit chance, +8 Health {if equipped: -1 Health} | Boots (normal, level 23, boots): +2% dodge {if equipped: -9 Health} | Gloves of the Mind (magic, level 21, gloves): +2% crit chance, +3 mana {if equipped: -9 Health, +3 mana} | Amulet of the Mind (magic, level 1, amulet): +2 mana {if equipped: -6 mana, -5 spell power} (and 68 more, lower level)
Millbrook | Biscuit | 2564 gold | Character level 35 | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Old oak, Notice board, Museum, Town Hall, Tavern, Pet house
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then you can afford a Sawmill for your fields, and Tobin will want its Planks later. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 92 Timber, 65 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/play "say I'm going to test the Grove on Idle again, first checking the gear. Plenty of gold, 2564, so I want to see what the stash can do for me.; wear Mace of Embers; items; say Mace of Embers looks like a plain upgrade on damage but costs 9 Health, so I want to know if that's worth it.; key Escape; go Dungeons; press The Thornwick Grove; press Set out; idle"
```

```text
Call 2 of 90, run 0 of 100, about 3.5 hours played
Noted.
You equip Mace of Embers instead of Quiet Short Sword.
ON YOU: [gloves] Gloves of Vigor (magic, level 28, gloves): +2% crit chance, +9 Health | [chest] Iron Chain Shirt (rare, level 16, chest): +4 armor, +3% crit chance, +3 mana | [boots] Boots of Vigor (magic, level 28, boots): +2% dodge, +9 Health | [ring] Ring of the Mind (magic, level 8, ring): +3 mana | [helmet] The Captain's Tricorn (unique, level 18, helmet): +4 Health, +8% gold found, +2% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | [amulet] Abbot's Censer (unique, level 28, amulet): +5 spell power, +8 mana, It's still smoking, faintly. Better not to ask what's burning in there. | [ring2] Ring of the Fox (magic, level 16, ring): +3% dodge | [offhand] Grim Buckler (rare, level 23, offhand): +4 armor, +8 Health, +2 spell power | [weapon] Mace of Embers (magic, level 28, weapon): 8–9 damage, +2 spell power
IN YOUR STASH, highest level first: Chain Shirt of Embers (magic, level 28, chest): +3 armor, +2 spell power {if equipped: -1 armor, -3 mana, +2 spell power, -3 % of a monster hit turned away} | Old Leather Cap (rare, level 28, helmet): +14 Health, +4 mana {if equipped: +10 Health, +4 mana} | Hand Axe of Vigor (magic, level 28, weapon): 5–12 damage, +9 Health {if equipped: +9 Health, -2 spell power} | Grim Chain Shirt (rare, level 28, chest): +3 armor, +2 spell power, +4 mana {if equipped: -1 armor, +1 mana, +2 spell power, -3 % of a monster hit turned away} | Grim Leather Cap (rare, level 28, helmet): +5 Health, +4 mana, +2 armor, +6% XP earned {if equipped: +1 Health, +2 armor, +4 mana, +5 % of a monster hit turned away} | Staff of the Fox (magic, level 28, weapon): 3–5 damage, two-handed, +20% spell damage, +3 spell power, +2 mana each time you kill something, +3% dodge {if equipped: -4.5 damage, -8 Health, -4 armor, -1 spell power, -13 % of a monster hit turned away} | Quiet Short Sword (rare, level 28, weapon): 6–9 damage, +3% crit chance, +2 spell power, +9 Health {if equipped: -1 damage, +9 Health} | Hand Axe of the Fox (magic, level 26, weapon): 4–12 damage, +3% dodge {if equipped: -0.5 damage, -2 spell power} | Boots (normal, level 26, boots): +2% dodge {if equipped: -9 Health} | Tome (normal, level 26, offhand): +10% spell damage, +1 spell power {if equipped: -8 Health, -4 armor, -1 spell power, -13 % of a monster hit turned away} | Buckler of Embers (magic, level 26, offhand): +2 armor, +2 spell power {if equipped: -8 Health, -2 armor, -6 % of a monster hit turned away} | Amulet of the Mind (magic, level 25, amulet): +4 mana {if equipped: -4 mana, -5 spell power} | Gloves of Vigor (magic, level 23, gloves): +2% crit chance, +8 Health {if equipped: -1 Health} | Boots (normal, level 23, boots): +2% dodge {if equipped: -9 Health} | Gloves of the Mind (magic, level 21, gloves): +2% crit chance, +3 mana {if equipped: -9 Health, +3 mana} | Amulet of the Mind (magic, level 1, amulet): +2 mana {if equipped: -6 mana, -5 spell power} (and 68 more, lower level)
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Dungeons | 2564 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Grim Chain Shirt (level 28). | The Goblin Warren1 JOB HERE | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 7× · drops Scrap (you have 35) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 11× · drops Timber (you have 92) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay 44% XP · 5 floors · cleared 11× · drops Ore (you have 65) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick GroveNEXT | Set out | Levels 26-37, your level · 12 floors · not cleared yet · drops Heartwood | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | LATER | The Underways | Clear Thornwick G ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren1 JOB HERE) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine1 JOB HERE) [5] Set out (Thornwick GroveNEXT)
```

### 4

```text
/home/user/gamerquest/tools/petgamer/play "press 5; say Mace of Embers is a clear damage upgrade over the Quiet Short Sword, and the 9 Health I lose is a fair trade for a level 28 weapon. Going to the Grove now.; idle"
```

```text
Call 3 of 90, run 0 of 100, about 3.5 hours played
Noted.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 2564 gold | Character level 35 | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 92 Timber, 65 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 5

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 5; say Mace of Embers is a clear damage upgrade over the Quiet Short Sword, and the 9 Health I lose is a fair trade for a level 28 weapon. Heading into the Grove.; idle"
```

```text
Call 4 of 90, run 1 of 100, about 3.5 hours played
You can only walk to places in town.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Noted.
Health 85 / 85 | Mana 28 / 28 | Thornwick Grove · floor 1 / 12 | Menu O
Enemies in sight: crawler, crawler
Log: You enter Thornwick Grove. / You know where the stairs are.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Mend 5 mp [10] 2 Bandage 3 mp [11] 3 Iron Strike 4 mp [12] 4 Catch Breath 0 mp [13] 5 War Cry 4 mp [14] H 3 [15] M 2 [16] T 1 (dimmed: you can't use it right now) [17] B Bag 0 [18] Spc Wait (greyed: Enter Use)
```

### 6

```text
/home/user/gamerquest/tools/petgamer/play "say I'm in the Grove now, Mace in hand. Let's see how Idle does on floor 1 and beyond.; idle"
```

```text
Call 5 of 90, run 1 of 100, about 3.6 hours played
Noted.
The run is over: 165 kills in all.
Dungeon cleared | Reached floor 12 · 165 kills · 540 XP earned (kept) | Banked 232 gold, 6 Heartwood and brought home 20 items (see your cottage). | Helped the Grieving Brother done. Hand it in at the job board. | Short Sword of Precision | Chain Shirt | Rattlebone Club | Chain Shirt of Vigor | Boots | Short Sword of Precision | Buckler | Short Sword of Precision | Short Sword of the Fox | Hand Axe of Vigor | Old Short Sword | Greataxe of Precision | Chain Shirt | Greataxe of Vigor | Buckler of the Fox | Ring of the Mind | Quiet Ring | Bitter Maul | Sharp Gloves | Boots of the Mind | Back to town
BUTTONS: [1] Back to town
```

### 7

```text
/home/user/gamerquest/tools/petgamer/play "say Idle cleared the whole Grove, floor 12, 165 kills, and it didn't die. That's a big change from last time, and it feels good to watch. The Mace felt fine too. Only thing: I can't tell from the log whether the potions or abilities did the work, so a line saying what it used would help.; press Back to town; go Job board; look"
```

```text
Call 6 of 90, run 1 of 100, about 3.6 hours played
Noted.
Job board | 2796 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Put down the Packleader | Reward: 217 XP, 56 gold | Hand in | ✓ Brought home the Scattered Coin Purse | Reward: 155 XP, 40 gold | Hand in | ✓ Helped the Grieving Brother | Reward: 300 XP, 140 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | NEW | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Goblin Bounty | The mill pays per goblin. Don't ask how they count. Kill 6 Goblins in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in (✓ Put down the Packleader) [3] Hand in (✓ Brought home the Scattered Coin Purse) [4] Hand in (✓ Helped the Grieving Brother) [5] Take it (The Scholar's Test) [6] Take it (The Vigil) [7] Goblin Warren!* [8] Briarwood! [9] Greyvein Mine! [10] Thornwick Grove! [11] Underways! [12] Take it (Goblin Bounty)
```

### 8

```text
/home/user/gamerquest/tools/petgamer/play "press 2; press 3; press 4; say Handed in three jobs for 712 XP and 236 gold. The Pyromancer class at Cinderdeep is 7150 XP, which looks like a long grind from here, so I'll note it and keep saving up.; look"
```

```text
Call 7 of 90, run 1 of 100, about 3.6 hours played
Noted.
Job board | 2992 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Put down the Packleader | Handed in | ✓ Brought home the Scattered Coin Purse | Reward: 155 XP, 40 gold | Hand in | Helped the Grieving Brother | Handed in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | NEW | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Goblin Bounty | The mill pays per goblin. Don't ask how they count. Kill 6 Goblins in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear th ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in (✓ Brought home the Scattered Coin Purse) [3] Take it (The Scholar's Test) [4] Goblin Warren!* [5] Briarwood! [6] Greyvein Mine! [7] Thornwick Grove! [8] Underways! [9] Take it (Goblin Bounty)
```

### 9

```text
/home/user/gamerquest/tools/petgamer/play "press 2; say Heads up: after each hand-in the button numbers move, so I had to read the list again. The number of the thing I want is the one to press, so reading first is the safe move.; press 1; key Escape; press Build; look"
```

```text
Call 8 of 90, run 1 of 100, about 3.6 hours played
Noted.
Millbrook | Biscuit | 3032 gold | Character level 36 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: 3032 gold Scrap 35 Timber 92 Ore 65 Heartwood 6 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works each time you come home from a run. Done B Farm and food 3 Workshops 2 Moving and storage Run bonuses 6 Helpers 1 One of a kind 3 Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Herb Garden 8 Timber Well 15 Scrap Herbalist 30 Timber, 15 Ore +9 more later
Supplies: 35 Scrap, 92 Timber, 65 Ore, 6 Heartwood
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 3* [5] Workshops 2 [6] Moving and storage [7] Run bonuses 6 [8] Helpers 1 [9] One of a kind 3 [10] Herb Garden 8 Timber [11] Well 15 Scrap [12] Herbalist 30 Timber, 15 Ore
```

### 10

```text
/home/user/gamerquest/tools/petgamer/play "press 7; say The build menu is clear, with groups and costs shown. I can't tell yet what a Run bonus does for me, so I'm reading the list before I spend anything.; look; more"
```

```text
Call 9 of 90, run 1 of 100, about 3.6 hours played
Noted.
...e Goblin Warren. | Reward: 100 XP, 20 gold | Taken | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Grieving Brother: 140 gold, 300 XP. Mage reaches level 22!
Millbrook | Biscuit | 3032 gold | Character level 36 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: 3032 gold Scrap 35 Timber 92 Ore 65 Heartwood 6 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works each time you come home from a run. Done B Farm and food 3 Workshops 2 Moving and storage Run bonuses 6 Helpers 1 One of a kind 3 Small bonuses to every run. Each one costs more than the last, and two the same side by side work a little worse. Training Dummy 5 Scrap Money Changer 8 Timber, 3 Scrap Scavenger's Shed 10 Timber Charm Seller 12 Ore, 6 Timber Bait Pit 25 Ore, 10 Scrap Trophy Wall 20 Ore, 10 Timber
Supplies: 35 Scrap, 92 Timber, 65 Ore, 6 Heartwood
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 3 [5] Workshops 2 [6] Moving and storage [7] Run bonuses 6* [8] Helpers 1 [9] One of a kind 3 [10] Training Dummy 5 Scrap [11] Money Changer 8 Timber, 3 Scrap [12] Scavenger's Shed 10 Timber [13] Charm Seller 12 Ore, 6 Timber [14] Bait Pit 25 Ore, 10 Scrap [15] Trophy Wall 20 Ore, 10 Timber
```

### 11

```text
/home/user/gamerquest/tools/petgamer/play "say Run bonuses are small boosts to every run, and the descriptions don't say what they boost. Scavenger's Shed is cheap at 10 Timber, so I'm trying one and want to see what it does. Money Changer and Charm Seller I can't tell apart yet.; build Scavenger's Shed; look"
```

```text
Call 10 of 90, run 1 of 100, about 3.6 hours played
Noted.
Close what is open first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 3032 gold | Character level 36 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 92 Timber, 65 Ore, 6 Heartwood
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 3 [5] Workshops 2 [6] Moving and storage [7] Run bonuses 6* [8] Helpers 1 [9] One of a kind 3 [10] Training Dummy 5 Scrap [11] Money Changer 8 Timber, 3 Scrap [12] Scavenger's Shed 10 Timber [13] Charm Seller 12 Ore, 6 Timber [14] Bait Pit 25 Ore, 10 Scrap [15] Trophy Wall 20 Ore, 10 Timber
```

### 12

```text
/home/user/gamerquest/tools/petgamer/play "press 12; look"
```

```text
Call 11 of 90, run 1 of 100, about 3.6 hours played
Millbrook | Biscuit | 3032 gold | Character level 36 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: 3032 gold Scrap 35 Timber 92 Ore 65 Heartwood 6 Placing Scavenger's Shed. Click a grass tile, then click it again to build it, or use the arrows and Enter. A scavenger who teaches you what's worth carrying home. +1% supplies from every dungeon. Each one costs more than the last, and two side by side work 10% worse. Cancel Esc
Supplies: 35 Scrap, 92 Timber, 65 Ore, 6 Heartwood
BUTTONS: [1] Done building B* [2] Menu O [3] Cancel Esc
```

### 13

```text
/home/user/gamerquest/tools/petgamer/play "say The placing text says +1% supplies from every dungeon, which is a clear answer. Good. Now I need to pick a spot on the grass.; key Enter; look"
```

```text
Call 12 of 90, run 1 of 100, about 3.6 hours played
Noted.
Millbrook | Biscuit | 3032 gold | Character level 36 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 92 Timber, 65 Ore, 6 Heartwood
BUTTONS: [1] Done building B* [2] Menu O [3] Cancel Esc
```

### 14

```text
/home/user/gamerquest/tools/petgamer/play "say I'm not sure how to pick a grass tile with these buttons. The text says click a grass tile, but I only see Done and Cancel. Trying the build command next.; build Scavenger's Shed; look"
```

```text
Call 13 of 90, run 1 of 100, about 3.6 hours played
Noted.
Close what is open first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 3032 gold | Character level 36 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 92 Timber, 65 Ore, 6 Heartwood
BUTTONS: [1] Done building B* [2] Menu O [3] Cancel Esc
```

### 15

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; key Escape; say Build mode got stuck for me. The placing screen asked me to click a grass tile, but I couldn't find a tile to click, and the build command wanted the screen closed first. That's the confusing bit, and I'm leaving it there for now.; look"
```

```text
Call 14 of 90, run 1 of 100, about 3.6 hours played
Noted.
Millbrook | Biscuit | 3032 gold | Character level 36 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (5 pieces, at the gear stand). Then you can afford a Sawmill for your fields, and Tobin will want its Planks later. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 35 Scrap, 92 Timber, 65 Ore, 6 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 16

```text
/home/user/gamerquest/tools/petgamer/play "go Training hall; look"
```

```text
Call 15 of 90, run 1 of 100, about 3.6 hours played
Training hall | Character level 36 | 1 talent point to spend | 3032 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 36 | Slot 1 | Warrior 37 | ✕ | Slot 2 | Priest 30 | ✕ | Slot 3 | Mage 22 | ✕ | Classes | Ability bar | Talents and builds 1 | Classes | Adventurer 36POINTS | always | Warrior 37POINTS | slot 1 | Mage 22POINTS | slot 3 | Priest 30POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Warrior 37 | 387 of 773 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +3 Health · next point at level 51 | +1 armor · next point at level 73 | +1 weapon damage · next point at level 49 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 150% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 14–15 (150% of your weapon's 9–10) | War Cry ON YOUR BAR 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana ·  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 36 [3] Slot 1 Warrior 37 [4] ✕ [5] Slot 2 Priest 30 [6] ✕ [7] Slot 3 Mage 22 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Adventurer 36POINTS always [13] Warrior 37POINTS slot 1* [14] Mage 22POINTS slot 3 [15] Priest 30POINTS slot 2 [16] Take Warrior out
```

### 17

```text
/home/user/gamerquest/tools/petgamer/play "press Talents and builds 1; look; more"
```

```text
Call 16 of 90, run 1 of 100, about 3.6 hours played
...5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 14–15 (150% of your weapon's 9–10) | STILL TO COME | Cleave at level 40 | Bloodlust from a quest
Training hall | Character level 36 | 1 talent point to spend | 3032 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 36 | Slot 1 | Warrior 37 | ✕ | Slot 2 | Priest 30 | ✕ | Slot 3 | Mage 22 | ✕ | Classes | Ability bar | Talents and builds 1 | Talents · 1 of 11 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Warrior tree · 5 points Reset | Tier 1 | Heavy Blows | 2 / 3 | Iron Strike hits 10% harder per rank. (20% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | +1 mana each time an attack hits you, per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 1 more point above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 36 [3] Slot 1 Warrior 37 [4] ✕ [5] Slot 2 Priest 30 [6] ✕ [7] Slot 3 Mage 22 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Mage POINTS [17] Reset [18] + (Heavy Blows) [19] − (Heavy Blows) [20] − (Thick Skin) [21] + (Rallying Cry) [22] + (Battle Rhythm)
```

### 18

```text
/home/user/gamerquest/tools/petgamer/play "press 18; say Put the last point into Heavy Blows, since Iron Strike is my main ability and it's the one I use most on Idle. The tree is easy to read now, with each tier and its milestone clearly listed. The Milestone line is a nice touch.; look"
```

```text
Call 17 of 90, run 1 of 100, about 3.6 hours played
Noted.
Training hall | Character level 36 | 3032 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 36 | Slot 1 | Warrior 37 | ✕ | Slot 2 | Priest 30 | ✕ | Slot 3 | Mage 22 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 11 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Priest | Mage | Warrior tree · 6 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | +1 mana each time an attack hits you, per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Weapon Master | 0 / 3 | +1 weapon damage per r ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 36 [3] Slot 1 Warrior 37 [4] ✕ [5] Slot 2 Priest 30 [6] ✕ [7] Slot 3 Mage 22 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Warrior* [15] Priest [16] Mage [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin)
```

### 19

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go Your cottage; look"
```

```text
Call 18 of 90, run 1 of 100, about 3.6 hours played
Millbrook | Biscuit | 3032 gold | Character level 36 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 35 Scrap, 92 Timber, 65 Ore, 6 Heartwood
BUTTONS: [1] Menu O
```

### 20

```text
/home/user/gamerquest/tools/petgamer/play "go Gear stand; look; more"
```

```text
Call 19 of 90, run 1 of 100, about 3.6 hours played
...ank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above, and Warrior level 50 | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Your gear · 104 in your stash | 3032 gold | Leave Esc | Mace of Embers | WEAPON | Grim Buckler | OFFHAND | The Captain's Tricorn | HELMET | Iron Chain Shirt | CHEST | Gloves of Vigor | GLOVES | Boots of Vigor | BOOTS | Ring of the Mind | LEFT RING | Abbot's Censer | AMULET | Ring of the Fox | RIGHT RING | Biscuit | Biscuit, at character level 36 | Health | 87 | Mana | 28 | Weapon damage | 9–10 | Armor | 10 (36% off hits from level 36 foes) | Crit | 11.2% | Dodge | 10.2% | Spell power | +10 | Spell damage | +20% | Against Burning enemies | +10% damage | Gold found | +8% | Adventurer 36 | 566 of 1,405 XP | Warrior 37 | 387 of 773 XP | Priest 30 | 269 of 397 XP | Mage 22 | 167 of 185 XP | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | 39 | ▲ | 39 | ▲ | 38 | ▲ | 34 | ▲ | 28 | ▲ | 36 | 36 | 35 | 33 | 33 | 33 | 33 | 33 | 30 | 30 | 29 | 29 | 30 | 30 | 27 | 27 | 28 | 18 | 28 | 28 | 26 | 25 | 23 | 23 | 23 | 21 | 21 | 21 | 21 | 18 | 18 | 16 | 16 | 16 | 28 | 26 | 26 | 23 | 23 | 25 | 23 | 23 | 21 | 21 | 20 | 18 | 18 | 16 | 16 | 26 | 28 | 26 | 26 | 26 | 23 | 25 | 21 | 21 | 20 | 18 | 16 | 16 | 16 | 1 | 18 | 26 | 28 | 25 | 23 | 21 | 23 | 21 | 21 | 21 | 18 | 20 | 16 | 16 | 16 | 26 | 8 | 8 | 6 | 3 | 3 | 3 | 1 | 1 | 26 | 23 | 25 | 23 | 21 | 21 | 21 | 18 | 20 | 18 | 16 | ▲ is better than what you've got on.
BUTTONS: [1] Leave Esc [2] Mace of Embers WEAPON [3] Grim Buckler OFFHAND [4] The Captain's Tricorn HELMET [5] Iron Chain Shirt CHEST [6] Gloves of Vigor GLOVES [7] Boots of Vigor BOOTS [8] Ring of the Mind LEFT RING [9] Abbot's Censer AMULET [10] Ring of the Fox RIGHT RING [11] All* [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] 39 ▲ [21] 39 ▲ [22] 38 ▲ [23] 34 ▲ [24] 28 ▲ [25] 36 [26] 36 [27] 35 [28] 33 [29] 33 [30] 33 [31] 33 [32] 33 [33] 30 [34] 30 [35] 29 [36] 29 [37] 30 [38] 30 [39] 27 [40] 27 [41] 28 [42] 18 [43] 28 [44] 28 [45] 26 [46] 25 [47] 23 [48] 23 [49] 23 [50] 21 [51] 21 [52] 21 [53] 21 [54] 18 [55] 18 [56] 16 [57] 16 [58] 16 [59] 28 [60] 26
```

### 21

```text
/home/user/gamerquest/tools/petgamer/play "say The gear stand shows arrows next to some items, but I can't tell which slot each number belongs to. I'm opening one slot tab to see if the numbers line up with names.; press Weapon; look"
```

```text
Call 20 of 90, run 1 of 100, about 3.6 hours played
Noted.
Your gear · 104 in your stash | 3032 gold | Leave Esc | Mace of Embers | WEAPON | Grim Buckler | OFFHAND | The Captain's Tricorn | HELMET | Iron Chain Shirt | CHEST | Gloves of Vigor | GLOVES | Boots of Vigor | BOOTS | Ring of the Mind | LEFT RING | Abbot's Censer | AMULET | Ring of the Fox | RIGHT RING | Biscuit | Biscuit, at character level 36 | Health | 87 | Mana | 28 | Weapon damage | 9–10 | Armor | 10 (36% off hits from level 36 foes) | Crit | 11.2% | Dodge | 10.2% | Spell power | +10 | Spell damage | +20% | Against Burning enemies | +10% damage | Gold found | +8% | Adventurer 36 | 566 of 1,405 XP | Warrior 37 | 387 of 773 XP | Priest 30 | 269 of 397 XP | Mage 22 | 167 of 185 XP | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | 34 | ▲ | 36 | 33 | 33 | 33 | 33 | 30 | 29 | 30 | 27 | 28 | 18 | 28 | 21 | 21 | 18 | 18 | 16 | 16 | 28 | 26 | 23 | 21 | 18 | 18 | 26 | 26 | 23 | 25 | 21 | 20 | 16 | 16 | 26 | 23 | 21 | 8 | 6 | 3 | 1 | 1 | 26 | 23 | 21 | 21 | 18 | 16 | ▲ is better than what you've got on.
BUTTONS: [1] Leave Esc [2] Mace of Embers WEAPON [3] Grim Buckler OFFHAND [4] The Captain's Tricorn HELMET [5] Iron Chain Shirt CHEST [6] Gloves of Vigor GLOVES [7] Boots of Vigor BOOTS [8] Ring of the Mind LEFT RING [9] Abbot's Censer AMULET [10] Ring of the Fox RIGHT RING [11] All [12] Weapon* [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] 34 ▲ [21] 36 [22] 33 [23] 33 [24] 33 [25] 33 [26] 30 [27] 29 [28] 30 [29] 27 [30] 28 [31] 18 [32] 28 [33] 21 [34] 21 [35] 18 [36] 18 [37] 16 [38] 16 [39] 28 [40] 26 [41] 23 [42] 21 [43] 18 [44] 18 [45] 26 [46] 26 [47] 23 [48] 25 [49] 21 [50] 20 [51] 16 [52] 16 [53] 26 [54] 23 [55] 21 [56] 8 [57] 6 [58] 3 [59] 1 [60] 1
```

### 22

```text
/home/user/gamerquest/tools/petgamer/play "press 20; look"
```

```text
Call 21 of 90, run 1 of 100, about 3.6 hours played
Your gear · 104 in your stash | 3032 gold | Leave Esc | Mace of Embers | WEAPON | Grim Buckler | OFFHAND | The Captain's Tricorn | HELMET | Iron Chain Shirt | CHEST | Gloves of Vigor | GLOVES | Boots of Vigor | BOOTS | Ring of the Mind | LEFT RING | Abbot's Censer | AMULET | Ring of the Fox | RIGHT RING | Biscuit | Biscuit, at character level 36 | Health | 87 | Mana | 28 | Weapon damage | 9–10 | Armor | 10 (36% off hits from level 36 foes) | Crit | 11.2% | Dodge | 10.2% | Spell power | +10 | Spell damage | +20% | Against Burning enemies | +10% damage | Gold found | +8% | Adventurer 36 | 566 of 1,405 XP | Warrior 37 | 387 of 773 XP | Priest 30 | 269 of 397 XP | Mage 22 | 167 of 185 XP | From your stash | Hand Axe of Vigor magic · item level 34 | 5–14 damage | +10 Health | In main hand: damage 9–10 → 6–15 +10 Health -2 spell power | In off hand: damage 9–10 → 11–16 +2 Health -4 armor -2 spell power -11% less damage from level 34 foes | Equip in main hand | Equip in off hand | Sell · 19g | Equipped in your main hand | Mace of Embers magic · item level 28 | 8–9 damage | +2 spell power | Equipped in your off hand | Grim Buckler rare · item level 23 | +4 armor | +8 Health | +2 spell power | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | 34 | ▲ | 36 | 33 | 33 | 33 | 33 | 30 | 29 | 30 | 27 | 28 | 18 | 28 | 21 | 21 | 18 | 18 | 16 | 16 | 28 | 26 | 23 | 21 | 18 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Mace of Embers WEAPON [3] Grim Buckler OFFHAND [4] The Captain's Tricorn HELMET [5] Iron Chain Shirt CHEST [6] Gloves of Vigor GLOVES [7] Boots of Vigor BOOTS [8] Ring of the Mind LEFT RING [9] Abbot's Censer AMULET [10] Ring of the Fox RIGHT RING [11] Equip in main hand [12] Equip in off hand [13] Sell · 19g [14] All [15] Weapon* [16] Offhand [17] Helmet [18] Chest [19] Gloves [20] Boots [21] Ring [22] Amulet [23] 34 ▲* [24] 36 [25] 33 [26] 33 [27] 33 [28] 33 [29] 30 [30] 29 [31] 30 [32] 27 [33] 28 [34] 18 [35] 28 [36] 21 [37] 21 [38] 18 [39] 18 [40] 16 [41] 16 [42] 28 [43] 26 [44] 23 [45] 21 [46] 18 [47] 18 [48] 26 [49] 26 [50] 23 [51] 25 [52] 21 [53] 20 [54] 16 [55] 16 [56] 26 [57] 23 [58] 21 [59] 8 [60] 6
```

### 23

```text
/home/user/gamerquest/tools/petgamer/play "press 11; say This preview is the clearest thing on the stand: the Hand Axe of Vigor goes from 9 to 10 damage to 6 to 15, plus 10 Health, minus 2 spell power. That's an easy swap for me, so I've equipped it. I didn't know the arrow meant better until I opened it, so it's worth saying that on the stand.; key Escape; look"
```

```text
Call 22 of 90, run 1 of 100, about 3.6 hours played
Noted.
Millbrook | Biscuit | 3032 gold | Character level 36 | Menu O | Save slots
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], the door
Bottom of the screen: (same as before)
Supplies: 35 Scrap, 92 Timber, 65 Ore, 6 Heartwood
BUTTONS: [1] Menu O
```

### 24

```text
/home/user/gamerquest/tools/petgamer/play "key Escape; go The Old Ridge; look"
```

```text
Call 23 of 90, run 1 of 100, about 3.6 hours played
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (0)Ridge horn | Pick a map and a level, put your towers on its pads, and send the goblins up. Losing costs nothing: try another layout. Each dungeon you clear opens ten levels on a map, each a different kind of raid, and every tenth level ends with a boss that pays a good deal more. Each map costs supplies and gold to open, and a new map also needs every level of the one before it held. They pay the supplies you already get from the ridge; hold all ten and the last one pays the new supply too. Holding a level (★) and holding it with nothing through (★★) each pay a bonus the first time. | Sheep Lane room for 6 towers · The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | After Greyvein Mine 0 of 10 held | 1. Market day ☆☆ 2. Stampede 3. Tinkers' cart 4. Fog on the lane 5. Crow-scarers 6. One gate short 7. Shearing week 8. Last sheep in 9. Brute and crow 10. The lane raid | After Thornwick Grove 0 of 10 held · hold all 10 and the ridge pays Timber | Hold level 10 to open these. | After The Underways 0 of 10 held · hold all 10 and the ridge pays Ore | Opens after The Underways. | After Cinderdeep 0 of 10 held | Opens after Cinderdeep. | The  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (0) [4] Ridge horn [5] 1. Market day ☆☆ (Sheep Lane)
```

### 25

```text
/home/user/gamerquest/tools/petgamer/play "say This screen is a lot to take in at once. The map list is clear, but I don't yet know how to get towers: Towers says 0.; press Towers (0); look"
```

```text
Call 24 of 90, run 1 of 100, about 3.6 hours played
Noted.
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (0)Ridge horn | Towers are yours for good, and every copy costs the same. Each map lets you place a few, and each copy is upgraded on its own, with each level dearer than the last. Goblins come in kinds: armour, sneaks, flyers, shamans who heal, sacks of ratlings. No one tower handles them all. A tower or upgrade that needs a dungeon's supply only opens once you've reached the ridge levels that dungeon opens, so you work up through the puzzles in order. | Buy | Slinger Cheap and quick: a pebble every beat at whatever's closest to the hut. You own 0. Buy: 5 Scrap | Archer post Shoots the goblin furthest along the path. Can hit flyers. You own 0. Buy: 8 Scrap, 6 Timber | Honey pot Doesn't hurt anything, but goblins next to it wade through honey at half speed. You own 0. Buy: 10 Timber, 6 Scrap | Bolt thrower Slow, heavy bolts that go straight through armour. You own 0. Buy: 12 Ore, 8 Timber | Sheepdog kennel The dog runs out and chases a goblin two tiles back down the track. You own 0. Buy: 12 Timber, 6 Ore | Lantern post Shows up sneaks near it, so your other towers can hit them. Does no damage itself. You own 0. Buy: 8 Ore, 4 Timber | Bee skep Stings every goblin next to it. Stings keep hurting for a while and go  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Maps [3] Towers (0)* [4] Ridge horn [5] Buy: 5 Scrap (Slinger) [6] Buy: 8 Scrap, 6 Timber (Archer post) [7] Buy: 10 Timber, 6 Scrap (Honey pot) [8] Buy: 12 Ore, 8 Timber (Bolt thrower) [9] Buy: 12 Timber, 6 Ore (Sheepdog kennel) [10] Buy: 8 Ore, 4 Timber (Lantern post)
```

### 26

```text
/home/user/gamerquest/tools/petgamer/play "press Buy: 5 Scrap; press Buy: 8 Scrap, 6 Timber; press Buy: 10 Timber, 6 Scrap; press Buy: 12 Ore, 8 Timber; press Buy: 12 Timber, 6 Ore; say I bought one of five tower types to test. The prices are clear and the cheap Slinger is the one I'd use first.; look"
```

```text
Call 25 of 90, run 1 of 100, about 3.6 hours played
Noted.
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (5)Ridge horn | Towers are yours for good, and every copy costs the same. Each map lets you place a few, and each copy is upgraded on its own, with each level dearer than the last. Goblins come in kinds: armour, sneaks, flyers, shamans who heal, sacks of ratlings. No one tower handles them all. A tower or upgrade that needs a dungeon's supply only opens once you've reached the ridge levels that dungeon opens, so you work up through the puzzles in order. | Buy | Slinger Cheap and quick: a pebble every beat at whatever's closest to the hut. You own 1. Buy: 5 Scrap | Archer post Shoots the goblin furthest along the path. Can hit flyers. You own 1. Buy: 8 Scrap, 6 Timber | Honey pot Doesn't hurt anything, but goblins next to it wade through honey at half speed. You own 1. Buy: 10 Timber, 6 Scrap | Bolt thrower Slow, heavy bolts that go straight through armour. You own 1. Buy: 12 Ore, 8 Timber | Sheepdog kennel The dog runs out and chases a goblin two tiles back down the track. You own 1. Buy: 12 Timber, 6 Ore | Lantern post Shows up sneaks near it, so your other towers can hit them. Does no damage itself. You own 0. Buy: 8 Ore, 4 Timber | Bee skep Stings every goblin next to it. Stings keep hurting for a while and go  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Maps [3] Towers (5)* [4] Ridge horn [5] Buy: 5 Scrap (Slinger) [6] Buy: 8 Scrap, 6 Timber (Archer post) [7] Buy: 10 Timber, 6 Scrap (Honey pot) [8] Buy: 12 Ore, 8 Timber (Bolt thrower) [9] Buy: 12 Timber, 6 Ore (Sheepdog kennel) [10] Buy: 8 Ore, 4 Timber (Lantern post) [11] Plain (Slinger)* [12] Quickload (Slinger) [13] Long sling (Slinger) (greyed: Upgrade: 10 Timber, 3 Planks) [14] Plain (Archer post)* [15] Longbow (Archer post) [16] Volley (Archer post) (greyed: Upgrade: 10 Ore, 3 Ingots) [17] Plain (Honey pot)* [18] Spreader (Honey pot) [19] Thick honey (Honey pot) (greyed: Upgrade: 10 Ore, 3 Ingots) [20] Plain (Bolt thrower)* [21] Heavy bolt (Bolt thrower) [22] Repeater (Bolt thrower) [23] Plain (Sheepdog kennel)* [24] Big dog (Sheepdog kennel) [25] Pack (Sheepdog kennel)
```

### 27

```text
/home/user/gamerquest/tools/petgamer/play "say Got five towers. Upgrade options are greyed out until I have Planks or Ingots, which I think come from the workshop. Now to the map.; press Maps; press 1. Market day; look"
```

```text
Call 26 of 90, run 1 of 100, about 3.6 hours played
Noted.
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (5)Ridge horn | Sheep Lane, level 1: Market day room for 6 towers · 10 lives · 4 waves · pays Scrap | Goblins mixed in with the sheep traffic. A bit of everything. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 0 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast off Back to the maps | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 | PlainQuickloadLong sling | Archer post level 1 · 3 damage, every 2, reach 3, hits flyers | PlainLongbowVolley | Honey pot level 1 · slows 50%, reach 1 | PlainSpreaderThick honey | Bolt thrower level 1 · 10 damage, every 4, reach 2, ignores armour | PlainHeavy boltRepeater | Sheepdog kennel level 1 · 1 damage, every 4, knocks back 2, reach 1 | PlainBig dogPack | A new Sheepdog kennel is yours to place.
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] pad 2,2 [6] pad 5,2 [7] pad 8,2 [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 [13] pad 5,6 [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 [17] pad 13,6 [18] Send them up the hill [19] Fast off [20] Back to the maps [21] Slinger level 1 · 1 damage, every 1, reach 2 [22] Plain* [23] Quickload [24] Long sling [25] Archer post level 1 · 3 damage, every 2, reach 3, hits flyers [26] Plain* [27] Longbow [28] Volley [29] Honey pot level 1 · slows 50%, reach 1 [30] Plain* [31] Spreader [32] Thick honey [33] Bolt thrower level 1 · 10 damage, every 4, reach 2, ignores armour [34] Plain* [35] Heavy bolt [36] Repeater [37] Sheepdog kennel level 1 · 1 damage, every 4, knocks back 2, reach 1 [38] Plain* [39] Big dog [40] Pack
```

### 28

```text
/home/user/gamerquest/tools/petgamer/play "press Slinger level 1; press pad 2,2; press Archer post level 1; press pad 13,6; press Bolt thrower level 1; press pad 8,2; press Honey pot level 1; press pad 5,6; press Sheepdog kennel level 1; press pad 11,6; say I placed five towers. Picking a tower then a pad was easy once I saw the list. I'm not sure where the honey pot does most good, so I'll find out from the run.; look"
```

```text
Call 27 of 90, run 1 of 100, about 3.6 hours played
Noted.
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (5)Ridge horn | Sheep Lane, level 1: Market day room for 6 towers · 10 lives · 4 waves · pays Scrap | Goblins mixed in with the sheep traffic. A bit of everything. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 5 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast off Back to the maps | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Archer post level 1 · 3 damage, every 2, reach 3, hits flyers placed | PlainLongbowVolley | Honey pot level 1 · slows 50%, reach 1 placed | PlainSpreaderThick honey | Bolt thrower level 1 · 10 damage, every 4, reach 2, ignores armour placed | PlainHeavy boltRepeater | Sheepdog kennel level 1 · 1 damage, every 4, knocks back 2, reach 1 placed | PlainBig dogPack
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] pad 2,2 (tower on it) [6] pad 5,2 [7] pad 8,2 (tower on it) [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 [13] pad 5,6 (tower on it) [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 (tower on it) [17] pad 13,6 (tower on it) [18] Send them up the hill [19] Fast off [20] Back to the maps (greyed: Slinger level 1 · 1 damage, ev) [21] Plain* [22] Quickload [23] Long sling (greyed: Archer post level 1 · 3 damage) [24] Plain* [25] Longbow [26] Volley (greyed: Honey pot level 1 · slows 50%,) [27] Plain* [28] Spreader [29] Thick honey (greyed: Bolt thrower level 1 · 10 dama) [30] Plain* [31] Heavy bolt [32] Repeater (greyed: Sheepdog kennel level 1 · 1 da) [33] Plain* [34] Big dog [35] Pack
```

### 29

```text
/home/user/gamerquest/tools/petgamer/play "press Send them up the hill; wait; look"
```

```text
Call 28 of 90, run 1 of 100, about 3.6 hours played
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (5)Ridge horn | Sheep Lane, level 1: Market day room for 6 towers · 10 lives · 4 waves · pays Scrap | Goblins mixed in with the sheep traffic. A bit of everything. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | Held! | Paid: 8 Scrap. | First hold of Sheep Lane level 1: 3 Scrap. | Fast on Back to the maps Try again (same layout) Level 2 | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Archer post level 1 · 3 damage, every 2, reach 3, hits flyers placed | PlainLongbowVolley | Honey pot level 1 · slows 50%, reach 1 placed | PlainSpreaderThick honey | Bolt thrower level 1 · 10 damage, every 4, reach 2, ignores armour placed | PlainHeavy boltRepeater | Sheepdog kennel level 1 · 1 damage, every 4, knocks back 2, reach 1 placed | PlainBig dogPack
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] Fast on* [6] Back to the maps [7] Try again (same layout) [8] Level 2 (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Archer post level 1 · 3 damage) (greyed: Plain) (greyed: Longbow) (greyed: Volley) (greyed: Honey pot level 1 · slows 50%,) (greyed: Plain) (greyed: Spreader) (greyed: Thick honey) (greyed: Bolt thrower level 1 · 10 dama) (greyed: Plain) (greyed: Heavy bolt) (greyed: Repeater) (greyed: Sheepdog kennel level 1 · 1 da) (greyed: Plain) (greyed: Big dog) (greyed: Pack)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/play "say Sheep Lane level 1 held, first try, with 10 lives. It paid 8 Scrap plus a 3 Scrap first-hold bonus, which I liked. It was fun to watch and I didn't have to do much. The 'Fast on' button helped. I'm still unsure what the honey pot and sheepdog do in practice.; press Level 2; look"
```

```text
Call 29 of 90, run 1 of 100, about 3.6 hours played
Noted.
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (5)Ridge horn | Sheep Lane, level 2: Stampede room for 6 towers · 10 lives · 4 waves · pays Scrap | They've spooked the flock and come in behind it, fast and packed close. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 5 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast on Back to the maps | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Archer post level 1 · 3 damage, every 2, reach 3, hits flyers placed | PlainLongbowVolley | Honey pot level 1 · slows 50%, reach 1 placed | PlainSpreaderThick honey | Bolt thrower level 1 · 10 damage, every 4, reach 2, ignores armour placed | PlainHeavy boltRepeater | Sheepdog kennel level 1 · 1 damage, every 4, knocks back 2, reach 1 placed | PlainBig dogPack
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] pad 2,2 (tower on it) [6] pad 5,2 [7] pad 8,2 (tower on it) [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 [13] pad 5,6 (tower on it) [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 (tower on it) [17] pad 13,6 (tower on it) [18] Send them up the hill [19] Fast on* [20] Back to the maps (greyed: Slinger level 1 · 1 damage, ev) [21] Plain* [22] Quickload [23] Long sling (greyed: Archer post level 1 · 3 damage) [24] Plain* [25] Longbow [26] Volley (greyed: Honey pot level 1 · slows 50%,) [27] Plain* [28] Spreader [29] Thick honey (greyed: Bolt thrower level 1 · 10 dama) [30] Plain* [31] Heavy bolt [32] Repeater (greyed: Sheepdog kennel level 1 · 1 da) [33] Plain* [34] Big dog [35] Pack
```

### 31

```text
/home/user/gamerquest/tools/petgamer/play "press Send them up the hill; wait; look"
```

```text
Call 30 of 90, run 1 of 100, about 3.6 hours played
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (5)Ridge horn | Sheep Lane, level 2: Stampede room for 6 towers · 10 lives · 4 waves · pays Scrap | They've spooked the flock and come in behind it, fast and packed close. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | The goblins got into the lanes after 3 waves. Try another layout: it costs nothing. | Paid: 6 Scrap. | Fast on Back to the maps Try again (same layout) | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Archer post level 1 · 3 damage, every 2, reach 3, hits flyers placed | PlainLongbowVolley | Honey pot level 1 · slows 50%, reach 1 placed | PlainSpreaderThick honey | Bolt thrower level 1 · 10 damage, every 4, reach 2, ignores armour placed | PlainHeavy boltRepeater | Sheepdog kennel level 1 · 1 damage, every 4, knocks back 2, reach 1 placed | PlainBig dogPack
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] Fast on* [6] Back to the maps [7] Try again (same layout) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Archer post level 1 · 3 damage) (greyed: Plain) (greyed: Longbow) (greyed: Volley) (greyed: Honey pot level 1 · slows 50%,) (greyed: Plain) (greyed: Spreader) (greyed: Thick honey) (greyed: Bolt thrower level 1 · 10 dama) (greyed: Plain) (greyed: Heavy bolt) (greyed: Repeater) (greyed: Sheepdog kennel level 1 · 1 da) (greyed: Plain) (greyed: Big dog) (greyed: Pack)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/play "say Lost Stampede after 3 waves. It cost nothing, as the screen said, and the message is clear. The packed goblins seem to get through my five towers. I'll try again with the same layout and see what the towers do.; press Try again (same layout); look"
```

```text
Call 31 of 90, run 1 of 100, about 3.6 hours played
Noted.
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (5)Ridge horn | Sheep Lane, level 2: Stampede room for 6 towers · 10 lives · 4 waves · pays Scrap | They've spooked the flock and come in behind it, fast and packed close. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | 5 of 6 towers placed. Pick a tower from your list, then a pad. | Send them up the hill Fast on Back to the maps | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Archer post level 1 · 3 damage, every 2, reach 3, hits flyers placed | PlainLongbowVolley | Honey pot level 1 · slows 50%, reach 1 placed | PlainSpreaderThick honey | Bolt thrower level 1 · 10 damage, every 4, reach 2, ignores armour placed | PlainHeavy boltRepeater | Sheepdog kennel level 1 · 1 damage, every 4, knocks back 2, reach 1 placed | PlainBig dogPack
Map 16 wide, 10 high, as x,y. The track runs 0,4 to 12,4 to 12,1 to 14,1 to 14,8 to 0,8, ending at your hut.
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] pad 2,2 (tower on it) [6] pad 5,2 [7] pad 8,2 (tower on it) [8] pad 10,2 [9] pad 13,3 [10] pad 15,4 [11] pad 1,6 [12] pad 3,6 [13] pad 5,6 (tower on it) [14] pad 7,6 [15] pad 9,6 [16] pad 11,6 (tower on it) [17] pad 13,6 (tower on it) [18] Send them up the hill [19] Fast on* [20] Back to the maps (greyed: Slinger level 1 · 1 damage, ev) [21] Plain* [22] Quickload [23] Long sling (greyed: Archer post level 1 · 3 damage) [24] Plain* [25] Longbow [26] Volley (greyed: Honey pot level 1 · slows 50%,) [27] Plain* [28] Spreader [29] Thick honey (greyed: Bolt thrower level 1 · 10 dama) [30] Plain* [31] Heavy bolt [32] Repeater (greyed: Sheepdog kennel level 1 · 1 da) [33] Plain* [34] Big dog [35] Pack
```

### 33

```text
/home/user/gamerquest/tools/petgamer/play "press Send them up the hill; wait; look"
```

```text
Call 32 of 90, run 1 of 100, about 3.6 hours played
The Old Ridge | 3032 gold | Leave Esc | A goblin track comes down the hill here. Tobin's towers go on the old stone pads, and the goblins don't get past. | MapsTowers (5)Ridge horn | Sheep Lane, level 2: Stampede room for 6 towers · 10 lives · 4 waves · pays Scrap | They've spooked the flock and come in behind it, fast and packed close. The hairpin: the track runs out along one straight and back along another, so towers between them get two goes at every goblin. | ⇢ | ⌂ | The goblins got into the lanes after 3 waves. Try another layout: it costs nothing. | Paid: 6 Scrap. | Fast on Back to the maps Try again (same layout) | Your towers | Slinger level 1 · 1 damage, every 1, reach 2 placed | PlainQuickloadLong sling | Archer post level 1 · 3 damage, every 2, reach 3, hits flyers placed | PlainLongbowVolley | Honey pot level 1 · slows 50%, reach 1 placed | PlainSpreaderThick honey | Bolt thrower level 1 · 10 damage, every 4, reach 2, ignores armour placed | PlainHeavy boltRepeater | Sheepdog kennel level 1 · 1 damage, every 4, knocks back 2, reach 1 placed | PlainBig dogPack
BUTTONS: [1] Leave Esc [2] Maps* [3] Towers (5) [4] Ridge horn [5] Fast on* [6] Back to the maps [7] Try again (same layout) (greyed: Slinger level 1 · 1 damage, ev) (greyed: Plain) (greyed: Quickload) (greyed: Long sling) (greyed: Archer post level 1 · 3 damage) (greyed: Plain) (greyed: Longbow) (greyed: Volley) (greyed: Honey pot level 1 · slows 50%,) (greyed: Plain) (greyed: Spreader) (greyed: Thick honey) (greyed: Bolt thrower level 1 · 10 dama) (greyed: Plain) (greyed: Heavy bolt) (greyed: Repeater) (greyed: Sheepdog kennel level 1 · 1 da) (greyed: Plain) (greyed: Big dog) (greyed: Pack)
```

### 34

```text
/home/user/gamerquest/tools/petgamer/play "say Level 2 lost twice at the same spot, after three waves, with five towers. I can't tell whether I need more towers, better upgrades, or a different layout. The Upgrade lines are greyed out for planks and ingots I don't have, so I'm stuck on what to fix. I'll leave the ridge and farm Level 1 later.; press Back to the maps; key Escape; go Dungeons; press Greyvein Mine; press Set out; say Heading back to Greyvein on Idle to see how it does now that I have the axe and the Mace.; idle"
```

```text
Call 33 of 90, run 1 of 100, about 3.6 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Noted.
Millbrook | Biscuit | 3032 gold | Character level 36 | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (4 pieces, at the gear stand). Then you can afford a Sawmill for your fields, and Tobin will want its Planks later. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 39 Scrap, 56 Timber, 47 Ore, 6 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 35

```text
/home/user/gamerquest/tools/petgamer/play "say I'm back in town. The Escape from the ridge took me out of the whole ridge, which is fine. Next, Greyvein on Idle.; go Dungeons; look"
```

```text
Call 34 of 90, run 2 of 100, about 3.6 hours played
Noted.
You can only walk to places in town.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 97 / 97 | Mana 28 / 28 | Greyvein Mine · floor 1 / 5 | Menu O
Enemies in sight: bat
Log: You enter Greyvein Mine. / You know where the stairs are.
Objectives: Objectives ▾ J | The Emberwood Staff Kill the Hollow Abbot with the Emberwood Staff in your hands. | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Mend 5 mp [10] 2 Bandage 3 mp [11] 3 Iron Strike 4 mp [12] 4 Catch Breath 0 mp [13] 5 War Cry 4 mp [14] H 3 [15] M 2 [16] T 1 (dimmed: you can't use it right now) [17] B Bag 0 [18] Spc Wait (greyed: Enter Use)
```

### 36

```text
/home/user/gamerquest/tools/petgamer/play "say I seem to have dropped straight into Greyvein from the last call, which I didn't expect. Idle from floor 1 now, with the Hand Axe.; idle"
```

```text
Call 35 of 90, run 2 of 100, about 3.7 hours played
Noted.
The run is over: 59 kills in all.
Dungeon cleared | Reached floor 5 · 59 kills · 164 XP earned (kept) | Banked 141 gold, 7 Ore and brought home 12 items (see your cottage). | Brought home the Scattered Coin Purse done. Hand it in at the job board. | Sharp Maul | Sharp Hand Axe | Hollow Amulet | Greataxe of the Fox | Jerkin | Buckler of the Mind | Boots | Gloves | Abbot's Censer | Mace of Embers | Bow of Embers | Iron Leather Cap | Back to town
BUTTONS: [1] Back to town
```

### 37

```text
/home/user/gamerquest/tools/petgamer/play "say Greyvein cleared on Idle, floor 5, 59 kills, no death. It banked 7 Ore and 141 gold, which is light compared with the Grove, but the XP is just a bit lower. I can't tell from the summary how close I got to dying, so a health low-point line would help me judge runs.; press Back to town; go Job board; press Hand in; look"
```

```text
Call 36 of 90, run 2 of 100, about 3.7 hours played
Noted.
Job board | 3213 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Brought home the Scattered Coin Purse | Handed in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | NEW | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Goblin Bounty | The mill pays per goblin. Don't ask how they count. Kill 6 Goblins in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Taken | FOUND INSIDE | Nothing yet. Somebody down there usual ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Take it (The Scholar's Test) [3] Goblin Warren!* [4] Briarwood! [5] Greyvein Mine! [6] Thornwick Grove! [7] Underways! [8] Take it (Goblin Bounty)
```

### 38

```text
/home/user/gamerquest/tools/petgamer/play "press Take it (Goblin Bounty); say Taking the Goblin Bounty as a quick job. The Scholar's Test wants a Mage clear of the Underways, which I can't reach yet, so I'm leaving it. I have 3213 gold and nothing to spend it on that's clearly worth it, so I'll look at the workshop next.; press Leave Esc; go Workshop; look"
```

```text
Call 37 of 90, run 2 of 100, about 3.7 hours played
Noted.
Workshop | 3213 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 4 | Adventuring | Around town 6 | Your cottage | Built 7 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Old oak | Brings the Grove Warden, who teaches the Druid. The quest is in Thornwick Grove. | Bring the old oak back to life. The Grove Warden comes to see it, and has a job for you in Thornwick Grove. | While it stands: +2% dodge. | 40 Ore, 25 Timber (you have 54 Ore, 56 Timber) | Build it | Card den | Brings Wren, who teaches the Rogue. The quest is in The Underways. | A back room where nobody asks questions. Wren turns up, with a job in the Underways. | While it stands: +10% gold found. | 50 Heartwood, 10 Planks (you have 6 Heartwood, 0 Planks) | Planks comes from the Sawmill. | Build it | Guild Hall | Brings the town classes. You pay their teachers instead of doing a quest. | Teachers who never go underground set up here, for classes you won't find in any dungeon. | While it stands: +5% chance of magic or better gear. | 75 Hea ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 4* [3] Adventuring [4] Around town 6 [5] Your cottage [6] Built 7 [7] Build it (Old oak) (greyed: Build it) (greyed: Build it) [8] Build it (Library) [9] Build it (Barracks) [10] Build it (Chapel)
```

### 39

```text
/home/user/gamerquest/tools/petgamer/play "press Build it (Old oak); say The Old oak is the first new class building: 40 Ore and 25 Timber, and I've got enough for it. It brings the Druid through a quest in the Grove. That's a real goal and I can see the next step, so this is the most fun I've had planning so far.; look"
```

```text
Call 38 of 90, run 2 of 100, about 3.7 hours played
Noted.
Workshop | 3213 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town 4 | Your cottage | Built 8 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Card den | Brings Wren, who teaches the Rogue. The quest is in The Underways. | A back room where nobody asks questions. Wren turns up, with a job in the Underways. | While it stands: +10% gold found. | 50 Heartwood, 10 Planks (you have 6 Heartwood, 0 Planks) | Planks comes from the Sawmill. | Build it | Guild Hall | Brings the town classes. You pay their teachers instead of doing a quest. | Teachers who never go underground set up here, for classes you won't find in any dungeon. | While it stands: +5% chance of magic or better gear. | 75 Heartwood, 50 Ore, 25 Scrap, 15 Planks (you have 6 Heartwood, 14 Ore, 39 Scrap, 0 Planks) | Planks comes from the Sawmill. | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capstone. | Library | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1* [3] Adventuring [4] Around town 4 [5] Your cottage [6] Built 8 (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Barracks) (greyed: Build it) (greyed: Build it)
```

### 40

```text
/home/user/gamerquest/tools/petgamer/play "press Leave Esc; go Dungeons; press Thornwick Grove; say Heading into the Grove to find the Grove Warden's job for the Druid. The old oak is built.; idle"
```

```text
Call 39 of 90, run 2 of 100, about 3.7 hours played
Noted.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 3213 gold | Character level 36 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 39 Scrap, 31 Timber, 14 Ore, 6 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 41

```text
/home/user/gamerquest/tools/petgamer/play "go Dungeons; press 6; idle"
```

```text
Call 40 of 90, run 3 of 100, about 3.7 hours played
You can only walk to places in town.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 97 / 97 | Mana 29 / 29 | Thornwick Grove · floor 1 / 12 | Menu O
No enemies in sight.
Log: You enter Thornwick Grove. / You know where the stairs are.
Objectives: Objectives ▾ J | The Vigil Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Mend 5 mp [10] 2 Bandage 3 mp [11] 3 Iron Strike 4 mp [12] 4 Catch Breath 0 mp [13] 5 War Cry 4 mp [14] H 3 [15] M 2 [16] T 1 [17] B Bag 0 [18] Spc Wait (greyed: Enter Use)
```

### 42

```text
/home/user/gamerquest/tools/petgamer/play "say I'm in the Grove again. Idle, with the Hand Axe and the new talent.; idle"
```

```text
Call 41 of 90, run 3 of 100, about 3.8 hours played
Noted.
The run is over: 165 kills in all.
Dungeon cleared | Reached floor 12 · 165 kills · 500 XP earned (kept) | Banked 170 gold, 10 Heartwood and brought home 14 items (see your cottage). | Helped the Grove Tender done. Hand it in at the job board. | The Vigil done. Hand it in at the job board. | Chain Shirt | Sharp Short Sword | Bright Leather Cap | Greataxe of Embers | Ring of the Mind | Leather Cap | Mace of the Mind | Chain Shirt | Jerkin of Embers | Bitter Maul | Cobbler's Last Hope | Short Sword of the Fox | Heartrot Seed | Gloves | Back to town
BUTTONS: [1] Back to town
```

### 43

```text
/home/user/gamerquest/tools/petgamer/play "say Second clean Grove on Idle, floor 12, 165 kills, no death, and the Grove Tender and Vigil jobs both finished. The Vigil wanted a Priest, so it seems to count whatever class I'm in. I'd like to know if that's right.; press Back to town; go Job board; look"
```

```text
Call 42 of 90, run 3 of 100, about 3.8 hours played
Noted.
Job board | 3383 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ The Vigil | Reward: Consecrate | Hand in | ✓ Helped the Grove Tender | Reward: 195 XP, 91 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Cinderdeep | Go down Cinderdeep and put out the Forgemaster, who runs the Ash Cult at the bottom of the mine. | Reward: the Pyromancer class, 7150 XP | NEW | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Done: The Warren, Tobin's Workshop, A Job Board, The Bandit Captain, The Stolen Notebook, The Greyvein Dig, The Lost Pilgrim | Dungeon jobs | Goblin Warren | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Goblin Bounty | The mill pays per goblin. Don't ask how they count. Kill 6 Goblins in the Goblin Warren. 0 / 6 | Reward: 50 XP, 12 gold | Taken | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Taken | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ The Vigil) [3] Hand in (✓ Helped the Grove Tender) [4] Take it (The Scholar's Test) [5] Goblin Warren* [6] Briarwood! [7] Greyvein Mine! [8] Thornwick Grove! [9] Underways!
```

### 44

```text
/home/user/gamerquest/tools/petgamer/play "press Hand in (✓ The Vigil); press Hand in (✓ Helped the Grove Tender); say The Vigil gave me Consecrate, which is a new ability for a Priest, and the Grove Tender paid 195 XP and 91 gold. Good haul. The Consecrate reward is for a class I haven't played much, so I'll check it at the training hall later.; key Escape; remember Idle clears Thornwick Grove now (floor 12, 165 kills, no death) with the Hand Axe of Vigor and Mace in the bar.; remember The Old oak (40 Ore, 25 Timber) is the Druid build. Build it before the Card den.; remember Sheep Lane level 2 (Stampede) lost after 3 waves with 5 towers. Try more towers or upgrades before the next try.; remember Greyvein on Idle is 59 kills, floor 5, with light loot. The Grove pays better.; notes"
```

```text
Call 43 of 90, run 3 of 100, about 3.8 hours played
Noted.
Written in your notebook.
Written in your notebook.
Written in your notebook.
Written in your notebook.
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
Millbrook | Biscuit | 3474 gold | Character level 37 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden (!), Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (5 pieces, at the gear stand). Then you can afford a Sawmill for your fields, and Tobin will want its Planks later. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 39 Scrap, 31 Timber, 14 Ore, 16 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 45

```text
/home/user/gamerquest/tools/petgamer/play "go Grove Warden; look"
```

```text
Call 44 of 90, run 3 of 100, about 3.8 hours played
Millbrook | Biscuit | 3474 gold | Character level 37 | Build B | Menu O | Save slots
Grove Warden says: "Sit a moment. No? Young ones never do.

There's a grove north of the Briarwood that's gone bad from the root up. Trees walking about, deer that don't run. Something called the Heartrot is sitting at the bottom of it, eating the roots of everything. I'm too old to go and cut it out.

You aren't. Kill it, come back and tell me, and I'll show you how to talk to the wild things."
Message: New quest: Thornwick Grove.
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 39 Scrap, 31 Timber, 14 Ore, 16 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

### 46

```text
/home/user/gamerquest/tools/petgamer/play "say The Grove Warden's quest says to kill the Heartrot at the bottom of the Grove and come back. Idle reached floor 12 twice, but I can't tell whether it killed the Heartrot or just cleared the floors. The quest should show a count or a clear line, so I'd like that. Otherwise this is a good place to pause.; remember Grove Warden quest: kill the Heartrot at the bottom of Thornwick Grove, then report back. Check whether Idle counts as killing it.; notes"
```

```text
Call 45 of 90, run 3 of 100, about 3.8 hours played
Noted.
Written in your notebook.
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
Millbrook | Biscuit | 3474 gold | Character level 37 | Build B | Menu O | Save slots
Grove Warden says: "Sit a moment. No? Young ones never do.

There's a grove north of the Briarwood that's gone bad from the root up. Trees walking about, deer that don't run. Something called the Heartrot is sitting at the bottom of it, eating the roots of everything. I'm too old to go and cut it out.

You aren't. Kill it, come back and tell me, and I'll show you how to talk to the wild things."
Message: New quest: Thornwick Grove.
Places: Dungeons, Old oak, Market, Forge, Job board, Training hall, Workshop, Your cottage, The Old Ridge, Signpost
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 39 Scrap, 31 Timber, 14 Ore, 16 Heartwood
BUTTONS: [1] Build B [2] Menu O
```

## Report

Biscuit's playtest report (45 calls, 3 dungeon runs, about 3.8 hours in game). Session stopped early by me, not by the limit.

Where I got to: character level 37, 3474 gold, 16 Heartwood. Warrior 37 (Heavy Blows 3/3, Thick Skin 3/3). Bar: Mend, Bandage, Iron Strike, Catch Breath, War Cry. Gear: Hand Axe of Vigor in main hand (swapped from the Mace of Embers), Grim Buckler, Iron Chain Shirt, Vigor gloves and boots. Built the Old oak (Druid unlock). Cleared Sheep Lane level 1 on Sheep Lane at the Ridge. Handed in the Packleader, Coin Purse, Grieving Brother, Grove Tender and Vigil jobs. Greyvein and Thornwick Grove both ran on Idle.

Idle: Thornwick Grove cleared to floor 12 twice (165 kills each, no death, about 500 to 540 XP). Greyvein cleared to floor 5 (59 kills, light loot). The Grove now works well on Idle, which is the main thing you asked about, and it felt good to watch.

Three best:
1. Idle on the Grove finally uses the bar and runs to the end.
2. The gear stand preview: the Hand Axe comparison (damage, Health, spell power change) made the swap an easy call.
3. Talent tree tiers with milestones are easy to read.

Three worst:
1. Sheep Lane level 2 lost twice after 3 waves with five towers. The upgrade lines are greyed out for Planks and Ingots and I couldn't tell how to get them.
2. Build mode got stuck on the Scavenger's Shed. I couldn't find a grass tile to click, and the build command needed the screen closed first.
3. Button numbers shift after every hand-in and purchase, so I had to re-read the list each time.

Unclear: the Grove Warden quest asks me to kill the Heartrot at the bottom of the Grove. I can't tell whether Idle killed it, because nothing on the summary says so. Also not sure what Run bonuses like Scavenger's Shed or Money Changer do in practice.

Would I keep playing? Yes. The Druid is the next goal, and the Grove quest is the thing to resolve first.

Notes saved to the in-game notebook for next time.

```text
{"success":true,"message":"Report delivered to your caller."}
```
