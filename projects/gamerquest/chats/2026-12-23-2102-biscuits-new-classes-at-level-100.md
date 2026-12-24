# Biscuit's new classes at level 100

Started 2026-12-23 21:02 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Read /tmp/claude-0/s/535855875800/scratchpad/prompts/hall-100.txt (one `cat`), then do exactly what it says. Keep going until you've had your fill or the calls run out, then write the journal entry and finish with the report it asks for. The report is your final message.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/prompts/hall-100.txt
```

```text
You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/home/user/gamerquest/tools/petgamer/trials/hall-100/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

There are three new classes, and two of them are your own ideas. You asked for a goose that can't die, only get offended, and a tavern cook who keeps you going, and the designer liked them enough to have them built. They wanted you to be one of the first to play them, and they said you could have the goose first. The third is a mapmaker who gets mana for exploring. All three are taught at the Guild Hall.

This is a one-off, on an older save of yours: level 100, with every class there is open and at or near level 100, and every quest ability already earned. Your ladder down the old well goes to floor 181, and your record's 235. Your real games are safe. In a dungeon, the screen tells you where your goose is and what it's busy with, where your stew pot is, and how many crosses are on your map.

- The goose first. Take it down the well before anything else, and let us know when you've grown attached to it, or gone off it.
- Read each class's page in the Training hall before you play it, and say what you make of it: what you'd want, what you'd skip, anything you had to read twice.
- Mixes to start with: down the old well, from the bottom of your ladder: Mage, Apothecary, Goose Herder. Rogue, Druid, Goose Herder. Paladin, Rogue, Publican. Necromancer, Esotericist, Publican. Paladin, Apothecary, Cartographer. Mage, Ranger, Cartographer. For the swap, once per new class is enough. Then take the goose to the Hollow Gate and throw it at the Patron, by hand. Set each one up as well as you can, bar, talents (resetting is free) and gear. If a run shows you a mistake, fix it and go again.
- For each one, `say` who did the work and who was along for the ride, going by the end card and Last run in the Training hall. Then swap the new class for whoever you'd normally have there and do the same place again. Did you miss it?
- Then get silly: all three new ones at once. Everything that summons, plus the goose. No attack on your bar at all. A Cartographer who runs from the stairs to the stairs and never fights if it can help it. And at least two of your own. Make up a few builds nobody sensible would play. If one falls on its face, that's fine, tell us how. If one turns out to be good, we really want to know.
- When something makes you laugh, or annoys you, `say` it right then.

Be straight with us, about the goose as well. If it isn't what you hoped for, say what's missing.

You have up to 85 calls and 32 runs. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 400 words: a line for each mix (classes, where, how it went with the new class and without it, who did the work), then each new class in a line or two (is it fun, does it earn its place, the ability and the talent you'd always take, the ones you'd never), then the best and the worst of the silly ones, then the one thing you'd change next for each of the three.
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
- `items`: what you have equipped, which slots are empty, and what you've found, with what each would change. `items bow` (or `items ring`) shows just those. A ▲ is what the game marks as better than what you've got on. `wear <item name>` equips something; add its level if two have the same name (`wear Old Leather Cap 54`).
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
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "notes; look"
```

```text
Call 1 of 85, run 0 of 32, about 0.0 hours played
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
- The Druid's a summoner now, and worth bringing if somebody's up front. Warrior, Priest, Druid cleared Cinderdeep first try at level 45. Paladin, Rogue, Druid got to floor 235 of the Delve. Pack Bond and Two by Two are the talents to aim for.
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
Millbrook | Biscuit | 227737 gold | Character level 100 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Guild Hall, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Chapterhouse, Library, Chapel, Barracks, Card den, Museum
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: hand in your 26 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 124 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 284 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "go Training hall; look"
```

```text
Call 2 of 85, run 0 of 32, about 0.0 hours played
Training hall | Character level 100 | 3 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Druid 100 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100 | Pyromancer 97 | Mage 100 | Priest 100 | Druid 100POINTS | slot 3 | Rogue 100POINTS | slot 1 | Paladin 100 | Necromancer 100 | Esotericist 98 | Ranger 100POINTS | slot 2 | Apothecary 99 | Cartographer 100 | Publican 100 | Goose Herder 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Rogue out | Rogue 100 | Max level | Gets in close, kills things and gets mana for it. Its critical hits pay from any distance, so it can keep a caster going too. It has nothing to heal or protect itself with, so bring a class that does, or kill fast enough that it doesn't matter. | Passive: Cutthroat gives you 4 mana when an enemy dies next to you, and dazes the others next to you for a turn (but not bosses). A dazed enemy isn't paying attention, so Backstab does double on it. Your critical hits give you 3 mana too, from any distance. | Stat growth | +4 weapon damage | +0.1% crit per level (+5.5% for y ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Druid 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 3 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100 [17] Priest 100 [18] Druid 100POINTS slot 3 [19] Rogue 100POINTS slot 1* [20] Paladin 100 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100POINTS slot 2 [24] Apothecary 99 [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100 [28] Take Rogue out
```

### 5

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 27; more"
```

```text
Call 3 of 85, run 0 of 32, about 0.0 hours played
...ou) | +1 mana | Backstab ON YOUR BAR 2 mana · no cooldown | Hit an adjacent enemy for 160% weapon damage, or double that if it isn't paying attention to you, which means asleep, stunned, Rooted or busy with one of your summons. | Damage 45–72 (160% of your weapon's 28–45) | Shadowstep 3 mana · 8 turn cooldown | Step behind an enemy up to 5 tiles away. It loses track of you until your next hit, so a Backstab does double damage. | Mark for Death 3 mana · 10 turn cooldown | Mark an enemy up to 7 tiles away for 8 turns. It takes 25% more damage from you, and if it dies while marked, Cutthroat counts it wherever it is. | Killing Spree 6 mana · 20 turn cooldown | For 8 turns, you hit 20% harder, Cutthroat counts every kill wherever it happens, and each kill brings Shadowstep back. | Execute 4 mana · no cooldown | Finish off an adjacent enemy below 30% Health, for 300% weapon damage. If it dies, you get the mana back. | Damage 84–135 (300% of your weapon's 28–45)
Training hall | Character level 100 | 3 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Druid 100 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100 | Pyromancer 97 | Mage 100 | Priest 100 | Druid 100POINTS | slot 3 | Rogue 100POINTS | slot 1 | Paladin 100 | Necromancer 100 | Esotericist 98 | Ranger 100POINTS | slot 2 | Apothecary 99 | Cartographer 100 | Publican 100 | Goose Herder 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Rogue | Ranger (18 points) | Druid (6 points) | Whoever you take out, their talent points come back to you to spend again. | Goose Herder 100 | Max level | Keeps enemies busy with a goose. An enemy that's busy isn't paying attention to you, which a Rogue will like. It has one attack and nothing to heal with, so bring it along for the goose. | Passive: You have a goose. Every 2 turns it nips the nearest enemy within 3 tiles for 10% of your weapon damage or your spell power, whichever's bigger, and that enemy loses its next turn to it. Bosses ignore it. Nothing can hurt i ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Druid 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 3 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100 [17] Priest 100 [18] Druid 100POINTS slot 3 [19] Rogue 100POINTS slot 1 [20] Paladin 100 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100POINTS slot 2 [24] Apothecary 99 [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100* [28] Rogue [29] Ranger (18 points) [30] Druid (6 points)
```

### 6

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 29; press 27; more; more"
```

```text
Call 4 of 85, run 0 of 32, about 0.0 hours played
Button 27 was "Goose Herder 100" when you last looked, and it's "Goose Herder 100POINTS slot 2" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 21 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Druid 100 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100 | Pyromancer 97 | Mage 100 | Priest 100 | Druid 100POINTS | slot 3 | Rogue 100POINTS | slot 1 | Paladin 100 | Necromancer 100 | Esotericist 98 | Ranger 100 | Apothecary 99 | Cartographer 100 | Publican 100 | Goose Herder 100POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Goose Herder out | Goose Herder 100 | Max level | Keeps enemies busy with a goose. An enemy that's busy isn't paying attention to you, which a Rogue will like. It has one attack and nothing to heal with, so bring it along for the goose. | Passive: You have a goose. Every 2 turns it nips the nearest enemy within 3 tiles for 10% of your weapon damage or your spell power, whichever's bigger, and that enemy loses its next turn to it. Bosses ignore it. Nothing can hurt it, though plenty of things will try. | Stat growth | +4 Health | +1 mana | +1 weapon damage | +1 spell power | Honk ON YOUR BAR 3 m ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Druid 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 21 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100 [17] Priest 100 [18] Druid 100POINTS slot 3 [19] Rogue 100POINTS slot 1 [20] Paladin 100 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 99 [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100POINTS slot 2* [28] Take Goose Herder out
```

### 7

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "more; more"
```

```text
Call 5 of 85, run 0 of 32, about 0.0 hours played
...ana · 10 turn cooldown | The goose has a go at everything within 4 tiles of you. They're busy with it for 2 turns. | The goose nips for 3 when it has a go by itself | Pinch ON YOUR BAR 3 mana · 8 turn cooldown | The goose gets hold of an enemy up to 5 tiles away and won't let go. It does half damage for 6 turns. This one works on bosses. | Bread ON YOUR BAR 2 mana · 8 turn cooldown | Throw bread at an enemy up to 5 tiles away. The goose goes for it, and everything within 3 tiles goes for the goose, for 3 turns. They end up in a nice tight group. | Throw Goose 5 mana · 8 turn cooldown | Throw the goose at an enemy up to 5 tiles away, for 200% of your weapon damage or your spell power, whichever's bigger. It's dazed for 2 turns. The goose is fine. | Damage 52–86 (200% of your weapon's 26–43) | The Rest of Them 10 mana · 35 turn cooldown | Your goose has friends. For 6 turns, the 4 enemies nearest you are busy with a goose each. Bosses still ignore them.
That was all of it.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Druid 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 21 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100 [17] Priest 100 [18] Druid 100POINTS slot 3 [19] Rogue 100POINTS slot 1 [20] Paladin 100 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 99 [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100POINTS slot 2* [28] Take Goose Herder out
```

### 8

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Goose page: clear and short, and I did not have to read anything twice. But the goose nips for 3? My weapon or spell power must be tiny with what I have on, I expected more at level 100.; press 16; look"
```

```text
Call 6 of 85, run 0 of 32, about 0.0 hours played
Noted.
Training hall | Character level 100 | 21 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Druid 100 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100 | Pyromancer 97 | Mage 100 | Priest 100 | Druid 100POINTS | slot 3 | Rogue 100POINTS | slot 1 | Paladin 100 | Necromancer 100 | Esotericist 98 | Ranger 100 | Apothecary 99 | Cartographer 100 | Publican 100 | Goose Herder 100POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Rogue | Goose Herder | Druid (6 points) | Whoever you take out, their talent points come back to you to spend again. | Mage 100 | Max level | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +3 spell power | +2 mana | Magic Missile Spell 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 4–6, plus your spell power | Arcane Blast  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Druid 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 21 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100* [17] Priest 100 [18] Druid 100POINTS slot 3 [19] Rogue 100POINTS slot 1 [20] Paladin 100 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 99 [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100POINTS slot 2 [28] Rogue [29] Goose Herder [30] Druid (6 points)
```

### 9

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 28; press Apothecary 99; press Druid (6 points); press Ability bar"
```

```text
Call 7 of 85, run 0 of 32, about 0.0 hours played
Training hall | Character level 100 | 27 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar 1 | Talents and builds 27 | Last run | Ability bar · 4 / 5 | 1 | Honk | 3 mp | ✕ | 2 | Salve | 4 mp | ✕ | 3 | Pinch | 3 mp | ✕ | 4 | Bread | 2 mp | ✕ | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Goose Herder | 1 Honk 3 mp | 3 Pinch 3 mp | 4 Bread 2 mp | + Throw Goose 5 mp | + The Rest of Them 10 mp | Apothecary | 2 Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing you've got makes mana, so you'll run dry. Catch Breath or Panacea would help. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Salve Apothecary | ↑ | ↓ | On | Honk Goose Herder | ↑ | ↓ | On | Pinch Goose Herder | ↑ | ↓ | On | Bread Goose Herde ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar 1* [11] Talents and builds 27 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] + Catch Breath 0 mp [20] + Power Strike 3 mp [21] + Magic Missile 3 mp [22] + Arcane Blast 7 mp [23] + Blink 4 mp [24] + Mana Shield 3 mp [25] + Starfall 14 mp [26] 1 Honk 3 mp [27] 3 Pinch 3 mp [28] 4 Bread 2 mp [29] + Throw Goose 5 mp [30] + The Rest of Them 10 mp [31] 2 Salve 4 mp [32] + Field Brew 6 mp [33] + Acid Flask 6 mp [34] + Panacea 8 mp [35] Sort it for me [36] ↓ (Salve) [37] On (Salve)* [38] ↑ (Honk) [39] ↓ (Honk) [40] On (Honk)* [41] ↑ (Pinch) [42] ↓ (Pinch) [43] On (Pinch)* [44] ↑ (Bread) [45] On (Bread)*
```

### 10

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 26; press 27; press + Arcane Blast 7 mp; press + Magic Missile 3 mp; press + Panacea 8 mp; press Talents and builds; more; more"
```

```text
Call 8 of 85, run 0 of 32, about 0.0 hours played
...r | ↑ | ↓ | On
That was all of it.
Training hall | Character level 100 | 27 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Goose Herder POINTS | Apothecary POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Goose Herder POINTS [17] Apothecary POINTS* [18] + (Herbalism) [19] + (Hardy) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] Build name [37] Save
```

### 11

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 15; more; press 16; more"
```

```text
Call 9 of 85, run 0 of 32, about 0.0 hours played
... Spend 9 more points above | Measured Dose | 0 / 3 | Panacea comes back 3 turns sooner per rank. | + | − | Iron Stomach | 0 / 3 | +1 armor per rank. | + | − | Bottled Mana | Milestone | Field Brew also makes a Mana Potion. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Cure-all | 0 / 3 | Panacea heals 5% more of your max Health per rank. | + | − | Wide Splash | 0 / 3 | Acid Flask comes back a turn sooner per rank. | + | − | Field Medic | Milestone | Salve costs no mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Vitality | 0 / 3 | +5 max Health per rank. | + | − | Distillation | 0 / 3 | Your potions do 10% more per rank. | + | − | Steady Pour | Milestone | Field Brew works twice a floor. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Apothecary level 100, and the Apothecary's capstone trial | Philosopher's Draught | Milestone | Capstone. Every potion you drink fills the other bar by the same share: Health Potions give mana, Mana Potions give Health. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts | Delete | PalRogRan | Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts |
... Delete | WarApoRan | Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts · Apothecary 3 pts | Delete | Save
Training hall | Character level 100 | 27 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Goose Herder POINTS | Apothecary POINTS | Goose Herder tree · 0 points | Tier 1 | Short Fuse | 0 / 3 | Honk comes back 1 turn sooner per rank. | + | − | Farm Living | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Firm Grip | 0 / 3 | Pinch lasts 2 turns longer per rank. | + | − | Quick Feet | 0 / 3 | +2% dodge chance per rank. | + | − | Shiny Things | Milestone | Every other floor, your goose turns up with something it found. Usually gold, sometimes a potion. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Beak | 0 / 3 | The goose's nip does 10% more of your weapon damage or your spell power per rank, whichever's bigger. | + | − | Packed Lunch | 0 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Goose Herder POINTS* [17] Apothecary POINTS [18] + (Short Fuse) [19] + (Farm Living) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] Build name [37] Save
```

### 12

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "more; key Escape; go Training hall; press Talents and builds; press 16; more"
```

```text
Call 10 of 85, run 0 of 32, about 0.0 hours played
... / 3 | +3 max mana per rank. | + | − | Two at a Time | Milestone | When the goose has a go by itself, it takes on two enemies instead of one. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Day-old Loaves | 0 / 3 | Bread goes 1 tile farther and comes back 1 turn sooner per rank. | + | − | Waxed Coat | 0 / 3 | +1 armor per rank. | + | − | No Respect | Milestone | Once a floor, the goose has a go at a boss as well. It loses 2 turns. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Good Arm | 0 / 3 | Throw Goose hits 20% harder per rank. | + | − | Farm Strong | 0 / 3 | +1 weapon damage and +1 spell power per rank. | + | − | Splash Landing | Milestone | Throw Goose dazes everything next to the enemy it hits too, for 1 turn. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Bad Influence | 0 / 3 | Enemies that are busy with a goose take 5% more damage from you per rank. | + | − | Keen Eye | 0 / 3 | +2% crit chance per rank. | + | − | Goose at Large | Milestone | The goose goes for anything within 6 tiles by itself, archers included, and its nip does twice as much. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Goose Herder's capstone trial | Deeply Offended | Milestone | Capstone. The goose doesn't like being ignored. Anything it isn't busy with takes 25% more damage from you, bosses included. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · 
...Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts | Delete | PalRogRan | Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts | Delete | WarApoRan | Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts · Apothecary 3 pts | Delete | Save
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Goose Herder POINTS* [17] Apothecary POINTS [18] + (Short Fuse) [19] + (Farm Living) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] Build name [37] Save
```

### 13

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Short Fuse); press + (Short Fuse); press + (Short Fuse); look"
```

```text
Call 11 of 85, run 0 of 32, about 0.0 hours played
Training hall | Character level 100 | 24 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Goose Herder POINTS | Apothecary POINTS | Goose Herder tree · 3 points Reset | Tier 1 | Short Fuse | 3 / 3 | Honk comes back 1 turn sooner per rank. (3 turns sooner total) | + | − | Farm Living | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Firm Grip | 0 / 3 | Pinch lasts 2 turns longer per rank. | + | − | Quick Feet | 0 / 3 | +2% dodge chance per rank. | + | − | Shiny Things | Yours | Every other floor, your goose turns up with something it found. Usually gold, sometimes a potion. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Sharp Beak | 0 / 3 | The goose's nip does 10% more of your weapon damage or your spell power per rank, whichever's bigger. | + | − | Packed Lunch | 0 /  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Goose Herder POINTS* [17] Apothecary POINTS [18] Reset [19] − (Short Fuse) [20] + (Farm Living) [21] + (Firm Grip) [22] + (Quick Feet) [23] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [24] Delete [25] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [26] Delete [27] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [28] Delete [29] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [30] Delete [31] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [32] Delete [33] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [34] Delete [35] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [36] Delete [37] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [38] Delete [39] Build name [40] Save
```

### 14

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press Reset; press + (Farm Living); press + (Farm Living); press + (Farm Living); press + (Quick Feet); press + (Quick Feet); press + (Quick Feet); press + (Sharp Beak); press + (Sharp Beak); press + (Sharp Beak); look; more"
```

```text
Call 12 of 85, run 0 of 32, about 0.0 hours played
...3 | +3 max mana per rank. | + | − | Two at a Time | Milestone | When the goose has a go by itself, it takes on two enemies instead of one. | Free once tier 3 opens. | Tier 4 | Spend 6 more points above | Day-old Loaves | 0 / 3 | Bread goes 1 tile farther and comes back 1 turn sooner per rank. | + | − | Waxed Coat | 0 / 3 | +1 armor per rank. | + | − | No Respect | Milestone | Once a floor, the goose has a go at a boss as well. It loses 2 turns. | Free once tier 4 opens. | Tier 5 | Spend 9 more points above | Good Arm | 0 / 3 | Throw Goose hits 20% harder per rank. | + | − | Farm Strong | 0 / 3 | +1 weapon damage and +1 spell power per rank. | + | − | Splash Landing | Milestone | Throw Goose dazes everything next to the enemy it hits too, for 1 turn. | Free once tier 5 opens. | Tier 6 | Spend 12 more points above | Bad Influence | 0 / 3 | Enemies that are busy with a goose take 5% more damage from you per rank. | + | − | Keen Eye | 0 / 3 | +2% crit chance per rank. | + | − | Goose at Large | Milestone | The goose goes for anything within 6 tiles by itself, archers included, and its nip does twice as much. | Free once tier 6 opens. | Tier 7 | Spend 15 more points above, and the Goose Herder's capstone trial | Deeply Offended | Milestone | Capstone. The goose doesn't like being ignored. Anything it isn't busy with takes 25% more damage from you, bosses included. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adve
Training hall | Character level 100 | 18 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Goose Herder POINTS | Apothecary POINTS | Goose Herder tree · 9 points Reset | Tier 1 | Short Fuse | 0 / 3 | Honk comes back 1 turn sooner per rank. | + | − | Farm Living | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Firm Grip | 0 / 3 | Pinch lasts 2 turns longer per rank. | + | − | Quick Feet | 3 / 3 | +2% dodge chance per rank. (+6% dodge chance total) | + | − | Shiny Things | Yours | Every other floor, your goose turns up with something it found. Usually gold, sometimes a potion. | Free once tier 2 opens. | Tier 3 | Sharp Beak | 3 / 3 | The goose's nip does 10% more of your weapon damage or your spell power per rank, whichever's bigger. (30% more total) | + | − | Packe ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Goose Herder POINTS* [17] Apothecary POINTS [18] Reset [19] + (Short Fuse) [20] + (Firm Grip) [21] − (Sharp Beak) [22] + (Packed Lunch) [23] + (Day-old Loaves) [24] + (Waxed Coat) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [32] Delete [33] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [34] Delete [35] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [36] Delete [37] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [38] Delete [39] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [40] Delete [41] Build name [42] Save
```

### 15

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Day-old Loaves); press + (Day-old Loaves); press + (Day-old Loaves); press + (Farm Strong); press + (Farm Strong); press + (Farm Strong); press + (Bad Influence); press + (Bad Influence); press + (Bad Influence); press Mage POINTS; look; more"
```

```text
Call 13 of 85, run 0 of 32, about 0.0 hours played
...d Lunch | 0 / 3 | +3 max mana per rank. | + | − | Two at a Time | Yours | When the goose has a go by itself, it takes on two enemies instead of one. | Free once tier 3 opens. | Tier 4 | Day-old Loaves | 0 / 3 | Bread goes 1 tile farther and comes back 1 turn sooner per rank. | + | − | Waxed Coat | 0 / 3 | +1 armor per rank. | + | − | No Respect | Yours | Once a floor, the goose has a go at a boss as well. It loses 2 turns. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above | Good Arm | 0 / 3 | Throw Goose hits 20% harder per rank. | + | − | Farm Strong | 0 / 3 | +1 weapon damage and +1 spell power per rank. | + | − | Splash Landing | Milestone | Throw Goose dazes everything next to the enemy it hits too, for 1 turn. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above | Bad Influence | 0 / 3 | Enemies that are busy with a goose take 5% more damage from you per rank. | + | − | Keen Eye | 0 / 3 | +2% crit chance per rank. | + | − | Goose at Large | Milestone | The goose goes for anything within 6 tiles by itself, archers included, and its nip does twice as much. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and the Goose Herder's capstone trial | Deeply Offended | Milestone | Capstone. The goose doesn't like being ignored. Anything it isn't busy with takes 25% more damage from you, bosses included. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 
Training hall | Character level 100 | 9 talent points to spend | 227737 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Goose Herder POINTS | Apothecary POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Goose Herder POINTS [17] Apothecary POINTS [18] + (Focus) [19] + (Deep Reserves) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] Build name [37] Save
```

### 16

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press Apothecary POINTS; press + (Herbalism); press + (Herbalism); press + (Herbalism); press Ability bar; key Escape; items"
```

```text
Call 14 of 85, run 0 of 32, about 0.0 hours played
ON YOU: [ring] Ashen Ring (rare, level 89, ring): +4% dodge, +21 Health, +4 spell power | [weapon] Winter Bow (rare, level 110, weapon): 17–34 damage, two-handed, Shoots anything in sight up to 5 tiles away, +25 Health, +5% crit chance | [chest] Martyr's Shroud (unique, level 110, chest): Once a turn, gain 17 Guard when you're hit without any, +46 Health, Healing is 10% stronger, +4 armor, Stitched from a saint's robes. It looks after whoever's inside it, whether they deserve it or not. | [helmet] Ram's Brow (unique, level 97, helmet): Your weapon hits do extra damage, 30% of your armor, +8 armor, +26 Health, Curled horns on a leather cap. Headbutting is optional, but encouraged. | [gloves] Gravedigger's Gloves (unique, level 94, gloves): 30% chance a weapon hit carries on into another enemy next to you, for half, +4 weapon damage, +19 Health, +2% crit chance, They're worn through at the knuckles. He dug a lot, and he argued more. | [amulet] Mire Mother's Locket (unique, level 98, amulet): Healing past full Health becomes Guard, up to 25% of your Health, Healing is 20% stronger, Potions do 20% more, +23 Health, There's a lock of hair inside. You don't want to know whose. | [boots] Cobbler's Last Hope (unique, level 96, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +7% dodge, +17 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Raven Ring (rare, level 96, ring): +4% dodge, +5 spell power, +23 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Ossuary Coat (unique, level 110, chest): Gain 21 Guard each time you kill something, +16 armor, +30 Health, Every plate is a shoulder blade. Every one of them belonged to someone stubborn. {if equipped: -16 Health, +12 armor, +12 % of a monster hit turned away} | ▲ Abbot's Censer (unique, level 105, amulet): +10 spell power, Healing is 15% stronger, +10 mana, +8 Health, It's still smoking, faintly. Better not to ask what's burning in there. {if equipped: -15 Health, +10 mana, +10 spell power} | ▲ Saint Ursel's Rod (unique, level 98, weapon): 3–5 damage, two-handed, Gain 15 Guard each time you kill something, +30% spell damage, +19 Health, +6 armor, +8 spell power, +2 mana each time you kill something, Saint Ursel believed in a good defence. Mostly other people's. {if equipped: -21.5 damage, -6 Health, +6 armor, +8 spell power, +10 % of a monster hit turned away} | ▲ Gloves of the Long Grudge (unique, level 96, gloves): Your hits do 40% more damage while you're under half Health, +4 weapon damage, +23 Health, +2% crit chance, They remember every hit you've taken, and they want a word about it. {if equipped: +4 Health} | Staff of Precision (magic, level 117, weapon): 3–5 damage, two-handed, +20% spell damage, +9 spell power, +2 mana each time you kill something, +5% crit chance {if equipped: -21.5 damage, -25 Health, +9 spell power} | Miser's Locket (unique, level 117, amulet): +57% gold found, +33% chance of magic or better gear, +22 Health, There's no picture inside, just a very small coin. He couldn't bear to part with that either. {if equipped: -1 Health} | Quiet Tome (rare, level 117, offhand): +10% spell damage, +4 spell power, +5% dodge, +5% crit chance, +8 mana {if equipped: -21.5 damage, -25 Health, +8 mana, +4 spell power} | Winter Ring (rare, level 116, ring): +5% crit chance, +11% XP earned {if equipped: -21 Health, -4 spell power} | Hand Axe of the Fox (magic, level 116, weapon): 13–35 damage, +5% dodge {if equipped: -1.5 damage, -25 Health} | Bitter Tome (rare, level 115, offhand): +10% spell damage, +4 spell power, +26 Health, +8 mana {if equipped: -21.5 damage, +1 Health, +8 mana, +4 spell power} | Widow's Short Sword (rare, level 115, weapon): 18–26 damage, +26 Health, +4 weapon damage {if equipped: +0.5 damage, +1 Health} | Leather Cap of the Scholar (magic, level 115, helmet): +13 Health, +11% XP earned {if equipped: -13 Health, -8 armor, -24 % of a monster hit turned away} | Leather Cap of the Fox (magic, level 114, helmet): +13 Health, +5% dodge {if equipped: -13 Health, -8 armor, -24 % of a monster hit turned away} | Boots of Vigor (magic, level 114, boots): +2% dodge, +26 Health {if equipped: +9 Health} | Boots of Fortune (magic, level 112, boots): +2% dodge, +32% chance of magic or better gear {if equipped: -17 Health} | Nameless Chain Shirt (rare, level 112, chest): +9 armor, +5 spell power, +26 Health, +5% dodge {if equipped: -20 Health, +5 armor, +5 spell power, +9 % of a monster hit turned away} | Ring of the Mind (magic, level 112, ring): +8 mana {if equipped: -21 Health, +8 mana, -4 spell power} | Gilded Gloves (magic, level 112, gloves): +2% crit chance, +32% gold found {if equipped: -4 damage, -19 Health} (and 482 more, lower level)
Millbrook | Biscuit | 227737 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Guild Hall, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: (same as before)
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 124 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 284 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 17

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "wear Saint Ursel's Rod; wear Abbot's Censer; enter delve 181; look"
```

```text
Call 15 of 85, run 1 of 32, about 0.0 hours played
You equip Saint Ursel's Rod (level 98) instead of Winter Bow. You have another Saint Ursel's Rod at level 97: say the level to pick that one.
You equip Abbot's Censer (level 105) instead of Mire Mother's Locket. You have another Abbot's Censer at level 95: say the level to pick that one.
Health 263 / 263 | Mana 43 / 43 | The Delve · floor 181, level 91 | Menu O
No enemies in sight.
Your goose is beside you.
Log: You climb down the ladder to floor 181. / You know where the stairs are.
Objectives: Objectives ▾ J | Level 91 down here | Next boss floor 185 | Next landing past floor 190 | Your deepest is floor 235
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Magic Missile 3 mp [12] 2 Salve 4 mp [13] 3 Panacea 8 mp [14] 4 Bread 2 mp [15] 5 Arcane Blast 7 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 18

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say The goose is beside me. Good. First date, down a well.; idle; look"
```

```text
Call 16 of 85, run 1 of 32, about 0.0 hours played
Noted.
You fell on floor 190 of the Delve (The Patron's Keeper got you), so the run is over: 225 kills in all.
You fell | Back to town | The Patron's Keeper got you | From floor 181 down to floor 190, which is level 95 | Your deepest is floor 235. | Kept 21,476 experience and 374 of 749 gold | Kept your best find: Nameless Ring | Lost everything else you found | One boss beaten, and the Health you had left: The Storm Warden on 185, 68% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 1 worth least for 48 gold. | What did the work | Damage Goose 58%, Magic Missile 35%, Your weapon 7% | Healing Potions 71%, Salve 27%, Stairs 1% | Mana Saint Ursel's Rod 75%, Potions 16%, Stairs 9% | Hits taken by you 34%, Goose 33%, Guard 33% | Hurt most by Patron's Keeper 48%, Vault Guardian 18%, Initiate 13% | Never used Panacea (not enough mana), Arcane Blast (not enough mana)
BUTTONS: [1] Back to town
```

### 19

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Ha. The goose did 58 percent of my damage and took a third of the hits, on a Mage. I brought it as decoration. Also Arcane Blast never fired for mana, my fault, no mana maker.; press Back to town; go Training hall; press Ability bar; press + Panacea 8 mp; press + Catch Breath 0 mp; key Escape; enter delve 181; idle"
```

```text
Call 17 of 85, run 1 of 32, about 0.0 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 228159 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Salve | 4 mp | ✕ | 3 | Panacea | 8 mp | ✕ | 4 | Bread | 2 mp | ✕ | 5 | Arcane Blast | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | 1 Magic Missile 3 mp | 5 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | 4 Bread 2 mp | + Throw Goose 5 mp | + The Rest of Them 10 mp | Apothecary | 2 Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | 3 Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Salve Apothecary | ↑ | ↓ | On | Panacea Apothecary | ↑ | ↓ | On | Magic Missile Mage | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Bread Goose Herder | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Magic Missile 3 mp [23] 5 Arcane Blast 7 mp [24] + Blink 4 mp [25] + Mana Shield 3 mp [26] + Starfall 14 mp [27] + Honk 3 mp [28] + Pinch 3 mp [29] 4 Bread 2 mp [30] + Throw Goose 5 mp [31] + The Rest of Them 10 mp [32] 2 Salve 4 mp [33] + Field Brew 6 mp [34] + Acid Flask 6 mp [35] 3 Panacea 8 mp [36] Sort it for me [37] ↓ (Salve) [38] On (Salve)* [39] ↑ (Panacea) [40] ↓ (Panacea) [41] On (Panacea)* [42] ↑ (Magic Missile) [43] ↓ (Magic Missile) [44] On (Magic Missile)* [45] ↑ (Arcane Blast) [46] ↓ (Arcane Blast) [47] On (Arcane Blast)* [48] ↑ (Bread) [49] On (Bread)*
```

### 20

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 35; press + Catch Breath 0 mp; press Last run; more; key Escape; enter delve 181; idle"
```

```text
Call 18 of 85, run 2 of 32, about 0.2 hours played
That was all of it.
You fell on floor 203 of the Delve (An Ash Cultist got you), so the run is over: 403 kills in all.
You fell | Back to town | An Ash Cultist got you | From floor 181 down to floor 203, which is level 102 | Your deepest is floor 235. | Kept 240,580 experience and 128 of 257 gold | Lost everything else you found since the last landing | Already up in the bucket: 1,768 gold and 15 items | 4 bosses beaten, and the Health you had left: The Mire Mother on 185, 76% · The Mire Mother on 190, 82% · The Bandit Captain on 195, 90% · The Forgemaster on 200, 23% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Word is there's a full purse on The Keeper of the Keys at the Showground. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 15 worth least for 683 gold. | Mire Mother's Locket | Crooked Greataxe | Borrowed Bow | Harvest Tome | Wayward Amulet | Patient Leather Cap | Staff of Vigor | Boots of the Mind | Leather Cap of the Fox | Maul of Precision | Boots of Precision | and 4 more | What did the work | Damage Goose 52%, Magic Missile 34%, Your weapon 13% | Healing Salve 52%, Potions 39%, Stairs 10% | Mana Saint Ursel's Rod 57%, Catch Breath 22%, Potions 11%, Stairs 9% | Hits taken by Goose 51%, Guard 25%, you 24% | Hurt most by F ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 21

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Floor 203 with a goose against 190 before I fixed my mana. It soaked half the hits. I am attached to it already. Now trying without it.; press Back to town; go Training hall; press Classes; press Paladin 100; press Goose Herder; press Ability bar; press + Holy Strike 3 mp; press + Holy Strike 4 mp; press Talents and builds; press Paladin POINTS; more"
```

```text
Call 19 of 85, run 2 of 32, about 0.2 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 230738 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Salve | 4 mp | ✕ | 3 | Catch Breath | 0 mp | ✕ | 4 | Bread | 2 mp | ✕ | 5 | Arcane Blast | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 3 Catch Breath 0 mp | + Power Strike 3 mp | Mage | 1 Magic Missile 3 mp | 5 Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | 4 Bread 2 mp | + Throw Goose 5 mp | + The Rest of Them 10 mp | Apothecary | 2 Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Salve Apothecary | ↑ | ↓ | On | Magic Missile Mage | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Bread Goose Herder | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 3 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Magic Missile 3 mp [23] 5 Arcane Blast 7 mp [24] + Blink 4 mp [25] + Mana Shield 3 mp [26] + Starfall 14 mp [27] + Honk 3 mp [28] + Pinch 3 mp [29] 4 Bread 2 mp [30] + Throw Goose 5 mp [31] + The Rest of Them 10 mp [32] 2 Salve 4 mp [33] + Field Brew 6 mp [34] + Acid Flask 6 mp [35] + Panacea 8 mp [36] Sort it for me [37] ↓ (Salve) [38] On (Salve)* [39] ↑ (Magic Missile) [40] ↓ (Magic Missile) [41] On (Magic Missile)* [42] ↑ (Arcane Blast) [43] ↓ (Arcane Blast) [44] On (Arcane Blast)* [45] ↑ (Bread) [46] ↓ (Bread) [47] On (Bread)* [48] ↑ (Catch Breath) [49] On (Catch Breath)*
```

### 22

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press Classes; press 20; look"
```

```text
Call 20 of 85, run 2 of 32, about 0.2 hours played
Button 20 was "3 Catch Breath 0 mp" when you last looked, and it's "Paladin 100" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 230738 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 100 | always | Warrior 100 | Pyromancer 97 | Mage 100 | slot 1 | Priest 100 | Druid 100 | Rogue 100 | Paladin 100 | Necromancer 100 | Esotericist 98 | Ranger 100 | Apothecary 99 | slot 3 | Cartographer 100 | Publican 100 | Goose Herder 100 | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Goose Herder out | Its talent points come back to you to spend again. | Goose Herder 100 | Max level | Keeps enemies busy with a goose. An enemy that's busy isn't paying attention to you, which a Rogue will like. It has one attack and nothing to heal with, so bring it along for the goose. | Passive: You have a goose. Every 2 turns it nips the nearest enemy within 3 tiles for 10% of your weapon damage or your spell power, whichever's bigger, and that enemy loses its next turn to it. Bosses ignore it. Nothing can hurt it, though plenty of things will try. | Stat growth | +4 Health | +1 mana | +1 weapon damage | +1 spell power | Honk 3 mana · 10 tu ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Last run [13] Adventurer 100 always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100 slot 1 [17] Priest 100 [18] Druid 100 [19] Rogue 100 [20] Paladin 100 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 99 slot 3 [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100 slot 2* [28] Take Goose Herder out
```

### 23

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 20; press Goose Herder; press Ability bar; look; press Talents and builds; press Paladin; look; more"
```

```text
Call 21 of 85, run 2 of 32, about 0.2 hours played
...rn cooldown | The goose has a go at everything within 4 tiles of you. They're busy with it for 2 turns. | The goose nips for 28 when it has a go by itself | Pinch 3 mana · 8 turn cooldown | The goose gets hold of an enemy up to 5 tiles away and won't let go. It does half damage for 6 turns. This one works on bosses. | Bread ON YOUR BAR 2 mana · 5 turn cooldown | Throw bread at an enemy up to 8 tiles away. The goose goes for it, and everything within 3 tiles goes for the goose, for 3 turns. They end up in a nice tight group. | Throw Goose 5 mana · 8 turn cooldown | Throw the goose at an enemy up to 5 tiles away, for 200% of your weapon damage or your spell power, whichever's bigger. It's dazed for 2 turns. The goose is fine. | Damage 119 (200% of your 35 spell power, +70% spell damage) | The Rest of Them 10 mana · 35 turn cooldown | Your goose has friends. For 6 turns, the 4 enemies nearest you are busy with a goose each. Bosses still ignore them.
Training hall | Character level 100 | 230738 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Talents · 0 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Rogue | Druid | Paladin | Put Goose Herder in a slot to spend points here. | Goose Herder tree · 0 points | Tier 1 | Short Fuse | 0 / 3 | Honk comes back 1 turn sooner per rank. | + | − | Farm Living | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Firm Grip | 0 / 3 | Pinch lasts 2 turns longer per rank. | + | − | Quick Feet | 0 / 3 | +2% dodge chance per rank. | + | − | Shiny Things | Milestone | Every other floor, your goose turns up with something it found. Usually gold, sometimes a potion. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Beak | 0 / 3 | The goose's nip does 10% more of your weapon damage or your spell power per rank, whichever's bigger. | + | − | Packed Lunch | 0 / 3 | +3 max mana per ran ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Last run [13] Reset all [14] Adventurer [15] Rogue [16] Druid [17] Paladin [18] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [19] Delete [20] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [21] Delete [22] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [23] Delete [24] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [25] Delete [26] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [27] Delete [28] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [29] Delete [30] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [31] Delete [32] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [33] Delete [34] Build name [35] Save
```

### 24

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Training hall: pressing the word Paladin in the talents tab loaded my saved Wild build instead of showing the Paladin tree. My fault for typing loosely, but it swapped two classes without asking.; press Classes; press Mage 100; press Rogue; press Apothecary 99; look"
```

```text
Call 22 of 85, run 2 of 32, about 0.2 hours played
Noted.
Training hall | Character level 100 | 230738 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 100 | always | Warrior 100 | Pyromancer 97 | Mage 100 | slot 1 | Priest 100 | Druid 100 | slot 2 | Rogue 100 | Paladin 100 | slot 3 | Necromancer 100 | Esotericist 98 | Ranger 100 | Apothecary 99 | Cartographer 100 | Publican 100 | Goose Herder 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Mage | Druid (18 points) | Paladin (9 points) | Whoever you take out, their talent points come back to you to spend again. | Apothecary 99 | 268,102 of 284,724 XP | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +5 Health · next point at level 100 | +2 mana | +1 spell power | Salve 4 mana · 6 turn cooldown | Heal 2 Health a turn for 5 turns. Your spell power adds to the total, spread over those turns. | Field Brew 6 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Last run [13] Adventurer 100 always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100 slot 1 [17] Priest 100 [18] Druid 100 slot 2 [19] Rogue 100 [20] Paladin 100 slot 3 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 99* [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100 [28] Mage [29] Druid (18 points) [30] Paladin (9 points)
```

### 25

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 29; press Talents and builds; press Paladin; look; more"
```

```text
Call 23 of 85, run 2 of 32, about 0.2 hours played
... mana · no cooldown | Once a floor, brew 1 Health Potion from what's lying around. It goes in your pack. | Acid Flask Spell 6 mana · 3 turn cooldown | Smashes on an enemy up to 5 tiles away. Everything in the 3x3 splash gets hit. | Damage 4–6, plus your spell power | Panacea 8 mana · 20 turn cooldown | Heal 30% of your max Health, plus your spell power, and get back 15% of your max mana.
Training hall | Character level 100 | 18 talent points to spend | 230738 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Apothecary 99 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar 3 | Talents and builds 18 | Last run | Talents · 18 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Apothecary POINTS | Paladin POINTS | Paladin tree · 9 points Reset | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (+15% healing tot ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Apothecary 99 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar 3 [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Apothecary POINTS [17] Paladin POINTS* [18] Reset [19] + (Fortitude) [20] + (Mercy) [21] + (Devotion) [22] − (Benevolence) [23] + (Heavy Shield) [24] + (Gleaming Shield) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [32] Delete [33] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [34] Delete [35] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [36] Delete [37] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [38] Delete [39] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [40] Delete [41] Build name [42] Save
```

### 26

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Devotion); press + (Devotion); press + (Devotion); press + (Heavy Shield); press + (Heavy Shield); press + (Heavy Shield); press Mage POINTS; press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press Apothecary POINTS; press + (Herbalism); press + (Herbalism); press + (Herbalism); press Ability bar; look"
```

```text
Call 24 of 85, run 2 of 32, about 0.2 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 100 | 3 talent points to spend | 230738 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Apothecary 99 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar 3 | Talents and builds 3 | Last run | Talents · 3 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Apothecary POINTS | Paladin POINTS | Mage tree · 6 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Y ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Apothecary 99 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar 3 [11] Talents and builds 3* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Apothecary POINTS [17] Paladin POINTS [18] Reset [19] + (Focus) [20] − (Arcane Mind) [21] + (Blastcraft) [22] + (Studious) [23] + (Long Blink) [24] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [25] Delete [26] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [27] Delete [28] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [29] Delete [30] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [31] Delete [32] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [33] Delete [34] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [35] Delete [36] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [37] Delete [38] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [39] Delete [40] Build name [41] Save
```

### 27

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press Apothecary POINTS; press + (Herbalism); press + (Herbalism); press + (Herbalism); press Ability bar; look"
```

```text
Call 25 of 85, run 2 of 32, about 0.2 hours played
Training hall | Character level 100 | 230738 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Apothecary 99 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar 3 | Talents and builds | Last run | Ability bar · 2 / 5 | 1 | Empty | 2 | Lay on Hands | 6 mp | ✕ | 3 | Empty | 4 | Empty | 5 | Holy Strike | 1 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 7 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Apothecary | + Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Paladin | 5 Holy Strike 1 mp | 2 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On | That opens a new tier, and Double Batch comes free with it: Field Brew makes 2 Health Potions.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Apothecary 99 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar 3* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] + Throw Rock 2 mp [16] + Bandage 3 mp [17] + Catch Breath 0 mp [18] + Power Strike 3 mp [19] + Magic Missile 3 mp [20] + Arcane Blast 7 mp [21] + Blink 4 mp [22] + Mana Shield 3 mp [23] + Starfall 14 mp [24] + Salve 4 mp [25] + Field Brew 6 mp [26] + Acid Flask 6 mp [27] + Panacea 8 mp [28] 5 Holy Strike 1 mp [29] 2 Lay on Hands 6 mp [30] + Shield Slam 4 mp [31] + Holy Wrath 7 mp [32] + Divine Shield 6 mp [33] Sort it for me [34] ↓ (Lay on Hands) [35] On (Lay on Hands)* [36] ↑ (Holy Strike) [37] On (Holy Strike)*
```

### 28

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 29; press + Salve 4 mp; press + Magic Missile 3 mp; press + Arcane Blast 7 mp; press + Catch Breath 0 mp; key Escape; enter delve 181; idle"
```

```text
Call 26 of 85, run 3 of 32, about 0.2 hours played
You fell on floor 190 of the Delve (A Vault Guardian got you), so the run is over: 268 kills in all.
You fell | Back to town | A Vault Guardian got you | From floor 181 down to floor 190, which is level 95 | Your deepest is floor 235. | Kept 37,618 experience and 383 of 766 gold | Kept your best find: Sturdy Tome | Lost everything else you found | One boss beaten, and the Health you had left: The Mire Mother on 185, 75% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 1 worth least for 43 gold. | What did the work | Damage Retribution 46%, Magic Missile 38%, Holy Strike 8%, Your weapon 8% | Healing Salve 56%, Potions 21%, Holy Strike 15%, Stairs 8% | Mana Saint Ursel's Rod 65%, Catch Breath 24%, Stairs 8%, Potions 4% | Hits taken by Guard 75%, you 25% | Hurt most by Vault Guardian 54%, Patron's Keeper 30%, Drowned 7% | Never used Arcane Blast (not enough mana)
BUTTONS: [1] Back to town
```

### 29

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Goose verdict after a swap: yes, I missed it. Paladin in its seat got me 190, goose got me 203, same Mage and Apothecary. Also the Paladin Retribution did 46 percent, so he worked too.; press Back to town; go Training hall; press Talents and builds; press Wild; press Classes; press Goose Herder 100; press Paladin (9 points); press Talents and builds; press + (Farm Living); press + (Farm Living); press + (Farm Living); press Ability bar; look"
```

```text
Call 27 of 85, run 3 of 32, about 0.2 hours played
Noted.
Training hall | Character level 100 | 6 talent points to spend | 231164 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Druid 100 | ✕ | Slot 3 | Goose Herder 100 | ✕ | Classes | Ability bar 2 | Talents and builds 6 | Last run | Ability bar · 3 / 5 | 1 | Call Wolf | 6 mp | ✕ | 2 | Empty | 3 | Grove Guardian | 12 mp | ✕ | 4 | Summon Crow | 4 mp | ✕ | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Druid | 4 Summon Crow 4 mp | + Entangle 3 mp | 1 Call Wolf 6 mp | + Thornskin 5 mp | 3 Grove Guardian 12 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | + Bread 2 mp | + Throw Goose 5 mp | + The Rest of Them 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing on your bar heals you. Bandage would. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Call Wolf Druid | ↑ | ↓ | On | Grove Guardian Druid | ↑ | ↓ | On | Summon Crow Druid | ↑ | ↓ | On | That opens a new tier,  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Druid 100 [6] ✕ [7] Slot 3 Goose Herder 100 [8] ✕ [9] Classes [10] Ability bar 2* [11] Talents and builds 6 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] + Throw Rock 2 mp [17] + Bandage 3 mp [18] + Catch Breath 0 mp [19] + Power Strike 3 mp [20] + Backstab 2 mp [21] + Shadowstep 3 mp [22] + Mark for Death 3 mp [23] + Killing Spree 6 mp [24] + Execute 4 mp [25] 4 Summon Crow 4 mp [26] + Entangle 3 mp [27] 1 Call Wolf 6 mp [28] + Thornskin 5 mp [29] 3 Grove Guardian 12 mp [30] + Honk 3 mp [31] + Pinch 3 mp [32] + Bread 2 mp [33] + Throw Goose 5 mp [34] + The Rest of Them 10 mp (greyed: Sort it for me) [35] ↓ (Call Wolf) [36] On (Call Wolf)* [37] ↑ (Grove Guardian) [38] ↓ (Grove Guardian) [39] On (Grove Guardian)* [40] ↑ (Summon Crow) [41] On (Summon Crow)*
```

### 30

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + Backstab 2 mp; press + Throw Goose 5 mp; press Talents and builds; press Goose Herder POINTS; press + (Quick Feet); press + (Quick Feet); press + (Quick Feet); press + (Sharp Beak); press + (Sharp Beak); press + (Sharp Beak); key Escape; wear Widow's Short Sword; wear Mire Mother's Locket; enter delve 181; idle"
```

```text
Call 28 of 85, run 4 of 32, about 0.4 hours played
You equip Widow's Short Sword (level 115) instead of Saint Ursel's Rod.
You equip Mire Mother's Locket (level 98) instead of Abbot's Censer. You have another Mire Mother's Locket at level 95 and 95 and 95: say the level to pick that one.
You fell on floor 223 of the Delve (A Rotwood Treant got you), so the run is over: 892 kills in all.
You fell | Back to town | A Rotwood Treant got you | From floor 181 down to floor 223, which is level 112 | Your deepest is floor 235. | Kept 1,172,795 experience and 101 of 202 gold | Kept your best find: Hand Axe of Precision | Lost everything else you found since the last landing | Already up in the bucket: 3,779 gold and 30 items | 8 bosses beaten, and the Health you had left after the closest ones: The Mire Mother on 200, 77% · The Patron's Keeper on 205, 65% · The Forgemaster on 215, 94% · The Patron on 220, 96% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 31 worth least for 1,468 gold. | Gloves of the Long Grudge | Gravel Choir | Winter Bow | Honest Staff | Storm Chain Shirt | Crooked Greataxe | Honest Ring | Proud Greataxe | Faithful Maul | Moonlit Leather Cap | Grim Jerkin | and 19 more | What did the work | Damage Crow 29%, Wolf 25%, Backstab 16%, Throw Goose 12%, Goose 10% | Healing Regrowth 44%, Potions 33%, Stairs 22% | Mana Kills 71%, Critical hits 20%, Stairs 6%, Potions 3% | Hits taken by Goose 43%, Wolf 30%, you 14%, Guard 10%, Grove Guardian 3% | Hurt ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 31

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Rogue, Druid, Goose got floor 223. Goose plus crows plus wolf soaked three quarters of the hits and the goose never loses health. This is silly good.; press Back to town; go Training hall; press Talents and builds; press PalRogRan; press Classes; press Publican 100; more"
```

```text
Call 29 of 85, run 4 of 32, about 0.4 hours played
Noted.
... most by Rotwood Treant 65%, Patron 14%, Patron's Keeper 5%
Training hall | Character level 100 | 236512 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 100 | always | Warrior 100 | Pyromancer 97 | Mage 100 | Priest 100 | Druid 100 | Rogue 100 | slot 1 | Paladin 100 | slot 3 | Necromancer 100 | Esotericist 98 | Ranger 100 | slot 2 | Apothecary 99 | Cartographer 100 | Publican 100 | Goose Herder 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Rogue | Ranger (18 points) | Paladin (9 points) | Whoever you take out, their talent points come back to you to spend again. | Publican 100 | Max level | Turns big hits into small ones you've got time to heal. It looks after your summons too, and it can clear the tab by making somebody else pay it. Hilde teaches it at the Guild Hall. | Passive: Half of every hit that gets past your Guard goes on the tab, and comes out of your Health over the next 5 turns instead. The tab can't kill you, but it'll leave you on 1. | Stat growth | +6 Health | +2 mana | +1 spell power | A Round 5 mana · 4 turn cooldown | Heal 10% of your ma ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Last run [13] Adventurer 100 always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100 [17] Priest 100 [18] Druid 100 [19] Rogue 100 slot 1 [20] Paladin 100 slot 3 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 slot 2 [24] Apothecary 99 [25] Cartographer 100 [26] Publican 100* [27] Goose Herder 100 [28] Rogue [29] Ranger (18 points) [30] Paladin (9 points)
```

### 32

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "more; press 29; press Ability bar; look"
```

### 33

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press Talents and builds; press Publican POINTS; more; more"
```

```text
Call 30 of 85, run 4 of 32, about 0.4 hours played
...x Health, plus your spell power. Every summon you've got is healed for the same. | Stew Pot 6 mana · 15 turn cooldown | Put a pot down where you stand for 8 turns. You and your summons heal 3% of your max Health a turn within 2 tiles of it, plus an eighth of your spell power. | Settle Up 4 mana · 12 turn cooldown | Clear the whole tab, and hit everything next to you for what was on it, plus your spell power. | Last Orders 8 mana · 20 turn cooldown | Heal 40% of your max Health, plus your spell power. For 3 turns after, you're a bit wobbly, so you hit 25% softer but dodge 15% more often. | Lock-in 10 mana · 35 turn cooldown | For 5 turns, everything that hits you goes on the tab in full, and nobody asks for any of it until you're done. | Loaded PalRogRan.
Training hall | Character level 100 | 18 talent points to spend | 236512 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Ability bar · 5 / 5 | 1 | A Round | 5 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Stew Pot | 6 mp | ✕ | 4 | Settle Up | 4 mp | ✕ | 5 | Holy Strike | 1 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Publican | 1 A Round 5 mp | 3 Stew Pot 6 mp | 4 Settle Up 4 mp | + Last Orders 8 mp | + Lock-in 10 mp | Paladin | 5 Holy Strike 1 mp | 2 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | ↑ | ↓ | On | A Round Publican | ↑ | ↓ | On | Stew Pot Publican | ↑ | ↓ | On | Settle Up Publican | ↑ | ↓ | On | Holy Strik ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 18 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Backstab 2 mp [23] + Shadowstep 3 mp [24] + Mark for Death 3 mp [25] + Killing Spree 6 mp [26] + Execute 4 mp [27] 1 A Round 5 mp [28] 3 Stew Pot 6 mp [29] 4 Settle Up 4 mp [30] + Last Orders 8 mp [31] + Lock-in 10 mp [32] 5 Holy Strike 1 mp [33] 2 Lay on Hands 6 mp [34] + Shield Slam 4 mp [35] + Holy Wrath 7 mp [36] + Divine Shield 6 mp [37] Sort it for me [38] ↓ (Lay on Hands) [39] On (Lay on Hands)* [40] ↑ (A Round) [41] ↓ (A Round) [42] On (A Round)* [43] ↑ (Stew Pot) [44] ↓ (Stew Pot) [45] On (Stew Pot)* [46] ↑ (Settle Up) [47] ↓ (Settle Up) [48] On (Settle Up)* [49] ↑ (Holy Strike) [50] On (Holy Strike)*
```

```text
Call 31 of 85, run 4 of 32, about 0.4 hours played
...e Paladin | ↑ | ↓ | On
That was all of it.
Training hall | Character level 100 | 18 talent points to spend | 236512 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Talents · 18 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Publican POINTS | Paladin POINTS | Publican tree · 0 points | Tier 1 | Generous Measures | 0 / 3 | A Round heals 2% more of your max Health per rank. | + | − | Barrel Chest | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Long Credit | 0 / 3 | The tab comes out of your Health over 1 more turn per rank. | + | − | Deep Cellar | 0 / 3 | +3 max mana per rank. | + | − | Hair of the Dog | Milestone | A Round knocks a quarter off the tab. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Bigger Pot | 0 / 3 | Stew Pot lasts 2 turns longer per rank. | + | − | Thick Apron | 0 / 3 | +1 armor per rank. | + | − | Bar Fight | Milestone | You hit 15% harder while there's an ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 18* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Publican POINTS* [17] Paladin POINTS [18] + (Generous Measures) [19] + (Barrel Chest) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] Build name [37] Save
```

### 34

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Generous Measures); press + (Generous Measures); press + (Generous Measures); press + (Barrel Chest); press + (Barrel Chest); press + (Barrel Chest); press + (Long Credit); press + (Long Credit); press + (Long Credit); press + (Bigger Pot); press + (Bigger Pot); press + (Bigger Pot); look; more"
```

```text
Call 32 of 85, run 4 of 32, about 0.4 hours played
...ything on the tab. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Firm but Fair | 0 / 3 | Settle Up comes back 2 turns sooner per rank. | + | − | House Recipe | 0 / 3 | +1 spell power per rank. | + | − | On the House | Milestone | The first potion you drink on each floor doesn't get used up. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | One for the Road | 0 / 3 | Last Orders heals 5% more of your max Health per rank. | + | − | Bedside Manner | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Boiling Over | Milestone | Enemies near the Stew Pot get scalded every turn, for as much as it heals you. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Another Round | 0 / 3 | A Round comes back 1 turn sooner per rank. | + | − | Sea Legs | 0 / 3 | +2% dodge chance per rank. | + | − | Well Fed | Milestone | The meals you've got on from the tavern do half as much again. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Publican's capstone trial | Bad Debt | Milestone | Capstone. When there are no enemies left in sight, whatever's still on the tab is forgotten. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adve
Training hall | Character level 100 | 6 talent points to spend | 236512 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Rogue POINTS | Publican POINTS | Paladin POINTS | Publican tree · 12 points Reset | Tier 1 | Generous Measures | 3 / 3 | A Round heals 2% more of your max Health per rank. (6% more of your max Health total) | + | − | Barrel Chest | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Long Credit | 3 / 3 | The tab comes out of your Health over 1 more turn per rank. (3 more turns total) | + | − | Deep Cellar | 0 / 3 | +3 max mana per rank. | + | − | Hair of the Dog | Yours | A Round knocks a quarter off the tab. | Free once tier 2 opens. | Tier 3 | Bigger Pot | 3 / 3 | Stew Pot lasts 2 turns longer per rank. (6 turns longer total) | + | − | Thick Apron | 0 / 3 | +1 armor per rank. | + | − | Bar Fight | Y ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Rogue POINTS [16] Publican POINTS* [17] Paladin POINTS [18] Reset [19] − (Generous Measures) [20] − (Barrel Chest) [21] − (Long Credit) [22] + (Deep Cellar) [23] − (Bigger Pot) [24] + (Thick Apron) [25] + (Firm but Fair) [26] + (House Recipe) [27] + (One for the Road) [28] + (Bedside Manner) [29] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [30] Delete [31] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [32] Delete [33] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [34] Delete [35] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [36] Delete [37] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [38] Delete [39] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [40] Delete [41] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [42] Delete [43] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [44] Delete [45] Build name [46] Save
```

### 35

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Bedside Manner); press + (Bedside Manner); press + (Bedside Manner); press + (Firm but Fair); press + (Firm but Fair); press + (Firm but Fair); press Ability bar; look; press 33; press + Backstab 2 mp; key Escape; enter delve 181; idle"
```

```text
Call 33 of 85, run 4 of 32, about 0.4 hours played
Button 33 was "Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma" when you last looked, and it's "2 Lay on Hands 6 mp" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 236512 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | A Round | 5 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Stew Pot | 6 mp | ✕ | 4 | Settle Up | 4 mp | ✕ | 5 | Holy Strike | 1 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Publican | 1 A Round 5 mp | 3 Stew Pot 6 mp | 4 Settle Up 4 mp | + Last Orders 8 mp | + Lock-in 10 mp | Paladin | 5 Holy Strike 1 mp | 2 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | ↑ | ↓ | On | A Round Publican | ↑ | ↓ | On | Stew Pot Publican | ↑ | ↓ | On | Settle Up Publican | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Backstab 2 mp [23] + Shadowstep 3 mp [24] + Mark for Death 3 mp [25] + Killing Spree 6 mp [26] + Execute 4 mp [27] 1 A Round 5 mp [28] 3 Stew Pot 6 mp [29] 4 Settle Up 4 mp [30] + Last Orders 8 mp [31] + Lock-in 10 mp [32] 5 Holy Strike 1 mp [33] 2 Lay on Hands 6 mp [34] + Shield Slam 4 mp [35] + Holy Wrath 7 mp [36] + Divine Shield 6 mp [37] Sort it for me [38] ↓ (Lay on Hands) [39] On (Lay on Hands)* [40] ↑ (A Round) [41] ↓ (A Round) [42] On (A Round)* [43] ↑ (Stew Pot) [44] ↓ (Stew Pot) [45] On (Stew Pot)* [46] ↑ (Settle Up) [47] ↓ (Settle Up) [48] On (Settle Up)* [49] ↑ (Holy Strike) [50] On (Holy Strike)*
```

### 36

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Publican page reads well. Settle Up and the tab took me one reread: tab is half of each hit, paid over 5 turns. Lock-in sounds like the one I would forget about.; press 33; press + Backstab 2 mp; key Escape; enter delve 181; idle"
```

```text
Call 34 of 85, run 5 of 32, about 0.6 hours played
Noted.
You fell on floor 219 of the Delve (A Rotwood Treant got you), so the run is over: 817 kills in all.
You fell | Back to town | A Rotwood Treant got you | From floor 181 down to floor 219, which is level 110 | Your deepest is floor 235. | Kept 734,561 experience and 336 of 673 gold | Kept your best find: Whisperstring | Lost everything else you found since the last landing | Already up in the bucket: 2,508 gold and 23 items | 7 bosses beaten, and the Health you had left after the closest ones: The Patron's Keeper on 185, 100% · The Hollow Abbot on 190, 100% · The Bandit Captain on 195, 100% · The Patron on 210, 99% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 24 worth least for 1,119 gold. | Miser's Locket | Hollow Mace | Wayward Gloves | Restless Boots | Solemn Ring | Iron Chain Shirt | Winter Buckler | Weathered Bow | Leather Cap of Vigor | Jerkin of Vigor | Amulet of Vigor | and 12 more | What did the work | Damage Holy Strike 77%, Retribution 13%, Backstab 5%, Your weapon 2%, Settle Up 2% | Healing Holy Strike 86%, A Round 5%, Stew Pot 4%, Potions 3%, Stairs 2% | Mana Kills 67%, Critical hits 25%, Potions 7%, Stairs 1% | Hits taken by Guard 79%, you 19%, Settle Up 2 ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 37

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Floor 219 but the Publican barely did anything: Holy Strike did 86 percent of the healing and the pot and round 9 between them. A tavern cook who keeps you going, riding on the Paladin.; press Back to town; go Training hall; press Talents and builds; press PalRogRan; key Escape; wear Winter Bow; enter delve 181; idle"
```

```text
Call 35 of 85, run 6 of 32, about 0.8 hours played
Noted.
You equip Winter Bow (level 112) instead of Widow's Short Sword. You have another Winter Bow at level 110: say the level to pick that one.
You fell on floor 221 of the Delve (A Sap Sprite got you), so the run is over: 797 kills in all.
You fell | Back to town | A Sap Sprite got you | From floor 181 down to floor 221, which is level 111 | Your deepest is floor 235. | Kept 828,534 experience | Already up in the bucket: 3,800 gold and 27 items | 8 bosses beaten, and the Health you had left after the closest ones: The Storm Warden on 185, 100% · The Fence on 190, 100% · The Forgemaster on 195, 100% · The Mire Mother on 220, 70% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 27 worth least for 1,291 gold. | Raven Greataxe | Weathered Bow | Wayward Mace | Storm Boots | Winter Jerkin | Patient Buckler | Bright Hand Axe | Borrowed Bow | Nameless Hand Axe | Bitter Mace | Dusk Mace | and 16 more | What did the work | Damage Aimed Shot 44%, Your weapon 30%, Holy Strike 12%, Volley 7%, Hound 5% | Healing Holy Strike 72%, Stairs 16%, Potions 9%, Lay on Hands 3% | Mana Critical hits 61%, Kills 28%, Stairs 7%, Potions 3% | Hits taken by Hound 50%, Guard 38%, you 12% | Hurt most by Mire Mother 30%, Gargoyle 18%, Drowned 16%
BUTTONS: [1] Back to town
```

### 38

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Without the Publican, Ranger got 221 against his 219. I did not miss him on that one.; press Back to town; go Training hall; press Classes; press Necromancer 100; press Rogue; press Esotericist 98; press Ranger (18 points); press Publican 100; press Paladin (9 points); press Ability bar; look"
```

```text
Call 36 of 85, run 6 of 32, about 0.8 hours played
Noted.
Training hall | Character level 100 | 27 talent points to spend | 245566 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Necromancer 100 | ✕ | Slot 2 | Esotericist 98 | ✕ | Slot 3 | Publican 100 | ✕ | Classes | Ability bar 2 | Talents and builds 27 | Last run | Ability bar · 3 / 5 | 1 | Perfect Recall | 6 mp | ✕ | 2 | Empty | 3 | A Round | 5 mp | ✕ | 4 | Stew Pot | 6 mp | ✕ | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Necromancer | + Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | + Bone Golem 12 mp | Esotericist | + Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | 1 Perfect Recall 6 mp | Publican | 3 A Round 5 mp | 4 Stew Pot 6 mp | + Settle Up 4 mp | + Last Orders 8 mp | + Lock-in 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Perfect Recall Esotericist | ↑ | ↓ | On | A Round Publican | ↑ | ↓ | On | Stew Pot Publican | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Necromancer 100 [4] ✕ [5] Slot 2 Esotericist 98 [6] ✕ [7] Slot 3 Publican 100 [8] ✕ [9] Classes [10] Ability bar 2* [11] Talents and builds 27 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] + Throw Rock 2 mp [17] + Bandage 3 mp [18] + Catch Breath 0 mp [19] + Power Strike 3 mp [20] + Raise Dead 4 mp [21] + Bone Spear 3 mp [22] + Corpse Explosion 4 mp [23] + Army of the Dead 10 mp [24] + Bone Golem 12 mp [25] + Recollection 2 mp [26] + Reprise 4 mp [27] + Litany 6 mp [28] + Forgotten Rite 10 mp [29] 1 Perfect Recall 6 mp [30] 3 A Round 5 mp [31] 4 Stew Pot 6 mp [32] + Settle Up 4 mp [33] + Last Orders 8 mp [34] + Lock-in 10 mp [35] Sort it for me [36] ↓ (Perfect Recall) [37] On (Perfect Recall)* [38] ↑ (A Round) [39] ↓ (A Round) [40] On (A Round)* [41] ↑ (Stew Pot) [42] On (Stew Pot)*
```

### 39

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 20; press + Corpse Explosion 4 mp; press + Reprise 4 mp; press Talents and builds; press Necromancer POINTS; more"
```

```text
Call 37 of 85, run 6 of 32, about 0.8 hours played
That was all of it.
Training hall | Character level 100 | 27 talent points to spend | 245566 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Necromancer 100 | ✕ | Slot 2 | Esotericist 98 | ✕ | Slot 3 | Publican 100 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Esotericist POINTS | Publican POINTS | Necromancer tree · 0 points | Tier 1 | Dark Pact | 0 / 3 | +1 spell power per rank. | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Sturdy Bones | 0 / 3 | Your Skeletons have 30% more Health per rank. | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Milestone | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Sharp Bones | 0 / 3 | Your Skeletons hit 20% harder per rank. | + | − | Splinter | 0 / 3 | Bone Spear does 1 more damage per rank. | + | − | Final Gift | Milestone | When one of your Skeleto ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Necromancer 100 [4] ✕ [5] Slot 2 Esotericist 98 [6] ✕ [7] Slot 3 Publican 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS* [16] Esotericist POINTS [17] Publican POINTS [18] + (Dark Pact) [19] + (Grave Dust) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] Build name [37] Save
```

### 40

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Dark Pact); press + (Dark Pact); press + (Dark Pact); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sharp Bones); press + (Sharp Bones); press + (Sharp Bones); press Publican POINTS; press + (Barrel Chest); press + (Barrel Chest); press + (Barrel Chest); press + (Long Credit); press + (Long Credit); press + (Long Credit)"
```

```text
Call 38 of 85, run 6 of 32, about 0.8 hours played
Training hall | Character level 100 | 12 talent points to spend | 245566 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Necromancer 100 | ✕ | Slot 2 | Esotericist 98 | ✕ | Slot 3 | Publican 100 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Esotericist POINTS | Publican POINTS | Publican tree · 6 points Reset | Tier 1 | Generous Measures | 0 / 3 | A Round heals 2% more of your max Health per rank. | + | − | Barrel Chest | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Long Credit | 3 / 3 | The tab comes out of your Health over 1 more turn per rank. (3 more turns total) | + | − | Deep Cellar | 0 / 3 | +3 max mana per rank. | + | − | Hair of the Dog | Yours | A Round knocks a quarter off the tab. | Free once tier 2 opens. | Tier 3 | Bigger Pot | 0 / 3 | Stew Pot lasts 2 turns longer per rank. | + | − | Thick Apron | 0 / 3 | +1 armor per rank. | + | − | Bar Fight | Yours | You hit 15% harder while there ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Necromancer 100 [4] ✕ [5] Slot 2 Esotericist 98 [6] ✕ [7] Slot 3 Publican 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS [16] Esotericist POINTS [17] Publican POINTS* [18] Reset [19] + (Generous Measures) [20] − (Long Credit) [21] + (Deep Cellar) [22] + (Bigger Pot) [23] + (Thick Apron) [24] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [25] Delete [26] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [27] Delete [28] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [29] Delete [30] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [31] Delete [32] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [33] Delete [34] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [35] Delete [36] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [37] Delete [38] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [39] Delete [40] Build name [41] Save
```

### 41

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Generous Measures); press + (Generous Measures); press + (Generous Measures); press + (Bigger Pot); press + (Bigger Pot); press + (Bigger Pot); press + (Bedside Manner); press + (Bedside Manner); press + (Bedside Manner); press Necromancer POINTS; press + (Soul Harvest); press + (Soul Harvest); press + (Soul Harvest); key Escape; wear Saint Ursel's Rod 98; enter delve 181"
```

### 42

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "wear Abbot's Censer 105; idle"
```

```text
Call 39 of 85, run 7 of 32, about 0.8 hours played
You equip Saint Ursel's Rod (level 98) instead of Winter Bow.
Health 275 / 275 | Mana 24 / 24 | The Delve · floor 181, level 91 | Menu O
No enemies in sight.
Log: You climb down the ladder to floor 181. / You know where the stairs are.
Objectives: Objectives ▾ J | Level 91 down here | Next boss floor 185 | Next landing past floor 190 | Your deepest is floor 235
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Perfect Recall 6 mp [12] 2 Corpse Explosion 4 mp [13] 3 A Round 5 mp [14] 4 Stew Pot 6 mp [15] 5 Raise Dead 4 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

```text
Call 40 of 85, run 7 of 32, about 0.8 hours played
You have no "Abbot's Censer 105" to equip.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 275 / 275 | Mana 24 / 24 | The Delve · floor 181, level 91 | Menu O
No enemies in sight.
Log: You climb down the ladder to floor 181. / You know where the stairs are.
Objectives: Objectives ▾ J | Level 91 down here | Next boss floor 185 | Next landing past floor 190 | Your deepest is floor 235
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Perfect Recall 6 mp [12] 2 Corpse Explosion 4 mp [13] 3 A Round 5 mp [14] 4 Stew Pot 6 mp [15] 5 Raise Dead 4 mp [16] H 3 [17] M 0 [18] T 1 [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 43

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "idle"
```

```text
Call 41 of 85, run 7 of 32, about 0.9 hours played
You fell on floor 184 of the Delve (A Siege Archer got you), so the run is over: 44 kills in all.
You fell | Back to town | A Siege Archer got you | From floor 181 down to floor 184, which is level 92 | Your deepest is floor 235. | Kept 1,075 experience and 100 of 201 gold | Kept your best find: Ring of Precision | Lost everything else you found | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 1 worth least for 41 gold. | What did the work | Damage Skeleton 47%, Your weapon 45%, Corpse Explosion 8% | Healing Potions 54%, A Round 25%, Stairs 10%, Kills 10%, Corpse Explosion 1% | Mana Saint Ursel's Rod 51%, Not repeating yourself 25%, Potions 17%, Stairs 7% | Hits taken by Guard 58%, you 41% | Hurt most by Your tab 44%, Fallen Knight 30%, Siege Archer 20% | Never used Stew Pot (not enough mana)
BUTTONS: [1] Back to town
```

### 44

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say 24 mana on a Necromancer, Esotericist, Publican. Fell on floor 184 and my own tab was the biggest thing hurting me, 44 percent. My mistake on mana, fixing it.; press Back to town; go Training hall; press Ability bar; press ✕; press + Catch Breath 0 mp; press Talents and builds; press Necromancer POINTS; press − (Soul Harvest); press − (Soul Harvest); press − (Soul Harvest); press + (Grave Dust); press + (Grave Dust); press + (Grave Dust); key Escape; enter delve 181; idle"
```

```text
Call 42 of 85, run 7 of 32, about 0.9 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 100 | 12 talent points to spend | 245707 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Esotericist 98 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 12 | Last run | Talents · 12 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Esotericist POINTS | Publican POINTS | Esotericist tree · 0 points | Tier 1 | Studious | 0 / 3 | +3 max mana per rank. | + | − | Obscure Lore | 0 / 3 | +1 spell power per rank. | + | − | Tier 2 | Spend 3 more points above | Insight | 0 / 3 | Fresh Mind gives 1 more mana per rank. | + | − | Long Recall | 0 / 3 | Recollection can build up 2 more damage per rank. | + | − | Flow | Milestone | A fresh ability with a cooldown comes back 1 turn sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Palimpsest | 0 / 3 | Reprise comes back 2 turns sooner per rank. | + | − | Refrain | 0 / 3 | Reprise comes back 1 turn sooner per rank. | + | − | Encore | Milestone | Reprise co ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Esotericist 98 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Classes [8] Ability bar 1 [9] Talents and builds 12* [10] Last run [11] Reset all [12] Adventurer POINTS [13] Esotericist POINTS* [14] Publican POINTS [15] + (Studious) [16] + (Obscure Lore) [17] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [18] Delete [19] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [20] Delete [21] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [22] Delete [23] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [24] Delete [25] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [26] Delete [27] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [28] Delete [29] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [30] Delete [31] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [32] Delete [33] Build name [34] Save
```

### 45

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Studious); press + (Studious); press + (Studious); press Classes; press Necromancer 100; look"
```

```text
Call 43 of 85, run 7 of 32, about 0.9 hours played
Training hall | Character level 100 | 9 talent points to spend | 245707 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Esotericist 98 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 9 | Last run | Classes | Adventurer 100POINTS3 FOR YOUR BAR | always | Warrior 100 | Pyromancer 97 | Mage 100 | Priest 100 | Druid 100 | Rogue 100 | Paladin 100 | Necromancer 100 | Esotericist 98POINTS4 FOR YOUR BAR | slot 1 | Ranger 100 | Apothecary 99 | Cartographer 100 | Publican 100POINTS3 FOR YOUR BAR | slot 2 | Goose Herder 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Necromancer in slot 3 | Necromancer 100 | Max level | Turns every fight into a bigger one, on your side. Needs things to die first, so bring a class that kills them. | Passive: Enemies that die within 4 tiles of you leave a corpse for 15 turns, for your abilities to raise or blow up. | Stat growth | +2 spell power | +3 mana | Raise Dead 4 mana · no cooldown | Raise a Skeleton from a corpse up to 5 tiles away. It fights beside you for 20 turns, or until it dies. You can have 2 at once; raising another lets the oldest go. | Bone Spear Spe ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Esotericist 98 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 9 [10] Last run [11] Adventurer 100POINTS3 FOR YOUR BAR always [12] Warrior 100 [13] Pyromancer 97 [14] Mage 100 [15] Priest 100 [16] Druid 100 [17] Rogue 100 [18] Paladin 100 [19] Necromancer 100* [20] Esotericist 98POINTS4 FOR YOUR BAR slot 1 [21] Ranger 100 [22] Apothecary 99 [23] Cartographer 100 [24] Publican 100POINTS3 FOR YOUR BAR slot 2 [25] Goose Herder 100 [26] Put Necromancer in slot 3
```

### 46

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 26; press Ability bar; look"
```

```text
Call 44 of 85, run 7 of 32, about 0.9 hours played
Training hall | Character level 100 | 9 talent points to spend | 245707 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Esotericist 98 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Necromancer 100 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Ability bar · 5 / 5 | 1 | Perfect Recall | 6 mp | ✕ | 2 | Raise Dead | 4 mp | ✕ | 3 | A Round | 5 mp | ✕ | 4 | Stew Pot | 6 mp | ✕ | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Esotericist | + Recollection 2 mp | + Reprise 4 mp | + Litany 6 mp | + Forgotten Rite 10 mp | 1 Perfect Recall 6 mp | Publican | 3 A Round 5 mp | 4 Stew Pot 6 mp | + Settle Up 4 mp | + Last Orders 8 mp | + Lock-in 10 mp | Necromancer | 2 Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | + Bone Golem 12 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Raise Dead Necromancer | ↑ | ↓ | On | Perfect Recall Esotericist | ↑ | ↓ | On | A Round Publican | ↑ | ↓ | On | Ste ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Esotericist 98 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Slot 3 Necromancer 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 9 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 5 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Recollection 2 mp [23] + Reprise 4 mp [24] + Litany 6 mp [25] + Forgotten Rite 10 mp [26] 1 Perfect Recall 6 mp [27] 3 A Round 5 mp [28] 4 Stew Pot 6 mp [29] + Settle Up 4 mp [30] + Last Orders 8 mp [31] + Lock-in 10 mp [32] 2 Raise Dead 4 mp [33] + Bone Spear 3 mp [34] + Corpse Explosion 4 mp [35] + Army of the Dead 10 mp [36] + Bone Golem 12 mp [37] Sort it for me [38] ↓ (Raise Dead) [39] On (Raise Dead)* [40] ↑ (Perfect Recall) [41] ↓ (Perfect Recall) [42] On (Perfect Recall)* [43] ↑ (A Round) [44] ↓ (A Round) [45] On (A Round)* [46] ↑ (Stew Pot) [47] ↓ (Stew Pot) [48] On (Stew Pot)* [49] ↑ (Catch Breath) [50] On (Catch Breath)*
```

### 47

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 17; press + Recollection 2 mp; press Talents and builds; press Necromancer POINTS; press + (Grave Dust); press + (Grave Dust); press + (Grave Dust); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sturdy Bones); press + (Sharp Bones); press + (Sharp Bones); press + (Sharp Bones); key Escape; enter delve 181; idle"
```

```text
Call 45 of 85, run 8 of 32, about 0.9 hours played
You fell on floor 181 of the Delve (An Animated Armor got you), so the run is over: 5 kills in all.
You fell | Back to town | An Animated Armor got you | On floor 181, which is level 91 | Your deepest is floor 235. | Kept 1,096 experience and 34 of 69 gold | Kept your best find: Chain Shirt of the Fox | Lost everything else you found | The ladder could go down to floor 200, once you've got what Tobin needs for it. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 1 worth least for 41 gold. | What did the work | Damage Your weapon 50%, Recollection 48%, Stew Pot 2% | Healing Potions 82%, Stew Pot 18% | Mana Not repeating yourself 76%, Saint Ursel's Rod 24% | Hits taken by Guard 63%, you 37% | Hurt most by Animated Armor 53%, Your tab 47% | Never used Raise Dead (not enough mana), A Round (not enough mana)
BUTTONS: [1] Back to town
```

### 48

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Five kills and dead on floor 181, the first floor. Plate armour, a stick, and 24 mana. That is the worst this party could be, so changing the bar and jewellery.; press Back to town; wear Abbot's Censer; go Training hall; press Ability bar; press 16; press + Catch Breath 0 mp; key Escape; enter delve 181; idle"
```

```text
Call 46 of 85, run 9 of 32, about 0.9 hours played
Noted.
You equip Abbot's Censer (level 105) instead of Mire Mother's Locket. You have another Abbot's Censer at level 95: say the level to pick that one.
You fell on floor 195 of the Delve (A Vault Guardian got you), so the run is over: 332 kills in all.
You fell | Back to town | A Vault Guardian got you | From floor 181 down to floor 195, which is level 98 | Your deepest is floor 235. | Kept 156,558 experience and 201 of 403 gold | Kept your best find: Restless Staff | Lost everything else you found since the last landing | Already up in the bucket: 806 gold and 7 items | 2 bosses beaten, and the Health you had left: The Patron on 185, 95% · The Patron on 190, 87% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 8 worth least for 357 gold. | Boots of Vigor | Amulet of Embers | Gloves | Stubborn Gloves | Hand Axe of Vigor | Boots of Vigor | Leather Cap of the Fox | What did the work | Damage Recollection 70%, Skeleton 29%, Your weapon 2% | Healing Potions 59%, A Round 32%, Stairs 8% | Mana Saint Ursel's Rod 42%, Not repeating yourself 41%, Catch Breath 13%, Stairs 3% | Hits taken by Guard 43%, you 36%, Skeleton 21%, A Round 1% | Hurt most by Your tab 46%, Vault Guardian 45%, Antlered Stag 4%
BUTTONS: [1] Back to town
```

### 49

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Third mix after fixing mana reached 195, with Recollection doing 70 percent. The pot never got lit and the tab itself was the thing hurting me most.; press Back to town; go Training hall; press Talents and builds; press WarApoRan; press Classes; press Paladin 100; press Warrior (6 points); press Cartographer 100; press Ranger (18 points); more"
```

```text
Call 47 of 85, run 9 of 32, about 0.9 hours played
Noted.
That was all of it.
Training hall | Character level 100 | 24 talent points to spend | 247146 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Cartographer 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100 | Pyromancer 97 | Mage 100 | Priest 100 | Druid 100 | Rogue 100 | Paladin 100POINTS | slot 1 | Necromancer 100 | Esotericist 98 | Ranger 100 | Apothecary 99POINTS | slot 3 | Cartographer 100POINTS | slot 2 | Publican 100 | Goose Herder 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Cartographer out | Cartographer 100 | Max level | Makes mana out of places you haven't been, so it's never short on the way somewhere. It gets nothing for standing still, and a long fight with a boss will dry it up. You learn it at the Guild Hall, not in a dungeon. | Passive: Uncharted gives you 2 mana for every 30 tiles you see for the first time. | Stat growth | +4 Health | +1 mana | +2 weapon damage | +1 spell power | Here Be Monsters ON YOUR BAR 3 mana · 4 turn cooldown | Hit an enemy up to 6 tiles away for 150% of your weapon damage or your spell power, whichever's bigger. Then it ta ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Cartographer 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 24 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100 [17] Priest 100 [18] Druid 100 [19] Rogue 100 [20] Paladin 100POINTS slot 1 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 99POINTS slot 3 [25] Cartographer 100POINTS slot 2* [26] Publican 100 [27] Goose Herder 100 [28] Take Cartographer out
```

### 50

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "more"
```

```text
Call 48 of 85, run 9 of 32, about 0.9 hours played
...kes 15% more damage from you for 4 turns. | Damage 61 (150% of your 30 spell power, +35% spell damage) | Survey ON YOUR BAR 0 mana · 25 turn cooldown | Sketch in everything within 12 tiles, through the walls. It pays out as if you'd walked there. You won't see what's living in it. | Shortcut ON YOUR BAR 3 mana · 12 turn cooldown | Pick a direction and go up to 8 steps that way in one turn, around corners and past enemies, over any ground that's on your map. | Know the Ground ON YOUR BAR 5 mana · 15 turn cooldown | For 5 turns, you dodge 20% more often and take two steps a turn. | X Marks the Spot 0 mana · no cooldown | Once a floor, work out where something's buried and mark it on your map. Dig it up for gold, 25% of your max mana, and sometimes a piece of gear.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Cartographer 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 24 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100 [17] Priest 100 [18] Druid 100 [19] Rogue 100 [20] Paladin 100POINTS slot 1 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 99POINTS slot 3 [25] Cartographer 100POINTS slot 2* [26] Publican 100 [27] Goose Herder 100 [28] Take Cartographer out
```

### 51

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Cartographer page: readable. I would want Here Be Monsters and X Marks. Survey costing 0 and paying mana sounds good, Shortcut I will probably never press on idle.; press Talents and builds; press Cartographer POINTS; more; press Ability bar; look"
```

```text
Call 49 of 85, run 9 of 32, about 0.9 hours played
Noted.
...kes 15% more damage from you for 4 turns. | Damage 61 (150% of your 30 spell power, +35% spell damage) | Survey ON YOUR BAR 0 mana · 25 turn cooldown | Sketch in everything within 12 tiles, through the walls. It pays out as if you'd walked there. You won't see what's living in it. | Shortcut ON YOUR BAR 3 mana · 12 turn cooldown | Pick a direction and go up to 8 steps that way in one turn, around corners and past enemies, over any ground that's on your map. | Know the Ground ON YOUR BAR 5 mana · 15 turn cooldown | For 5 turns, you dodge 20% more often and take two steps a turn. | X Marks the Spot 0 mana · no cooldown | Once a floor, work out where something's buried and mark it on your map. Dig it up for gold, 25% of your max mana, and sometimes a piece of gear.
Training hall | Character level 100 | 24 talent points to spend | 247146 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Cartographer 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Ability bar · 5 / 5 | 1 | Survey | 0 mp | ✕ | 2 | Holy Strike | 3 mp | ✕ | 3 | Shortcut | 3 mp | ✕ | 4 | Know the Ground | 5 mp | ✕ | 5 | Here Be Monsters | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 2 Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Cartographer | 5 Here Be Monsters 3 mp | 1 Survey 0 mp | 3 Shortcut 3 mp | 4 Know the Ground 5 mp | + X Marks the Spot 0 mp | Apothecary | + Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Know the Ground Cartographer | ↑ | ↓ | On | Survey Cartographer | ↑ | ↓ | On | Here Be Monsters Cartographer | ↑ | ↓ | On | Holy St ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Cartographer 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 24 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 2 Holy Strike 3 mp [23] + Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] + Holy Wrath 7 mp [26] + Divine Shield 6 mp [27] 5 Here Be Monsters 3 mp [28] 1 Survey 0 mp [29] 3 Shortcut 3 mp [30] 4 Know the Ground 5 mp [31] + X Marks the Spot 0 mp [32] + Salve 4 mp [33] + Field Brew 6 mp [34] + Acid Flask 6 mp [35] + Panacea 8 mp [36] Sort it for me [37] ↓ (Know the Ground) [38] On (Know the Ground)* [39] ↑ (Survey) [40] ↓ (Survey) [41] On (Survey)* [42] ↑ (Here Be Monsters) [43] ↓ (Here Be Monsters) [44] On (Here Be Monsters)* [45] ↑ (Holy Strike) [46] On (Holy Strike)*
```

### 52

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 15; press 16; press + X Marks the Spot 0 mp; press + Salve 4 mp; press Talents and builds; press Paladin POINTS; press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Cartographer POINTS"
```

### 53

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "look; more"
```

```text
Call 50 of 85, run 9 of 32, about 0.9 hours played
Training hall | Character level 100 | 15 talent points to spend | 247146 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Cartographer 100 | ✕ | Slot 3 | Apothecary 99 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Cartographer POINTS | Apothecary POINTS | Cartographer tree · 0 points | Tier 1 | Fine Grid | 0 / 3 | Uncharted pays out 2 tiles sooner per rank. | + | − | Good Boots | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Red Ink | 0 / 3 | Here Be Monsters hits 10% harder per rank. | + | − | Deep Satchel | 0 / 3 | +3 max mana per rank. | + | − | Fresh Air | Milestone | Uncharted heals you too, for 1% of your max Health each time it pays out. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Quick Sketch | 0 / 3 | Survey comes back 3 turns sooner per rank. | + | − | Sidestep | 0 / 3 | +2% dodge chance per rank. | + | − | True North | Milestone | Survey rea ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Cartographer 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Cartographer POINTS* [17] Apothecary POINTS [18] + (Fine Grid) [19] + (Good Boots) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] Build name [37] Save
```

```text
Call 51 of 85, run 9 of 32, about 0.9 hours played
...ches 4 tiles farther and doesn't take a turn. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Danger Areas | 0 / 3 | Enemies hit by Here Be Monsters take 5% more damage from you per rank. | + | − | Steady Hand | 0 / 3 | +1 weapon damage and +1 spell power per rank. | + | − | High Ground | Milestone | While you Know the Ground, you hit 25% harder. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Long Strides | 0 / 3 | Shortcut goes 1 step farther and comes back 1 turn sooner per rank. | + | − | Oilskins | 0 / 3 | +1 armor per rank. | + | − | No Detours | Milestone | Shortcut doesn't take a turn. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Local Knowledge | 0 / 3 | Know the Ground lasts 1 turn longer per rank. | + | − | Practised Eye | 0 / 3 | +2% crit chance per rank. | + | − | First Draft | Milestone | The first two abilities you use on each floor cost no mana. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Cartographer's capstone trial | Finished Map | Milestone | Capstone. Once you've seen three quarters of a floor, your mana fills up, and everything on that floor takes 20% more damage from you. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Cartographer 100 [6] ✕ [7] Slot 3 Apothecary 99 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Cartographer POINTS* [17] Apothecary POINTS [18] + (Fine Grid) [19] + (Good Boots) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] Build name [37] Save
```

### 54

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + (Fine Grid); press + (Fine Grid); press + (Fine Grid); press + (Red Ink); press + (Red Ink); press + (Red Ink); press + (Quick Sketch); press + (Quick Sketch); press + (Quick Sketch); press + (Danger Areas); press + (Danger Areas); press + (Danger Areas); press + (Steady Hand); press + (Steady Hand); press + (Steady Hand); key Escape"
```

### 55

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "wear Winter Bow; wear Mire Mother's Locket; enter delve 181; idle"
```

```text
Call 52 of 85, run 9 of 32, about 0.9 hours played
Millbrook | Biscuit | 247146 gold | Character level 100 | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Guild Hall, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: hand in your 26 finished jobs at the job board. Then equip the better gear in your cottage (2 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 124 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 284 Relics, 228 Briar Mushrooms, 25 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 53 of 85, run 10 of 32, about 1.1 hours played
You equip Winter Bow (level 112) instead of Saint Ursel's Rod. You have another Winter Bow at level 110: say the level to pick that one.
You equip Mire Mother's Locket (level 98) instead of Abbot's Censer. You have another Mire Mother's Locket at level 95 and 95 and 95: say the level to pick that one.
You fell on floor 205 of the Delve (The Patron got you), so the run is over: 551 kills in all.
You fell | Back to town | The Patron got you | From floor 181 down to floor 205, which is level 103 | Your deepest is floor 235. | Kept 414,589 experience and 300 of 600 gold | Kept your best find: Crooked Gloves | Lost everything else you found since the last landing | Already up in the bucket: 2,531 gold and 15 items | 4 bosses beaten, and the Health you had left: The Bandit Captain on 185, 100% · The Heartrot on 190, 100% · The Ashen Marshal on 195, 78% · The Heartrot on 200, 70% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 16 worth least for 735 gold. | The Tollkeeper | Ashen Chain Shirt | Bitter Leather Cap | Moonlit Leather Cap | Leather Cap of Vigor | Gilded Gloves | Jerkin of the Fox | Gloves of the Mind | Short Sword of Vigor | Sturdy Boots | Tome of Precision | and 4 more | What did the work | Damage Your weapon 65%, Holy Strike 25%, Retribution 9% | Healing Salve 50%, Holy Strike 34%, Potions 13%, Stairs 3%, Fresh Air 1% | Mana New ground 90%, X Marks the Spot 4%, Stairs 3%, Potions 3% | Hits taken by Guard 78%, you 22% | Hurt most by Patron 61%, Hollow Knigh ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 56

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say I fumbled the bar and ran the Cartographer without Here Be Monsters, so he was only a mana pipe. Still floor 205, with 90 percent of mana from new ground. Again with his attack.; press Back to town; go Training hall; press Ability bar; press + Know the Ground 5 mp; press + Here Be Monsters 3 mp; look; key Escape; enter delve 181; idle"
```

```text
Call 54 of 85, run 10 of 32, about 1.1 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 250712 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Cartographer 100 | ✕ | Slot 3 | Apothecary 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Survey | 0 mp | ✕ | 2 | Holy Strike | 1 mp | ✕ | 3 | Salve | 4 mp | ✕ | 4 | Know the Ground | 5 mp | ✕ | 5 | X Marks the Spot | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 2 Holy Strike 1 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Cartographer | + Here Be Monsters 3 mp | 1 Survey 0 mp | + Shortcut 3 mp | 4 Know the Ground 5 mp | 5 X Marks the Spot 0 mp | Apothecary | 3 Salve 4 mp | + Field Brew 6 mp | + Acid Flask 6 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing you've got makes mana, so you'll run dry. Catch Breath or Panacea would help. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Salve Apothecary | ↑ | ↓ | On | Know the Ground Cartographer | ↑ | ↓ | On |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Cartographer 100 [6] ✕ [7] Slot 3 Apothecary 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 2 Holy Strike 1 mp [23] + Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] + Holy Wrath 7 mp [26] + Divine Shield 6 mp [27] + Here Be Monsters 3 mp [28] 1 Survey 0 mp [29] + Shortcut 3 mp [30] 4 Know the Ground 5 mp [31] 5 X Marks the Spot 0 mp [32] 3 Salve 4 mp [33] + Field Brew 6 mp [34] + Acid Flask 6 mp [35] + Panacea 8 mp [36] Sort it for me [37] ↓ (Salve) [38] On (Salve)* [39] ↑ (Know the Ground) [40] ↓ (Know the Ground) [41] On (Know the Ground)* [42] ↑ (Survey) [43] ↓ (Survey) [44] On (Survey)* [45] ↑ (X Marks the Spot) [46] ↓ (X Marks the Spot) [47] On (X Marks the Spot)* [48] ↑ (Holy Strike) [49] On (Holy Strike)*
```

### 57

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 16; press + Here Be Monsters 3 mp; key Escape; enter delve 181; idle"
```

```text
Call 55 of 85, run 11 of 32, about 1.2 hours played
You fell on floor 202 of the Delve (An Ice Archer got you), so the run is over: 542 kills in all.
You fell | Back to town | An Ice Archer got you | From floor 181 down to floor 202, which is level 101 | Your deepest is floor 235. | Kept 215,472 experience and 71 of 142 gold | Lost everything else you found since the last landing | Already up in the bucket: 2,071 gold and 11 items | 4 bosses beaten, and the Health you had left: The Goblin Chief on 185, 100% · The Forgemaster on 190, 100% · The Goblin Chief on 195, 100% · The Storm Warden on 200, 60% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 11 worth least for 499 gold. | Short Sword of Precision | Sullen Buckler | Chain Shirt of Vigor | Ring of the Fox | Staff of Precision | Sturdy Tome | Bow of Precision | Boots of Vigor | Leather Cap of the Mind | Hand Axe of Embers | Bright Short Sword | What did the work | Damage Your weapon 50%, Here Be Monsters 37%, Holy Strike 9%, Retribution 3% | Healing Potions 33%, Salve 33%, Holy Strike 30%, Stairs 4% | Mana New ground 92%, Stairs 4%, X Marks the Spot 3%, Potions 1% | Hits taken by Guard 57%, you 43% | Hurt most by Storm Warden 29%, Snow Troll 24%, Ice Archer 20%
BUTTONS: [1] Back to town
```

### 58

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say With Here Be Monsters it was 202 against 205 without it, so his attack is not what carried that party. The mana from new ground is.; press Back to town; go Training hall; press Talents and builds; press Ring Mage; press Classes; press Ranger 100; press Warrior (6 points); press Cartographer 100; press Priest (6 points); press Ability bar; look"
```

```text
Call 56 of 85, run 11 of 32, about 1.2 hours played
Noted.
Training hall | Character level 100 | 14 talent points to spend | 253353 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Ranger 100 | ✕ | Slot 2 | Cartographer 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar 2 | Talents and builds 14 | Last run | Ability bar · 3 / 5 | 1 | Empty | 2 | Empty | 3 | Here Be Monsters | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Ranger | + Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | + Call the Hounds 6 mp | Cartographer | 3 Here Be Monsters 3 mp | + Survey 0 mp | + Shortcut 3 mp | + Know the Ground 5 mp | + X Marks the Spot 0 mp | Mage | 5 Magic Missile 3 mp | + Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing on your bar heals you. Bandage would. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Magic Missile Mage | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Here Be Monsters Cartograph ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Ranger 100 [4] ✕ [5] Slot 2 Cartographer 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar 2* [11] Talents and builds 14 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] + Throw Rock 2 mp [17] + Bandage 3 mp [18] 4 Catch Breath 0 mp [19] + Power Strike 3 mp [20] + Aimed Shot 2 mp [21] + Snare Trap 3 mp [22] + Volley 5 mp [23] + Disengage 3 mp [24] + Call the Hounds 6 mp [25] 3 Here Be Monsters 3 mp [26] + Survey 0 mp [27] + Shortcut 3 mp [28] + Know the Ground 5 mp [29] + X Marks the Spot 0 mp [30] 5 Magic Missile 3 mp [31] + Arcane Blast 6 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp [34] + Starfall 14 mp [35] Sort it for me [36] ↓ (Magic Missile) [37] On (Magic Missile)* [38] ↑ (Catch Breath) [39] ↓ (Catch Breath) [40] On (Catch Breath)* [41] ↑ (Here Be Monsters) [42] On (Here Be Monsters)*
```

### 59

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + Aimed Shot 2 mp; press + Arcane Blast 6 mp; press Talents and builds; press Cartographer POINTS; press + (Fine Grid); press + (Fine Grid); press + (Fine Grid); press + (Red Ink); press + (Red Ink); press + (Red Ink); press + (Quick Sketch); press + (Quick Sketch); press + (Quick Sketch); key Escape; enter delve 181; idle"
```

```text
Call 57 of 85, run 12 of 32, about 1.3 hours played
You fell on floor 205 of the Delve (An Ash Cultist got you), so the run is over: 466 kills in all.
You fell | Back to town | An Ash Cultist got you | From floor 181 down to floor 205, which is level 103 | Your deepest is floor 235. | Kept 333,291 experience and 179 of 359 gold | Lost everything else you found since the last landing | Already up in the bucket: 1,633 gold and 12 items | 4 bosses beaten, and the Health you had left: The Goblin Chief on 185, 100% · The Fence on 190, 58% · The Ashen Marshal on 195, 66% · The Bandit Captain on 200, 79% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 12 worth least for 560 gold. | Ring of the Mind | Amulet of Vigor | Lucky Tome | Ashen Mace | Leather Cap of Vigor | Bow of Precision | Raven Mace | Bright Boots | Jerkin of the Mind | Ring of the Scholar | Jerkin of Precision | Ashen Short Sword | What did the work | Damage Magic Missile 79%, Your weapon 10%, Spell Echo 7%, Aimed Shot 4% | Healing Stairs 42%, Potions 33%, Fresh Air 24% | Mana New ground 75%, Catch Breath 18%, Stairs 6%, Potions 1% | Hits taken by Guard 54%, you 46% | Hurt most by Forgemaster 19%, Ash Cultist 13%, Antlered Stag 11% | Never used Arcane Blast (Magi ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 60

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "more"
```

```text
Call 58 of 85, run 12 of 32, about 1.3 hours played
...c Missile always goes first), Here Be Monsters (Magic Missile always goes first)
(The panel looks the same as last turn.)
BUTTONS: [1] Back to town
```

### 61

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Magic Missile is always ready, so Here Be Monsters sat on my bar all run and was never pressed. The end card told me, which I liked. Cartographer still did the fuel.; press Back to town; go Training hall; press Classes; press Paladin 100; press Cartographer (9 points); press Talents and builds; press Paladin POINTS; press + (Righteous); press + (Righteous); press + (Righteous); press + (Deep Well); press + (Deep Well); press + (Deep Well); press Ability bar; press + Holy Strike 3 mp; key Escape; enter delve 181"
```

### 62

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "idle"
```

```text
Call 59 of 85, run 12 of 32, about 1.3 hours played
Noted.
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 100 | 8 talent points to spend | 255725 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Ranger 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 8 | Last run | Ability bar · 5 / 5 | 1 | Aimed Shot | 2 mp | ✕ | 2 | Arcane Blast | 6 mp | ✕ | 3 | Holy Strike | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Ranger | 1 Aimed Shot 2 mp | + Snare Trap 3 mp | + Volley 5 mp | + Disengage 3 mp | + Call the Hounds 6 mp | Paladin | 3 Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Mage | 5 Magic Missile 3 mp | 2 Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Magic Missile Mage | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | O ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Ranger 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 8 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Aimed Shot 2 mp [23] + Snare Trap 3 mp [24] + Volley 5 mp [25] + Disengage 3 mp [26] + Call the Hounds 6 mp [27] 3 Holy Strike 3 mp [28] + Lay on Hands 6 mp [29] + Shield Slam 4 mp [30] + Holy Wrath 7 mp [31] + Divine Shield 6 mp [32] 5 Magic Missile 3 mp [33] 2 Arcane Blast 6 mp [34] + Blink 4 mp [35] + Mana Shield 3 mp [36] + Starfall 14 mp [37] Sort it for me [38] ↓ (Magic Missile) [39] On (Magic Missile)* [40] ↑ (Arcane Blast) [41] ↓ (Arcane Blast) [42] On (Arcane Blast)* [43] ↑ (Catch Breath) [44] ↓ (Catch Breath) [45] On (Catch Breath)* [46] ↑ (Holy Strike) [47] ↓ (Holy Strike) [48] On (Holy Strike)* [49] ↑ (Aimed Shot) [50] On (Aimed Shot)*
```

```text
Call 60 of 85, run 12 of 32, about 1.3 hours played
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Ranger 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 8 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Aimed Shot 2 mp [23] + Snare Trap 3 mp [24] + Volley 5 mp [25] + Disengage 3 mp [26] + Call the Hounds 6 mp [27] 3 Holy Strike 3 mp [28] + Lay on Hands 6 mp [29] + Shield Slam 4 mp [30] + Holy Wrath 7 mp [31] + Divine Shield 6 mp [32] 5 Magic Missile 3 mp [33] 2 Arcane Blast 6 mp [34] + Blink 4 mp [35] + Mana Shield 3 mp [36] + Starfall 14 mp [37] Sort it for me [38] ↓ (Magic Missile) [39] On (Magic Missile)* [40] ↑ (Arcane Blast) [41] ↓ (Arcane Blast) [42] On (Arcane Blast)* [43] ↑ (Catch Breath) [44] ↓ (Catch Breath) [45] On (Catch Breath)* [46] ↑ (Holy Strike) [47] ↓ (Holy Strike) [48] On (Holy Strike)* [49] ↑ (Aimed Shot) [50] On (Aimed Shot)*
```

### 63

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "key Escape; enter delve 181; idle"
```

```text
Call 61 of 85, run 13 of 32, about 1.4 hours played
You fell on floor 207 of the Delve (A Snow Troll got you), so the run is over: 639 kills in all.
You fell | Back to town | A Snow Troll got you | From floor 181 down to floor 207, which is level 104 | Your deepest is floor 235. | Kept 380,247 experience and 263 of 527 gold | Kept your best find: Gravel Choir | Lost everything else you found since the last landing | Already up in the bucket: 1,475 gold and 13 items | 5 bosses beaten, and the Health you had left: The Patron's Keeper on 185, 48% · The Hollow Abbot on 190, 100% · The Ashen Marshal on 195, 77% · The Goblin Chief on 200, 67% · The Goblin Chief on 205, 86% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 14 worth least for 621 gold. | Jerkin of the Mind | Tome of Vigor | Boots of the Fox | Sturdy Boots | Tome of the Mind | Jerkin of Precision | Short Sword of Precision | Buckler of the Fox | Leather Cap of the Fox | Bow of Precision | Jerkin of the Mind | and 2 more | What did the work | Damage Your weapon 60%, Magic Missile 26%, Retribution 7%, Spell Echo 5%, Aimed Shot 2% | Healing Stairs 72%, Potions 28% | Mana Catch Breath 68%, Stairs 20%, Potions 12% | Hits taken by Guard 53%, you 47% | Hurt most by Snow ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 64

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Swapping the Cartographer for a Paladin got 207 against 205. Did not miss him. Now the goose goes to see the Patron.; press Back to town; go Training hall; press Classes; press Goose Herder 100; press Ranger; press Ability bar; look"
```

```text
Call 62 of 85, run 13 of 32, about 1.4 hours played
Noted.
Training hall | Character level 100 | 8 talent points to spend | 258084 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar 1 | Talents and builds 8 | Last run | Ability bar · 4 / 5 | 1 | Empty | 2 | Arcane Blast | 6 mp | ✕ | 3 | Holy Strike | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | + Bread 2 mp | + Throw Goose 5 mp | + The Rest of Them 10 mp | Paladin | 3 Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Mage | 5 Magic Missile 3 mp | 2 Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Magic Missile Mage | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar 1* [11] Talents and builds 8 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] + Throw Rock 2 mp [18] + Bandage 3 mp [19] 4 Catch Breath 0 mp [20] + Power Strike 3 mp [21] + Honk 3 mp [22] + Pinch 3 mp [23] + Bread 2 mp [24] + Throw Goose 5 mp [25] + The Rest of Them 10 mp [26] 3 Holy Strike 3 mp [27] + Lay on Hands 6 mp [28] + Shield Slam 4 mp [29] + Holy Wrath 7 mp [30] + Divine Shield 6 mp [31] 5 Magic Missile 3 mp [32] 2 Arcane Blast 6 mp [33] + Blink 4 mp [34] + Mana Shield 3 mp [35] + Starfall 14 mp [36] Sort it for me [37] ↓ (Magic Missile) [38] On (Magic Missile)* [39] ↑ (Arcane Blast) [40] ↓ (Arcane Blast) [41] On (Arcane Blast)* [42] ↑ (Catch Breath) [43] ↓ (Catch Breath) [44] On (Catch Breath)* [45] ↑ (Holy Strike) [46] On (Holy Strike)*
```

### 65

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press + Throw Goose 5 mp; press Talents and builds; press Goose Herder POINTS; press + (Farm Living); press + (Farm Living); press + (Farm Living); press + (Quick Feet); press + (Quick Feet); press + (Quick Feet); key Escape; wear Saint Ursel's Rod; wear Abbot's Censer; enter Hollow Gate; idle; look"
```

```text
Call 63 of 85, run 14 of 32, about 1.5 hours played
You equip Saint Ursel's Rod (level 98) instead of Winter Bow. You have another Saint Ursel's Rod at level 97: say the level to pick that one.
You equip Abbot's Censer (level 105) instead of Mire Mother's Locket. You have another Abbot's Censer at level 95: say the level to pick that one.
(The dungeon list says: You get a bit of everything here: swarms first, then plate armor, then seers that blink away and wraiths that curse you.)
Dungeon cleared! The run is over: 1030 kills in all.
Dungeon cleared | Back to town | Reached floor 40 · 1030 kills · 209570 XP earned (kept) | Banked 578 gold, 31 Void Shards and brought home 25 items (see your cottage). | Lowest Health: 80 of 255 · 3 Health Potions and 4 Mana Potions used | A voidling followed you home, took one sniff at the pet house and left. It needs mucking out. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 25 worth least for 1,105 gold. | Brought home the Sealed Letter done. Hand it in at the job board. | Ram's Brow | Harvest Chain Shirt | Grim Hand Axe | Iron Jerkin | Greataxe of Embers | Leather Cap of Embers | Greataxe of the Mind | Greataxe of Precision | Bow of Precision | Chain Shirt of Vigor | Hand Axe of Embers | and 14 more | What did the work | Damage Magic Missile 86%, Your weapon 9%, Spell Echo 2%, Goose 1%, Retribution 1% | Healing Stairs 65%, Potions 35% | Mana Saint Ursel's Rod 63%, Catch Breath 23%, Stairs 10%, Potions 4% | Hits taken by Guard 43%, Goose 33%, you 24% | Hurt most by Hollow Seer 74%, Patron 26% | Never used Throw Goose (not enough mana), Arcane Blast (not enough mana), Holy Strike (Magic Missile always goes first)
BUTTONS: [1] Back to town
```

### 66

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Idle walked the whole Gate and killed the Patron on its own, so I never got my throw. Goose did 1 percent there and Throw Goose was never pressed for lack of mana. Going again by hand.; press Back to town; enter Hollow Gate; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 64 of 85, run 15 of 32, about 1.6 hours played
Noted.
(The dungeon list says: You get a bit of everything here: swarms first, then plate armor, then seers that blink away and wraiths that curse you.)
Floor explored, 43 kills. You stand on the stairs (key Enter uses it). Gear found: Buckler of the Mind.
Floor explored, 38 kills. You stand on the stairs (key Enter uses it).
Floor explored, 38 kills. You stand on the stairs (key Enter uses it). Gear found: Buckler.
Floor explored, 43 kills. You stand on the stairs (key Enter uses it). Gear found: Gloves.
Floor explored, 38 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Mace.
Floor explored, 43 kills. You stand on the stairs (key Enter uses it). Gear found: Staff of Vigor.
Floor explored, 41 kills. You stand on the stairs (key Enter uses it). Gear found: Bright Bow.
Guard 140 | Health 255 / 255 | Mana 49 / 58 | The Hollow Gate · floor 7 / 40 | Menu O
No enemies in sight.
Your goose is beside you.
Log: The Voidling dies. (+27 XP) / Arcane Feedback: 3 mana back. / You find Bright Bow (rare). / You pick up 20 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Throw Goose 5 mp [12] 2 Arcane Blast 6 mp [13] 3 Holy Strike 3 mp [14] 4 Catch Breath 0 mp [15] 5 Magic Missile 3 mp [16] H 4 [17] M 1 [18] T 1 [19] B Bag 6 [20] Spc Wait [21] Enter Descend
```

### 67

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 68

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 69

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 65 of 85, run 15 of 32, about 1.7 hours played
Floor explored, 38 kills. You stand on the stairs (key Enter uses it). Gear found: Iron Amulet.
Floor explored, 43 kills. You stand on the stairs (key Enter uses it). Gear found: Sturdy Jerkin.
Floor explored, 40 kills. You stand on the stairs (key Enter uses it). Gear found: Lucky Boots.
Floor explored, 50 kills. You stand on the stairs (key Enter uses it). Gear found: Pale Bow.
Floor explored, 47 kills. You stand on the stairs (key Enter uses it). Gear found: Iron Chain Shirt.
Floor explored, 38 kills. You stand on the stairs (key Enter uses it).
Floor explored, 43 kills. You stand on the stairs (key Enter uses it).
Floor explored, 33 kills. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt.
Guard 140 | Health 255 / 255 | Mana 53 / 58 | The Hollow Gate · floor 15 / 40 | Menu O
No enemies in sight.
Your goose is beside you.
Log: You hit the Voidling for 75. / The Voidling dies. (+41 XP) / You hit the Voidling for 78. / The Voidling dies. (+41 XP) / You hit the Voidling for 78. / The Voidling dies. (+41 XP) / You hit the Voidling for 73. / The Voidling dies. (+41 XP) / You hit the Voidling for 77. / The Voidling dies. (+41 XP) / You hit the Voidling for 78. / The Voidling dies. (+41 XP) / Arcane Feedback: 3 mana back. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Throw Goose 5 mp [12] 2 Arcane Blast 6 mp [13] 3 Holy Strike 3 mp [14] 4 Catch Breath 0 mp [15] 5 Magic Missile 3 mp [16] H 7 [17] M 1 [18] T 1 [19] B Bag 12 [20] Spc Wait [21] Enter Descend
```

```text
Call 66 of 85, run 15 of 32, about 1.8 hours played
Floor explored, 48 kills. You stand on the stairs (key Enter uses it).
Floor explored, 38 kills. You stand on the stairs (key Enter uses it).
Floor explored, 36 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Short Sword, Bitter Maul.
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Floor explored, 28 kills. You stand on the stairs (key Enter uses it). Gear found: Proud Staff, Chain Shirt of the Fox.
Floor explored, 14 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Bow of Embers.
Floor explored, 18 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Sturdy Leather Cap, Gilded Amulet, Buckler.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it).
Guard 140 | Health 255 / 255 | Mana 20 / 58 | The Hollow Gate · floor 23 / 40 | Menu O
No enemies in sight.
Your goose is beside you.
Log: You hit the Hollow Knight for 66. / The Hollow Knight dies. (+386 XP) / You hit the Hollow Knight for 70. / Catch Breath. / You hit the Hollow Knight for 66. / You hit the Hollow Knight for 66. / The Hollow Knight dies. (+386 XP) / You hit the Hollow Knight for 70. / Arcane Blast explodes! / You hit the Hollow Knight for 78. / The Hollow Knight dies. (+386 XP) / You pick up 3 gold. / You pick up 3 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Throw Goose 5 mp [12] 2 Arcane Blast 6 mp [13] 3 Holy Strike 3 mp [14] 4 Catch Breath 0 mp 1 kill [15] 5 Magic Missile 3 mp [16] H 7 [17] M 1 [18] T 1 [19] B Bag 20 [20] Spc Wait [21] Enter Descend
```

```text
Call 67 of 85, run 15 of 32, about 1.9 hours played
Floor explored, 19 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Staff.
Floor explored, 14 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 9 kills. You stand on the stairs (key Enter uses it).
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Floor explored, 24 kills. You stand on the stairs (key Enter uses it).
Floor explored, 19 kills. You stand on the stairs (key Enter uses it).
Guard 140 | Health 255 / 255 | Mana 5 / 58 | The Hollow Gate · floor 31 / 40 | Menu O
No enemies in sight.
Your goose is beside you.
Log: Arcane Blast explodes! / The Gate Wraith dodges. / The Gate Wraith dodges. / Critical! You hit the Gate Wraith for 136. / The Gate Wraith dies. (+295 XP) / You hit the Gate Wraith for 70. / Your Guard soaks up the Hollow Knight's hit. / You hit the Hollow Knight for 83. / The Gate Wraith dies. (+295 XP) / You hit the Hollow Knight for 95. / The Hollow Knight dies. (+405 XP) / Catch Breath. / You pick up 3 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Throw Goose 5 mp [12] 2 Arcane Blast 6 mp (dimmed: you can't use it right now) [13] 3 Holy Strike 3 mp [14] 4 Catch Breath 0 mp 3 kills [15] 5 Magic Missile 3 mp [16] H 7 [17] M 0 [18] T 1 [19] B Bag 21 [20] Spc Wait [21] Enter Descend
```

### 70

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

### 71

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "key Enter; look"
```

```text
Call 68 of 85, run 15 of 32, about 1.9 hours played
Floor explored, 10 kills. You stand on the stairs (key Enter uses it).
Floor explored, 10 kills. You stand on the stairs (key Enter uses it).
Floor explored, 10 kills. You stand on the stairs (key Enter uses it).
Floor explored, 10 kills. You stand on the stairs (key Enter uses it).
You stop: Health is low (75 of 255), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 75 / 255 | Mana 2 / 58 | The Hollow Gate · floor 36 / 40 | Menu O
Enemies in sight: hseer, hseer
Your goose is beside you.
Log: You drink a Health Potion. It doesn't take a turn. / You dodge the Hollow Seer's bolt. / You dodge Sludgenose the Hollow Seer's bolt. / You dodge the Hollow Seer's bolt. / The Hollow Seer blasts you for 15. / You hit the Hollow Seer for 87. / The Hollow Seer dies. (+348 XP) / Sludgenose the Hollow Seer blasts you for 22. / The Hollow Seer blasts you for 12. / Catch Breath. / You hit the Hollow Seer for 119. / The Hollow Seer dies. (+348 XP) / The Hollow Seer blasts you for 21. / Sludgenose the Hollow Seer blasts you for 27.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Throw Goose 5 mp 8 (dimmed: you can't use it right now) [12] 2 Arcane Blast 6 mp (dimmed: you can't use it right now) [13] 3 Holy Strike 3 mp (dimmed: you can't use it right now) [14] 4 Catch Breath 0 mp 2 kills [15] 5 Magic Missile 3 mp (dimmed: you can't use it right now) [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 21 [20] Spc Wait (greyed: Enter Use)
```

```text
Call 69 of 85, run 15 of 32, about 1.9 hours played
Health 75 / 255 | Mana 2 / 58 | The Hollow Gate · floor 36 / 40 | Menu O
Enemies in sight: hseer, hseer
Your goose is beside you.
Log: The Hollow Seer dies. (+348 XP) / The Hollow Seer blasts you for 21. / Sludgenose the Hollow Seer blasts you for 27.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off* [7] On [8] Off [9] On* [10] Choose… [11] 1 Throw Goose 5 mp 8 (dimmed: you can't use it right now) [12] 2 Arcane Blast 6 mp (dimmed: you can't use it right now) [13] 3 Holy Strike 3 mp (dimmed: you can't use it right now) [14] 4 Catch Breath 0 mp 2 kills [15] 5 Magic Missile 3 mp (dimmed: you can't use it right now) [16] H 0 [17] M 0 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 21 [20] Spc Wait (greyed: Enter Use)
```

### 72

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Floor 36 by hand: out of potions, 2 mana, and Throw Goose is greyed. The goose is just standing next to me.; press 4 Catch Breath; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; look"
```

```text
Call 70 of 85, run 15 of 32, about 2.0 hours played
Noted.
You fell on floor 36 of 40 (A Hollow Seer got you), so the run is over: 1019 kills in all.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Biscuit | 260095 gold | Character level 100 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Guild Hall, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: hand in your 27 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 1 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 124 Steel, 11 Fittings, 90 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 404 Rime, 35 Cold Stores, 6 Goblin Peppers, 284 Relics, 228 Briar Mushrooms, 56 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 73

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "go Training hall; press Classes; press Rogue 100; press Mage; press Ability bar; press + Backstab 2 mp; press + Lay on Hands 6 mp; key Escape; wear Widow's Short Sword; wear Mire Mother's Locket; enter Hollow Gate; fight; key Enter; fight; look"
```

```text
Call 71 of 85, run 15 of 32, about 2.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 2 talent points to spend | 260095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Ability bar · 5 / 5 | 1 | Throw Goose | 5 mp | ✕ | 2 | Arcane Blast | 6 mp | ✕ | 3 | Holy Strike | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | + Bread 2 mp | 1 Throw Goose 5 mp | + The Rest of Them 10 mp | Paladin | 3 Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Mage | 5 Magic Missile 3 mp | 2 Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Magic Missile Mage | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Holy Strike Paladin | ↑ |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 2 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Honk 3 mp [23] + Pinch 3 mp [24] + Bread 2 mp [25] 1 Throw Goose 5 mp [26] + The Rest of Them 10 mp [27] 3 Holy Strike 3 mp [28] + Lay on Hands 6 mp [29] + Shield Slam 4 mp [30] + Holy Wrath 7 mp [31] + Divine Shield 6 mp [32] 5 Magic Missile 3 mp [33] 2 Arcane Blast 6 mp [34] + Blink 4 mp [35] + Mana Shield 3 mp [36] + Starfall 14 mp [37] Sort it for me [38] ↓ (Magic Missile) [39] On (Magic Missile)* [40] ↑ (Arcane Blast) [41] ↓ (Arcane Blast) [42] On (Arcane Blast)* [43] ↑ (Catch Breath) [44] ↓ (Catch Breath) [45] On (Catch Breath)* [46] ↑ (Holy Strike) [47] ↓ (Holy Strike) [48] On (Holy Strike)* [49] ↑ (Throw Goose) [50] On (Throw Goose)*
```

### 74

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 9; press Rogue 100; press Mage; press Ability bar; press + Backstab 2 mp; press + Lay on Hands 6 mp; look"
```

```text
Call 72 of 85, run 15 of 32, about 2.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 2 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Honk 3 mp [23] + Pinch 3 mp [24] + Bread 2 mp [25] 1 Throw Goose 5 mp [26] + The Rest of Them 10 mp [27] 3 Holy Strike 3 mp [28] + Lay on Hands 6 mp [29] + Shield Slam 4 mp [30] + Holy Wrath 7 mp [31] + Divine Shield 6 mp [32] 5 Magic Missile 3 mp [33] 2 Arcane Blast 6 mp [34] + Blink 4 mp [35] + Mana Shield 3 mp [36] + Starfall 14 mp [37] Sort it for me [38] ↓ (Magic Missile) [39] On (Magic Missile)* [40] ↑ (Arcane Blast) [41] ↓ (Arcane Blast) [42] On (Arcane Blast)* [43] ↑ (Catch Breath) [44] ↓ (Catch Breath) [45] On (Catch Breath)* [46] ↑ (Holy Strike) [47] ↓ (Holy Strike) [48] On (Holy Strike)* [49] ↑ (Throw Goose) [50] On (Throw Goose)*
```

### 75

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "key Escape; go Training hall; press Classes; look"
```

```text
Call 73 of 85, run 15 of 32, about 2.0 hours played
Training hall | Character level 100 | 2 talent points to spend | 260095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100 | Pyromancer 97 | Mage 100POINTS | slot 3 | Priest 100 | Druid 100 | Rogue 100 | Paladin 100POINTS | slot 2 | Necromancer 100 | Esotericist 98 | Ranger 100 | Apothecary 100 | Cartographer 100 | Publican 100 | Goose Herder 100POINTS | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Mage out | Its talent points come back to you to spend again. | Mage 100 | Max level | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +3 spell power | +2 mana | Magic Missile Spell ON YOUR BAR 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 66–70 (4–6 base, +35 spell power, +70% spell damage) | Arcane Blast Spell ON YOUR BAR 6 mana · 2 turn cooldown | Goes  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 2 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100POINTS slot 3* [17] Priest 100 [18] Druid 100 [19] Rogue 100 [20] Paladin 100POINTS slot 2 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 100 [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100POINTS slot 1 [28] Take Mage out
```

### 76

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 19; press Mage; press Ability bar; press + Backstab 2 mp; press + Lay on Hands 6 mp; key Escape; wear Widow's Short Sword; wear Mire Mother's Locket; enter Hollow Gate; fight; look"
```

```text
Call 74 of 85, run 15 of 32, about 2.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 2 talent points to spend | 260095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Ability bar · 5 / 5 | 1 | Throw Goose | 5 mp | ✕ | 2 | Arcane Blast | 6 mp | ✕ | 3 | Holy Strike | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | + Bread 2 mp | 1 Throw Goose 5 mp | + The Rest of Them 10 mp | Paladin | 3 Holy Strike 3 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Mage | 5 Magic Missile 3 mp | 2 Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Magic Missile Mage | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Holy Strike Paladin | ↑ |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 2 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Honk 3 mp [23] + Pinch 3 mp [24] + Bread 2 mp [25] 1 Throw Goose 5 mp [26] + The Rest of Them 10 mp [27] 3 Holy Strike 3 mp [28] + Lay on Hands 6 mp [29] + Shield Slam 4 mp [30] + Holy Wrath 7 mp [31] + Divine Shield 6 mp [32] 5 Magic Missile 3 mp [33] 2 Arcane Blast 6 mp [34] + Blink 4 mp [35] + Mana Shield 3 mp [36] + Starfall 14 mp [37] Sort it for me [38] ↓ (Magic Missile) [39] On (Magic Missile)* [40] ↑ (Arcane Blast) [41] ↓ (Arcane Blast) [42] On (Arcane Blast)* [43] ↑ (Catch Breath) [44] ↓ (Catch Breath) [45] On (Catch Breath)* [46] ↑ (Holy Strike) [47] ↓ (Holy Strike) [48] On (Holy Strike)* [49] ↑ (Throw Goose) [50] On (Throw Goose)*
```

### 77

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press Classes; press 19; look"
```

```text
Call 75 of 85, run 15 of 32, about 2.0 hours played
Button 19 was "+ Bandage 3 mp" when you last looked, and it's "Rogue 100" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 2 talent points to spend | 260095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100 | Pyromancer 97 | Mage 100POINTS | slot 3 | Priest 100 | Druid 100 | Rogue 100 | Paladin 100POINTS | slot 2 | Necromancer 100 | Esotericist 98 | Ranger 100 | Apothecary 100 | Cartographer 100 | Publican 100 | Goose Herder 100POINTS | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Mage out | Its talent points come back to you to spend again. | Mage 100 | Max level | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +3 spell power | +2 mana | Magic Missile Spell ON YOUR BAR 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 66–70 (4–6 base, +35 spell power, +70% spell damage) | Arcane Blast Spell ON YOUR BAR 6 mana · 2 turn cooldown | Goes  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 2 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100POINTS slot 3* [17] Priest 100 [18] Druid 100 [19] Rogue 100 [20] Paladin 100POINTS slot 2 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 100 [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100POINTS slot 1 [28] Take Mage out
```

### 78

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 19; look"
```

```text
Call 76 of 85, run 15 of 32, about 2.0 hours played
Training hall | Character level 100 | 2 talent points to spend | 260095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Classes | Adventurer 100POINTS | always | Warrior 100 | Pyromancer 97 | Mage 100POINTS | slot 3 | Priest 100 | Druid 100 | Rogue 100 | Paladin 100POINTS | slot 2 | Necromancer 100 | Esotericist 98 | Ranger 100 | Apothecary 100 | Cartographer 100 | Publican 100 | Goose Herder 100POINTS | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Your slots are full. Swap it in for | Goose Herder (6 points) | Paladin (6 points) | Mage (16 points) | Whoever you take out, their talent points come back to you to spend again. | Rogue 100 | Max level | Gets in close, kills things and gets mana for it. Its critical hits pay from any distance, so it can keep a caster going too. It has nothing to heal or protect itself with, so bring a class that does, or kill fast enough that it doesn't matter. | Passive: Cutthroat gives you 4 mana when an enemy dies next to you, and dazes the others next to you for a turn (but not bosses). A dazed enemy isn't payi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 2 [12] Last run [13] Adventurer 100POINTS always [14] Warrior 100 [15] Pyromancer 97 [16] Mage 100POINTS slot 3 [17] Priest 100 [18] Druid 100 [19] Rogue 100* [20] Paladin 100POINTS slot 2 [21] Necromancer 100 [22] Esotericist 98 [23] Ranger 100 [24] Apothecary 100 [25] Cartographer 100 [26] Publican 100 [27] Goose Herder 100POINTS slot 1 [28] Goose Herder (6 points) [29] Paladin (6 points) [30] Mage (16 points)
```

### 79

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Running short of calls, so the second by-hand Patron trip is off. I never got my throw: first trip idle did it all, second I fell on floor 36. Silly time.; press 26; press Paladin (6 points); press 25; press Mage (16 points); press Ability bar; look"
```

```text
Call 77 of 85, run 15 of 32, about 2.0 hours played
Noted.
Training hall | Character level 100 | 24 talent points to spend | 260095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Cartographer 100 | ✕ | Classes | Ability bar 2 | Talents and builds 24 | Last run | Ability bar · 3 / 5 | 1 | Throw Goose | 5 mp | ✕ | 2 | Empty | 3 | Here Be Monsters | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | + Bread 2 mp | 1 Throw Goose 5 mp | + The Rest of Them 10 mp | Publican | + A Round 5 mp | + Stew Pot 6 mp | + Settle Up 4 mp | + Last Orders 8 mp | + Lock-in 10 mp | Cartographer | 3 Here Be Monsters 3 mp | + Survey 0 mp | + Shortcut 3 mp | + Know the Ground 5 mp | + X Marks the Spot 0 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing on your bar heals you. Bandage, A Round or Last Orders would. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Catch Breath Adventurer | ↑ | ↓ | On | Here Be Monsters Cartographer | ↑  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Slot 3 Cartographer 100 [8] ✕ [9] Classes [10] Ability bar 2* [11] Talents and builds 24 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] + Throw Rock 2 mp [17] + Bandage 3 mp [18] 4 Catch Breath 0 mp [19] + Power Strike 3 mp [20] + Honk 3 mp [21] + Pinch 3 mp [22] + Bread 2 mp [23] 1 Throw Goose 5 mp [24] + The Rest of Them 10 mp [25] + A Round 5 mp [26] + Stew Pot 6 mp [27] + Settle Up 4 mp [28] + Last Orders 8 mp [29] + Lock-in 10 mp [30] 3 Here Be Monsters 3 mp [31] + Survey 0 mp [32] + Shortcut 3 mp [33] + Know the Ground 5 mp [34] + X Marks the Spot 0 mp [35] Sort it for me [36] ↓ (Catch Breath) [37] On (Catch Breath)* [38] ↑ (Here Be Monsters) [39] ↓ (Here Be Monsters) [40] On (Here Be Monsters)* [41] ↑ (Throw Goose) [42] On (Throw Goose)*
```

### 80

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 14; press 13; press 15; press + A Round 5 mp; press + Stew Pot 6 mp; press + Survey 0 mp; press + Shortcut 3 mp; press + Know the Ground 5 mp; key Escape; wear Winter Bow; enter delve 181; idle"
```

```text
Call 78 of 85, run 15 of 32, about 2.0 hours played
Button 15 was "✕" when you last looked, and it's "+ Bandage 3 mp" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 24 talent points to spend | 260095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Cartographer 100 | ✕ | Classes | Ability bar 4 | Talents and builds 24 | Last run | Ability bar · 1 / 5 | 1 | Empty | 2 | Empty | 3 | Empty | 4 | Catch Breath | 0 mp | ✕ | 5 | Empty | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | + Bread 2 mp | + Throw Goose 5 mp | + The Rest of Them 10 mp | Publican | + A Round 5 mp | + Stew Pot 6 mp | + Settle Up 4 mp | + Last Orders 8 mp | + Lock-in 10 mp | Cartographer | + Here Be Monsters 3 mp | + Survey 0 mp | + Shortcut 3 mp | + Know the Ground 5 mp | + X Marks the Spot 0 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing on your bar heals you. Bandage, A Round or Last Orders would. | Auto's order | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Catch Breath Adventurer | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Slot 3 Cartographer 100 [8] ✕ [9] Classes [10] Ability bar 4* [11] Talents and builds 24 [12] Last run [13] ✕ [14] + Throw Rock 2 mp [15] + Bandage 3 mp [16] 4 Catch Breath 0 mp [17] + Power Strike 3 mp [18] + Honk 3 mp [19] + Pinch 3 mp [20] + Bread 2 mp [21] + Throw Goose 5 mp [22] + The Rest of Them 10 mp [23] + A Round 5 mp [24] + Stew Pot 6 mp [25] + Settle Up 4 mp [26] + Last Orders 8 mp [27] + Lock-in 10 mp [28] + Here Be Monsters 3 mp [29] + Survey 0 mp [30] + Shortcut 3 mp [31] + Know the Ground 5 mp [32] + X Marks the Spot 0 mp [33] On (Catch Breath)*
```

### 81

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 23; press + Survey 0 mp; press + Shortcut 3 mp; press + Know the Ground 5 mp; press Talents and builds; press Goose Herder POINTS; press + (Farm Living); press + (Farm Living); press + (Farm Living); press + (Quick Feet); press + (Quick Feet); press + (Quick Feet); key Escape; wear Winter Bow; enter delve 181; idle"
```

```text
Call 79 of 85, run 15 of 32, about 2.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 24 talent points to spend | 260095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Cartographer 100 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Goose Herder POINTS | Publican POINTS | Cartographer POINTS | Goose Herder tree · 6 points Reset | Tier 1 | Short Fuse | 0 / 3 | Honk comes back 1 turn sooner per rank. | + | − | Farm Living | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Firm Grip | 0 / 3 | Pinch lasts 2 turns longer per rank. | + | − | Quick Feet | 3 / 3 | +2% dodge chance per rank. (+6% dodge chance total) | + | − | Shiny Things | Yours | Every other floor, your goose turns up with something it found. Usually gold, sometimes a potion. | Free once tier 2 opens. | Tier 3 | Sharp Beak | 0 / 3 | The goose's nip does 10% more of your weapon damage or your spell power per rank, whichever's bigger. | + | − | Packed Lu ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Slot 3 Cartographer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Goose Herder POINTS* [16] Publican POINTS [17] Cartographer POINTS [18] Reset [19] + (Short Fuse) [20] + (Firm Grip) [21] − (Quick Feet) [22] + (Sharp Beak) [23] + (Packed Lunch) [24] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [25] Delete [26] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [27] Delete [28] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [29] Delete [30] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [31] Delete [32] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [33] Delete [34] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [35] Delete [36] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [37] Delete [38] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [39] Delete [40] Build name [41] Save
```

### 82

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press 10; look"
```

```text
Call 80 of 85, run 15 of 32, about 2.0 hours played
Training hall | Character level 100 | 24 talent points to spend | 260095 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Publican 100 | ✕ | Slot 3 | Cartographer 100 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Ability bar · 5 / 5 | 1 | Survey | 0 mp | ✕ | 2 | Shortcut | 3 mp | ✕ | 3 | Know the Ground | 5 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | A Round | 5 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | + Bread 2 mp | + Throw Goose 5 mp | + The Rest of Them 10 mp | Publican | 5 A Round 5 mp | + Stew Pot 6 mp | + Settle Up 4 mp | + Last Orders 8 mp | + Lock-in 10 mp | Cartographer | + Here Be Monsters 3 mp | 1 Survey 0 mp | 2 Shortcut 3 mp | 3 Know the Ground 5 mp | + X Marks the Spot 0 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | A Round Publican | ↑ | ↓ | On | Know the Ground Cartographer | ↑ | ↓ | On | Survey Cartographer | ↑ | ↓ | On | Catch Breath Ad ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Publican 100 [6] ✕ [7] Slot 3 Cartographer 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 24 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Honk 3 mp [23] + Pinch 3 mp [24] + Bread 2 mp [25] + Throw Goose 5 mp [26] + The Rest of Them 10 mp [27] 5 A Round 5 mp [28] + Stew Pot 6 mp [29] + Settle Up 4 mp [30] + Last Orders 8 mp [31] + Lock-in 10 mp [32] + Here Be Monsters 3 mp [33] 1 Survey 0 mp [34] 2 Shortcut 3 mp [35] 3 Know the Ground 5 mp [36] + X Marks the Spot 0 mp [37] Sort it for me [38] ↓ (A Round) [39] On (A Round)* [40] ↑ (Know the Ground) [41] ↓ (Know the Ground) [42] On (Know the Ground)* [43] ↑ (Survey) [44] ↓ (Survey) [45] On (Survey)* [46] ↑ (Catch Breath) [47] On (Catch Breath)*
```

### 83

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Silly one: all three new classes, not one attack on the bar. Survey, Shortcut, Know the Ground, Catch Breath, A Round. A goose, a barman and a man with a map walk into a well.; key Escape; wear Winter Bow; enter delve 181; idle"
```

```text
Call 81 of 85, run 16 of 32, about 2.1 hours played
Noted.
You equip Winter Bow (level 112) instead of Saint Ursel's Rod. You have another Winter Bow at level 110: say the level to pick that one.
You fell on floor 200 of the Delve (The Patron's Keeper got you), so the run is over: 291 kills in all.
You fell | Back to town | The Patron's Keeper got you | From floor 181 down to floor 200, which is level 100 | Your deepest is floor 235. | Kept 265,567 experience and 444 of 889 gold | Kept your best find: The Fence's Gloves | Lost everything else you found since the last landing | Already up in the bucket: 836 gold and 5 items | 3 bosses beaten, and the Health you had left: The Storm Warden on 185, 97% · The White Stag on 190, 87% · The Fence on 195, 63% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 6 worth least for 281 gold. | Jerkin of Embers | Honest Maul | Winter Staff | Amulet of the Fox | Sharp Maul | What did the work | Damage Your weapon 94%, Goose 6% | Healing A Round 70%, Potions 27%, Stairs 3% | Mana New ground 64%, Catch Breath 24%, Potions 8%, Stairs 4% | Hits taken by Goose 51%, you 28%, Guard 22% | Hurt most by Your tab 48%, Vault Guardian 18%, Fallen Knight 14% | Never used Shortcut (it's not on your Auto list)
BUTTONS: [1] Back to town
```

### 84

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say No attack on the bar and it reached floor 200. I laughed. Goose took half the hits, my stick did 94 percent, and the only thing really hurting me was my own bar tab.; press Back to town; go Training hall; press Talents and builds; press Zoo; press Classes; press Goose Herder 100; press Mage (6 points); press Ability bar; look"
```

```text
Call 82 of 85, run 16 of 32, about 2.1 hours played
Noted.
Training hall | Character level 100 | 6 talent points to spend | 261656 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Goose Herder 100 | ✕ | Slot 2 | Necromancer 100 | ✕ | Slot 3 | Druid 100 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Ability bar · 5 / 5 | 1 | Summon Crow | 4 mp | ✕ | 2 | Grove Guardian | 12 mp | ✕ | 3 | Raise Dead | 4 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Call Wolf | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Goose Herder | + Honk 3 mp | + Pinch 3 mp | + Bread 2 mp | + Throw Goose 5 mp | + The Rest of Them 10 mp | Necromancer | 3 Raise Dead 4 mp | + Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | + Bone Golem 12 mp | Druid | 1 Summon Crow 4 mp | + Entangle 3 mp | 5 Call Wolf 6 mp | + Thornskin 5 mp | 2 Grove Guardian 12 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Call Wolf Druid | ↑ | ↓ | On | Raise Dead Necromancer | ↑ | ↓ | On | Grove Guardian Druid | ↑ | ↓ | On | Summon Cro ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Goose Herder 100 [4] ✕ [5] Slot 2 Necromancer 100 [6] ✕ [7] Slot 3 Druid 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 6 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Honk 3 mp [23] + Pinch 3 mp [24] + Bread 2 mp [25] + Throw Goose 5 mp [26] + The Rest of Them 10 mp [27] 3 Raise Dead 4 mp [28] + Bone Spear 3 mp [29] + Corpse Explosion 4 mp [30] + Army of the Dead 10 mp [31] + Bone Golem 12 mp [32] 1 Summon Crow 4 mp [33] + Entangle 3 mp [34] 5 Call Wolf 6 mp [35] + Thornskin 5 mp [36] 2 Grove Guardian 12 mp [37] Sort it for me [38] ↓ (Call Wolf) [39] On (Call Wolf)* [40] ↑ (Raise Dead) [41] ↓ (Raise Dead) [42] On (Raise Dead)* [43] ↑ (Grove Guardian) [44] ↓ (Grove Guardian) [45] On (Grove Guardian)* [46] ↑ (Summon Crow) [47] ↓ (Summon Crow) [48] On (Summon Crow)* [49] ↑ (Catch Breath) [50] On (Catch Breath)*
```

### 85

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "press Talents and builds; press Goose Herder POINTS; press + (Farm Living); press + (Farm Living); press + (Farm Living); press + (Quick Feet); press + (Quick Feet); press + (Quick Feet); key Escape; wear Saint Ursel's Rod; enter delve 181; idle"
```

```text
Call 83 of 85, run 17 of 32, about 2.2 hours played
You equip Saint Ursel's Rod (level 98) instead of Winter Bow. You have another Saint Ursel's Rod at level 97: say the level to pick that one.
You fell on floor 205 of the Delve (An Animated Armor got you), so the run is over: 483 kills in all.
You fell | Back to town | An Animated Armor got you | From floor 181 down to floor 205, which is level 103 | Your deepest is floor 235. | Kept 404,769 experience and 250 of 501 gold | Lost everything else you found since the last landing | Already up in the bucket: 1,703 gold and 16 items | 4 bosses beaten, and the Health you had left: The Mire Mother on 185, 100% · The Heartrot on 190, 100% · The Ashen Marshal on 195, 100% · The Storm Warden on 200, 87% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 16 worth least for 742 gold. | Heartrot Seed | Wayward Ring | Hunter's Leather Cap | Lucky Chain Shirt | Wayward Ring | Harvest Gloves | Sturdy Buckler | Greataxe of Embers | Tome of the Mind | Maul of the Mind | Staff of the Mind | and 5 more | What did the work | Damage Crow 55%, Wolf 28%, Skeleton 7%, Grove Guardian 4%, Your weapon 3% | Healing Regrowth 58%, Potions 41%, Kills 1% | Mana Saint Ursel's Rod 59%, Catch Breath 21%, Potions 12%, Stairs 8% | Hits taken by Goose 33%, Wolf 19%, you 16%, Grove Guardian 13%, Guard 13% | Hurt most by Patron's Keeper 70%, Animated Armo ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 86

```text
/home/user/gamerquest/tools/petgamer/trials/hall-100/play "say Everything that summons plus the goose, no attack: floor 205, crows 55 percent. The goose took a third of the hits. Summoners plus goose is a real build.; journal Three new classes on an old level 100 save, down the well from floor 181. I got attached to the goose: Rogue, Druid, Goose Herder reached 223 and it cannot be hurt, so it just keeps taking the hits. The Publican and Cartographer were pleasant but I did not miss them when I swapped them out. A Goose, Publican and Cartographer with no attack at all got to floor 200. I never did get to throw the goose at the Patron by hand."
```

```text
Call 84 of 85, run 17 of 32, about 2.2 hours played
Noted.
Written in your journal.
(The panel looks the same as last turn.)
BUTTONS: [1] Back to town
```

## Report

**Mixes** (down the well from 181; floor reached)
- Mage, Apothecary, Goose: 203; with Paladin instead, 190. Goose did 52% of damage, Magic Missile 34%. I missed it.
- Rogue, Druid, Goose: 223, my best. Crow, wolf, Backstab and goose shared it; goose took 43% of hits. Not swapped.
- Paladin, Rogue, Publican: 219; with Ranger, 221. Paladin did everything. Didn't miss him.
- Necromancer, Esotericist, Publican: 184, 181 (out of mana), then 195. Recollection 70%. Publican along for the ride.
- Paladin, Apothecary, Cartographer: 202. Weapon 50%, Here Be Monsters 37%; he supplied 92% of mana. (205 when I left his attack off.)
- Mage, Ranger, Cartographer: 205; with Paladin, 207. Magic Missile 79%; Here Be Monsters never got pressed. Didn't miss him.
- Hollow Gate: Idle cleared all 40 floors, Patron included; goose 1%. By hand I died on 36. **I never threw the goose at him.**

**Classes**
- Goose: fun, earns its place. I got attached. Always: the goose itself and Two at a Time. Never: Honk, Short Fuse (never tried).
- Publican: pleasant, hasn't earned it yet. Always: A Round, Hair of the Dog. Never: Lock-in (untried, just unappealing). The pot did little.
- Cartographer: a good fuel pipe, not much fun on Idle. Always: the passive, Fine Grid. Never: Shortcut (Idle won't press it).

**Silly** (only two, short of calls; no true stairs-runner)
- Best: Goose, Necromancer, Druid, no attacks: 205. Crows 55%, goose took a third of the hits. Really good.
- Funniest: Goose, Publican, Cartographer, no attacks: 200! My stick did 94%, the goose soaked half, and my own tab was what hurt most.
- Worst was accidental: that Necromancer mix with 24 mana, dead on floor one.

**Next change**
- Goose: make Idle throw it at bosses first, mana permitting; mine never got thrown at the Patron.
- Publican: soften the tab or strengthen the pot. The tab was 44–48% of what hurt me in some runs.
- Cartographer: let Idle use Shortcut, and give Here Be Monsters a turn ahead of always-ready attacks.

Used 85 calls and 17 runs; journal written.

```text
{"success":true,"message":"Report delivered to your caller."}
```
