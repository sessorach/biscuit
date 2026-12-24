# Biscuit laps, level 89

Started 2026-12-23 08:14 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Your whole job is described in one file. Read it with `cat /tmp/claude-0/s/535855875800/scratchpad/prompt-laps-90.txt` and do exactly what it says, using only the commands it allows. Your final message should be the report it asks for.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/prompt-laps-90.txt
```

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/laps-90/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: level 89, with Frostfang cleared. Every class is trained to 85, and Tobin's ladder goes down to floor 160, so you can start on 161. Your real games are safe.

You've been down the Delve before, and a lot of what you said about it is in the game now, so tell us if it's better or worse. It's a longer slog: it gets a level harder every two floors where it used to be one, the floors are bigger, there's a boss every fifth, and past every tenth there's a landing where what you've found goes home. `go The old well` to look, and `enter delve` to climb down (`enter delve 81` starts from floor 81, which is level 41, if your ladder gets there). Then `idle` or `fight`, like anywhere else. A trip nearly always ends in a fall, and that's normal down there.

There are two things we'd like to know.

**One: how the classes go together.** Take each of these down, always from the bottom of your ladder so they can be compared: **Warrior, Mage and Priest** first, because that's the one we measure the rest against. Then these, which you've never tried: Warrior, Druid and Esotericist; Mage, Esotericist and Ranger; Warrior, Mage and Paladin; Druid, Pyromancer and Necromancer; Mage, Necromancer and Apothecary.

- For each: swap the classes, set up the bar and the talents (resetting is free) and put on gear that suits it. Give it an honest try at being good, the way you'd set it up if it was the only one you had. Two trips each is plenty, or one if it's obvious. If a trip shows you a mistake in how you set it up, fix it and go again.
- `say` for each one: which class did the work, which was just along for the ride, and which two abilities went well together, if any did. What did you have to do without? What stopped it, and was that the classes or the way you'd set it up? The end card and Last run in the Training hall show what did what.
- If a class feels far too strong or no use at all, in more than one mix, say that and say why. If there's an ability you never want on your bar, or a talent you always take, say that too.

**Two: the Delve itself, and the gear.** Uniques have all been reworked, and there's a mixed pile in your stash (more than you'd really have by now, so you've something to try).

- Look at what's in the stash and what you bring home. Did a unique ever make you change a build, or keep one on that the ▲ didn't like? Which ones do you like, which are boring, and which don't make sense from what they say?
- Is the long way down a good kind of slog or a boring one? Is it worth going, next to idling a dungeon? Was there a moment you were nervous about falling before a landing?

You have up to 85 calls and 40 trips. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 450 words: a line for each build (classes, the floor it fell on each trip, what killed it, who did the work, whether you'd play it again), then the classes from strongest to weakest as you see them with a reason for the top and bottom two, then the uniques worth talking about, then what you'd change about the Delve.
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
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "notes; look; items"
```

```text
Call 1 of 85, run 0 of 40, about 0.0 hours played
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
- Down the old well, once the Underways are cleared. (It's changed since I went: two floors to a level now, bigger floors, a boss every five, and a landing every ten where everything I've found is safe at home. The floor
  numbers below are from when a floor was a level, so read them as levels.)
- A decent build falls about five to ten floors past my level. The same build swings by five or so, so one trip doesn't settle which is better.
- Bring something that makes mana. Casters with no Warrior, Rogue or Esotericist run dry, and then it's my stick doing all the work.
- Good ones so far: Paladin, Pyromancer, Esotericist. Rogue, Pyromancer, Esotericist with only a Bandage. Rogue, Esotericist, Apothecary. Warrior, Priest, Ranger with a mace and a buckler, not a bow.
- Also good: Paladin, Rogue, Ranger at level 100 (floor 114). Warrior, Mage, Rogue with nobody to heal (110). Warrior, Pyromancer, Apothecary at 76 (85).
- One class on its own gets a floor or four. Don't.
- Bad ones so far: Druid, Mage, Priest. Apothecary, Necromancer, Druid. Both died of thirst.
- Fallen Knights ended most of my trips. Their armor eats small hits, so bring one big one, or spells. It's been eased since.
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
ON YOU: [weapon] Sharp Maul (magic, level 86, weapon): 24–31 damage, two-handed, +3 weapon damage | [helmet] Ram's Brow (unique, level 86, helmet): Your weapon hits do extra damage, 30% of your armor, +7 armor, +24 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [chest] Jerkin of Precision (magic, level 86, chest): +17 Health, +4% crit chance | [gloves] Proud Gloves (rare, level 86, gloves): +6% crit chance, +7 mana, +3 weapon damage | [boots] Boots of the Mind (magic, level 86, boots): +2% dodge, +7 mana | [ring] Dusk Ring (rare, level 86, ring): +4% crit chance, +9% XP earned, +21 Health | [amulet] Amulet of Vigor (magic, level 86, amulet): +21 Health | [ring2] Harvest Ring (rare, level 86, ring): +4% crit chance, +7 mana, +4 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Lucky Boots (rare, level 88, boots): +2% dodge, +7 mana, +21 Health, +5 armor {if equipped: +21 Health, +5 armor, +11 % of a monster hit turned away} | ▲ Leech Ring (unique, level 88, ring): Everything you hit, weapon or spell, heals you for 5% of the damage, +25 Health, +4% crit chance, A coiled silver leech, biting its own tail. It's fine. It's fed. {if equipped: +4 Health} | ▲ Hedgehog Hauberk (unique, level 86, chest): Anything that hits you up close takes 24 damage, +12 armor, +24 Health, Mail with spikes riveted on every ring. Hugs are out of the question. {if equipped: +7 Health, +12 armor, +19 % of a monster hit turned away} | ▲ Gravel Choir (unique, level 86, weapon): 14–41 damage, two-handed, Every weapon hit carries on into another enemy next to you, for half, +3 weapon damage, +21 Health, It hums when it swings, and hums lower when it hits two at once. {if equipped: +21 Health} | ▲ Heart of the Hollow (unique, level 85, amulet): Crits do 35% more damage, Your hits do 25% more damage to enemies under 30% Health, +4% crit chance, +24 Health, It came out of the deepest dark anyone's been to, and it's still beating. {if equipped: +3 Health} | ▲ Gloves of the Long Grudge (unique, level 84, gloves): Your hits do 40% more damage while you're under half Health, +3 weapon damage, +20 Health, +2% crit chance, They remember every hit you've taken, and they want a word about it. {if equipped: +20 Health, -7 mana} | Wayward Short Sword (rare, level 88, weapon): 14–21 damage, +4% dodge, +21 Health {if equipped: -13 damage, +21 Health} | Buckler of Vigor (magic, level 88, offhand): +5 armor, +21 Health {if equipped: -26.5 damage, +21 Health, +5 armor, +11 % of a monster hit turned away} | Pale Ring (rare, level 88, ring): +21 Health, +4% dodge | Midnight Leather Cap (rare, level 88, helmet): +11 Health, +4 spell power, +4% dodge {if equipped: -13 Health, -7 armor, +4 spell power, -28 % of a monster hit turned away} | Amulet of the Mind (magic, level 88, amulet): +7 mana {if equipped: -21 Health, +7 mana} | Chain Shirt of Precision (magic, level 88, chest): +7 armor, +4% crit chance {if equipped: -17 Health, +7 armor, +14 % of a monster hit turned away} | Lucky Gloves (rare, level 88, gloves): +2% crit chance, +7 mana, +28% gold found, +4% dodge {if equipped: -3 damage} | Hand Axe of Vigor (magic, level 88, weapon): 11–28 damage, +21 Health {if equipped: -11 damage, +21 Health} | Boots of the Fox (magic, level 88, boots): +6% dodge {if equipped: -7 mana} | Buckler of the Fox (magic, level 88, offhand): +5 armor, +4% dodge {if equipped: -26.5 damage, +5 armor, +11 % of a monster hit turned away} | Crooked Leather Cap (rare, level 88, helmet): +32 Health, +28% chance of magic or better gear {if equipped: +8 Health, -7 armor, -28 % of a monster hit turned away} | Crooked Maul (rare, level 88, weapon): 25–32 damage, two-handed, +21 Health, +3 weapon damage {if equipped: +1 damage, +21 Health} (and 142 more, lower level)
BANNER: New: The Showground - A travelling show has set up off the west road. Short boss fights you play by hand, for supplies and gold.
Millbrook | Biscuit | 38170 gold | Character level 89 | 30 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 288 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "go The old well; more; key Escape; go Training hall; more"
```

```text
Call 2 of 85, run 0 of 40, about 0.0 hours played
That was all of it.
That was all of it.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85POINTS4 FOR YOUR BAR | slot 1 | Pyromancer 85 | Mage 85POINTS5 FOR YOUR BAR | slot 3 | Priest 85POINTS5 FOR YOUR BAR | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Warrior 85 | 0 of 74,977 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +6 Health · next point at level 95 | +2 armor | +3 weapon damage · next point at level 97 | Iron Strike 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 43–52 (130% of your weapon's 33–40) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tile ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1* [14] Pyromancer 85 [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85 [18] Rogue 85 [19] Paladin 85 [20] Necromancer 85 [21] Esotericist 85 [22] Ranger 85 [23] Apothecary 85 [24] Take Warrior out
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "more; more; more"
```

```text
Call 3 of 85, run 0 of 40, about 0.0 hours played
...s hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 50–60 (150% of your weapon's 33–40) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 30–36 (90% of your weapon's 33–40) | STILL TO COME | Bloodlust from a quest
That was all of it.
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1* [14] Pyromancer 85 [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85 [18] Rogue 85 [19] Paladin 85 [20] Necromancer 85 [21] Esotericist 85 [22] Ranger 85 [23] Apothecary 85 [24] Take Warrior out
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 14; more"
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 17; more"
```

```text
Call 4 of 85, run 0 of 40, about 0.0 hours played
...s hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 50–60 (150% of your weapon's 33–40) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 30–36 (90% of your weapon's 33–40) | STILL TO COME | Bloodlust from a quest
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85POINTS4 FOR YOUR BAR | slot 1 | Pyromancer 85 | Mage 85POINTS5 FOR YOUR BAR | slot 3 | Priest 85POINTS5 FOR YOUR BAR | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Warrior | Priest | Mage | Pyromancer 85 | 0 of 74,977 XP | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +2 spell power | +0% crit per level (+2.3% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 3–5, plus your spell power · Burning 2 a turn for 3 turns | Fireball Spell 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles away. Everything in the 3x3 blast gets hit and ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1 [14] Pyromancer 85* [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85 [18] Rogue 85 [19] Paladin 85 [20] Necromancer 85 [21] Esotericist 85 [22] Ranger 85 [23] Apothecary 85 [24] Warrior [25] Priest [26] Mage
```

```text
Call 5 of 85, run 0 of 40, about 0.0 hours played
... starts Burning. | Damage 4–7, plus your spell power · Burning 2 a turn for 3 turns | Wildfire 6 mana · 6 turn cooldown | Every Burning enemy you can see takes all its remaining Burn damage at once, and then the fire jumps to whatever's standing next to it, Burning for 2 a turn. | Flashfire Spell 8 mana · 8 turn cooldown | Fire bursts out of you. Every enemy you can see within 2 tiles takes a hit and starts Burning for 3 a turn over 3 turns. | Damage 5–8, plus your spell power · Burning 3 a turn for 3 turns | STILL TO COME | Firestorm Spell from a quest
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85POINTS4 FOR YOUR BAR | slot 1 | Pyromancer 85 | Mage 85POINTS5 FOR YOUR BAR | slot 3 | Priest 85POINTS5 FOR YOUR BAR | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Warrior | Priest | Mage | Druid 85 | 0 of 74,977 XP | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush to hide in. You bring it for one or two of those, not all of them. It suits anyone who fights from a distance. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +6 Health · next point at level 95 | +2 mana | +1 spell power | Entangle 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1 [14] Pyromancer 85 [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85* [18] Rogue 85 [19] Paladin 85 [20] Necromancer 85 [21] Esotericist 85 [22] Ranger 85 [23] Apothecary 85 [24] Warrior [25] Priest [26] Mage
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 19; more"
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 20; more"
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 21; more"
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 22; more"
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 23; more"
```

```text
Call 6 of 85, run 0 of 40, about 0.0 hours played
... anything next to it, and an archer can still shoot. | Call Wolf 6 mana · 20 turn cooldown | A wolf comes to fight beside you for 12 turns, or until it dies. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Thornskin 5 mana · 12 turn cooldown | For 6 turns, anything that hits you up close takes 3 damage, plus your spell power. | Thorns 3 | Overgrowth 6 mana · 15 turn cooldown | Brush grows over the open ground around you, 5x5, for 10 turns. Nobody can see through it, archers included, but anyone can walk through. | STILL TO COME | Grove Guardian from a quest
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85POINTS4 FOR YOUR BAR | slot 1 | Pyromancer 85 | Mage 85POINTS5 FOR YOUR BAR | slot 3 | Priest 85POINTS5 FOR YOUR BAR | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Warrior | Priest | Mage | Paladin 85 | 0 of 74,977 XP | Stands in the fight and doesn't fall over. Its hits heal, and heals that would go to waste turn into Guard instead. It works with anything, and best next to another healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +5 Health · next point at level 100 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | Spell power · first point at level 91 | Holy Strike 3 mana · no cooldown | Hit an adjacent enemy for 120% weapon damage, and heal half the damage yo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1 [14] Pyromancer 85 [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85 [18] Rogue 85 [19] Paladin 85* [20] Necromancer 85 [21] Esotericist 85 [22] Ranger 85 [23] Apothecary 85 [24] Warrior [25] Priest [26] Mage
```

```text
Call 7 of 85, run 0 of 40, about 0.0 hours played
...u do. | Lay on Hands 6 mana · 15 turn cooldown | Heal 40% of your max Health, plus your spell power. | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Holy Wrath Spell 7 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. | Damage 6–10, plus your spell power | STILL TO COME | Divine Shield from a quest
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85POINTS4 FOR YOUR BAR | slot 1 | Pyromancer 85 | Mage 85POINTS5 FOR YOUR BAR | slot 3 | Priest 85POINTS5 FOR YOUR BAR | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Warrior | Priest | Mage | Necromancer 85 | 0 of 74,977 XP | Turns every fight into a bigger one, on your side. Needs things to die first, so bring a class that kills them. | Passive: Enemies that die within 4 tiles of you leave a corpse for 15 turns, for your abilities to raise or blow up. | Stat growth | +2 spell power | +2 mana · next point at level 91 | Raise Dead 4 mana · no cooldown | Raise a Skeleton from a corpse up to 5 tiles away. It fights beside you for 20 turns, or until it dies. You can have 2 at once; raising another lets the oldest go. | Bone Spear Spell 3 mana · no cooldo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1 [14] Pyromancer 85 [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85 [18] Rogue 85 [19] Paladin 85 [20] Necromancer 85* [21] Esotericist 85 [22] Ranger 85 [23] Apothecary 85 [24] Warrior [25] Priest [26] Mage
```

```text
Call 8 of 85, run 0 of 40, about 0.0 hours played
...wn | A spear of bone that goes through every enemy in a line, up to 5 tiles. | Damage 4–6, plus your spell power | Corpse Explosion Spell 4 mana · 4 turn cooldown | Blow up a corpse up to 6 tiles away, whichever has the most enemies around it. Every enemy in the 3x3 blast gets hit, and your summons are safe. | Damage 5–8, plus your spell power | Army of the Dead 10 mana · 30 turn cooldown | Every corpse you can see gets up as a Skeleton for 10 turns. They don't count toward Raise Dead's limit. | STILL TO COME | Bone Golem from a quest
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85POINTS4 FOR YOUR BAR | slot 1 | Pyromancer 85 | Mage 85POINTS5 FOR YOUR BAR | slot 3 | Priest 85POINTS5 FOR YOUR BAR | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Warrior | Priest | Mage | Esotericist 85 | 0 of 74,977 XP | Makes mana out of variety. Every ability you haven't used lately pays you back, so it wants a full bar and a different button every turn. | Passive: Fresh Mind gives you 2 mana for using an ability that isn't one of the last 2 you used. Abilities that cost nothing don't count. | Stat growth | +2 spell power | +2 mana · next point at level 91 | Recollection Spell 2 mana · no cooldown | Hit an enemy up to 6 tiles away. It does 1 more damage for every turn since you last used it, up to 8 more. | Damage 2–4, plus your spell power |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1 [14] Pyromancer 85 [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85 [18] Rogue 85 [19] Paladin 85 [20] Necromancer 85 [21] Esotericist 85* [22] Ranger 85 [23] Apothecary 85 [24] Warrior [25] Priest [26] Mage
```

```text
Call 9 of 85, run 0 of 40, about 0.0 hours played
...Reprise 4 mana · 8 turn cooldown | Your next ability costs no mana and doesn't go on cooldown. | Litany Spell 6 mana · 4 turn cooldown | Hit an enemy up to 6 tiles away once for each different ability among the last 3 you used. | Damage 3–4, plus your spell power | Forgotten Rite Spell 10 mana · 12 turn cooldown | Hit every enemy you can see. It does 1 more damage for each different ability you've used on this floor, up to 10 more. | Damage 3–5, plus your spell power | STILL TO COME | Perfect Recall from a quest
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85POINTS4 FOR YOUR BAR | slot 1 | Pyromancer 85 | Mage 85POINTS5 FOR YOUR BAR | slot 3 | Priest 85POINTS5 FOR YOUR BAR | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Warrior | Priest | Mage | Ranger 85 | 0 of 74,977 XP | Kills things before they reach you, with aimed shots, traps and a jump back when they get close. Likes a bow, and a class that can take the hits that get through anyway. | Passive: Your hits do 15% more damage to enemies 3 or more tiles away. | Stat growth | +2 weapon damage · next point at level 91 | +0.1% crit per level (+4.7% for you) | +0% dodge per level (+2.3% for you) | Aimed Shot 2 mana · no cooldown | Shoot an enemy up to 6 tiles away for 180% weapon damage. It finds the gaps in armor, so armor doesn't help them. | Snare Tra ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1 [14] Pyromancer 85 [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85 [18] Rogue 85 [19] Paladin 85 [20] Necromancer 85 [21] Esotericist 85 [22] Ranger 85* [23] Apothecary 85 [24] Warrior [25] Priest [26] Mage
```

```text
Call 10 of 85, run 0 of 40, about 0.0 hours played
...p 3 mana · 3 turn cooldown | Set a trap on your tile. The first enemy to step on it takes 100% weapon damage and is Rooted for 3 turns. You can have 3 out at once. | Volley 5 mana · 6 turn cooldown | Arrows come down on an enemy up to 6 tiles away and everything in the 3x3 area around it, for 80% weapon damage each. | Disengage 3 mana · 10 turn cooldown | Jump up to 3 tiles away from the nearest enemy. Anything that was next to you is dazed for 1 turn. | STILL TO COME | Call the Hounds from a quest
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85POINTS4 FOR YOUR BAR | slot 1 | Pyromancer 85 | Mage 85POINTS5 FOR YOUR BAR | slot 3 | Priest 85POINTS5 FOR YOUR BAR | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Warrior | Priest | Mage | Apothecary 85 | 0 of 74,977 XP | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +5 Health · next point at level 100 | +2 mana | Spell power · first point at level 91 | Salve 4 mana · 6 turn cooldown | Heal 2 Health a turn for 5 turns. Your spell power adds to the total, spread over those turns. | Field Brew 6 mana · no cooldown | Once a floor, brew 1 Healt ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1 [14] Pyromancer 85 [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85 [18] Rogue 85 [19] Paladin 85 [20] Necromancer 85 [21] Esotericist 85 [22] Ranger 85 [23] Apothecary 85* [24] Warrior [25] Priest [26] Mage
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 11; more"
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 10; more"
```

```text
Call 11 of 85, run 0 of 40, about 0.0 hours played
...h Potion from what's lying around. It goes in your pack. | Acid Flask Spell 6 mana · 3 turn cooldown | Smashes on an enemy up to 5 tiles away. Everything in the 3x3 splash gets hit. | Damage 4–6, plus your spell power | Panacea 8 mana · 20 turn cooldown | Heal 30% of your max Health, plus your spell power, and get back 15% of your max mana.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | T ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar 5 [11] Talents and builds 30* [12] Adventurer POINTS [13] Warrior POINTS* [14] Priest POINTS [15] Mage POINTS [16] + (Heavy Blows) [17] + (Thick Skin)
```

```text
Call 12 of 85, run 0 of 40, about 0.0 hours played
...ier 4 | Spend 9 more points above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Ability bar · 0 / 5 | 1 | Empty | 2 | Empty | 3 | Empty | 4 | Empty | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | + Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | + Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar 5* [11] Talents and builds 30 [12] + Throw Rock 2 mp [13] + Bandage 3 mp [14] + Catch Breath 0 mp [15] + Power Strike 3 mp [16] + Iron Strike 4 mp [17] + War Cry 4 mp [18] + Charge 5 mp [19] + Cleave 5 mp [20] + Mend 5 mp [21] + Blessing 5 mp [22] + Guardian Spirit 7 mp [23] + Radiance 8 mp [24] + Consecrate 8 mp [25] + Magic Missile 3 mp [26] + Arcane Blast 7 mp [27] + Blink 4 mp [28] + Mana Shield 3 mp [29] + Starfall 14 mp
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 11; press 14; more"
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 15; more"
```

```text
Call 13 of 85, run 0 of 40, about 0.0 hours played
Button 14 was "+ Catch Breath 0 mp" when you last looked, and it's "Priest POINTS" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens. | T ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar 5 [11] Talents and builds 30* [12] Adventurer POINTS [13] Warrior POINTS* [14] Priest POINTS [15] Mage POINTS [16] + (Heavy Blows) [17] + (Thick Skin)
```

```text
Call 14 of 85, run 0 of 40, about 0.0 hours played
...ier 4 | Spend 9 more points above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Milestone | When ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar 5 [11] Talents and builds 30* [12] Adventurer POINTS [13] Warrior POINTS [14] Priest POINTS [15] Mage POINTS* [16] + (Focus) [17] + (Deep Reserves)
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 14; more"
```

```text
Call 15 of 85, run 0 of 40, about 0.0 hours played
... a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Milestone | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing cost 1 less mana. | Free  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar 5 [11] Talents and builds 30* [12] Adventurer POINTS [13] Warrior POINTS [14] Priest POINTS* [15] Mage POINTS [16] + (Greater Mend) [17] + (Devotion)
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 13; press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press 15; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); press + (Wellspring); press + (Wellspring); press + (Wellspring)"
```

```text
Call 16 of 85, run 0 of 40, about 0.0 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 89 | 16 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 16 | Talents · 16 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Mage tree · 8 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 2 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+2 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar 5 [11] Talents and builds 16* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Mage POINTS* [17] Reset [18] + (Focus) [19] + (Blastcraft) [20] + (Studious) [21] − (Studious) [22] + (Long Blink)
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Studious); press + (Wellspring); press + (Wellspring); press + (Wellspring); press 15; press + (Devotion); press + (Devotion); press + (Devotion); press + (Renewal); press + (Renewal); press + (Renewal); press + (Deep Mend); press + (Deep Mend); press + (Deep Mend); press + (Greater Mend); press + (Greater Mend)"
```

```text
Call 17 of 85, run 0 of 40, about 0.0 hours played
Training hall | Character level 89 | 1 talent point to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 1 | Talents · 1 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Priest tree · 11 points Reset | Tier 1 | Greater Mend | 2 / 3 | Mend heals 2 more per rank. (+4 healing total) | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 3 / 3 | Heal 1 Health per kill, per rank. (3 Health a kill total) | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Deep Mend | 3 / 3 | Mend heals 2 more per rank. (+6 total) | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Yours | Mend and Blessing c ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar 5 [11] Talents and builds 1* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS* [16] Mage POINTS [17] Reset [18] + (Greater Mend) [19] − (Greater Mend) [20] − (Devotion) [21] + (Shield of Faith) [22] − (Renewal) [23] − (Deep Mend) [24] + (Martyr) [25] + (Sanctity) [26] + (Shining)
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Greater Mend); press 10; press + Iron Strike 4 mp; press + Arcane Blast 7 mp; press + Mend 5 mp; press + Guardian Spirit 7 mp; press + Catch Breath 0 mp; key Escape; go Your cottage; look; more"
```

```text
Call 18 of 85, run 0 of 40, about 0.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 89 | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 3 | Talents and builds | Ability bar · 2 / 5 | 1 | Iron Strike | 4 mp · Auto off | ✕ | 2 | Arcane Blast | 7 mp · Auto off | ✕ | 3 | Empty | 4 | Empty | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | + Mend 4 mp | + Blessing 4 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Judgment comes free with it: Whenever an ability heals you, the nearest enemy in sight takes half that much damage, even if you were already at full Health.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar 3* [11] Talents and builds [12] ✕ [13] ✕ [14] + Throw Rock 2 mp [15] + Bandage 3 mp [16] + Catch Breath 0 mp [17] + Power Strike 3 mp [18] 1 Iron Strike 4 mp [19] + War Cry 4 mp [20] + Charge 5 mp [21] + Cleave 5 mp [22] + Mend 4 mp [23] + Blessing 4 mp [24] + Guardian Spirit 7 mp [25] + Radiance 8 mp [26] + Consecrate 8 mp [27] + Magic Missile 3 mp [28] 2 Arcane Blast 7 mp [29] + Blink 4 mp [30] + Mana Shield 3 mp [31] + Starfall 14 mp
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + Mend 4 mp; press + Guardian Spirit 7 mp; press + Catch Breath 0 mp; look; press Menu"
```

```text
Call 19 of 85, run 0 of 40, about 0.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 89 | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp · Auto off | ✕ | 2 | Arcane Blast | 7 mp · Auto off | ✕ | 3 | Mend | 4 mp · Auto off | ✕ | 4 | Guardian Spirit | 7 mp · Auto off | ✕ | 5 | Catch Breath | 0 mp · Auto off | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 3 Mend 4 mp | + Blessing 4 mp | 4 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Judgment comes free with it: Whenever an ability heals you, the nearest enemy in sight takes half that much damage, even if you were already at full Health.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 5 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 1 Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 3 Mend 4 mp [26] + Blessing 4 mp [27] 4 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] + Magic Missile 3 mp [31] 2 Arcane Blast 7 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp [34] + Starfall 14 mp
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "key Escape; go Your cottage; look; more"
```

```text
Call 20 of 85, run 0 of 40, about 0.0 hours played
That was all of it.
Millbrook | Biscuit | 38170 gold | Character level 89 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 288 Rime
BUTTONS: [1] Menu O
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "go Gear stand; more"
```

```text
Call 21 of 85, run 0 of 40, about 0.0 hours played
That was all of it.
Your gear · 160 in your stash | 38170 gold | Leave Esc | Sharp Maul | WEAPON | Empty | OFFHAND | Ram's Brow | HELMET | Jerkin of Precision | CHEST | Proud Gloves | GLOVES | Boots of the Mind | BOOTS | Dusk Ring | LEFT RING | Amulet of Vigor | AMULET | Harvest Ring | RIGHT RING | Biscuit | Biscuit, at character level 89 | Health | 152 | Mana | 69 | Weapon damage | 33–40 | Armor | 10 (22% off hits from level 89 foes) | Crit | 27.3% | Dodge | 7% | Spell power | +11 | Spell damage | +35% | Against Burning enemies | +10% damage | XP earned | +9.5% | Adventurer 89 | 109,388 of 219,546 XP | Warrior 85 | 0 of 74,977 XP | Priest 85 | 0 of 74,977 XP | Mage 85 | 0 of 74,977 XP | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Sell all 160 unequipped · 7,203g | Drop one here to sell it | ▲ is better than what you've got on. | That's a lot of gear. Your loot bucket can pick what to sell and what to keep. | 86 | ▲ | 85 | ▲ | 88 | ▲ | 85 | ▲ | 86 | ▲ | 88 | ▲ | 87 | 88 | 87 | 87 | 87 | 86 | 86 | 88 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 84 | 85 | 86 | 87 | 88 | 84 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Sharp Maul WEAPON [3] Empty OFFHAND [4] Ram's Brow HELMET [5] Jerkin of Precision CHEST [6] Proud Gloves GLOVES [7] Boots of the Mind BOOTS [8] Dusk Ring LEFT RING [9] Amulet of Vigor AMULET [10] Harvest Ring RIGHT RING [11] All* [12] Weapon [13] Offhand [14] Helmet [15] Chest [16] Gloves [17] Boots [18] Ring [19] Amulet [20] Sell all 160 unequipped · 7,203g [21] 86 ▲ [22] 85 ▲ [23] 88 ▲ [24] 85 ▲ [25] 86 ▲ [26] 88 ▲ [27] 87 [28] 88 [29] 87 [30] 87 [31] 87 [32] 86 [33] 86 [34] 88 [35] 88 [36] 84 [37] 85 [38] 86 [39] 87 [40] 88 [41] 84 [42] 85 [43] 86 [44] 87 [45] 88 [46] 84 [47] 85 [48] 86 [49] 87 [50] 88 [51] 84 [52] 85 [53] 86 [54] 87 [55] 88 [56] 84 [57] 85 [58] 86 [59] 87 [60] 88
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "key Escape; items; more; more"
```

```text
Call 22 of 85, run 0 of 40, about 0.0 hours played
ON YOU: [weapon] Sharp Maul (magic, level 86, weapon): 24–31 damage, two-handed, +3 weapon damage | [helmet] Ram's Brow (unique, level 86, helmet): Your weapon hits do extra damage, 30% of your armor, +7 armor, +24 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [chest] Jerkin of Precision (magic, level 86, chest): +17 Health, +4% crit chance | [gloves] Proud Gloves (rare, level 86, gloves): +6% crit chance, +7 mana, +3 weapon damage | [boots] Boots of the Mind (magic, level 86, boots): +2% dodge, +7 mana | [ring] Dusk Ring (rare, level 86, ring): +4% crit chance, +9% XP earned, +21 Health | [amulet] Amulet of Vigor (magic, level 86, amulet): +21 Health | [ring2] Harvest Ring (rare, level 86, ring): +4% crit chance, +7 mana, +4 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Lucky Boots (rare, level 88, boots): +2% dodge, +7 mana, +21 Health, +5 armor {if equipped: +21 Health, +5 armor, +10 % of a monster hit turned away} | ▲ Midnight Ring (rare, level 88, ring): +4% crit chance, +4 spell power, +21 Health {if equipped: +4 spell power} | ▲ Hedgehog Hauberk (unique, level 86, chest): Anything that hits you up close takes 24 damage, +12 armor, +24 Health, Mail with spikes riveted on every ring. Hugs are out of the question. {if equipped: +7 Health, +12 armor, +16 % of a monster hit turned away} | ▲ Gravel Choir (unique, level 86, weapon): 14–41 damage, two-handed, Every weapon hit carries on into another enemy next to you, for half, +3 weapon damage, +21 Health, It hums when it swings, and hums lower when it hits two at once. {if equipped: +21 Health} | ▲ Wayward Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +4 spell power, +21 Health {if equipped: +21 Health, -7 mana, +4 spell power} | ▲ Heart of the Hollow (unique, level 85, amulet): Crits do 35% more damage, Your hits do 25% more damage to enemies under 30% Health, +4% crit chance, +24 Health, It came out of the deepest dark anyone's been to, and it's still beating. {if equipped: +3 Health} | Wayward Short Sword (rare, level 88, weapon): 14–21 damage, +4% dodge, +21 Health {if equipped: -13 damage, +21 Health} | Buckler of Vigor (magic, level 88, offhand): +5 armor, +21 Health {if equipped: -26.5 damage, +21 Health, +5 armor, +10 % of a monster hit turned away} | Pale Ring (rare, level 88, ring): +21 Health, +4% dodge | Midnight Leather Cap (rare, level 88, helmet): +11 Health, +4 spell power, +4% dodge {if equipped: -13 Health, -7 armor, +4 spell power, -25 % of a monster hit turned away} | Amulet of the Mind (magic, level 88, amulet): +7 mana {if equipped: -21 Health, +7 mana} | Chain Shirt of Precision (magic, level 88, chest): +7 armor, +4% crit chance {if equipped: -17 Health, +7 armor, +13 % of a monster hit turned away} | Lucky Gloves (rare, level 88, gloves): +2% crit chance, +7 mana, +28% gold found, +4% dodge {if equipped: -3 damage} | Hand Axe of Vigor (magic, level 88, weapon): 11–28 damage, +21 Health {if equipped: -11 damage, +21 Health} | Boots of the Fox (magic, level 88, boots): +6% dodge {if equipped: -7 mana} | Buckler of the Fox (magic, level 88, offhand): +5 armor, +4% dodge {if equipped: -26.5 damage, +5 armor, +10 % of a monster hit turned away} | Crooked Leather Cap (rare, level 88, helmet): +32 Health, +28% chance of magic or better gear {if equipped: +8 Health, -7 armor, -25 % of a monster hit turned away} | Crooked Maul (rare, level 88, weapon): 25–32 damage, two-handed, +21 Health, +3 weapon damage {if equipped: +1 damage, +21 Health} (and 142 more, lower level)
... | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 87 | 88 | 84 | 85 | 86 | 87 | 84 | 85 | 86 | 87 | 88
That was all of it.
Millbrook | Biscuit | 38170 gold | Character level 89 | Menu O | Save slots
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: (same as before)
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 288 Rime
BUTTONS: [1] Menu O
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "go Loot bucket; more"
```

```text
Call 23 of 85, run 0 of 40, about 0.0 hours played
That was all of it.
Loot bucket · 160 in your stash | 38170 gold | Leave Esc | Sell what's showing | 154 items for 6,868g · 6 left out | Not selling 6 pieces that might beat what you've got on. Click one to change that. | 81 magic, 59 rare, 14 unique | Sell all 154 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 87 | 88 | 87 | 87 | 87 | 86 | 86 | 88 | 86 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 87 | 88 | 84 | 85 | 86 | 8 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Sell all 154 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Amulet [12] Any rarity* [13] Magic [14] Rare [15] Unique [16] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [17] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [18] Newest* [19] Item level [20] Slot [21] Rarity [22] 87 [23] 88 [24] 87 [25] 87 [26] 87 [27] 86 [28] 86 [29] 88 [30] 86 [31] 88 [32] 84 [33] 85 [34] 86 [35] 87 [36] 88 [37] 84 [38] 85 [39] 86 [40] 87 [41] 88 [42] 84 [43] 85 [44] 86 [45] 87 [46] 88 [47] 84 [48] 85 [49] 86 [50] 87 [51] 88 [52] 84 [53] 85 [54] 86 [55] 87 [56] 88 [57] 84 [58] 85 [59] 86 [60] 87
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 15"
```

```text
Call 24 of 85, run 0 of 40, about 0.0 hours played
Loot bucket · 160 in your stash | 38170 gold | Leave Esc | Sell what's showing | 14 items for 905g · 3 left out | Not selling 3 pieces that might beat what you've got on. Click one to change that. | 14 unique | Sell all 14 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 87 | 88 | 87 | 87 | 87 | 86 | 86 | 88 | 86 | 88 | 87 | 84 | 85 | 86 | 84 | 87 | 86
BUTTONS: [1] Leave Esc [2] Sell all 14 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Amulet [12] Any rarity [13] Magic [14] Rare [15] Unique* [16] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [17] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [18] Newest* [19] Item level [20] Slot [21] Rarity [22] 87 [23] 88 [24] 87 [25] 87 [26] 87 [27] 86 [28] 86 [29] 88 [30] 86 [31] 88 [32] 87 [33] 84 [34] 85 [35] 86 [36] 84 [37] 87 [38] 86
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 22"
```

```text
Call 25 of 85, run 0 of 40, about 0.0 hours played
Loot bucket · 160 in your stash | 38170 gold | Leave Esc | Sell what's showing | 14 items for 905g · 3 left out | Not selling 3 pieces that might beat what you've got on. Click one to change that. | 14 unique | Sell all 14 | Gravewarden's Hood unique · item level 87 | Heal 9 Health each time you kill something | +11% XP earned | +26 Health | +3 armor | It smells of turned earth and lamp oil, and the dead never argue with it. | vs. equipped: +2 Health -4 armor +11% XP -8% less damage from level 87 foes | Leave it out | Try it at the gear stand | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 87 | 88 | 87 | 87 | 87 | 86 | 86 | 88 | 86 | 88 | 87 | 84 | 85 | 86 | 84 | 87 | 86
BUTTONS: [1] Leave Esc [2] Sell all 14 [3] Leave it out [4] Try it at the gear stand [5] All* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] Any rarity [15] Magic [16] Rare [17] Unique* [18] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [19] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [20] Newest* [21] Item level [22] Slot [23] Rarity [24] 87* [25] 88 [26] 87 [27] 87 [28] 87 [29] 86 [30] 86 [31] 88 [32] 86 [33] 88 [34] 87 [35] 84 [36] 85 [37] 86 [38] 84 [39] 87 [40] 86
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "key Escape; key Escape; wear Lucky Boots; wear Hedgehog Hauberk; wear Gravel Choir; wear Heart of the Hollow; wear Leech Ring; key Escape; enter delve 161"
```

```text
Call 26 of 85, run 1 of 40, about 0.0 hours played
You equip Lucky Boots (level 88) instead of Boots of the Mind.
You equip Hedgehog Hauberk (level 86) instead of Jerkin of Precision.
You equip Gravel Choir (level 86) instead of Sharp Maul.
You equip Heart of the Hollow (level 85) instead of Amulet of Vigor.
You equip Leech Ring (level 88) instead of Dusk Ring.
Health 208 / 208 | Mana 69 / 69 | The Delve · floor 161, level 81 | Menu O
No enemies in sight.
Log: You climb down the ladder to floor 161.
Objectives: Objectives ▾ J | Level 81 down here | Next boss floor 165 | Next landing past floor 170 | Deeper than you've ever been
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Iron Strike 4 mp [12] 2 Arcane Blast 7 mp [13] 3 Mend 4 mp [14] 4 Guardian Spirit 7 mp [15] 5 Catch Breath 0 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "idle"
```

```text
Call 27 of 85, run 2 of 40, about 0.2 hours played
You fell on floor 175 of the Delve (A Bog Witch got you), so the run is over: 230 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 183 of the Delve (A Storm Elemental got you), so the run is over: 432 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 183. 1,722 gold, 112,835 XP (level 89 to 90) and 18 items. Stopped: Glassblower (out of Herbs).
You fell | Back to town | A Storm Elemental got you | From floor 161 down to floor 183, which is level 92 | That's the deepest you've been. It was floor 175. | Kept 72,522 experience and 50 of 101 gold | Lost everything else you found since the last landing | Waiting for you past floor 180: Spiteful Greataxe | Already up in the bucket: 994 gold and 10 items | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Leather Cap of Fortune | Hand Axe of Vigor | Buckler of Embers | Ring of the Scholar | Boots of the Mind | Staff of the Mind | Leather Cap of Vigor | Buckler of the Mind | Greataxe of Precision | Spiteful Greataxe | What did the work | Damage Your weapon 60%, Gear 24%, Judgment 15%, Spell Echo 1% | Healing Lifebond 73%, Potions 12%, Gear 7%, Kills 5%, Stairs 3% | Hits taken by you 100% | Hurt most by Storm Elemental 22%, Ash Cultist 19%, Ice Archer 10% | Never used Iron Strike (it's not on your Auto list), Arcane Blast (it's not on your Auto list), Mend (it's not on your Auto list), Guardian Spirit (it's not on your Auto list), Catch Breath (it's not on your Auto list)
BUTTONS: [1] Back to town
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; press Menu; more"
```

```text
Call 28 of 85, run 2 of 40, about 0.2 hours played
That was all of it.
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Save for the boss | None | 1 of each | 2 of each | Auto drinks what you're carrying whenever it needs to. | Escape Scroll | Never | Under 15% | Under 25% | Once your Health drops under this, Auto reads an Escape Scroll the first moment nothing can see you, drinking Health Potions until then. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Hid ...("more" shows the rest)
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On (Mode)* [6] Careful (Mode) [7] Idle (Mode) [8] Off (Mode) [9] Off (Repeat) [10] On (Repeat)* [11] Never (Health Potion) [12] Under 25% (Health Potion) [13] Under 40% (Health Potion)* [14] Under 60% (Health Potion) [15] Never (Mana Potion) [16] Under 10% (Mana Potion) [17] Under 25% (Mana Potion) [18] Under 50% (Mana Potion)* [19] None (Save for the boss)* [20] 1 of each (Save for the boss) [21] 2 of each (Save for the boss) [22] Never (Escape Scroll) [23] Under 15% (Escape Scroll)* [24] Under 25% (Escape Scroll) [25] Off (Abilities) [26] On (Abilities)* [27] Choose abilities
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 9; press Choose abilities; more"
```

```text
Call 29 of 85, run 2 of 40, about 0.2 hours played
...den pocket (A pocket in your coat that nobody thinks to check).
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | On your bar | Iron Strike Warrior | Off | Arcane Blast Mage | Off | Mend Priest | Off | Guardian Spirit Priest | Off | Catch Breath Adventurer | Off | Not on your bar | Throw Rock Adventurer | Off | Bandage Adventurer | Off | Power Strike Adventurer | Off | War Cry Warrior | Off | Charge Warrior | Off | Cleave Warrior | Off | Blessing Priest | Off | Radiance Priest | Off | Consecrate Priest | Off | Magic Missile Mage | Off | Mana Shield Mage | Off | Starfall Mage | Off
BUTTONS: [1] Back [2] Done O [3] Off (Iron Strike) [4] Off (Arcane Blast) [5] Off (Mend) [6] Off (Guardian Spirit) [7] Off (Catch Breath) [8] Off (Throw Rock) [9] Off (Bandage) [10] Off (Power Strike) [11] Off (War Cry) [12] Off (Charge) [13] Off (Cleave) [14] Off (Blessing) [15] Off (Radiance) [16] Off (Consecrate) [17] Off (Magic Missile) [18] Off (Mana Shield) [19] Off (Starfall)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 3; press 4; press 5; press 6; press 7; press 8; press 9; press 10; press 11; press 12; press 13; press 14; press 15; press 16; press 17; press 18"
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 19; press Done O; key Escape; enter delve 161; idle"
```

```text
Call 30 of 85, run 2 of 40, about 0.2 hours played
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | On your bar | Iron Strike Warrior | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Mend Priest | ↑ | ↓ | On | Guardian Spirit Priest | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Not on your bar | Throw Rock Adventurer | On | Bandage Adventurer | On | Power Strike Adventurer | On | War Cry Warrior | On | Charge Warrior | On | Cleave Warrior | On | Blessing Priest | On | Radiance Priest | On | Consecrate Priest | On | Magic Missile Mage | On | Mana Shield Mage | On | Starfall Mage | Off
BUTTONS: [1] Back [2] Done O [3] ↓ (Iron Strike) [4] On (Iron Strike)* [5] ↑ (Arcane Blast) [6] ↓ (Arcane Blast) [7] On (Arcane Blast)* [8] ↑ (Mend) [9] ↓ (Mend) [10] On (Mend)* [11] ↑ (Guardian Spirit) [12] ↓ (Guardian Spirit) [13] On (Guardian Spirit)* [14] ↑ (Catch Breath) [15] On (Catch Breath)* [16] On (Throw Rock)* [17] On (Bandage)* [18] On (Power Strike)* [19] On (War Cry)* [20] On (Charge)* [21] On (Cleave)* [22] On (Blessing)* [23] On (Radiance)* [24] On (Consecrate)* [25] On (Magic Missile)* [26] On (Mana Shield)* [27] Off (Starfall)
```

```text
Call 31 of 85, run 3 of 40, about 0.4 hours played
You fell on floor 200 of the Delve (An Initiate got you), so the run is over: 882 kills in all.
You fell | Back to town | An Initiate got you | From floor 161 down to floor 200, which is level 100 | That's the deepest you've been. It was floor 183. | Kept 363,168 experience and 280 of 561 gold | Kept your best find: Storm Tome | Lost everything else you found since the last landing | Waiting for you past floor 190: Borrowed Staff | Already up in the bucket: 1,843 gold and 26 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | White Stag Bow | The Fence's Gloves | Gambler's Knucklebone | Hungering Edge | Borrowed Staff | Ashen Ring | Nameless Ring | Harrow Buckler | Chain Shirt of the Fox | Ring of Embers | Sharp Hand Axe | and 15 more | What did the work | Damage Arcane Blast 27%, Iron Strike 24%, Gear 17%, Your weapon 16%, Judgment 14% | Healing Mend 38%, Lifebond 37%, Potions 16%, Kills 4%, Gear 4% | Mana Getting hit 60%, Catch Breath 19%, Stairs 10%, Potions 6%, Arcane Feedback 5% | Hits taken by Guard 65%, you 35% | Hurt most by Ice Archer 20%, Crossbowman 19%, Initiate 12%
BUTTONS: [1] Back to town
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; enter delve 161; idle; say Baseline Warrior Priest Mage is on Auto now. Heads up: every ability starts Auto off on a trial save and my first two trips were all maul. Turning them on took a while to find, in Menu, Choose abilities."
```

```text
Call 32 of 85, run 4 of 40, about 0.6 hours played
You read an Escape Scroll, so the run is over: 696 kills in all.
Noted.
Back in town | Back to town | From floor 161 down to floor 201, which is level 101 | That's the deepest you've been. It was floor 200. | 696 kills · 366678 XP earned (kept) | Banked 2396 gold and brought home 27 items (see your cottage). | Lowest Health: 17 of 209 · 15 Health Potions and 1 Mana Potion used | A bog crow followed you home, took one sniff at the pet house and left. It needs mucking out. | An ember bat followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Ossuary Coat | The Duellist's Guard | Faithful Hand Axe | Storm Leather Cap | Crooked Tome | Pale Jerkin | Maul of the Fox | Bow of Vigor | Maul of Embers | Gilded Gloves | Maul of Precision | and 16 more | What did the work | Damage Iron Strike 24%, Arcane Blast 21%, Your weapon 20%, Gear 19%, Judgment 13% | Healing Mend 41%, Lifebond 30%, Potions 21%, Gear 4%, Kills 4% | Mana Getting hit 67%, Catch Breath 19%, Stairs 12%, Arcane Feedback 1%, Potions 1% | Hits taken by Guard 57%, you 43% | Hurt most by Crossbowman 31%, Bog Witch 13%, Storm Elemental 12%
BUTTONS: [1] Back to town
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; go Training hall; press Druid 85; press Priest; press Esotericist 85; press Mage; press Talents and builds; more; say Warrior Priest Mage: 200 and 201. Iron Strike Guard took about 60 percent of hits and Arcane Blast plus Judgment plus Ram and hedgehog gear all pulled weight. No passenger. It never ran dry either."
```

```text
Call 33 of 85, run 4 of 40, about 0.6 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Noted.
Training hall | Character level 92 | 1 talent point to spend | 44411 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 92 | Slot 1 | Warrior 88 | ✕ | Slot 2 | Priest 88 | ✕ | Slot 3 | Mage 88 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Mend | 4 mp | ✕ | 4 | Guardian Spirit | 7 mp | ✕ | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 3 Mend 4 mp | + Blessing 4 mp | 4 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 2 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 92 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Priest 88 [6] ✕ [7] Slot 3 Mage 88 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 5 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Iron Strike 4 mp [23] + War Cry 4 mp [24] + Charge 5 mp [25] + Cleave 5 mp [26] 3 Mend 4 mp [27] + Blessing 4 mp [28] 4 Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] + Magic Missile 3 mp [32] 2 Arcane Blast 7 mp [33] + Blink 4 mp [34] + Mana Shield 3 mp [35] + Starfall 14 mp
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Classes; press Druid 85; press Priest"
```

```text
Call 34 of 85, run 4 of 40, about 0.6 hours played
Training hall | Character level 92 | 1 talent point to spend | 44411 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 92 | Slot 1 | Warrior 88 | ✕ | Slot 2 | Priest 88 | ✕ | Slot 3 | Mage 88 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Classes | Adventurer 92POINTS | always | Warrior 88POINTS | slot 1 | Pyromancer 85 | Mage 88POINTS | slot 3 | Priest 88POINTS | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Priest out | Its talent points come back to you to spend again. | Priest 88 | 32,667 of 99,794 XP | Keeps you alive with heals, Guard, healing over time and a spirit that catches you when you fall. It has no damage of its own, so pair it with something that does. Spell power from any class makes its heals bigger. | Passive: Your abilities heal 20% more. | Stat growth | +3 mana | +1 spell power | Mend ON YOUR BAR 5 mana · no cooldown | Heal 20 Health, plus your spell power. | Heals 42 (20 base, +11 spell power, +35% healing) | Blessing 5 mana · 8 turn cooldown | Gain 8 Guard, plus your spell power. Guard takes hits before your Health does. | Guard 24 (8 base, +11 spell  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 92 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Priest 88 [6] ✕ [7] Slot 3 Mage 88 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Last run [13] Adventurer 92POINTS always [14] Warrior 88POINTS slot 1 [15] Pyromancer 85 [16] Mage 88POINTS slot 3 [17] Priest 88POINTS slot 2* [18] Druid 85 [19] Rogue 85 [20] Paladin 85 [21] Necromancer 85 [22] Esotericist 85 [23] Ranger 85 [24] Apothecary 85 [25] Take Priest out
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 18; press 26"
```

```text
Call 35 of 85, run 4 of 40, about 0.6 hours played
Training hall | Character level 92 | 13 talent points to spend | 44411 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 92 | Slot 1 | Warrior 88 | ✕ | Slot 2 | Druid 85 | ✕ | Slot 3 | Mage 88 | ✕ | Classes | Ability bar | Talents and builds 13 | Last run | Classes | Adventurer 92POINTS | always | Warrior 88POINTS | slot 1 | Pyromancer 85 | Mage 88POINTS | slot 3 | Priest 88 | Druid 85POINTS | slot 2 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Druid out | Druid 85 | 0 of 74,977 XP | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush to hide in. You bring it for one or two of those, not all of them. It suits anyone who fights from a distance. A Paladin wants to get hit, so the wolf only gets in the way. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +6 Health · next point at level 95 | +2 mana | +1 spell power | Entangle ON YOUR BAR 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can still shoot. | Call Wolf ON YOUR BAR 6 mana ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 92 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Druid 85 [6] ✕ [7] Slot 3 Mage 88 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 13 [12] Last run [13] Adventurer 92POINTS always [14] Warrior 88POINTS slot 1 [15] Pyromancer 85 [16] Mage 88POINTS slot 3 [17] Priest 88 [18] Druid 85POINTS slot 2* [19] Rogue 85 [20] Paladin 85 [21] Necromancer 85 [22] Esotericist 85 [23] Ranger 85 [24] Apothecary 85 [25] Take Druid out
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 22; press 27; press Ability bar; more"
```

```text
Call 36 of 85, run 4 of 40, about 0.6 hours played
... · 20 turn cooldown | A wolf comes to fight beside you for 12 turns, or until it dies. Enemies within 2 tiles of it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Wolf: 155 Health, bites for 14–28 | Thornskin 5 mana · 12 turn cooldown | For 6 turns, anything that hits you up close takes 3 damage, plus your spell power. | Thorns 14 (3 base, +11 spell power) | Overgrowth 6 mana · 15 turn cooldown | Brush grows over the open ground around you, 5x5, for 10 turns. Nobody can see through it, archers included, but anyone can walk through. | STILL TO COME | Grove Guardian from a quest
Training hall | Character level 92 | 25 talent points to spend | 44411 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 92 | Slot 1 | Warrior 88 | ✕ | Slot 2 | Druid 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 25 | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | Recollection | 2 mp | ✕ | 3 | Entangle | 3 mp | ✕ | 4 | Call Wolf | 6 mp | ✕ | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Druid | 3 Entangle 3 mp | 4 Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Esotericist | 2 Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 92 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Druid 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 25 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 5 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Iron Strike 4 mp [23] + War Cry 4 mp [24] + Charge 5 mp [25] + Cleave 5 mp [26] 3 Entangle 3 mp [27] 4 Call Wolf 6 mp [28] + Thornskin 5 mp [29] + Overgrowth 6 mp [30] 2 Recollection 2 mp [31] + Reprise 4 mp [32] + Litany 6 mp [33] + Forgotten Rite 10 mp
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 13; press Talents and builds; press Druid POINTS; more"
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Esotericist POINTS; more"
```

```text
Call 37 of 85, run 4 of 40, about 0.6 hours played
That was all of it.
Training hall | Character level 92 | 25 talent points to spend | 44411 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 92 | Slot 1 | Warrior 88 | ✕ | Slot 2 | Druid 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar 1 | Talents and builds 25 | Last run | Talents · 25 of 31 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Druid POINTS | Esotericist POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 92 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Druid 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar 1 [11] Talents and builds 25* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Druid POINTS* [17] Esotericist POINTS [18] + (Barkhide) [19] + (Wild Heart)
```

```text
Call 38 of 85, run 4 of 40, about 0.6 hours played
...Spend 9 more points above | Thicket | 0 / 3 | Overgrowth lasts 3 turns longer per rank. | + | − | Rootwise | 0 / 3 | Rooted enemies take 5% more damage from you per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Call Wolf comes back 3 turns sooner per rank. | + | − | Alpha | Milestone | Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Creeping Roots | 0 / 3 | Entangle's roots hold 1 turn longer per rank. | + | − | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Hidden Paths | Milestone | While you stand in Overgrowth, enemies that can't see you lose track of you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 92 | 25 talent points to spend | 44411 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 92 | Slot 1 | Warrior 88 | ✕ | Slot 2 | Druid 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar 1 | Talents and builds 25 | Last run | Talents · 25 of 31 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Druid POINTS | Esotericist POINTS | Esotericist tree · 0 points | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise covers your next two abili ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 92 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Druid 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar 1 [11] Talents and builds 25* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Druid POINTS [17] Esotericist POINTS* [18] + (Studious) [19] + (Obscure Lore)
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Druid POINTS; press + (Wild Heart); press + (Wild Heart); press + (Wild Heart); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); press + (Rootwise); press + (Rootwise); press + (Rootwise); press Esotericist POINTS; press + (Obscure Lore); press + (Obscure Lore); press + (Obscure Lore)"
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Insight); press + (Insight); press + (Insight); press + (Long Recall); press + (Long Recall); press + (Long Recall); press + (Refrain); press + (Refrain); press + (Refrain); press Ability bar"
```

```text
Call 39 of 85, run 4 of 40, about 0.6 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 92 | 11 talent points to spend | 44411 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 92 | Slot 1 | Warrior 88 | ✕ | Slot 2 | Druid 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar 1 | Talents and builds 11 | Last run | Talents · 11 of 31 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Druid POINTS | Esotericist POINTS | Esotericist tree · 2 points Reset | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 2 / 3 | +1 spell power per rank. (+2 spell power total) | + | − | Tier 2 | Spend 1 more point above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 4 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Repris ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 92 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Druid 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar 1 [11] Talents and builds 11* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Druid POINTS [17] Esotericist POINTS* [18] Reset [19] + (Studious) [20] + (Obscure Lore) [21] − (Obscure Lore)
```

```text
Call 40 of 85, run 4 of 40, about 0.6 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 92 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Druid 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar 1 [11] Talents and builds 11* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Druid POINTS [17] Esotericist POINTS* [18] Reset [19] + (Studious) [20] + (Obscure Lore) [21] − (Obscure Lore)
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Obscure Lore); press + (Insight); press + (Insight); press + (Insight); press + (Long Recall); press + (Long Recall); press + (Long Recall); press + (Refrain); press + (Refrain); press + (Refrain); press Ability bar; press + Forgotten Rite 10 mp; press 17"
```

```text
Call 41 of 85, run 4 of 40, about 0.6 hours played
Button 17 was "Esotericist POINTS" when you last looked, and it's "✕" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 92 | 1 talent point to spend | 44411 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 92 | Slot 1 | Warrior 88 | ✕ | Slot 2 | Druid 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Ability bar · 5 / 5 | 1 | Forgotten Rite | 10 mp | ✕ | 2 | Recollection | 2 mp | ✕ | 3 | Entangle | 3 mp | ✕ | 4 | Call Wolf | 6 mp | ✕ | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | + Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Druid | 3 Entangle 3 mp | 4 Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Esotericist | 2 Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | 1 Forgotten Rite 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Tabula Rasa comes free with it: Reprise also brings every recharging ability 3 turns closer.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 92 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Druid 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 5 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Iron Strike 4 mp [23] + War Cry 4 mp [24] + Charge 5 mp [25] + Cleave 5 mp [26] 3 Entangle 3 mp [27] 4 Call Wolf 6 mp [28] + Thornskin 5 mp [29] + Overgrowth 6 mp [30] 2 Recollection 2 mp [31] + Reprise 4 mp [32] + Litany 6 mp [33] 1 Forgotten Rite 10 mp
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 20; press + Iron Strike 4 mp; key Escape; wear Gravewarden's Hood; key Escape; press Menu; press Choose abilities"
```

```text
Call 42 of 85, run 4 of 40, about 0.6 hours played
You equip Gravewarden's Hood (level 87) instead of Ram's Brow.
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | With an Esotericist, it goes for attacks you haven't used lately before the ones you have. Heals keep their place. | On your bar | Entangle Druid | ↑ | ↓ | On | Call Wolf Druid | ↑ | ↓ | On | Iron Strike Warrior | ↑ | ↓ | On | Forgotten Rite Esotericist | ↑ | ↓ | On | Recollection Esotericist | ↑ | ↓ | On | Not on your bar | Throw Rock Adventurer | On | Bandage Adventurer | On | Catch Breath Adventurer | On | Power Strike Adventurer | On | War Cry Warrior | Off | Charge Warrior | On | Cleave Warrior | On | Thornskin Druid | Off | Overgrowth Druid | Off | Reprise Esotericist | Off | Litany Esotericist | Off
BUTTONS: [1] Back [2] Done O [3] ↓ (Entangle) [4] On (Entangle)* [5] ↑ (Call Wolf) [6] ↓ (Call Wolf) [7] On (Call Wolf)* [8] ↑ (Iron Strike) [9] ↓ (Iron Strike) [10] On (Iron Strike)* [11] ↑ (Forgotten Rite) [12] ↓ (Forgotten Rite) [13] On (Forgotten Rite)* [14] ↑ (Recollection) [15] On (Recollection)* [16] On (Throw Rock)* [17] On (Bandage)* [18] On (Catch Breath)* [19] On (Power Strike)* [20] Off (War Cry) [21] On (Charge)* [22] On (Cleave)* [23] Off (Thornskin) [24] Off (Overgrowth) [25] Off (Reprise) [26] Off (Litany)
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Done O; key Escape; enter delve 161; idle"
```

```text
Call 43 of 85, run 5 of 40, about 0.6 hours played
You fell on floor 170 of the Delve (A Storm Elemental got you), so the run is over: 162 kills in all.
You fell | Back to town | A Storm Elemental got you | From floor 161 down to floor 170, which is level 85 | Your deepest is floor 201. | Kept 11,757 experience and 221 of 443 gold | Kept your best find: Quiet Jerkin | Lost everything else you found | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | What did the work | Damage Recollection 38%, Gear 18%, Forgotten Rite 13%, Wolf 11%, Your weapon 11% | Healing Potions 63%, Gear 23%, Strangling Roots 15% | Mana Not repeating yourself 56%, Getting hit 33%, Stairs 8%, Potions 3% | Hits taken by you 39%, Wolf 38%, Guard 23% | Hurt most by Storm Warden 36%, Storm Elemental 30%, Initiate 20%
BUTTONS: [1] Back to town
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; go Training hall; press Ability bar; press + Bandage 3 mp; say Warrior Druid Esotericist fell on 170, thirty floors short. Wolf and roots are fine but nothing heals except potions. Trying Bandage instead of Forgotten Rite. Also new abilities arrive with Auto switched off, easy to miss; key Escape; enter delve 161; idle"
```

```text
Call 44 of 85, run 6 of 40, about 0.8 hours played
Noted.
You fell on floor 185 of the Delve (The Mire Mother got you), so the run is over: 454 kills in all.
You fell | Back to town | The Mire Mother got you | From floor 161 down to floor 185, which is level 93 | That's the deepest these classes have got together. | Kept 97,186 experience and 146 of 293 gold | Kept your best find: Greataxe of Embers | Lost everything else you found since the last landing | Already up in the bucket: 1,075 gold and 10 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Gloves of the Fox | Gallows Mace | Hand Axe of Embers | Harrow Chain Shirt | Old Hand Axe | Chain Shirt of the Mind | Ring of Embers | Buckler of the Fox | Staff of Precision | Chain Shirt of Embers | What did the work | Damage Recollection 40%, Gear 15%, Forgotten Rite 14%, Wolf 13%, Your weapon 8% | Healing Gear 54%, Potions 33%, Strangling Roots 9%, Stairs 3% | Mana Not repeating yourself 52%, Getting hit 39%, Stairs 6%, Potions 3% | Hits taken by Wolf 42%, you 31%, Guard 26% | Hurt most by Ash Cultist 22%, Storm Elemental 13%, Mire Mother 11%
BUTTONS: [1] Back to town
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; go Training hall; press Talents and builds; press Reset all; press Classes; press Mage 88"
```

```text
Call 45 of 85, run 6 of 40, about 0.8 hours played
Training hall | Character level 93 | 31 talent points to spend | 45853 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 93 | Slot 1 | Warrior 88 | ✕ | Slot 2 | Druid 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 31 | Last run | Classes | Adventurer 93POINTS | always | Warrior 88POINTS | slot 1 | Pyromancer 85 | Mage 88 | Priest 88 | Druid 85POINTS | slot 2 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85POINTS | slot 3 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Warrior | Druid | Esotericist | Mage 88 | 31,931 of 99,794 XP | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +2 spell power · next point at level 91 | +2 mana | Magic Missile Spell 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 4–6, plus your spell power | Arcane Blast Spell 7 mana · 2 turn cooldown | Goes off on an enemy up to 6 tiles away and hits everything in a 3x3 area. | Damage 5–8 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 93 [3] Slot 1 Warrior 88 [4] ✕ [5] Slot 2 Druid 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 31 [12] Last run [13] Adventurer 93POINTS always [14] Warrior 88POINTS slot 1 [15] Pyromancer 85 [16] Mage 88* [17] Priest 88 [18] Druid 85POINTS slot 2 [19] Rogue 85 [20] Paladin 85 [21] Necromancer 85 [22] Esotericist 85POINTS slot 3 [23] Ranger 85 [24] Apothecary 85 [25] Warrior [26] Druid [27] Esotericist
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 25; press 23; press 26; press Ability bar"
```

```text
Call 46 of 85, run 6 of 40, about 0.8 hours played
Training hall | Character level 93 | 31 talent points to spend | 45853 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 93 | Slot 1 | Mage 88 | ✕ | Slot 2 | Ranger 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 31 | Last run | Ability bar · 5 / 5 | 1 | Forgotten Rite | 10 mp | ✕ | 2 | Recollection | 2 mp | ✕ | 3 | Snare Trap | 3 mp | ✕ | 4 | Volley | 5 mp | ✕ | 5 | Aimed Shot | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Ranger | 5 Aimed Shot 2 mp | 3 Snare Trap 3 mp | 4 Volley 5 mp | + Disengage 3 mp | Esotericist | 2 Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | 1 Forgotten Rite 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 93 [3] Slot 1 Mage 88 [4] ✕ [5] Slot 2 Ranger 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 31 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Magic Missile 3 mp [23] + Arcane Blast 7 mp [24] + Blink 4 mp [25] + Mana Shield 3 mp [26] + Starfall 14 mp [27] 5 Aimed Shot 2 mp [28] 3 Snare Trap 3 mp [29] 4 Volley 5 mp [30] + Disengage 3 mp [31] 2 Recollection 2 mp [32] + Reprise 4 mp [33] + Litany 6 mp [34] 1 Forgotten Rite 10 mp
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + Arcane Blast 7 mp; press 3 Snare Trap 3 mp; press + Mana Shield 3 mp; press Talents and builds; press Ranger POINTS; more"
```

```text
Call 47 of 85, run 6 of 40, about 0.8 hours played
That was all of it.
Training hall | Character level 93 | 31 talent points to spend | 45853 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 93 | Slot 1 | Mage 88 | ✕ | Slot 2 | Ranger 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 31 | Last run | Talents · 31 of 31 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Ranger POINTS | Esotericist POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots what it hit ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 93 [3] Slot 1 Mage 88 [4] ✕ [5] Slot 2 Ranger 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 31* [12] Last run [13] Adventurer POINTS [14] Mage POINTS [15] Ranger POINTS* [16] Esotericist POINTS [17] + (Eagle Eye) [18] + (Steady Hand)
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); press + (Leathers); press + (Leathers); press + (Leathers); press + (Long Shot); press + (Long Shot); press + (Long Shot); press Esotericist POINTS; press + (Obscure Lore); press + (Obscure Lore); press + (Obscure Lore); press + (Insight); press + (Insight); press + (Insight)"
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Mage POINTS; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); press + (Wellspring); press + (Wellspring); press + (Wellspring); press + (Attunement); press + (Attunement); press + (Attunement)"
```

```text
Call 48 of 85, run 6 of 40, about 0.8 hours played
Training hall | Character level 93 | 16 talent points to spend | 45853 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 93 | Slot 1 | Mage 88 | ✕ | Slot 2 | Ranger 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 16 | Last run | Talents · 16 of 31 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Ranger POINTS | Esotericist POINTS | Esotericist tree · 6 points Reset | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Tier 2 | Insight | 3 / 3 | Fresh Mind gives 1 more mana per rank. (+3 mana total) | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Yours | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Yours | Reprise covers your next two abilities, not just one. | Fre ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 93 [3] Slot 1 Mage 88 [4] ✕ [5] Slot 2 Ranger 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 16* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Ranger POINTS [17] Esotericist POINTS* [18] Reset [19] + (Studious) [20] − (Insight) [21] + (Long Recall) [22] + (Palimpsest) [23] + (Refrain)
```

```text
Call 49 of 85, run 6 of 40, about 0.8 hours played
Training hall | Character level 93 | 1 talent point to spend | 45853 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 93 | Slot 1 | Mage 88 | ✕ | Slot 2 | Ranger 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 31 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Ranger POINTS | Esotericist POINTS | Mage tree · 15 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arc ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 93 [3] Slot 1 Mage 88 [4] ✕ [5] Slot 2 Ranger 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Ranger POINTS [17] Esotericist POINTS [18] Reset [19] + (Focus) [20] + (Blastcraft) [21] + (Long Blink) [22] + (Far Blink) [23] − (Attunement) [24] + (Thrift) [25] + (Volatile) [26] + (Resonance)
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "key Escape; wear White Stag Bow; key Escape; press Menu; press Choose abilities"
```

```text
Call 50 of 85, run 6 of 40, about 0.8 hours played
You equip White Stag Bow (level 97) instead of Gravel Choir.
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | With an Esotericist, it goes for attacks you haven't used lately before the ones you have. Heals keep their place. | On your bar | Forgotten Rite Esotericist | ↑ | ↓ | On | Volley Ranger | ↑ | ↓ | On | Recollection Esotericist | ↑ | ↓ | On | Aimed Shot Ranger | ↑ | ↓ | On | Mana Shield Mage | ↑ | ↓ | On | Not on your bar | Throw Rock Adventurer | On | Bandage Adventurer | On | Catch Breath Adventurer | On | Power Strike Adventurer | On | Magic Missile Mage | On | Arcane Blast Mage | On | Starfall Mage | Off | Snare Trap Ranger | On | Disengage Ranger | Off | Reprise Esotericist | Off | Litany Esotericist | Off
BUTTONS: [1] Back [2] Done O [3] ↓ (Forgotten Rite) [4] On (Forgotten Rite)* [5] ↑ (Volley) [6] ↓ (Volley) [7] On (Volley)* [8] ↑ (Recollection) [9] ↓ (Recollection) [10] On (Recollection)* [11] ↑ (Aimed Shot) [12] ↓ (Aimed Shot) [13] On (Aimed Shot)* [14] ↑ (Mana Shield) [15] On (Mana Shield)* [16] On (Throw Rock)* [17] On (Bandage)* [18] On (Catch Breath)* [19] On (Power Strike)* [20] On (Magic Missile)* [21] On (Arcane Blast)* [22] Off (Starfall) [23] On (Snare Trap)* [24] Off (Disengage) [25] Off (Reprise) [26] Off (Litany)
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Done O; key Escape; enter delve 161; idle"
```

```text
Call 51 of 85, run 7 of 40, about 0.9 hours played
You fell on floor 200 of the Delve (A Fallen Knight got you), so the run is over: 812 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 161 down to floor 200, which is level 100 | Your deepest is floor 201. | Kept 413,480 experience and 351 of 702 gold | Kept your best find: Bright Maul | Lost everything else you found since the last landing | Already up in the bucket: 1,571 gold and 16 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Bloodmoss Jerkin | Grim Boots | Widow's Short Sword | Jerkin of Embers | Maul of the Mind | Staff of Embers | Short Sword of Vigor | Sharp Mace | Amulet of Precision | Sharp Hand Axe | Ring of Vigor | and 5 more | What did the work | Damage Volley 32%, Forgotten Rite 23%, Your weapon 18%, Recollection 15%, Aimed Shot 8% | Healing Gear 59%, Potions 31%, Stairs 10% | Mana Not repeating yourself 81%, Stairs 11%, Arcane Feedback 5%, Potions 4% | Hits taken by you 56%, Mana Shield 44% | Hurt most by Siege Archer 37%, Fallen Knight 19%, Ash Cultist 15%
BUTTONS: [1] Back to town
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; say Mage Ranger Esotericist hit 200, level with the standard. Volley and Forgotten Rite did the work and Fresh Mind paid for everything, never dry. Nothing healed but gear and potions, so Fallen Knight and siege archers got me; go Training hall; press Talents and builds; press Reset all; press Classes; press 14; press 26; press 20; press 27; press Ability bar"
```

```text
Call 52 of 85, run 7 of 40, about 0.9 hours played
Noted.
Training hall | Character level 94 | 31 talent points to spend | 47775 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 94 | Slot 1 | Mage 89 | ✕ | Slot 2 | Warrior 88 | ✕ | Slot 3 | Paladin 85 | ✕ | Classes | Ability bar | Talents and builds 31 | Last run | Ability bar · 5 / 5 | 1 | Shield Slam | 4 mp | ✕ | 2 | Holy Wrath | 7 mp | ✕ | 3 | Mana Shield | 3 mp | ✕ | 4 | Holy Strike | 3 mp | ✕ | 5 | Lay on Hands | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | 3 Mana Shield 3 mp | + Starfall 14 mp | Warrior | + Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Paladin | 4 Holy Strike 3 mp | 5 Lay on Hands 6 mp | 1 Shield Slam 4 mp | 2 Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 94 [3] Slot 1 Mage 89 [4] ✕ [5] Slot 2 Warrior 88 [6] ✕ [7] Slot 3 Paladin 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 31 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Magic Missile 3 mp [23] + Arcane Blast 7 mp [24] + Blink 4 mp [25] 3 Mana Shield 3 mp [26] + Starfall 14 mp [27] + Iron Strike 4 mp [28] + War Cry 4 mp [29] + Charge 5 mp [30] + Cleave 5 mp [31] 4 Holy Strike 3 mp [32] 5 Lay on Hands 6 mp [33] 1 Shield Slam 4 mp [34] 2 Holy Wrath 7 mp
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 1 Shield Slam 4 mp; press 3 Mana Shield 3 mp; press + Arcane Blast 7 mp; press + Iron Strike 4 mp; press Talents and builds; press Warrior POINTS; press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press Paladin POINTS; more"
```

```text
Call 53 of 85, run 7 of 40, about 0.9 hours played
That was all of it.
Training hall | Character level 94 | 25 talent points to spend | 47775 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 94 | Slot 1 | Mage 89 | ✕ | Slot 2 | Warrior 88 | ✕ | Slot 3 | Paladin 85 | ✕ | Classes | Ability bar | Talents and builds 25 | Last run | Talents · 25 of 31 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Warrior POINTS | Paladin POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Re ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 94 [3] Slot 1 Mage 89 [4] ✕ [5] Slot 2 Warrior 88 [6] ✕ [7] Slot 3 Paladin 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 25* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Warrior POINTS [17] Paladin POINTS* [18] + (Fortitude) [19] + (Righteous)
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Mage POINTS; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves)"
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); press + (Wellspring); press + (Wellspring); press + (Wellspring); key Escape; wear Gravel Choir; wear Ram's Brow; key Escape; press Menu; press Choose abilities"
```

```text
Call 54 of 85, run 7 of 40, about 0.9 hours played
Training hall | Character level 94 | 10 talent points to spend | 47775 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 94 | Slot 1 | Mage 89 | ✕ | Slot 2 | Warrior 88 | ✕ | Slot 3 | Paladin 85 | ✕ | Classes | Ability bar | Talents and builds 10 | Last run | Talents · 10 of 31 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Warrior POINTS | Paladin POINTS | Mage tree · 3 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 94 [3] Slot 1 Mage 89 [4] ✕ [5] Slot 2 Warrior 88 [6] ✕ [7] Slot 3 Paladin 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 10* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Warrior POINTS [17] Paladin POINTS [18] Reset [19] + (Focus) [20] − (Deep Reserves) [21] + (Arcane Mind) [22] + (Blastcraft)
```

```text
Call 55 of 85, run 7 of 40, about 0.9 hours played
You equip Gravel Choir (level 86) instead of White Stag Bow.
You equip Ram's Brow (level 86) instead of Gravewarden's Hood. You have another Ram's Brow at level 86: say the level to pick that one.
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | On your bar | Lay on Hands Paladin | ↑ | ↓ | On | Iron Strike Warrior | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Holy Wrath Paladin | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On | Not on your bar | Throw Rock Adventurer | On | Bandage Adventurer | On | Catch Breath Adventurer | On | Power Strike Adventurer | On | Magic Missile Mage | On | Mana Shield Mage | On | Starfall Mage | Off | War Cry Warrior | Off | Charge Warrior | On | Cleave Warrior | On | Shield Slam Paladin | On
BUTTONS: [1] Back [2] Done O [3] ↓ (Lay on Hands) [4] On (Lay on Hands)* [5] ↑ (Iron Strike) [6] ↓ (Iron Strike) [7] On (Iron Strike)* [8] ↑ (Arcane Blast) [9] ↓ (Arcane Blast) [10] On (Arcane Blast)* [11] ↑ (Holy Wrath) [12] ↓ (Holy Wrath) [13] On (Holy Wrath)* [14] ↑ (Holy Strike) [15] On (Holy Strike)* [16] On (Throw Rock)* [17] On (Bandage)* [18] On (Catch Breath)* [19] On (Power Strike)* [20] On (Magic Missile)* [21] On (Mana Shield)* [22] Off (Starfall) [23] Off (War Cry) [24] On (Charge)* [25] On (Cleave)* [26] On (Shield Slam)*
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Done O; key Escape; enter delve 161; idle"
```

```text
Call 56 of 85, run 8 of 40, about 1.2 hours played
You fell on floor 211 of the Delve (A Siege Archer got you), so the run is over: 986 kills in all.
You fell | Back to town | A Siege Archer got you | From floor 161 down to floor 211, which is level 106 | That's the deepest you've been. It was floor 201. | Kept 495,618 experience and 12 of 24 gold | Lost everything else you found since the last landing | Waiting for you past floor 210: Gallows Bow | Already up in the bucket: 2,953 gold and 35 items | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | The Captain's Tricorn | Heartrot Seed | Mudlark Waders | Storm Boots | Storm Ring | Gallows Bow | Bright Gloves | Hunter's Bow | Ashen Staff | Widow's Hand Axe | Stubborn Maul | and 24 more | What did the work | Damage Holy Strike 24%, Arcane Blast 16%, Iron Strike 15%, Your weapon 15%, Gear 15% | Healing Holy Strike 43%, Lay on Hands 27%, Gear 14%, Potions 10%, Stairs 6% | Mana Getting hit 66%, Stairs 16%, Lay on Hands 11%, Potions 5%, Arcane Feedback 2% | Hits taken by Guard 70%, you 30% | Hurt most by Crossbowman 28%, Ash Cultist 11%, Siege Archer 9%
BUTTONS: [1] Back to town
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; say Warrior Mage Paladin: 211, best yet. Holy Strike did damage and healing at once, Guard ate 70 percent, Arcane Blast cleared packs. Nobody was a passenger. Crossbows were the only trouble.; go Training hall; press Talents and builds; press Reset all; press Classes; press 18; press 25; press 15; press 26; press 21; press 27; press Ability bar"
```

```text
Call 57 of 85, run 8 of 40, about 1.2 hours played
Noted.
Training hall | Character level 95 | 32 talent points to spend | 50740 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Druid 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds 32 | Last run | Ability bar · 5 / 5 | 1 | Firebolt | 3 mp | ✕ | 2 | Corpse Explosion | 4 mp | ✕ | 3 | Fireball | 8 mp | ✕ | 4 | Raise Dead | 4 mp | ✕ | 5 | Bone Spear | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Druid | + Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Pyromancer | 1 Firebolt 3 mp | 3 Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Necromancer | 4 Raise Dead 4 mp | 5 Bone Spear 3 mp | 2 Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Druid 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 32 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Entangle 3 mp [23] + Call Wolf 6 mp [24] + Thornskin 5 mp [25] + Overgrowth 6 mp [26] 1 Firebolt 3 mp [27] 3 Fireball 8 mp [28] + Wildfire 6 mp [29] + Flashfire 8 mp [30] 4 Raise Dead 4 mp [31] 5 Bone Spear 3 mp [32] 2 Corpse Explosion 4 mp [33] + Army of the Dead 10 mp
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 5 Bone Spear 3 mp; press + Call Wolf 6 mp; press Talents and builds; press Necromancer POINTS; more"
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Pyromancer POINTS; more"
```

```text
Call 58 of 85, run 8 of 40, about 1.2 hours played
That was all of it.
Training hall | Character level 95 | 32 talent points to spend | 50740 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Druid 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds 32 | Last run | Talents · 32 of 32 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Necromancer POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart, it burs ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Druid 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 32* [12] Last run [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS [16] Necromancer POINTS* [17] + (Dark Pact) [18] + (Grave Dust)
```

```text
Call 59 of 85, run 8 of 40, about 1.2 hours played
...ts for 4 damage, plus your spell power, on every enemy next to it. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Volatile | 0 / 3 | Corpse Explosion does 2 more damage per rank. | + | − | Shallow Graves | 0 / 3 | Corpses last 5 turns longer per rank. | + | − | Bone Archers | Milestone | Your Skeletons shoot at enemies up to 4 tiles away when nothing's next to them. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Sharpened Bone | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Rabble | 0 / 3 | Army of the Dead lasts 3 turns longer per rank. | + | − | Grim Harvest | Milestone | Corpse Explosion heals you 2 for each enemy it hits. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Deathly | 0 / 3 | +5% spell damage per rank. | + | − | Unliving | 0 / 3 | +4 max Health and +2 max mana per rank. | + | − | Bone Prison | Milestone | Bone Spear Roots everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Necromancer level 100, and the Necromancer's capstone trial | Lord of the Dead | Milestone | Capstone. Your summons add your spell power to every hit, and Skeletons from Raise Dead stay until they die. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 95 | 32 talent points to spend | 50740 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Druid 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds 32 | Last run | Talents · 32 of 32 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Necromancer POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Druid 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 32* [12] Last run [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS* [16] Necromancer POINTS [17] + (Kindling) [18] + (Hot Hands)
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Kindling); press + (Kindling); press + (Kindling); press + (Pyre); press + (Pyre); press + (Pyre); press + (Searing); press + (Searing); press + (Searing); press Necromancer POINTS; press + (Grave Dust); press + (Grave Dust); press + (Grave Dust); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sturdy Bones)"
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Sharp Bones); press + (Sharp Bones); press + (Sharp Bones); press Druid POINTS; press + (Wild Heart); press + (Wild Heart); press + (Wild Heart); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); press + (Thicket); press + (Thicket); press + (Thicket)"
```

```text
Call 60 of 85, run 8 of 40, about 1.2 hours played
Training hall | Character level 95 | 17 talent points to spend | 50740 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Druid 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds 17 | Last run | Talents · 17 of 32 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Necromancer POINTS | Necromancer tree · 6 points Reset | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 3 / 3 | +3 max mana per rank. (+9 max mana total) | + | − | Tier 2 | Sturdy Bones | 3 / 3 | Your Skeletons have 30% more Health per rank. (90% more total) | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Yours | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Yours | When one of your Skeletons falls apart, it bursts for 4 da ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Druid 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 17* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Pyromancer POINTS [17] Necromancer POINTS* [18] Reset [19] + (Dark Pact) [20] − (Sturdy Bones) [21] + (Soul Harvest) [22] + (Sharp Bones) [23] + (Splinter)
```

```text
Call 61 of 85, run 8 of 40, about 1.2 hours played
Training hall | Character level 95 | 2 talent points to spend | 50740 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Druid 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Talents · 2 of 32 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Necromancer POINTS | Druid tree · 12 points Reset | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Tier 2 | Thick Fur | 3 / 3 | Your wolf has 50% more Health per rank. (150% more total) | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Yours | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Sharp Fangs | 3 / 3 | Your wolf bites 20% harder per rank. (60% harder total) | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Yours | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Druid 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS* [16] Pyromancer POINTS [17] Necromancer POINTS [18] Reset [19] + (Barkhide) [20] + (Wild Stride) [21] + (Briars) [22] − (Thicket) [23] + (Rootwise) [24] + (Calloused) [25] + (Quick Call)
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "key Escape; wear Gravewarden's Hood; items"
```

```text
Call 62 of 85, run 8 of 40, about 1.2 hours played
You equip Gravewarden's Hood (level 87) instead of Ram's Brow.
ON YOU: [weapon] Gravel Choir (unique, level 86, weapon): 14–41 damage, two-handed, Every weapon hit carries on into another enemy next to you, for half, +3 weapon damage, +21 Health, It hums when it swings, and hums lower when it hits two at once. | [helmet] Gravewarden's Hood (unique, level 87, helmet): Heal 9 Health each time you kill something, +11% XP earned, +26 Health, +3 armor, It smells of turned earth and lamp oil, and the dead never argue with it. | [chest] Hedgehog Hauberk (unique, level 86, chest): Anything that hits you up close takes 24 damage, +12 armor, +24 Health, Mail with spikes riveted on every ring. Hugs are out of the question. | [gloves] Proud Gloves (rare, level 86, gloves): +6% crit chance, +7 mana, +3 weapon damage | [boots] Lucky Boots (rare, level 88, boots): +2% dodge, +7 mana, +21 Health, +5 armor | [ring] Leech Ring (unique, level 88, ring): Everything you hit, weapon or spell, heals you for 5% of the damage, +25 Health, +4% crit chance, A coiled silver leech, biting its own tail. It's fine. It's fed. | [amulet] Heart of the Hollow (unique, level 85, amulet): Crits do 35% more damage, Your hits do 25% more damage to enemies under 30% Health, +4% crit chance, +24 Health, It came out of the deepest dark anyone's been to, and it's still beating. | [ring2] Harvest Ring (rare, level 86, ring): +4% crit chance, +7 mana, +4 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Ossuary Coat (unique, level 102, chest): Gain 20 Guard each time you kill something, +16 armor, +28 Health, Every plate is a shoulder blade. Every one of them belonged to someone stubborn. {if equipped: +4 Health, +4 armor} | ▲ Midnight Ring (rare, level 88, ring): +4% crit chance, +4 spell power, +21 Health {if equipped: +21 Health, -7 mana} | ▲ Saint Ursel's Rod (unique, level 86, weapon): 3–5 damage, two-handed, Gain 14 Guard each time you kill something, +30% spell damage, +17 Health, +5 armor, +7 spell power, +2 mana each time you kill something, Saint Ursel believed in a good defence. Mostly other people's. {if equipped: -26.5 damage, -4 Health, +5 armor, +7 spell power} | ▲ Ram's Brow (unique, level 86, helmet): Your weapon hits do extra damage, 30% of your armor, +7 armor, +24 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. {if equipped: -2 Health, +4 armor} | ▲ Wayward Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +4 spell power, +21 Health {if equipped: +21 Health, -7 mana, +4 spell power} | Short Sword of the Fox (magic, level 105, weapon): 16–24 damage, +5% dodge {if equipped: -10.5 damage, -21 Health} | Storm Boots (rare, level 105, boots): +2% dodge, +24 Health, +31% chance of magic or better gear {if equipped: +3 Health, -5 armor, -7 mana, -6 % of a monster hit turned away} | Buckler of Vigor (magic, level 105, offhand): +6 armor, +24 Health {if equipped: -26.5 damage, +3 Health, +6 armor} | Storm Ring (rare, level 105, ring): +5% crit chance, +8 mana {if equipped: +1 mana, -4 spell power} | Greataxe of the Mind (magic, level 105, weapon): 16–49 damage, two-handed, +8 mana {if equipped: +2 damage, -21 Health, +8 mana} | Greataxe of Precision (magic, level 105, weapon): 16–49 damage, two-handed, +5% crit chance {if equipped: +2 damage, -21 Health} | The Duellist's Guard (unique, level 102, offhand): When you dodge an attack up close, hit back for 24, Your hits do 25% more damage while there's no more than one enemy next to you, +9% dodge, +12 Health, +6 armor, Polished to a mirror, so they can watch themselves miss. {if equipped: -26.5 damage, -9 Health, +6 armor} | Chain Shirt of the Fox (magic, level 102, chest): +8 armor, +5% dodge {if equipped: -24 Health, -4 armor, -5 % of a monster hit turned away} | Bright Gloves (rare, level 102, gloves): +2% crit chance, +3 weapon damage, +30% gold found, +5 spell power {if equipped: -7 mana, +5 spell power} | Amulet of Fortune (magic, level 97, amulet): +29% chance of magic or better gear {if equipped: -24 Health} | Storm Leather Cap (rare, level 96, helmet): +11 Health, +7 mana, +6 armor, +4% crit chance {if equipped: -15 Health, +3 armor, +7 mana} | Amulet of Precision (magic, level 92, amulet): +4% crit chance {if equipped: -24 Health} | Mudlark Waders (unique, level 91, boots): +23% gold found, +31% chance of magic or better gear, +22 Health, +2% dodge, They leak, but somehow only coins ever get in. {if equipped: +1 Health, -5 armor, -7 mana, -6 % of a monster hit turned away} (and 278 more, lower level)
Millbrook | Biscuit | 50740 gold | Character level 95 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 288 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 65

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "wear Saint Ursel's Rod; wear Ossuary Coat; key Escape; press Menu; press Choose abilities"
```

```text
Call 63 of 85, run 8 of 40, about 1.2 hours played
You equip Saint Ursel's Rod (level 86) instead of Gravel Choir.
You equip Ossuary Coat (level 102) instead of Hedgehog Hauberk.
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | On your bar | Call Wolf Druid | ↑ | ↓ | On | Raise Dead Necromancer | ↑ | ↓ | On | Fireball Pyromancer | ↑ | ↓ | On | Corpse Explosion Necromancer | ↑ | ↓ | On | Firebolt Pyromancer | ↑ | ↓ | On | Not on your bar | Throw Rock Adventurer | On | Bandage Adventurer | On | Catch Breath Adventurer | On | Power Strike Adventurer | On | Entangle Druid | On | Thornskin Druid | Off | Overgrowth Druid | Off | Wildfire Pyromancer | Off | Flashfire Pyromancer | Off | Bone Spear Necromancer | On | Army of the Dead Necromancer | Off
BUTTONS: [1] Back [2] Done O [3] ↓ (Call Wolf) [4] On (Call Wolf)* [5] ↑ (Raise Dead) [6] ↓ (Raise Dead) [7] On (Raise Dead)* [8] ↑ (Fireball) [9] ↓ (Fireball) [10] On (Fireball)* [11] ↑ (Corpse Explosion) [12] ↓ (Corpse Explosion) [13] On (Corpse Explosion)* [14] ↑ (Firebolt) [15] On (Firebolt)* [16] On (Throw Rock)* [17] On (Bandage)* [18] On (Catch Breath)* [19] On (Power Strike)* [20] On (Entangle)* [21] Off (Thornskin) [22] Off (Overgrowth) [23] Off (Wildfire) [24] Off (Flashfire) [25] On (Bone Spear)* [26] Off (Army of the Dead)
```

### 66

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Done O; key Escape; enter delve 161; idle"
```

```text
Call 64 of 85, run 9 of 40, about 1.3 hours played
You fell on floor 178 of the Delve (A Slag Golem got you), so the run is over: 394 kills in all.
You fell | Back to town | A Slag Golem got you | From floor 161 down to floor 178, which is level 89 | Your deepest is floor 211. | Kept 21,055 experience and 215 of 430 gold | Kept your best find: Sharp Short Sword | Lost everything else you found since the last landing | Already up in the bucket: 472 gold and 4 items | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Sharp Maul | Bow of the Mind | Bow of Precision | Spiteful Jerkin | What did the work | Damage Skeleton 31%, Fireball 25%, Firebolt 19%, Your weapon 12%, Wolf 7% | Healing Potions 55%, Gear 32%, Stairs 13% | Mana Kills 83%, Stairs 13%, Potions 2%, Fire Eater 2% | Hits taken by you 41%, Guard 39%, Wolf 10%, Skeleton 10% | Hurt most by Forgemaster 23%, Ash Cultist 23%, Rat 21%
BUTTONS: [1] Back to town
```

### 67

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; enter delve 161; idle; say Druid Pyromancer Necromancer first go fell on 178. Three casters-and-pets, little to stop hits, only potions and gear heal. Saint Ursel's Rod is the reason it can cast at all, mana from kills was 83 percent. Running it again."
```

```text
Call 65 of 85, run 10 of 40, about 1.3 hours played
You fell on floor 178 of the Delve (A Goblin got you), so the run is over: 345 kills in all.
Noted.
You fell | Back to town | A Goblin got you | From floor 161 down to floor 178, which is level 89 | Your deepest is floor 211. | Kept 30,251 experience and 220 of 440 gold | Kept your best find: Bitter Jerkin | Lost everything else you found since the last landing | Already up in the bucket: 447 gold and 5 items | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Sharp Greataxe | Chain Shirt of the Fox | Short Sword of the Mind | Jerkin of the Fox | Gloves of Embers | What did the work | Damage Skeleton 33%, Firebolt 27%, Fireball 20%, Wolf 8%, Your weapon 7% | Healing Potions 81%, Gear 16%, Stairs 3% | Mana Kills 80%, Stairs 14%, Potions 5%, Fire Eater 1% | Hits taken by Guard 42%, you 33%, Wolf 17%, Skeleton 9% | Hurt most by Goblin 57%, Rat 31%, Animated Armor 4%
BUTTONS: [1] Back to town
```

### 68

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; go Training hall; press Talents and builds; press Reset all; press Classes; press 16; press 25; press 24; press 26; press Ability bar"
```

```text
Call 66 of 85, run 10 of 40, about 1.3 hours played
Training hall | Character level 95 | 32 talent points to spend | 52094 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Mage 91 | ✕ | Slot 2 | Apothecary 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds 32 | Last run | Ability bar · 5 / 5 | 1 | Field Brew | 6 mp | ✕ | 2 | Corpse Explosion | 4 mp | ✕ | 3 | Acid Flask | 6 mp | ✕ | 4 | Raise Dead | 4 mp | ✕ | 5 | Salve | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Apothecary | 5 Salve 4 mp | 1 Field Brew 6 mp | 3 Acid Flask 6 mp | + Panacea 8 mp | Necromancer | 4 Raise Dead 4 mp | + Bone Spear 3 mp | 2 Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Mage 91 [4] ✕ [5] Slot 2 Apothecary 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 32 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Magic Missile 3 mp [23] + Arcane Blast 7 mp [24] + Blink 4 mp [25] + Mana Shield 3 mp [26] + Starfall 14 mp [27] 5 Salve 4 mp [28] 1 Field Brew 6 mp [29] 3 Acid Flask 6 mp [30] + Panacea 8 mp [31] 4 Raise Dead 4 mp [32] + Bone Spear 3 mp [33] 2 Corpse Explosion 4 mp [34] + Army of the Dead 10 mp
```

### 69

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 1 Field Brew 6 mp; press + Arcane Blast 7 mp; press Talents and builds; press Apothecary POINTS; more"
```

```text
Call 67 of 85, run 10 of 40, about 1.3 hours played
That was all of it.
Training hall | Character level 95 | 32 talent points to spend | 52094 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Mage 91 | ✕ | Slot 2 | Apothecary 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds 32 | Last run | Talents · 32 of 32 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Apothecary POINTS | Necromancer POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Spend 9 more poi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Mage 91 [4] ✕ [5] Slot 2 Apothecary 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 32* [12] Last run [13] Adventurer POINTS [14] Mage POINTS [15] Apothecary POINTS* [16] Necromancer POINTS [17] + (Herbalism) [18] + (Hardy)
```

### 70

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Herbalism); press + (Herbalism); press + (Herbalism); press + (Potent); press + (Potent); press + (Potent); press + (Volatile); press + (Volatile); press Mage POINTS; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind)"
```

### 71

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Studious); press + (Studious); press + (Studious); press + (Wellspring); press + (Wellspring); press + (Wellspring); press Necromancer POINTS; press + (Grave Dust); press + (Grave Dust); press + (Grave Dust); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sharp Bones); press + (Sharp Bones); press + (Sharp Bones)"
```

### 72

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press + (Soul Harvest); press + (Soul Harvest); press + (Soul Harvest); key Escape; press Menu; press Choose abilities"
```

```text
Call 68 of 85, run 10 of 40, about 1.3 hours played
Training hall | Character level 95 | 18 talent points to spend | 52094 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Mage 91 | ✕ | Slot 2 | Apothecary 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 32 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Apothecary POINTS | Necromancer POINTS | Mage tree · 6 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Mage 91 [4] ✕ [5] Slot 2 Apothecary 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Apothecary POINTS [17] Necromancer POINTS [18] Reset [19] + (Focus) [20] − (Arcane Mind) [21] + (Blastcraft) [22] + (Studious) [23] + (Long Blink)
```

```text
Call 69 of 85, run 10 of 40, about 1.3 hours played
Training hall | Character level 95 | 3 talent points to spend | 52094 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Mage 91 | ✕ | Slot 2 | Apothecary 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 32 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Apothecary POINTS | Necromancer POINTS | Necromancer tree · 9 points Reset | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 3 / 3 | +3 max mana per rank. (+9 max mana total) | + | − | Tier 2 | Sturdy Bones | 3 / 3 | Your Skeletons have 30% more Health per rank. (90% more total) | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Yours | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Sharp Bones | 3 / 3 | Your Skeletons hit 20% harder per rank. (60% harder total) | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Yours | When one of your Skeletons falls apart, it b ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Mage 91 [4] ✕ [5] Slot 2 Apothecary 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Apothecary POINTS [17] Necromancer POINTS* [18] Reset [19] + (Dark Pact) [20] + (Soul Harvest) [21] − (Sharp Bones) [22] + (Splinter) [23] + (Volatile) [24] + (Shallow Graves)
```

```text
Call 70 of 85, run 10 of 40, about 1.3 hours played
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | On your bar | Salve Apothecary | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Raise Dead Necromancer | ↑ | ↓ | On | Corpse Explosion Necromancer | ↑ | ↓ | On | Acid Flask Apothecary | ↑ | ↓ | On | Not on your bar | Throw Rock Adventurer | On | Bandage Adventurer | On | Catch Breath Adventurer | On | Power Strike Adventurer | On | Magic Missile Mage | On | Mana Shield Mage | On | Starfall Mage | Off | Field Brew Apothecary | On | Panacea Apothecary | Off | Bone Spear Necromancer | On | Army of the Dead Necromancer | Off
BUTTONS: [1] Back [2] Done O [3] ↓ (Salve) [4] On (Salve)* [5] ↑ (Arcane Blast) [6] ↓ (Arcane Blast) [7] On (Arcane Blast)* [8] ↑ (Raise Dead) [9] ↓ (Raise Dead) [10] On (Raise Dead)* [11] ↑ (Corpse Explosion) [12] ↓ (Corpse Explosion) [13] On (Corpse Explosion)* [14] ↑ (Acid Flask) [15] On (Acid Flask)* [16] On (Throw Rock)* [17] On (Bandage)* [18] On (Catch Breath)* [19] On (Power Strike)* [20] On (Magic Missile)* [21] On (Mana Shield)* [22] Off (Starfall) [23] On (Field Brew)* [24] Off (Panacea) [25] On (Bone Spear)* [26] Off (Army of the Dead)
```

### 73

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Done O; key Escape; enter delve 161; idle"
```

```text
Call 71 of 85, run 11 of 40, about 1.4 hours played
You fell on floor 176 of the Delve (A Storm Elemental got you), so the run is over: 305 kills in all.
You fell | Back to town | A Storm Elemental got you | From floor 161 down to floor 176, which is level 88 | Your deepest is floor 211. | Kept 29,181 experience and 146 of 293 gold | Kept your best find: Mire Mother's Locket | Lost everything else you found since the last landing | Already up in the bucket: 501 gold and 7 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Staff of Precision | Gloves of Embers | Honest Amulet | Chain Shirt | Sharp Maul | Sharp Hand Axe | Buckler of Embers | What did the work | Damage Your weapon 54%, Arcane Blast 22%, Skeleton 17%, Acid Flask 4%, Spell Echo 3% | Healing Potions 54%, Salve 20%, Gear 20%, Kills 4%, Stairs 2% | Mana Kills 71%, Stairs 21%, Arcane Feedback 8% | Hits taken by Guard 53%, you 41%, Skeleton 6% | Hurt most by Storm Elemental 86%, Drowned 4%, Crossbowman 4% | Never used Corpse Explosion (not enough mana)
BUTTONS: [1] Back to town
```

### 74

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; say Mage Necromancer Apothecary fell on 176. Out of mana, Corpse Explosion never fired and my stick did 54 percent. Swapping Acid Flask and Arcane Blast for cheap Magic Missile and Bone Spear; go Training hall; press Ability bar"
```

```text
Call 72 of 85, run 11 of 40, about 1.4 hours played
Noted.
Training hall | Character level 95 | 52741 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 95 | Slot 1 | Mage 91 | ✕ | Slot 2 | Apothecary 85 | ✕ | Slot 3 | Necromancer 85 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Arcane Blast | 7 mp | ✕ | 2 | Corpse Explosion | 4 mp | ✕ | 3 | Acid Flask | 6 mp | ✕ | 4 | Raise Dead | 4 mp | ✕ | 5 | Salve | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | 1 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Apothecary | 5 Salve 4 mp | + Field Brew 6 mp | 3 Acid Flask 6 mp | + Panacea 8 mp | Necromancer | 4 Raise Dead 4 mp | + Bone Spear 3 mp | 2 Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 95 [3] Slot 1 Mage 91 [4] ✕ [5] Slot 2 Apothecary 85 [6] ✕ [7] Slot 3 Necromancer 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Magic Missile 3 mp [23] 1 Arcane Blast 7 mp [24] + Blink 4 mp [25] + Mana Shield 3 mp [26] + Starfall 14 mp [27] 5 Salve 4 mp [28] + Field Brew 6 mp [29] 3 Acid Flask 6 mp [30] + Panacea 8 mp [31] 4 Raise Dead 4 mp [32] + Bone Spear 3 mp [33] 2 Corpse Explosion 4 mp [34] + Army of the Dead 10 mp
```

### 75

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 3 Acid Flask 6 mp; press + Magic Missile 3 mp; press 1 Arcane Blast 7 mp; press + Bone Spear 3 mp; key Escape; enter delve 161; idle"
```

```text
Call 73 of 85, run 12 of 40, about 1.6 hours played
You fell on floor 190 of the Delve (A Frost Wolf got you), so the run is over: 541 kills in all.
You fell | Back to town | A Frost Wolf got you | From floor 161 down to floor 190, which is level 95 | That's the deepest these classes have got together. | Kept 199,248 experience and 278 of 557 gold | Kept your best find: Short Sword of the Mind | Lost everything else you found since the last landing | Already up in the bucket: 1,002 gold and 11 items | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Leather Cap | Bow of the Mind | Sturdy Tome | Chain Shirt of Vigor | Mace of Embers | Gloves of the Mind | Sharp Greataxe | Sharp Gloves | Grim Bow | Lucky Hand Axe | Tome of the Fox | What did the work | Damage Your weapon 43%, Skeleton 21%, Magic Missile 19%, Bone Spear 13%, Spell Echo 3% | Healing Potions 41%, Gear 30%, Salve 23%, Kills 5% | Mana Kills 58%, Potions 22%, Stairs 19%, Arcane Feedback 1% | Hits taken by Guard 56%, you 32%, Skeleton 12% | Hurt most by Fallen Knight 49%, Storm Elemental 15%, Frost Wolf 8%
BUTTONS: [1] Back to town
```

### 76

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press Back to town; say Cheap buttons fixed it, 190. Mage Necro Apothecary still has no engine; go Your cottage; go Loot bucket; press Unique; press Item level"
```

```text
Call 74 of 85, run 12 of 40, about 1.6 hours played
Noted.
Loot bucket · 327 in your stash | 54021 gold | Leave Esc | Sell what's showing | 317 items for 13,925g · 10 left out | Not selling 10 pieces that might beat what you've got on. Click one to change that. | 10 plain, 195 magic, 94 rare, 18 unique | Sell all 317 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Under level 100 | Under level 110 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 105 | 105 | 105 | 105 | 105 | 105 | 105 | 102 | 102 | 102 | 102 | 102 | 102 | 102 | 101 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 98 | 98 | 98 | 97 | 97 | 97 | 97 | 97 | 97 | 97 | 97 | 97 | 97 | 96 | 95 | 95 | 95 | 95 | 95 | 95 | 95 | 95 | 95 | 95 | 95 | 94 | 94 | 94 | 93 | 93 | 93 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 91 | 91 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 89 | 89 | 89 | 89 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 8 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Sell all 317 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Amulet [12] Any rarity* [13] Plain [14] Magic [15] Rare [16] Unique [17] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [18] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [19] Newest [20] Item level* [21] Slot [22] Rarity [23] 105 [24] 105 [25] 105 [26] 105 [27] 105 [28] 105 [29] 105 [30] 102 [31] 102 [32] 102 [33] 102 [34] 102 [35] 102 [36] 102 [37] 101 [38] 100 [39] 100 [40] 100 [41] 100 [42] 100 [43] 100 [44] 100 [45] 98 [46] 98 [47] 98 [48] 97 [49] 97 [50] 97 [51] 97 [52] 97 [53] 97 [54] 97 [55] 97 [56] 97 [57] 97 [58] 96 [59] 95 [60] 95
```

### 77

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 16; more"
```

```text
Call 75 of 85, run 12 of 40, about 1.6 hours played
...8 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 88 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 87 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 86 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 83 | 83 | 83 | 83 | 83 | 81 | 81 | 81 | 81
Loot bucket · 327 in your stash | 54021 gold | Leave Esc | Sell what's showing | 18 items for 1,175g · 6 left out | Not selling 6 pieces that might beat what you've got on. Click one to change that. | 18 unique | Sell all 18 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Under level 100 | Under level 110 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 102 | 97 | 95 | 95 | 92 | 92 | 91 | 90 | 90 | 88 | 88 | 87 | 87 | 87 | 87 | 87 | 87 | 86 | 86 | 86 | 86 | 86 | 84 | 84
BUTTONS: [1] Leave Esc [2] Sell all 18 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Amulet [12] Any rarity [13] Plain [14] Magic [15] Rare [16] Unique* [17] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [18] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [19] Newest [20] Item level* [21] Slot [22] Rarity [23] 102 [24] 97 [25] 95 [26] 95 [27] 92 [28] 92 [29] 91 [30] 90 [31] 90 [32] 88 [33] 88 [34] 87 [35] 87 [36] 87 [37] 87 [38] 87 [39] 87 [40] 86 [41] 86 [42] 86 [43] 86 [44] 86 [45] 84 [46] 84
```

### 78

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 25"
```

### 79

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 28"
```

### 80

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 30"
```

### 81

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 32"
```

### 82

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "press 34"
```

```text
Call 76 of 85, run 12 of 40, about 1.6 hours played
Loot bucket · 327 in your stash | 54021 gold | Leave Esc | Sell what's showing | 18 items for 1,175g · 6 left out | Not selling 6 pieces that might beat what you've got on. Click one to change that. | 18 unique | Sell all 18 | The Fence's Gloves unique · item level 95 | Your hits do 20% more damage to enemies under 30% Health | +38% gold found | +9% crit chance | +4% dodge | They're fingerless for counting, and a little sticky for everything else. | vs. equipped: damage 6–8 → 3–5 -7 mana +2% crit +4% dodge +38% gold found | Put it back in | Try it at the gear stand | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Under level 100 | Under level 110 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 102 | 97 | 95 | 95 | 92 | 92 | 91 | 90 | 90 | 88 | 88 | 87 | 87 | 87 | 87 | 87 | 87 | 86 | 86 | 86 | 86 | 86 | 84 | 84
BUTTONS: [1] Leave Esc [2] Sell all 18 [3] Put it back in [4] Try it at the gear stand [5] All* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] Any rarity [15] Plain [16] Magic [17] Rare [18] Unique* [19] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [20] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [21] Newest [22] Item level* [23] Slot [24] Rarity [25] 102 [26] 97 [27] 95* [28] 95 [29] 92 [30] 92 [31] 91 [32] 90 [33] 90 [34] 88 [35] 88 [36] 87 [37] 87 [38] 87 [39] 87 [40] 87 [41] 87 [42] 86 [43] 86 [44] 86 [45] 86 [46] 86 [47] 84 [48] 84
```

```text
Call 77 of 85, run 12 of 40, about 1.6 hours played
Loot bucket · 327 in your stash | 54021 gold | Leave Esc | Sell what's showing | 18 items for 1,175g · 6 left out | Not selling 6 pieces that might beat what you've got on. Click one to change that. | 18 unique | Sell all 18 | The Captain's Tricorn unique · item level 95 | When you dodge, your next hit is a critical one | +7% dodge | +20% gold found | +22 Health | It was somebody else's hat first, then his, and now it's yours. It's had a busy life. | vs. equipped: -4 Health -3 armor +7% dodge +20% gold found -11% XP -3% less damage from level 95 foes | Put it back in | Try it at the gear stand | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Under level 100 | Under level 110 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 102 | 97 | 95 | 95 | 92 | 92 | 91 | 90 | 90 | 88 | 88 | 87 | 87 | 87 | 87 | 87 | 87 | 86 | 86 | 86 | 86 | 86 | 84 | 84
BUTTONS: [1] Leave Esc [2] Sell all 18 [3] Put it back in [4] Try it at the gear stand [5] All* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] Any rarity [15] Plain [16] Magic [17] Rare [18] Unique* [19] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [20] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [21] Newest [22] Item level* [23] Slot [24] Rarity [25] 102 [26] 97 [27] 95 [28] 95* [29] 92 [30] 92 [31] 91 [32] 90 [33] 90 [34] 88 [35] 88 [36] 87 [37] 87 [38] 87 [39] 87 [40] 87 [41] 87 [42] 86 [43] 86 [44] 86 [45] 86 [46] 86 [47] 84 [48] 84
```

```text
Call 78 of 85, run 12 of 40, about 1.6 hours played
Loot bucket · 327 in your stash | 54021 gold | Leave Esc | Sell what's showing | 18 items for 1,175g · 6 left out | Not selling 6 pieces that might beat what you've got on. Click one to change that. | 18 unique | Sell all 18 | Heartrot Seed unique · item level 92 | Your hits do 25% more damage to Rooted enemies | 8% chance a weapon hit Roots the enemy for 2 turns | +33 Health | It beats, very slowly, if you hold it long enough. | vs. equipped: +9 Health -4% crit | Put it back in | Try it at the gear stand | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Under level 100 | Under level 110 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 102 | 97 | 95 | 95 | 92 | 92 | 91 | 90 | 90 | 88 | 88 | 87 | 87 | 87 | 87 | 87 | 87 | 86 | 86 | 86 | 86 | 86 | 84 | 84
BUTTONS: [1] Leave Esc [2] Sell all 18 [3] Put it back in [4] Try it at the gear stand [5] All* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] Any rarity [15] Plain [16] Magic [17] Rare [18] Unique* [19] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [20] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [21] Newest [22] Item level* [23] Slot [24] Rarity [25] 102 [26] 97 [27] 95 [28] 95 [29] 92 [30] 92* [31] 91 [32] 90 [33] 90 [34] 88 [35] 88 [36] 87 [37] 87 [38] 87 [39] 87 [40] 87 [41] 87 [42] 86 [43] 86 [44] 86 [45] 86 [46] 86 [47] 84 [48] 84
```

```text
Call 79 of 85, run 12 of 40, about 1.6 hours played
Loot bucket · 327 in your stash | 54021 gold | Leave Esc | Sell what's showing | 18 items for 1,175g · 6 left out | Not selling 6 pieces that might beat what you've got on. Click one to change that. | 18 unique | Sell all 18 | Gambler's Knucklebone unique · item level 90 | Crits do 30% more damage | +36% gold found | +9% crit chance | It's a die with no numbers. It still comes up lucky. | On left hand: -25 Health +4% crit +36% gold found | On right hand: -7 mana +4% crit -4 spell power +36% gold found | Leave it out | Try it at the gear stand | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Under level 100 | Under level 110 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 102 | 97 | 95 | 95 | 92 | 92 | 91 | 90 | 90 | 88 | 88 | 87 | 87 | 87 | 87 | 87 | 87 | 86 | 86 | 86 | 86 | 86 | 84 | 84
BUTTONS: [1] Leave Esc [2] Sell all 18 [3] Leave it out [4] Try it at the gear stand [5] All* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] Any rarity [15] Plain [16] Magic [17] Rare [18] Unique* [19] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [20] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [21] Newest [22] Item level* [23] Slot [24] Rarity [25] 102 [26] 97 [27] 95 [28] 95 [29] 92 [30] 92 [31] 91 [32] 90* [33] 90 [34] 88 [35] 88 [36] 87 [37] 87 [38] 87 [39] 87 [40] 87 [41] 87 [42] 86 [43] 86 [44] 86 [45] 86 [46] 86 [47] 84 [48] 84
```

```text
Call 80 of 85, run 12 of 40, about 1.6 hours played
Loot bucket · 327 in your stash | 54021 gold | Leave Esc | Sell what's showing | 18 items for 1,175g · 6 left out | Not selling 6 pieces that might beat what you've got on. Click one to change that. | 18 unique | Sell all 18 | Cinderlash unique · item level 88 | 11–28 damage | Your weapon hits set enemies Burning for 11 damage a turn | Whatever you kill bursts, doing 14 damage to everything next to it | Your hits do 15% more damage to Burning enemies | +4% crit chance | +16 Health | Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. | In main hand: damage 6–8 → 14–31 -1 Health -5 armor +4% crit -7 spell power -30% spell damage +15% damage to Burning enemies -5% less damage from level 88 foes | In off hand: damage 6–8 → 10–19 -1 Health -5 armor +4% crit -7 spell power -30% spell damage +15% damage to Burning enemies -5% less damage from level 88 foes | Leave it out | Try it at the gear stand | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 10 | Under level 20 | Under level 30 | Under level 40 | Under level 50 | Under level 60 | Under level 70 | Under level 80 | Under level 90 | Under level 100 | Under level 110 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth u ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Sell all 18 [3] Leave it out [4] Try it at the gear stand [5] All* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] Any rarity [15] Plain [16] Magic [17] Rare [18] Unique* [19] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [20] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [21] Newest [22] Item level* [23] Slot [24] Rarity [25] 102 [26] 97 [27] 95 [28] 95 [29] 92 [30] 92 [31] 91 [32] 90 [33] 90 [34] 88* [35] 88 [36] 87 [37] 87 [38] 87 [39] 87 [40] 87 [41] 87 [42] 86 [43] 86 [44] 86 [45] 86 [46] 86 [47] 84 [48] 84
```

### 83

```text
/home/user/gamerquest/tools/petgamer/trials/laps-90/play "say Uniques I liked: Saint Ursel's Rod let a caster mix cast at all, Ossuary Coat at item level 102 came home from the dive, Cinderlash sounds like a whole build. I kept the Rod and the Gravewarden Hood even over damage.; say Delve: the landings and bucket are much better, I keep a lot even falling. But on Idle it is one button and a wait, I never felt nervous because I never saw it happen.; say Fallen Knights, Storm Elementals and archers end most trips. The end card showing what did what and what never fired is the most useful thing on the screen.; journal Ran six class mixes down the old well from floor 161 on an older save. Warrior, Mage and Paladin went deepest at 211, the usual Warrior Mage Priest 200, Mage Ranger Esotericist 200 too. Anything with no healing or no mana stopped in the 170s to 190s. Saint Ursel's Rod was the thing that made a caster trio work."
```

```text
Call 81 of 85, run 12 of 40, about 1.6 hours played
Noted.
Noted.
Noted.
Written in your journal.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Sell all 18 [3] Leave it out [4] Try it at the gear stand [5] All* [6] Weapon [7] Offhand [8] Helmet [9] Chest [10] Gloves [11] Boots [12] Ring [13] Amulet [14] Any rarity [15] Plain [16] Magic [17] Rare [18] Unique* [19] Any level Under level 10 Under level 20 Under level 30 Under level 40 Under level 50 Under = Any level of {Any level / Under level 10 / Under level 20 / Under level 30 / Under level 40 / Under level 50 / Under level 60 / Under } [20] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [21] Newest [22] Item level* [23] Slot [24] Rarity [25] 102 [26] 97 [27] 95 [28] 95 [29] 92 [30] 92 [31] 91 [32] 90 [33] 90 [34] 88* [35] 88 [36] 87 [37] 87 [38] 87 [39] 87 [40] 87 [41] 87 [42] 86 [43] 86 [44] 86 [45] 86 [46] 86 [47] 84 [48] 84
```

## Report

**Biscuit's report** (all from floor 161; 81 of 85 calls, 12 trips)

**Builds**
- **Warrior, Mage, Priest:** 200 (Initiate), 201 (Auto read an Escape Scroll at 17 Health). Iron Strike and Arcane Blast led. No passenger. Again: yes.
- **Warrior, Druid, Esotericist:** 170 (Storm Elemental), 185 (Mire Mother). Recollection did about 40%. Nothing really healed. My Bandage "fix" apparently never landed on the full bar. No.
- **Mage, Esotericist, Ranger:** 200 (Fallen Knight). Volley and Forgotten Rite; never dry. Yes.
- **Warrior, Mage, Paladin:** 211 (Siege Archer). Holy Strike did damage and healing; Guard took 70% of hits. Favourite.
- **Druid, Pyromancer, Necromancer:** 178 (Slag Golem), 178 (Goblin). Skeletons and fire worked; potions carried healing. No.
- **Mage, Necromancer, Apothecary:** 176 (Storm Elemental; Corpse Explosion never fired, no mana), 190 (Frost Wolf) with cheap Magic Missile and Bone Spear. No.

**Strongest to weakest:** Paladin, Mage, Ranger, Warrior, Esotericist, Priest, Necromancer, Pyromancer, Druid, Apothecary.
- Paladin: one button covered damage and healing.
- Mage: in all three of the 190-plus mana-hungry mixes, though its own buttons weren't always what did it.
- Druid: the wolf soaks hits but adds little damage.
- Apothecary: Acid Flask did 4%; it heals some but feeds nothing.

This is rough: one or two trips each, and I rose from level 89 to 95 with better drops, which favoured later builds.

**Uniques**
- **Saint Ursel's Rod:** made a caster trio able to cast (83% of mana from kills).
- **Gravewarden's Hood:** kept it over the ▲ Ram's Brow for healing.
- **Ossuary Coat:** the best thing I brought home.
- **Cinderlash** (not tried): sounds like a whole build.
- **Boring:** Gambler's Knucklebone and Fence's Gloves, mostly numbers.
- **Unclear:** Ram's Brow's "extra damage, 30% of your armor" took me two reads.

**The Delve**
Better: the bucket and landings mean a fall still pays, and a good trip gave 360-500k XP. I didn't idle a dungeon to compare. On Idle it's one press and a result, so I was never nervous before a landing.

I'd change:
- Show the approach to a fall, or pause at low Health near a landing.
- Warn that a build has no healing or mana source.
- Say when an ability can't go on a full bar.

**Setup snag:** this trial save had abilities set to "Auto off", so my first two trips (175, 183) were only weapon and passives. I don't count them. The switch is in Menu, Choose abilities.

```text
{"success":true,"message":"Report delivered to your caller."}
```
