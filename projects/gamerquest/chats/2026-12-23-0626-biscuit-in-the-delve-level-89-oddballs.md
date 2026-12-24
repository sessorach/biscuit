# Biscuit in the Delve, level 89 oddballs

Started 2026-12-23 06:26 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer, about to playtest a browser game. Your brief is in a file. Run `cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve-80.txt` first and do what it says, start to finish. After that and the one other `cat` it asks for, the only command you use is the `play` command it names. Your final message is the report it asks for.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/prompt-delve-80.txt
```

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/delve-80/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, on an older save of yours: level 89, from the one where you cleared Frostfang, except that every class is trained, your talents and bar are blank, you're in ordinary gear, and there's a big pile in the stash. The ladder goes down to floor 60, so you can start on 61. Your real games are safe.

There's something new. The bottom has dropped out of the old well by the pond, and it doesn't stop: every floor is one level harder than the last, and each could come from any dungeon you've opened. `go The old well` to look, and `enter delve` to climb down (`enter delve 41` starts from floor 41, if your ladder gets there). Then `idle` or `fight`, like anywhere else. A trip nearly always ends in a fall, and that's normal down there.

It's for finding out what a build can do, so what we'd like is a really wide range of them. These are ones you've never tried, and the Apothecary's the one class you've hardly touched. Apothecary, Rogue and Ranger. Then Apothecary, Necromancer and Druid, where nobody's in charge. Then Esotericist, Mage and Apothecary. Then Warrior, Paladin and Druid, which should be impossible to kill, or impossible to finish a fight with. If you've calls left, make up the strangest one you can.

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
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "notes; look; go The old well; look; more"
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
That was all of it.
BANNER: New: The Showground - A travelling show has set up off the west road. Short boss fights you play by hand, for supplies and gold.
The old well | 38170 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 61, well under you | Floor 1 | Floor 11 | Floor 21 | Floor 31 | Floor 41 | Floor 51 | Floor 61 | The deepest you've been is floor 60. | Every floor is a level harder than the last, and it could be a floor from any dungeon you've opened up. There's a boss every 10 floors, and past it everything you've found goes up to town in the bucket, so a fall only costs you what you've found since. | You get about two thirds of the XP, gold and gear a dungeon that level gives you, and no supplies. The gear gets better the deeper you go, even past level 100. | Auto and Idle work down here, and Repeat carries on when you fall, because that's how most trips end.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down [6] Floor 1 (Start from) [7] Floor 11 (Start from) [8] Floor 21 (Start from) [9] Floor 31 (Start from) [10] Floor 41 (Start from) [11] Floor 51 (Start from) [12] Floor 61 (Start from)*
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "key Escape; look; go Training hall; look; more"
```

```text
Call 2 of 75, run 0 of 40, about 0.0 hours played
That was all of it.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Priest 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar 5 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85POINTS4 FOR YOUR BAR | slot 1 | Pyromancer 85 | Mage 85POINTS5 FOR YOUR BAR | slot 3 | Priest 85POINTS5 FOR YOUR BAR | slot 2 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Warrior out | Warrior 85 | 0 of 74,977 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +6 Health · next point at level 95 | +2 armor | +3 weapon damage · next point at level 97 | Iron Strike 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | Damage 43–52 (130% of your weapon's 33–40) | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tile ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Priest 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes* [10] Ability bar 5 [11] Talents and builds 30 [12] Adventurer 89POINTS4 FOR YOUR BAR always [13] Warrior 85POINTS4 FOR YOUR BAR slot 1* [14] Pyromancer 85 [15] Mage 85POINTS5 FOR YOUR BAR slot 3 [16] Priest 85POINTS5 FOR YOUR BAR slot 2 [17] Druid 85 [18] Rogue 85 [19] Paladin 85 [20] Necromancer 85 [21] Esotericist 85 [22] Ranger 85 [23] Apothecary 85 [24] Take Warrior out
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 4; press 6; press 8; look; press 4; look"
```

```text
Call 3 of 75, run 0 of 40, about 0.0 hours played
Button 4 was "✕" when you last looked, and it's "Ability bar 4" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 4 | Talents and builds 30 | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85 | Pyromancer 85 | Mage 85 | Priest 85 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Warrior in slot 1 | Warrior 85 | 0 of 74,977 XP | It's hard to kill, and it makes enemies hit softer. Getting hit is how the Warrior makes mana, so it pairs well with a class that spends it. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +6 Health · next point at level 95 | +2 armor | +3 weapon damage · next point at level 97 | Iron Strike 4 mana · 2 turn cooldown | Hit an adjacent enemy for 130% weapon damage and keep half the damage as Guard, which takes hits before your Health does. | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% softer for 5 turns. ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Classes* [4] Ability bar 4 [5] Talents and builds 30 [6] Adventurer 89POINTS4 FOR YOUR BAR always [7] Warrior 85* [8] Pyromancer 85 [9] Mage 85 [10] Priest 85 [11] Druid 85 [12] Rogue 85 [13] Paladin 85 [14] Necromancer 85 [15] Esotericist 85 [16] Ranger 85 [17] Apothecary 85 [18] Put Warrior in slot 1
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Apothecary 85; press Put Apothecary in slot 1; press Rogue 85; press Put Rogue in slot 2; press Ranger 85; press Put Ranger in slot 3; press Apothecary 85; look; more"
```

```text
Call 4 of 75, run 0 of 40, about 0.0 hours played
... | Charge 5 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 90% weapon damage, and keep a quarter of the damage as Guard. | STILL TO COME | Bloodlust from a quest
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Classes | Adventurer 89POINTS | always | Warrior 85 | Pyromancer 85 | Mage 85 | Priest 85 | Druid 85 | Rogue 85POINTS | slot 2 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85POINTS | slot 3 | Apothecary 85POINTS | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Apothecary out | Apothecary 85 | 0 of 74,977 XP | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +5 Health · next point at level 100 | +2 mana | Spell power · first point at level 91 | Salve ON YOUR BAR 4 mana · 6 turn cooldown | Heal 2 Health a turn for 5 turns. Your spell power adds to the total, spread over those turns. | Field Brew ON YOUR BAR 6 mana · no cooldown | Once a floor, brew 1 Health Potion from what's lying around. It goes in your pack. | Acid Flask Sp ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 30 [12] Adventurer 89POINTS always [13] Warrior 85 [14] Pyromancer 85 [15] Mage 85 [16] Priest 85 [17] Druid 85 [18] Rogue 85POINTS slot 2 [19] Paladin 85 [20] Necromancer 85 [21] Esotericist 85 [22] Ranger 85POINTS slot 3 [23] Apothecary 85POINTS slot 1* [24] Take Apothecary out
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "more; press Ability bar; look; more"
```

```text
Call 5 of 75, run 0 of 40, about 0.0 hours played
...ell ON YOUR BAR 6 mana · 3 turn cooldown | Smashes on an enemy up to 5 tiles away. Everything in the 3x3 splash gets hit. | Damage 8–10 (4–6 base, +4 spell power) | Panacea ON YOUR BAR 8 mana · 20 turn cooldown | Heal 38 Health (30% of your max Health), plus your spell power, and get back 15% of your max mana. | Heals 42 (38 base, +4 spell power)
That was all of it.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Ability bar · 5 / 5 | 1 | Salve | 4 mp | ✕ | 2 | Field Brew | 6 mp | ✕ | 3 | Acid Flask | 6 mp | ✕ | 4 | Panacea | 8 mp | ✕ | 5 | Backstab | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Apothecary | 1 Salve 4 mp | 2 Field Brew 6 mp | 3 Acid Flask 6 mp | 4 Panacea 8 mp | Rogue | 5 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] + Catch Breath 0 mp [20] + Power Strike 3 mp [21] 1 Salve 4 mp [22] 2 Field Brew 6 mp [23] 3 Acid Flask 6 mp [24] 4 Panacea 8 mp [25] 5 Backstab 2 mp [26] + Shadowstep 3 mp [27] + Mark for Death 3 mp [28] + Killing Spree 6 mp [29] + Aimed Shot 2 mp [30] + Snare Trap 3 mp [31] + Volley 5 mp [32] + Disengage 3 mp
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 16; press + Volley 5 mp; press Talents and builds 30; look; more"
```

```text
Call 6 of 75, run 0 of 40, about 0.0 hours played
That was all of it.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Rogue POINTS | Ranger POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Measure ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Adventurer POINTS [13] Apothecary POINTS* [14] Rogue POINTS [15] Ranger POINTS [16] + (Herbalism) [17] + (Hardy)
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "more; press Rogue POINTS; look; more; press Ranger POINTS; look; more; press Adventurer POINTS; look; more"
```

```text
Call 7 of 75, run 0 of 40, about 0.0 hours played
...d Dose | 0 / 3 | Panacea comes back 3 turns sooner per rank. | + | − | Iron Stomach | 0 / 3 | +1 armor per rank. | + | − | Bottled Mana | Milestone | Field Brew also makes a Mana Potion. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Cure-all | 0 / 3 | Panacea heals 5% more of your max Health per rank. | + | − | Wide Splash | 0 / 3 | Acid Flask comes back a turn sooner per rank. | + | − | Field Medic | Milestone | Salve costs no mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Vitality | 0 / 3 | +5 max Health per rank. | + | − | Distillation | 0 / 3 | Your potions do 10% more per rank. | + | − | Steady Pour | Milestone | Field Brew works twice a floor. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Apothecary level 100, and the Apothecary's capstone trial | Philosopher's Draught | Milestone | Capstone. Every potion you drink fills the other bar by the same share: Health Potions give mana, Mana Potions give Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
That was all of it.
That was all of it.
That was all of it.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Rogue POINTS | Ranger POINTS | Adventurer tree · 0 points | Tier 1 | Prospector | 0 / 3 | +10% gold picked up per rank. | + | − | Quick Study | 0 / 3 | +4% XP per rank. | + | − | Tier 2 | Spend 3 more points above | Hardy | 0 / 3 | +3 max Health per rank. | + | − | Keen Eye | 0 / 3 | Magic or better gear is 20% more likely per rank. | + | − | Scout | Milestone | The stairs show on your map as soon as you arrive on a floor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Pockets | 0 / 3 | Start each run with 1 extra Health Potion per rank, on top of what you can carry. They're used first and don't come home. | + | − | Lucky | 0 / 3 | +1% crit and +1% dodge per rank. | + | − | Sling | Milestone | Throw Roc ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Adventurer POINTS* [13] Apothecary POINTS [14] Rogue POINTS [15] Ranger POINTS [16] + (Prospector) [17] + (Quick Study)
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Rogue POINTS; look; more"
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Ranger POINTS; look"
```

```text
Call 8 of 75, run 0 of 40, about 0.0 hours played
...k reaches 2 tiles farther and dazes its target for 1 turn. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Field Medic | 0 / 3 | Health and Mana Potions restore 10% more per rank. | + | − | Forager | 0 / 3 | 10% chance per rank of an extra potion on each floor. | + | − | Magpie | Milestone | You pick up gold and potions within 2 tiles of you without walking to them. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Treasure Hunter | 0 / 3 | Gear you find is 2 item levels higher per rank. | + | − | Second Breath | 0 / 3 | Catch Breath gives 1 more mana per rank. | + | − | Escape Artist | Milestone | You can read an Escape Scroll with enemies in sight. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Trailwise | 0 / 3 | The stairs restore 5% more Health and mana per rank. | + | − | Old Hand | 0 / 3 | Per rank, Bandage heals 2 more and Power Strike hits 10% harder. | + | − | Treasure Sense | Milestone | Monsters carrying gear glint, and show on your map where they start each floor. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and character level 100 | Fortune's Favor | Milestone | Capstone. Bosses drop an extra item, always rare or better. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Rogue POINTS | Ranger POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while Bleedin ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Adventurer POINTS [13] Apothecary POINTS [14] Rogue POINTS* [15] Ranger POINTS [16] + (Sharp Edges) [17] + (Ruthless)
```

```text
Call 9 of 75, run 0 of 40, about 0.0 hours played
Training hall | Character level 89 | 30 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Rogue POINTS | Ranger POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots what it hits for 1 tur ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Adventurer POINTS [13] Apothecary POINTS [14] Rogue POINTS [15] Ranger POINTS* [16] + (Eagle Eye) [17] + (Steady Hand)
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Apothecary POINTS; press + (Herbalism); press + (Herbalism); press + (Herbalism); press + (Potent); press + (Potent); press + (Potent); press + (Reagents); press + (Reagents); press + (Reagents); look; more"
```

```text
Call 10 of 75, run 0 of 40, about 0.0 hours played
...n. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Deadly Aim | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Fleet | 0 / 3 | Disengage comes back 2 turns sooner per rank. | + | − | Rain of Arrows | Milestone | Volley covers a 5x5 area. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Bodkin Points | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Predator | 0 / 3 | +2% dodge chance per rank. | + | − | Blast Trap | Milestone | Snare Trap also hits everything next to the enemy that sets it off. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Keen Edge | 0 / 3 | +1 weapon damage per rank. | + | − | Fieldcraft | 0 / 3 | +4 max Health per rank. | + | − | Wind Runner | Milestone | Disengage jumps 2 tiles farther and costs no mana. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Ranger level 100, and the Ranger's capstone trial | Deadeye | Milestone | Capstone. Every third hit you land on an enemy 3 or more tiles away is a critical hit. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 89 | 21 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds 21 | Talents · 21 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Rogue POINTS | Ranger POINTS | Apothecary tree · 9 points Reset | Tier 1 | Herbalism | 3 / 3 | Salve heals 1 more a turn per rank. (+3 a turn total) | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Potent | 3 / 3 | Your potions do 10% more per rank. (30% more total) | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Yours | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Caustic | Yours | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Measured Dose | 0 / 3 | P ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 21* [12] Reset all [13] Adventurer POINTS [14] Apothecary POINTS* [15] Rogue POINTS [16] Ranger POINTS [17] Reset [18] + (Hardy) [19] + (Slow Release) [20] + (Volatile) [21] − (Reagents) [22] + (Measured Dose) [23] + (Iron Stomach)
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Measured Dose); press + (Measured Dose); press + (Measured Dose); press + (Cure-all); press + (Cure-all); press + (Cure-all); press + (Vitality); press + (Vitality); press + (Vitality); press Ranger POINTS; press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); press + (Leathers); press + (Leathers); press + (Leathers); press + (Barbed Arrows); press + (Barbed Arrows); press + (Barbed Arrows); press Rogue POINTS; press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); key Escape; items; more"
```

```text
Call 11 of 75, run 0 of 40, about 0.0 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 89 | 6 talent points to spend | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds 6 | Talents · 6 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Rogue POINTS | Ranger POINTS | Ranger tree · 6 points Reset | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Tier 2 | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 3 / 3 | +1 armor per rank. (+3 armor total) | + | − | Hair Trigger | Yours | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Yours | Aimed Shot Roots what it hits for 1 turn. | Free  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Reset all [13] Adventurer POINTS [14] Apothecary POINTS [15] Rogue POINTS [16] Ranger POINTS* [17] Reset [18] + (Eagle Eye) [19] + (Strong Snares) [20] − (Leathers) [21] + (Long Shot) [22] + (Barbed Arrows)
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Barbed Arrows); press + (Barbed Arrows); press + (Barbed Arrows); press Rogue POINTS; press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); key Escape; items; more"
```

```text
Call 12 of 75, run 0 of 40, about 0.0 hours played
ON YOU: [weapon] Sharp Maul (magic, level 86, weapon): 24–31 damage, two-handed, +3 weapon damage | [helmet] Ram's Brow (unique, level 86, helmet): +10 Health, 6% chance a weapon hit stuns the enemy for a turn, +5 armor, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [chest] Jerkin of Precision (magic, level 86, chest): +17 Health, +4% crit chance | [gloves] Proud Gloves (rare, level 86, gloves): +6% crit chance, +7 mana, +3 weapon damage | [boots] Boots of the Mind (magic, level 86, boots): +2% dodge, +7 mana | [ring] Dusk Ring (rare, level 86, ring): +4% crit chance, +9% XP earned, +21 Health | [amulet] Amulet of Vigor (magic, level 86, amulet): +21 Health | [ring2] Harvest Ring (rare, level 86, ring): +4% crit chance, +7 mana, +4 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Lucky Boots (rare, level 88, boots): +2% dodge, +7 mana, +21 Health, +5 armor {if equipped: +21 Health, +5 armor, +12 % of a monster hit turned away} | ▲ Midnight Ring (rare, level 88, ring): +4% crit chance, +4 spell power, +21 Health {if equipped: +4 spell power} | ▲ Greataxe of Embers (magic, level 86, weapon): 14–41 damage, two-handed, +4 spell power {if equipped: -3 damage, +4 spell power} | ▲ Patient Amulet (rare, level 86, amulet): +7 mana, +4% dodge, +21 Health {if equipped: +7 mana} | ▲ Wayward Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +4 spell power, +21 Health {if equipped: +21 Health, -7 mana, +4 spell power} | ▲ Iron Jerkin (rare, level 85, chest): +38 Health, +5 armor, +4% dodge {if equipped: +21 Health, +5 armor, +12 % of a monster hit turned away} | Wayward Short Sword (rare, level 88, weapon): 14–21 damage, +4% dodge, +21 Health {if equipped: -13 damage, +21 Health} | Buckler of Vigor (magic, level 88, offhand): +5 armor, +21 Health {if equipped: -26.5 damage, +21 Health, +5 armor, +12 % of a monster hit turned away} | Pale Ring (rare, level 88, ring): +21 Health, +4% dodge | Midnight Leather Cap (rare, level 88, helmet): +11 Health, +4 spell power, +4% dodge {if equipped: +1 Health, -5 armor, +4 spell power, -19 % of a monster hit turned away} | Amulet of the Mind (magic, level 88, amulet): +7 mana {if equipped: -21 Health, +7 mana} | Chain Shirt of Precision (magic, level 88, chest): +7 armor, +4% crit chance {if equipped: -17 Health, +7 armor, +16 % of a monster hit turned away} | Lucky Gloves (rare, level 88, gloves): +2% crit chance, +7 mana, +28% gold found, +4% dodge {if equipped: -3 damage} | Hand Axe of Vigor (magic, level 88, weapon): 11–28 damage, +21 Health {if equipped: -11 damage, +21 Health} | Boots of the Fox (magic, level 88, boots): +6% dodge {if equipped: -7 mana} | Buckler of the Fox (magic, level 88, offhand): +5 armor, +4% dodge {if equipped: -26.5 damage, +5 armor, +12 % of a monster hit turned away} | Crooked Leather Cap (rare, level 88, helmet): +32 Health, +28% chance of magic or better gear {if equipped: +22 Health, -5 armor, -19 % of a monster hit turned away} | Grim Hand Axe (rare, level 87, weapon): 10–28 damage, +4% crit chance, +7 mana, +4 spell power {if equipped: -11.5 damage, +7 mana, +4 spell power} (and 72 more, lower level)
...once tier 3 opens. | Tier 4 | Spend 3 more points above | Deadly Aim | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Fleet | 0 / 3 | Disengage comes back 2 turns sooner per rank. | + | − | Rain of Arrows | Milestone | Volley covers a 5x5 area. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Bodkin Points | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Predator | 0 / 3 | +2% dodge chance per rank. | + | − | Blast Trap | Milestone | Snare Trap also hits everything next to the enemy that sets it off. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above | Keen Edge | 0 / 3 | +1 weapon damage per rank. | + | − | Fieldcraft | 0 / 3 | +4 max Health per rank. | + | − | Wind Runner | Milestone | Disengage jumps 2 tiles farther and costs no mana. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and Ranger level 100, and the Ranger's capstone trial | Deadeye | Milestone | Capstone. Every third hit you land on an enemy 3 or more tiles away is a critical hit. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click. | That opens a new tier, and Pin Down comes free with it: Aimed Shot Roots what it hits for 1 turn.
Millbrook | Biscuit | 38170 gold | Character level 89 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 288 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "wear Lucky Boots; wear Iron Jerkin; wear Patient Amulet; wear Midnight Ring; go Training hall; press Talents and builds; press Ranger POINTS; look; more"
```

```text
Call 13 of 75, run 0 of 40, about 0.0 hours played
You equip Lucky Boots (level 88) instead of Boots of the Mind.
You equip Iron Jerkin (level 85) instead of Jerkin of Precision.
You equip Patient Amulet (level 86) instead of Amulet of Vigor.
You equip Midnight Ring (level 88) instead of Dusk Ring. You have another Midnight Ring at level 84: say the level to pick that one.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 89 | 38170 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds | Talents · 0 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Apothecary | Rogue | Ranger | Rogue tree · 3 points Reset | Tier 1 | Sharp Edges | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Yours | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while Bleeding counts for Cutthroat wherever it is. | Free once t ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Reset all [13] Adventurer [14] Apothecary [15] Rogue* [16] Ranger [17] Reset [18] − (Sharp Edges)
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "key Escape; enter delve; look; idle"
```

```text
Call 14 of 75, run 3 of 40, about 0.3 hours played
You fell on floor 98 of the Delve (A Fallen Knight got you), so the run is over: 593 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 98 of the Delve (A Rotwood Treant got you), so the run is over: 561 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 90 of the Delve (A Fallen Knight got you), so the run is over: 510 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 98. 1,282 gold, 70,070 XP and 39 items. Stopped: Glassblower (out of Herbs).
You fell | Back to town | A Fallen Knight got you | From floor 61 down to floor 90 | Your deepest is floor 98. | Kept 10,731 experience and 66 of 132 gold | Kept your best find: Raven Maul | Lost everything else you found since the last landing | Already up in the bucket: 238 gold and 11 items | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Leather Cap of the Scholar | Maul of the Fox | Leather Cap of Fortune | Maul of Embers | Ring of the Mind | Stubborn Hand Axe | Sharp Mace | Gravel Choir | Jerkin of Embers | Stormglass Tome | Boots of the Mind | What did the work | Damage Acid Flask 45%, Volley 40%, Burning 11%, Your weapon 4% | Healing Salve 52%, Panacea 34%, Potions 11%, Stairs 3% | Mana Potions 53%, Critical hits 25%, Kills 13%, Stairs 7%, Panacea 3% | Hits taken by you 100%
BUTTONS: [1] Back to town
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "say Apothecary, Rogue, Ranger went 61 to floor 98 on Idle, three trips on one press. I did NOT expect that: my ladder says floor 60 and this build is 38 floors past it. A Fallen Knight, a Treant, a Knight stopped it.; press Back to town; go The old well; press How deep; look; press Go down; look; key Escape; items; more"
```

```text
Call 15 of 75, run 3 of 40, about 0.3 hours played
Noted.
ON YOU: [weapon] Sharp Maul (magic, level 86, weapon): 24–31 damage, two-handed, +3 weapon damage | [helmet] Ram's Brow (unique, level 86, helmet): +10 Health, 6% chance a weapon hit stuns the enemy for a turn, +5 armor, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [chest] Iron Jerkin (rare, level 85, chest): +38 Health, +5 armor, +4% dodge | [gloves] Proud Gloves (rare, level 86, gloves): +6% crit chance, +7 mana, +3 weapon damage | [boots] Lucky Boots (rare, level 88, boots): +2% dodge, +7 mana, +21 Health, +5 armor | [ring] Midnight Ring (rare, level 88, ring): +4% crit chance, +4 spell power, +21 Health | [amulet] Patient Amulet (rare, level 86, amulet): +7 mana, +4% dodge, +21 Health | [ring2] Harvest Ring (rare, level 86, ring): +4% crit chance, +7 mana, +4 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Raven Maul (rare, level 88, weapon): 25–32 damage, two-handed, +4 spell power, +21 Health, +7 mana {if equipped: -2 damage, +21 Health, +7 mana, +4 spell power} | ▲ Restless Ring (rare, level 87, ring): +4% crit chance, +4% dodge, +4 spell power {if equipped: -7 mana} | ▲ Wayward Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +4 spell power, +21 Health {if equipped: +21 Health, -7 mana, +4 spell power} | Pale Ring (rare, level 96, ring): +4% dodge, +4% crit chance {if equipped: -7 mana, -4 spell power} | Greataxe of the Fox (magic, level 92, weapon): 15–44 damage, two-handed, +4% dodge {if equipped: -1 damage} | Boots of the Mind (magic, level 92, boots): +2% dodge, +7 mana {if equipped: -21 Health, -5 armor, -8 % of a monster hit turned away} | Maul of the Mind (magic, level 92, weapon): 26–33 damage, two-handed, +7 mana {if equipped: -1 damage, +7 mana} | Dusk Boots (rare, level 92, boots): +6% dodge, +7 mana, +22 Health {if equipped: +1 Health, -5 armor, -8 % of a monster hit turned away} | Wayward Short Sword (rare, level 88, weapon): 14–21 damage, +4% dodge, +21 Health {if equipped: -13 damage, +21 Health} | Buckler of Vigor (magic, level 88, offhand): +5 armor, +21 Health {if equipped: -26.5 damage, +21 Health, +5 armor, +2 % of a monster hit turned away} | Midnight Leather Cap (rare, level 88, helmet): +11 Health, +4 spell power, +4% dodge {if equipped: +1 Health, -5 armor, +4 spell power, -8 % of a monster hit turned away} | Amulet of the Mind (magic, level 88, amulet): +7 mana {if equipped: -21 Health} | Chain Shirt of Precision (magic, level 88, chest): +7 armor, +4% crit chance {if equipped: -38 Health, +2 armor, +2 % of a monster hit turned away} | Lucky Gloves (rare, level 88, gloves): +2% crit chance, +7 mana, +28% gold found, +4% dodge {if equipped: -3 damage} | Buckler of the Fox (magic, level 88, offhand): +5 armor, +4% dodge {if equipped: -26.5 damage, +5 armor, +2 % of a monster hit turned away} | Crooked Leather Cap (rare, level 88, helmet): +32 Health, +28% chance of magic or better gear {if equipped: +22 Health, -5 armor, -8 % of a monster hit turned away} | Amulet of the Fox (magic, level 88, amulet): +4% dodge {if equipped: -21 Health, -7 mana} | Chain Shirt of Vigor (magic, level 88, chest): +7 armor, +21 Health {if equipped: -17 Health, +2 armor, +2 % of a monster hit turned away} (and 111 more, lower level)
That was all of it.
Millbrook | Biscuit | 39452 gold | Character level 89 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 288 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "go The old well; press How deep; look"
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "key Escape; go Training hall; press Classes; look"
```

```text
Call 16 of 75, run 3 of 40, about 0.3 hours played
The old well | 39452 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | The deepest each set of classes has got, and the level you were. The one you've got on is marked. | Floor Classes Your level Trips | 98 Apothecary, Rogue, Ranger from floor 61 89 3
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder [4] How deep*
```

```text
Call 17 of 75, run 3 of 40, about 0.3 hours played
Training hall | Character level 89 | 39452 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 89 | always | Warrior 85 | Pyromancer 85 | Mage 85 | Priest 85 | Druid 85 | Rogue 85 | slot 2 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | slot 3 | Apothecary 85 | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Rogue out | Its talent points come back to you to spend again. | Rogue 85 | 23,169 of 74,977 XP | Gets in close, kills things and gets mana for it. Its critical hits pay from any distance, so it can keep a caster going too. It has nothing to heal or protect itself with, so bring a class that does, or kill fast enough that it doesn't matter. | Passive: Cutthroat gives you 4 mana when an enemy dies next to you, and dazes the others next to you for a turn (but not bosses). A dazed enemy isn't paying attention, so Backstab does double on it. Your critical hits give you 3 mana too, from any distance. | Stat growth | +3 weapon damage · next point at level 97 | +0.1% crit per level (+4.7% for you) | +1 mana | Backstab 2 ma ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Last run [13] Adventurer 89 always [14] Warrior 85 [15] Pyromancer 85 [16] Mage 85 [17] Priest 85 [18] Druid 85 [19] Rogue 85 slot 2* [20] Paladin 85 [21] Necromancer 85 [22] Esotericist 85 [23] Ranger 85 slot 3 [24] Apothecary 85 slot 1 [25] Take Rogue out
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Last run; look; more"
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 6; press Classes; look"
```

```text
Call 18 of 75, run 3 of 40, about 0.3 hours played
...na · no cooldown | Hit an adjacent enemy for 160% weapon damage, or double that if it isn't paying attention to you, which means asleep, stunned, Rooted or busy with one of your summons. | Damage 56–67 (160% of your weapon's 35–42) | Shadowstep 3 mana · 8 turn cooldown | Step behind an enemy up to 5 tiles away. It loses track of you until your next hit, so a Backstab does double damage. | Mark for Death 3 mana · 10 turn cooldown | Mark an enemy up to 7 tiles away for 8 turns. It takes 25% more damage from you, and if it dies while marked, Cutthroat counts it wherever it is. | Killing Spree 6 mana · 20 turn cooldown | For 8 turns, you hit 20% harder, Cutthroat counts every kill wherever it happens, and each kill brings Shadowstep back. | STILL TO COME | Execute from a quest
Training hall | Character level 89 | 39452 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Rogue 85 | ✕ | Slot 3 | Ranger 85 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 90. You fell. | Damage 12,213 | Acid Flask | 5,502 · 45% | Volley | 4,882 · 40% | Burning | 1,303 · 11% | Your weapon | 526 · 4% | Healing 2,371 | Salve | 1,244 · 52% | Panacea | 808 · 34% | Potions | 253 · 11% | Stairs | 66 · 3% | Mana 2,515 | Potions | 1,343 · 53% | Critical hits | 624 · 25% | Kills | 319 · 13% | Stairs | 166 · 7% | Panacea | 63 · 3% | Hits taken by 2,559 | You | 2,559 · 100%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Rogue 85 [6] ✕ [7] Slot 3 Ranger 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

```text
Call 19 of 75, run 3 of 40, about 0.3 hours played
Training hall | Character level 89 | 3 talent points to spend | 39452 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Ranger 85 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 3 | Last run | Classes | Adventurer 89POINTS | always | Warrior 85 | Pyromancer 85 | Mage 85 | Priest 85 | Druid 85 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85POINTS | slot 2 | Apothecary 85POINTS | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Rogue in slot 3 | Rogue 85 | 23,169 of 74,977 XP | Gets in close, kills things and gets mana for it. Its critical hits pay from any distance, so it can keep a caster going too. It has nothing to heal or protect itself with, so bring a class that does, or kill fast enough that it doesn't matter. | Passive: Cutthroat gives you 4 mana when an enemy dies next to you, and dazes the others next to you for a turn (but not bosses). A dazed enemy isn't paying attention, so Backstab does double on it. Your critical hits give you 3 mana too, from any distance. | Stat growth | +3 weapon damage · next point at level 97 | +0.1% crit per level (+4.7% for you) |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Ranger 85 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds 3 [10] Last run [11] Adventurer 89POINTS always [12] Warrior 85 [13] Pyromancer 85 [14] Mage 85 [15] Priest 85 [16] Druid 85 [17] Rogue 85* [18] Paladin 85 [19] Necromancer 85 [20] Esotericist 85 [21] Ranger 85POINTS slot 2 [22] Apothecary 85POINTS slot 1 [23] Put Rogue in slot 3
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 6; press Necromancer 85; press Put Necromancer in slot 2; press Druid 85; press Put Druid in slot 3; press Ability bar; look"
```

```text
Call 20 of 75, run 3 of 40, about 0.3 hours played
Training hall | Character level 89 | 12 talent points to spend | 39452 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Necromancer 85 | ✕ | Slot 3 | Druid 85 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Ability bar · 5 / 5 | 1 | Salve | 0 mp | ✕ | 2 | Field Brew | 6 mp | ✕ | 3 | Acid Flask | 6 mp | ✕ | 4 | Panacea | 8 mp | ✕ | 5 | Raise Dead | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Apothecary | 1 Salve 0 mp | 2 Field Brew 6 mp | 3 Acid Flask 6 mp | 4 Panacea 8 mp | Necromancer | 5 Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Druid | + Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Necromancer 85 [6] ✕ [7] Slot 3 Druid 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 12 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Salve 0 mp [23] 2 Field Brew 6 mp [24] 3 Acid Flask 6 mp [25] 4 Panacea 8 mp [26] 5 Raise Dead 4 mp [27] + Bone Spear 3 mp [28] + Corpse Explosion 4 mp [29] + Army of the Dead 10 mp [30] + Entangle 3 mp [31] + Call Wolf 6 mp [32] + Thornskin 5 mp [33] + Overgrowth 6 mp
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 14; press + Call Wolf 6 mp; press Talents and builds 12; press Necromancer; look; more; press Druid; look; more"
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Druid; look; more"
```

```text
Call 21 of 75, run 3 of 40, about 0.3 hours played
That was all of it.
That was all of it.
Training hall | Character level 89 | 12 talent points to spend | 39452 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Necromancer 85 | ✕ | Slot 3 | Druid 85 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Necromancer POINTS | Druid POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Necromancer 85 [6] ✕ [7] Slot 3 Druid 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Apothecary POINTS [16] Necromancer POINTS [17] Druid POINTS* [18] + (Barkhide) [19] + (Wild Heart)
```

```text
Call 22 of 75, run 3 of 40, about 0.3 hours played
...4 | Spend 9 more points above | Thicket | 0 / 3 | Overgrowth lasts 3 turns longer per rank. | + | − | Rootwise | 0 / 3 | Rooted enemies take 5% more damage from you per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Call Wolf comes back 3 turns sooner per rank. | + | − | Alpha | Milestone | Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Creeping Roots | 0 / 3 | Entangle's roots hold 1 turn longer per rank. | + | − | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Hidden Paths | Milestone | While you stand in Overgrowth, enemies that can't see you lose track of you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Necromancer 85 [6] ✕ [7] Slot 3 Druid 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Apothecary POINTS [16] Necromancer POINTS [17] Druid POINTS* [18] + (Barkhide) [19] + (Wild Heart)
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Wild Heart); press + (Wild Heart); press + (Wild Heart); press + (Thick Fur); press + (Thick Fur); press + (Thick Fur); press + (Sharp Fangs); press + (Sharp Fangs); press + (Sharp Fangs); press Necromancer POINTS; look; more"
```

```text
Call 23 of 75, run 3 of 40, about 0.3 hours played
...4 | Spend 9 more points above | Thicket | 0 / 3 | Overgrowth lasts 3 turns longer per rank. | + | − | Rootwise | 0 / 3 | Rooted enemies take 5% more damage from you per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Call Wolf comes back 3 turns sooner per rank. | + | − | Alpha | Milestone | Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Creeping Roots | 0 / 3 | Entangle's roots hold 1 turn longer per rank. | + | − | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Hidden Paths | Milestone | While you stand in Overgrowth, enemies that can't see you lose track of you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 89 | 3 talent points to spend | 39452 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Necromancer 85 | ✕ | Slot 3 | Druid 85 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Necromancer POINTS | Druid POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeletons falls apart,  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Necromancer 85 [6] ✕ [7] Slot 3 Druid 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Apothecary POINTS [16] Necromancer POINTS* [17] Druid POINTS [18] + (Dark Pact) [19] + (Grave Dust)
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Dark Pact); press + (Dark Pact); press + (Dark Pact); key Escape; enter delve 61; idle"
```

```text
Call 24 of 75, run 6 of 40, about 0.6 hours played
You fell on floor 90 of the Delve (A Fallen Knight got you), so the run is over: 365 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 88 of the Delve (Gloomtooth the Kobold Digger got you), so the run is over: 347 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 87 of the Delve (A Slag Golem got you), so the run is over: 374 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 90. 926 gold, 24,136 XP and 34 items. Stopped: Glassblower (out of Herbs).
You fell | Back to town | A Slag Golem got you | From floor 61 down to floor 87 | Your deepest is floor 98. | Kept 7,913 experience and 53 of 106 gold | Kept your best find: Leather Cap | Lost everything else you found since the last landing | Already up in the bucket: 259 gold and 9 items | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Ring of Fortune | Short Sword of Embers | Ring of Precision | Boots of Embers | Short Sword of the Fox | Tome | Buckler of Embers | Gloves of Embers | Jerkin of the Fox | What did the work | Damage Your weapon 72%, Wolf 13%, Acid Flask 9%, Skeleton 5%, Burning 1% | Healing Salve 83%, Potions 15%, Stairs 2% | Mana Stairs 83%, Potions 17% | Hits taken by you 82%, Wolf 14%, Skeleton 3% | Never used Panacea
BUTTONS: [1] Back to town
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "say Apothecary, Necro, Druid: floor 90, 88, 87 from 61. It died of thirst: no class makes mana, 83% of mana came from stairs, 72% of damage was my bare weapon. Expected worse actually. But Panacea NEVER got used in three falls, and the card doesnt say why. No mana? Idle rule? I cant tell.; press Back to town; go Training hall; press 6; press 7; look"
```

```text
Call 25 of 75, run 6 of 40, about 0.6 hours played
Noted.
Training hall | Character level 89 | 3 talent points to spend | 40378 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Druid 85 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 3 | Last run | Classes | Adventurer 89POINTS4 FOR YOUR BAR | always | Warrior 85 | Pyromancer 85 | Mage 85 | Priest 85 | Druid 85POINTS3 FOR YOUR BAR | slot 2 | Rogue 85 | Paladin 85 | Necromancer 85 | Esotericist 85 | Ranger 85 | Apothecary 85POINTS1 FOR YOUR BAR | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Necromancer in slot 3 | Necromancer 85 | 7,857 of 74,977 XP | Turns every fight into a bigger one, on your side. Needs things to die first, so bring a class that kills them. | Passive: Enemies that die within 4 tiles of you leave a corpse for 15 turns, for your abilities to raise or blow up. | Stat growth | +2 spell power | +2 mana · next point at level 91 | Raise Dead 4 mana · no cooldown | Raise a Skeleton from a corpse up to 5 tiles away. It fights beside you for 20 turns, or until it dies. You can have 2 at once; raising another lets the oldest go. | Bone Spear Spell 3 mana · no cooldown | A spear of  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Druid 85 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 3 [10] Last run [11] Adventurer 89POINTS4 FOR YOUR BAR always [12] Warrior 85 [13] Pyromancer 85 [14] Mage 85 [15] Priest 85 [16] Druid 85POINTS3 FOR YOUR BAR slot 2 [17] Rogue 85 [18] Paladin 85 [19] Necromancer 85* [20] Esotericist 85 [21] Ranger 85 [22] Apothecary 85POINTS1 FOR YOUR BAR slot 1 [23] Put Necromancer in slot 3
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 6; press Esotericist 85; press Put Esotericist in slot 2; press Mage 85; press Put Mage in slot 3; press Ability bar; look"
```

```text
Call 26 of 75, run 6 of 40, about 0.6 hours played
Training hall | Character level 89 | 12 talent points to spend | 40378 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Esotericist 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Ability bar · 5 / 5 | 1 | Salve | 0 mp | ✕ | 2 | Reprise | 4 mp | ✕ | 3 | Acid Flask | 6 mp | ✕ | 4 | Panacea | 8 mp | ✕ | 5 | Recollection | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Apothecary | 1 Salve 0 mp | + Field Brew 6 mp | 3 Acid Flask 6 mp | 4 Panacea 8 mp | Esotericist | 5 Recollection 2 mp | 2 Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Esotericist 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 12 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Salve 0 mp [23] + Field Brew 6 mp [24] 3 Acid Flask 6 mp [25] 4 Panacea 8 mp [26] 5 Recollection 2 mp [27] 2 Reprise 4 mp [28] + Litany 6 mp [29] + Forgotten Rite 10 mp [30] + Magic Missile 3 mp [31] + Arcane Blast 7 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp [34] + Starfall 14 mp
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 14; press + Arcane Blast 7 mp; press Talents and builds 12; press Esotericist POINTS; look; more; press Mage POINTS; look; more"
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Mage POINTS; look; more"
```

```text
Call 27 of 75, run 6 of 40, about 0.6 hours played
That was all of it.
That was all of it.
Training hall | Character level 89 | 12 talent points to spend | 40378 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Esotericist 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Esotericist POINTS | Mage POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Esotericist 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Apothecary POINTS [16] Esotericist POINTS [17] Mage POINTS* [18] + (Focus) [19] + (Deep Reserves)
```

```text
Call 28 of 75, run 6 of 40, about 0.6 hours played
... Arcane Feedback | Milestone | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Milestone | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Esotericist 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Apothecary POINTS [16] Esotericist POINTS [17] Mage POINTS* [18] + (Focus) [19] + (Deep Reserves)
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); press Esotericist POINTS; look; more"
```

```text
Call 29 of 75, run 6 of 40, about 0.6 hours played
... Arcane Feedback | Milestone | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Milestone | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 89 | 3 talent points to spend | 40378 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Apothecary 85 | ✕ | Slot 2 | Esotericist 85 | ✕ | Slot 3 | Mage 85 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Apothecary POINTS | Esotericist POINTS | Mage POINTS | Esotericist tree · 0 points | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise covers your next two abilit ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Apothecary 85 [4] ✕ [5] Slot 2 Esotericist 85 [6] ✕ [7] Slot 3 Mage 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Apothecary POINTS [16] Esotericist POINTS* [17] Mage POINTS [18] + (Studious) [19] + (Obscure Lore)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Obscure Lore); press + (Obscure Lore); press + (Obscure Lore); key Escape; enter delve 61; idle"
```

```text
Call 30 of 75, run 9 of 40, about 0.9 hours played
You fell on floor 83 of the Delve (Thornclaw the Gargoyle got you), so the run is over: 295 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 80 of the Delve (A Fallen Knight got you), so the run is over: 339 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 85 of the Delve (A Fallen Knight got you), so the run is over: 351 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 85. 804 gold, 19,069 XP (level 89 to 90) and 39 items. Stopped: Glassblower (out of Herbs).
You fell | Back to town | A Fallen Knight got you | From floor 61 down to floor 85 | That's the deepest these classes have got together. | Kept 6,354 experience and 38 of 77 gold | Kept your best find: Maul of Vigor | Lost everything else you found since the last landing | Already up in the bucket: 276 gold and 16 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Maul of Precision | Maul of Embers | Amulet of the Scholar | Chain Shirt | Brother Tam's Hymnal | Short Sword of Precision | Short Sword of the Fox | Sturdy Tome | Hand Axe of the Fox | Heartrot Seed | Gloves of the Mind | Moonlit Tome | Gloves | Chain Shirt of the Fox | Short Sword of Precision | The Fence's Gloves | What did the work | Damage Your weapon 51%, Recollection 28%, Acid Flask 19%, Burning 1%, Spell Echo 1% | Healing Salve 78%, Potions 18%, Stairs 4% | Mana Stairs 46%, Not repeating yourself 43%, Arcane Feedback 11% | Hits taken by you 100% | Never used Arcane Blast, Panacea
BUTTONS: [1] Back to town
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "say Eso, Mage, Apothecary: floor 83, 80, 85. Weakest so far, and Arcane Blast AND Panacea never got cast in three whole trips. The two best buttons on the bar just sat there. Surprised me, and not in a fun way.; press Back to town; press Menu; look; more"
```

```text
Call 31 of 75, run 9 of 40, about 0.9 hours played
Noted.
That was all of it.
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | On Idle, a run that ends in a clear or an Escape Scroll heads home and goes straight back into the same dungeon. It keeps that up until you stop it or fall, and whatever you find waits in your cottage. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Save for the boss | None | 1 of each | 2 of each | Auto drinks what you're carrying whenever it needs to. | Escape Scroll | Never | Under 15% | Under 25% | Once your Health drops under this, Auto reads an Escape Scroll the first moment nothing can see you, drinking Health Potions until then. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Tactics board (Give each Auto ability conditions, like only under half Health or only with three enemies in sight), Hid ...("more" shows the rest)
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On (Mode)* [6] Careful (Mode) [7] Idle (Mode) [8] Off (Mode) [9] Off (Repeat) [10] On (Repeat)* [11] Never (Health Potion) [12] Under 25% (Health Potion) [13] Under 40% (Health Potion)* [14] Under 60% (Health Potion) [15] Never (Mana Potion) [16] Under 10% (Mana Potion) [17] Under 25% (Mana Potion) [18] Under 50% (Mana Potion)* [19] None (Save for the boss)* [20] 1 of each (Save for the boss) [21] 2 of each (Save for the boss) [22] Never (Escape Scroll) [23] Under 15% (Escape Scroll)* [24] Under 25% (Escape Scroll) [25] Off (Abilities) [26] On (Abilities)* [27] Choose abilities
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 27; look; more"
```

```text
Call 32 of 75, run 9 of 40, about 0.9 hours played
...den pocket (A pocket in your coat that nobody thinks to check).
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | With an Esotericist, it goes for attacks you haven't used lately before the ones you have. Heals keep their place. | On your bar | Salve Apothecary | ↑ | ↓ | On | Panacea Apothecary | ↑ | ↓ | On | Acid Flask Apothecary | ↑ | ↓ | On | Recollection Esotericist | ↑ | ↓ | On | Arcane Blast Mage | Off | Not on your bar | Throw Rock Adventurer | Off | Bandage Adventurer | Off | Catch Breath Adventurer | Off | Power Strike Adventurer | Off | Field Brew Apothecary | On | Reprise Esotericist | Off | Litany Esotericist | Off | Forgotten Rite Esotericist | Off | Magic Missile Mage | Off | Mana Shield Mage | Off | Starfall Mage | Off
BUTTONS: [1] Back [2] Done O [3] ↓ (Salve) [4] On (Salve)* [5] ↑ (Panacea) [6] ↓ (Panacea) [7] On (Panacea)* [8] ↑ (Acid Flask) [9] ↓ (Acid Flask) [10] On (Acid Flask)* [11] ↑ (Recollection) [12] On (Recollection)* [13] Off (Arcane Blast) [14] Off (Throw Rock) [15] Off (Bandage) [16] Off (Catch Breath) [17] Off (Power Strike) [18] On (Field Brew)* [19] Off (Reprise) [20] Off (Litany) [21] Off (Forgotten Rite) [22] Off (Magic Missile) [23] Off (Mana Shield) [24] Off (Starfall)
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 13; press ↑ (Panacea); key Escape; key Escape; say Found it: Arcane Blast was switched OFF in Choose abilities, buried in the Menu. Putting it on the bar didnt switch it on and the Training hall bar never says so. Three trips wasted. Put a mark on a bar button Auto wont press.; enter delve 61; idle"
```

```text
Call 33 of 75, run 12 of 40, about 1.1 hours played
Noted.
You fell on floor 88 of the Delve (A Fallen Knight got you), so the run is over: 364 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 87 of the Delve (An Ice Archer got you), so the run is over: 411 kills in all.
Repeat sends you straight back in (run 3). You read an Escape Scroll, so the run is over: 407 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 90. 1,065 gold, 34,631 XP and 38 items. Stopped: Glassblower (out of Herbs).
Back in town | Back to town | From floor 61 down to floor 90 | That's the deepest these classes have got together. | 407 kills · 22414 XP earned (kept) | Banked 415 gold and brought home 15 items (see your cottage). | Lowest Health: 11 of 182 · 5 Health Potions and 4 Mana Potions used | A hound pup followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Amulet of Vigor | Boots of Embers | Gloves of the Fox | Ring of the Scholar | Sturdy Boots | Wayward Tome | The Fence's Gloves | Solemn Jerkin | Greataxe of the Fox | Jerkin of Precision | Buckler | Spiteful Maul | Leather Cap of Vigor | Gloves of the Fox | Bow of Precision | What did the work | Damage Acid Flask 32%, Your weapon 28%, Recollection 25%, Arcane Blast 13%, Burning 1% | Healing Salve 71%, Potions 21%, Stairs 8% | Mana Not repeating yourself 45%, Stairs 24%, Potions 18%, Arcane Feedback 13% | Hits taken by you 100% | Never used Panacea
BUTTONS: [1] Back to town
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Back to town; say With Blast on: 88, 87, escaped at 90. Panacea is still Never used, even first in the list, while my Health hit 11 of 182. Is it mana? The card should say why a button never fired.; items"
```

```text
Call 34 of 75, run 12 of 40, about 1.1 hours played
Noted.
ON YOU: [weapon] Sharp Maul (magic, level 86, weapon): 24–31 damage, two-handed, +3 weapon damage | [helmet] Ram's Brow (unique, level 86, helmet): +10 Health, 6% chance a weapon hit stuns the enemy for a turn, +5 armor, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [chest] Iron Jerkin (rare, level 85, chest): +38 Health, +5 armor, +4% dodge | [gloves] Proud Gloves (rare, level 86, gloves): +6% crit chance, +7 mana, +3 weapon damage | [boots] Lucky Boots (rare, level 88, boots): +2% dodge, +7 mana, +21 Health, +5 armor | [ring] Midnight Ring (rare, level 88, ring): +4% crit chance, +4 spell power, +21 Health | [amulet] Patient Amulet (rare, level 86, amulet): +7 mana, +4% dodge, +21 Health | [ring2] Harvest Ring (rare, level 86, ring): +4% crit chance, +7 mana, +4 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Raven Maul (rare, level 88, weapon): 25–32 damage, two-handed, +4 spell power, +21 Health, +7 mana {if equipped: -2 damage, +21 Health, +7 mana, +4 spell power} | ▲ Restless Ring (rare, level 87, ring): +4% crit chance, +4% dodge, +4 spell power {if equipped: -7 mana} | ▲ Wayward Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +4 spell power, +21 Health {if equipped: +21 Health, -7 mana, +4 spell power} | ▲ Quiet Chain Shirt (rare, level 72, chest): +10 armor, +18 Health, +4 spell power {if equipped: -20 Health, +5 armor, +4 spell power, +6 % of a monster hit turned away} | ▲ Abbot's Censer (unique, level 72, amulet): +9 spell power, +12 mana, It's still smoking, faintly. Better not to ask what's burning in there. {if equipped: -21 Health, +5 mana, +9 spell power} | Pale Ring (rare, level 96, ring): +4% dodge, +4% crit chance {if equipped: -7 mana, -4 spell power} | Greataxe of the Fox (magic, level 92, weapon): 15–44 damage, two-handed, +4% dodge {if equipped: -1 damage} | Boots of the Mind (magic, level 92, boots): +2% dodge, +7 mana {if equipped: -21 Health, -5 armor, -10 % of a monster hit turned away} | Maul of the Mind (magic, level 92, weapon): 26–33 damage, two-handed, +7 mana {if equipped: -1 damage, +7 mana} | Dusk Boots (rare, level 92, boots): +6% dodge, +7 mana, +22 Health {if equipped: +1 Health, -5 armor, -10 % of a monster hit turned away} | Wayward Short Sword (rare, level 88, weapon): 14–21 damage, +4% dodge, +21 Health {if equipped: -13 damage, +21 Health} | Buckler of Vigor (magic, level 88, offhand): +5 armor, +21 Health {if equipped: -26.5 damage, +21 Health, +5 armor, +6 % of a monster hit turned away} | Midnight Leather Cap (rare, level 88, helmet): +11 Health, +4 spell power, +4% dodge {if equipped: +1 Health, -5 armor, +4 spell power, -10 % of a monster hit turned away} | Amulet of the Mind (magic, level 88, amulet): +7 mana {if equipped: -21 Health} | Chain Shirt of Precision (magic, level 88, chest): +7 armor, +4% crit chance {if equipped: -38 Health, +2 armor, +3 % of a monster hit turned away} | Lucky Gloves (rare, level 88, gloves): +2% crit chance, +7 mana, +28% gold found, +4% dodge {if equipped: -3 damage} | Buckler of the Fox (magic, level 88, offhand): +5 armor, +4% dodge {if equipped: -26.5 damage, +5 armor, +6 % of a monster hit turned away} | Crooked Leather Cap (rare, level 88, helmet): +32 Health, +28% chance of magic or better gear {if equipped: +22 Health, -5 armor, -10 % of a monster hit turned away} (and 222 more, lower level)
Millbrook | Biscuit | 42247 gold | Character level 90 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 79 Peat, 65 Bricks, 394 Stormglass, 15 Lenses, 288 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "wear Raven Maul; go Training hall; press Classes; press 8; press 6; press 4; press Warrior 85; press Put Warrior in slot 1; press Paladin 85; press Put Paladin in slot 2; press Druid 85; press Put Druid in slot 3; press Ability bar; look"
```

```text
Call 35 of 75, run 12 of 40, about 1.1 hours played
You equip Raven Maul (level 88) instead of Sharp Maul.
Training hall | Character level 90 | 30 talent points to spend | 42247 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Paladin 85 | ✕ | Slot 3 | Druid 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Iron Strike | 4 mp | ✕ | 2 | War Cry | 4 mp | ✕ | 3 | Charge | 5 mp | ✕ | 4 | Cleave | 5 mp | ✕ | 5 | Holy Strike | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Iron Strike 4 mp | 2 War Cry 4 mp | 3 Charge 5 mp | 4 Cleave 5 mp | Paladin | 5 Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Druid | + Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Paladin 85 [6] ✕ [7] Slot 3 Druid 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Iron Strike 4 mp [23] 2 War Cry 4 mp [24] 3 Charge 5 mp [25] 4 Cleave 5 mp [26] 5 Holy Strike 3 mp [27] + Lay on Hands 6 mp [28] + Shield Slam 4 mp [29] + Holy Wrath 7 mp [30] + Entangle 3 mp [31] + Call Wolf 6 mp [32] + Thornskin 5 mp [33] + Overgrowth 6 mp
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 2 War Cry 4 mp; press 3 Charge 5 mp; press + Lay on Hands 6 mp; press + Thornskin 5 mp; look; press Talents and builds 30; press Warrior POINTS; look; more"
```

```text
Call 36 of 75, run 12 of 40, about 1.1 hours played
That was all of it.
Training hall | Character level 90 | 30 talent points to spend | 42247 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Paladin 85 | ✕ | Slot 3 | Druid 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Druid POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Iron Strike hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Bulwark | Milestone | All Guard you gain is 25% bigger, from any class. | Free once tier ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Paladin 85 [6] ✕ [7] Slot 3 Druid 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS* [15] Paladin POINTS [16] Druid POINTS [17] + (Heavy Blows) [18] + (Thick Skin)
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Thick Skin); press + (Thick Skin); press + (Thick Skin); press + (Battle Rhythm); press + (Battle Rhythm); press + (Battle Rhythm); press + (Iron Skin); press + (Iron Skin); press + (Iron Skin); press Paladin POINTS; look; more"
```

```text
Call 37 of 75, run 12 of 40, about 1.1 hours played
... 3 opens. | Tier 4 | Spend 9 more points above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wide Arc | 0 / 3 | Per rank, Cleave hits 10% harder and keeps 10% more of its damage as Guard. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Warrior level 100, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 6 Guard for every enemy it reaches, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 90 | 21 talent points to spend | 42247 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Paladin 85 | ✕ | Slot 3 | Druid 85 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Talents · 21 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Druid POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Paladin 85 [6] ✕ [7] Slot 3 Druid 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 21* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Paladin POINTS* [17] Druid POINTS [18] + (Fortitude) [19] + (Righteous)
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Druid POINTS; press + (Barkhide); press + (Barkhide); press + (Barkhide); press + (Wild Stride); press + (Wild Stride); press + (Wild Stride)"
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Briars); press + (Briars); press + (Briars); key Escape; press Menu; press Auto and Idle; press Choose abilities; look"
```

```text
Call 38 of 75, run 12 of 40, about 1.1 hours played
Training hall | Character level 90 | 6 talent points to spend | 42247 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Paladin 85 | ✕ | Slot 3 | Druid 85 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Druid POINTS | Druid tree · 6 points Reset | Tier 1 | Barkhide | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 3 / 3 | +2% dodge chance per rank. (+6% dodge total) | + | − | Deep Roots | Yours | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Yours | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Th ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Paladin 85 [6] ✕ [7] Slot 3 Druid 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Paladin POINTS [17] Druid POINTS* [18] Reset [19] + (Wild Heart) [20] + (Thick Fur) [21] − (Wild Stride) [22] + (Sharp Fangs) [23] + (Briars)
```

```text
Call 39 of 75, run 12 of 40, about 1.1 hours played
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | On your bar | Lay on Hands Paladin | ↑ | ↓ | On | Thornskin Druid | ↑ | ↓ | On | Cleave Warrior | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On | Iron Strike Warrior | Off | Not on your bar | Throw Rock Adventurer | Off | Bandage Adventurer | Off | Catch Breath Adventurer | Off | Power Strike Adventurer | Off | War Cry Warrior | Off | Charge Warrior | Off | Shield Slam Paladin | Off | Holy Wrath Paladin | Off | Entangle Druid | Off | Call Wolf Druid | On | Overgrowth Druid | Off
BUTTONS: [1] Back [2] Done O [3] ↓ (Lay on Hands) [4] On (Lay on Hands)* [5] ↑ (Thornskin) [6] ↓ (Thornskin) [7] On (Thornskin)* [8] ↑ (Cleave) [9] ↓ (Cleave) [10] On (Cleave)* [11] ↑ (Holy Strike) [12] On (Holy Strike)* [13] Off (Iron Strike) [14] Off (Throw Rock) [15] Off (Bandage) [16] Off (Catch Breath) [17] Off (Power Strike) [18] Off (War Cry) [19] Off (Charge) [20] Off (Shield Slam) [21] Off (Holy Wrath) [22] Off (Entangle) [23] On (Call Wolf)* [24] Off (Overgrowth)
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 13; key Escape; key Escape; go Training hall; press Talents and builds; press Paladin POINTS; look; more"
```

```text
Call 40 of 75, run 12 of 40, about 1.1 hours played
That was all of it.
Training hall | Character level 90 | 3 talent points to spend | 42247 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Warrior 85 | ✕ | Slot 2 | Paladin 85 | ✕ | Slot 3 | Druid 85 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Paladin POINTS | Druid POINTS | Paladin tree · 9 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (+15% healing total) | + |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Warrior 85 [4] ✕ [5] Slot 2 Paladin 85 [6] ✕ [7] Slot 3 Druid 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Paladin POINTS* [17] Druid POINTS [18] Reset [19] + (Righteous) [20] + (Mercy) [21] + (Devotion) [22] − (Benevolence) [23] + (Heavy Shield) [24] + (Gleaming Shield)
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Devotion); press + (Devotion); press + (Devotion); key Escape; say Iron Strike was Off too. Turned it on before going down. This switch is a trap.; enter delve 61; idle"
```

```text
Call 41 of 75, run 15 of 40, about 1.5 hours played
Noted.
You fell on floor 99 of the Delve (A Kobold Slinger got you), so the run is over: 505 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 94 of the Delve (Thorngrin the Storm Elemental got you), so the run is over: 543 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 95 of the Delve (A Fallen Knight got you), so the run is over: 448 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 99. 1,333 gold, 81,833 XP and 40 items. Stopped: Glassblower (out of Herbs).
You fell | Back to town | A Fallen Knight got you | From floor 61 down to floor 95 | Your deepest is floor 99. | Kept 16,280 experience and 37 of 74 gold | Kept your best find: Storm Buckler | Lost everything else you found since the last landing | Already up in the bucket: 440 gold and 16 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Greataxe of Embers | Mace of the Fox | Buckler of Embers | Saint Ursel's Rod | Heartrot Seed | Old Gloves | Leather Cap | Boots of Vigor | Faithful Hand Axe | Jerkin of the Fox | The Captain's Tricorn | Sturdy Tome | Sharp Maul | Mace of Precision | Widow's Hand Axe | Hand Axe of the Mind | What did the work | Damage Retribution 35%, Cleave 27%, Thornskin 21%, Holy Strike 17% | Healing Lay on Hands 35%, Holy Strike 33%, Stairs 23%, Potions 10% | Mana Getting hit 75%, Stairs 13%, Lay on Hands 8%, Potions 4% | Hits taken by Guard 50%, you 50% | Never used Iron Strike
BUTTONS: [1] Back to town
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Back to town; say Warrior, Paladin, Druid: 99, 94, 95. Best yet. Not impossible to kill and finishes fights fine, Retribution and Thornskin kill things for you. A Kobold Slinger ending the 99 run made me laugh.; go The old well; press The ladder; look; more"
```

```text
Call 42 of 75, run 15 of 40, about 1.5 hours played
Noted.
That was all of it.
The old well | 43580 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Build it to floor 70 | Tobin's got everything he needs | 50 Peat, 10 Bricks, 9,000 gold | The ladder goes down to floor 60, so you can start from floor 61, or from any landing above it. He does it 10 floors at a time. | AFTER THAT | Floor 80 · 50 Stormglass, 8 Lenses, 12,000 gold | Floor 90 · 60 Rime, 8 Cold Stores (you have 0), 16,000 gold
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder* [4] How deep [5] Build it to floor 70
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Build it to floor 70; press Build it to floor 80; look"
```

```text
Call 43 of 75, run 15 of 40, about 1.5 hours played
The old well | 22580 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Build it to floor 90 | You're short for this one | 60 Rime, 8 Cold Stores (you have 0), 16,000 gold | The ladder goes down to floor 80, so you can start from floor 81, or from any landing above it. He does it 10 floors at a time. | AFTER THAT | Floor 100 · 60 Relics (you have 0), 8 Restored Relics (you have 0), 20,000 gold | Floor 110 · 60 Void Shards (you have 0), 8 Void Ingots (you have 0), 25,000 gold | The ladder goes down to floor 80 now. You can start from floor 81.
BUTTONS: [1] Leave Esc [2] Go down [3] The ladder* [4] How deep (greyed: Build it to floor 90)
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "say Built the ladder to 80 for 21k gold plus Peat, Stormglass and Lenses I had lying about. Now testing whether starting at 81 is worth it with the Warrior build.; key Escape; enter delve 81; idle"
```

```text
Call 44 of 75, run 18 of 40, about 1.6 hours played
Noted.
You read an Escape Scroll, so the run is over: 243 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 96 of the Delve (A Fallen Knight got you), so the run is over: 217 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 87 of the Delve (Grimbelly the Fallen Knight got you), so the run is over: 98 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 96. 448 gold, 47,057 XP and 14 items. Stopped: Glassblower (out of Herbs).
You fell | Back to town | Grimbelly the Fallen Knight got you | From floor 81 down to floor 87 | Your deepest is floor 99. | Kept 2,014 experience and 41 of 83 gold | Kept your best find: Crown of Thistles | Lost everything else you found | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | What did the work | Damage Retribution 27%, Thornskin 26%, Cleave 25%, Holy Strike 23% | Healing Holy Strike 43%, Potions 23%, Lay on Hands 19%, Stairs 15% | Mana Getting hit 81%, Stairs 13%, Lay on Hands 6% | Hits taken by you 68%, Guard 32% | Never used Iron Strike
BUTTONS: [1] Back to town
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Back to town; go Your cottage; look; more"
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "key Escape; items"
```

```text
Call 45 of 75, run 18 of 40, about 1.6 hours played
That was all of it.
Millbrook | Biscuit | 23028 gold | Character level 90 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 29 Peat, 55 Bricks, 344 Stormglass, 7 Lenses, 288 Rime
BUTTONS: [1] Menu O
```

```text
Call 46 of 75, run 18 of 40, about 1.6 hours played
ON YOU: [weapon] Raven Maul (rare, level 88, weapon): 25–32 damage, two-handed, +4 spell power, +21 Health, +7 mana | [helmet] Ram's Brow (unique, level 86, helmet): +10 Health, 6% chance a weapon hit stuns the enemy for a turn, +5 armor, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [chest] Iron Jerkin (rare, level 85, chest): +38 Health, +5 armor, +4% dodge | [gloves] Proud Gloves (rare, level 86, gloves): +6% crit chance, +7 mana, +3 weapon damage | [boots] Lucky Boots (rare, level 88, boots): +2% dodge, +7 mana, +21 Health, +5 armor | [ring] Midnight Ring (rare, level 88, ring): +4% crit chance, +4 spell power, +21 Health | [amulet] Patient Amulet (rare, level 86, amulet): +7 mana, +4% dodge, +21 Health | [ring2] Harvest Ring (rare, level 86, ring): +4% crit chance, +7 mana, +4 spell power
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Pale Ring (rare, level 88, ring): +21 Health, +4% dodge {if equipped: +21 Health, -7 mana, -4 spell power} | ▲ Wayward Gloves (rare, level 85, gloves): +2% crit chance, +3 weapon damage, +4 spell power, +21 Health {if equipped: +21 Health, -7 mana, +4 spell power} | Boots of Embers (magic, level 100, boots): +2% dodge, +5 spell power {if equipped: -21 Health, -5 armor, -7 mana, +5 spell power, -2 % of a monster hit turned away} | Pale Ring (rare, level 96, ring): +4% dodge, +4% crit chance {if equipped: -7 mana, -4 spell power} | Mace of Embers (magic, level 94, weapon): 19–22 damage, +5 spell power {if equipped: -8 damage, -21 Health, -7 mana, +1 spell power} | Gloves (normal, level 93, gloves): +2% crit chance {if equipped: -3 damage, -7 mana} | Greataxe of the Fox (magic, level 92, weapon): 15–44 damage, two-handed, +4% dodge {if equipped: +1 damage, -21 Health, -7 mana, -4 spell power} | Boots of the Mind (magic, level 92, boots): +2% dodge, +7 mana {if equipped: -21 Health, -5 armor, -2 % of a monster hit turned away} | Maul of the Mind (magic, level 92, weapon): 26–33 damage, two-handed, +7 mana {if equipped: +1 damage, -21 Health, -4 spell power} | Sturdy Tome (magic, level 92, offhand): +10% spell damage, +4 spell power, +5 armor {if equipped: -24.5 damage, -21 Health, +5 armor, -7 mana} | Mace of Vigor (magic, level 92, weapon): 18–22 damage, +22 Health {if equipped: -8.5 damage, +1 Health, -7 mana, -4 spell power} | Storm Buckler (rare, level 92, offhand): +5 armor, +5 spell power, +7 mana {if equipped: -24.5 damage, -21 Health, +5 armor, +1 spell power} | Jerkin of the Mind (magic, level 92, chest): +18 Health, +7 mana {if equipped: -20 Health, -5 armor, +7 mana, -2 % of a monster hit turned away} | Mire Mother's Locket (unique, level 92, amulet): Healing is 12% stronger, Potions do 15% more, There's a lock of hair inside. You don't want to know whose. {if equipped: -21 Health, -7 mana} | Stubborn Amulet (rare, level 89, amulet): +4% crit chance, +9% XP earned {if equipped: -21 Health, -7 mana} | Midnight Leather Cap (rare, level 88, helmet): +11 Health, +4 spell power, +4% dodge {if equipped: +1 Health, -5 armor, +4 spell power, -2 % of a monster hit turned away} | Chain Shirt of Precision (magic, level 88, chest): +7 armor, +4% crit chance {if equipped: -38 Health, +2 armor} | Crooked Leather Cap (rare, level 88, helmet): +32 Health, +28% chance of magic or better gear {if equipped: +22 Health, -5 armor, -2 % of a monster hit turned away} (and 276 more, lower level)
Millbrook | Biscuit | 23028 gold | Character level 90 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 29 Peat, 55 Bricks, 344 Stormglass, 7 Lenses, 288 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "go Training hall; press Classes; press 8; press 6; press 4; press Rogue 85; press Put Rogue in slot 1; press Pyromancer 85; press Put Pyromancer in slot 2; press Esotericist 85; press Put Esotericist in slot 3; press Ability bar; look"
```

```text
Call 47 of 75, run 18 of 40, about 1.6 hours played
Training hall | Character level 90 | 30 talent points to spend | 23028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Rogue 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Ability bar · 5 / 5 | 1 | Backstab | 2 mp | ✕ | 2 | Shadowstep | 3 mp | ✕ | 3 | Mark for Death | 3 mp | ✕ | 4 | Killing Spree | 6 mp | ✕ | 5 | Firebolt | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Rogue | 1 Backstab 2 mp | 2 Shadowstep 3 mp | 3 Mark for Death 3 mp | 4 Killing Spree 6 mp | Pyromancer | 5 Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Esotericist | + Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Rogue 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 30 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Backstab 2 mp [23] 2 Shadowstep 3 mp [24] 3 Mark for Death 3 mp [25] 4 Killing Spree 6 mp [26] 5 Firebolt 3 mp [27] + Fireball 8 mp [28] + Wildfire 6 mp [29] + Flashfire 8 mp [30] + Recollection 2 mp [31] + Reprise 4 mp [32] + Litany 6 mp [33] + Forgotten Rite 10 mp
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press 2 Shadowstep 3 mp; press 4 Killing Spree 6 mp; press 5 Firebolt 3 mp; press + Fireball 8 mp; press + Recollection 2 mp; press + Bandage 3 mp; press Talents and builds 30; press Pyromancer POINTS; look; more"
```

```text
Call 48 of 75, run 18 of 40, about 1.6 hours played
That was all of it.
Training hall | Character level 90 | 30 talent points to spend | 23028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Rogue 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 30 | Last run | Talents · 30 of 30 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Pyromancer POINTS | Esotericist POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Rogue 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 30* [12] Last run [13] Adventurer POINTS [14] Rogue POINTS [15] Pyromancer POINTS* [16] Esotericist POINTS [17] + (Kindling) [18] + (Hot Hands)
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press + (Pyre); press + (Pyre); press + (Pyre); press + (Heat Shield); press + (Heat Shield); press + (Heat Shield); press Rogue POINTS; press + (Ruthless); press + (Ruthless); press + (Ruthless); press + (Opportunist); press + (Opportunist); press + (Opportunist)"
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press + (Serrated); press + (Serrated); press + (Serrated); press Esotericist POINTS; press + (Obscure Lore); press + (Obscure Lore); press + (Obscure Lore); look"
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "key Escape; press Menu; press Auto and Idle; press Choose abilities; look"
```

```text
Call 49 of 75, run 18 of 40, about 1.6 hours played
Training hall | Character level 90 | 15 talent points to spend | 23028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Rogue 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Pyromancer POINTS | Esotericist POINTS | Rogue tree · 6 points Reset | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 3 / 3 | Backstab hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 3 / 3 | Cutthroat gives 1 more mana per rank. (+3 mana total) | + | − | Quick Hands | Yours | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Yours | An enemy that dies while ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Rogue 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS* [16] Pyromancer POINTS [17] Esotericist POINTS [18] Reset [19] + (Sharp Edges) [20] + (Cold Blood) [21] − (Opportunist) [22] + (Lingering Mark) [23] + (Serrated)
```

```text
Call 50 of 75, run 18 of 40, about 1.6 hours played
Training hall | Character level 90 | 9 talent points to spend | 23028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Rogue 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Pyromancer POINTS | Esotericist POINTS | Esotericist tree · 3 points Reset | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Tier 2 | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Yours | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise covers your next two abiliti ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Rogue 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Pyromancer POINTS [17] Esotericist POINTS* [18] Reset [19] + (Studious) [20] − (Obscure Lore) [21] + (Insight) [22] + (Long Recall)
```

```text
Call 51 of 75, run 18 of 40, about 1.6 hours played
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. Tap When under any of them to add conditions. Health under 50% is a common one, or no enemies in sight for a heal you'd rather save for between fights. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | With a Rogue, it finishes off an enemy next to you before it heals, because the kill dazes the others. | With an Esotericist, it goes for attacks you haven't used lately before the ones you have. Heals keep their place. | On your bar | Bandage Adventurer | ↑ | ↓ | On | Mark for Death Rogue | ↑ | ↓ | On | Fireball Pyromancer | ↑ | ↓ | On | Recollection Esotericist | ↑ | ↓ | On | Backstab Rogue | ↑ | ↓ | On | Not on your bar | Throw Rock Adventurer | Off | Catch Breath Adventurer | Off | Power Strike Adventurer | Off | Shadowstep Rogue | Off | Killing Spree Rogue | Off | Firebolt Pyromancer | Off | Wildfire Pyromancer | Off | Flashfire Pyromancer | Off | Reprise Esotericist | Off | Litany Esotericist | Off | Forgotten Rite Esotericist | Off
BUTTONS: [1] Back [2] Done O [3] ↓ (Bandage) [4] On (Bandage)* [5] ↑ (Mark for Death) [6] ↓ (Mark for Death) [7] On (Mark for Death)* [8] ↑ (Fireball) [9] ↓ (Fireball) [10] On (Fireball)* [11] ↑ (Recollection) [12] ↓ (Recollection) [13] On (Recollection)* [14] ↑ (Backstab) [15] On (Backstab)* [16] Off (Throw Rock) [17] Off (Catch Breath) [18] Off (Power Strike) [19] Off (Shadowstep) [20] Off (Killing Spree) [21] Off (Firebolt) [22] Off (Wildfire) [23] Off (Flashfire) [24] Off (Reprise) [25] Off (Litany) [26] Off (Forgotten Rite)
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "key Escape; key Escape; go Training hall; press Talents and builds; press Esotericist POINTS; press + (Insight); press + (Insight); press + (Insight); press + (Long Recall); press + (Long Recall); press + (Long Recall); press Pyromancer POINTS; look"
```

```text
Call 52 of 75, run 18 of 40, about 1.6 hours played
Training hall | Character level 90 | 3 talent points to spend | 23028 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 90 | Slot 1 | Rogue 85 | ✕ | Slot 2 | Pyromancer 85 | ✕ | Slot 3 | Esotericist 85 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Talents · 3 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Pyromancer POINTS | Esotericist POINTS | Pyromancer tree · 9 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 3 / 3 | Your hits do 5% more damage to Burning enemies per rank. (15% more total) | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 3 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. (3 a turn total) |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 90 [3] Slot 1 Rogue 85 [4] ✕ [5] Slot 2 Pyromancer 85 [6] ✕ [7] Slot 3 Esotericist 85 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Pyromancer POINTS* [17] Esotericist POINTS [18] Reset [19] + (Kindling) [20] + (Slow Burn) [21] + (Searing) [22] − (Heat Shield) [23] + (Spreading Flame) [24] + (Combustion)
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "key Escape; enter delve 61; idle"
```

```text
Call 53 of 75, run 21 of 40, about 2.0 hours played
You read an Escape Scroll, so the run is over: 597 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 97 of the Delve (An Antlered Stag got you), so the run is over: 570 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 97 of the Delve (A Crossbowman got you), so the run is over: 486 kills in all.
THE WHOLE STRETCH: 3 runs of The Delve. Got as deep as floor 99. 1,554 gold, 101,493 XP (level 90 to 91) and 50 items. Stopped: Glassblower (out of Herbs).
You fell | Back to town | A Crossbowman got you | From floor 61 down to floor 97 | Your deepest is floor 99. | Kept 31,494 experience and 51 of 102 gold | Kept your best find: Ram's Brow | Lost everything else you found since the last landing | Already up in the bucket: 433 gold and 14 items | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Gloves | Boots of Fortune | Borrowed Buckler | The Captain's Tricorn | Amulet of the Scholar | Gallows Oak | Greataxe of Embers | Maul of the Fox | Staff of Vigor | Staff of the Mind | Ashen Marshal's Plate | Nameless Greataxe | Leather Cap of Fortune | Restless Maul | What did the work | Damage Fireball 50%, Recollection 31%, Burning 10%, Backstab 9% | Healing Bandage 88%, Potions 9%, Stairs 3% | Mana Not repeating yourself 56%, Kills 26%, Critical hits 16%, Fire Eater 2%, Stairs 1% | Hits taken by you 100%
BUTTONS: [1] Back to town
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "say Rogue, Pyromancer, Esotericist with only a Bandage to heal: 99, 97, 97. The glass one tied the tank and earned more XP. Did not see that coming.; press Back to town; enter Frostfang; idle"
```

```text
Call 54 of 75, run 31 of 40, about 3.0 hours played
Noted.
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Dungeon cleared! The run is over: 1656 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 1679 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 1586 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 1532 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 1603 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 1601 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 1580 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 1558 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 1680 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 1569 kills in all.
THE WHOLE STRETCH: 10 runs of Frostfang Pass. 10 cleared. 10,632 gold, 193,011 XP and 329 items. Gained 279 Rime. Stopped: Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 36 · 1569 kills · 18968 XP earned (kept) | Banked 352 gold, 29 Rime and brought home 37 items (see your cottage). | Lowest Health: 56 of 184 · 6 Health Potions used | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 37 worth least for 1,320 gold. | Brought home the Old Locket done. Hand it in at the job board. | Short Sword of Embers | Maul of the Mind | Bloodmoss Jerkin | Gilded Ring | Short Sword of Precision | Bow of Precision | Jerkin | Chain Shirt | Sharp Maul | Gravedigger's Gloves | Sharp Bow | Sharp Greataxe | Bow of Vigor | Bow of the Fox | Tome | Mace of the Fox | Tome of Vigor | Bow of the Fox | Sharp Greataxe | Tome | Maul of Precision | Border Mace | Winter Gloves | Amulet of Fortune | Maul of Precision | Bow of Embers | Mace of Precision | Ring of Embers | Staff | Gloves | Greataxe of Precision | Leather Cap | Amulet of the Scholar | Lucky Bow | Short Sword of the Fox | Short Sword of Precision | Lucky Greataxe | What did the work | Damage Fireball 68%, Recollection 23%, Backstab 6%, Burning 3% | Healing Bandage 69%, Potions 24%, Stairs 6% | M ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "press Back to town; say Same build, ten Frostfang runs in about an hour: 10 clears, 10.6k gold, 193k XP, 329 items, 279 Rime. The well pays XP about as fast, maybe faster, but a third of the gold or less and no supplies. So I go down for the depth number, not the loot.; go The old well; press How deep; look; key Escape"
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/delve-80/play "say Wanted and didnt get: something only the well gives. Level 100 boots with the same little numbers as my 88s are not a prize. A unique that only drops below 90, or a title for my deepest floor, would bring me back.; journal The old well let my shelved classes show off. A Rogue, Pyromancer and Esotericist with only a bandage went as deep as my Warrior wall, floor 99, which I would never have guessed. Check Choose abilities before blaming a build, because two of my best buttons were switched off there. The depth list is what makes me want one more trip, not the loot."
```

```text
Call 55 of 75, run 31 of 40, about 3.0 hours played
Noted.
Millbrook | Biscuit | 35214 gold | Character level 91 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: Next: hand in your 20 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to The Deepvault. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 29 Peat, 55 Bricks, 344 Stormglass, 7 Lenses, 567 Rime
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 56 of 75, run 31 of 40, about 3.0 hours played
Noted.
Written in your journal.
Millbrook | Biscuit | 35214 gold | Character level 91 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!)
Bottom of the screen: (same as before)
Supplies: 23 Scrap, 36 Timber, 70 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 134 Planks, 8 Tools, 134 Steel, 74 Fittings, 29 Peat, 55 Bricks, 344 Stormglass, 7 Lenses, 567 Rime
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Builds** (Idle with Repeat, three trips each)

| Build | From | Fell on | Killed by | Again? |
|---|---|---|---|---|
| Apothecary, Rogue, Ranger | 61 | 98, 98, 90 | Fallen Knight, Rotwood Treant, Knight | Yes |
| Apothecary, Necromancer, Druid | 61 | 90, 88, 87 | Knight, Gloomtooth, Slag Golem; mana-starved | With a mana source |
| Esotericist, Mage, Apothecary (Arcane Blast off) | 61 | 83, 80, 85 | Thornclaw, Fallen Knight twice | No |
| Same, Blast on | 61 | 88, 87, escaped at about 90 | Knight, Ice Archer | Maybe |
| Warrior, Paladin, Druid | 61 | 99, 94, 95 | Kobold Slinger, Thorngrin, Knight | Yes |
| Same | 81 | escaped, 96, 87 | Knight, Grimbelly | No |
| Rogue, Pyromancer, Esotericist (only Bandage) | 61 | escaped, 97, 97 (deepest 99) | Antlered Stag, Crossbowman | Yes, favourite |

**Fun or a number?** Fun, mostly because builds surprised me: the glass one matching the tank was great. The page reads clearly.

**Rewards.** Ten Frostfang runs (about an hour): 10,632 gold, 193k XP, 329 items, 279 Rime. The well's XP kept pace (101k in my best 0.4 hours), but gold was far lower and there were no supplies. Level 92-100 gear carries the same small numbers as my 88s. Uniques like Mire Mother's Locket were the only interesting finds.

**Ladder.** 70 and 80 cost 21,000 gold plus materials. From 81 I got less XP and shorter trips, so it wasn't worth it for this.

**Change**
- Mark bar abilities that Auto has switched off. Arcane Blast and Iron Strike were off (possibly old settings on this save).
- "Never used" should say why. Panacea never fired in several builds, even first in the list at 11 Health. Iron Strike stayed unused after I turned it on.
- Add a prize for depth: a well-only unique or a title.

**Tomorrow** I'd go back to beat floor 99, not for loot.

I used 31 of 40 trips (10 on Frostfang) and 56 calls, and wrote the journal entry.

```text
{"success":true,"message":"Report delivered to your caller."}
```
