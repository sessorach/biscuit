# Biscuit in the Delve, level 53

Started 2026-12-23 06:26 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer, about to playtest a browser game. Your brief is in a file. Run `cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve-50.txt` first and do what it says, start to finish. After that and the one other `cat` it asks for, the only command you use is the `play` command it names. Your final message is the report it asks for.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve-50.txt
```

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/delve-50/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: around level 54, from the one where you'd just cleared Cinderdeep in your second game, with your own gear on and more in the stash. Every class is trained. The well has only just opened, and there's no ladder yet, so your first trip starts from floor 1. Your real games are safe.

There's something new. The bottom has dropped out of the old well by the pond, and it doesn't stop: every floor is one level harder than the last, and each could come from any dungeon you've opened. `go The old well` to look, and `enter delve` to climb down (`enter delve 41` starts from floor 41, if your ladder gets there). Then `idle` or `fight`, like anywhere else. A trip nearly always ends in a fall, and that's normal down there.

It's for finding out what a build can do, so what we'd like is a really wide range of them. Start with the Warrior, Priest and Pyromancer you were playing back then. Then a Ranger, a Druid and a Paladin. Then a Necromancer, a Mage and a Rogue, or any three you've never put together. Mix in a run or two of a dungeon you'd normally be farming at this point, so you can compare what you get.

- For each build: swap the classes, set up the bar and the talents (resetting is free) and put on gear that suits it, then see how deep it gets. One or two trips each is plenty. The well keeps a list of how far each set of classes got.
- `say` what stopped each one, and whether it surprised you. Look at the end card and Last run in the Training hall.
- After every trip, look at what you came home with, and say what you think of it. Is it worth going down for, next to idling a dungeon? Is there anything you wanted and didn't get?

What we'd also love to know: is it fun, or just a number? Does the page make sense? Is the ladder worth what it costs? What would make you go back down tomorrow?

There's no target. You have up to 70 calls and 40 trips. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 350 words: a line for each build (classes, floor it started from, floor it fell on, what killed it, whether you'd play it again), what you think of the rewards, and what you'd change.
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
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "notes; look; items; go The old well"
```

```text
Call 1 of 75, run 0 of 40, about 0.0 hours played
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
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Bright Chain Shirt (rare, level 46, chest): +4 armor, +13 Health, +3% dodge | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Lucky Amulet (rare, level 44, amulet): +12 Health, +3% crit chance, +7% XP earned | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned | [offhand] Sturdy Buckler (magic, level 39, offhand): +6 armor
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Sullen Mace (rare, level 52, weapon): 12–14 damage, +4% dodge, +3 spell power, +2 weapon damage {if equipped: +3.5 damage, -12 Health, -5 mana, +3 spell power} | ▲ Ashen Leather Cap (rare, level 52, helmet): +7 Health, +3 spell power, +4 armor {if equipped: -10 Health, +4 armor, +3 spell power, +6 % of a monster hit turned away} | ▲ Old Buckler (rare, level 52, offhand): +8 armor, +3 spell power {if equipped: +2 armor, +3 spell power, +3 % of a monster hit turned away} | ▲ Gallows Amulet (rare, level 51, amulet): +14 Health, +4% dodge {if equipped: +2 Health} | ▲ Hunter's Ring (rare, level 51, ring): +20% gold found, +5 mana, +14 Health {if equipped: +14 Health, +5 mana} | ▲ Midnight Chain Shirt (rare, level 50, chest): +8 armor, +4% crit chance, +3 spell power {if equipped: -13 Health, +4 armor, +3 spell power, +6 % of a monster hit turned away} | Iron Gloves (rare, level 56, gloves): +2% crit chance, +3 spell power, +2 weapon damage {if equipped: +1 damage, +3 spell power} | Jerkin of Vigor (magic, level 56, chest): +27 Health {if equipped: +14 Health, -4 armor, -8 % of a monster hit turned away} | Forgemaster's Maul (unique, level 56, weapon): 17–22 damage, two-handed, Your weapon hits set enemies Burning for 5 damage a turn, Your hits do 10% more damage to Burning enemies, It never quite cools down, so neither does whatever it hits. {if equipped: +8 damage, -12 Health, -6 armor, -5 mana, -13 % of a monster hit turned away} | Grim Gloves (rare, level 55, gloves): +6% crit chance, +21% gold found, +4% dodge {if equipped: -1 damage} | Buckler (normal, level 54, offhand): +4 armor {if equipped: -2 armor, -4 % of a monster hit turned away} | Ring of Fortune (magic, level 53, ring): +21% chance of magic or better gear | Old Staff (rare, level 52, weapon): 3–5 damage, two-handed, +20% spell damage, +8 spell power, +2 mana each time you kill something, +5 mana, +4% dodge {if equipped: -7.5 damage, -12 Health, -6 armor, +8 spell power, -13 % of a monster hit turned away} | Proud Boots (rare, level 52, boots): +6% dodge, +14 Health {if equipped: +2 Health, -3 armor, -6 % of a monster hit turned away} | Amulet of Embers (magic, level 52, amulet): +3 spell power {if equipped: -12 Health, +3 spell power} | Short Sword of Embers (magic, level 52, weapon): 9–14 damage, +3 spell power {if equipped: -12 Health, -5 mana, +3 spell power} | Restless Boots (rare, level 52, boots): +2% dodge, +14 Health, +4 armor {if equipped: +2 Health, +1 armor, +1 % of a monster hit turned away} | Weathered Leather Cap (rare, level 51, helmet): +7 Health, +3 spell power, +20% chance of magic or better gear {if equipped: -10 Health, +3 spell power} (and 175 more, lower level)
BANNER: New: The Showground - A travelling show has set up off the west road. Short boss fights you play by hand, for supplies and gold.
BANNER: New: You're mayor - The town hall has business waiting. The notice board and settlers are yours to deal with too. Nothing there goes off while you're away.
The old well | 2325 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 1, well under you | Nobody's found the bottom yet. | Every floor is a level harder than the last, and it could be a floor from any dungeon you've opened up. There's a boss every 10 floors, and past it everything you've found goes up to town in the bucket, so a fall only costs you what you've found since. | You get about two thirds of the XP, gold and gear a dungeon that level gives you, and no supplies. The gear gets better the deeper you go, even past level 100. | Auto and Idle work down here, and Repeat carries on when you fall, because that's how most trips end.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 3; more; press 4; more; key Escape; look; say The well panel is clear: ten floors to a boss, a boss banks the bag, two thirds of the rewards. Good.; go Training hall"
```

```text
Call 2 of 75, run 0 of 40, about 0.0 hours played
That was all of it.
That was all of it.
Noted.
Training hall | Character level 53 | 2 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Mage 50 | ✕ | Classes | Ability bar | Talents and builds 2 | Classes | Adventurer 53POINTS | always | Warrior 50POINTS | slot 1 | Pyromancer 50 | Mage 50POINTS | slot 3 | Priest 50POINTS | slot 2 | Druid 50 | Rogue 50 | Paladin 50 | Necromancer 50 | Esotericist 50 | Ranger 50 | Apothecary 50 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 50 | 2,526 of 2,668 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +3 Health · next point at level 51 | +1 armor · next point at level 73 | +2 weapon damage · next point at level 73 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 160% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 14–32 (160% of your weapon's 9–20) | War Cry ON YOUR BAR 4 mana · 10 turn coold ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Mage 50 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 2 [12] Adventurer 53POINTS always [13] Warrior 50POINTS slot 1* [14] Pyromancer 50 [15] Mage 50POINTS slot 3 [16] Priest 50POINTS slot 2 [17] Druid 50 [18] Rogue 50 [19] Paladin 50 [20] Necromancer 50 [21] Esotericist 50 [22] Ranger 50 [23] Apothecary 50 [24] Take Warrior out
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press Mage 50; press Take Mage out; press Pyromancer; press Put; look; press Ability bar; more"
```

```text
Call 3 of 75, run 0 of 40, about 0.0 hours played
...own | Every enemy you can see within 3 tiles hits 30% softer for 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 14–30 (150% of your weapon's 9–20) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 8–18 (90% of your weapon's 9–20) | STILL TO COME | Bloodlust from a quest
Training hall | Character level 53 | 2 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Pyromancer 50 | ✕ | Classes | Ability bar | Talents and builds 2 | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | 5 War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Pyromancer 50 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 2 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] 5 War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 4 mp [26] + Blessing 4 mp [27] 2 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] + Firebolt 3 mp [31] + Fireball 8 mp [32] + Wildfire 6 mp [33] + Flashfire 8 mp
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 22; press + Fireball; press Talents and builds; look; more"
```

```text
Call 4 of 75, run 0 of 40, about 0.0 hours played
That was all of it.
Training hall | Character level 53 | 2 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Pyromancer 50 | ✕ | Classes | Ability bar | Talents and builds 2 | Talents · 2 of 17 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Pyromancer 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Pyromancer POINTS* [17] + (Kindling) [18] + (Hot Hands)
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press Reset all; press Warrior POINTS; more"
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press Priest POINTS; more"
```

```text
Call 5 of 75, run 0 of 40, about 0.0 hours played
...Milestone | Gain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Pyromancer level 75 | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 53 | 17 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Pyromancer 50 | ✕ | Classes | Ability bar | Talents and builds 17 | Talents · 17 of 17 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once tier 3 o ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Pyromancer 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 17* [12] Adventurer POINTS [13] Warrior POINTS* [14] Priest POINTS [15] Pyromancer POINTS [16] + (Heavy Blows) [17] + (Thick Skin)
```

```text
Call 6 of 75, run 0 of 40, about 0.0 hours played
...pens. | Tier 4 | Spend 9 more points above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 53 | 17 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Pyromancer 50 | ✕ | Classes | Ability bar | Talents and builds 17 | Talents · 17 of 17 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing cost 1 less mana ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Pyromancer 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 17* [12] Adventurer POINTS [13] Warrior POINTS [14] Priest POINTS* [15] Pyromancer POINTS [16] + (Greater Mend) [17] + (Devotion)
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press Warrior POINTS; press 16; press 16; press 16; press 17; press 17; press 17; look"
```

```text
Call 7 of 75, run 0 of 40, about 0.0 hours played
Button 16 was "+ (Greater Mend)" when you last looked, and it's "+ (Heavy Blows)" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 53 | 17 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Pyromancer 50 | ✕ | Classes | Ability bar | Talents and builds 17 | Talents · 17 of 17 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once tier 3 o ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Pyromancer 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 17* [12] Adventurer POINTS [13] Warrior POINTS* [14] Priest POINTS [15] Pyromancer POINTS [16] + (Heavy Blows) [17] + (Thick Skin)
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 16; press 16; press 16; press 17; press 17; press 17; look"
```

```text
Call 8 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 53 | 11 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Pyromancer 50 | ✕ | Classes | Ability bar | Talents and builds 11 | Talents · 11 of 17 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Warrior tree · 6 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once tier 3 opens.  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Pyromancer 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 11* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Pyromancer POINTS [17] Reset [18] − (Heavy Blows) [19] − (Thick Skin) [20] + (Rallying Cry) [21] + (Battle Rhythm) [22] + (Wide Cleave) [23] + (Iron Skin)
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 23; press 23; press 23; press Priest POINTS; look"
```

```text
Call 9 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 53 | 8 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Pyromancer 50 | ✕ | Classes | Ability bar | Talents and builds 8 | Talents · 8 of 17 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing cost 1 le ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Pyromancer 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 8* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS* [16] Pyromancer POINTS [17] + (Greater Mend) [18] + (Devotion)
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 17; press 17; press 17; press Pyromancer POINTS; look"
```

```text
Call 10 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 53 | 5 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Pyromancer 50 | ✕ | Classes | Ability bar | Talents and builds 5 | Talents · 5 of 17 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Pyromancer 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 5* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Pyromancer POINTS* [17] + (Kindling) [18] + (Hot Hands)
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 18; press 18; press 18; look"
```

```text
Call 11 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 53 | 2 talent points to spend | 2325 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 53 | Slot 1 | Warrior 50 | ✕ | Slot 2 | Priest 50 | ✕ | Slot 3 | Pyromancer 50 | ✕ | Classes | Ability bar | Talents and builds 2 | Talents · 2 of 17 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Pyromancer tree · 3 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Milestone ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 53 [3] Slot 1 Warrior 50 [4] ✕ [5] Slot 2 Priest 50 [6] ✕ [7] Slot 3 Pyromancer 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2* [12] Reset all [13] Adventurer POINTS [14] Warrior POINTS [15] Priest POINTS [16] Pyromancer POINTS* [17] Reset [18] + (Kindling) [19] − (Hot Hands) [20] + (Pyre) [21] + (Slow Burn)
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 20; press 20; key Escape; items; more"
```

```text
Call 12 of 75, run 0 of 40, about 0.0 hours played
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Storm Hand Axe (rare, level 44, weapon): 6–17 damage, +3% crit chance, +12 Health, +5 mana | [chest] Bright Chain Shirt (rare, level 46, chest): +4 armor, +13 Health, +3% dodge | [helmet] Old Leather Cap (rare, level 37, helmet): +17 Health, +17% chance of magic or better gear, +6% XP earned | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Lucky Amulet (rare, level 44, amulet): +12 Health, +3% crit chance, +7% XP earned | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Ring of the Scholar (magic, level 20, ring): +5% XP earned | [offhand] Sturdy Buckler (magic, level 39, offhand): +6 armor
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Sullen Mace (rare, level 52, weapon): 12–14 damage, +4% dodge, +3 spell power, +2 weapon damage {if equipped: +3.5 damage, -12 Health, -5 mana, +3 spell power} | ▲ Ashen Leather Cap (rare, level 52, helmet): +7 Health, +3 spell power, +4 armor {if equipped: -10 Health, +4 armor, +3 spell power, +2 % of a monster hit turned away} | ▲ Old Buckler (rare, level 52, offhand): +8 armor, +3 spell power {if equipped: +2 armor, +3 spell power, +2 % of a monster hit turned away} | ▲ Gallows Amulet (rare, level 51, amulet): +14 Health, +4% dodge {if equipped: +2 Health} | ▲ Midnight Chain Shirt (rare, level 50, chest): +8 armor, +4% crit chance, +3 spell power {if equipped: -13 Health, +4 armor, +3 spell power, +2 % of a monster hit turned away} | ▲ Border Ring (rare, level 49, ring): +5 mana, +3 spell power, +20% gold found {if equipped: +5 mana, +3 spell power} | ▲ Storm Boots (rare, level 46, boots): +2% dodge, +13 Health, +5 mana, +3 spell power {if equipped: +1 Health, -3 armor, +5 mana, +3 spell power, -4 % of a monster hit turned away} | Iron Gloves (rare, level 56, gloves): +2% crit chance, +3 spell power, +2 weapon damage {if equipped: +1 damage, +3 spell power} | Jerkin of Vigor (magic, level 56, chest): +27 Health {if equipped: +14 Health, -4 armor, -6 % of a monster hit turned away} | Forgemaster's Maul (unique, level 56, weapon): 17–22 damage, two-handed, Your weapon hits set enemies Burning for 5 damage a turn, Your hits do 10% more damage to Burning enemies, It never quite cools down, so neither does whatever it hits. {if equipped: +8 damage, -12 Health, -6 armor, -5 mana, -10 % of a monster hit turned away} | Grim Gloves (rare, level 55, gloves): +6% crit chance, +21% gold found, +4% dodge {if equipped: -1 damage} | Buckler (normal, level 54, offhand): +4 armor {if equipped: -2 armor, -3 % of a monster hit turned away} | Ring of Fortune (magic, level 53, ring): +21% chance of magic or better gear | Old Staff (rare, level 52, weapon): 3–5 damage, two-handed, +20% spell damage, +8 spell power, +2 mana each time you kill something, +5 mana, +4% dodge {if equipped: -7.5 damage, -12 Health, -6 armor, +8 spell power, -10 % of a monster hit turned away} | Proud Boots (rare, level 52, boots): +6% dodge, +14 Health {if equipped: +2 Health, -3 armor, -4 % of a monster hit turned away} | Amulet of Embers (magic, level 52, amulet): +3 spell power {if equipped: -12 Health, +3 spell power} | Short Sword of Embers (magic, level 52, weapon): 9–14 damage, +3 spell power {if equipped: -12 Health, -5 mana, +3 spell power} | Weathered Leather Cap (rare, level 51, helmet): +7 Health, +3 spell power, +20% chance of magic or better gear {if equipped: -10 Health, +3 spell power} (and 175 more, lower level)
... | Gain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 6 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 9 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 12 more points above, and Pyromancer level 75 | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 15 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Bigger Boom comes free with it: Fireball's blast grows to 5x5.
Millbrook | Biscuit | 2325 gold | Character level 53 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall, The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (5 pieces, at the gear stand). Then Siege ladders from Tobin (under Around town) opens the way to The Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband, 26 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "wear Sullen Mace; wear Ashen Leather Cap; wear Old Buckler; wear Gallows Amulet; wear Midnight Chain Shirt; wear Border Ring; enter delve; look"
```

```text
Call 13 of 75, run 1 of 40, about 0.0 hours played
You equip Sullen Mace (level 52) instead of Storm Hand Axe.
You equip Ashen Leather Cap (level 52) instead of Old Leather Cap.
You equip Old Buckler (level 52) instead of Sturdy Buckler.
You equip Gallows Amulet (level 51) instead of Lucky Amulet.
You equip Midnight Chain Shirt (level 50) instead of Bright Chain Shirt.
You equip Border Ring (level 49) instead of Ring of the Scholar.
Health 103 / 103 | Mana 21 / 21 | The Delve · floor 1 | Menu O
No enemies in sight.
Log: You climb down the old well.
Objectives: Objectives ▾ J | Next landing past floor 10
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Choose… [9] 1 Mend 5 mp [10] 2 Guardian Spirit 7 mp [11] 3 Iron Strike 4 mp [12] 4 Catch Breath 0 mp [13] 5 Fireball 8 mp [14] H 3 [15] M 2 [16] T 1 [17] B Bag 0 [18] Spc Wait (greyed: Enter Use)
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "idle; look"
```

```text
Call 14 of 75, run 1 of 40, about 0.2 hours played
You fell on floor 72 of the Delve (A Kobold Slinger got you), so the run is over: 862 kills in all.
You fell | Back to town | A Kobold Slinger got you | From floor 1 down to floor 72 | That's your mark to beat. | Kept 19,664 experience and 9 of 18 gold | Lost everything else you found since the last landing | Already up in the bucket: 2,501 gold and 95 items | The strays following you bolted when you fell. | Town business: Talk in the square. The clerk has it at the town hall. | Mace of Embers | Hunter's Ring | Jerkin | Buckler of the Mind | Sharp Maul | Gloves | Pale Bow | Tome | Border Mace | Hand Axe of Vigor | Pale Tome | Maul of Vigor | Bow of the Fox | Buckler of Vigor | Buckler of the Fox | Sharp Hand Axe | Short Sword of the Mind | Ring of Embers | Heartrot Seed | Staff of Vigor | Ring of Precision | Wayward Boots | Short Sword of Vigor | Border Gloves | Greataxe of Precision | Bow of Vigor | Restless Buckler | Bow of Precision | Hand Axe of the Mind | Restless Mace | Quiet Bow | Buckler | Maul of the Mind | Greataxe of the Fox | Leather Cap of Vigor | Mace of Precision | Chain Shirt of Precision | Spiteful Bow | Leather Cap | Gallows Short Sword | Chain Shirt of Precision | Sullen Mace | Sharp Short Sword | Maul of the Fox | Chain Shirt of the Fox | Buckler of Precision | Honest Tome | Greataxe of the Mind | Boots of the Mind | Mace of the Mind | Maul of the Fox | Midnight Amulet | Ring of the Fox | Boots | Hollow Mace | Jerkin of the Fox | Jerkin | Gilded Gloves | A ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "say W/Priest/Pyro reached floor 72 from floor 1 on idle, killed by a kobold slinger. Surprised: I expected to stall in the 50s. 2501 gold and 95 items banked, that is a lot.; press Back to town; go Training hall; look; more"
```

```text
Call 15 of 75, run 1 of 40, about 0.2 hours played
Noted.
...mulet of Fortune | Sturdy Chain Shirt | Gilded Amulet | Jerkin of Embers | Amulet of Vigor | Leather Cap | Greataxe of the Mind | Mace of Vigor | Widow's Maul | Leather Cap of Embers | Short Sword of the Mind | Boots | Sharp Hand Axe | Chain Shirt | Sturdy Leather Cap | Widow's Boots | Sharp Maul | Gilded Amulet | Boots of the Mind | Mace of Embers | Mace of the Mind | Hollow Ring | Wayward Jerkin | Jerkin of the Mind | Stubborn Short Sword | Gilded Amulet | Sharp Bow | Tome | Dusk Leather Cap | Stubborn Chain Shirt | Sharp Mace | Sturdy Chain Shirt | Short Sword of the Fox | Tome of Precision | Sharp Bow | Buckler of the Fox | Amulet of the Mind | What did the work | Damage Fireball 40%, Iron Strike 30%, Your weapon 19%, Burning 11% | Healing Mend 74%, Stairs 20%, Potions 6% | Mana Getting hit 58%, Catch Breath 31%, Stairs 8%, Potions 3% | Hits taken by Guard 58%, you 42%
Training hall | Character level 56 | 1 talent point to spend | 4835 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 56 | Slot 1 | Warrior 53 | ✕ | Slot 2 | Priest 52 | ✕ | Slot 3 | Pyromancer 52 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Pyromancer POINTS | Pyromancer tree · 5 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 2 / 3 | Your hits do 5% more damage to Burning enemies per rank. (10% more total) | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 1 more point above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank.  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 56 [3] Slot 1 Warrior 53 [4] ✕ [5] Slot 2 Priest 52 [6] ✕ [7] Slot 3 Pyromancer 52 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Priest POINTS [17] Pyromancer POINTS* [18] Reset [19] + (Kindling) [20] + (Pyre) [21] − (Pyre) [22] + (Slow Burn)
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press Last run; more; press 4; press 6; press 8; press Classes; look"
```

```text
Call 16 of 75, run 1 of 40, about 0.2 hours played
...| + | − | Fuel | Milestone | Gain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 4 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 7 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 10 more points above, and Pyromancer level 75 | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 13 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 56 | 18 talent points to spend | 4835 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 56 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 18 | Last run | Classes | Adventurer 56POINTS3 FOR YOUR BAR | always | Warrior 53 | Pyromancer 52 | Mage 50 | Priest 52 | Druid 50 | Rogue 50 | Paladin 50 | Necromancer 50 | Esotericist 50 | Ranger 50 | Apothecary 50 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Pyromancer in slot 1 | Pyromancer 52 | 644 of 3,228 XP | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +1 spell power · next point at level 73 | +0% crit per level (+1.4% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 3–5, plus your spell power · Burning 2 a turn for 3 turns | Fireball Spell 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles away. Everything in the 3x3 blast get ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 56 [3] Classes* [4] Ability bar 3 [5] Talents and builds 18 [6] Last run [7] Adventurer 56POINTS3 FOR YOUR BAR always [8] Warrior 53 [9] Pyromancer 52* [10] Mage 50 [11] Priest 52 [12] Druid 50 [13] Rogue 50 [14] Paladin 50 [15] Necromancer 50 [16] Esotericist 50 [17] Ranger 50 [18] Apothecary 50 [19] Put Pyromancer in slot 1
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press Ranger 50; press Put; press Druid 50; press Put; press Paladin 50; press Put; press Ability bar; look"
```

```text
Call 17 of 75, run 1 of 40, about 0.2 hours played
Training hall | Character level 56 | 18 talent points to spend | 4835 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 56 | Slot 1 | Ranger 50 | ✕ | Slot 2 | Druid 50 | ✕ | Slot 3 | Paladin 50 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Ability bar · 5 / 5 | 1 | Snare Trap | 3 mp | ✕ | 2 | Volley | 5 mp | ✕ | 3 | Disengage | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Aimed Shot | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Ranger | 5 Aimed Shot 2 mp | 1 Snare Trap 3 mp | 2 Volley 5 mp | 3 Disengage 3 mp | Druid | + Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Paladin | + Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 56 [3] Slot 1 Ranger 50 [4] ✕ [5] Slot 2 Druid 50 [6] ✕ [7] Slot 3 Paladin 50 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 18 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Aimed Shot 2 mp [23] 1 Snare Trap 3 mp [24] 2 Volley 5 mp [25] 3 Disengage 3 mp [26] + Entangle 3 mp [27] + Call Wolf 6 mp [28] + Thornskin 5 mp [29] + Overgrowth 6 mp [30] + Holy Strike 3 mp [31] + Lay on Hands 6 mp [32] + Shield Slam 4 mp [33] + Holy Wrath 7 mp
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 1 Snare Trap 3 mp; press 3 Disengage 3 mp; press + Holy Strike; press + Thornskin; look; press Talents and builds; press Paladin POINTS; more"
```

```text
Call 18 of 75, run 1 of 40, about 0.2 hours played
That was all of it.
Training hall | Character level 56 | 18 talent points to spend | 4835 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 56 | Slot 1 | Ranger 50 | ✕ | Slot 2 | Druid 50 | ✕ | Slot 3 | Paladin 50 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 18 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Ranger POINTS | Druid POINTS | Paladin POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 56 [3] Slot 1 Ranger 50 [4] ✕ [5] Slot 2 Druid 50 [6] ✕ [7] Slot 3 Paladin 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Adventurer POINTS [14] Ranger POINTS [15] Druid POINTS [16] Paladin POINTS* [17] + (Fortitude) [18] + (Righteous)
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 17; press 17; press 17; press 18; press 18; press 18; look"
```

```text
Call 19 of 75, run 1 of 40, about 0.2 hours played
Training hall | Character level 56 | 12 talent points to spend | 4835 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 56 | Slot 1 | Ranger 50 | ✕ | Slot 2 | Druid 50 | ✕ | Slot 3 | Paladin 50 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Ranger POINTS | Druid POINTS | Paladin POINTS | Paladin tree · 6 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | Y ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 56 [3] Slot 1 Ranger 50 [4] ✕ [5] Slot 2 Druid 50 [6] ✕ [7] Slot 3 Paladin 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Ranger POINTS [16] Druid POINTS [17] Paladin POINTS* [18] Reset [19] − (Fortitude) [20] − (Righteous) [21] + (Deep Well) [22] + (Mercy) [23] + (Devotion) [24] + (Benevolence)
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 24; press 24; press 24; press Ranger POINTS; look; more"
```

```text
Call 20 of 75, run 1 of 40, about 0.2 hours played
...ours | While you have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike costs 2 less mana. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above, and Paladin level 75 | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Ready Shield | 0 / 3 | Shield Slam comes back 1 turn sooner per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Paladin level 100, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Retribution comes free with it: While you have Guard, anything that hits you up close takes 3 damage, plus your spell power.
Training hall | Character level 56 | 9 talent points to spend | 4835 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 56 | Slot 1 | Ranger 50 | ✕ | Slot 2 | Druid 50 | ✕ | Slot 3 | Paladin 50 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Ranger POINTS | Druid POINTS | Paladin POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots what it hit ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 56 [3] Slot 1 Ranger 50 [4] ✕ [5] Slot 2 Druid 50 [6] ✕ [7] Slot 3 Paladin 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Ranger POINTS* [16] Druid POINTS [17] Paladin POINTS [18] + (Eagle Eye) [19] + (Steady Hand)
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 19; press 19; press 19; press 18; press 18; press 18; look"
```

```text
Call 21 of 75, run 1 of 40, about 0.2 hours played
Training hall | Character level 56 | 3 talent points to spend | 4835 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 56 | Slot 1 | Ranger 50 | ✕ | Slot 2 | Druid 50 | ✕ | Slot 3 | Paladin 50 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Ranger POINTS | Druid POINTS | Paladin POINTS | Ranger tree · 6 points Reset | Tier 1 | Eagle Eye | 3 / 3 | Aimed Shot reaches 1 tile farther per rank. (3 tiles farther total) | + | − | Steady Hand | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Tier 2 | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Yours | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Yours | Aimed Shot Roots what it hits for 1 tu ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 56 [3] Slot 1 Ranger 50 [4] ✕ [5] Slot 2 Druid 50 [6] ✕ [7] Slot 3 Paladin 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Ranger POINTS* [16] Druid POINTS [17] Paladin POINTS [18] Reset [19] − (Eagle Eye) [20] − (Steady Hand) [21] + (Strong Snares) [22] + (Leathers) [23] + (Long Shot) [24] + (Barbed Arrows)
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 23; press 23; press 23; key Escape; items"
```

```text
Call 22 of 75, run 1 of 40, about 0.2 hours played
ON YOU: [ring] Ashen Ring (rare, level 44, ring): +12 Health, +7% XP earned | [weapon] Sullen Mace (rare, level 52, weapon): 12–14 damage, +4% dodge, +3 spell power, +2 weapon damage | [chest] Midnight Chain Shirt (rare, level 50, chest): +8 armor, +4% crit chance, +3 spell power | [helmet] Ashen Leather Cap (rare, level 52, helmet): +7 Health, +3 spell power, +4 armor | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Gallows Amulet (rare, level 51, amulet): +14 Health, +4% dodge | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Border Ring (rare, level 49, ring): +5 mana, +3 spell power, +20% gold found | [offhand] Old Buckler (rare, level 52, offhand): +8 armor, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Hunter's Ring (rare, level 51, ring): +20% gold found, +5 mana, +14 Health {if equipped: +2 Health, +5 mana} | ▲ Raven Chain Shirt (rare, level 49, chest): +4 armor, +5 mana, +4% dodge, +13 Health {if equipped: +13 Health, -4 armor, +5 mana, -3 spell power} | Buckler of the Fox (magic, level 72, offhand): +4 armor, +4% dodge {if equipped: -4 armor, -3 spell power} | Amulet of the Mind (magic, level 72, amulet): +6 mana {if equipped: -14 Health, +6 mana} | Tome of Precision (magic, level 67, offhand): +10% spell damage, +3 spell power, +4% crit chance {if equipped: -8 armor, -5 % of a monster hit turned away} | Sharp Bow (magic, level 65, weapon): 8–17 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 weapon damage {if equipped: -0.5 damage, -8 armor, -6 spell power, -5 % of a monster hit turned away} | Short Sword of the Fox (magic, level 64, weapon): 11–16 damage, +4% dodge {if equipped: -1.5 damage, -3 spell power} | Sharp Mace (magic, level 62, weapon): 13–16 damage, +2 weapon damage {if equipped: +1.5 damage, -3 spell power} | Sturdy Chain Shirt (magic, level 62, chest): +9 armor {if equipped: +1 armor, -3 spell power} | Sharp Bow (magic, level 57, weapon): 8–15 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 weapon damage {if equipped: -1.5 damage, -8 armor, -6 spell power, -5 % of a monster hit turned away} | Dusk Leather Cap (rare, level 57, helmet): +8 Health, +4% dodge, +5 mana, +4% crit chance {if equipped: +1 Health, -4 armor, +5 mana, -3 spell power} | Iron Gloves (rare, level 56, gloves): +2% crit chance, +3 spell power, +2 weapon damage {if equipped: +1 damage, +3 spell power} | Grim Gloves (rare, level 55, gloves): +6% crit chance, +21% gold found, +4% dodge {if equipped: -1 damage} | Ring of Fortune (magic, level 53, ring): +21% chance of magic or better gear {if equipped: -12 Health} | Gilded Amulet (magic, level 53, amulet): +21% gold found {if equipped: -14 Health} | Proud Boots (rare, level 52, boots): +6% dodge, +14 Health {if equipped: +2 Health, -3 armor} | Restless Boots (rare, level 52, boots): +2% dodge, +14 Health, +4 armor {if equipped: +2 Health, +1 armor} | Weathered Leather Cap (rare, level 51, helmet): +7 Health, +3 spell power, +20% chance of magic or better gear {if equipped: -4 armor} (and 270 more, lower level)
Millbrook | Biscuit | 4835 gold | Character level 56 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Siege ladders from Tobin (under Around town) opens the way to The Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband, 26 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "say Loot from one trip: 270+ items, mostly magic, some level 72 on a level 56 character. Sorting it is a chore. The ▲ list only had 2 upgrades for Ranger/Druid/Paladin.; wear Hunter's Ring; wear Raven Chain Shirt; go The old well; press The ladder; more; look"
```

```text
Call 23 of 75, run 1 of 40, about 0.2 hours played
Noted.
You equip Hunter's Ring (level 51) instead of Ashen Ring. You have another Hunter's Ring at level 2: say the level to pick that one.
You equip Raven Chain Shirt (level 49) instead of Midnight Chain Shirt.
...rn. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Deadly Aim | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Fleet | 0 / 3 | Disengage comes back 2 turns sooner per rank. | + | − | Rain of Arrows | Milestone | Volley covers a 5x5 area. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Bodkin Points | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Predator | 0 / 3 | +2% dodge chance per rank. | + | − | Blast Trap | Milestone | Snare Trap also hits everything next to the enemy that sets it off. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above, and Ranger level 75 | Keen Edge | 0 / 3 | +1 weapon damage per rank. | + | − | Fieldcraft | 0 / 3 | +4 max Health per rank. | + | − | Wind Runner | Milestone | Disengage jumps 2 tiles farther and costs no mana. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Ranger level 100, and the Ranger's capstone trial | Deadeye | Milestone | Capstone. Every third hit you land on an enemy 3 or more tiles away is a critical hit. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Pin Down comes free with it: Aimed Shot Roots what it hits for 1 turn.
The old well | 4835 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Build it to floor 10 | You're short for this one | 15 Timber (you have 0), 10 Scrap, 500 gold | Tobin can run a ladder down to a landing once you've beaten the boss there, and then you can start from the floor below it. He does it 10 floors at a time. | AFTER THAT | Floor 20 · 20 Ore (you have 5), 6 Planks (you have 0), 1,000 gold | Floor 30 · 25 Heartwood, 10 Planks (you have 0), 1,500 gold
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder* [4] How deep (greyed: Build it to floor 10)
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "say Ladder to floor 10 wants 15 Timber and I have none. Floors 1 to 10 are free XP and quick, so this rung does not tempt me at all.; key Escape; enter delve; idle; look"
```

```text
Call 24 of 75, run 2 of 40, about 0.4 hours played
Noted.
You fell on floor 67 of the Delve (An Ember Bat got you), so the run is over: 814 kills in all.
You fell | Back to town | An Ember Bat got you | From floor 1 down to floor 67 | Your deepest is floor 72. | Kept 7,124 experience and 41 of 82 gold | Kept your best find: Cinderlash | Lost everything else you found since the last landing | Already up in the bucket: 2,486 gold and 74 items | The strays following you bolted when you fell. | 1 piece of town business waiting at the town hall. | Peg pinned something new on the notice board. | Ring of Vigor | Maul of the Fox | Mace of Embers | Hand Axe of Embers | Sharp Hand Axe | Staff | Sharp Short Sword | Leather Cap of the Fox | Boots | Maul of the Mind | Leather Cap | Short Sword of Embers | Gloves of Embers | Tome of the Fox | Maul of Vigor | Leather Cap | Sharp Maul | Gloves | Sharp Greataxe | Jerkin of Vigor | Chain Shirt | Bow of the Fox | Mace of the Mind | Greataxe of Vigor | Short Sword of Vigor | Gloves | Leather Cap of the Mind | Jerkin of Precision | Amulet of Embers | Buckler of Precision | Amulet of the Fox | The Captain's Tricorn | Mace of the Fox | Mace of Vigor | Mace of the Fox | Amulet of Precision | Buckler | Harrow Boots | Buckler | Sharp Bow | Boots of Embers | Leather Cap | Short Sword of the Mind | Amulet of the Fox | Hand Axe of Embers | Boots of the Fox | Mace of the Mind | Storm Jerkin | Maul of Precision | Stubborn Mace | Buckler | Staff | Sharp Gloves | Leather Cap of the Fox | Tome | Sharp Short Swor ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "more; say Ranger/Druid/Paladin fell at 67 (Ember Bat). Not a shock; less area damage. Kept Cinderlash: the fall keeping a unique felt great.; press Back to town; items; go Training hall; press Last run; more"
```

```text
Call 25 of 75, run 2 of 40, about 0.4 hours played
...d | Gloves of Embers | Amulet of Precision | Tome | Ring of Vigor | Tome of Precision | Buckler | Hollow Gloves | Borrowed Gloves | Buckler | Sharp Greataxe | Staff of Vigor | Boots of Vigor | Chain Shirt of Embers | Sullen Greataxe | Staff | Bow of Embers | Grim Buckler | Jerkin of Vigor | What did the work | Damage Aimed Shot 60%, Retribution 15%, Your weapon 13%, Holy Strike 12% | Healing Potions 43%, Holy Strike 38%, Stairs 19% | Mana Catch Breath 64%, Stairs 27%, Potions 9% | Hits taken by you 73%, Guard 27% | Never used Volley, Thornskin
Noted.
ON YOU: [ring] Hunter's Ring (rare, level 51, ring): +20% gold found, +5 mana, +14 Health | [weapon] Sullen Mace (rare, level 52, weapon): 12–14 damage, +4% dodge, +3 spell power, +2 weapon damage | [chest] Raven Chain Shirt (rare, level 49, chest): +4 armor, +5 mana, +4% dodge, +13 Health | [helmet] Ashen Leather Cap (rare, level 52, helmet): +7 Health, +3 spell power, +4 armor | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Gallows Amulet (rare, level 51, amulet): +14 Health, +4% dodge | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Border Ring (rare, level 49, ring): +5 mana, +3 spell power, +20% gold found | [offhand] Old Buckler (rare, level 52, offhand): +8 armor, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Gallows Ring (rare, level 48, ring): +4% crit chance, +13 Health, +20% gold found {if equipped: +13 Health, -5 mana, -3 spell power} | Buckler of the Fox (magic, level 72, offhand): +4 armor, +4% dodge {if equipped: -4 armor, -3 spell power, -5 % of a monster hit turned away} | Amulet of the Mind (magic, level 72, amulet): +6 mana {if equipped: -14 Health, +6 mana} | Tome of Precision (magic, level 67, offhand): +10% spell damage, +3 spell power, +4% crit chance {if equipped: -8 armor, -12 % of a monster hit turned away} | Sharp Bow (magic, level 65, weapon): 8–17 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 weapon damage {if equipped: -0.5 damage, -8 armor, -6 spell power, -12 % of a monster hit turned away} | Short Sword of the Fox (magic, level 64, weapon): 11–16 damage, +4% dodge {if equipped: -1.5 damage, -3 spell power} | Cinderlash (unique, level 64, weapon): 8–22 damage, Your weapon hits set enemies Burning for 5 damage a turn, Whatever you kill bursts, doing 5 damage to everything next to it, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. {if equipped: -3 spell power} | Sharp Mace (magic, level 62, weapon): 13–16 damage, +2 weapon damage {if equipped: +1.5 damage, -3 spell power} | Sturdy Chain Shirt (magic, level 62, chest): +9 armor {if equipped: -13 Health, +5 armor, -5 mana} | Jerkin of Vigor (magic, level 62, chest): +29 Health {if equipped: +16 Health, -4 armor, -5 mana, -5 % of a monster hit turned away} | Dusk Leather Cap (rare, level 57, helmet): +8 Health, +4% dodge, +5 mana, +4% crit chance {if equipped: +1 Health, -4 armor, +5 mana, -3 spell power, -5 % of a monster hit turned away} | Iron Gloves (rare, level 56, gloves): +2% crit chance, +3 spell power, +2 weapon damage {if equipped: +1 damage, +3 spell power} | Grim Gloves (rare, level 55, gloves): +6% crit chance, +21% gold found, +4% dodge {if equipped: -1 damage} | Ring of Fortune (magic, level 53, ring): +21% chance of magic or better gear {if equipped: -5 mana, -3 spell power} | Gilded Amulet (magic, level 53, amulet): +21% gold found {if equipped: -14 Health} | Proud Boots (rare, level 52, boots): +6% dodge, +14 Health {if equipped: +2 Health, -3 armor, -3 % of a monster hit turned away} | Restless Boots (rare, level 52, boots): +2% dodge, +14 Health, +4 armor {if equipped: +2 Health, +1 armor} | Weathered Leather Cap (rare, level 51, helmet): +7 Health, +3 spell power, +20% chance of magic or better gear {if equipped: -4 armor, -5 % of a monster hit turned away} (and 345 more, lower level)
That was all of it.
Training hall | Character level 57 | 7362 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 57 | Slot 1 | Ranger 51 | ✕ | Slot 2 | Druid 50 | ✕ | Slot 3 | Paladin 50 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 67. You fell. | Damage 9,736 | Aimed Shot | 5,887 · 60% | Retribution | 1,433 · 15% | Your weapon | 1,257 · 13% | Holy Strike | 1,159 · 12% | Healing 1,613 | Potions | 700 · 43% | Holy Strike | 608 · 38% | Stairs | 305 · 19% | Mana 1,206 | Catch Breath | 768 · 64% | Stairs | 326 · 27% | Potions | 112 · 9% | Hits taken by 1,812 | You | 1,326 · 73% | Guard | 486 · 27% | Never used: Volley, Thornskin.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 57 [3] Slot 1 Ranger 51 [4] ✕ [5] Slot 2 Druid 50 [6] ✕ [7] Slot 3 Paladin 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 4; press 6; press 8; press Classes; press Necromancer 50; press Put; press Mage 50; press Put; press Rogue 50; press Put; press Ability bar; look"
```

```text
Call 26 of 75, run 2 of 40, about 0.4 hours played
Training hall | Character level 57 | 18 talent points to spend | 7362 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 57 | Slot 1 | Necromancer 50 | ✕ | Slot 2 | Mage 50 | ✕ | Slot 3 | Rogue 50 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Ability bar · 5 / 5 | 1 | Bone Spear | 3 mp | ✕ | 2 | Corpse Explosion | 4 mp | ✕ | 3 | Army of the Dead | 10 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Raise Dead | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Necromancer | 5 Raise Dead 4 mp | 1 Bone Spear 3 mp | 2 Corpse Explosion 4 mp | 3 Army of the Dead 10 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 57 [3] Slot 1 Necromancer 50 [4] ✕ [5] Slot 2 Mage 50 [6] ✕ [7] Slot 3 Rogue 50 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 18 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Raise Dead 4 mp [23] 1 Bone Spear 3 mp [24] 2 Corpse Explosion 4 mp [25] 3 Army of the Dead 10 mp [26] + Magic Missile 3 mp [27] + Arcane Blast 7 mp [28] + Blink 4 mp [29] + Mana Shield 3 mp [30] + Starfall 14 mp [31] + Backstab 2 mp [32] + Shadowstep 3 mp [33] + Mark for Death 3 mp [34] + Killing Spree 6 mp
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 3 Army of the Dead 10 mp; press + Arcane Blast; press Talents and builds; press Necromancer POINTS; more"
```

```text
Call 27 of 75, run 2 of 40, about 0.4 hours played
That was all of it.
Training hall | Character level 57 | 18 talent points to spend | 7362 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 57 | Slot 1 | Necromancer 50 | ✕ | Slot 2 | Mage 50 | ✕ | Slot 3 | Rogue 50 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 18 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Mage POINTS | Rogue POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart, it bursts for 4 dama ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 57 [3] Slot 1 Necromancer 50 [4] ✕ [5] Slot 2 Mage 50 [6] ✕ [7] Slot 3 Rogue 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Adventurer POINTS [14] Necromancer POINTS* [15] Mage POINTS [16] Rogue POINTS [17] + (Dark Pact) [18] + (Grave Dust)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 17; press 17; press 17; press 18; press 18; press 18; look"
```

```text
Call 28 of 75, run 2 of 40, about 0.4 hours played
Training hall | Character level 57 | 12 talent points to spend | 7362 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 57 | Slot 1 | Necromancer 50 | ✕ | Slot 2 | Mage 50 | ✕ | Slot 3 | Rogue 50 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Mage POINTS | Rogue POINTS | Necromancer tree · 6 points Reset | Tier 1 | Dark Pact | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Grave Dust | 3 / 3 | +3 max mana per rank. (+9 max mana total) | + | − | Tier 2 | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Yours | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Yours | When one of your Skeletons falls apart, it bursts for 4 damage, p ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 57 [3] Slot 1 Necromancer 50 [4] ✕ [5] Slot 2 Mage 50 [6] ✕ [7] Slot 3 Rogue 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS* [16] Mage POINTS [17] Rogue POINTS [18] Reset [19] − (Dark Pact) [20] − (Grave Dust) [21] + (Sturdy Bones) [22] + (Soul Harvest) [23] + (Sharp Bones) [24] + (Splinter)
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 23; press 23; press 23; press Mage POINTS; look; more"
```

```text
Call 29 of 75, run 2 of 40, about 0.4 hours played
...lus your spell power, on every enemy next to it. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Volatile | 0 / 3 | Corpse Explosion does 2 more damage per rank. | + | − | Shallow Graves | 0 / 3 | Corpses last 5 turns longer per rank. | + | − | Bone Archers | Milestone | Your Skeletons shoot at enemies up to 4 tiles away when nothing's next to them. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Sharpened Bone | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Rabble | 0 / 3 | Army of the Dead lasts 3 turns longer per rank. | + | − | Grim Harvest | Milestone | Corpse Explosion heals you 2 for each enemy it hits. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above, and Necromancer level 75 | Deathly | 0 / 3 | +5% spell damage per rank. | + | − | Unliving | 0 / 3 | +4 max Health and +2 max mana per rank. | + | − | Bone Prison | Milestone | Bone Spear Roots everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Necromancer level 100, and the Necromancer's capstone trial | Lord of the Dead | Milestone | Capstone. Your summons add your spell power to every hit, and Skeletons from Raise Dead stay until they die. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Final Gift comes free with it: When one of your Skeletons falls apart, it bursts for 4 damage, plus your spell power, on every enemy next to it.
Training hall | Character level 57 | 9 talent points to spend | 7362 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 57 | Slot 1 | Necromancer 50 | ✕ | Slot 2 | Mage 50 | ✕ | Slot 3 | Rogue 50 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Mage POINTS | Rogue POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedba ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 57 [3] Slot 1 Necromancer 50 [4] ✕ [5] Slot 2 Mage 50 [6] ✕ [7] Slot 3 Rogue 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS [16] Mage POINTS* [17] Rogue POINTS [18] + (Focus) [19] + (Deep Reserves)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 19; press 19; press 19; look"
```

```text
Call 30 of 75, run 2 of 40, about 0.4 hours played
Training hall | Character level 57 | 6 talent points to spend | 7362 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 57 | Slot 1 | Necromancer 50 | ✕ | Slot 2 | Mage 50 | ✕ | Slot 3 | Rogue 50 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Mage POINTS | Rogue POINTS | Mage tree · 3 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 57 [3] Slot 1 Necromancer 50 [4] ✕ [5] Slot 2 Mage 50 [6] ✕ [7] Slot 3 Rogue 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS [16] Mage POINTS* [17] Rogue POINTS [18] Reset [19] + (Focus) [20] − (Deep Reserves) [21] + (Arcane Mind) [22] + (Blastcraft)
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 21; press 21; press 21; look"
```

```text
Call 31 of 75, run 2 of 40, about 0.4 hours played
Training hall | Character level 57 | 3 talent points to spend | 7362 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 57 | Slot 1 | Necromancer 50 | ✕ | Slot 2 | Mage 50 | ✕ | Slot 3 | Rogue 50 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Mage POINTS | Rogue POINTS | Mage tree · 6 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Yours | Whe ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 57 [3] Slot 1 Necromancer 50 [4] ✕ [5] Slot 2 Mage 50 [6] ✕ [7] Slot 3 Rogue 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS [16] Mage POINTS* [17] Rogue POINTS [18] Reset [19] + (Focus) [20] − (Arcane Mind) [21] + (Blastcraft) [22] + (Studious) [23] + (Long Blink)
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 22; press 22; press 22; key Escape; items"
```

```text
Call 32 of 75, run 2 of 40, about 0.4 hours played
ON YOU: [ring] Hunter's Ring (rare, level 51, ring): +20% gold found, +5 mana, +14 Health | [weapon] Sullen Mace (rare, level 52, weapon): 12–14 damage, +4% dodge, +3 spell power, +2 weapon damage | [chest] Raven Chain Shirt (rare, level 49, chest): +4 armor, +5 mana, +4% dodge, +13 Health | [helmet] Ashen Leather Cap (rare, level 52, helmet): +7 Health, +3 spell power, +4 armor | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Gallows Amulet (rare, level 51, amulet): +14 Health, +4% dodge | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Border Ring (rare, level 49, ring): +5 mana, +3 spell power, +20% gold found | [offhand] Old Buckler (rare, level 52, offhand): +8 armor, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Gallows Ring (rare, level 48, ring): +4% crit chance, +13 Health, +20% gold found {if equipped: +13 Health, -5 mana, -3 spell power} | Buckler of the Fox (magic, level 72, offhand): +4 armor, +4% dodge {if equipped: -4 armor, -3 spell power, -6 % of a monster hit turned away} | Amulet of the Mind (magic, level 72, amulet): +6 mana {if equipped: -14 Health, +6 mana} | Tome of Precision (magic, level 67, offhand): +10% spell damage, +3 spell power, +4% crit chance {if equipped: -8 armor, -14 % of a monster hit turned away} | Sharp Bow (magic, level 65, weapon): 8–17 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 weapon damage {if equipped: -0.5 damage, -8 armor, -6 spell power, -14 % of a monster hit turned away} | Short Sword of the Fox (magic, level 64, weapon): 11–16 damage, +4% dodge {if equipped: -1.5 damage, -3 spell power} | Cinderlash (unique, level 64, weapon): 8–22 damage, Your weapon hits set enemies Burning for 5 damage a turn, Whatever you kill bursts, doing 5 damage to everything next to it, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. {if equipped: -3 spell power} | Sharp Mace (magic, level 62, weapon): 13–16 damage, +2 weapon damage {if equipped: +1.5 damage, -3 spell power} | Sturdy Chain Shirt (magic, level 62, chest): +9 armor {if equipped: -13 Health, +5 armor, -5 mana} | Jerkin of Vigor (magic, level 62, chest): +29 Health {if equipped: +16 Health, -4 armor, -5 mana, -6 % of a monster hit turned away} | Dusk Leather Cap (rare, level 57, helmet): +8 Health, +4% dodge, +5 mana, +4% crit chance {if equipped: +1 Health, -4 armor, +5 mana, -3 spell power, -6 % of a monster hit turned away} | Iron Gloves (rare, level 56, gloves): +2% crit chance, +3 spell power, +2 weapon damage {if equipped: +1 damage, +3 spell power} | Grim Gloves (rare, level 55, gloves): +6% crit chance, +21% gold found, +4% dodge {if equipped: -1 damage} | Ring of Fortune (magic, level 53, ring): +21% chance of magic or better gear {if equipped: -5 mana, -3 spell power} | Gilded Amulet (magic, level 53, amulet): +21% gold found {if equipped: -14 Health} | Proud Boots (rare, level 52, boots): +6% dodge, +14 Health {if equipped: +2 Health, -3 armor, -5 % of a monster hit turned away} | Restless Boots (rare, level 52, boots): +2% dodge, +14 Health, +4 armor {if equipped: +2 Health, +1 armor} | Weathered Leather Cap (rare, level 51, helmet): +7 Health, +3 spell power, +20% chance of magic or better gear {if equipped: -4 armor, -6 % of a monster hit turned away} (and 345 more, lower level)
Millbrook | Biscuit | 7362 gold | Character level 57 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: Siege ladders from Tobin (under Around town) opens the way to The Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband, 26 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "wear Old Staff; enter delve; idle; more"
```

```text
Call 33 of 75, run 3 of 40, about 0.7 hours played
You equip Old Staff (level 52) instead of Sullen Mace. It needs both hands, so Old Buckler has come off.
You fell on floor 75 of the Delve (A Rotwood Treant got you), so the run is over: 912 kills in all.
...n a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Milestone | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above, and Mage level 75 | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Arcane Feedback comes free with it: When a spell kills 2 or more enemies at once, you get half its mana cost back.
You fell | Back to town | A Rotwood Treant got you | From floor 1 down to floor 75 | That's the deepest you've been. It was floor 72. | Kept 16,370 experience and 31 of 62 gold | Lost everything else you found since the last landing | Already up in the bucket: 2,638 gold and 68 items | The strays following you bolted when you fell. | 1 piece of town business waiting at the town hall. | Pip pinned something new on the notice board. | The pet house needs mucking out: the pets are getting glum twice as fast. | Buckler | Amulet of Precision | Bow of the Mind | Sharp Mace | Sullen Short Sword | Buckler | Sharp Greataxe | Maul of Vigor | Gilded Ring | Iron Amulet | Short Sword of Precision | Gloves | Mace of the Mind | Maul of the Fox | Gloves of the Mind | Hand Axe of the Fox | Sharp Hand Axe | Sharp Hand Axe | Sharp Maul | Bright Bow | Faithful Chain Shirt | Ring of the Scholar | Forgemaster's Maul | Leather Cap of the Mind | Harvest Short Sword | Staff | Gloves | Sharp Maul | Short Sword of Precision | Chain Shirt | Staff of Vigor | Boots | Greataxe of Vigor | Gloves | Sturdy Leather Cap | Tome | Ring of Vigor | Hand Axe of Precision | Chief's Cleaver | Short Sword of Embers | Amulet of the Scholar | Ashen Maul | Jerkin | Winter Greataxe | Nameless Amulet | Leather Cap | Tome | Gravedigger's Gloves | Honest Chain Shirt | Jerkin of the Mind | Chain Shirt | Hand Axe of Vigor | Quiet ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press Back to town; say Necro/Mage/Rogue: 75, my deepest, with zero healing on the bar. A Rotwood Treant ended it. That one did surprise me. Three trips: 72, 67, 75. Builds look close.; go The old well; press How deep; more; key Escape; go Training hall; press Last run; more"
```

```text
Call 34 of 75, run 3 of 40, about 0.7 hours played
Noted.
... Tome | Bow of Vigor | Amulet of Fortune | The Captain's Tricorn | Jerkin of Embers | Moonlit Hand Axe | Maul of the Fox | Bright Gloves | Chain Shirt | Hand Axe of Precision | Ashen Leather Cap | Tome of the Mind | Sturdy Leather Cap | Chief's Cleaver | Maul of Vigor | Gloves of the Fox | What did the work | Damage Arcane Blast 74%, Skeleton 17%, Bone Spear 7%, Spell Echo 2%, Your weapon 1% | Healing Stairs 53%, Potions 47% | Mana Kills 47%, Catch Breath 16%, Stairs 12%, Arcane Feedback 11%, Critical hits 10% | Hits taken by you 71%, Skeleton 29%
That was all of it.
Training hall | Character level 58 | 10031 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 58 | Slot 1 | Necromancer 52 | ✕ | Slot 2 | Mage 51 | ✕ | Slot 3 | Rogue 51 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 75. You fell. | Damage 14,481 | Arcane Blast | 10,728 · 74% | Skeleton | 2,427 · 17% | Bone Spear | 942 · 7% | Spell Echo | 226 · 2% | Your weapon | 121 · 1% | Healing 534 | Stairs | 282 · 53% | Potions | 252 · 47% | Mana 4,349 | Kills | 2,058 · 47% | Catch Breath | 705 · 16% | Stairs | 526 · 12% | Arcane Feedback | 496 · 11% | Critical hits | 419 · 10% | Potions | 145 · 3% | Hits taken by 947 | You | 675 · 71% | Skeleton | 272 · 29%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 58 [3] Slot 1 Necromancer 52 [4] ✕ [5] Slot 2 Mage 51 [6] ✕ [7] Slot 3 Rogue 51 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 4; press 6; press 8; key Escape; go The old well; press How deep; more; key Escape; enter Cinderdeep; idle; more"
```

```text
Call 35 of 75, run 4 of 40, about 0.7 hours played
That was all of it.
You read an Escape Scroll, so the run is over: 48 kills in all.
That was all of it.
Back in town | Back to town | Reached floor 4 · 48 kills · 59 XP earned (kept) | Banked 32 gold, 4 Cinderstone and brought home 5 items (see your cottage). | Lowest Health: 9 of 104 · 5 Health Potions used | Town business: Wolves at the flock. The clerk has it at the town hall. | 1 thing waiting on the notice board. | Corwin Ashby, a retired soldier, has asked to move to Millbrook. The dossier's at the town hall. | The pet house needs mucking out: the pets are getting glum twice as fast. | Short Sword of the Mind | Sharp Bow | Gloves of Embers | Crooked Buckler | Solemn Gloves | What did the work | Damage Your weapon 100% | Healing Potions 73%, Stairs 27% | Hits taken by you 100% | Never used Catch Breath
BUTTONS: [1] Back to town
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "say My mistake: I pulled all three classes out and walked into Cinderdeep with none. The game let me go without a word. An empty-slot warning would have saved me.; press Back to town; go Training hall; press Classes; press Warrior 53; press Put; press Priest 52; press Put; press Pyromancer 52; press Put; press Ability bar; look"
```

```text
Call 36 of 75, run 4 of 40, about 0.7 hours played
Noted.
Training hall | Character level 58 | 18 talent points to spend | 10063 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 58 | Slot 1 | Warrior 53 | ✕ | Slot 2 | Priest 52 | ✕ | Slot 3 | Pyromancer 52 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Ability bar · 5 / 5 | 1 | War Cry | 4 mp | ✕ | 2 | Charge | 5 mp | ✕ | 3 | Cleave | 5 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Iron Strike | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 5 Iron Strike 4 mp | 1 War Cry 4 mp | 2 Charge 5 mp | 3 Cleave 5 mp | Priest | + Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 58 [3] Slot 1 Warrior 53 [4] ✕ [5] Slot 2 Priest 52 [6] ✕ [7] Slot 3 Pyromancer 52 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 18 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Iron Strike 4 mp [23] 1 War Cry 4 mp [24] 2 Charge 5 mp [25] 3 Cleave 5 mp [26] + Mend 5 mp [27] + Blessing 5 mp [28] + Guardian Spirit 7 mp [29] + Radiance 8 mp [30] + Consecrate 8 mp [31] + Firebolt 3 mp [32] + Fireball 8 mp [33] + Wildfire 6 mp [34] + Flashfire 8 mp
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 1 War Cry 4 mp; press 2 Charge 5 mp; press 3 Cleave 5 mp; press + Mend; press + Guardian Spirit; press + Fireball; key Escape; enter Cinderdeep; idle; more"
```

```text
Call 37 of 75, run 5 of 40, about 0.8 hours played
Dungeon cleared! The run is over: 294 kills in all.
That was all of it.
Dungeon cleared | Back to town | Reached floor 21 · 294 kills · 3088 XP earned (kept) | Banked 426 gold, 31 Cinderstone and brought home 20 items (see your cottage). | Lowest Health: 37 of 108 · 3 Health Potions and 3 Mana Potions used | An ember bat followed you home, but the pet house is full. It wandered off again. | Iron Will doesn't count this time: you drank a potion. | 2 pieces of town business waiting at the town hall. | A row has started on the notice board: Fisher against Marla Tillwright. | The pet house needs mucking out: the pets are getting glum twice as fast. | Helped the Nervous Cartographer done. Hand it in at the job board. | Chain Shirt of Vigor | Gilded Amulet | Hand Axe of Vigor | Sturdy Tome | Chain Shirt | Greataxe of the Fox | Sturdy Buckler | Short Sword of Embers | Spiteful Boots | Gallows Short Sword | Buckler of Embers | Mace of Embers | Chain Shirt of the Fox | Jerkin of the Mind | Staff | Sharp Greataxe | Maul of the Mind | Sharp Greataxe | Band of First Blood | Short Sword of Embers | What did the work | Damage Fireball 36%, Iron Strike 31%, Your weapon 31%, Burning 2% | Healing Mend 96%, Potions 2%, Stairs 2% | Mana Getting hit 72%, Kills 17%, Catch Breath 7%, Stairs 3%, Potions 2% | Hits taken by you 87%, Guard 13%
BUTTONS: [1] Back to town
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "say Cinderdeep for comparison: 426 gold, 3,088 XP, 31 Cinderstone, 20 items. A delve trip pays about 2,500 gold and 7k to 19k XP but no Cinderstone at all. Delve for levels and gold, dungeons for supplies.; press Back to town; go Training hall; press 4; press 6; press 8; press Classes; press Esotericist; press Put; press Apothecary; press Put; press Pyromancer 52; press Put; press Ability bar; look"
```

```text
Call 38 of 75, run 5 of 40, about 0.8 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 58 | 18 talent points to spend | 10489 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 58 | Slot 1 | Priest 52 | ✕ | Slot 2 | Esotericist 50 | ✕ | Slot 3 | Apothecary 50 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Classes | Adventurer 58POINTS | always | Warrior 53 | Pyromancer 52 | Mage 51 | Priest 52POINTS | slot 1 | Druid 50 | Rogue 51 | Paladin 50 | Necromancer 52 | Esotericist 50POINTS | slot 2 | Ranger 51 | Apothecary 50POINTS | slot 3 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Priest | Esotericist | Apothecary | Pyromancer 52 | 1,552 of 3,228 XP | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +1 spell power · next point at level 73 | +0% crit per level (+1.4% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 3–5, plus your spell power · Burning 2 a turn for 3 turns | Fireball Spell 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles away. Everything in the 3x3 blast gets hit an ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 58 [3] Slot 1 Priest 52 [4] ✕ [5] Slot 2 Esotericist 50 [6] ✕ [7] Slot 3 Apothecary 50 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 18 [12] Last run [13] Adventurer 58POINTS always [14] Warrior 53 [15] Pyromancer 52* [16] Mage 51 [17] Priest 52POINTS slot 1 [18] Druid 50 [19] Rogue 51 [20] Paladin 50 [21] Necromancer 52 [22] Esotericist 50POINTS slot 2 [23] Ranger 51 [24] Apothecary 50POINTS slot 3 [25] Priest [26] Esotericist [27] Apothecary
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 25; press Ability bar; look"
```

```text
Call 39 of 75, run 5 of 40, about 0.8 hours played
Training hall | Character level 58 | 18 talent points to spend | 10489 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 58 | Slot 1 | Pyromancer 52 | ✕ | Slot 2 | Esotericist 50 | ✕ | Slot 3 | Apothecary 50 | ✕ | Classes | Ability bar 2 | Talents and builds 18 | Last run | Ability bar · 3 / 5 | 1 | Empty | 2 | Empty | 3 | Reprise | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Recollection | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Esotericist | 5 Recollection 2 mp | 3 Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Apothecary | + Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 58 [3] Slot 1 Pyromancer 52 [4] ✕ [5] Slot 2 Esotericist 50 [6] ✕ [7] Slot 3 Apothecary 50 [8] ✕ [9] Classes [10] Ability bar 2* [11] Talents and builds 18 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] + Throw Rock 2 mp [17] + Bandage 3 mp [18] 4 Catch Breath 0 mp [19] + Power Strike 3 mp [20] + Firebolt 3 mp [21] + Fireball 8 mp [22] + Wildfire 6 mp [23] + Flashfire 8 mp [24] 5 Recollection 2 mp [25] 3 Reprise 4 mp [26] + Litany 6 mp [27] + Forgotten Rite 10 mp [28] + Salve 4 mp [29] + Field Brew 6 mp [30] + Acid Flask 6 mp [31] + Panacea 8 mp
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 5 Recollection 2 mp; press + Fireball; press + Salve; press + Acid Flask; press Talents and builds; press Esotericist POINTS; more"
```

```text
Call 40 of 75, run 5 of 40, about 0.8 hours played
That was all of it.
Training hall | Character level 58 | 18 talent points to spend | 10489 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 58 | Slot 1 | Pyromancer 52 | ✕ | Slot 2 | Esotericist 50 | ✕ | Slot 3 | Apothecary 50 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 18 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Esotericist POINTS | Apothecary POINTS | Esotericist tree · 0 points | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise covers your next two a ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 58 [3] Slot 1 Pyromancer 52 [4] ✕ [5] Slot 2 Esotericist 50 [6] ✕ [7] Slot 3 Apothecary 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Adventurer POINTS [14] Pyromancer POINTS [15] Esotericist POINTS* [16] Apothecary POINTS [17] + (Studious) [18] + (Obscure Lore)
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 17; press 17; press 17; press 18; press 18; press 18; press Pyromancer POINTS; look"
```

```text
Call 41 of 75, run 5 of 40, about 0.8 hours played
Training hall | Character level 58 | 12 talent points to spend | 10489 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 58 | Slot 1 | Pyromancer 52 | ✕ | Slot 2 | Esotericist 50 | ✕ | Slot 3 | Apothecary 50 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Esotericist POINTS | Apothecary POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a t ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 58 [3] Slot 1 Pyromancer 52 [4] ✕ [5] Slot 2 Esotericist 50 [6] ✕ [7] Slot 3 Apothecary 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Pyromancer POINTS* [16] Esotericist POINTS [17] Apothecary POINTS [18] + (Kindling) [19] + (Hot Hands)
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 19; press 19; press 19; press Apothecary POINTS; look"
```

```text
Call 42 of 75, run 5 of 40, about 0.8 hours played
Training hall | Character level 58 | 9 talent points to spend | 10489 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 58 | Slot 1 | Pyromancer 52 | ✕ | Slot 2 | Esotericist 50 | ✕ | Slot 3 | Apothecary 50 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 18 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Esotericist POINTS | Apothecary POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 58 [3] Slot 1 Pyromancer 52 [4] ✕ [5] Slot 2 Esotericist 50 [6] ✕ [7] Slot 3 Apothecary 50 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Pyromancer POINTS [16] Esotericist POINTS [17] Apothecary POINTS* [18] + (Herbalism) [19] + (Hardy)
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 19; press 19; press 19; press 18; press 18; press 18; key Escape; enter delve; idle; more"
```

```text
Call 43 of 75, run 6 of 40, about 1.0 hours played
You fell on floor 60 of the Delve (A Cutpurse got you), so the run is over: 724 kills in all.
... | Spend 9 more points above | Measured Dose | 0 / 3 | Panacea comes back 3 turns sooner per rank. | + | − | Iron Stomach | 0 / 3 | +1 armor per rank. | + | − | Bottled Mana | Milestone | Field Brew also makes a Mana Potion. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Cure-all | 0 / 3 | Panacea heals 5% more of your max Health per rank. | + | − | Wide Splash | 0 / 3 | Acid Flask comes back a turn sooner per rank. | + | − | Field Medic | Milestone | Salve costs no mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Apothecary level 75 | Vitality | 0 / 3 | +5 max Health per rank. | + | − | Distillation | 0 / 3 | Your potions do 10% more per rank. | + | − | Steady Pour | Milestone | Field Brew works twice a floor. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Apothecary level 100, and the Apothecary's capstone trial | Philosopher's Draught | Milestone | Capstone. Every potion you drink fills the other bar by the same share: Health Potions give mana, Mana Potions give Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Bigger Boom comes free with it: Fireball's blast grows to 5x5.
You fell | Back to town | A Cutpurse got you | From floor 1 down to floor 60 | Your deepest is floor 75. | Kept 7,632 experience and 106 of 212 gold | Kept your best find: Ashen Jerkin | Lost everything else you found since the last landing | Already up in the bucket: 2,435 gold and 64 items | The strays following you bolted when you fell. | 2 pieces of town business waiting at the town hall. | Marla Tillwright pinned something new on the notice board. | The pet house needs mucking out: the pets are getting glum twice as fast. | There's room for 500 pieces in your stash, so Peg bought the 22 worth least for 94 gold. | Buckler | Buckler | Tome of Embers | Gilded Amulet | Quiet Leather Cap | Gloves | Short Sword of Precision | Hollow Tome | Sharp Bow | Wayward Tome | Short Sword of the Mind | Tome | Greataxe of Embers | Gloves of Embers | Amulet of the Mind | Widow's Bow | Greataxe of Precision | Amulet of Vigor | Tome | Staff of the Mind | Gloves | Tome | Ring of Fortune | Gilded Amulet | Boots of Fortune | Maul of Precision | Chain Shirt | Sharp Hand Axe | Mace of Vigor | Iron Amulet | The Fence's Gloves | Boots of the Mind | Sharp Short Sword | Staff of Vigor | Short Sword of the Mind | Boots | Gallows Hand Axe | Iron Leather Cap | Solemn Tome | Tome | Ashen Tome | Mace of the Mind | Gloves of Precision | Lucky Gloves | Buckler of Embers | Dusk Short Sword | Maul of Embers | M ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press Back to town; say Pyro/Esotericist/Apothecary: floor 60, a Cutpurse, my shallowest. Not surprised, three half-trees glued together. Also the stash hit 500 and Peg auto-sold 22 pieces.; go The old well; press How deep; look"
```

```text
Call 44 of 75, run 6 of 40, about 1.0 hours played
Noted.
The old well | 13124 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | The deepest each set of classes has got, and the level you were. The one you've got on is marked. | Floor Classes Your level Trips | 75 Necromancer, Mage, Rogue 58 1 | 72 Warrior, Priest, Pyromancer 56 1 | 67 Ranger, Druid, Paladin 57 1 | 60 Pyromancer, Esotericist, Apothecary 59 1
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder [4] How deep*
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "key Escape; items"
```

```text
Call 45 of 75, run 6 of 40, about 1.0 hours played
ON YOU: [ring] Hunter's Ring (rare, level 51, ring): +20% gold found, +5 mana, +14 Health | [weapon] Old Staff (rare, level 52, weapon): 3–5 damage, two-handed, +20% spell damage, +8 spell power, +2 mana each time you kill something, +5 mana, +4% dodge | [chest] Raven Chain Shirt (rare, level 49, chest): +4 armor, +5 mana, +4% dodge, +13 Health | [helmet] Ashen Leather Cap (rare, level 52, helmet): +7 Health, +3 spell power, +4 armor | [gloves] Gloves of the Long Grudge (unique, level 26, gloves): +2% crit chance, Your hits do 25% more damage while you're under half Health, +1 weapon damage, They remember every hit you've taken, and they want a word about it. | [amulet] Gallows Amulet (rare, level 51, amulet): +14 Health, +4% dodge | [boots] Bright Boots (rare, level 44, boots): +2% dodge, +3 armor, +3% crit chance, +12 Health | [ring2] Border Ring (rare, level 49, ring): +5 mana, +3 spell power, +20% gold found
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Midnight Chain Shirt (rare, level 50, chest): +8 armor, +4% crit chance, +3 spell power {if equipped: -13 Health, +4 armor, -5 mana, +3 spell power, +8 % of a monster hit turned away} | ▲ Gravedigger's Gloves (unique, level 41, gloves): +2% crit chance, +2 weapon damage, +6 Health, They're worn through at the knuckles. He dug a lot, and he argued more. {if equipped: +1 damage, +6 Health} | Buckler of the Fox (magic, level 72, offhand): +4 armor, +4% dodge {if equipped: +4 armor, -5 mana, -8 spell power, +8 % of a monster hit turned away} | Amulet of the Mind (magic, level 72, amulet): +6 mana {if equipped: -14 Health, +6 mana} | Chief's Cleaver (unique, level 72, weapon): 15–30 damage, +10 mana, +12 Health, This is the Goblin Chief's own axe. It's still a bit sticky. {if equipped: +18.5 damage, +12 Health, +5 mana, -8 spell power} | Maul of Vigor (magic, level 72, weapon): 21–27 damage, two-handed, +18 Health {if equipped: +20 damage, +18 Health, -5 mana, -8 spell power} | Gloves of the Fox (magic, level 72, gloves): +2% crit chance, +4% dodge {if equipped: -1 damage} | Tome of Precision (magic, level 67, offhand): +10% spell damage, +3 spell power, +4% crit chance {if equipped: -5 mana, -5 spell power} | Sharp Bow (magic, level 65, weapon): 8–17 damage, two-handed, Shoots anything in sight up to 5 tiles away, +2 weapon damage {if equipped: +10.5 damage, -5 mana, -8 spell power} | Sturdy Leather Cap (magic, level 65, helmet): +8 Health, +4 armor {if equipped: +1 Health, -3 spell power} | Short Sword of the Fox (magic, level 64, weapon): 11–16 damage, +4% dodge {if equipped: +9.5 damage, -5 mana, -8 spell power} | Sturdy Chain Shirt (magic, level 62, chest): +9 armor {if equipped: -13 Health, +5 armor, -5 mana, +9 % of a monster hit turned away} | Ashen Leather Cap (rare, level 62, helmet): +24 Health, +4% dodge {if equipped: +17 Health, -4 armor, -3 spell power, -11 % of a monster hit turned away} | Band of First Blood (unique, level 56, ring): Your hits do 20% more damage to enemies that haven't been hurt yet, +2% crit chance, Whoever strikes first strikes hardest. The ring insists on it. {if equipped: -5 mana, -3 spell power} | Ring of Fortune (magic, level 53, ring): +21% chance of magic or better gear {if equipped: -5 mana, -3 spell power} | Gilded Amulet (magic, level 53, amulet): +21% gold found {if equipped: -14 Health} | Proud Boots (rare, level 52, boots): +6% dodge, +14 Health {if equipped: +2 Health, -3 armor, -8 % of a monster hit turned away} | Restless Boots (rare, level 52, boots): +2% dodge, +14 Health, +4 armor {if equipped: +2 Health, +1 armor, +2 % of a monster hit turned away} (and 482 more, lower level)
Millbrook | Biscuit | 13124 gold | Character level 59 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Siege ladders from Tobin (under Around town) opens the way to The Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband, 61 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "wear Chief's Cleaver; wear Ashen Leather Cap 62; wear Gravedigger's Gloves; wear Band of First Blood; wear Old Buckler 52; say Chief's Cleaver, 15 to 30 damage at level 72, against my 12 to 14 mace. That is the best thing I have found all game and it made me grin.; go Training hall; press 4; press 6; press 8; press Classes; press Warrior; press Put; press Priest; press Put; press Pyromancer; press Put; press Ability bar; look"
```

```text
Call 46 of 75, run 6 of 40, about 1.0 hours played
You equip Chief's Cleaver (level 72) instead of Old Staff. You have another Chief's Cleaver at level 32: say the level to pick that one.
You equip Ashen Leather Cap (level 62) instead of Ashen Leather Cap.
You equip Gravedigger's Gloves (level 41) instead of Gloves of the Long Grudge. You have another Gravedigger's Gloves at level 1: say the level to pick that one.
You equip Band of First Blood (level 56) instead of Border Ring.
You equip Old Buckler (level 52).
Noted.
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 59 | 13 talent points to spend | 13124 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 59 | Slot 1 | Esotericist 50 | ✕ | Slot 2 | Warrior 53 | ✕ | Slot 3 | Priest 52 | ✕ | Classes | Ability bar | Talents and builds 13 | Last run | Classes | Adventurer 59POINTS | always | Warrior 53POINTS | slot 2 | Pyromancer 53 | Mage 51 | Priest 52POINTS | slot 3 | Druid 50 | Rogue 51 | Paladin 50 | Necromancer 52 | Esotericist 50POINTS | slot 1 | Ranger 51 | Apothecary 50 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Esotericist (6 points) | Warrior | Priest | Whoever you take out, their talent points come back to you to spend again. | Pyromancer 53 | 1,237 of 3,551 XP | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +1 spell power · next point at level 73 | +0% crit per level (+1.5% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 3–5, plus your spell power · Burning 2 a turn for 3 turns | Fireball Spell 8 mana · 3 turn cooldown  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 59 [3] Slot 1 Esotericist 50 [4] ✕ [5] Slot 2 Warrior 53 [6] ✕ [7] Slot 3 Priest 52 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 13 [12] Last run [13] Adventurer 59POINTS always [14] Warrior 53POINTS slot 2 [15] Pyromancer 53* [16] Mage 51 [17] Priest 52POINTS slot 3 [18] Druid 50 [19] Rogue 51 [20] Paladin 50 [21] Necromancer 52 [22] Esotericist 50POINTS slot 1 [23] Ranger 51 [24] Apothecary 50 [25] Esotericist (6 points) [26] Warrior [27] Priest
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 25; press Ability bar; look"
```

```text
Call 47 of 75, run 6 of 40, about 1.0 hours played
Training hall | Character level 59 | 19 talent points to spend | 13124 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 59 | Slot 1 | Pyromancer 53 | ✕ | Slot 2 | Warrior 53 | ✕ | Slot 3 | Priest 52 | ✕ | Classes | Ability bar 1 | Talents and builds 19 | Last run | Ability bar · 4 / 5 | 1 | War Cry | 4 mp | ✕ | 2 | Charge | 5 mp | ✕ | 3 | Empty | 4 | Catch Breath | 0 mp | ✕ | 5 | Iron Strike | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Warrior | 5 Iron Strike 4 mp | 1 War Cry 4 mp | 2 Charge 5 mp | + Cleave 5 mp | Priest | + Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 59 [3] Slot 1 Pyromancer 53 [4] ✕ [5] Slot 2 Warrior 53 [6] ✕ [7] Slot 3 Priest 52 [8] ✕ [9] Classes [10] Ability bar 1* [11] Talents and builds 19 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] + Firebolt 3 mp [22] + Fireball 8 mp [23] + Wildfire 6 mp [24] + Flashfire 8 mp [25] 5 Iron Strike 4 mp [26] 1 War Cry 4 mp [27] 2 Charge 5 mp [28] + Cleave 5 mp [29] + Mend 5 mp [30] + Blessing 5 mp [31] + Guardian Spirit 7 mp [32] + Radiance 8 mp [33] + Consecrate 8 mp
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 1 War Cry 4 mp; press 2 Charge 5 mp; press + Fireball; press + Mend; press + Guardian Spirit; press Talents and builds; press Warrior POINTS; look"
```

```text
Call 48 of 75, run 6 of 40, about 1.0 hours played
Training hall | Character level 59 | 19 talent points to spend | 13124 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 59 | Slot 1 | Pyromancer 53 | ✕ | Slot 2 | Warrior 53 | ✕ | Slot 3 | Priest 52 | ✕ | Classes | Ability bar | Talents and builds 19 | Last run | Talents · 19 of 19 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Warrior POINTS | Priest POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free o ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 59 [3] Slot 1 Pyromancer 53 [4] ✕ [5] Slot 2 Warrior 53 [6] ✕ [7] Slot 3 Priest 52 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 19* [12] Last run [13] Adventurer POINTS [14] Pyromancer POINTS [15] Warrior POINTS* [16] Priest POINTS [17] + (Heavy Blows) [18] + (Thick Skin)
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 17; press 17; press 17; press 18; press 18; press 18; look"
```

```text
Call 49 of 75, run 6 of 40, about 1.0 hours played
Training hall | Character level 59 | 13 talent points to spend | 13124 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 59 | Slot 1 | Pyromancer 53 | ✕ | Slot 2 | Warrior 53 | ✕ | Slot 3 | Priest 52 | ✕ | Classes | Ability bar | Talents and builds 13 | Last run | Talents · 13 of 19 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Warrior POINTS | Priest POINTS | Warrior tree · 6 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Iron Strike hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Yours | All Guard you gain is 25% bigger, from any class. | Free once ti ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 59 [3] Slot 1 Pyromancer 53 [4] ✕ [5] Slot 2 Warrior 53 [6] ✕ [7] Slot 3 Priest 52 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 13* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Pyromancer POINTS [16] Warrior POINTS* [17] Priest POINTS [18] Reset [19] − (Heavy Blows) [20] − (Thick Skin) [21] + (Rallying Cry) [22] + (Battle Rhythm) [23] + (Wide Cleave) [24] + (Iron Skin)
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 24; press 24; press 24; press Priest POINTS; press Greater Mend; look"
```

```text
Call 50 of 75, run 6 of 40, about 1.0 hours played
Training hall | Character level 59 | 9 talent points to spend | 13124 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 59 | Slot 1 | Pyromancer 53 | ✕ | Slot 2 | Warrior 53 | ✕ | Slot 3 | Priest 52 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 19 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Warrior POINTS | Priest POINTS | Priest tree · 1 point Reset | Tier 1 | Greater Mend | 1 / 3 | Mend heals 2 more per rank. (+2 healing total) | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 2 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 5 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Mil ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 59 [3] Slot 1 Pyromancer 53 [4] ✕ [5] Slot 2 Warrior 53 [6] ✕ [7] Slot 3 Priest 52 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Pyromancer POINTS [16] Warrior POINTS [17] Priest POINTS* [18] Reset [19] + (Greater Mend) [20] − (Greater Mend) [21] + (Devotion)
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 19; press 19; press Pyromancer POINTS; press Hot Hands; look"
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "look"
```

```text
Call 51 of 75, run 6 of 40, about 1.0 hours played
Training hall | Character level 59 | 6 talent points to spend | 13124 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 59 | Slot 1 | Pyromancer 53 | ✕ | Slot 2 | Warrior 53 | ✕ | Slot 3 | Priest 52 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 19 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Pyromancer POINTS | Warrior POINTS | Priest POINTS | Pyromancer tree · 1 point Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 1 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (1 a turn total) | + | − | Tier 2 | Spend 2 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 5 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 59 [3] Slot 1 Pyromancer 53 [4] ✕ [5] Slot 2 Warrior 53 [6] ✕ [7] Slot 3 Priest 52 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Pyromancer POINTS* [16] Warrior POINTS [17] Priest POINTS [18] Reset [19] + (Kindling) [20] + (Hot Hands) [21] − (Hot Hands)
```

```text
Call 52 of 75, run 6 of 40, about 1.0 hours played
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 59 [3] Slot 1 Pyromancer 53 [4] ✕ [5] Slot 2 Warrior 53 [6] ✕ [7] Slot 3 Priest 52 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Pyromancer POINTS* [16] Warrior POINTS [17] Priest POINTS [18] Reset [19] + (Kindling) [20] + (Hot Hands) [21] − (Hot Hands)
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press 20; press 20; press 19; press 19; press 19; key Escape; enter delve; idle; more"
```

```text
Call 53 of 75, run 7 of 40, about 1.2 hours played
You fell on floor 67 of the Delve (A Crossbowman got you), so the run is over: 804 kills in all.
...a turn per rank. | + | − | Fuel | Milestone | Gain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 8 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 11 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 14 more points above, and Pyromancer level 75 | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 17 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
You fell | Back to town | A Crossbowman got you | From floor 1 down to floor 67 | Your deepest is floor 75. | Kept 9,845 experience and 45 of 90 gold | Kept your best find: Maul of the Mind | Lost everything else you found since the last landing | Already up in the bucket: 2,059 gold and 64 items | The strays following you bolted when you fell. | Town business: The county wants its due. The clerk has it at the town hall. | Sabine pinned something new on the notice board. | The pet house needs mucking out: the pets are getting glum twice as fast. | There's room for 500 pieces in your stash, so Peg bought the 64 worth least for 447 gold. | Chain Shirt | Maul of the Mind | Sturdy Jerkin | Boots | Jerkin | Hand Axe of the Mind | Amulet of the Scholar | Moonlit Mace | Short Sword of the Mind | Sharp Mace | Short Sword of the Mind | Staff of the Fox | Gloves of Precision | Staff | Staff of Vigor | Gallows Amulet | Forgemaster's Maul | Gloves | Greataxe of the Mind | Boots of Embers | Tome of the Mind | Buckler of Precision | Buckler | Tome | Gloves | Amulet of Precision | Bow of Embers | Staff | Sharp Greataxe | Bow of the Mind | Gloves | Chain Shirt of Precision | Bow of the Mind | Amulet of Fortune | Buckler of Vigor | Buckler of Vigor | Jerkin | Buckler of Precision | Ring of the Fox | Mace of Embers | Short Sword of Precision | Moonlit Boots | Maul of the Fox | Leather Cap | Jerk ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "say Warrior/Priest/Pyro again, with a 15-30 Cleaver this time: floor 67, worse than 72 with the old mace. A Crossbowman. That surprised me. Is it the floor draw? Going again with nothing changed.; press Back to town; enter delve; idle; more"
```

```text
Call 54 of 75, run 8 of 40, about 1.4 hours played
Noted.
You fell on floor 70 of the Delve (A Wolf got you), so the run is over: 828 kills in all.
...in | Mace of Precision | Chain Shirt of the Fox | Heartrot Seed | Jerkin | Chain Shirt of Vigor | Jerkin of the Fox | Leather Cap of Fortune | Sturdy Buckler | Sharp Greataxe | Boots of Embers | Staff of the Mind | Chief's Cleaver | Jerkin of the Mind | Greataxe of Precision | Mace of Embers | Short Sword of Precision | Greataxe of Embers | Sullen Greataxe | Boots of Vigor | What did the work | Damage Fireball 41%, Iron Strike 31%, Your weapon 17%, Burning 11% | Healing Mend 60%, Stairs 34%, Potions 5%, Guardian Spirit 1% | Mana Getting hit 45%, Catch Breath 30%, Stairs 13%, Kills 6%, Potions 5% | Hits taken by Guard 63%, you 37%
You fell | Back to town | A Wolf got you | From floor 1 down to floor 70 | Your deepest is floor 75. | Kept 6,563 experience and 67 of 135 gold | Kept your best find: Mace of the Mind | Lost everything else you found since the last landing | Already up in the bucket: 2,095 gold and 70 items | The strays following you bolted when you fell. | 3 pieces of town business waiting at the town hall. | A row has started on the notice board: Garrick against Sabine. | Rosalind Vane, a cartographer, has asked to move to Millbrook. The dossier's at the town hall. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 71 worth least for 655 gold. | Ring of the Fox | Sturdy Boots | Bow of the Mind | Hand Axe of Vigor | Greataxe of Precision | Buckler | Gloves of the Mind | Hand Axe of Embers | Leather Cap of Vigor | Chain Shirt | Jerkin of Vigor | Sturdy Boots | Sharp Mace | Abbot's Censer | Greataxe of Vigor | Maul of Precision | Ring of the Fox | Widow's Staff | Border Tome | Gloves | Mace of the Fox | Tome of Precision | Staff | Proud Short Sword | Mace of the Fox | Hunter's Staff | Tome | Staff of Embers | Raven Amulet | Gloves | Hand Axe of Precision | Staff | Buckler | Sharp Bow | Mace of the Fox | Ring of the Fox | Staff of Embers | Ring of Fortune | Dusk Buckler | Bitter Maul | Sharp Hand Axe | Maul of Emb ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/delve-50/play "press Back to town; say Same build, same gear, again: 70. So one setup swings 67 to 70, and the gap between my top three builds may just be the floor draw. The well list cannot tell me that.; say What I wanted and did not get: supplies, a reason to care about item 40 of 70, a way to sell the junk in one go, and a first ladder rung I can actually pay for.; journal Went down the old well with four trios: Necro/Mage/Rogue 75, Warrior/Priest/Pyro 72 then 67 and 70, Ranger/Druid/Paladin 67, Pyro/Esotericist/Apothecary 60. The boss landings banking the bag make a fall feel fine. The gold and levels pour in but the stash drowns in magic junk. The Chief's Cleaver made me grin, then did not take me any deeper. I would go back to beat 75.; look"
```

```text
Call 55 of 75, run 8 of 40, about 1.4 hours played
Noted.
Noted.
Written in your journal.
Millbrook | Biscuit | 18492 gold | Character level 60 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 26 Scrap, 5 Ore, 43 Heartwood, 71 Contraband, 61 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Biscuit's delve report.** Level 53 to 60, gold 2,325 to 18,492, seven Delve trips, all on Idle from floor 1.

| Classes | Fell on | Killed by | Again? |
|---|---|---|---|
| Necromancer, Mage, Rogue | 75 | Rotwood Treant | Yes. Arcane Blast did 74%, no heal slotted |
| Warrior, Priest, Pyromancer | 72, 67, 70 | Kobold Slinger, Crossbowman, Wolf | Yes, the reliable one |
| Ranger, Druid, Paladin | 67 | Ember Bat | Maybe. Idle never used Volley or Thornskin |
| Pyromancer, Esotericist, Apothecary | 60 | Cutpurse | No |

**Rewards:** a trip pays about 2,000-2,600 gold, 7,000-20,000 XP and 64-95 items. Cinderdeep paid 426 gold, 3,088 XP, 31 Cinderstone and 20 items, in less time. The Delve wins for levels and gold, but gives no supplies.

The best moments were a fall keeping Cinderlash and finding Chief's Cleaver (level 72, 15-30 damage, against my 12-14). But the Cleaver run went 67, then 70, no better than 72 without it (talents and other gear differed a bit). The stash hit 500 and Peg started auto-selling.

**Fun or number?** Fun for the first few trips and for trying odd trios. After that, mostly a number, since I only watch. "A Wolf got you" doesn't teach me what to change. The page is clear. The How deep list is nice, but one build swung 67-72, so single trips can't rank builds.

**Ladder:** never built. Floor 10 wants 15 Timber (I had none), 10 Scrap and 500 gold to skip the easiest floors. Not worth it to me.

**Back tomorrow?** To beat 75.

**Change:**
- A first rung that skips something worth skipping.
- Sell or filter junk automatically, and show only the interesting finds on the end card.
- Say what made the last floor deadly (damage taken by source).
- A small delve-only reward at boss landings.
- Warn before entering with empty class slots. I walked into Cinderdeep with none, by my own mistake.

```text
{"success":true,"message":"Report delivered to your caller."}
```
