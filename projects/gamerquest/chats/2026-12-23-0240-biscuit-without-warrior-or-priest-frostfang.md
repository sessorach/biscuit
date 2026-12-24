# Biscuit without Warrior or Priest, Frostfang

Started 2026-12-23 02:40 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

This is a one-off, and a "what if". You're level 81 and you've cleared Galecrown Spire. It's your town and your gold, but in this one you never played the Warrior, the Priest or the Mage. The classes you've trained are the Rogue, the Druid, the Pyromancer and the Paladin. Pick any three. Your talent points are all unspent, your bar's empty, you're in ordinary gear and there's a pile more in the stash. Your real game is safe and carries on later.

You've finished this game twice on your Warrior and Priest, and we'd like to know what it's like without them. So:

- Build something from scratch. Read the class pages and the talent trees like you've never seen them, and say what looks fun, what looks weak, and what you can't make sense of.
- Then take it to Frostfang Pass, and if that goes well, the Showground's short version of it. Read what the dungeon list says first. Try it, change things, try again. An older dungeon is fine for warming up.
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
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "notes; look"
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
Millbrook | Biscuit | 14220 gold | Character level 81 | 27 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Museum, Tavern
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then clear Frostfang Pass (level 77+). Save some gold too: the Vault lift after it costs 70,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 46 Fittings, 115 Peat, 27 Bricks, 161 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 3

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "go Training hall; more"
```

```text
Call 2 of 80, run 0 of 60, about 0.0 hours played
That was all of it.
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Rogue 77 | ✕ | Slot 2 | Druid 77 | ✕ | Slot 3 | Pyromancer 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Classes | Adventurer 81POINTS | always | Warrior 1 | Pyromancer 77POINTS | slot 3 | Mage 1 | Priest 1 | Druid 77POINTS | slot 2 | Rogue 77POINTS | slot 1 | Paladin 77 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Rogue out | Rogue 77 | 0 of 34,978 XP | Gets in close, kills things and gets mana for it. Its critical hits pay from any distance, so it can keep a caster going too. It has nothing to heal or protect itself with, so bring a class that does, or kill fast enough that it doesn't matter. | Passive: Cutthroat gives you 4 mana when an enemy dies next to you, and dazes the others next to you for a turn (but not bosses). A dazed enemy isn't paying attention, so Backstab does double on it. Your critical hits give you 3 mana too, from any distance. | Stat growth | +3 weapon damage · next point at level 97 | +0.1% crit per level (+4.3% for you) | +1 mana | Backstab ON YO ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Rogue 77 [4] ✕ [5] Slot 2 Druid 77 [6] ✕ [7] Slot 3 Pyromancer 77 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 27 [12] Adventurer 81POINTS always [13] Warrior 1 [14] Pyromancer 77POINTS slot 3 [15] Mage 1 [16] Priest 1 [17] Druid 77POINTS slot 2 [18] Rogue 77POINTS slot 1* [19] Paladin 77 [20] Take Rogue out
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 18; more; more; press Druid 77; more; more"
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press Pyromancer 77; more; more; press Paladin 77; more; more"
```

```text
Call 3 of 80, run 0 of 60, about 0.0 hours played
...UR BAR 2 mana · no cooldown | Hit an adjacent enemy for 160% weapon damage, or double that if it isn't paying attention to you, which means asleep, stunned, Rooted or busy with one of your summons. | Damage 21–35 (160% of your weapon's 13–22) | Shadowstep ON YOUR BAR 3 mana · 8 turn cooldown | Step behind an enemy up to 5 tiles away. It loses track of you until your next hit, so a Backstab does double damage. | Mark for Death ON YOUR BAR 3 mana · 10 turn cooldown | Mark an enemy up to 7 tiles away for 8 turns. It takes 25% more damage from you, and if it dies while marked, Cutthroat counts it wherever it is. | Killing Spree ON YOUR BAR 6 mana · 20 turn cooldown | For 8 turns, you hit 20% harder, Cutthroat counts every kill wherever it happens, and each kill brings Shadowstep back. | STILL TO COME | Execute from a quest
That was all of it.
That was all of it.
That was all of it.
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Rogue 77 | ✕ | Slot 2 | Druid 77 | ✕ | Slot 3 | Pyromancer 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Classes | Adventurer 81POINTS | always | Warrior 1 | Pyromancer 77POINTS | slot 3 | Mage 1 | Priest 1 | Druid 77POINTS | slot 2 | Rogue 77POINTS | slot 1 | Paladin 77 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Druid out | Druid 77 | 0 of 34,978 XP | It's a toolbox: roots to hold enemies in place, a wolf to pull them off you, thorns for standing in melee, and brush to hide in. You bring it for one or two of those, not all of them. | Passive: Rooted enemies take 15% more damage from you. | Stat growth | +5 Health · next point at level 80 | +2 mana | +1 spell power | Entangle ON YOUR BAR 3 mana · no cooldown | Root an enemy up to 5 tiles away for 3 turns. It can't move, but it can still hit anything next to it, and an archer can still shoot. | Call Wolf 6 mana · 20 turn cooldown | A wolf comes to fight beside you for 12 turns, or until it dies. Enemies within 2 tiles o ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Rogue 77 [4] ✕ [5] Slot 2 Druid 77 [6] ✕ [7] Slot 3 Pyromancer 77 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 27 [12] Adventurer 81POINTS always [13] Warrior 1 [14] Pyromancer 77POINTS slot 3 [15] Mage 1 [16] Priest 1 [17] Druid 77POINTS slot 2* [18] Rogue 77POINTS slot 1 [19] Paladin 77 [20] Take Druid out
```

```text
Call 4 of 80, run 0 of 60, about 0.0 hours played
...f it, and anything it bites, go after it instead of you. It's as strong as the monsters on the floor you're on, or your Druid level if that's higher. | Wolf: 130 Health, bites for 13–24 | Thornskin 5 mana · 12 turn cooldown | For 6 turns, anything that hits you up close takes 3 damage, plus your spell power. | Thorns 10 (3 base, +7 spell power) | Overgrowth 6 mana · 15 turn cooldown | Brush grows over the open ground around you, 5x5, for 10 turns. Nobody can see through it, archers included, but anyone can walk through. | STILL TO COME | Grove Guardian from a quest
That was all of it.
That was all of it.
That was all of it.
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Rogue 77 | ✕ | Slot 2 | Druid 77 | ✕ | Slot 3 | Pyromancer 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Classes | Adventurer 81POINTS | always | Warrior 1 | Pyromancer 77POINTS | slot 3 | Mage 1 | Priest 1 | Druid 77POINTS | slot 2 | Rogue 77POINTS | slot 1 | Paladin 77 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Your slots are full. Swap it in for | Rogue | Druid | Pyromancer | Paladin 77 | 0 of 34,978 XP | Stands in the fight and doesn't fall over. Its hits heal, and heals that would go to waste turn into Guard instead. It works with anything, and best next to another healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +4 Health · next point at level 82 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | Spell power · first point at level 91 | Holy Strike 3 mana · no cooldown | Hit an adjacent enemy for 120% weapon damage, and heal half the damage you do. | Lay on Hands 6 mana · 15 turn c ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Rogue 77 [4] ✕ [5] Slot 2 Druid 77 [6] ✕ [7] Slot 3 Pyromancer 77 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 27 [12] Adventurer 81POINTS always [13] Warrior 1 [14] Pyromancer 77POINTS slot 3 [15] Mage 1 [16] Priest 1 [17] Druid 77POINTS slot 2 [18] Rogue 77POINTS slot 1 [19] Paladin 77* [20] Rogue [21] Druid [22] Pyromancer
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more; press Pyromancer 77"
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more; press Talents and builds 27"
```

```text
Call 5 of 80, run 0 of 60, about 0.0 hours played
...ooldown | Heal 0 Health (40% of your max Health), plus your spell power. | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Holy Wrath Spell 7 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. | Damage 6–10, plus your spell power | STILL TO COME | Divine Shield from a quest
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Rogue 77 | ✕ | Slot 2 | Druid 77 | ✕ | Slot 3 | Pyromancer 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Classes | Adventurer 81POINTS | always | Warrior 1 | Pyromancer 77POINTS | slot 3 | Mage 1 | Priest 1 | Druid 77POINTS | slot 2 | Rogue 77POINTS | slot 1 | Paladin 77 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Pyromancer out | Pyromancer 77 | 0 of 34,978 XP | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +2 spell power | +0% crit per level (+2.1% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 10–12 (3–5 base, +7 spell power) · Burning 4 a turn for 3 turns (2 base, +a third of your spell power) | Fireball Spell 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles away. Everything in the 3x3 blast gets hit and starts Burning. | Damage 11–14 (4–7 b ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Rogue 77 [4] ✕ [5] Slot 2 Druid 77 [6] ✕ [7] Slot 3 Pyromancer 77 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 27 [12] Adventurer 81POINTS always [13] Warrior 1 [14] Pyromancer 77POINTS slot 3* [15] Mage 1 [16] Priest 1 [17] Druid 77POINTS slot 2 [18] Rogue 77POINTS slot 1 [19] Paladin 77 [20] Take Pyromancer out
```

```text
Call 6 of 80, run 0 of 60, about 0.0 hours played
...ase, +7 spell power) · Burning 4 a turn for 3 turns (2 base, +a third of your spell power) | Wildfire 6 mana · 6 turn cooldown | Every Burning enemy you can see takes all its remaining Burn damage at once, and then the fire jumps to whatever's standing next to it, Burning for 2 a turn. | Flashfire Spell 8 mana · 8 turn cooldown | Fire bursts out of you. Every enemy you can see within 2 tiles takes a hit and starts Burning for 3 a turn over 3 turns. | Damage 12–15 (5–8 base, +7 spell power) · Burning 5 a turn for 3 turns (3 base, +a third of your spell power) | STILL TO COME | Firestorm Spell from a quest
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Rogue 77 | ✕ | Slot 2 | Druid 77 | ✕ | Slot 3 | Pyromancer 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Druid POINTS | Pyromancer POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Milestone |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Rogue 77 [4] ✕ [5] Slot 2 Druid 77 [6] ✕ [7] Slot 3 Pyromancer 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Adventurer POINTS [13] Rogue POINTS [14] Druid POINTS [15] Pyromancer POINTS* [16] + (Kindling) [17] + (Hot Hands)
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more; press Rogue POINTS"
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more; press Druid POINTS"
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more; press Adventurer POINTS"
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more; press Classes; press ✕; press Paladin 77; press Paladin 77; press Talents and builds 27"
```

```text
Call 7 of 80, run 0 of 60, about 0.0 hours played
...Gain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Pyromancer level 100, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Rogue 77 | ✕ | Slot 2 | Druid 77 | ✕ | Slot 3 | Pyromancer 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Druid POINTS | Pyromancer POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while Bleeding  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Rogue 77 [4] ✕ [5] Slot 2 Druid 77 [6] ✕ [7] Slot 3 Pyromancer 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Adventurer POINTS [13] Rogue POINTS* [14] Druid POINTS [15] Pyromancer POINTS [16] + (Sharp Edges) [17] + (Ruthless)
```

```text
Call 8 of 80, run 0 of 60, about 0.0 hours played
...counts for Cutthroat wherever it is. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Exposed | 0 / 3 | Marked enemies take 10% more damage from you per rank. | + | − | Keen Blades | 0 / 3 | +1 weapon damage per rank. | + | − | Ambush | Milestone | Shadowstep dazes the enemy you step behind for 1 turn. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Deep Cuts | 0 / 3 | Backstab hits 10% harder per rank. | + | − | Swift Death | 0 / 3 | Killing Spree lasts 2 turns longer per rank. | + | − | Open Season | Milestone | Mark for Death costs no mana and comes back 4 turns sooner. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Nimble | 0 / 3 | +2% dodge chance per rank. | + | − | Exploit | 0 / 3 | Every hit on an enemy that isn't paying attention to you does 20% more per rank. | + | − | Ghost Step | Milestone | Shadowstep doesn't take a turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Rogue level 100, and the Rogue's capstone trial | Assassin | Milestone | Capstone. Cutthroat gives double mana, and your first hit after a Shadowstep is always a critical hit. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Rogue 77 | ✕ | Slot 2 | Druid 77 | ✕ | Slot 3 | Pyromancer 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Druid POINTS | Pyromancer POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | T ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Rogue 77 [4] ✕ [5] Slot 2 Druid 77 [6] ✕ [7] Slot 3 Pyromancer 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Adventurer POINTS [13] Rogue POINTS [14] Druid POINTS* [15] Pyromancer POINTS [16] + (Barkhide) [17] + (Wild Heart)
```

```text
Call 9 of 80, run 0 of 60, about 0.0 hours played
...hicket | 0 / 3 | Overgrowth lasts 3 turns longer per rank. | + | − | Rootwise | 0 / 3 | Rooted enemies take 5% more damage from you per rank. | + | − | Strangling Roots | Milestone | Rooted enemies lose 2 Health a turn, and you heal that much. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Calloused | 0 / 3 | +1 armor per rank. | + | − | Quick Call | 0 / 3 | Call Wolf comes back 3 turns sooner per rank. | + | − | Alpha | Milestone | Call Wolf brings two wolves. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Creeping Roots | 0 / 3 | Entangle's roots hold 1 turn longer per rank. | + | − | Verdant | 0 / 3 | +5 max Health and +3 max mana per rank. | + | − | Hidden Paths | Milestone | While you stand in Overgrowth, enemies that can't see you lose track of you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Druid level 100, and the Druid's capstone trial | Heart of the Grove | Milestone | Capstone. Your summons add your spell power to every hit, and Call Wolf comes back 8 turns sooner. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Rogue 77 | ✕ | Slot 2 | Druid 77 | ✕ | Slot 3 | Pyromancer 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Druid POINTS | Pyromancer POINTS | Adventurer tree · 0 points | Tier 1 | Prospector | 0 / 3 | +10% gold picked up per rank. | + | − | Quick Study | 0 / 3 | +4% XP per rank. | + | − | Tier 2 | Spend 3 more points above | Hardy | 0 / 3 | +3 max Health per rank. | + | − | Keen Eye | 0 / 3 | Magic or better gear is 20% more likely per rank. | + | − | Scout | Milestone | The stairs show on your map as soon as you arrive on a floor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Pockets | 0 / 3 | Start each run with 1 extra Health Potion per rank, on top of what you can carry. They're used first and don't come home. | + | − | Lucky | 0 / 3 | +1% crit and +1% dodge per rank. | + | − | Sling | Milestone | Throw Rock  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Rogue 77 [4] ✕ [5] Slot 2 Druid 77 [6] ✕ [7] Slot 3 Pyromancer 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Adventurer POINTS* [13] Rogue POINTS [14] Druid POINTS [15] Pyromancer POINTS [16] + (Prospector) [17] + (Quick Study)
```

```text
Call 10 of 80, run 0 of 60, about 0.0 hours played
...reaches 2 tiles farther and dazes its target for 1 turn. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Field Medic | 0 / 3 | Health and Mana Potions restore 10% more per rank. | + | − | Forager | 0 / 3 | 10% chance per rank of an extra potion on each floor. | + | − | Magpie | Milestone | You pick up gold and potions within 2 tiles of you without walking to them. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Treasure Hunter | 0 / 3 | Gear you find is 2 item levels higher per rank. | + | − | Second Breath | 0 / 3 | Catch Breath gives 1 more mana per rank. | + | − | Escape Artist | Milestone | You can read an Escape Scroll with enemies in sight. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Trailwise | 0 / 3 | The stairs restore 5% more Health and mana per rank. | + | − | Old Hand | 0 / 3 | Per rank, Bandage heals 2 more and Power Strike hits 10% harder. | + | − | Treasure Sense | Milestone | Monsters carrying gear glint, and show on your map where they start each floor. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and character level 100 | Fortune's Favor | Milestone | Capstone. Bosses drop an extra item, always rare or better. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 4 | Talents and builds 27 | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Druid tree · 0 points | Tier 1 | Barkhide | 0 / 3 | +4 max Health per rank. | + | − | Wild Heart | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Thick Fur | 0 / 3 | Your wolf has 50% more Health per rank. | + | − | Wild Stride | 0 / 3 | +2% dodge chance per rank. | + | − | Deep Roots | Milestone | Entangle lasts a turn longer. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Fangs | 0 / 3 | Your wolf bites 20% harder per rank. | + | − | Briars | 0 / 3 | Thornskin does 2 more damage per rank. | + | − | Pack Bond | Milestone | Your wolf stays until it dies, even down the stairs. | Free once tier 3 opens. | Tier 4 | Spend 9 m ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Classes [8] Ability bar 4 [9] Talents and builds 27* [10] Adventurer POINTS [11] Druid POINTS* [12] Pyromancer POINTS [13] + (Barkhide) [14] + (Wild Heart)
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press Classes; press Paladin 77"
```

```text
Call 11 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 4 | Talents and builds 27 | Classes | Adventurer 81POINTS4 FOR YOUR BAR | always | Warrior 1 | Pyromancer 77POINTS4 FOR YOUR BAR | slot 2 | Mage 1 | Priest 1 | Druid 77POINTS3 FOR YOUR BAR | slot 1 | Rogue 77 | Paladin 77 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Paladin in slot 3 | Paladin 77 | 0 of 34,978 XP | Stands in the fight and doesn't fall over. Its hits heal, and heals that would go to waste turn into Guard instead. It works with anything, and best next to another healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +4 Health · next point at level 82 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | Spell power · first point at level 91 | Holy Strike 3 mana · no cooldown | Hit an adjacent enemy for 120% weapon damage, and heal half the damage you do. | Lay on Hands ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Classes* [8] Ability bar 4 [9] Talents and builds 27 [10] Adventurer 81POINTS4 FOR YOUR BAR always [11] Warrior 1 [12] Pyromancer 77POINTS4 FOR YOUR BAR slot 2 [13] Mage 1 [14] Priest 1 [15] Druid 77POINTS3 FOR YOUR BAR slot 1 [16] Rogue 77 [17] Paladin 77* [18] Put Paladin in slot 3
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press Put Paladin in slot 3; press Ability bar 4"
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more; key Escape; go Dungeons"
```

```text
Call 12 of 80, run 0 of 60, about 0.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Classes | Adventurer 81POINTS | always | Warrior 1 | Pyromancer 77POINTS | slot 2 | Mage 1 | Priest 1 | Druid 77POINTS | slot 1 | Rogue 77 | Paladin 77POINTS | slot 3 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Paladin out | Paladin 77 | 0 of 34,978 XP | Stands in the fight and doesn't fall over. Its hits heal, and heals that would go to waste turn into Guard instead. It works with anything, and best next to another healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +4 Health · next point at level 82 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | Spell power · first point at level 91 | Holy Strike ON YOUR BAR 3 mana · no cooldown | Hit an adjacent enemy for 120% weapon damage, and heal half the damage you do. | Damage 12–23 (120% of your weapon's 10–19) | Lay on Hands ON YOUR ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 27 [12] Adventurer 81POINTS always [13] Warrior 1 [14] Pyromancer 77POINTS slot 2 [15] Mage 1 [16] Priest 1 [17] Druid 77POINTS slot 1 [18] Rogue 77 [19] Paladin 77POINTS slot 3* [20] Take Paladin out
```

```text
Call 13 of 80, run 0 of 60, about 0.0 hours played
... BAR 6 mana · 15 turn cooldown | Heal 35 Health (40% of your max Health), plus your spell power. | Heals 43 (35 base, +8 spell power) | Shield Slam ON YOUR BAR 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Damage 10–19 (100% of your weapon's 10–19) | Holy Wrath Spell ON YOUR BAR 7 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. | Damage 14–18 (6–10 base, +8 spell power) | STILL TO COME | Divine Shield from a quest
Dungeons | 14220 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 13) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 61× · drops Timber | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 26× · drops Ore (you have 62) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 5× · drops Heartwood (you have 13) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay under 10% XP · 15 floors · cleared 4× · drops Contr ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown Spire) [11] Set out (Frostfang Pass, Next)
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more; key Escape; go Showground"
```

```text
Call 14 of 80, run 0 of 60, about 0.0 hours played
...aband (you have 71) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep1 JOB HERE | Set out | Levels 42-54, well under you, kills pay under 10% XP · 21 floors · cleared 12× · drops Cinderstone (you have 18) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | The Ashen Bastion | Set out | Levels 52-62, well under you, kills pay under 10% XP · 21 floors · cleared 29× · drops Steel (you have 136) | A border fortress that fell in one night. Its knights still hold the walls against anyone who comes, you included. | The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through. | Sallow Fen | Set out | Levels 59-72, well under you, kills pay 44% XP · 28 floors · cleared 26× · drops Peat (you have 115) | A drowned village in a marsh. The dead don't stay down here, and somebody's been raising them on purpose. | When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it. | Galecrown Spire | Set out | Levels 70-80, your level · 28 floors · cleared 10× · drops Stormglass (you have 161) | A tower on a sea cliff, home to an order that studies everything exactly once. Lightning hits it so often it's started to like it. | Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them. | Frostfang PassNEXT | Set out | Levels 77-87, your level · 36 floors · not cleared yet · drops Rime | The high pass over the hills, snow
The Showground | 14220 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | Goblin Chief | New | 34 | Bandit Captain | New | 36 | Hollow Abbot | New | 38 | Heartrot | New | 44 | Fence | New | 54 | Forgemaster | New | 62 | Ashen Marshal | New | 72 | Mire Mother | New | 80 | Storm Warden | New | Clear Frostfang Pass | Clear The Deepvault | Clear The Hollow Gate | The Warden in the Storm | Step into the ring | "If you're wearing a metal hat, now's the time to swap with somebody you don't like." | From Galecrown Spire · level 80, about your level | Nothing gets through that storm but its own lightning. | Pays 44 Stormglass and 480 gold. That's double, for the first win. A quarter more if nothing marked on the floor catches you. | You fight every act by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts* [3] Short versions [4] 32 Goblin Chief New [5] 34 Bandit Captain New [6] 36 Hollow Abbot New [7] 38 Heartrot New [8] 44 Fence New [9] 54 Forgemaster New [10] 62 Ashen Marshal New [11] 72 Mire Mother New [12] 80 Storm Warden New* (greyed: Clear Frostfang Pass) (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [13] Step into the ring
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Escape; go Dungeons; more; more"
```

```text
Call 15 of 80, run 0 of 60, about 0.0 hours played
That was all of it.
That was all of it.
Dungeons | 14220 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 5× · drops Scrap (you have 13) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 61× · drops Timber | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 26× · drops Ore (you have 62) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 5× · drops Heartwood (you have 13) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay under 10% XP · 15 floors · cleared 4× · drops Contr ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown Spire) [11] Set out (Frostfang Pass, Next)
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more"
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more"
```

```text
Call 16 of 80, run 0 of 60, about 0.0 hours played
...aband (you have 71) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep1 JOB HERE | Set out | Levels 42-54, well under you, kills pay under 10% XP · 21 floors · cleared 12× · drops Cinderstone (you have 18) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | The Ashen Bastion | Set out | Levels 52-62, well under you, kills pay under 10% XP · 21 floors · cleared 29× · drops Steel (you have 136) | A border fortress that fell in one night. Its knights still hold the walls against anyone who comes, you included. | The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through. | Sallow Fen | Set out | Levels 59-72, well under you, kills pay 44% XP · 28 floors · cleared 26× · drops Peat (you have 115) | A drowned village in a marsh. The dead don't stay down here, and somebody's been raising them on purpose. | When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it. | Galecrown Spire | Set out | Levels 70-80, your level · 28 floors · cleared 10× · drops Stormglass (you have 161) | A tower on a sea cliff, home to an order that studies everything exactly once. Lightning hits it so often it's started to like it. | Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them. | Frostfang PassNEXT | Set out | Levels 77-87, your level · 36 floors · not cleared yet · drops Rime | The high pass over the hills, snow
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown Spire) [11] Set out (Frostfang Pass, Next)
```

```text
Call 17 of 80, run 0 of 60, about 0.0 hours played
...aband (you have 71) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep1 JOB HERE | Set out | Levels 42-54, well under you, kills pay under 10% XP · 21 floors · cleared 12× · drops Cinderstone (you have 18) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | The Ashen Bastion | Set out | Levels 52-62, well under you, kills pay under 10% XP · 21 floors · cleared 29× · drops Steel (you have 136) | A border fortress that fell in one night. Its knights still hold the walls against anyone who comes, you included. | The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through. | Sallow Fen | Set out | Levels 59-72, well under you, kills pay 44% XP · 28 floors · cleared 26× · drops Peat (you have 115) | A drowned village in a marsh. The dead don't stay down here, and somebody's been raising them on purpose. | When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it. | Galecrown Spire | Set out | Levels 70-80, your level · 28 floors · cleared 10× · drops Stormglass (you have 161) | A tower on a sea cliff, home to an order that studies everything exactly once. Lightning hits it so often it's started to like it. | Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them. | Frostfang PassNEXT | Set out | Levels 77-87, your level · 36 floors · not cleared yet · drops Rime | The high pass over the hills, snow
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep, 1 job here) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown Spire) [11] Set out (Frostfang Pass, Next)
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Escape; go Training hall; press Talents and builds; press Paladin POINTS"
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "more; press Ability bar"
```

```text
Call 18 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 2 more per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | Milestone | While you ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Adventurer POINTS [13] Druid POINTS [14] Pyromancer POINTS [15] Paladin POINTS* [16] + (Fortitude) [17] + (Righteous)
```

```text
Call 19 of 80, run 0 of 60, about 0.0 hours played
... have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike costs no mana. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Heavy Shield | 0 / 3 | Shield Slam hits 15% harder per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Paladin level 100, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Ability bar · 5 / 5 | 1 | Holy Strike | 3 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Shield Slam | 4 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Druid | 5 Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Paladin | 1 Holy Strike 3 mp | 2 Lay on Hands 6 mp | 3 Shield Slam 4 mp | 4 Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 27 [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] + Catch Breath 0 mp [20] + Power Strike 3 mp [21] 5 Entangle 3 mp [22] + Call Wolf 6 mp [23] + Thornskin 5 mp [24] + Overgrowth 6 mp [25] + Firebolt 3 mp [26] + Fireball 8 mp [27] + Wildfire 6 mp [28] + Flashfire 8 mp [29] 1 Holy Strike 3 mp [30] 2 Lay on Hands 6 mp [31] 3 Shield Slam 4 mp [32] 4 Holy Wrath 7 mp
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "say Building from scratch: Paladin to stay alive, Pyromancer to kill, Druid for the wolf. Bar is only 5 slots, which hurts with four classes of toys to read.; press Talents and builds; press 16; press 16; press 16"
```

```text
Call 20 of 80, run 0 of 60, about 0.0 hours played
Noted.
Button 16 was "✕" when you last looked, and it's "+ (Fortitude)" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 81 | 27 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 27 | Talents · 27 of 27 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 2 more per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | Milestone | While you ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Adventurer POINTS [13] Druid POINTS [14] Pyromancer POINTS [15] Paladin POINTS* [16] + (Fortitude) [17] + (Righteous)
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 16; press 16; press 16"
```

```text
Call 21 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 24 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 24 | Talents · 24 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Paladin tree · 3 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Devotion | 0 / 3 | Lay on Hands heals 2 more per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | Milestone | Wh ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Reset all [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS [16] Paladin POINTS* [17] Reset [18] − (Fortitude) [19] + (Righteous) [20] + (Deep Well) [21] + (Mercy)
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 21; press 21; press 21"
```

```text
Call 22 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 21 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 21 | Talents · 21 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Paladin tree · 6 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 3 / 3 | Lay on Hands comes back 2 turns sooner per rank. (6 turns sooner total) | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 2 more per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution | Yours | While you h ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 21* [12] Reset all [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS [16] Paladin POINTS* [17] Reset [18] + (Righteous) [19] + (Deep Well) [20] − (Mercy) [21] + (Devotion) [22] + (Benevolence)
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 22; press 22; press 22"
```

```text
Call 23 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 18 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 18 | Talents · 18 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Paladin tree · 9 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 3 / 3 | Lay on Hands comes back 2 turns sooner per rank. (6 turns sooner total) | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 2 more per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (+15% healing total) | + | − | Retribution  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Reset all [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS [16] Paladin POINTS* [17] Reset [18] + (Righteous) [19] + (Deep Well) [20] + (Devotion) [21] − (Benevolence) [22] + (Heavy Shield) [23] + (Gleaming Shield)
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 23; press 23; press 23"
```

```text
Call 24 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 15 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 15 | Talents · 15 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Paladin tree · 12 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 3 / 3 | Lay on Hands comes back 2 turns sooner per rank. (6 turns sooner total) | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 2 more per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (+15% healing total) | + | − | Retribution ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Reset all [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS [16] Paladin POINTS* [17] Reset [18] + (Righteous) [19] + (Deep Well) [20] + (Devotion) [21] + (Heavy Shield) [22] − (Gleaming Shield) [23] + (Wrathful) [24] + (Sacred)
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 24; press 24; press 24; press Pyromancer POINTS"
```

```text
Call 25 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 12 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 12 | Talents · 12 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Reset all [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS* [16] Paladin POINTS [17] + (Kindling) [18] + (Hot Hands)
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 18; press 18; press 18"
```

```text
Call 26 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 9 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 9 | Talents · 9 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Pyromancer tree · 3 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Milestone  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Reset all [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS* [16] Paladin POINTS [17] Reset [18] + (Kindling) [19] − (Hot Hands) [20] + (Pyre) [21] + (Slow Burn)
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 20; press 20; press 20"
```

```text
Call 27 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 6 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 6 | Talents · 6 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Pyromancer tree · 6 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 3 / 3 | Your hits do 5% more damage to Burning enemies per rank. (15% more total) | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Yours | Gain 2 mana w ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Reset all [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS* [16] Paladin POINTS [17] Reset [18] + (Kindling) [19] − (Pyre) [20] + (Slow Burn) [21] + (Searing) [22] + (Heat Shield)
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 22; press 22; press 22"
```

```text
Call 28 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 3 talent points to spend | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds 3 | Talents · 3 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Druid POINTS | Pyromancer POINTS | Paladin POINTS | Pyromancer tree · 9 points Reset | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 3 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. (3 a turn total) | + | − | Tier 2 | Pyre | 3 / 3 | Your hits do 5% more damage to Burning enemies per rank. (15% more total) | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 3 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. (3 a turn total) | + | − | Fuel | Your ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 3* [12] Reset all [13] Adventurer POINTS [14] Druid POINTS [15] Pyromancer POINTS* [16] Paladin POINTS [17] Reset [18] + (Kindling) [19] + (Slow Burn) [20] + (Searing) [21] − (Heat Shield) [22] + (Spreading Flame) [23] + (Combustion)
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 23; press 23; press 23; press Ability bar"
```

```text
Call 29 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Holy Strike | 0 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Shield Slam | 4 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Entangle | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Druid | 5 Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Paladin | 1 Holy Strike 0 mp | 2 Lay on Hands 6 mp | 3 Shield Slam 4 mp | 4 Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Firebrand comes free with it: Every ability that hits an enemy also sets it Burning for 2 a turn, from any class.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] + Catch Breath 0 mp [20] + Power Strike 3 mp [21] 5 Entangle 3 mp [22] + Call Wolf 6 mp [23] + Thornskin 5 mp [24] + Overgrowth 6 mp [25] + Firebolt 3 mp [26] + Fireball 8 mp [27] + Wildfire 6 mp [28] + Flashfire 8 mp [29] 1 Holy Strike 0 mp [30] 2 Lay on Hands 6 mp [31] 3 Shield Slam 4 mp [32] 4 Holy Wrath 7 mp
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 16; look"
```

```text
Call 30 of 80, run 0 of 60, about 0.0 hours played
Training hall | Character level 81 | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Druid 77 | ✕ | Slot 2 | Pyromancer 77 | ✕ | Slot 3 | Paladin 77 | ✕ | Classes | Ability bar 1 | Talents and builds | Ability bar · 4 / 5 | 1 | Holy Strike | 0 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Shield Slam | 4 mp | ✕ | 4 | Holy Wrath | 7 mp | ✕ | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Druid | + Entangle 3 mp | + Call Wolf 6 mp | + Thornskin 5 mp | + Overgrowth 6 mp | Pyromancer | + Firebolt 3 mp | + Fireball 8 mp | + Wildfire 6 mp | + Flashfire 8 mp | Paladin | 1 Holy Strike 0 mp | 2 Lay on Hands 6 mp | 3 Shield Slam 4 mp | 4 Holy Wrath 7 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | That opens a new tier, and Firebrand comes free with it: Every ability that hits an enemy also sets it Burning for 2 a turn, from any class.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Druid 77 [4] ✕ [5] Slot 2 Pyromancer 77 [6] ✕ [7] Slot 3 Paladin 77 [8] ✕ [9] Classes [10] Ability bar 1* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] + Throw Rock 2 mp [17] + Bandage 3 mp [18] + Catch Breath 0 mp [19] + Power Strike 3 mp [20] + Entangle 3 mp [21] + Call Wolf 6 mp [22] + Thornskin 5 mp [23] + Overgrowth 6 mp [24] + Firebolt 3 mp [25] + Fireball 8 mp [26] + Wildfire 6 mp [27] + Flashfire 8 mp [28] 1 Holy Strike 0 mp [29] 2 Lay on Hands 6 mp [30] 3 Shield Slam 4 mp [31] 4 Holy Wrath 7 mp
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press Shield Slam; press Holy Wrath; press Fireball; press Wildfire; press Call Wolf; key Escape; items"
```

```text
Call 31 of 80, run 0 of 60, about 0.0 hours played
ON YOU: [weapon] Bow of the Fox (magic, level 78, weapon): 10–19 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% dodge | [helmet] Leather Cap of the Mind (magic, level 78, helmet): +10 Health, +6 mana | [chest] Border Chain Shirt (rare, level 78, chest): +6 armor, +4% dodge, +6 mana | [gloves] Gloves of the Mind (magic, level 78, gloves): +2% crit chance, +6 mana | [boots] Boots of Precision (magic, level 78, boots): +2% dodge, +4% crit chance | [ring] Ring of Embers (magic, level 78, ring): +4 spell power | [amulet] Amulet of Vigor (magic, level 78, amulet): +19 Health | [ring2] Ring of the Fox (magic, level 78, ring): +4% dodge
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Crooked Maul (rare, level 80, weapon): 23–29 damage, two-handed, +20 Health, +4 spell power, +3 weapon damage {if equipped: +14.5 damage, +20 Health, +4 spell power} | ▲ Borrowed Leather Cap (rare, level 80, helmet): +10 Health, +6 mana, +5 armor, +26% chance of magic or better gear {if equipped: +5 armor, +13 % of a monster hit turned away} | ▲ Patient Jerkin (rare, level 78, chest): +35 Health, +5 armor, +4% crit chance {if equipped: +35 Health, -1 armor, -6 mana, -3 % of a monster hit turned away} | ▲ Widow's Ring (rare, level 78, ring): +19 Health, +9% XP earned {if equipped: +19 Health, -4 spell power} | ▲ Gallows Boots (rare, level 77, boots): +6% dodge, +19 Health, +5 armor {if equipped: +19 Health, +5 armor, +13 % of a monster hit turned away} | ▲ Borrowed Gloves (rare, level 76, gloves): +6% crit chance, +4 spell power, +6 mana {if equipped: +4 spell power} | Widow's Boots (rare, level 80, boots): +2% dodge, +5 armor, +26% chance of magic or better gear {if equipped: +5 armor, +13 % of a monster hit turned away} | Tome of the Fox (magic, level 80, offhand): +10% spell damage, +3 spell power, +4% dodge {if equipped: -10.5 damage, +3 spell power} | Ring of Precision (magic, level 80, ring): +4% crit chance {if equipped: -4 spell power} | Harvest Buckler (rare, level 79, offhand): +5 armor, +4% crit chance, +4% dodge, +6 mana {if equipped: -10.5 damage, +5 armor, +6 mana, +13 % of a monster hit turned away} | Ashen Leather Cap (rare, level 79, helmet): +10 Health, +6 mana, +9% XP earned, +4% dodge | Bright Amulet (rare, level 79, amulet): +4 spell power, +9% XP earned, +4% crit chance {if equipped: -19 Health, +4 spell power} | Sturdy Jerkin (magic, level 79, chest): +16 Health, +5 armor {if equipped: +16 Health, -1 armor, -6 mana, -3 % of a monster hit turned away} | Faithful Amulet (rare, level 78, amulet): +4 spell power, +9% XP earned, +26% chance of magic or better gear {if equipped: -19 Health, +4 spell power} | Gloves of the Mind (magic, level 78, gloves): +2% crit chance, +6 mana | Crooked Maul (rare, level 77, weapon): 22–28 damage, two-handed, +4 spell power, +3 weapon damage, +19 Health {if equipped: +13.5 damage, +19 Health, +4 spell power} | Borrowed Maul (rare, level 76, weapon): 22–28 damage, two-handed, +4% dodge, +2 weapon damage, +19 Health {if equipped: +12.5 damage, +19 Health} (and 7 more, lower level)
Millbrook | Biscuit | 14220 gold | Character level 81 | Build B | Menu O | Save slots
Places: Dungeons, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage, Town Hall (!), The Old Ridge, Signpost, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar
Your buildings: Smelter (?), Handcart, Fitter (?), 5 Storehouse, Kiln (?)
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 46 Fittings, 115 Peat, 27 Bricks, 161 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "wear Crooked Maul 80; wear Borrowed Leather Cap; wear Patient Jerkin; wear Gallows Boots; wear Borrowed Gloves; enter Frostfang Pass; look"
```

```text
Call 32 of 80, run 1 of 60, about 0.0 hours played
You equip Crooked Maul (level 80) instead of Bow of the Fox.
You equip Borrowed Leather Cap (level 80) instead of Leather Cap of the Mind.
You equip Patient Jerkin (level 78) instead of Border Chain Shirt.
You equip Gallows Boots (level 77) instead of Boots of Precision.
You equip Borrowed Gloves (level 76) instead of Gloves of the Mind.
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Guard 23 | Health 176 / 176 | Mana 30 / 30 | Frostfang Pass · floor 1 / 36 | Menu O
Enemies in sight: frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf
Log: You enter Frostfang Pass. / There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Wildfire 6 mp [15] 5 Call Wolf 6 mp [16] H 3 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 33 of 80, run 1 of 60, about 0.1 hours played
Floor explored, 38 kills. You stand on the stairs (key Enter uses it). Gear found: Staff.
Floor explored, 50 kills. You stand on the stairs (key Enter uses it).
Floor explored, 55 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of Precision.
Floor explored, 38 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of the Mind, Jerkin, Lucky Bow.
Floor explored, 50 kills. You stand on the stairs (key Enter uses it). Gear found: Midnight Amulet.
Floor explored, 56 kills. You stand on the stairs (key Enter uses it). Gear found: Jerkin.
Guard 44 | Health 176 / 176 | Mana 10 / 30 | Frostfang Pass · floor 7 / 36 | Menu O
No enemies in sight.
Log: You pick up 1 gold. / The Frost Wolf dies. (+7 XP) / You hit the Frost Wolf for 36. / The Frost Wolf dies. (+7 XP) / The Frost Wolf dies. (+7 XP) / You hit the Frost Wolf for 35. / The Frost Wolf dies. (+7 XP) / The Frost Wolf dies. (+7 XP) / You dodge the Frost Wolf's attack. / The Frost Wolf dies. (+7 XP) / You hit the Frost Wolf for 34. / The Frost Wolf dies. (+7 XP) / Stairs down. Press Enter to take them. / Floor 7. You catch your breath.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Wildfire 6 mp [15] 5 Call Wolf 6 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 7 [20] Spc Wait (greyed: Enter Use)
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "say Six floors of wolves, not scratched once through my Guard. Paladin overheal is doing Mend's job. 5x5 Fireball is very good.; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 34 of 80, run 1 of 60, about 0.2 hours played
Noted.
Floor explored, 50 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Precision.
Floor explored, 50 kills. You stand on the stairs (key Enter uses it).
Floor explored, 56 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 50 kills. You stand on the stairs (key Enter uses it).
Floor explored, 44 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Embers.
Floor explored, 50 kills. You stand on the stairs (key Enter uses it). Gear found: Staff of Vigor.
Floor explored, 38 kills. You stand on the stairs (key Enter uses it). Gear found: Buckler.
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Guard 44 | Health 176 / 176 | Mana 8 / 30 | Frostfang Pass · floor 14 / 36 | Menu O
Enemies in sight: frostwolf, frostwolf
Log: You find Buckler (normal). / You pick up 1 gold. / The Frost Wolf dies. (+8 XP) / You hit the Frost Wolf for 32. / The Frost Wolf dies. (+8 XP) / The Frost Wolf dies. (+8 XP) / The Frost Wolf dies. (+8 XP) / Critical! You hit the Frost Wolf for 72. / The Frost Wolf dies. (+8 XP) / You hit the Frost Wolf for 34. / The Frost Wolf dies. (+8 XP) / The Frost Wolf dies. (+8 XP) / Stairs down. Press Enter to take them. / Floor 14. You catch your breath.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Wildfire 6 mp [15] 5 Call Wolf 6 mp [16] H 3 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 11 [20] Spc Wait (greyed: Enter Use)
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 35 of 80, run 1 of 60, about 0.2 hours played
Floor explored, 50 kills. You stand on the stairs (key Enter uses it).
You stop: Health is low (58 of 176), no Health Potions left, enemies in sight. "fight" again carries on. Gear found: Chain Shirt of the Mind.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 58 / 176 | Mana 2 / 30 | Frostfang Pass · floor 15 / 36 | Menu O
Enemies in sight: icearcher, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf
Log: The Ice Archer shoots you for 22. / You drink a Health Potion. It doesn't take a turn. / The Ice Archer shoots you for 14. / You hit the Ice Archer for 35. / The Ice Archer dies. (+30 XP) / You dodge the Ice Archer's arrow. / The Ice Archer dies. (+30 XP) / Your Wolf slips away. / You dodge the Ice Archer's arrow. / The Ice Archer shoots you for 20. / The Ice Archer shoots you for 16. / The Ice Archer shoots you for 16. / The Ice Archer hits you for 22. / The Frost Wolf hits you for 11.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp (dimmed: you can't use it right now) [13] 3 Fireball 8 mp (dimmed: you can't use it right now) [14] 4 Wildfire 6 mp (dimmed: you can't use it right now) [15] 5 Call Wolf 6 mp (dimmed: you can't use it right now) [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 12 [20] Spc Wait (greyed: Enter Use)
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "say Floor 15: ice archers. Out of mana at 2 of 30, and the potions went fast. My new gear cost me mana and I did not notice.; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 36 of 80, run 1 of 60, about 0.3 hours played
Noted.
Floor explored, 23 kills. You stand on the stairs (key Enter uses it).
Floor explored, 39 kills. You stand on the stairs (key Enter uses it).
Floor explored, 51 kills. You stand on the stairs (key Enter uses it).
Floor explored, 51 kills. You stand on the stairs (key Enter uses it). Gear found: Tome of Precision, Tome, Boots.
Floor explored, 39 kills. You stand on the stairs (key Enter uses it).
Floor explored, 57 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 45 kills. You stand on the stairs (key Enter uses it).
Guard 44 | Health 176 / 176 | Mana 3 / 30 | Frostfang Pass · floor 21 / 36 | Menu O
No enemies in sight.
Log: The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 38. / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 31. / The Frost Wolf dies. (+9 XP) / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 37. / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 38. / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 31. / The Frost Wolf dies. (+9 XP) / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp (dimmed: you can't use it right now) [13] 3 Fireball 8 mp (dimmed: you can't use it right now) [14] 4 Wildfire 6 mp (dimmed: you can't use it right now) [15] 5 Call Wolf 6 mp (dimmed: you can't use it right now) [16] H 1 [17] M 0 [18] T 1 [19] B Bag 15 [20] Spc Wait [21] Enter Descend
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "say Floors 16 to 21 cleared on 3 mana: a free Holy Strike with a two-handed maul just kills wolves and heals me. So far the Paladin IS the build.; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 37 of 80, run 1 of 60, about 0.3 hours played
Noted.
Floor explored, 54 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of Embers.
Floor explored, 27 kills. You stand on the stairs (key Enter uses it). Gear found: Buckler.
Floor explored, 51 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Harrow Bow.
You stop: Health is low (53 of 176), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 53 / 176 | Mana 18 / 30 | Frostfang Pass · floor 25 / 36 | Menu O
Enemies in sight: icearcher, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf, frostwolf
Log: The Ice Archer shoots you for 22. / The Harpy hits you for 25. / The Frost Wolf hits you for 12. / You hit the Frost Wolf for 32. / The Frost Wolf dies. (+9 XP) / The Ice Archer shoots you for 28. / The Harpy hits you for 22. / The Frost Wolf hits you for 14. / You hit the Frost Wolf for 31. / The Frost Wolf dies. (+9 XP) / The Ice Archer shoots you for 23. / The Harpy burns up. / The Harpy dies. (+31 XP) / The Frost Wolf hits you for 13.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp 6 [13] 3 Fireball 8 mp [14] 4 Wildfire 6 mp [15] 5 Call Wolf 6 mp 9 [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 18 [20] Spc Wait (greyed: Enter Use)
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "fight; look"
```

```text
Call 38 of 80, run 1 of 60, about 0.3 hours played
You fell on floor 25 of 36 (A Frost Wolf got you), so the run is over: 1144 kills in all. The screen adds: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.
You fell | Back to town | A Frost Wolf got you | On floor 25 of 36 | Lost all items and gold found this run | Kept 10781 experience gained this run | There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group. | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board.
BUTTONS: [1] Back to town
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press Back to town; say Fell on floor 25 of 36 to archers, harpies and wolves. The wolf pet was never the thing, and I was dry from floor 7. Swapping Druid for Rogue: Cutthroat pays 4 mana when something dies next to me, and everything dies next to me.; go Training hall; press Classes; press ✕"
```

```text
Call 39 of 80, run 1 of 60, about 0.3 hours played
Noted.
Training hall | Character level 81 | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Pyromancer 77 | ✕ | Slot 2 | Paladin 77 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds | Classes | Adventurer 814 FOR YOUR BAR | always | Warrior 1 | Pyromancer 772 FOR YOUR BAR | slot 1 | Mage 1 | Priest 1 | Druid 77 | Rogue 77 | Paladin 772 FOR YOUR BAR | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Pyromancer out | Its talent points come back to you to spend again. | Pyromancer 77 | 3,546 of 34,978 XP | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +2 spell power | +0% crit per level (+2.1% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 20–22 (3–5 base, +17 spell power) · Burning 8 a turn for 3 turns (2 base, +a third of your spell power) | Fireball Spell ON YOUR BAR 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Pyromancer 77 [4] ✕ [5] Slot 2 Paladin 77 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds [10] Adventurer 814 FOR YOUR BAR always [11] Warrior 1 [12] Pyromancer 772 FOR YOUR BAR slot 1* [13] Mage 1 [14] Priest 1 [15] Druid 77 [16] Rogue 77 [17] Paladin 772 FOR YOUR BAR slot 2 [18] Take Pyromancer out
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press Rogue 77; press Put Rogue in slot 3; press Ability bar"
```

```text
Call 40 of 80, run 1 of 60, about 0.3 hours played
Training hall | Character level 81 | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Pyromancer 77 | ✕ | Slot 2 | Paladin 77 | ✕ | Slot 3 | Rogue 77 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Holy Strike | 0 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Fireball | 8 mp | ✕ | 4 | Wildfire | 6 mp | ✕ | 5 | Backstab | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Pyromancer | + Firebolt 3 mp | 3 Fireball 8 mp | 4 Wildfire 6 mp | + Flashfire 8 mp | Paladin | 1 Holy Strike 0 mp | 2 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Rogue | 5 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Pyromancer 77 [4] ✕ [5] Slot 2 Paladin 77 [6] ✕ [7] Slot 3 Rogue 77 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] + Catch Breath 0 mp [20] + Power Strike 3 mp [21] + Firebolt 3 mp [22] 3 Fireball 8 mp [23] 4 Wildfire 6 mp [24] + Flashfire 8 mp [25] 1 Holy Strike 0 mp [26] 2 Lay on Hands 6 mp [27] + Shield Slam 4 mp [28] + Holy Wrath 7 mp [29] 5 Backstab 2 mp [30] + Shadowstep 3 mp [31] + Mark for Death 3 mp [32] + Killing Spree 6 mp
```

## Told

```text
The coordinator sent a message while you were working:
Your trial's back up after a restart on our side, so please carry on from where you were. Your last save was in town after falling on floor 25 of Frostfang Pass, just as you were swapping the Druid for the Rogue, so check your classes, bar and talents first. The call counter started again: you've got 42 calls left and 58 dungeon runs. Same `play` command (tools/petgamer/trials/whatif-frost/play), same questions, same ending: one `journal` entry, then your report in under 300 words, covering the part before the restart too.

Address this before completing your current task.
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "look; go Training hall; press Ability bar"
```

```text
Call 1 of 42, run 0 of 58, about 0.3 hours played
Training hall | Character level 81 | 14220 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 81 | Slot 1 | Pyromancer 77 | ✕ | Slot 2 | Paladin 77 | ✕ | Slot 3 | Rogue 77 | ✕ | Classes | Ability bar | Talents and builds | Ability bar · 5 / 5 | 1 | Holy Strike | 0 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Fireball | 8 mp | ✕ | 4 | Wildfire | 6 mp | ✕ | 5 | Backstab | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Pyromancer | + Firebolt 3 mp | 3 Fireball 8 mp | 4 Wildfire 6 mp | + Flashfire 8 mp | Paladin | 1 Holy Strike 0 mp | 2 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | Rogue | 5 Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 81 [3] Slot 1 Pyromancer 77 [4] ✕ [5] Slot 2 Paladin 77 [6] ✕ [7] Slot 3 Rogue 77 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] + Catch Breath 0 mp [20] + Power Strike 3 mp [21] + Firebolt 3 mp [22] 3 Fireball 8 mp [23] 4 Wildfire 6 mp [24] + Flashfire 8 mp [25] 1 Holy Strike 0 mp [26] 2 Lay on Hands 6 mp [27] + Shield Slam 4 mp [28] + Holy Wrath 7 mp [29] 5 Backstab 2 mp [30] + Shadowstep 3 mp [31] + Mark for Death 3 mp [32] + Killing Spree 6 mp
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 5 Backstab; press Killing Spree; key Escape; items; go Market"
```

```text
Call 2 of 42, run 0 of 58, about 0.3 hours played
ON YOU: [weapon] Crooked Maul (rare, level 80, weapon): 23–29 damage, two-handed, +20 Health, +4 spell power, +3 weapon damage | [helmet] Borrowed Leather Cap (rare, level 80, helmet): +10 Health, +6 mana, +5 armor, +26% chance of magic or better gear | [chest] Patient Jerkin (rare, level 78, chest): +35 Health, +5 armor, +4% crit chance | [gloves] Borrowed Gloves (rare, level 76, gloves): +6% crit chance, +4 spell power, +6 mana | [boots] Gallows Boots (rare, level 77, boots): +6% dodge, +19 Health, +5 armor | [ring] Ring of Embers (magic, level 78, ring): +4 spell power | [amulet] Amulet of Vigor (magic, level 78, amulet): +19 Health | [ring2] Ring of the Fox (magic, level 78, ring): +4% dodge
IN YOUR STASH, highest level first: Widow's Boots (rare, level 80, boots): +2% dodge, +5 armor, +26% chance of magic or better gear {if equipped: -19 Health} | Tome of the Fox (magic, level 80, offhand): +10% spell damage, +3 spell power, +4% dodge {if equipped: -25 damage, -20 Health, -1 spell power} | Ring of Precision (magic, level 80, ring): +4% crit chance {if equipped: -4 spell power} | Harvest Buckler (rare, level 79, offhand): +5 armor, +4% crit chance, +4% dodge, +6 mana {if equipped: -25 damage, -20 Health, +5 armor, +6 mana, -4 spell power, +5 % of a monster hit turned away} | Ring of the Fox (magic, level 79, ring): +4% dodge {if equipped: -4 spell power} | Ashen Leather Cap (rare, level 79, helmet): +10 Health, +6 mana, +9% XP earned, +4% dodge {if equipped: -5 armor, -9 % of a monster hit turned away} | Bright Amulet (rare, level 79, amulet): +4 spell power, +9% XP earned, +4% crit chance {if equipped: -19 Health, +4 spell power} | Sturdy Jerkin (magic, level 79, chest): +16 Health, +5 armor {if equipped: -19 Health} | Leather Cap of the Scholar (magic, level 78, helmet): +10 Health, +9% XP earned {if equipped: -5 armor, -6 mana, -9 % of a monster hit turned away} | Faithful Amulet (rare, level 78, amulet): +4 spell power, +9% XP earned, +26% chance of magic or better gear {if equipped: -19 Health, +4 spell power} | Gloves of the Mind (magic, level 78, gloves): +2% crit chance, +6 mana {if equipped: -4 spell power} | Bow of the Fox (magic, level 78, weapon): 10–19 damage, two-handed, Shoots anything in sight up to 5 tiles away, +4% dodge {if equipped: -14.5 damage, -20 Health, -4 spell power} | Border Chain Shirt (rare, level 78, chest): +6 armor, +4% dodge, +6 mana {if equipped: -35 Health, +1 armor, +6 mana, +2 % of a monster hit turned away} | Boots of Precision (magic, level 78, boots): +2% dodge, +4% crit chance {if equipped: -19 Health, -5 armor, -9 % of a monster hit turned away} | Gloves of the Mind (magic, level 78, gloves): +2% crit chance, +6 mana {if equipped: -4 spell power} | Crooked Maul (rare, level 77, weapon): 22–28 damage, two-handed, +4 spell power, +3 weapon damage, +19 Health {if equipped: -1 damage, -1 Health} | Borrowed Maul (rare, level 76, weapon): 22–28 damage, two-handed, +4% dodge, +2 weapon damage, +19 Health {if equipped: -2 damage, -1 Health, -4 spell power} (and 7 more, lower level)
Millbrook | Biscuit | 14220 gold | Character level 81 | Menu O | Save slots
Message: The market. Walk into a shelf to buy one.
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge, Display stand, Peg, The smith, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 46 Fittings, 115 Peat, 27 Bricks, 161 Stormglass
BUTTONS: [1] Menu O
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "go Mana Potions"
```

```text
Call 3 of 42, run 0 of 58, about 0.3 hours played
Millbrook | Biscuit | 14205 gold | Character level 81 | Menu O | Save slots
Mana Potions says: "Bought one for 15 gold. You have 1, and you carry 2 into a dungeon."
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge, Display stand, Peg, The smith, the door
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 46 Fittings, 115 Peat, 27 Bricks, 161 Stormglass
BUTTONS: [1] Menu O
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "go Mana Potions; go Health Potions; key Escape; go Your cottage; look"
```

```text
Call 4 of 42, run 0 of 58, about 0.3 hours played
Millbrook | Biscuit | 14175 gold | Character level 81 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 46 Fittings, 115 Peat, 27 Bricks, 161 Stormglass
BUTTONS: [1] Menu O
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "say Back after a restart. Bar is Holy Strike, Lay on Hands, Fireball, Wildfire, Killing Spree. Two mana potions bought.; enter Frostfang Pass; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 5 of 42, run 0 of 58, about 0.3 hours played
Noted.
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 14175 gold | Character level 81 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 46 Fittings, 115 Peat, 27 Bricks, 161 Stormglass
BUTTONS: [1] Menu O
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Escape; enter Frostfang Pass; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 6 of 42, run 1 of 58, about 0.4 hours played
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Floor explored, 38 kills. You stand on the stairs (key Enter uses it).
Floor explored, 56 kills. You stand on the stairs (key Enter uses it).
Floor explored, 50 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 49 kills. You stand on the stairs (key Enter uses it). Gear found: Ashen Amulet, Buckler of Embers.
Floor explored, 56 kills. You stand on the stairs (key Enter uses it).
Floor explored, 32 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Short Sword of the Mind.
Floor explored, 53 kills. You stand on the stairs (key Enter uses it). Gear found: Sturdy Chain Shirt.
Guard 43 | Health 171 / 171 | Mana 29 / 29 | Frostfang Pass · floor 7 / 36 | Menu O
No enemies in sight.
Log: You hit the Frost Wolf for 32. / The Frost Wolf dies. (+7 XP) / You hit the Frost Wolf for 32. / The Frost Wolf dies. (+7 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Find the Old Locket (floor 18) and bring it back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Wildfire 6 mp [15] 5 Killing Spree 6 mp [16] H 3 [17] M 0 [18] T 2 [19] B Bag 4 [20] Spc Wait [21] Enter Descend
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "say Rogue swap: floor 7 with 29 of 29 mana, where the Druid version had 10 of 30 and worse later. Cutthroat is the whole difference.; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 7 of 42, run 1 of 58, about 0.5 hours played
Noted.
Floor explored, 50 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of the Scholar.
Floor explored, 50 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap.
Floor explored, 44 kills. You stand on the stairs (key Enter uses it). Gear found: Restless Greataxe.
Floor explored, 43 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Tome of the Fox.
Floor explored, 44 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Hand Axe.
Floor explored, 48 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap of the Scholar, Bow of Vigor.
Floor explored, 53 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of Precision, Staff of the Fox.
Guard 43 | Health 171 / 171 | Mana 24 / 29 | Frostfang Pass · floor 14 / 36 | Menu O
No enemies in sight.
Log: The Frost Wolf dies. (+8 XP) / You hit the Frost Wolf for 25. / The Frost Wolf dies. (+8 XP) / Critical! You hit the Frost Wolf for 50. / The Frost Wolf dies. (+8 XP) / You hit the Frost Wolf for 26. / The Frost Wolf dies. (+8 XP) / You hit the Frost Wolf for 25. / The Frost Wolf dies. (+8 XP) / You hit the Frost Wolf for 24. / The Frost Wolf dies. (+8 XP) / You hit the Frost Wolf for 24. / The Frost Wolf dies. (+8 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Find the Old Locket (floor 18) and bring it back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Wildfire 6 mp [15] 5 Killing Spree 6 mp [16] H 5 [17] M 0 [18] T 2 [19] B Bag 13 [20] Spc Wait [21] Enter Descend
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 8 of 42, run 1 of 58, about 0.6 hours played
Floor explored, 33 kills. You stand on the stairs (key Enter uses it).
Floor explored, 49 kills. You stand on the stairs (key Enter uses it). Gear found: Staff of Vigor.
Floor explored, 39 kills. You stand on the stairs (key Enter uses it).
Floor explored, 39 kills. You stand on the stairs (key Enter uses it).
Floor explored, 39 kills. You stand on the stairs (key Enter uses it).
Floor explored, 46 kills. You stand on the stairs (key Enter uses it). Gear found: Bitter Chain Shirt.
Floor explored, 39 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of the Mind.
Floor explored, 57 kills. You stand on the stairs (key Enter uses it).
Guard 43 | Health 171 / 171 | Mana 29 / 29 | Frostfang Pass · floor 22 / 36 | Menu O
No enemies in sight.
Log: The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 31. / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 30. / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 29. / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 46. / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 50. / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 43. / The Frost Wolf dies. (+9 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Wildfire 6 mp [15] 5 Killing Spree 6 mp [16] H 7 [17] M 1 [18] T 2 [19] B Bag 16 [20] Spc Wait [21] Enter Descend
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 9 of 42, run 1 of 58, about 0.7 hours played
Floor explored, 61 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Gloves, Moonlit Amulet, Sharp Mace.
Floor explored, 27 kills. You stand on the stairs (key Enter uses it). Gear found: Gilded Amulet.
Floor explored, 54 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Mace.
Floor explored, 51 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 39 kills. You stand on the stairs (key Enter uses it). Gear found: Sturdy Boots.
Floor explored, 40 kills, 2 Health Potions drunk. You stand on the stairs (key Enter uses it).
Floor explored, 52 kills, 3 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Maul of the Mind.
Floor explored, 46 kills. You stand on the stairs (key Enter uses it). Gear found: Gloves of Vigor, Leather Cap of Vigor.
Guard 9 | Health 171 / 171 | Mana 16 / 29 | Frostfang Pass · floor 30 / 36 | Menu O
No enemies in sight.
Log: The Ice Archer dies. (+37 XP) / You pick up 3 gold. / You pick up 3 gold. / Stairs down. Press Enter to take them. / The Ice Archer shoots you for 1. / The Ice Archer shoots you for 23. / The Ice Archer shoots you for 16. / The Ice Archer shoots you for 24. / The Ice Archer hits you for 27. / Lay on Hands. / The Ice Archer hits you for 22. / You hit the Ice Archer for 50. / The Ice Archer dies. (+37 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Wildfire 6 mp [15] 5 Killing Spree 6 mp [16] H 3 [17] M 0 [18] T 3 [19] B Bag 25 [20] Spc Wait [21] Enter Descend
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "say Floor 30, 6 to go, 25 things in the bag. Ice archers are the only thing that hurts: nothing on my bar reaches them except Fireball.; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 10 of 42, run 1 of 58, about 0.8 hours played
Noted.
Floor explored, 46 kills. You stand on the stairs (key Enter uses it).
Floor explored, 34 kills. You stand on the stairs (key Enter uses it).
Floor explored, 46 kills. You stand on the stairs (key Enter uses it).
Floor explored, 52 kills. You stand on the stairs (key Enter uses it). Gear found: Boots, Jerkin.
Floor explored, 64 kills. You stand on the stairs (key Enter uses it). Gear found: Wayward Jerkin.
You fell on floor 36 of 36 (A Frost Wolf got you), so the run is over: 1662 kills in all. The screen adds: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.
You fell | Back to town | A Frost Wolf got you | On floor 36 of 36 | Lost all items and gold found this run | Kept 19806 experience gained this run | There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group. | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board.
BUTTONS: [1] Back to town
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press Back to town; say Died on floor 36 of 36 after 1662 wolves. One floor! Trading Wildfire for Holy Wrath: it heals per wolf and Hallowed dazes them.; go Training hall; press Ability bar; press Wildfire; press Holy Wrath; key Escape; go Market; go Health Potions; go Mana Potions"
```

```text
Call 11 of 42, run 1 of 58, about 0.8 hours played
Noted.
Millbrook | Biscuit | 14145 gold | Character level 81 | Menu O | Save slots
Mana Potions says: "Bought one for 15 gold. You have 1, and you carry 2 into a dungeon."
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge, Display stand, Peg, The smith, the door
Bottom of the screen: (same as before)
Supplies: 13 Scrap, 62 Ore, 13 Heartwood, 71 Contraband, 18 Cinderstone, 120 Planks, 4 Tools, 136 Steel, 46 Fittings, 115 Peat, 27 Bricks, 161 Stormglass
BUTTONS: [1] Menu O
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "go Mana Potions; key Escape; enter Frostfang Pass; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 12 of 42, run 2 of 58, about 0.9 hours played
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Floor explored, 38 kills, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Tome of the Mind.
Floor explored, 44 kills. You stand on the stairs (key Enter uses it).
Floor explored, 56 kills. You stand on the stairs (key Enter uses it). Gear found: Buckler.
Floor explored, 56 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Ring of the Fox.
Floor explored, 44 kills. You stand on the stairs (key Enter uses it).
Floor explored, 53 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Maul, Bow of the Fox, Tome.
Floor explored, 44 kills. You stand on the stairs (key Enter uses it).
Guard 43 | Health 171 / 171 | Mana 23 / 29 | Frostfang Pass · floor 7 / 36 | Menu O
No enemies in sight.
Log: You hit the Harpy for 25. / The Harpy burns up. / The Harpy dies. (+24 XP) / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Find the Old Locket (floor 18) and bring it back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Holy Wrath 7 mp [15] 5 Killing Spree 6 mp [16] H 6 [17] M 0 [18] T 1 [19] B Bag 6 [20] Spc Wait [21] Enter Descend
```

```text
Call 13 of 42, run 2 of 58, about 1.0 hours played
Floor explored, 44 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of Fortune.
Floor explored, 38 kills. You stand on the stairs (key Enter uses it).
Floor explored, 47 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap of Precision, Ring of Precision.
Floor explored, 56 kills. You stand on the stairs (key Enter uses it).
Floor explored, 20 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Staff.
Floor explored, 57 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Precision, Hand Axe of Vigor, Hand Axe of Vigor.
Floor explored, 53 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Gloves, Buckler of Precision, Sharp Short Sword.
Floor explored, 45 kills. You stand on the stairs (key Enter uses it). Gear found: Jerkin of the Mind, Chain Shirt of Embers.
Guard 43 | Health 171 / 171 | Mana 18 / 29 | Frostfang Pass · floor 15 / 36 | Menu O
No enemies in sight.
Log: Fireball explodes! / Critical! You hit the Frost Wolf for 64. / The Frost Wolf dies. (+8 XP) / You find Chain Shirt of Embers (magic). / Fireball explodes! / The Harpy dodges. / The Harpy dodges. / Fireball explodes! / You hit the Harpy for 25. / The Harpy dodges. / The Harpy burns up. / The Harpy dies. (+27 XP) / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Find the Old Locket (floor 18) and bring it back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Holy Wrath 7 mp [15] 5 Killing Spree 6 mp [16] H 8 [17] M 0 [18] T 1 [19] B Bag 18 [20] Spc Wait [21] Enter Descend
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 14 of 42, run 2 of 58, about 1.1 hours played
Floor explored, 46 kills. You stand on the stairs (key Enter uses it). Gear found: Tome of Embers.
Floor explored, 33 kills. You stand on the stairs (key Enter uses it).
Floor explored, 57 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of Embers.
Floor explored, 51 kills. You stand on the stairs (key Enter uses it).
Floor explored, 33 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of Vigor, Bow of Vigor, Sturdy Buckler.
Floor explored, 49 kills. You stand on the stairs (key Enter uses it). Gear found: Amulet of the Scholar, Staff of the Mind.
Floor explored, 39 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Embers.
Floor explored, 51 kills. You stand on the stairs (key Enter uses it).
Health 170 / 171 | Mana 21 / 29 | Frostfang Pass · floor 23 / 36 | Menu O
No enemies in sight.
Log: The Frost Wolf dies. (+9 XP) / Critical! You hit the Frost Wolf for 72. / The Frost Wolf dies. (+9 XP) / You hit the Frost Wolf for 35. / The Frost Wolf dies. (+9 XP) / Fireball explodes! / You hit the Ice Archer for 25. / Your Guard soaks up the Ice Archer's hit. / The Ice Archer shoots you for 1. / The Ice Archer burns up. / The Ice Archer dies. (+33 XP) / You pick up 2 gold. / You pick up 2 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Holy Wrath 7 mp [15] 5 Killing Spree 6 mp [16] H 8 [17] M 1 [18] T 1 [19] B Bag 26 [20] Spc Wait [21] Enter Descend
```

```text
Call 15 of 42, run 2 of 58, about 1.2 hours played
Floor explored, 33 kills. You stand on the stairs (key Enter uses it).
Floor explored, 45 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt of Precision.
Floor explored, 51 kills. You stand on the stairs (key Enter uses it).
Floor explored, 52 kills. You stand on the stairs (key Enter uses it). Gear found: Boots of the Mind, Leather Cap, Ring of the Fox, Buckler of Embers.
Floor explored, 45 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Leather Cap of the Mind, Sturdy Jerkin.
Floor explored, 49 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Vigor, Harrow Leather Cap, Gilded Ring.
Floor explored, 46 kills. You stand on the stairs (key Enter uses it).
Guard 43 | Health 171 / 171 | Mana 23 / 29 | Frostfang Pass · floor 30 / 36 | Menu O
No enemies in sight.
Log: Critical! You hit the Frost Wolf for 48. / The Frost Wolf dies. (+10 XP) / You hit the Frost Wolf for 26. / The Frost Wolf dies. (+10 XP) / You hit the Frost Wolf for 26. / The Frost Wolf dies. (+10 XP) / You hit the Frost Wolf for 24. / The Frost Wolf dies. (+10 XP) / You hit the Frost Wolf for 25. / The Frost Wolf dies. (+10 XP) / Fireball explodes! / Critical! You hit the Ice Archer for 54. / The Ice Archer dies. (+37 XP) / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Holy Wrath 7 mp [15] 5 Killing Spree 6 mp [16] H 8 [17] M 0 [18] T 2 [19] B Bag 36 [20] Spc Wait [21] Enter Descend
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; look"
```

```text
Call 16 of 42, run 2 of 58, about 1.3 hours played
Floor explored, 47 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Gilded Ring, Hand Axe of the Mind, Harrow Staff.
Floor explored, 65 kills. You stand on the stairs (key Enter uses it). Gear found: Staff of the Mind.
Floor explored, 40 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of the Mind.
Floor explored, 40 kills. You stand on the stairs (key Enter uses it).
Floor explored, 58 kills. You stand on the stairs (key Enter uses it). Gear found: Staff of Vigor.
Floor explored, 37 kills. You stand on the way home (key Enter uses it). Gear found: Mace of Precision, Jerkin, Midnight Boots, Hand Axe of Embers, White Stag Bow.
Guard 43 | Health 171 / 171 | Mana 29 / 29 | Frostfang Pass · floor 36 / 36 | Menu O
No enemies in sight.
Log: You hit the Frost Wolf for 40. / The Frost Wolf dies. (+11 XP) / Your Guard soaks up the White Stag's hit. / You hit the White Stag for 35. / The White Stag dies. (+9320 XP) / A way home opens where the White Stag fell. / Critical! You hit the Frost Wolf for 82. / The Frost Wolf dies. (+11 XP) / You hit the Frost Wolf for 37. / The Frost Wolf dies. (+11 XP) / You find Midnight Boots (rare). / You find Hand Axe of Embers (magic). / You find White Stag Bow (unique). / The way home. Press Enter to leave with your loot.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 0 mp [12] 2 Lay on Hands 6 mp [13] 3 Fireball 8 mp [14] 4 Holy Wrath 7 mp [15] 5 Killing Spree 6 mp 3 [16] H 7 [17] M 0 [18] T 2 [19] B Bag 47 [20] Spc Wait [21] Enter Go home
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "say CLEARED Frostfang, second try with Rogue, first with Holy Wrath. White Stag down, 7 potions spare, full mana. That was a great feeling.; key Enter; look; go Showground; press Short versions"
```

```text
Call 17 of 42, run 2 of 58, about 1.3 hours played
Noted.
You can only walk to places in town.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Dungeon cleared | Back to town | Reached floor 36 · 1662 kills · 28839 XP earned (kept) | Banked 547 gold, 28 Rime and brought home 47 items (see your cottage). | Lowest Health: 42 of 171 · 2 Health Potions and 5 Mana Potions used | A frost wolf pup followed you home, took one sniff at the pet house and left. It needs mucking out. | The road on to the Deepvault is blocked. Tobin can build the vault lift to get you through. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | Played by hand: monsters dropped supplies 15% more often this run. | Brought home the Old Locket done. Hand it in at the job board. | Tome of the Mind | Buckler | Ring of the Fox | Sharp Maul | Bow of the Fox | Tome | Amulet of Fortune | Leather Cap of Precision | Ring of Precision | Staff | Short Sword of Precision | Hand Axe of Vigor | Hand Axe of Vigor | Sharp Gloves | Buckler of Precision | Sharp Short Sword | Jerkin of the Mind | Chain Shirt of Embers | Tome of Embers | Boots of Embers | Amulet of Vigor | Bow of Vigor | Sturdy Buckler | Amulet of the Scholar | Staff of the Mind | Greataxe of Embers | Chain Shirt of Precision | Boots of the Mind | Leather Cap | Ring of the Fox | Buckler of Embers | Leather Cap of the Mind | Sturdy Jerkin | Greataxe of Vigor | Harrow Leather Cap | Gilded Rin ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press Back to town; go Showground; press Short versions"
```

```text
Call 18 of 42, run 2 of 58, about 1.3 hours played
The Showground | 14677 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | The Goblin Warren | New | 34 | The Briarwood | New | 36 | Greyvein Mine | New | 38 | Thornwick Grove | New | 44 | The Underways | New | 54 | Cinderdeep | New | 62 | The Ashen Bastion | New | 72 | Sallow Fen | New | 80 | Galecrown Spire | New | 87 | Frostfang Pass | New | Clear The Deepvault | Clear The Hollow Gate | Every Wolf in Frostfang | Go in | "I asked for some wolves. Nobody told me how many was some." | From Frostfang Pass · level 87, 6 levels above you | One packed floor and three ringleaders. Beat all three and you're done. Nothing notices you until you're within 4 squares, or you hit it. | Until you beat each one: | The Crier Another pack turns up every 25 turns. | The Lookout Wake one pack and the ones near it come too. | The Drummer Everything hits a quarter harder. | Pays 160 Rime and 1600 gold. That's double, for the first win. A quarter more if you're out in 100 turns. | You play these by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts [3] Short versions* [4] 32 The Goblin Warren New [5] 34 The Briarwood New [6] 36 Greyvein Mine New [7] 38 Thornwick Grove New [8] 44 The Underways New [9] 54 Cinderdeep New [10] 62 The Ashen Bastion New [11] 72 Sallow Fen New [12] 80 Galecrown Spire New [13] 87 Frostfang Pass New* (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [14] Go in
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "press 13; press Go in"
```

```text
Call 19 of 42, run 3 of 58, about 1.3 hours played
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 7  ####.......###..
 8  #####.......#...
 9  ######..........
10  ########........
11  ######..........
12  ######...###....
13  ####.....####...
14  ###....#######..
15  ###.@..#######..
16  ###...########..
17  ###############.
18  ################
19  ###########.....
20  ###########.....
21  ###########3....
22  ################
23  ################
@ you at 4,15. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Log: Every Wolf in Frostfang. / "I asked for some wolves. Nobody told me how many was some." / Three ringleaders, all on your map. Beat them and you're done.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "walk 10,19"
```

```text
Call 20 of 42, run 3 of 58, about 1.3 hours played
You can't get to that square.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 7  ####.......###..
 8  #####.......#...
 9  ######..........
10  ########........
11  ######..........
12  ######...###....
13  ####.....####...
14  ###....#######..
15  ###.@..#######..
16  ###...########..
17  ###############.
18  ################
19  ###########.....
20  ###########.....
21  ###########3....
22  ################
23  ################
@ you at 4,15. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "walk 10,21"
```

```text
Call 21 of 42, run 3 of 58, about 1.3 hours played
You can't get to that square.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15
 7  ####.......###..
 8  #####.......#...
 9  ######..........
10  ########........
11  ######..........
12  ######...###....
13  ####.....####...
14  ###....#######..
15  ###.@..#######..
16  ###...########..
17  ###############.
18  ################
19  ###########.....
20  ###########.....
21  ###########3....
22  ################
23  ################
@ you at 4,15. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "walk 12,21"
```

```text
Call 22 of 42, run 3 of 58, about 1.3 hours played
You see more of them.
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 3  ##...##########......
 4  ##...##########......
 5  ##...#########....###
 6  ##....########...####
 7  ####.......###...####
 8  #####.......#...####.
 9  ######..........####.
10  ########........###..
11  ######...@......###..
12  ######...###...a##...
13  ####.....####........
14  ###....#######.......
15  ###....#######.......
16  ###...########.......
17  ###############.#....
18  ##################...
19  ###########.........#
@ you at 9,11. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
Asleep: 1 (Frost Wolf), nearest at 15,12, 6 squares off
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "walk 12,21"
```

```text
Call 23 of 42, run 3 of 58, about 1.3 hours played
You see more of them.
Every Wolf in Frostfang | Level 87 · turn 0 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 3  ##...##########.......
 4  ##...##########.......
 5  ##...#########....####
 6  ##....########...#####
 7  ####.......###...#####
 8  #####.......#...####..
 9  ######..........####..
10  ########........###...
11  ######....@.....###...
12  ######...###...a##....
13  ####.....####..aaa....
14  ###....#######........
15  ###....#######........
16  ###...########........
17  ###############.#.....
18  ##################...#
19  ###########.........##
@ you at 10,11. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
Asleep: 4 (Frost Wolf), nearest at 15,12, 5 squares off
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 65

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "use Fireball at 15,12"
```

```text
Call 24 of 42, run 3 of 58, about 1.3 hours played
Every Wolf in Frostfang | Level 87 · turn 7 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 3  ##...##########.......
 4  ##...##########.......
 5  ##...#########....####
 6  ##....########...#####
 7  ####.......###...#####
 8  #####.......#...####..
 9  ######..........####..
10  ########........###...
11  ######....@.....###...
12  ######...###....##....
13  ####.....####.........
14  ###....#######........
15  ###....#######........
16  ###...########........
17  ###############.#.....
18  ##################...#
19  ###########.........##
@ you at 10,11. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 3, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Log: Fireball explodes! / The Lookout whistles, and the next lot come too. / You hit the Frost Wolf for 27. / The Frost Wolf is down. / You hit the Frost Wolf for 26. / The Frost Wolf is down. / Critical! You hit the Frost Wolf for 50. / The Frost Wolf is down. / You hit the Frost Wolf for 25. / The Frost Wolf is down. / Critical! You hit the Frost Wolf for 48. / The Frost Wolf is down. / You hit the Frost Wolf for 25. / The Frost Wolf is down. / You can hear them from town.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 66

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "walk 12,21; walk 12,21"
```

```text
Call 25 of 42, run 3 of 58, about 1.3 hours played
They've noticed you.
Every Wolf in Frostfang | Level 87 · turn 7 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 3  ##...##########........
 4  ##...##########........
 5  ##...#########....#####
 6  ##....########...######
 7  ####.......###...#####.
 8  #####.......#...####...
 9  ######..........####...
10  ########........###....
11  ######.....@....###....
12  ######...###....##.....
13  ####.....####..........
14  ###....#######A........
15  ###....#######.A......#
16  ###...########.AA.....#
17  ###############.#.....#
18  ##################...##
19  ###########.........###
@ you at 11,11. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
After you: Frost Wolf at 14,14 (100%), Frost Wolf at 15,15 (100%), Frost Wolf at 15,16 (100%), Frost Wolf at 16,16 (100%)
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 2, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 67

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "rest; rest; use Fireball; use Holy Wrath"
```

```text
Call 26 of 42, run 3 of 58, about 1.3 hours played
4 more after you.
Every Wolf in Frostfang | Level 87 · turn 9 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 3  ##...##########........
 4  ##...##########........
 5  ##...#########....#####
 6  ##....########...######
 7  ####.......###...#####.
 8  #####.......#...####...
 9  ######..........####...
10  ########........###....
11  ######.....@....###....
12  ######...###....##.....
13  ####.....####A.........
14  ###....#######A...A....
15  ###....#######.A......#
16  ###...########........#
17  ###############.#.....#
18  ##################...##
19  ###########.........###
@ you at 11,11. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
After you: Frost Wolf at 13,13 (100%), Frost Wolf at 14,14 (100%), Frost Wolf at 15,15 (100%), Frost Wolf at 18,14 (100%)
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 1, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 68

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "rest; use Fireball at 14,14"
```

```text
Call 27 of 42, run 3 of 58, about 1.3 hours played
2 more after you.
Every Wolf in Frostfang | Level 87 · turn 10 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 3  ##...##########........
 4  ##...##########........
 5  ##...#########....#####
 6  ##....########...######
 7  ####.......###...#####.
 8  #####.......#...####...
 9  ######..........####...
10  ########........###....
11  ######.....@....###....
12  ######...###A...##.....
13  ####.....####A...A.....
14  ###....#######A..A.....
15  ###....#######...A....#
16  ###...########........#
17  ###############.#.....#
18  ##################...##
19  ###########.........###
@ you at 11,11. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
After you: Frost Wolf at 12,12 (100%), Frost Wolf at 13,13 (100%), Frost Wolf at 14,14 (100%), Frost Wolf at 17,13 (100%), Frost Wolf at 17,14 (100%), Frost Wolf at 17,15 (100%)
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 69

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "use Fireball at 13,13"
```

```text
Call 28 of 42, run 3 of 58, about 1.3 hours played
3 more after you.
Every Wolf in Frostfang | Level 87 · turn 11 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 3  ##...##########........
 4  ##...##########........
 5  ##...#########....#####
 6  ##....########...######
 7  ####.......###...#####.
 8  #####.......#...####...
 9  ######..........####...
10  ########........###....
11  ######.....@....###....
12  ######...###....##.....
13  ####.....####....A.....
14  ###....#######..A.A....
15  ###....#######..A.A...#
16  ###...########..A.....#
17  ###############.#.....#
18  ##################...##
19  ###########.........###
@ you at 11,11. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
After you: Frost Wolf at 16,14 (100%), Frost Wolf at 16,15 (100%), Frost Wolf at 16,16 (100%), Frost Wolf at 17,13 (100%), Frost Wolf at 18,14 (100%), Frost Wolf at 18,15 (100%)
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 3, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Log: Fireball explodes! / You hit the Frost Wolf for 26. / The Frost Wolf is down. / Critical! You hit the Frost Wolf for 54. / The Frost Wolf is down. / You hit the Frost Wolf for 26. / The Frost Wolf is down. / Critical! You hit the Frost Wolf for 50. / The Frost Wolf is down. / Somebody throws a hat.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 70

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "rest; rest; rest; use Fireball"
```

```text
Call 29 of 42, run 3 of 58, about 1.3 hours played
Every Wolf in Frostfang | Level 87 · turn 15 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 3  ##...##########........
 4  ##...##########........
 5  ##...#########....#####
 6  ##....########...######
 7  ####.......###...#####.
 8  #####.......#...####...
 9  ######..........####...
10  ########........###....
11  ######.....@....###....
12  ######...###....##.....
13  ####.....####..........
14  ###....#######.........
15  ###....#######.A......#
16  ###...########........#
17  ###############.#.....#
18  ##################...##
19  ###########.........###
@ you at 11,11. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
After you: Frost Wolf at 15,15 (100%)
You: 171/171 Health, 21/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 3, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Log: Fireball explodes! / You hit the Frost Wolf for 24. / The Frost Wolf is down. / You hit the Frost Wolf for 27. / The Frost Wolf is down. / You hit the Frost Wolf for 26. / The Frost Wolf is down. / You hit the Frost Wolf for 24. / The Frost Wolf is down. / You hit the Frost Wolf for 25. / The Frost Wolf is down.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 71

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "use Holy Strike; walk 12,21; walk 12,21; walk 12,21; walk 12,21"
```

```text
Call 30 of 42, run 3 of 58, about 1.3 hours played
Nothing next to you for Holy Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 15 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
    0    5    10   15   20
 3  ##...##########........
 4  ##...##########........
 5  ##...#########....#####
 6  ##....########...######
 7  ####.......###...#####.
 8  #####.......#...####...
 9  ######..........####...
10  ########........###....
11  ######.....@....###....
12  ######...###....##.....
13  ####.....####..........
14  ###....#######.........
15  ###....#######.A......#
16  ###...########........#
17  ###############.#.....#
18  ##################...##
19  ###########.........###
@ you at 11,11. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
After you: Frost Wolf at 15,15 (100%)
You: 171/171 Health, 21/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 3, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 72

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21"
```

```text
Call 31 of 42, run 3 of 58, about 1.3 hours played
They've noticed you.
Every Wolf in Frostfang | Level 87 · turn 18 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
       10   15   20   25
10  #........###.....#....#
11  .........###.....##...#
12  ..###....##.......#####
13  ..####............#####
14  #######...........#####
15  #######........#...####
16  #######........#...####
17  ########.#.....#...####
18  ###########@..##....###
19  ####.........###.......
20  ####.....AAA#####1.....
21  ####3A...AA########....
22  #######################
23  #######################
@ you at 18,18. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
After you: Frost Wolf at 16,20 (100%), Frost Wolf at 17,20 (100%), Frost Wolf at 18,20 (100%), Frost Wolf at 17,21 (100%), Frost Wolf at 16,21 (100%), Frost Wolf at 12,21 (100%)
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Log: The Frost Wolf is down. / The whole crowd is on its feet. / The Lookout whistles, and the next lot come too.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 73

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "use Fireball at 17,20"
```

```text
Call 32 of 42, run 3 of 58, about 1.3 hours played
Every Wolf in Frostfang | Level 87 · turn 23 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
       10   15   20   25
10  #........###.....#....#
11  .........###.....##...#
12  ..###....##.......#####
13  ..####............#####
14  #######...........#####
15  #######........#...####
16  #######........#...####
17  ########.#.....#...####
18  ###########@..##....###
19  ####.........###.......
20  ####........#####1.....
21  ####3......########....
22  #######################
23  #######################
@ you at 18,18. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Rusthide the Crier at 24,20, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 11,21, everything hits a quarter harder
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 3, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Log: Fireball explodes! / You hit the Frost Wolf for 27. / The Frost Wolf is down. / You hit the Frost Wolf for 26. / The Frost Wolf is down. / You hit the Frost Wolf for 25. / The Frost Wolf is down. / Critical! You hit the Frost Wolf for 50. / The Frost Wolf is down. / You hit the Frost Wolf for 24. / The Frost Wolf is down. / The roar nearly takes the tent down.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 74

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21; walk 12,21"
```

```text
Call 33 of 42, run 3 of 58, about 1.3 hours played
They've noticed you.
Every Wolf in Frostfang | Level 87 · turn 23 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
        10   15   20   25
11  ..........###.....##...
12  ...###....##.......####
13  ...####............####
14  .#######...........####
15  .#######........#...###
16  ########........#...###
17  #########.#.....#...###
18  ############...##....##
19  #####.A.A..@..###.1....
20  #####.3.A....#####.....
21  #####.......########...
22  #######################
23  #######################
@ you at 17,19. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,19, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 12,20, everything hits a quarter harder
After you: Frost Wolf at 14,19 (100%), Frost Wolf at 14,20 (100%), Bilehide the Drummer at 12,20 (100%), Frost Wolf at 12,19 (100%)
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 2, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Log: Bilehide the Drummer is here. Mana Burn: drains 3 of your mana with each hit.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 75

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "rest; rest; use Fireball at 13,19; use Holy Wrath"
```

```text
Call 34 of 42, run 3 of 58, about 1.3 hours played
4 more after you.
Every Wolf in Frostfang | Level 87 · turn 25 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
        10   15   20   25
11  ..........###.....##...
12  ...###....##.......####
13  ...####............####
14  .#######...........####
15  .#######........#...###
16  ########........#...###
17  #########.#.....#...###
18  ############...##.1..##
19  #####..3.A.@..###......
20  #####..A.A...#####.....
21  #####.......########...
22  #######################
23  #######################
@ you at 17,19. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 24,18, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 13,19, everything hits a quarter harder
After you: Frost Wolf at 15,19 (100%), Frost Wolf at 15,20 (100%), Bilehide the Drummer at 13,19 (100%), Frost Wolf at 13,20 (100%)
You: 171/171 Health, 29/29 mana, 22 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 1, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Log: The Crier shouts for more, and another pack comes running.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 76

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "use Holy Wrath; use Fireball at 14,19; rest; use Holy Strike; use Holy Strike"
```

```text
Call 35 of 42, run 3 of 58, about 1.3 hours played
1 more after you.
Every Wolf in Frostfang | Level 87 · turn 27 | Crier | more keep coming | Lookout | packs join in | Drummer | hits harder
        10   15   20   25
11  ..........###.....##...
12  ...###....##.......####
13  ...####............####
14  .#######........A..####
15  .#######........#...###
16  ########........#1..###
17  #########.#.....#...###
18  ############...##....##
19  #####....3.@..###......
20  #####........#####.....
21  #####.......########...
22  #######################
23  #######################
@ you at 17,19. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 23,16, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer at 15,19, everything hits a quarter harder
After you: Bilehide the Drummer at 15,19 (45%), Frost Wolf at 22,14 (100%)
You: 171/171 Health, 15/29 mana, 29 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 3, 8 mana), Holy Wrath (ready in 9, 7 mana), Killing Spree (ready, 6 mana).
Log: Holy Wrath! / You hit the Frost Wolf for 23. / The Frost Wolf is down. / You hit the Frost Wolf for 26. / The Frost Wolf is down. / Fireball explodes! / You hit Bilehide the Drummer for 27. / You hit the Frost Wolf for 26. / The Frost Wolf is down.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 77

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "step left; use Holy Strike; use Holy Strike; use Holy Strike; use Holy Strike; use Holy Strike"
```

```text
Call 36 of 42, run 3 of 58, about 1.3 hours played
Nothing next to you for Holy Strike.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 28 | Crier | more keep coming | Lookout | packs join in | Drummer | down
    5    10   15   20   25
11  #..........###.....##..
12  #...###....##.......###
13  ....####............###
14  ..#######...........###
15  ..#######........#...##
16  .########........#1..##
17  ##########.#.....#...##
18  #############...##....#
19  ######.....@...###.....
20  ######........#####....
21  ######.......########..
22  #######################
23  #######################
@ you at 16,19. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Rusthide the Crier at 23,16, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer (down)
You: 171/171 Health, 27/29 mana, 29 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 2, 8 mana), Holy Wrath (ready in 8, 7 mana), Killing Spree (ready, 6 mana).
Log: Bilehide the Drummer is down. / Bilehide the Drummer is down, so nothing hits as hard now. 2 to go. / You can hear them from town.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 78

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "say Drummer down on turn 28 at full Health. One 5x5 Fireball kills a whole pack, and the mana comes straight back.; rest; rest; use Fireball at 21,17; walk 23,16; walk 23,16"
```

```text
Call 37 of 42, run 3 of 58, about 1.3 hours played
Noted.
There's nothing to hit at 21,17.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 30 | Crier | more keep coming | Lookout | packs join in | Drummer | down
    5    10   15   20   25
11  #..........###.....##..
12  #...###....##.......###
13  ....####............###
14  ..#######...........###
15  ..#######........#1..##
16  .########........#...##
17  ##########.#.....#...##
18  #############...##....#
19  ######.....@...###.....
20  ######........#####....
21  ######.......########..
22  #######################
23  #######################
@ you at 16,19. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Rusthide the Crier at 23,15, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer (down)
You: 171/171 Health, 27/29 mana, 29 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready in 6, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 79

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "walk 23,15; walk 23,15; walk 23,15; walk 23,15; walk 23,15; walk 23,15; walk 23,15; walk 23,15"
```

```text
Call 38 of 42, run 3 of 58, about 1.3 hours played
They've noticed you.
Every Wolf in Frostfang | Level 87 · turn 30 | Crier | more keep coming | Lookout | packs join in | Drummer | down
        10   15   20   25
11  ..........###.....##...
12  ...###....##.......####
13  ...####..........A.####
14  .#######......AA1..####
15  .#######........#...###
16  ########......A.#...###
17  #########.#..A..#...###
18  ############A..##....##
19  #####......@..###......
20  #####........#####.....
21  #####.......########...
22  #######################
23  #######################
@ you at 17,19. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 22,14, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer (down)
After you: Frost Wolf at 18,18 (100%), Frost Wolf at 19,17 (100%), Frost Wolf at 20,16 (100%), Rusthide the Crier at 22,14 (100%), Frost Wolf at 21,14 (100%), Frost Wolf at 20,14 (100%), Frost Wolf at 23,13 (100%)
You: 171/171 Health, 27/29 mana, 29 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready in 5, 7 mana), Killing Spree (ready, 6 mana).
Log: Rusthide the Crier is here. Rallying: calls two more of its kind when it's badly hurt.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 80

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "use Fireball at 20,16; rest; rest; use Holy Strike; use Holy Strike"
```

```text
Call 39 of 42, run 3 of 58, about 1.3 hours played
5 more after you.
Every Wolf in Frostfang | Level 87 · turn 32 | Crier | more keep coming | Lookout | packs join in | Drummer | down
        10   15   20   25
11  ..........###.....##...
12  ...###....##.......####
13  ...####........AAA.####
14  .#######........A..####
15  .#######.......1#...###
16  ########........#...###
17  #########.#.....#...###
18  ############...##....##
19  #####......@..###......
20  #####........#####.....
21  #####.......########...
22  #######################
23  #######################
@ you at 17,19. The floor's 32 by 24, and you can see all of its layout. a Frost Wolf. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier at 21,15, another pack turns up every 25 turns ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer (down)
After you: Rusthide the Crier at 21,15 (45%), Frost Wolf at 22,14 (100%), Frost Wolf at 22,13 (100%), Frost Wolf at 23,13 (100%), Frost Wolf at 21,13 (100%)
You: 171/171 Health, 29/29 mana, 29 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 3, 8 mana), Holy Wrath (ready in 4, 7 mana), Killing Spree (ready, 6 mana).
Log: Fireball explodes! / You hit Rusthide the Crier for 27. / You hit the Frost Wolf for 26. / The Frost Wolf is down. / You hit the Frost Wolf for 24. / The Frost Wolf is down. / Critical! You hit the Frost Wolf for 52. / The Frost Wolf is down. / Critical! You hit the Frost Wolf for 52. / The Frost Wolf is down. / You hit the Frost Wolf for 27. / The Frost Wolf is down.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 81

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "rest; rest; rest; use Fireball; rest; use Holy Wrath; use Fireball; use Holy Strike; use Holy Strike; use Holy Strike"
```

```text
Call 40 of 42, run 3 of 58, about 1.3 hours played
Holy Wrath didn't work.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Every Wolf in Frostfang | Level 87 · turn 37 | Crier | down | Lookout | packs join in | Drummer | down
        10   15   20   25
11  ..........###.....##...
12  ...###....##.......####
13  ...####............####
14  .#######...........####
15  .#######........#...###
16  ########........#...###
17  #########.#.....#...###
18  ############...##....##
19  #####......@..###......
20  #####........#####.....
21  #####.......########...
22  #######################
23  #######################
@ you at 17,19. The floor's 32 by 24, and you can see all of its layout. 
Ringleaders: 1 Rusthide the Crier (down) ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer (down)
You: 171/171 Health, 29/29 mana, 29 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready in 2, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Log: Fireball explodes! / You hit Rusthide the Crier for 24. / Rusthide the Crier is down. / Rusthide the Crier is down, so nobody else is coming. 1 to go. / Somebody throws a hat. / You hit the Frost Wolf for 24. / The Frost Wolf is down. / Critical! You hit the Frost Wolf for 54. / The Frost Wolf is down. / You hit the Frost Wolf for 26. / The Frost Wolf is down. / Critical! You hit the Frost Wolf for 50. / The Frost Wolf is down. / No enemies close enough.
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 82

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4; walk 25,4"
```

```text
Call 41 of 42, run 3 of 58, about 1.3 hours played
You see more of them.
Every Wolf in Frostfang | Level 87 · turn 37 | Crier | down | Lookout | packs join in | Drummer | down
     5    10   15   20   25
 2  .###########a..........
 3  .##########...........2
 4  .##########............
 5  .#########....#########
 6  ..########...##########
 7  .......###...#####.#..#
 8  #.......#...####.......
 9  ##..........####...#...
10  ####.......@###.....#..
11  ##..........###.....##.
12  ##...###....##.......##
13  .....####............##
14  ...#######...........##
15  ...#######........#...#
16  ..########........#...#
17  ###########.#.....#...#
18  ##############...##....
@ you at 15,10. The floor's 32 by 24, and you can see all of its layout. a Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier (down) ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer (down)
Asleep: 1 (Snow Troll), nearest at 16,2, 8 squares off
You: 171/171 Health, 29/29 mana, 29 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

### 83

```text
/home/user/gamerquest/tools/petgamer/trials/whatif-frost/play "journal What if, level 81 with no Warrior, Priest or Mage: Rogue, Pyromancer and Paladin cleared Frostfang. The Druid build ran dry and fell on 25; Cutthroat fixed the mana, Holy Wrath got me from dying on floor 36 to a clear, and Holy Strike with a maul did the job Mend does. In the Showground, one 5x5 Fireball deletes a pack of wolves. I did not miss Mend as much as I expected.; walk 24,4; walk 24,4; walk 24,4; walk 24,4; walk 24,4; walk 24,4; walk 24,4; walk 24,4; use Fireball; use Holy Strike; use Holy Strike; use Holy Strike; use Holy Strike; use Holy Strike; use Holy Strike"
```

```text
Call 42 of 42, run 3 of 58, about 1.3 hours played
Written in your journal.
You see more of them.
Every Wolf in Frostfang | Level 87 · turn 37 | Crier | down | Lookout | packs join in | Drummer | down
     5    10   15   20   25
 1  #######################
 2  .###########aaa........
 3  .##########..a........2
 4  .##########............
 5  .#########....#########
 6  ..########...##########
 7  .......###...#####.#..#
 8  #.......#...####.......
 9  ##.........@####...#...
10  ####........###.....#..
11  ##..........###.....##.
12  ##...###....##.......##
13  .....####............##
14  ...#######...........##
15  ...#######........#...#
16  ..########........#...#
17  ###########.#.....#...#
@ you at 15,9. The floor's 32 by 24, and you can see all of its layout. a Snow Troll. Small letters are asleep or haven't noticed you, capitals are after you. 
Ringleaders: 1 Rusthide the Crier (down) ; 2 Blightknuckle the Lookout at 26,3, wake one pack and the ones near it come too ; 3 Bilehide the Drummer (down)
Asleep: 4 (Snow Troll), nearest at 17,3, 6 squares off
You: 171/171 Health, 29/29 mana, 29 Guard. Your bar: Holy Strike (ready, 0 mana), Lay on Hands (ready, 6 mana), Fireball (ready, 8 mana), Holy Wrath (ready, 7 mana), Killing Spree (ready, 6 mana).
Actions: walk <x,y> (stops when something wakes up or comes into view) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; leave
```

## Report

**Build:** Rogue 77, Pyromancer 77, Paladin 77. Bar: Holy Strike, Lay on Hands, Fireball, Holy Wrath, Killing Spree. Crooked Maul and armour/Health gear.
**Talents:** Paladin 15 (Mercy, Zealot, Beacon, Hallowed). Pyromancer 12 (Bigger Boom, Fire Eater, Firebrand). Rogue 0.

**Runs**
1. Druid version (wolf, Wildfire): dry by floor 15, fell on 25/36 to archers, harpies and wolves.
2. Rogue for Druid, Killing Spree for wolf: Cutthroat fixed mana. Fell on 36/36.
3. Holy Wrath for Wildfire: cleared, 7 potions spare (5 mana potions used).
4. Showground, Every Wolf: two of three ringleaders down by turn 37 at full Health. Ran out of calls.

No warm-up dungeon.

**Who worked:** Paladin kept me alive (free Holy Strike, overheal to Guard). Pyromancer killed: 5x5 Fireball deletes packs. Rogue's passive paid for it. Druid rode along.

**Without Priest:** fine. I missed Mend less than expected, and this was more fun.

**Pointless or unused:** Call Wolf; Shield Slam and Backstab never used.

**Confusing:** the Paladin tree has two talents called Heavy Shield (20% and 15%).

**Changes**
- Paladin: rename one Heavy Shield.
- Pyromancer: ease mana without a Rogue.
- Rogue: make its buttons as tempting as its passive.
- Druid: a sturdier wolf, or mana help. I barely tested it.

Journal written.

```text
{"success":true,"message":"Report delivered to your caller."}
```
