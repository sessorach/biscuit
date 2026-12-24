# Biscuit in the Delve, level 73

Started 2026-12-23 06:26 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer, about to playtest a browser game. Your brief is in a file. Run `cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve-60.txt` first and do what it says, start to finish. After that and the one other `cat` it asks for, the only command you use is the `play` command it names. Your final message is the report it asks for.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve-60.txt
```

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/delve-60/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: level 73, from the one where you cleared the Sallow Fen, with your own gear on and more in the stash. Every class is trained. There's no ladder yet, so your first trip starts from floor 1, and after that it's up to you whether you pay Tobin for one. Your real games are safe.

There's something new. The bottom has dropped out of the old well by the pond, and it doesn't stop: every floor is one level harder than the last, and each could come from any dungeon you've opened. `go The old well` to look, and `enter delve` to climb down (`enter delve 41` starts from floor 41, if your ladder gets there). Then `idle` or `fight`, like anywhere else. A trip nearly always ends in a fall, and that's normal down there.

It's for finding out what a build can do, so what we'd like is a really wide range of them. Start with the Paladin, Pyromancer and Rogue you liked so much. Then a Druid, a Mage and a Priest. Then a Rogue, an Esotericist and an Apothecary, or any three that sound fun and that you've never put together.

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
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "look; go The old well; key Escape; items; go Training hall"
```

```text
Call 1 of 75, run 0 of 40, about 0.0 hours played
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Iron Mace (rare, level 55, weapon): 12–15 damage, +15 Health, +4% dodge | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Grim Leather Cap (rare, level 58, helmet): +8 Health, +8% XP earned, +4 armor | [gloves] Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power {if equipped: +2 Health, +1 spell power} | ▲ Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power {if equipped: +1.5 damage, +3 Health, +4 spell power} | ▲ Spiteful Boots (rare, level 69, boots): +2% dodge, +4 armor, +6 mana, +4 spell power {if equipped: -16 Health, +4 armor, +1 mana, +4 spell power} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: +1 Health, -4 armor, +6 mana, -3 % of a monster hit turned away} | Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor {if equipped: +1 Health, +1 armor} | Whisperstring (unique, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, Your hits do 30% more damage to enemies that haven't been hurt yet, +5% crit chance, The first arrow is always the quiet one. {if equipped: -30 Health, -8 armor, -3 spell power, -10 % of a monster hit turned away} | Bow of the Fox (magic, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% dodge {if equipped: -30 Health, -8 armor, -3 spell power, -10 % of a monster hit turned away} | Bow of Vigor (magic, level 73, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +18 Health {if equipped: -12 Health, -8 armor, -3 spell power, -10 % of a monster hit turned away} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -16 Health, -5 mana, +4 spell power} | Buckler of Vigor (magic, level 72, offhand): +4 armor, +18 Health {if equipped: +3 Health, -4 armor, -3 spell power, -3 % of a monster hit turned away} | Gilded Ring (magic, level 72, ring): +24% gold found {if equipped: -16 Health} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Jerkin of Embers (magic, level 72, chest): +15 Health, +4 spell power {if equipped: -1 Health, -7 armor, +4 spell power, -8 % of a monster hit turned away} | Ring of Precision (magic, level 72, ring): +4% crit chance {if equipped: -16 Health} | Hollow Tome (rare, level 72, offhand): +10% spell damage, +3 spell power, +4% crit chance, +6 mana, +18 Health {if equipped: +3 Health, -8 armor, +6 mana, -10 % of a monster hit turned away} | Bitter Amulet (rare, level 71, amulet): +4 spell power, +4% crit chance {if equipped: -16 Health, +4 spell power} | Chain Shirt of the Fox (magic, level 71, chest): +6 armor, +4% dodge {if equipped: -16 Health, -1 armor} | Gloves of the Fox (magic, level 71, gloves): +2% crit chance, +4% dodge {if equipped: -16 Health, -3 spell power} (and 89 more, lower level)
BANNER: New: The Showground - A travelling show has set up off the west road. Short boss fights you play by hand, for supplies and gold.
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Classes | Adventurer 73 | always | Warrior 70 | slot 1 | Pyromancer 70 | Mage 70 | slot 3 | Priest 70 | slot 2 | Druid 70 | Rogue 70 | Paladin 70 | Necromancer 70 | Esotericist 70 | Ranger 70 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 70 | 1,194 of 17,949 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +5 Health · next point at level 80 | +1 armor · next point at level 73 | +2 weapon damage · next point at level 73 | Iron Strike ON YOUR BAR 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 18–22 (130% of your weapon's 14–17) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer fo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Adventurer 73 always [13] Warrior 70 slot 1* [14] Pyromancer 70 [15] Mage 70 slot 3 [16] Priest 70 slot 2 [17] Druid 70 [18] Rogue 70 [19] Paladin 70 [20] Necromancer 70 [21] Esotericist 70 [22] Ranger 70 [23] Apothecary 70 [24] Take Warrior out
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "notes; key Escape; go The old well; more"
```

```text
Call 2 of 75, run 0 of 40, about 0.0 hours played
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
...r 5 turns. | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Damage 21–26 (150% of your weapon's 14–17) | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | Damage 13–15 (90% of your weapon's 14–17) | STILL TO COME | Bloodlust from a quest
The old well | 9018 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 1, well under you | Nobody's found the bottom yet. | Every floor is a level harder than the last, and it could be a floor from any dungeon you've opened up. There's a boss every 10 floors, and past it everything you've found goes up to town in the bucket, so a fall only costs you what you've found since. | You get about two thirds of the XP, gold and gear a dungeon that level gives you, and no supplies. The gear gets better the deeper you go, even past level 100. | Auto and Idle work down here, and Repeat carries on when you fall, because that's how most trips end.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 3; press 4; more"
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "key Escape; go Training hall; press Paladin 70; press Ability bar; more"
```

```text
Call 3 of 75, run 0 of 40, about 0.0 hours played
That was all of it.
The old well | 9018 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | You haven't been down yet. The deepest floor each set of classes gets to goes on here, so you can see which of your builds is holding up.
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder [4] How deep*
```

```text
Call 4 of 75, run 0 of 40, about 0.0 hours played
That was all of it.
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Priest 70 | ✕ | Slot 3 | Mage 70 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Mend | 4 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Iron Strike | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Arcane Blast | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Iron Strike 4 mp | + War Cry 4 mp | + Charge 5 mp | + Cleave 5 mp | Priest | 1 Mend 4 mp | + Blessing 4 mp | 2 Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Mage | + Magic Missile 3 mp | 5 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Priest 70 [6] ✕ [7] Slot 3 Mage 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 3 Iron Strike 4 mp [22] + War Cry 4 mp [23] + Charge 5 mp [24] + Cleave 5 mp [25] 1 Mend 4 mp [26] + Blessing 4 mp [27] 2 Guardian Spirit 7 mp [28] + Radiance 8 mp [29] + Consecrate 8 mp [30] + Magic Missile 3 mp [31] 5 Arcane Blast 7 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp [34] + Starfall 14 mp
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Classes; press 4; press 6; press 8; press Paladin 70"
```

```text
Call 5 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 24 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 24 | Classes | Adventurer 73POINTS3 FOR YOUR BAR | always | Warrior 70 | Pyromancer 70 | Mage 70 | Priest 70 | Druid 70 | Rogue 70 | Paladin 70 | Necromancer 70 | Esotericist 70 | Ranger 70 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Paladin in slot 1 | Paladin 70 | 0 of 17,949 XP | Stands in the fight and doesn't fall over. Its hits heal, and heals that would go to waste turn into Guard instead. It works with anything, and best next to another healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +4 Health · next point at level 82 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | Spell power · first point at level 91 | Holy Strike 3 mana · no cooldown | Hit an adjacent enemy for 120% weapon damage, and heal half the damage you do. | Lay on Hands 6 mana · 15 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Classes* [4] Ability bar 3 [5] Talents and builds 24 [6] Adventurer 73POINTS3 FOR YOUR BAR always [7] Warrior 70 [8] Pyromancer 70 [9] Mage 70 [10] Priest 70 [11] Druid 70 [12] Rogue 70 [13] Paladin 70* [14] Necromancer 70 [15] Esotericist 70 [16] Ranger 70 [17] Apothecary 70 [18] Put Paladin in slot 1
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Put Paladin in slot 1; press Pyromancer 70; press Put Pyromancer in slot 2; press Rogue 70; press Put Rogue in slot 3; press Ability bar; more"
```

```text
Call 6 of 75, run 0 of 40, about 0.0 hours played
... turn cooldown | Heal 40% of your max Health, plus your spell power. | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Holy Wrath Spell 7 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. | Damage 6–10, plus your spell power | STILL TO COME | Divine Shield from a quest
Training hall | Character level 73 | 24 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Ability bar · 5 / 5 | 1 | Lay on Hands | 6 mp | ✕ | 2 | Shield Slam | 4 mp | ✕ | 3 | Holy Wrath | 7 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Holy Strike | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 5 Holy Strike 3 mp | 1 Lay on Hands 6 mp | 2 Shield Slam 4 mp | 3 Holy Wrath 7 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 24 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 5 Holy Strike 3 mp [22] 1 Lay on Hands 6 mp [23] 2 Shield Slam 4 mp [24] 3 Holy Wrath 7 mp [25] + Firebolt 3 mp [26] + Fireball 8 mp [27] + Wildfire 6 mp [28] + Flashfire 8 mp [29] + Backstab 2 mp [30] + Shadowstep 3 mp [31] + Mark for Death 3 mp [32] + Killing Spree 6 mp
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press + Fireball 8 mp; look; press Talents and builds; more"
```

```text
Call 7 of 75, run 0 of 40, about 0.0 hours played
That was all of it.
Training hall | Character level 73 | 24 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Talents · 24 of 24 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while Bleedi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Adventurer POINTS [13] Paladin POINTS [14] Pyromancer POINTS [15] Rogue POINTS* [16] + (Sharp Edges) [17] + (Ruthless)
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Paladin POINTS; more"
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Pyromancer POINTS; more"
```

```text
Call 8 of 75, run 0 of 40, about 0.0 hours played
...ng counts for Cutthroat wherever it is. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Exposed | 0 / 3 | Marked enemies take 10% more damage from you per rank. | + | − | Keen Blades | 0 / 3 | +1 weapon damage per rank. | + | − | Ambush | Milestone | Shadowstep dazes the enemy you step behind for 1 turn. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Deep Cuts | 0 / 3 | Backstab hits 10% harder per rank. | + | − | Swift Death | 0 / 3 | Killing Spree lasts 2 turns longer per rank. | + | − | Open Season | Milestone | Mark for Death costs no mana and comes back 4 turns sooner. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Rogue level 75 | Nimble | 0 / 3 | +2% dodge chance per rank. | + | − | Exploit | 0 / 3 | Every hit on an enemy that isn't paying attention to you does 20% more per rank. | + | − | Ghost Step | Milestone | Shadowstep doesn't take a turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Rogue level 100, and the Rogue's capstone trial | Assassin | Milestone | Capstone. Cutthroat gives double mana, and your first hit after a Shadowstep is always a critical hit. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 73 | 24 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Talents · 24 of 24 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | Mi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Adventurer POINTS [13] Paladin POINTS* [14] Pyromancer POINTS [15] Rogue POINTS [16] + (Fortitude) [17] + (Righteous)
```

```text
Call 9 of 75, run 0 of 40, about 0.0 hours played
...lestone | While you have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike costs 2 less mana. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Paladin level 75 | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Ready Shield | 0 / 3 | Shield Slam comes back 1 turn sooner per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Paladin level 100, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 73 | 24 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Talents · 24 of 24 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Milestone ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Adventurer POINTS [13] Paladin POINTS [14] Pyromancer POINTS* [15] Rogue POINTS [16] + (Kindling) [17] + (Hot Hands)
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Paladin POINTS; press 16; press 16; press 16; press 17; press 17; press 17; look"
```

```text
Call 10 of 75, run 0 of 40, about 0.0 hours played
Button 16 was "+ (Kindling)" when you last looked, and it's "+ (Fortitude)" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 73 | 24 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Talents · 24 of 24 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | Mi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Adventurer POINTS [13] Paladin POINTS* [14] Pyromancer POINTS [15] Rogue POINTS [16] + (Fortitude) [17] + (Righteous)
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 16; press 16; press 16; press 17; press 17; press 17; look"
```

```text
Call 11 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 18 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 18 | Talents · 18 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Paladin tree · 6 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | Your ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS* [15] Pyromancer POINTS [16] Rogue POINTS [17] Reset [18] − (Fortitude) [19] − (Righteous) [20] + (Deep Well) [21] + (Mercy) [22] + (Devotion) [23] + (Benevolence)
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 23; press 23; press 23; look"
```

```text
Call 12 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 15 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 15 | Talents · 15 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Paladin tree · 9 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (+15% healing total) | + | − ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS* [15] Pyromancer POINTS [16] Rogue POINTS [17] Reset [18] + (Deep Well) [19] + (Mercy) [20] + (Devotion) [21] − (Benevolence) [22] + (Heavy Shield) [23] + (Gleaming Shield)
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 18; press 18; press 18; press Pyromancer POINTS; look"
```

```text
Call 13 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 12 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 12 | Talents · 12 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS [15] Pyromancer POINTS* [16] Rogue POINTS [17] + (Kindling) [18] + (Hot Hands)
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 18; press 18; press 18; look"
```

```text
Call 14 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 9 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 9 | Talents · 9 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Pyromancer tree · 3 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Milestone | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS [15] Pyromancer POINTS* [16] Rogue POINTS [17] Reset [18] + (Kindling) [19] − (Hot Hands) [20] + (Pyre) [21] + (Slow Burn)
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 20; press 20; press 20; look"
```

```text
Call 15 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 6 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 6 | Talents · 6 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Pyromancer tree · 6 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 3 / 3 | Your hits do 5% more damage to Burning enemies per rank. (15% more total) | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Yours | Gain 2 mana wh ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS [15] Pyromancer POINTS* [16] Rogue POINTS [17] Reset [18] + (Kindling) [19] − (Pyre) [20] + (Slow Burn) [21] + (Searing) [22] + (Heat Shield)
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 22; press 22; press 22; press Rogue POINTS; look"
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 17; press 17; press 17; press Ability bar; look"
```

```text
Call 16 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 3 talent points to spend | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds 3 | Talents · 3 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Rogue POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Reset all [13] Adventurer POINTS [14] Paladin POINTS [15] Pyromancer POINTS [16] Rogue POINTS* [17] + (Sharp Edges) [18] + (Ruthless)
```

```text
Call 17 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 73 | 9018 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 73 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Lay on Hands | 6 mp | ✕ | 2 | Shield Slam | 4 mp | ✕ | 3 | Holy Wrath | 7 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Holy Strike | 1 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 5 Holy Strike 1 mp | 1 Lay on Hands 6 mp | 2 Shield Slam 4 mp | 3 Holy Wrath 7 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Rogue | + Backstab 1 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Quick Hands comes free with it: Backstab costs 1 less mana.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 73 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] 5 Holy Strike 1 mp [22] 1 Lay on Hands 6 mp [23] 2 Shield Slam 4 mp [24] 3 Holy Wrath 7 mp [25] + Firebolt 3 mp [26] + Fireball 8 mp [27] + Wildfire 6 mp [28] + Flashfire 8 mp [29] + Backstab 1 mp [30] + Shadowstep 3 mp [31] + Mark for Death 3 mp [32] + Killing Spree 6 mp
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 14; press + Fireball 8 mp; key Escape; items"
```

```text
Call 18 of 75, run 0 of 40, about 0.0 hours played
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Iron Mace (rare, level 55, weapon): 12–15 damage, +15 Health, +4% dodge | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Grim Leather Cap (rare, level 58, helmet): +8 Health, +8% XP earned, +4 armor | [gloves] Biscuit's Gloves (rare, level 62, gloves): +2% crit chance, +16 Health, +3 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Biscuit's Boots (rare, level 62, boots): +2% dodge, +16 Health, +5 mana | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power {if equipped: +2 Health, +1 spell power} | ▲ Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power {if equipped: +1.5 damage, +3 Health, +4 spell power} | ▲ Spiteful Boots (rare, level 69, boots): +2% dodge, +4 armor, +6 mana, +4 spell power {if equipped: -16 Health, +4 armor, +1 mana, +4 spell power} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: +1 Health, -4 armor, +6 mana, -5 % of a monster hit turned away} | Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor {if equipped: +1 Health, +1 armor} | Whisperstring (unique, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, Your hits do 30% more damage to enemies that haven't been hurt yet, +5% crit chance, The first arrow is always the quiet one. {if equipped: -30 Health, -8 armor, -3 spell power, -12 % of a monster hit turned away} | Bow of the Fox (magic, level 74, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% dodge {if equipped: -30 Health, -8 armor, -3 spell power, -12 % of a monster hit turned away} | Bow of Vigor (magic, level 73, weapon): 9–18 damage, two-handed, Shoots anything in sight up to 5 tiles away, +18 Health {if equipped: -12 Health, -8 armor, -3 spell power, -12 % of a monster hit turned away} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -16 Health, -5 mana, +4 spell power} | Buckler of Vigor (magic, level 72, offhand): +4 armor, +18 Health {if equipped: +3 Health, -4 armor, -3 spell power, -5 % of a monster hit turned away} | Gilded Ring (magic, level 72, ring): +24% gold found {if equipped: -16 Health} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Jerkin of Embers (magic, level 72, chest): +15 Health, +4 spell power {if equipped: -1 Health, -7 armor, +4 spell power, -10 % of a monster hit turned away} | Ring of Precision (magic, level 72, ring): +4% crit chance {if equipped: -16 Health} | Hollow Tome (rare, level 72, offhand): +10% spell damage, +3 spell power, +4% crit chance, +6 mana, +18 Health {if equipped: +3 Health, -8 armor, +6 mana, -12 % of a monster hit turned away} | Bitter Amulet (rare, level 71, amulet): +4 spell power, +4% crit chance {if equipped: -16 Health, +4 spell power} | Chain Shirt of the Fox (magic, level 71, chest): +6 armor, +4% dodge {if equipped: -16 Health, -1 armor} | Gloves of the Fox (magic, level 71, gloves): +2% crit chance, +4% dodge {if equipped: -16 Health, -3 spell power} (and 89 more, lower level)
Millbrook | Biscuit | 9018 gold | Character level 73 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (3 pieces, at the gear stand). Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "wear Nameless Gloves; wear Grim Short Sword; wear Spiteful Boots; wear Sturdy Leather Cap; enter delve; idle"
```

```text
Call 19 of 75, run 3 of 40, about 0.9 hours played
You equip Nameless Gloves (level 72) instead of Biscuit's Gloves.
You equip Grim Short Sword (level 71) instead of Iron Mace.
You equip Spiteful Boots (level 69) instead of Biscuit's Boots.
You equip Sturdy Leather Cap (level 74) instead of Grim Leather Cap.
You fell on floor 90 of the Delve (A Drowned got you), so the run is over: 1072 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 90 of the Delve (An Ash Cultist got you), so the run is over: 1126 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 88 of the Delve (A Crossbowman got you), so the run is over: 1092 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 90. 8,309 gold, 50,551 XP (level 73 to 74) and 265 items. Stopped: Smelter (full), 2 × Sawmill (leaving you your Timber), Fitter (out of Ingots).
You fell | Back to town | A Crossbowman got you | From floor 1 down to floor 88 | Your deepest is floor 90. | Kept 12,710 experience and 58 of 117 gold | Lost everything else you found since the last landing | Already up in the bucket: 2,727 gold and 98 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Staff of Precision | Tome of Vigor | Gloves | Chain Shirt | Leather Cap of Fortune | Amulet of Embers | Maul of the Fox | Gilded Amulet | Jerkin of Vigor | Maul of Embers | Boots | Raven Ring | Staff of Embers | Faithful Buckler | Staff of Precision | Bow of Vigor | Martyr's Shroud | Tome | Bow of Vigor | Sturdy Tome | Sharp Gloves | Ring of Fortune | Hand Axe of Vigor | Staff | Border Leather Cap | Hand Axe of Precision | Hand Axe of Vigor | Short Sword of the Mind | Boots | Greataxe of Embers | Staff | Hand Axe of Embers | Staff of Precision | Jerkin of the Mind | Ring of the Scholar | Staff | Greataxe of Embers | Gilded Amulet | Crooked Tome | Ring of Embers | Hand Axe of Embers | Boots of the Mind | Gallows Maul | Short Sword of the Fox | Greataxe of Precision | Chain Shirt of the Mind | Jerkin | Leather Cap of Precision | Amulet of the Scholar | Greataxe of Precision | Sullen Maul | Iron Jerkin | Sharp Ma ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "say Paladin, Pyromancer, Rogue idled to floor 90, 90 and 88 from floor 1 in one press. A Drowned, an Ash Cultist and a Crossbowman. I did not expect to get past 75; this is a lot of floors to watch from 1.; press Back to town; press Menu; look"
```

```text
Call 20 of 75, run 3 of 40, about 0.9 hours played
Noted.
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Save for the boss | None | 1 of each | 2 of each | Auto drinks what you're carrying whenever it needs to. | Escape Scroll | Never | Under 15% | Under 25% | Once your Health drops under this, Auto reads an Escape Scroll the first moment nothing can see you, drinking Health Potions until then. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Hid ...("more" shows the rest)
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On (Mode)* [6] Careful (Mode) [7] Idle (Mode) [8] Off (Mode) [9] Off (Repeat) [10] On (Repeat)* [11] Never (Health Potion) [12] Under 25% (Health Potion) [13] Under 40% (Health Potion)* [14] Under 60% (Health Potion) [15] Never (Mana Potion) [16] Under 10% (Mana Potion) [17] Under 25% (Mana Potion) [18] Under 50% (Mana Potion)* [19] None (Save for the boss)* [20] 1 of each (Save for the boss) [21] 2 of each (Save for the boss) [22] Never (Escape Scroll) [23] Under 15% (Escape Scroll)* [24] Under 25% (Escape Scroll) [25] Off (Abilities) [26] On (Abilities)* [27] Choose abilities
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 9; key Escape; go Training hall; press Last run; look; more"
```

```text
Call 21 of 75, run 3 of 40, about 0.9 hours played
...den pocket (A pocket in your coat that nobody thinks to check).
Training hall | Character level 74 | 17327 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Paladin 71 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Rogue 70 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 88. You fell. | Damage 20,327 | Fireball | 10,034 · 49% | Burning | 3,099 · 15% | Holy Strike | 2,742 · 13% | Retribution | 2,187 · 11% | Shield Slam | 2,183 · 11% | Healing 7,737 | Holy Strike | 3,920 · 51% | Stairs | 3,336 · 43% | Lay on Hands | 253 · 3% | Potions | 228 · 3% | Mana 4,480 | Kills | 2,289 · 51% | Catch Breath | 915 · 20% | Critical hits | 716 · 16% | Stairs | 250 · 6% | Fire Eater | 184 · 4% | Potions | 108 · 2% | Hits taken by 2,209 | You | 1,200 · 54% | Guard | 1,009 · 46%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Paladin 71 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Rogue 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "key Escape; go The old well; press The ladder; look"
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "key Escape; items"
```

```text
Call 22 of 75, run 3 of 40, about 0.9 hours played
The old well | 17327 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Build it to floor 10 | Tobin's got everything he needs | 15 Timber, 10 Scrap, 500 gold | Tobin can run a ladder down to a landing once you've beaten the boss there, and then you can start from the floor below it. He does it 10 floors at a time. | AFTER THAT | Floor 20 · 20 Ore, 6 Planks, 1,000 gold | Floor 30 · 25 Heartwood (you have 13), 10 Planks, 1,500 gold
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder* [4] How deep [5] Build it to floor 10
```

```text
Call 23 of 75, run 3 of 40, about 0.9 hours played
ON YOU: [ring] Biscuit's Ring (rare, level 62, ring): +16 Health, +4% dodge, +22% gold found | [weapon] Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Spiteful Boots (rare, level 69, boots): +2% dodge, +4 armor, +6 mana, +4 spell power | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Bitter Buckler (rare, level 59, offhand): +8 armor, +15 Health, +3 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Lucky Short Sword (rare, level 82, weapon): 13–20 damage, +4% dodge, +3 weapon damage {if equipped: +4.5 damage, -18 Health, -4 spell power} | Honest Ring (rare, level 89, ring): +4% crit chance, +21 Health {if equipped: +5 Health} | Boots of the Fox (magic, level 84, boots): +6% dodge {if equipped: -4 armor, -6 mana, -4 spell power} | Chain Shirt of Embers (magic, level 82, chest): +7 armor, +4 spell power {if equipped: -16 Health, +4 spell power} | Sharp Greataxe (magic, level 82, weapon): 13–40 damage, two-handed, +3 weapon damage {if equipped: +14.5 damage, -33 Health, -8 armor, -7 spell power, -3 % of a monster hit turned away} | Short Sword of Embers (magic, level 82, weapon): 13–20 damage, +4 spell power {if equipped: +1.5 damage, -18 Health} | Maul of the Mind (magic, level 82, weapon): 23–30 damage, two-handed, +6 mana {if equipped: +11.5 damage, -33 Health, -8 armor, +6 mana, -7 spell power, -3 % of a monster hit turned away} | Hollow Buckler (rare, level 80, offhand): +10 armor, +4 spell power, +6 mana {if equipped: -15 Health, +2 armor, +6 mana, +1 spell power} | Leather Cap (normal, level 78, helmet): +10 Health {if equipped: +1 Health, -5 armor} | Sturdy Tome (magic, level 75, offhand): +10% spell damage, +3 spell power, +5 armor {if equipped: -15 Health, -3 armor} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: -5 armor, +6 mana} | Gilded Ring (magic, level 74, ring): +25% gold found {if equipped: -16 Health} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -4 armor, -6 mana} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Jerkin of Embers (magic, level 72, chest): +15 Health, +4 spell power {if equipped: -1 Health, -7 armor, +4 spell power, -2 % of a monster hit turned away} | Gloves of Precision (magic, level 72, gloves): +6% crit chance {if equipped: -18 Health, -4 spell power} | Heartrot Seed (unique, level 72, amulet): Your hits do 12% more damage to Rooted enemies, +15 Health, It beats, very slowly, if you hold it long enough. {if equipped: -1 Health} | Gloves of Embers (magic, level 72, gloves): +2% crit chance, +4 spell power {if equipped: -18 Health} (and 354 more, lower level)
Millbrook | Biscuit | 17327 gold | Character level 74 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 50 Timber, 75 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 136 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "say Took home 265 items up to level 89, over 80 gold-ups: an Honest Ring 89 (+5 Health on mine) and a short sword 82 that trades 18 Health and 4 spell power for 4.5 damage. 354 items in the stash and about 3 matter to me.; go The old well; press The ladder; press 5; press Build it to floor 20; look"
```

```text
Call 24 of 75, run 3 of 40, about 0.9 hours played
Noted.
The old well | 15827 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Build it to floor 30 | You're short for this one | 25 Heartwood (you have 13), 10 Planks, 1,500 gold | The ladder goes down to floor 20, so you can start from floor 21, or from any landing above it. He does it 10 floors at a time. | AFTER THAT | Floor 40 · 25 Contraband, 4 Tools, 2,500 gold | Floor 50 · 40 Cinderstone (you have 18), 8 Tools (you have 4), 4,000 gold | The ladder goes down to floor 20 now. You can start from floor 21.
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder* [4] How deep (greyed: Build it to floor 30)
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "say Ladder 10 and 20 cost 1,500 gold and pocket supplies, which is nothing after one 8,000 gold trip. Heartwood stops me at 30.; key Escape; go Training hall; press Classes; press 4; press 6; press 8; press Druid 70; press Put Druid in slot 1; press Mage 70; press Put Mage in slot 2; press Priest 70; press Put Priest in slot 3; press Ability bar; look; more"
```

```text
Call 25 of 75, run 3 of 40, about 0.9 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 74 | 15 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Pyromancer 70 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 15 | Last run | Your last run | The Delve, floor 88. You fell. | Damage 20,327 | Fireball | 10,034 · 49% | Burning | 3,099 · 15% | Holy Strike | 2,742 · 13% | Retribution | 2,187 · 11% | Shield Slam | 2,183 · 11% | Healing 7,737 | Holy Strike | 3,920 · 51% | Stairs | 3,336 · 43% | Lay on Hands | 253 · 3% | Potions | 228 · 3% | Mana 4,480 | Kills | 2,289 · 51% | Catch Breath | 915 · 20% | Critical hits | 716 · 16% | Stairs | 250 · 6% | Fire Eater | 184 · 4% | Potions | 108 · 2% | Hits taken by 2,209 | You | 1,200 · 54% | Guard | 1,009 · 46%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Pyromancer 70 [4] ✕ [5] Classes [6] Ability bar 3 [7] Talents and builds 15 [8] Last run*
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 5; press 4; press Druid 70; press Put Druid in slot 1; press Mage 70; press Put Mage in slot 2; press Priest 70; press Put Priest in slot 3; press Ability bar; look"
```

```text
Call 26 of 75, run 3 of 40, about 0.9 hours played
Training hall | Character level 74 | 24 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Ability bar · 5 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Thornskin | 5 mp | ✕ | 3 | Overgrowth | 6 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Druid | 5 Entangle 3 mp | 1 Call Wolf 6 mp | 2 Thornskin 5 mp | 3 Overgrowth 6 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Priest | + Mend 5 mp | + Blessing 5 mp | + Guardian Spirit 7 mp | + Radiance 8 mp | + Consecrate 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 24 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Entangle 3 mp [23] 1 Call Wolf 6 mp [24] 2 Thornskin 5 mp [25] 3 Overgrowth 6 mp [26] + Magic Missile 3 mp [27] + Arcane Blast 7 mp [28] + Blink 4 mp [29] + Mana Shield 3 mp [30] + Starfall 14 mp [31] + Mend 5 mp [32] + Blessing 5 mp [33] + Guardian Spirit 7 mp [34] + Radiance 8 mp [35] + Consecrate 8 mp
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 17; press 16; press 15; press 14; press + Guardian Spirit 7 mp; press + Mend 5 mp; press + Starfall 14 mp; press + Arcane Blast 7 mp; press Talents and builds; look"
```

```text
Call 27 of 75, run 3 of 40, about 0.9 hours played
Training hall | Character level 74 | 24 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 24 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Mage POINTS | Priest POINTS | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing cost 1 less mana. |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Adventurer POINTS [14] Druid POINTS [15] Mage POINTS [16] Priest POINTS* [17] + (Greater Mend) [18] + (Devotion)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 18; press 18; press 18; look"
```

```text
Call 28 of 75, run 3 of 40, about 0.9 hours played
Training hall | Character level 74 | 21 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Talents · 21 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Mage POINTS | Priest POINTS | Priest tree · 3 points Reset | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (15% stronger total) | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing cost 1 less man ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 21* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Mage POINTS [17] Priest POINTS* [18] Reset [19] + (Greater Mend) [20] − (Devotion) [21] + (Shield of Faith) [22] + (Renewal)
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 22; press 22; press 22; press Mage POINTS; look; more"
```

```text
Call 29 of 75, run 3 of 40, about 0.9 hours played
...a. | Free once tier 3 opens. | Tier 4 | Spend 6 more points above | Sanctity | 0 / 3 | +4 max Health and +3 max mana per rank. | + | − | Shining | 0 / 3 | Radiance heals 1 more for each enemy close by, per rank. | + | − | Lifebond | Milestone | Your spells heal you for 20% of the damage they deal, from any class. | Free once tier 4 opens. | Tier 5 | Spend 9 more points above | Faithful | 0 / 3 | +1 spell power per rank, which makes every heal bigger. | + | − | Quick Prayers | 0 / 3 | Radiance comes back 1 turn sooner per rank. | + | − | Judgment | Milestone | Whenever an ability heals you, the nearest enemy in sight takes half that much damage, even if you were already at full Health. | Free once tier 5 opens. | Tier 6 | Spend 12 more points above, and Priest level 75 | Watchful Spirit | 0 / 3 | Guardian Spirit lasts 2 turns longer per rank. | + | − | Steadfast | 0 / 3 | +1 armor per rank. | + | − | Wide Radiance | Milestone | Radiance reaches 1 tile farther. | Free once tier 6 opens. | Tier 7 | Spend 15 more points above, and Priest level 100, and the Priest's capstone trial | Miracle | Milestone | Capstone. Once per floor, a hit that would kill you leaves you at half Health instead. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Lasting Blessing comes free with it: Blessing comes back 3 turns sooner.
Training hall | Character level 74 | 18 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Mage POINTS | Priest POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | M ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Mage POINTS* [17] Priest POINTS [18] + (Focus) [19] + (Deep Reserves)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 19; press 19; press 19; press Priest POINTS; press Mage POINTS; look"
```

```text
Call 30 of 75, run 3 of 40, about 0.9 hours played
Training hall | Character level 74 | 15 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Mage POINTS | Priest POINTS | Mage tree · 3 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Milest ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Mage POINTS* [17] Priest POINTS [18] Reset [19] + (Focus) [20] − (Deep Reserves) [21] + (Arcane Mind) [22] + (Blastcraft)
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 21; press 21; press 21; press Druid POINTS; look; more"
```

```text
Call 31 of 75, run 3 of 40, about 0.9 hours played
...one | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Spend 6 more points above | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Milestone | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 9 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 12 more points above, and Mage level 75 | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 15 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Wider Blast comes free with it: Arcane Blast's area grows to 5x5.
Training hall | Character level 74 | 12 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Mage POINTS | Priest POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 9 more point ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS* [16] Mage POINTS [17] Priest POINTS [18] + (Barkhide) [19] + (Wild Heart)
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 18; press 18; press 18; look"
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 21; press 21; press 21; look"
```

```text
Call 32 of 75, run 3 of 40, about 0.9 hours played
Training hall | Character level 74 | 9 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Mage POINTS | Priest POINTS | Druid tree · 3 points Reset | Tier 1 | Barkhide | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Yours | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 6 more points abov ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS* [16] Mage POINTS [17] Priest POINTS [18] Reset [19] − (Barkhide) [20] + (Wild Heart) [21] + (Thick Fur) [22] + (Wild Stride)
```

```text
Call 33 of 75, run 3 of 40, about 0.9 hours played
Training hall | Character level 74 | 6 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Mage POINTS | Priest POINTS | Druid tree · 6 points Reset | Tier 1 | Barkhide | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Thick Fur | 3 / 3 | Your wolf has 50% more Health per rank. (150% more total) | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Yours | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Yours | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Thicket |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS* [16] Mage POINTS [17] Priest POINTS [18] Reset [19] + (Wild Heart) [20] − (Thick Fur) [21] + (Wild Stride) [22] + (Sharp Fangs) [23] + (Briars)
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 22; press 22; press 22; press Mage POINTS; look"
```

```text
Call 34 of 75, run 3 of 40, about 0.9 hours played
Training hall | Character level 74 | 3 talent points to spend | 15827 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Mage POINTS | Priest POINTS | Mage tree · 6 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Yours | When a spell ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Druid POINTS [16] Mage POINTS* [17] Priest POINTS [18] Reset [19] + (Focus) [20] − (Arcane Mind) [21] + (Blastcraft) [22] + (Studious) [23] + (Long Blink)
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 22; press 22; press 22; key Escape; wear Honest Ring; wear Hollow Tome; items"
```

```text
Call 35 of 75, run 3 of 40, about 0.9 hours played
You equip Honest Ring (level 89) instead of Biscuit's Ring.
You equip Hollow Tome (level 72) instead of Bitter Buckler.
ON YOU: [ring] Honest Ring (rare, level 89, ring): +4% crit chance, +21 Health | [weapon] Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Spiteful Boots (rare, level 69, boots): +2% dodge, +4 armor, +6 mana, +4 spell power | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Hollow Tome (rare, level 72, offhand): +10% spell damage, +3 spell power, +4% crit chance, +6 mana, +18 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Hollow Buckler (rare, level 80, offhand): +10 armor, +4 spell power, +6 mana {if equipped: -18 Health, +10 armor, +1 spell power, +5 % of a monster hit turned away} | Boots of the Fox (magic, level 84, boots): +6% dodge {if equipped: -4 armor, -6 mana, -4 spell power, -7 % of a monster hit turned away} | Chain Shirt of Embers (magic, level 82, chest): +7 armor, +4 spell power {if equipped: -16 Health, +4 spell power} | Sharp Greataxe (magic, level 82, weapon): 13–40 damage, two-handed, +3 weapon damage {if equipped: +14.5 damage, -36 Health, -6 mana, -7 spell power} | Short Sword of Embers (magic, level 82, weapon): 13–20 damage, +4 spell power {if equipped: +1.5 damage, -18 Health} | Maul of the Mind (magic, level 82, weapon): 23–30 damage, two-handed, +6 mana {if equipped: +11.5 damage, -36 Health, -7 spell power} | Lucky Short Sword (rare, level 82, weapon): 13–20 damage, +4% dodge, +3 weapon damage {if equipped: +4.5 damage, -18 Health, -4 spell power} | Leather Cap (normal, level 78, helmet): +10 Health {if equipped: +1 Health, -5 armor, -9 % of a monster hit turned away} | Sturdy Tome (magic, level 75, offhand): +10% spell damage, +3 spell power, +5 armor {if equipped: -18 Health, +5 armor, -6 mana, +5 % of a monster hit turned away} | Leather Cap of the Mind (magic, level 74, helmet): +9 Health, +6 mana {if equipped: -5 armor, +6 mana, -9 % of a monster hit turned away} | Gilded Ring (magic, level 74, ring): +25% gold found {if equipped: -16 Health, -3 spell power} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -4 armor, -6 mana, -7 % of a monster hit turned away} | Gilded Ring (magic, level 72, ring): +24% gold found {if equipped: -16 Health, -3 spell power} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Jerkin of Embers (magic, level 72, chest): +15 Health, +4 spell power {if equipped: -1 Health, -7 armor, +4 spell power, -14 % of a monster hit turned away} | Gloves of Precision (magic, level 72, gloves): +6% crit chance {if equipped: -18 Health, -4 spell power} | Heartrot Seed (unique, level 72, amulet): Your hits do 12% more damage to Rooted enemies, +15 Health, It beats, very slowly, if you hold it long enough. {if equipped: -1 Health} | Gloves of Embers (magic, level 72, gloves): +2% crit chance, +4 spell power {if equipped: -18 Health} (and 354 more, lower level)
Millbrook | Biscuit | 15827 gold | Character level 74 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 3 Scrap, 35 Timber, 55 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 130 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "enter delve 21; idle"
```

```text
Call 36 of 75, run 4 of 40, about 1.0 hours played
You fell on floor 59 of the Delve (A Fallen Knight got you), so the run is over: 495 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 21 down to floor 59 | Your deepest is floor 90. | Kept 786 experience and 66 of 133 gold | Kept your best find: Bright Bow | Lost everything else you found since the last landing | Already up in the bucket: 1,070 gold and 40 items | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Buckler of Embers | Maul of Vigor | Gloves of Vigor | Jerkin | Tome | Amulet of the Fox | Midnight Buckler | Sturdy Jerkin | Hand Axe of the Mind | Tome | Iron Jerkin | Maul of Precision | Sharp Mace | Greataxe of Precision | Gilded Ring | Harvest Buckler | Chain Shirt of Embers | Leather Cap of Fortune | Hand Axe of Embers | Tome of the Fox | Amulet of Fortune | Chain Shirt | Gloves | Jerkin of Embers | Ring of Precision | Leather Cap of Fortune | Sharp Bow | Bow of Precision | Gilded Amulet | Tome of Vigor | Honest Bow | Short Sword of the Fox | Heartrot Seed | Maul of the Fox | Gilded Ring | Gloves of the Mind | Sharp Greataxe | Winter Short Sword | Mace of Precision | Chief's Cleaver | What did the work | Damage Your weapon 89%, Wolf 10%, Starfall 1% | Healing Kills 44%, Potions 30%, Stairs 22%, Mend 4% | Mana Stairs 83%, Potions 14%, Arcane Feedback 2% | Hits taken by you  ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "more; press Back to town; go Training hall; press Last run; look; more"
```

```text
Call 37 of 75, run 4 of 40, about 1.0 hours played
...93%, Wolf 7%
That was all of it.
Training hall | Character level 74 | 16963 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Druid 70 | ✕ | Slot 2 | Mage 70 | ✕ | Slot 3 | Priest 70 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 59. You fell. | Damage 4,379 | Your weapon | 3,878 · 89% | Wolf | 440 · 10% | Starfall | 48 · 1% | Healing 1,819 | Kills | 808 · 44% | Potions | 546 · 30% | Stairs | 396 · 22% | Mend | 69 · 4% | Mana 319 | Stairs | 266 · 83% | Potions | 46 · 14% | Arcane Feedback | 7 · 2% | Hits taken by 2,148 | You | 1,998 · 93% | Wolf | 150 · 7%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Druid 70 [4] ✕ [5] Slot 2 Mage 70 [6] ✕ [7] Slot 3 Priest 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "say Druid, Mage, Priest from 21 died on floor 59 to a Fallen Knight, 31 floors short of the first trio. Surprise: my stick did 89% of the damage and Starfall 1%, Arcane Blast never. Only 319 mana all trip, so without a Rogue or Warrior a caster just runs dry.; say Brought home 40 banked items, 1,070 gold and one Bright Bow from the fall. Barely 38 floors for that; idling the Spire would not be worse.; press Classes; press 4; press 4; press 4; look"
```

```text
Call 38 of 75, run 4 of 40, about 1.0 hours played
Noted.
Noted.
Training hall | Character level 74 | 24 talent points to spend | 16963 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 4 | Talents and builds 24 | Last run | Classes | Adventurer 74POINTS4 FOR YOUR BAR | always | Warrior 70 | Pyromancer 70 | Mage 70 | Priest 70 | Druid 70 | Rogue 70 | Paladin 71 | Necromancer 70 | Esotericist 70 | Ranger 70 | Apothecary 70 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Mage in slot 1 | Mage 70 | 117 of 17,949 XP | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +2 spell power · next point at level 91 | +2 mana | Magic Missile Spell 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 4–6, plus your spell power | Arcane Blast Spell 7 mana · 2 turn cooldown | Goes off on an enemy up to 6 tiles away and hits everything in a 3x3 area. |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Classes* [4] Ability bar 4 [5] Talents and builds 24 [6] Last run [7] Adventurer 74POINTS4 FOR YOUR BAR always [8] Warrior 70 [9] Pyromancer 70 [10] Mage 70* [11] Priest 70 [12] Druid 70 [13] Rogue 70 [14] Paladin 71 [15] Necromancer 70 [16] Esotericist 70 [17] Ranger 70 [18] Apothecary 70 [19] Put Mage in slot 1
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 13; press Put Rogue in slot 1; press Esotericist 70; press Put Esotericist in slot 2; press Apothecary 70; press Put Apothecary in slot 3; press Ability bar; look; more"
```

```text
Call 39 of 75, run 4 of 40, about 1.0 hours played
...Damage 5–8, plus your spell power | Blink 4 mana · 8 turn cooldown | Teleport up to 4 tiles in a straight line, past enemies, to the farthest open tile. | Mana Shield 3 mana · no cooldown | Raise a shield that takes hits on your mana before your Health, 1 mana for every 2 damage, once any Guard is gone. It stays up until you use it again or your mana runs out. | Starfall Spell 14 mana · 12 turn cooldown | Hit every enemy you can see, all at once. | Damage 4–6, plus your spell power
Training hall | Character level 74 | 24 talent points to spend | 16963 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Rogue 70 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Ability bar · 5 / 5 | 1 | Backstab | 2 mp | ✕ | 2 | Shadowstep | 3 mp | ✕ | 3 | Mark for Death | 3 mp | ✕ | 4 | Killing Spree | 6 mp | ✕ | 5 | Recollection | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Rogue | 1 Backstab 2 mp | 2 Shadowstep 3 mp | 3 Mark for Death 3 mp | 4 Killing Spree 6 mp | Esotericist | 5 Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Apothecary | + Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Rogue 70 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 24 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Backstab 2 mp [23] 2 Shadowstep 3 mp [24] 3 Mark for Death 3 mp [25] 4 Killing Spree 6 mp [26] 5 Recollection 2 mp [27] + Reprise 4 mp [28] + Litany 6 mp [29] + Forgotten Rite 10 mp [30] + Salve 4 mp [31] + Field Brew 6 mp [32] + Acid Flask 6 mp [33] + Panacea 8 mp
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 17; press 16; press 15; press 14; press 13; press + Salve 4 mp; press + Acid Flask 6 mp; press + Litany 6 mp; press + Backstab 2 mp; press + Recollection 2 mp; press Talents and builds; press Esotericist POINTS; look; more"
```

```text
Call 40 of 75, run 4 of 40, about 1.0 hours played
That was all of it.
Training hall | Character level 74 | 24 talent points to spend | 16963 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Rogue 70 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 24 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Esotericist POINTS | Apothecary POINTS | Esotericist tree · 0 points | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise covers your next two abilities,  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Rogue 70 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Adventurer POINTS [14] Rogue POINTS [15] Esotericist POINTS* [16] Apothecary POINTS [17] + (Studious) [18] + (Obscure Lore)
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press + (Obscure Lore); press + (Obscure Lore); press + (Obscure Lore); press + (Insight); press + (Insight); press + (Insight); press + (Refrain); press + (Refrain); press + (Refrain); press Apothecary POINTS; look; more"
```

```text
Call 41 of 75, run 4 of 40, about 1.0 hours played
...not just one. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Chorus | 0 / 3 | Litany's hits do 1 more damage per rank. | + | − | Mnemonic Ward | 0 / 3 | Every fresh ability also gives you 1 Guard per rank. | + | − | Antiphon | Milestone | Litany hits one more time. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Ritualist | 0 / 3 | Forgotten Rite can build up 3 more damage per rank. | + | − | Eidetic | 0 / 3 | +5% spell damage per rank. | + | − | Tabula Rasa | Milestone | Reprise also brings every recharging ability 3 turns closer. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Esotericist level 75 | Cantor | 0 / 3 | Litany costs 1 less mana per rank. | + | − | Novelty | 0 / 3 | Fresh abilities do 5% more damage per rank. | + | − | Short Memory | Milestone | Only the last ability you used counts as recent, not the last 2. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Esotericist level 100, and the Esotericist's capstone trial | The Unrepeated | Milestone | Capstone. Fresh Mind gives double mana, and fresh abilities do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 74 | 15 talent points to spend | 16963 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Rogue 70 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Esotericist POINTS | Apothecary POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Spen ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Rogue 70 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Esotericist POINTS [17] Apothecary POINTS* [18] + (Herbalism) [19] + (Hardy)
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press + (Hardy); press + (Hardy); press + (Hardy); press + (Potent); press + (Potent); press + (Potent); press + (Volatile); press + (Volatile); press + (Volatile); press Rogue POINTS; press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); press + (Ruthless); press + (Ruthless); press + (Ruthless); key Escape; enter delve 21; idle"
```

```text
Call 42 of 75, run 4 of 40, about 1.0 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 74 | 16963 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 74 | Slot 1 | Rogue 70 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds | Last run | Talents · 0 of 24 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Rogue | Esotericist | Apothecary | Rogue tree · 6 points Reset | Tier 1 | Sharp Edges | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Ruthless | 3 / 3 | Backstab hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Yours | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Yours | An enemy that dies while Bleeding counts for Cutthroat wherever it is. | Fre ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 74 [3] Slot 1 Rogue 70 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Last run [13] Reset all [14] Adventurer [15] Rogue* [16] Esotericist [17] Apothecary [18] Reset [19] − (Sharp Edges) [20] − (Ruthless)
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "key Escape; enter delve 21; idle"
```

```text
Call 43 of 75, run 5 of 40, about 1.3 hours played
You fell on floor 98 of the Delve (A Rat got you), so the run is over: 1012 kills in all.
You fell | Back to town | A Rat got you | From floor 21 down to floor 98 | That's the deepest you've been. It was floor 90. | Kept 50,538 experience and 54 of 108 gold | Kept your best find: Buckler of Embers | Lost everything else you found since the last landing | Already up in the bucket: 1,796 gold and 62 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Boots of Vigor | Chain Shirt | Mace of the Mind | Sharp Greataxe | Sharp Short Sword | Short Sword of Embers | Short Sword of Vigor | Bow of the Mind | Gloves of the Fox | Mace of Precision | Ring of Embers | Sharp Short Sword | Bow of Embers | Sharp Greataxe | Ring of the Fox | Maul of the Mind | Maul of the Fox | Leather Cap of Embers | Staff of the Mind | Amulet of the Mind | Jerkin of Precision | Midnight Leather Cap | Short Sword of Precision | Hand Axe of Precision | Sullen Buckler | Boots of Precision | Staff | Quiet Maul | Leather Cap | Ring of Fortune | Mace of Vigor | Chain Shirt of Precision | Maul of Vigor | Honest Ring | Chain Shirt of the Fox | Gilded Amulet | Greataxe of the Fox | Sharp Short Sword | Staff | Storm Chain Shirt | Chain Shirt | Mace of the Fox | Gloves of the Fox | Border Short Sword | Boots of the Fox | Buckler of the Mind | ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Back to town; say Rogue, Esotericist, Apothecary, never tried together: floor 98 from 21, a new record, and A Rat ended it. That made me laugh. Huge surprise, no tank and no healer class.; go Training hall; press Last run; look; more"
```

```text
Call 44 of 75, run 5 of 40, about 1.3 hours played
Noted.
... Maul of the Mind | Tome of Embers | Sturdy Leather Cap | Bright Boots | Ashen Chain Shirt | Old Bow | Staff of Embers | Amulet of the Fox | Ashen Tome | Chain Shirt | Leather Cap of the Mind | Leather Cap of Fortune | Hollow Chain Shirt | Ring of Fortune | Staff of Embers | Jerkin of the Fox | What did the work | Damage Acid Flask 41%, Litany 32%, Recollection 12%, Burning 9%, Backstab 5% | Healing Salve 57%, Potions 37%, Stairs 6% | Mana Not repeating yourself 78%, Critical hits 15%, Kills 4%, Stairs 2% | Hits taken by you 100%
Training hall | Character level 75 | 1 talent point to spend | 18813 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Rogue 71 | ✕ | Slot 2 | Esotericist 70 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Your last run | The Delve, floor 98. You fell. | Damage 32,296 | Acid Flask | 13,368 · 41% | Litany | 10,373 · 32% | Recollection | 3,960 · 12% | Burning | 2,922 · 9% | Backstab | 1,673 · 5% | Healing 3,256 | Salve | 1,869 · 57% | Potions | 1,200 · 37% | Stairs | 187 · 6% | Mana 7,539 | Not repeating yourself | 5,912 · 78% | Critical hits | 1,100 · 15% | Kills | 336 · 4% | Stairs | 174 · 2% | Hits taken by 3,475 | You | 3,475 · 100%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Rogue 71 [4] ✕ [5] Slot 2 Esotericist 70 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1 [12] Last run*
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "key Escape; items"
```

```text
Call 45 of 75, run 5 of 40, about 1.3 hours played
ON YOU: [ring] Honest Ring (rare, level 89, ring): +4% crit chance, +21 Health | [weapon] Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Spiteful Boots (rare, level 69, boots): +2% dodge, +4 armor, +6 mana, +4 spell power | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Hollow Tome (rare, level 72, offhand): +10% spell damage, +3 spell power, +4% crit chance, +6 mana, +18 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Hollow Buckler (rare, level 80, offhand): +10 armor, +4 spell power, +6 mana {if equipped: -18 Health, +10 armor, +1 spell power, +5 % of a monster hit turned away} | Buckler of Embers (magic, level 98, offhand): +6 armor, +5 spell power {if equipped: -18 Health, +6 armor, -6 mana, +2 spell power, +5 % of a monster hit turned away} | Staff of Embers (magic, level 92, weapon): 3–5 damage, two-handed, +20% spell damage, +12 spell power, +2 mana each time you kill something {if equipped: -11 damage, -36 Health, -6 mana, +5 spell power} | Jerkin of the Fox (magic, level 92, chest): +18 Health, +4% dodge {if equipped: +2 Health, -7 armor, -14 % of a monster hit turned away} | Ring of Fortune (magic, level 89, ring): +28% chance of magic or better gear {if equipped: -16 Health, -3 spell power} | Hollow Chain Shirt (rare, level 87, chest): +12 armor, +4% dodge {if equipped: -16 Health, +5 armor, +5 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 85, helmet): +10 Health, +27% chance of magic or better gear {if equipped: +1 Health, -5 armor, -9 % of a monster hit turned away} | Boots of the Fox (magic, level 84, boots): +6% dodge {if equipped: -4 armor, -6 mana, -4 spell power, -7 % of a monster hit turned away} | Leather Cap of the Mind (magic, level 84, helmet): +10 Health, +7 mana {if equipped: +1 Health, -5 armor, +7 mana, -9 % of a monster hit turned away} | Sharp Greataxe (magic, level 82, weapon): 13–40 damage, two-handed, +3 weapon damage {if equipped: +14.5 damage, -36 Health, -6 mana, -7 spell power} | Short Sword of Embers (magic, level 82, weapon): 13–20 damage, +4 spell power {if equipped: +1.5 damage, -18 Health} | Maul of the Mind (magic, level 82, weapon): 23–30 damage, two-handed, +6 mana {if equipped: +11.5 damage, -36 Health, -7 spell power} | Amulet of the Fox (magic, level 82, amulet): +4% dodge {if equipped: -16 Health} | Gilded Ring (magic, level 74, ring): +25% gold found {if equipped: -16 Health, -3 spell power} | Boots of Embers (magic, level 73, boots): +2% dodge, +4 spell power {if equipped: -4 armor, -6 mana, -7 % of a monster hit turned away} | Amulet of Precision (magic, level 72, amulet): +4% crit chance {if equipped: -16 Health} | Gloves of Precision (magic, level 72, gloves): +6% crit chance {if equipped: -18 Health, -4 spell power} | Gloves of Embers (magic, level 72, gloves): +2% crit chance, +4 spell power {if equipped: -18 Health} (and 458 more, lower level)
Millbrook | Biscuit | 18813 gold | Character level 75 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 3 Scrap, 35 Timber, 55 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 130 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "say After floor 98 I kept a 98 buckler of Embers, about the only sidegrade worth a look; the other 62 banked items are stash filler. Stash is past 470 and I will never read it.; go Training hall; press Classes; press 4; press 4; press 4; press Warrior 70; press Put Warrior in slot 1; press Ranger 70; press Put Ranger in slot 2; press Necromancer 70; press Put Necromancer in slot 3; press Ability bar; look"
```

```text
Call 46 of 75, run 5 of 40, about 1.3 hours played
Noted.
Training hall | Character level 75 | 25 talent points to spend | 18813 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Ranger 70 | ✕ | Slot 3 | Necromancer 70 | ✕ | Classes | Ability bar | Talents and builds 25 | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | War Cry | 4 mp | ✕ | 3 | Charge | 5 mp | ✕ | 4 | Cleave | 5 mp | ✕ | 5 | Aimed Shot | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Iron Strike 4 mp | 2 War Cry 4 mp | 3 Charge 5 mp | 4 Cleave 5 mp | Ranger | 5 Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Necromancer | + Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Ranger 70 [6] ✕ [7] Slot 3 Necromancer 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 25 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Iron Strike 4 mp [23] 2 War Cry 4 mp [24] 3 Charge 5 mp [25] 4 Cleave 5 mp [26] 5 Aimed Shot 2 mp [27] + Snare Trap 3 mp [28] + Volley 5 mp [29] + Disengage 3 mp [30] + Raise Dead 4 mp [31] + Bone Spear 3 mp [32] + Corpse Explosion 4 mp [33] + Army of the Dead 10 mp
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 17; press 16; press 15; press 14; press + Raise Dead 4 mp; press + Corpse Explosion 4 mp; press + Volley 5 mp; press + Catch Breath 0 mp; press Talents and builds; press Warrior POINTS; look"
```

```text
Call 47 of 75, run 5 of 40, about 1.3 hours played
Training hall | Character level 75 | 25 talent points to spend | 18813 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Ranger 70 | ✕ | Slot 3 | Necromancer 70 | ✕ | Classes | Ability bar | Talents and builds 25 | Last run | Talents · 25 of 25 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Ranger POINTS | Necromancer POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Ranger 70 [6] ✕ [7] Slot 3 Necromancer 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 25* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS* [15] Ranger POINTS [16] Necromancer POINTS [17] + (Heavy Blows) [18] + (Thick Skin)
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); press Necromancer POINTS; look; more"
```

```text
Call 48 of 75, run 5 of 40, about 1.3 hours played
... once tier 3 opens. | Tier 4 | Spend 9 more points above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Warrior level 75 | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 75 | 16 talent points to spend | 18813 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Ranger 70 | ✕ | Slot 3 | Necromancer 70 | ✕ | Classes | Ability bar | Talents and builds 16 | Last run | Talents · 16 of 25 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Ranger POINTS | Necromancer POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart, i ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Ranger 70 [6] ✕ [7] Slot 3 Necromancer 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 16* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Ranger POINTS [17] Necromancer POINTS* [18] + (Dark Pact) [19] + (Grave Dust)
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press + (Dark Pact); press + (Dark Pact); press + (Dark Pact); press + (Soul Harvest); press + (Soul Harvest); press + (Soul Harvest); press + (Sharp Bones); press + (Sharp Bones); press + (Sharp Bones); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sturdy Bones); press Ranger POINTS; look; more"
```

```text
Call 49 of 75, run 5 of 40, about 1.3 hours played
...t bursts for 4 damage, plus your spell power, on every enemy next to it. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Volatile | 0 / 3 | Corpse Explosion does 2 more damage per rank. | + | − | Shallow Graves | 0 / 3 | Corpses last 5 turns longer per rank. | + | − | Bone Archers | Milestone | Your Skeletons shoot at enemies up to 4 tiles away when nothing's next to them. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Sharpened Bone | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Rabble | 0 / 3 | Army of the Dead lasts 3 turns longer per rank. | + | − | Grim Harvest | Milestone | Corpse Explosion heals you 2 for each enemy it hits. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Necromancer level 75 | Deathly | 0 / 3 | +5% spell damage per rank. | + | − | Unliving | 0 / 3 | +4 max Health and +2 max mana per rank. | + | − | Bone Prison | Milestone | Bone Spear Roots everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Necromancer level 100, and the Necromancer's capstone trial | Lord of the Dead | Milestone | Capstone. Your summons add your spell power to every hit, and Skeletons from Raise Dead stay until they die. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Blood Price comes free with it: If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health.
Training hall | Character level 75 | 4 talent points to spend | 18813 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Warrior 70 | ✕ | Slot 2 | Ranger 70 | ✕ | Slot 3 | Necromancer 70 | ✕ | Classes | Ability bar | Talents and builds 4 | Last run | Talents · 4 of 25 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Ranger POINTS | Necromancer POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Root ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Warrior 70 [4] ✕ [5] Slot 2 Ranger 70 [6] ✕ [7] Slot 3 Necromancer 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 4* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Ranger POINTS* [17] Necromancer POINTS [18] + (Eagle Eye) [19] + (Steady Hand)
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); key Escape; wear Hollow Buckler; enter delve 21; idle"
```

```text
Call 50 of 75, run 6 of 40, about 1.4 hours played
You equip Hollow Buckler (level 80) instead of Hollow Tome.
You fell on floor 68 of the Delve (A Fallen Knight got you), so the run is over: 588 kills in all.
You fell | Back to town | A Fallen Knight got you | From floor 21 down to floor 68 | Your deepest is floor 98. | Kept 2,155 experience and 48 of 97 gold | Kept your best find: Midnight Buckler | Lost everything else you found since the last landing | Already up in the bucket: 1,285 gold and 43 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 20 worth least for 103 gold. | Jerkin of the Mind | Leather Cap of Precision | Amulet of the Scholar | Jerkin | Bow of Vigor | Boots of Vigor | Boots | Hand Axe of the Mind | Amulet of Fortune | Sharp Hand Axe | Bow of the Fox | Jerkin | Sharp Maul | Amulet of Precision | Boots | Pale Hand Axe | Gloves of Precision | Iron Hand Axe | Tome of the Fox | Buckler of Embers | Staff | Chain Shirt | Ring of Precision | Ring of Embers | Buckler | Hand Axe of Embers | Jerkin of the Fox | Gloves | Sharp Short Sword | Amulet of the Scholar | Chain Shirt of Embers | Boots | Hollow Mace | Chain Shirt | Sharp Hand Axe | Moonlit Boots | Sullen Greataxe | Sharp Gloves | Tome | Gilded Ring | Greataxe of Embers | Dusk Gloves | Amulet of Precision | What did the work | Damage Volley 45%, Skeleton 34%, Iron Strike 14%, Your weapon ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Back to town; say Warrior, Ranger, Necromancer from 21 fell on floor 68 to another Fallen Knight. No surprise: it is a plain brawler with no big heal; go Training hall; press Last run; look; key Escape; go The old well; press How deep; look; more"
```

```text
Call 51 of 75, run 6 of 40, about 1.4 hours played
Noted.
... 6%, Corpse Explosion 1% | Healing Kills 45%, Stairs 43%, Potions 12% | Mana Getting hit 58%, Catch Breath 29%, Stairs 11%, Potions 2% | Hits taken by you 65%, Guard 33%, Skeleton 3%
The old well | 20249 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | The deepest each set of classes has got, and the level you were. The one you've got on is marked. | Floor Classes Your level Trips | 98 Rogue, Esotericist, Apothecary from floor 21 75 1 | 90 Paladin, Pyromancer, Rogue 73 3 | 68 Warrior, Ranger, Necromancer from floor 21 75 1 | 59 Druid, Mage, Priest from floor 21 74 1
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder [4] How deep*
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "say The How deep page is the best thing down there: 98 Rogue Esotericist Apothecary, 90 Paladin Pyro Rogue, 68 Warrior Ranger Necro, 59 Druid Mage Priest. It makes me want to beat my own rows.; say Swapping classes means spending 25 points by hand again every time. For a place about trying builds, I want saved builds without paying Tobin extra.; key Escape; go Training hall; press Classes; press 4; press 4; press 4; press Paladin 71; press Put Paladin in slot 1; press Pyromancer 70; press Put Pyromancer in slot 2; press Esotericist 70; press Put Esotericist in slot 3; press Ability bar; look"
```

```text
Call 52 of 75, run 6 of 40, about 1.4 hours played
Noted.
Noted.
Training hall | Character level 75 | 25 talent points to spend | 20249 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Paladin 71 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Esotericist 70 | ✕ | Classes | Ability bar | Talents and builds 25 | Last run | Ability bar · 5 / 5 | 1 | Holy Strike | 3 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Shield Slam | 4 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 1 Holy Strike 3 mp | 2 Lay on Hands 6 mp | 3 Shield Slam 4 mp | 4 Holy Wrath 7 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Esotericist | + Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Paladin 71 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Esotericist 70 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 25 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 5 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Holy Strike 3 mp [23] 2 Lay on Hands 6 mp [24] 3 Shield Slam 4 mp [25] 4 Holy Wrath 7 mp [26] + Firebolt 3 mp [27] + Fireball 8 mp [28] + Wildfire 6 mp [29] + Flashfire 8 mp [30] + Recollection 2 mp [31] + Reprise 4 mp [32] + Litany 6 mp [33] + Forgotten Rite 10 mp
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press 17; press 16; press 15; press + Fireball 8 mp; press + Litany 6 mp; press + Recollection 2 mp; press Talents and builds; press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Righteous); press + (Righteous); press + (Righteous); press + (Benevolence); press + (Benevolence)"
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press + (Benevolence); press Pyromancer POINTS; press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press + (Pyre); press + (Pyre); press + (Pyre); press Esotericist POINTS; press + (Obscure Lore); press + (Obscure Lore); press + (Obscure Lore); press + (Insight); press + (Insight); press + (Insight); press + (Refrain)"
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press + (Refrain); press + (Refrain); key Escape; wear Hollow Tome; enter delve 21; idle"
```

```text
Call 53 of 75, run 6 of 40, about 1.4 hours played
Training hall | Character level 75 | 17 talent points to spend | 20249 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Paladin 71 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Esotericist 70 | ✕ | Classes | Ability bar | Talents and builds 17 | Last run | Talents · 17 of 25 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Esotericist POINTS | Paladin tree · 8 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 2 / 3 | Healing from any class's abilities is 5% stronger per rank. (+10 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Paladin 71 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Esotericist 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 17* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS* [16] Pyromancer POINTS [17] Esotericist POINTS [18] Reset [19] + (Deep Well) [20] + (Mercy) [21] + (Devotion) [22] + (Benevolence) [23] − (Benevolence)
```

```text
Call 54 of 75, run 6 of 40, about 1.4 hours played
Training hall | Character level 75 | 3 talent points to spend | 20249 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 75 | Slot 1 | Paladin 71 | ✕ | Slot 2 | Pyromancer 70 | ✕ | Slot 3 | Esotericist 70 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 25 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Pyromancer POINTS | Esotericist POINTS | Esotericist tree · 7 points Reset | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Tier 2 | Insight | 3 / 3 | Fresh Mind gives 1 more mana per rank. (+3 mana total) | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Yours | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 1 / 3 | Reprise comes back 1 turn sooner per rank. (1 turn sooner total) | + | − | Encore | Yours | Reprise covers your next t ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 75 [3] Slot 1 Paladin 71 [4] ✕ [5] Slot 2 Pyromancer 70 [6] ✕ [7] Slot 3 Esotericist 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Pyromancer POINTS [17] Esotericist POINTS* [18] Reset [19] + (Studious) [20] + (Long Recall) [21] + (Palimpsest) [22] + (Refrain) [23] − (Refrain)
```

```text
Call 55 of 75, run 7 of 40, about 1.7 hours played
You equip Hollow Tome (level 72) instead of Hollow Buckler.
You fell on floor 104 of the Delve (A Sap Sprite got you), so the run is over: 1047 kills in all.
You fell | Back to town | A Sap Sprite got you | From floor 21 down to floor 104 | That's the deepest you've been. It was floor 98. | Kept 55,265 experience and 32 of 65 gold | Kept your best find: Winter Greataxe | Lost everything else you found since the last landing | Already up in the bucket: 1,703 gold and 64 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 65 worth least for 642 gold. | Grim Maul | Leather Cap of the Mind | Hand Axe of Precision | Jerkin | Greataxe of Vigor | Tome of Vigor | Buckler | Staff | Wayward Greataxe | Quiet Bow | Sharp Gloves | Buckler | Staff | Bright Tome | Storm Gloves | Amulet of Fortune | Bow of Embers | Winter Chain Shirt | Mire Mother's Locket | Short Sword of the Fox | Restless Staff | Short Sword of the Mind | Gloves | Chain Shirt | Short Sword of Precision | Sturdy Tome | Chief's Cleaver | Gloves of the Mind | Tome | Gloves | Wayward Staff | Iron Mace | Boots | Hand Axe of Vigor | Greataxe of the Fox | Staff of the Fox | Maul of Vigor | Winter Bow | Bitter Greataxe | Sharp Maul | Gloves of the Fox | Forgemaster's Maul | Staff of Precision | Weathered Short Sword | Boots of Fortune | Chain Shirt of Embers  ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Back to town; say Paladin, Pyromancer, Esotericist: floor 104 from 21, another record, ended by a Sap Sprite. Small things with silly names keep being the killers. I expected it to be good, not this good.; go Training hall; press Last run; look; more"
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "key Escape; items; go Dungeons; more"
```

```text
Call 56 of 75, run 7 of 40, about 1.7 hours played
Noted.
...| Mace of the Fox | Leather Cap of Fortune | Mace of Embers | Stubborn Boots | Sharp Maul | Abbot's Censer | Boots of Vigor | Amulet of Embers | Sharp Greataxe | Mace of the Fox | Buckler of the Fox | The Captain's Tricorn | Chain Shirt of Embers | Chain Shirt of the Mind | Bow of Vigor | Gloves of Precision | Ring of the Mind | Boots | What did the work | Damage Fireball 34%, Litany 30%, Recollection 24%, Burning 9%, Holy Strike 2% | Healing Stairs 32%, Lay on Hands 29%, Potions 29%, Holy Strike 11% | Mana Not repeating yourself 89%, Kills 6%, Stairs 5% | Hits taken by you 63%, Guard 37%
Training hall | Character level 76 | 1 talent point to spend | 22626 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 76 | Slot 1 | Paladin 71 | ✕ | Slot 2 | Pyromancer 71 | ✕ | Slot 3 | Esotericist 71 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Your last run | The Delve, floor 104. You fell. | Damage 39,105 | Fireball | 13,124 · 34% | Litany | 11,702 · 30% | Recollection | 9,292 · 24% | Burning | 3,586 · 9% | Holy Strike | 903 · 2% | Retribution | 498 · 1% | Healing 2,522 | Stairs | 798 · 32% | Lay on Hands | 726 · 29% | Potions | 720 · 29% | Holy Strike | 278 · 11% | Mana 6,341 | Not repeating yourself | 5,673 · 89% | Kills | 354 · 6% | Stairs | 299 · 5% | Hits taken by 2,857 | You | 1,795 · 63% | Guard | 1,062 · 37%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 76 [3] Slot 1 Paladin 71 [4] ✕ [5] Slot 2 Pyromancer 71 [6] ✕ [7] Slot 3 Esotericist 71 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1 [12] Last run*
```

```text
Call 57 of 75, run 7 of 40, about 1.7 hours played
ON YOU: [ring] Honest Ring (rare, level 89, ring): +4% crit chance, +21 Health | [weapon] Grim Short Sword (rare, level 71, weapon): 12–18 damage, +18 Health, +4 spell power | [chest] Ashen Marshal's Plate (unique, level 64, chest): +7 armor, +16 Health, Grey all the way through, and it still stands to attention when you put it down. | [helmet] Sturdy Leather Cap (magic, level 74, helmet): +9 Health, +5 armor | [gloves] Nameless Gloves (rare, level 72, gloves): +2% crit chance, +4% dodge, +18 Health, +4 spell power | [amulet] Biscuit's Amulet (rare, level 62, amulet): +16 Health, +4% dodge | [boots] Spiteful Boots (rare, level 69, boots): +2% dodge, +4 armor, +6 mana, +4 spell power | [ring2] Biscuit's Ring (rare, level 62, ring): +16 Health, +3 spell power | [offhand] Hollow Tome (rare, level 72, offhand): +10% spell damage, +3 spell power, +4% crit chance, +6 mana, +18 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Abbot's Censer (unique, level 82, amulet): +10 spell power, +13 mana, It's still smoking, faintly. Better not to ask what's burning in there. {if equipped: -16 Health, +13 mana, +10 spell power} | ▲ Hollow Buckler (rare, level 80, offhand): +10 armor, +4 spell power, +6 mana {if equipped: -18 Health, +10 armor, +1 spell power, +3 % of a monster hit turned away} | Winter Greataxe (rare, level 104, weapon): 16–49 damage, two-handed, +24 Health, +3 weapon damage {if equipped: +20.5 damage, -12 Health, -6 mana, -7 spell power} | Gloves of Precision (magic, level 102, gloves): +7% crit chance {if equipped: -18 Health, -4 spell power} | Ring of the Mind (magic, level 102, ring): +7 mana {if equipped: -16 Health, +7 mana, -3 spell power} | Boots (normal, level 100, boots): +2% dodge {if equipped: -4 armor, -6 mana, -4 spell power, -7 % of a monster hit turned away} | Buckler of Embers (magic, level 98, offhand): +6 armor, +5 spell power {if equipped: -18 Health, +6 armor, -6 mana, +2 spell power, +3 % of a monster hit turned away} | Chain Shirt of the Mind (magic, level 97, chest): +8 armor, +7 mana {if equipped: -16 Health, +1 armor, +7 mana, +1 % of a monster hit turned away} | Bow of Vigor (magic, level 96, weapon): 11–23 damage, two-handed, Shoots anything in sight up to 5 tiles away, +23 Health {if equipped: +2 damage, -13 Health, -6 mana, -7 spell power} | Chain Shirt of Embers (magic, level 95, chest): +7 armor, +5 spell power {if equipped: -16 Health, +5 spell power} | Staff of Embers (magic, level 92, weapon): 3–5 damage, two-handed, +20% spell damage, +12 spell power, +2 mana each time you kill something {if equipped: -11 damage, -36 Health, -6 mana, +5 spell power} | Mace of the Fox (magic, level 92, weapon): 18–22 damage, +4% dodge {if equipped: +5 damage, -18 Health, -4 spell power} | The Captain's Tricorn (unique, level 92, helmet): +11 Health, +8% gold found, +4% dodge, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. {if equipped: +2 Health, -5 armor, -9 % of a monster hit turned away} | Ring of Fortune (magic, level 89, ring): +28% chance of magic or better gear {if equipped: -16 Health, -3 spell power} | Boots of Vigor (magic, level 89, boots): +2% dodge, +21 Health {if equipped: +21 Health, -4 armor, -6 mana, -4 spell power, -7 % of a monster hit turned away} | Amulet of Embers (magic, level 88, amulet): +4 spell power {if equipped: -16 Health, +4 spell power} | Leather Cap of Fortune (magic, level 85, helmet): +10 Health, +27% chance of magic or better gear {if equipped: +1 Health, -5 armor, -9 % of a monster hit turned away} | Gloves of Precision (magic, level 72, gloves): +6% crit chance {if equipped: -18 Health, -4 spell power} (and 482 more, lower level)
That was all of it.
Dungeons | 22626 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Abbot's Censer (level 82), Hollow Buckler (level 80). | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 3) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 61× · drops Timber (you have 35) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 26× · drops Ore (you have 55) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 5× · drops Heartwood (you have 13) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the he ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen)
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "key Escape; say A 104 trip finally dropped something I want: a level 82 unique, Abbot's Censer, +10 spell power and +13 mana. Also a level 104 greataxe no caster will touch.; wear Abbot's Censer; enter Thornwick Grove; idle"
```

```text
Call 58 of 75, run 7 of 40, about 1.7 hours played
Noted.
You equip Abbot's Censer (level 82) instead of Biscuit's Amulet.
Set out was pressed, but you are not in a dungeon yet. Look at the screen: it may be asking you something.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 22626 gold | Character level 76 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 3 Scrap, 35 Timber, 55 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 130 Planks, 4 Tools, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "look; go Dungeons; press 5; look; more"
```

```text
Call 59 of 75, run 8 of 40, about 1.7 hours played
...art of it. | The Underways | Set out | Levels 34-44, well under you, kills pay under 10% XP · 15 floors · cleared 4× · drops Contraband (you have 71) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep1 JOB HERE | Set out | Levels 42-54, well under you, kills pay under 10% XP · 21 floors · cleared 12× · drops Cinderstone (you have 18) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | The Ashen Bastion | Set out | Levels 52-62, well under you, kills pay 20% XP · 21 floors · cleared 29× · drops Steel (you have 196) | A border fortress that fell in one night. Its knights still hold the walls against anyone who comes, you included. | The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through. | Sallow Fen | Set out | Levels 59-72, your level · 28 floors · cleared 2× · drops Peat (you have 53) | A drowned village in a marsh. The dead don't stay down here, and somebody's been raising them on purpose. | When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it. | LATER | Galecrown Spire | Tobin needs to build the stair irons | Levels 70-80 · 28 floors · drops Stormglass | A tower on a sea cliff, home to an order that studies everything exactly once. Lightning hits it so often it's started to like it. | Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them. | Frostfang Pass | Clear Galecrown Spire 
Guard 18 | Health 183 / 183 | Mana 43 / 43 | Thornwick Grove · floor 1 / 12 | Menu O
Enemies in sight: stag, crawler, crawler
Log: You enter Thornwick Grove.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 1 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Litany 6 mp [15] 5 Recollection 2 mp [16] H 3 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "idle"
```

```text
Call 60 of 75, run 8 of 40, about 1.7 hours played
Dungeon cleared! The run is over: 171 kills in all.
Dungeon cleared | Back to town | Reached floor 12 · 171 kills · 171 XP earned (kept) | Banked 234 gold, 13 Heartwood and brought home 18 items (see your cottage). | Never got hit | A sapling sprite followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 18 worth least for 226 gold. | Helped the Limping Sellsword done. Hand it in at the job board. | Chain Shirt | Sturdy Leather Cap | Greataxe of Vigor | Hand Axe of the Fox | Staff of the Mind | Maul of Precision | Mace of the Fox | Mace of Embers | Tome of the Mind | Sharp Mace | Ring of the Scholar | Ring of Vigor | Boots of the Fox | Jerkin | Ring of Precision | Sharp Short Sword | Dusk Ring | Jerkin | What did the work | Damage Fireball 48%, Litany 25%, Recollection 24%, Holy Strike 3% | Healing Stairs 97%, Holy Strike 3% | Mana Not repeating yourself 93%, Stairs 7% | Hits taken by Guard 100% | Never used Lay on Hands
BUTTONS: [1] Back to town
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Back to town; say For comparison, Thornwick: 171 XP, 234 gold and 18 items Peg bought straight back. The well gave 55,000 XP in one go. Next to old dungeons the well wins easily.; go The old well; press The ladder; press Build it to floor 30; press Build it to floor 40; look"
```

```text
Call 61 of 75, run 8 of 40, about 1.7 hours played
Noted.
The old well | 19086 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Build it to floor 50 | You're short for this one | 40 Cinderstone (you have 18), 8 Tools (you have 0), 4,000 gold | The ladder goes down to floor 40, so you can start from floor 41, or from any landing above it. He does it 10 floors at a time. | AFTER THAT | Floor 60 · 40 Steel, 8 Fittings, 6,000 gold | Floor 70 · 50 Peat, 10 Bricks (you have 0), 9,000 gold | The ladder goes down to floor 40 now. You can start from floor 41.
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder* [4] How deep (greyed: Build it to floor 50)
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "say Ladder to 40 cost 4,000 gold more plus Heartwood and Contraband. Floor 50 wants 8 Tools and I have 0, so my 104 build still has to start 60 floors early.; key Escape; wear Hollow Tome; enter delve 41; idle"
```

```text
Call 62 of 75, run 8 of 40, about 1.7 hours played
Noted.
You have no "Hollow Tome" to equip.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 19086 gold | Character level 76 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: (same as before)
Supplies: 3 Scrap, 35 Timber, 55 Ore, 1 Heartwood, 46 Contraband, 18 Cinderstone, 120 Planks, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

### 65

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "enter delve 41; idle"
```

```text
Call 63 of 75, run 9 of 40, about 1.9 hours played
You fell on floor 100 of the Delve (A Bog Witch got you), so the run is over: 746 kills in all.
You fell | Back to town | A Bog Witch got you | From floor 41 down to floor 100 | Your deepest is floor 104. | Kept 34,863 experience and 64 of 128 gold | Kept your best find: Mace of Embers | Lost everything else you found since the last landing | Already up in the bucket: 901 gold and 34 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 35 worth least for 478 gold. | Staff | Short Sword of Precision | Gilded Ring | Hand Axe of Precision | Jerkin of Embers | Maul of Embers | Leather Cap of the Mind | Chain Shirt of Precision | Short Sword of the Fox | Mire Mother's Locket | Greataxe of the Mind | Jerkin of the Mind | Hedge Knight's Buckler | Midnight Bow | Tome of Vigor | Ashen Marshal's Plate | Mace of the Fox | Short Sword of Vigor | Mace of Embers | Storm Chain Shirt | Faithful Ring | Mace of Embers | Staff of Vigor | Greataxe of Embers | Sturdy Tome | Sharp Gloves | Heartrot Seed | Stubborn Chain Shirt | Boots | Bitter Leather Cap | Weathered Mace | Harvest Buckler | Bright Maul | Gilded Gloves | What did the work | Damage Fireball 36%, Litany 31%, Recollection 22%, Burning 8%, Holy Strike 2% | Healing Stairs 41%, Lay on Hands 29%, Holy Strike ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 66

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "press Back to town; say Same trio from floor 41 fell on 100 to a Bog Witch, so starting higher lost nothing but saved maybe a third of the walk. The ladder is a time saver, not power, and about 7,500 gold and supplies is fair for it.; go The old well; press How deep; look"
```

### 67

```text
/home/user/gamerquest/tools/petgamer/trials/delve-60/play "say What would bring me back: beating 104 with a new trio, and uniques like the Censer. What I want: a reward for a new record, saved builds, supplies or class wishes from the well, and a way to skip filler loot.; journal The old well bottomed out nowhere and I loved it. Rogue, Esotericist and Apothecary, which I had never tried together, got to floor 98 and a Rat ended it; Paladin, Pyromancer and Esotericist got to 104. The How deep list turned it from a number into a scoreboard against myself. The loot is mostly filler that Peg buys back, so I go down for the record and the XP.; remember Old well: Esotericist trios go deepest (104 with Paladin and Pyromancer). A caster trio without Rogue, Warrior or rotation runs out of mana.; key Escape; look"
```

```text
Call 64 of 75, run 9 of 40, about 1.9 hours played
Noted.
The old well | 20529 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | The deepest each set of classes has got, and the level you were. The one you've got on is marked. | Floor Classes Your level Trips | 104 Paladin, Pyromancer, Esotericist from floor 21 76 2 | 98 Rogue, Esotericist, Apothecary from floor 21 75 1 | 90 Paladin, Pyromancer, Rogue 73 3 | 68 Warrior, Ranger, Necromancer from floor 21 75 1 | 59 Druid, Mage, Priest from floor 21 74 1
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder [4] How deep*
```

```text
Call 65 of 75, run 9 of 40, about 1.9 hours played
Noted.
Written in your journal.
Written in your notebook.
Millbrook | Biscuit | 20529 gold | Character level 77 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (!), 2 Sawmill (?), Handcart, Fitter (?), 3 Storehouse
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Stair irons from Tobin (under Around town) opens the way to Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 3 Scrap, 35 Timber, 55 Ore, 1 Heartwood, 46 Contraband, 18 Cinderstone, 120 Planks, 196 Steel, 20 Fittings, 53 Peat
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Builds**

| Classes | From | Fell on | Killer | Again? |
|---|---|---|---|---|
| Paladin, Pyromancer, Rogue | 1 (Repeat on, 3 runs) | 90, 90, 88 | Drowned, Ash Cultist, Crossbowman | Yes, sturdy |
| Druid, Mage, Priest | 21 | 59 | Fallen Knight | Not without a mana source; my stick did 89% of damage |
| Rogue, Esotericist, Apothecary | 21 | 98 | A Rat | Yes, my favourite surprise |
| Warrior, Ranger, Necromancer | 21 | 68 | Fallen Knight | Probably not |
| Paladin, Pyromancer, Esotericist | 21 | 104 | Sap Sprite | Yes, best |
| Same again | 41 | 100 | Bog Witch | Yes |

**Fun or a number?** Fun. "How deep" makes it a scoreboard against myself, and I want to beat 104 with a new trio. The page made sense.

**Rewards:** Easily beats old dungeons for XP (up to 55,000 a trip, against 171 from Thornwick at my level). Gear is mostly filler: the stash hit 500 and Peg bought the rest. The one thrill was a unique, Abbot's Censer (+10 spell power, +13 mana). I didn't compare against idling Sallow Fen, which is nearer my level.

**Ladder:** Fair to floor 40 (about 7,500 gold plus supplies). It saves time, not power. Floor 50 needs 8 Tools and I had none, so a 104 build still starts far below its depth.

**What I'd change**
- Saved builds, free or cheap: hand-spending 25 points per swap was the worst part.
- A reward for a new record or a new class set.
- Some supplies from the well, or a filter for filler loot.
- Make Repeat's state obvious at the well: my first press ran three trips.
- Possible bug: entering Thornwick said "you are not in a dungeon yet", but I was.

**Tomorrow:** a new trio to chase 104, and another unique.

(8 well trips plus 1 Thornwick run, 65 calls. Journal written.)

```text
{"success":true,"message":"Report delivered to your caller."}
```
