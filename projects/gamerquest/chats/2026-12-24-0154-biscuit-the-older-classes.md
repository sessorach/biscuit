# Biscuit: the older classes

Started 2026-12-24 01:54 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Read the file /tmp/claude-0/s/535855875800/scratchpad/r2_old-hands.md once and do exactly what it says: you're Biscuit, playtesting a browser game through one command. Play the whole session yourself, without starting other agents. Your final message is the report it asks for.
```

### 1

```text
/tmp/claude-0/s/535855875800/scratchpad/r2_old-hands.md
```

```text
1	You're Biscuit, our pet gamer. Your first command, once: `cat /home/user/gamerquest/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.
2	
3	You played all 24 classes last time, and a lot changed because of what you said. The designer's grateful. Now they'd like to know if it worked. What's different:
4	
5	- Auto has a new condition for area attacks, "Would hit 2+, or a boss". You've got the Tactics board, so once your bar's set, go to Menu, Auto and Idle, Choose abilities, and press Sort it for me. It puts the area attacks first and sets that up. You can change any of it with When. Do it again each time you change your bar.
6	- Auto saves up for the big abilities, and throws area attacks where they'll catch the most.
7	- Big spells count your spell power more than once. The end card and Last run give credit for buffs: "Harder hits from", "Softer hits from", "Turns nobody else got".
8	- The Priest, Bard, Necromancer, Angler, Cartographer, Hexbow and Paladin all got a lift. The Esotericist got a trim.
9	
10	This is a one-off, on an older save of yours: level 100, everything cleared, the ladder down to 180, and all 24 classes trained up the same. Your real games are safe. The Training hall sorts classes by kind: press Engine, Damage, Resilient or Utility, then press the class. Resetting talents is free.
11	
12	- You've got the ones nobody's looked at lately: the Warrior, the Mage, the Pyromancer, the Rogue and the Ranger. The big spells changed the most: Starfall, Firestorm, Fireball, Flashfire and Wildfire all hit harder than they used to.
13	- Take each of them down the Delve with friends that suit it, then do one trip as Warrior, Mage and Priest, the three everybody starts with.
14	- For the Mage and the Pyromancer, do one trip that's all about the biggest spell they've got, and one built around the cheap ones. Which was better, and which was more fun?
15	- For the Rogue, try Execute. For the Ranger, Call the Hounds. For the Mage, Blink or Mana Shield. The bots never want any of them, so is there a build where you would?
16	
17	- Set the bar, talents, gear and Auto up properly each time, talents in the class you're testing first. After each go, look at the end card and Last run, and `say` who did the work and whether one button was doing everything.
18	- When something makes you laugh, or annoys you, `say` it right then.
19	
20	Be straight with us. If something's worse than it was, boring, too strong, or doesn't do what its page says, that's what we need to hear.
21	
22	You have up to 75 calls and 20 runs. When you've had your fill, or the calls run out, write one `journal` entry about it, then finish with a report in under 450 words: a line or two on each thing you tried (how it went, the button that did the work, the button you never needed, what you'd change), anything that's still broken or dull, then the single change that'd help the most.
23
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
2. While you idle, use a build that hardly ever dies: something up front that can take a hit, something that heals, Catch Breath, and gear with Health and armor. It should be able to keep going forever.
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
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "notes; look"
```

```text
Call 1 of 75, run 0 of 20, about 0.0 hours played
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
| Sallow Fen | 59 to 72 | Getting hit through to my Health curses me, and then healing does very little | Guard: Guardian Spirit, and a Paladin's Holy Strike. (I did it with Iron Strike, which is gone.) Third try |
| Galecrown Spire | 70 to 80 | Archers and casters that blink away | Arcane Blast reaches them. Five tries in my first game, one in each since |
| Frostfang Pass | 77 to 87 | Hundreds and hundreds of wolves | Arcane Blast again. About 1,600 kills a run |
| The Deepvault | 85 to 95 | Not many guards, but each one is huge and heals itself. Fifteen tries, and I fell on floor 40 three times first | One big hit instead of area damage: Ranger for Aimed Shot, and War Cry so they hit softer |
| The Hollow Gate | 92 to 100 | A bit of everything, and I have to fight the Patron myself | Mage for packs, plate and blinkers, and somebody with Guard for the curse. (I used Iron Strike, which is gone. The Paladin has the Guard now.) Idle walks 39 floors, then stops at his door. First try, with no potions left and no mana |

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
- The Goose Herder's worth it. Nothing can hurt the goose, it soaks a third to a half of the hits, and it hardly needs a button. Good with a Rogue and a Druid (floor 223 of the Delve), and it makes a calm run of Frostfang.
- A Cartographer keeps two casters in mana just by walking about, but somebody has to stand in front. The Publican needs mana from someone else.
- Iron Strike's gone. The Warrior has Payback, which hits harder for every time I've been hit since the last one, and gives no Guard. Early on I need Bandage and potions until the Priest turns up. The Paladin's Holy Strike has the Guard.
- The Angler hooks things and drags them over, and gets mana for it. It did about half the damage from level 1. A boss doesn't move, I do. Good with a Paladin and a Ranger (floor 224).
- The Publican heals more than it looks. With an Angler and a Rogue paying for it, A Round was half my healing.
- I've had a go with all 24 classes now. The ones I'd miss: the Paymaster (coins instead of mana, and a hired man in front), the Fieldhand with a Ranger (the scarecrow takes two thirds of the hits), the Beekeeper (the bees do half the work), the Druid's wolf, and the Apothecary, who I swore I'd never pick.
- A Hexbow wants a bow. It was worth fifteen floors over a maul.
- The Clockmaker's a different class by hand. Save Midnight for when a boss is off balance.
- A Beastmaster can bring home nearly anything that's not a boss or an elite. It has to be under half Health, and there's a paw print over it when it's ready.
- "Harder hits from" and "Softer hits from" on the end card are where the Bard and the War Cry show up.
- When I put a new ability on the bar, have a look at Auto's order in the Training hall. An attack that's always ready never lets anything under it have a turn.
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
- The end card says what else got used, too, for things that don't do damage or heal. If something on my bar never gets used, the end card says why now. "Auto off" on the ability bar means Idle won't press it.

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
Millbrook | Biscuit | 258386 gold | Character level 100 | 21 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Guild Hall, Kennel, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
Empty lots (listed once): Chapterhouse, Library, Chapel, Barracks, Card den, Museum
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Orrin Gale, Ilse, Brenna
Your buildings: Handcart, 6 Storehouse, Glassblower (?), 4 Crop Plot (!), Icehouse (?), 3 Crab Pot, Smelter (?), Thresher (!), Restorer (?), Toolworks (!)
Bottom of the screen: Next: hand in your 27 finished jobs at the job board. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 39 Scrap, 318 Timber, 13 Heartwood, 73 Contraband, 18 Cinderstone, 90 Planks, 124 Steel, 11 Fittings, 60 Peat, 40 Bricks, 275 Stormglass, 29 Lenses, 384 Rime, 55 Cold Stores, 6 Goblin Peppers, 284 Relics, 228 Briar Mushrooms, 56 Void Shards
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "go Training hall; more"
```

```text
Call 2 of 75, run 0 of 20, about 0.0 hours played
That was all of it.
Training hall | Character level 100 | 21 talent points to spend | 258386 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Angler 100 | ✕ | Slot 2 | Cartographer 100 | ✕ | Slot 3 | Goose Herder 100 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Classes | Adventurer 100POINTS | always | Engine | Damage | Resilient | Utility | Engine makes mana | Warrior 100 | Rogue 100 | Esotericist 100 | Cartographer 100POINTS | slot 2 | Angler 100POINTS | slot 1 | Gambler 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Angler out | Its talent points come back to you to spend again. | Angler 100 Engine | Max level | Makes mana out of company. It's got a hook for anyone who'd rather stand at the back and shoot, so fights come to you, all of them, at once. Bring something that hits a crowd, and something to live through it. The Fisher teaches it at the Guild Hall. | Passive: On the Hook gives you 6 mana the first time an enemy gets next to you, and every time you drag one there. A boss gives you 2 a turn for as long as it's beside you. | Stat growth | +6 Health | +1 mana | +3 weapon damage | +2 spell power | Cast ON YOUR BAR 2 mana · 2 turn cooldown | Hook an enemy up to 6 til ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Angler 100 [4] ✕ [5] Slot 2 Cartographer 100 [6] ✕ [7] Slot 3 Goose Herder 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 21 [12] Last run [13] Adventurer 100POINTS always [14] Engine* [15] Damage [16] Resilient [17] Utility [18] Warrior 100 [19] Rogue 100 [20] Esotericist 100 [21] Cartographer 100POINTS slot 2 [22] Angler 100POINTS slot 1* [23] Gambler 100 [24] Take Angler out
```

### 5

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Take Angler out; press Resilient; press Warrior; more"
```

```text
Call 3 of 75, run 0 of 20, about 0.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 24 talent points to spend | 258386 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Cartographer 100 | ✕ | Slot 2 | Goose Herder 100 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 24 | Last run | Classes | Adventurer 100POINTS4 FOR YOUR BAR | always | Engine | Damage | Resilient | Utility | Resilient heals you, or keeps you behind Guard | Priest 100 | Paladin 100 | Apothecary 100 | Publican 100 | Mason 100 | Beekeeper 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Angler in slot 3 | Angler 100 Engine | Max level | Makes mana out of company. It's got a hook for anyone who'd rather stand at the back and shoot, so fights come to you, all of them, at once. Bring something that hits a crowd, and something to live through it. The Fisher teaches it at the Guild Hall. | Passive: On the Hook gives you 6 mana the first time an enemy gets next to you, and every time you drag one there. A boss gives you 2 a turn for as long as it's beside you. | Stat growth | +6 Health | +1 mana | +3 weapon damage | +2 spell power | Cast 2 mana · 2 turn cooldown | Hook an enemy up to 6 tiles away for 120%  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Cartographer 100 [4] ✕ [5] Slot 2 Goose Herder 100 [6] ✕ [7] Classes* [8] Ability bar 2 [9] Talents and builds 24 [10] Last run [11] Adventurer 100POINTS4 FOR YOUR BAR always [12] Engine [13] Damage [14] Resilient* [15] Utility [16] Priest 100 [17] Paladin 100 [18] Apothecary 100 [19] Publican 100 [20] Mason 100 [21] Beekeeper 100 [22] Put Angler in slot 3
```

### 6

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 4; press 6; press Engine; press Warrior"
```

```text
Call 4 of 75, run 0 of 20, about 0.0 hours played
Training hall | Character level 100 | 24 talent points to spend | 258386 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Empty. Pick a class from the list to fill it. | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 4 | Talents and builds 24 | Last run | Classes | Adventurer 100POINTS4 FOR YOUR BAR | always | Engine | Damage | Resilient | Utility | Engine makes mana | Warrior 100 | Rogue 100 | Esotericist 100 | Cartographer 100 | Angler 100 | Gambler 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Warrior in slot 1 | Warrior 100 Engine | Max level | A front-line fighter. Every hit it takes means more mana and a harder swing back, so it wants to be in the thick of it. It doesn't heal, and it doesn't make Guard, so bring something that does. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +7 Health | +2 armor | +4 weapon damage | Payback 3 mana · 2 turn cooldown | Hit an adjacent enemy for 120% weapon damage, plus 25% for every hit you've taken since you last used it, up to 5 hits. | War Cry 4 mana · 10 turn cooldown | Every enemy you can see within 3 tiles hits 30% so ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Classes* [4] Ability bar 4 [5] Talents and builds 24 [6] Last run [7] Adventurer 100POINTS4 FOR YOUR BAR always [8] Engine* [9] Damage [10] Resilient [11] Utility [12] Warrior 100* [13] Rogue 100 [14] Esotericist 100 [15] Cartographer 100 [16] Angler 100 [17] Gambler 100 [18] Put Warrior in slot 1
```

### 7

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Put Warrior in slot 1; press Resilient; press Priest; press Put Priest in slot 2; press Utility; press Bard; press Put Bard in slot 3; press Talents and builds; more"
```

```text
Call 5 of 75, run 0 of 20, about 0.0 hours played
...fter for 5 turns. | Charge 4 mana · 5 turn cooldown | Run at the first enemy in a line, up to 5 tiles away, and hit it for 150% weapon damage. It's stunned for 1 turn. | Cleave 5 mana · 3 turn cooldown | Hit every enemy next to you for 120% weapon damage, and get 1 mana back for each one. | Bloodlust 6 mana · 12 turn cooldown | For 6 turns, every hit you land heals 2 Health and gives you 1 mana.
Training hall | Character level 100 | 24 talent points to spend | 258386 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Bard POINTS | Bard tree · 0 points | Tier 1 | Another Chorus | 0 / 3 | Drinking Song heals another 1% when you start it, per rank. | + | − | Stage Legs | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | By the Beat | 0 / 2 | Marching Song and Lullaby recharge 1 turn faster per rank. | + | − | Good Lungs | 0 / 4 | +2 max mana per rank. | + | − | Earworm | Milestone | When you change songs, the last one carries on for 4 more turns. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | By Heart | 0 / 2 | Drinking Song and Work Song recharge 1 turn faster per rank. | + | − | Long Leather Coat | 0 / 4 | +1 armor per rank. | + | − | Crowd-pleaser | Milesto ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Priest POINTS [17] Bard POINTS* [18] + (Another Chorus) [19] + (Stage Legs) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [37] Delete [38] Build name [39] Save
```

### 8

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Reset all; press Warrior POINTS; more"
```

```text
Call 6 of 75, run 0 of 20, about 0.0 hours played
...ne | Starting any song heals you for 4% of your max Health. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Bigger Finish | 0 / 2 | Grand Finale lasts 1 turn longer per rank. | + | − | Swagger | 0 / 4 | +1 weapon damage and +1 spell power per rank. | + | − | Louder | Milestone | Marching Song makes you all hit 30% harder, instead of 25%. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Good Timing | 0 / 3 | +2% critical hit chance per rank. | + | − | Used to Rowdy Crowds | 0 / 3 | +4 max Health per rank. | + | − | Hecklers | Milestone | You hit dazed enemies 20% harder. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Quick Encore | 0 / 2 | Grand Finale recharges 3 turns faster per rank. | + | − | Sense of Drama | 0 / 4 | Critical hits do 5% more damage per rank. | + | − | Songs in the Round | Milestone | Lullaby's 30% softer now, and Drinking Song heals 1.5% a turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Bard's capstone trial | Double Bill | Milestone | Capstone. Two songs at a time: the last one you started, and the one before it. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 1
Training hall | Character level 100 | 33 talent points to spend | 258386 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 33 | Last run | Talents · 33 of 33 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Bard POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Payback hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Outnumbered | Milestone | You take 8% less damage for each enemy next to you after the fir ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 33* [12] Last run [13] Adventurer POINTS [14] Warrior POINTS* [15] Priest POINTS [16] Bard POINTS [17] + (Heavy Blows) [18] + (Thick Skin) [19] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [20] Delete [21] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [22] Delete [23] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [24] Delete [25] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [26] Delete [27] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [28] Delete [29] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [30] Delete [31] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [32] Delete [33] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [34] Delete [35] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [36] Delete [37] Build name [38] Save
```

### 9

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 17; press 17; press 17; press 18; press 18; press 18; press 20; press 20; press 20; more"
```

```text
Call 7 of 75, run 0 of 20, about 0.0 hours played
Button 20 was "Delete" when you last looked, and it's "− (Thick Skin)" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 27 talent points to spend | 258386 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 27 | Last run | Talents · 27 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Bard POINTS | Warrior tree · 6 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Payback hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Outnumbered | Yours | You take 8% less damage for each enemy next to you after the first, up ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 27* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS* [16] Priest POINTS [17] Bard POINTS [18] Reset [19] − (Heavy Blows) [20] − (Thick Skin) [21] + (Rallying Cry) [22] + (Battle Rhythm) [23] + (Wide Cleave) [24] + (Iron Skin) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [32] Delete [33] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [34] Delete [35] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [36] Delete [37] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [38] Delete [39] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [40] Delete [41] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [42] Delete [43] Build name [44] Save
```

### 10

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 22; press 22; press 22; press 21; press 21; press 21; more; more"
```

```text
Call 8 of 75, run 0 of 20, about 0.0 hours played
... to half. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Milestone | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Wide Arc | 0 / 3 | Payback also hits everything else next to you, for 15% of the damage per rank. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Milestone | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 2 mana for every enemy it reaches and winds Payback all the way up, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Ne
...cromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts | Delete | PalRogRan | Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts | Delete | WarApoRan | Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts · Apothecary 3 pts | Delete | AngMP | Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pts | Delete | Save | That opens a new tier, and Outnumbered comes free with it: You take 8% less damage for each enemy next to you after the first, up to half.
Training hall | Character level 100 | 21 talent points to spend | 258386 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 21 | Last run | Talents · 21 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Bard POINTS | Warrior tree · 12 points Reset | Tier 1 | Heavy Blows | 3 / 3 | Payback hits 10% harder per rank. (30% harder total) | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 3 / 3 | War Cry's weakening lasts 1 turn longer per rank. (3 turns longer total) | + | − | Battle Rhythm | 3 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. (+3 mana total) | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Outnumbered | Yours | You take 8% less damage for ea ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 21* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS* [16] Priest POINTS [17] Bard POINTS [18] Reset [19] − (Heavy Blows) [20] − (Thick Skin) [21] − (Rallying Cry) [22] − (Battle Rhythm) [23] + (Wide Cleave) [24] + (Iron Skin) [25] + (Weapon Master) [26] + (Intimidate) [27] + (Wide Arc) [28] + (Momentum) [29] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [30] Delete [31] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [32] Delete [33] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [34] Delete [35] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [36] Delete [37] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [38] Delete [39] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [40] Delete [41] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [42] Delete [43] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [44] Delete [45] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [46] Delete [47] Build name [48] Save
```

### 11

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Intimidate); press + (Intimidate); press + (Intimidate); press + (Wide Arc); press + (Wide Arc); press + (Wide Arc); press + (Second Wind); press + (Second Wind); press + (Second Wind); press Ability bar; more"
```

```text
Call 9 of 75, run 0 of 20, about 0.0 hours played
...ch enemy next to you after the first, up to half. | Free once tier 3 opens. | Tier 4 | Weapon Master | 0 / 3 | +1 weapon damage per rank. | + | − | Intimidate | 0 / 3 | War Cry makes enemies hit 5% softer per rank. | + | − | Blood Price | Yours | If you don't have the mana for an ability, you may pay 2 Health for each mana you're short. It can't take you below 1 Health. | Free once tier 4 opens. | Tier 5 | Wide Arc | 0 / 3 | Payback also hits everything else next to you, for 15% of the damage per rank. | + | − | Momentum | 0 / 3 | Per rank, Charge reaches 1 tile farther and hits 10% harder. | + | − | Berserker | Yours | The lower your Health, the harder you hit: +1% damage for every 2% of Health you're missing, from every class's attacks and spells. | Free once tier 5 opens. | Tier 6 | Spend 3 more points above | Retaliate | 0 / 3 | Anything that hits you in melee takes 2 damage per rank. | + | − | Second Wind | 0 / 3 | Heal 2 Health per kill, per rank. | + | − | Last Stand | Milestone | Once a floor, a hit that would kill you leaves you on 1 Health instead. | Free once tier 6 opens. | Tier 7 | Spend 6 more points above, and the Warrior's capstone trial | Warlord | Milestone | Capstone. War Cry gives you 2 mana for every enemy it reaches and winds Payback all the way up, and you have 15 more max Health. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 
Training hall | Character level 100 | 12 talent points to spend | 258386 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Ability bar · 5 / 5 | 1 | Payback | 3 mp | ✕ | 2 | War Cry | 4 mp | ✕ | 3 | Charge | 4 mp | ✕ | 4 | Cleave | 5 mp | ✕ | 5 | Bloodlust | 6 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 1 Payback 3 mp | 2 War Cry 4 mp | 3 Charge 4 mp | 4 Cleave 5 mp | 5 Bloodlust 6 mp | Priest | + Mend 4 mp | + Blessing 4 mp | + Guardian Spirit 7 mp | + Radiance 5 mp | + Consecrate 8 mp | Bard | + Marching Song 2 mp | + Lullaby 2 mp | + Drinking Song 2 mp | + Work Song 3 mp | + Grand Finale 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | War Cry Warrior | When: Always | ↑ | ↓ | On | Bloodlust Warrior | When: Always | ↑ | ↓ | On | Charge Warrior | When: Always | ↑ | ↓ | On | Cleave Warrior | When: Always | ↑ | ↓ | O ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 12 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Payback 3 mp [23] 2 War Cry 4 mp [24] 3 Charge 4 mp [25] 4 Cleave 5 mp [26] 5 Bloodlust 6 mp [27] + Mend 4 mp [28] + Blessing 4 mp [29] + Guardian Spirit 7 mp [30] + Radiance 5 mp [31] + Consecrate 8 mp [32] + Marching Song 2 mp [33] + Lullaby 2 mp [34] + Drinking Song 2 mp [35] + Work Song 3 mp [36] + Grand Finale 10 mp [37] Sort it for me [38] When: Always (War Cry) [39] ↓ (War Cry) [40] On (War Cry)* [41] When: Always (Bloodlust) [42] ↑ (Bloodlust) [43] ↓ (Bloodlust) [44] On (Bloodlust)* [45] When: Always (Charge) [46] ↑ (Charge) [47] ↓ (Charge) [48] On (Charge)* [49] When: Always (Cleave) [50] ↑ (Cleave) [51] ↓ (Cleave) [52] On (Cleave)* [53] When: Always (Payback) [54] ↑ (Payback) [55] On (Payback)*
```

### 12

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 3 Charge 4 mp; press 5 Bloodlust 6 mp; press + Mend 4 mp; press + Marching Song 2 mp; press Sort it for me; key Escape; press Menu; look"
```

```text
Call 10 of 75, run 0 of 20, about 0.0 hours played
Menu | Done O | How the game works | Auto and Idle | Display and sound | Hold F or the Auto button to play on autopilot, or tap it in Idle mode. These apply to every save slot. | Mode | On | Careful | Idle | Off | Hold F or the Auto button, and it plays until you let go. | Repeat | Off | On | Idle stops when the dungeon is done. | Health Potion | Never | Under 25% | Under 40% | Under 60% | Auto drinks a Health Potion once your Health drops under this. | Mana Potion | Never | Under 10% | Under 25% | Under 50% | In a fight, Auto drinks a Mana Potion once your mana drops under this. | Save for the boss | None | 1 of each | 2 of each | Auto drinks what you're carrying whenever it needs to. | Down the well | Keep going | Stop near the bottom | Stop at landings | In the Delve, Idle carries on until you fall. | Escape Scroll | Never | Under 15% | Under 25% | Auto never reads one. | Abilities | Off | On | Each turn Auto uses the first ability on your list that's ready and has something to do. When none does, it walks and swings. | Choose abilities | At Tobin's workshop: Travel journal (Saves your run partway), Hidden pocket (A pocket in your coat that nobody thinks to check).
BUTTONS: [1] Done O [2] How the game works [3] Auto and Idle* [4] Display and sound [5] On (Mode)* [6] Careful (Mode) [7] Idle (Mode) [8] Off (Mode) [9] Off (Repeat)* [10] On (Repeat) [11] Never (Health Potion) [12] Under 25% (Health Potion) [13] Under 40% (Health Potion)* [14] Under 60% (Health Potion) [15] Never (Mana Potion) [16] Under 10% (Mana Potion) [17] Under 25% (Mana Potion) [18] Under 50% (Mana Potion)* [19] None (Save for the boss)* [20] 1 of each (Save for the boss) [21] 2 of each (Save for the boss) [22] Keep going (Down the well)* [23] Stop near the bottom (Down the well) [24] Stop at landings (Down the well) [25] Never (Escape Scroll)* [26] Under 15% (Escape Scroll) [27] Under 25% (Escape Scroll) [28] Off (Abilities) [29] On (Abilities)* [30] Choose abilities
```

### 13

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Choose abilities; press Sort it for me; more"
```

```text
Call 11 of 75, run 0 of 20, about 0.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Auto abilities | Back Done O | Auto works down the abilities that are on and uses the first one that's ready with a target in range. Heals wait until you're missing that much Health, and abilities like Catch Breath until you're missing that much mana. An area attack that would only catch one enemy waits, if something else that's ready hits that one harder. Tap When under any of them to add conditions. Health under 50% is a common one for heals, and Would hit 2+ for area attacks. Auto skips the ability unless every condition holds. It only uses what's on your bar, moves like Blink aren't listed, and this list belongs to this character alone. | On your bar Sorted already | Mend Priest | When: Always | ↑ | ↓ | On | War Cry Warrior | When: Always | ↑ | ↓ | On | Marching Song Bard | When: Always | ↑ | ↓ | On | Cleave Warrior | When: Would hit 2+, or a boss | ↑ | ↓ | On | Payback Warrior | When: Always | ↑ | ↓ | On | Not on your bar | Throw Rock Adventurer | Off | Bandage Adventurer | Off | Catch Breath Adventurer | Off | Power Strike Adventurer | Off | Charge Warrior | When: Always | On | Bloodlust Warrior | When: Always | On | Blessing Priest | Off | Guardian Spirit Priest | Off | Radiance Priest | Off | Consecrate Priest | Off | Lullaby Bard | Off | Drinking Song Bard | Off | Work Song Bard | Off | Grand Finale Bard | Off
BUTTONS: [1] Back [2] Done O (greyed: Sorted already) [3] When: Always (Mend) [4] ↓ (Mend) [5] On (Mend)* [6] When: Always (War Cry) [7] ↑ (War Cry) [8] ↓ (War Cry) [9] On (War Cry)* [10] When: Always (Marching Song) [11] ↑ (Marching Song) [12] ↓ (Marching Song) [13] On (Marching Song)* [14] When: Would hit 2+, or a boss (Cleave) [15] ↑ (Cleave) [16] ↓ (Cleave) [17] On (Cleave)* [18] When: Always (Payback) [19] ↑ (Payback) [20] On (Payback)* [21] Off (Throw Rock) [22] Off (Bandage) [23] Off (Catch Breath) [24] Off (Power Strike) [25] When: Always (Charge) [26] On (Charge)* [27] When: Always (Bloodlust) [28] On (Bloodlust)* [29] Off (Blessing) [30] Off (Guardian Spirit) [31] Off (Radiance) [32] Off (Consecrate) [33] Off (Lullaby) [34] Off (Drinking Song) [35] Off (Work Song) [36] Off (Grand Finale)
```

### 14

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Sort it for me is one press and it put Cleave on Would hit 2+, or a boss - nice. Mend says Always though, which reads odd next to the advice to set a Health limit.; key Escape; key Escape; go Training hall; press Talents and builds; press Priest POINTS; look"
```

```text
Call 12 of 75, run 0 of 20, about 0.0 hours played
Noted.
Training hall | Character level 100 | 12 talent points to spend | 258386 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 12 | Last run | Talents · 12 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Bard POINTS | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 12* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Priest POINTS* [17] Bard POINTS [18] + (Greater Mend) [19] + (Devotion) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [37] Delete [38] Build name [39] Save
```

### 15

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Devotion); press + (Devotion); press + (Devotion); press + (Greater Mend); press + (Greater Mend); press + (Greater Mend); press Bard POINTS; press + (Stage Legs); press + (Stage Legs); press + (Stage Legs); press + (Another Chorus); press + (Another Chorus); press + (Another Chorus); key Escape; enter delve 91; idle"
```

```text
Call 13 of 75, run 0 of 20, about 0.0 hours played
You can't start from floor 91. The ladder tab says how far it goes.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
The old well | 258386 gold | Leave Esc | The bottom dropped out of it, and there's something under there that doesn't end. People are calling it the Delve. | Go down | The ladder | How deep | Climb down | to floor 181. It's level 91, well under you | Floor 1 | Floor 21 | Floor 41 | Floor 61 | Floor 81 | Floor 101 | Floor 121 | Floor 141 | Floor 161 | Floor 181 | The deepest you've been is floor 235. The ladder could go down to floor 200, once you've got what Tobin needs for it. | It's a long way between levels. It gets a level harder every 2 floors, and the floors are bigger than the ones you're used to. Each could be from any dungeon you've opened up. There's a boss every 5, and past every 10th floor there's a landing, where everything you've found goes up to town in the bucket. A fall only costs you what you've found since. | The gear's what you go down for. It's the level of the floor you found it on, however deep that is, and any boss can drop its own unique. There's a rare waiting the first time you get to each landing, and every 50 floors it's a unique. | Nothing down there drops supplies to build with, and you get about two thirds of the XP and gold you'd get from a dungeon in the same time. | Auto and Idle work down here. So does Repeat, and it carries on when you fall, because that's how most trips end.
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down [6] Floor 1 (Start from) [7] Floor 21 (Start from) [8] Floor 41 (Start from) [9] Floor 61 (Start from) [10] Floor 81 (Start from) [11] Floor 101 (Start from) [12] Floor 121 (Start from) [13] Floor 141 (Start from) [14] Floor 161 (Start from) [15] Floor 181 (Start from)*
```

### 16

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "enter delve 181; idle; look"
```

```text
Call 14 of 75, run 0 of 20, about 0.0 hours played
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Go down* [3] The ladder [4] How deep [5] Climb down [6] Floor 1 (Start from) [7] Floor 21 (Start from) [8] Floor 41 (Start from) [9] Floor 61 (Start from) [10] Floor 81 (Start from) [11] Floor 101 (Start from) [12] Floor 121 (Start from) [13] Floor 141 (Start from) [14] Floor 161 (Start from) [15] Floor 181 (Start from)*
```

### 17

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 5; idle; look"
```

```text
Call 15 of 75, run 1 of 20, about 0.1 hours played
You fell on floor 203 of the Delve (A Hollow Seer got you), so the run is over: 491 kills in all.
You fell | Back to town | A Hollow Seer got you | From floor 181 down to floor 203, which is level 102 | Your deepest is floor 235. | Kept 560,728 experience and 118 of 237 gold | Kept your best find: Jerkin of the Mind | Lost everything else you found since the last landing | Already up in the bucket: 1,168 gold and 13 items | 4 bosses beaten, and the Health you had left: The Fence on 185, 99% · The Ashen Marshal on 190, 83% · The Patron on 195, 95% · The White Stag on 200, 91% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 30 worth least for 1,420 gold. | Ashen Marshal's Plate | The Fence's Gloves | Hollow Tome | Crooked Amulet | Staff of the Fox | Bow of Precision | Mace of the Fox | Sturdy Leather Cap | Mace of Embers | Boots of Vigor | Jerkin of Embers | and 2 more | What did the work | Damage Payback 55%, Cleave 20%, Your weapon 17%, Burning 8% | Harder hits from Marching Song 18% | Healing Mend 79%, Kills 10%, Potions 7%, Crowd-pleaser 2%, Stairs 1% | Mana Getting hit 90%, Cleave 6%, Stairs 4%, Potions 1% | Hits taken by you 54%, Guard 46% | Softer hits from War Cry 28% | Hurt most by Hollow Seer 44%, Ice Archer ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 18

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Warrior trip from 181: fell on 203 to a Hollow Seer. Payback did 55 percent, Cleave 20 - one button plus a helper. War Cry got its 28 percent softer credit, I like that line.; press Back to town; go Training hall; press Last run; more"
```

```text
Call 16 of 75, run 1 of 20, about 0.1 hours played
Noted.
... 8%, Siege Archer 8%
Training hall | Character level 100 | 261092 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 203. You fell. | Damage 30,360 | Payback | 16,691 · 55% | Cleave | 6,053 · 20% | Your weapon | 5,219 · 17% | Burning | 2,397 · 8% | Harder hits from 5,553 | Marching Song | 5,553 · 18% | Healing 11,962 | Mend | 9,496 · 79% | Kills | 1,237 · 10% | Potions | 872 · 7% | Crowd-pleaser | 294 · 2% | Stairs | 63 · 1% | Mana 2,706 | Getting hit | 2,431 · 90% | Cleave | 158 · 6% | Stairs | 101 · 4% | Potions | 16 · 1% | Hits taken by 21,758 | You | 11,762 · 54% | Guard | 9,996 · 46% | Softer hits from 8,344 | War Cry | 8,344 · 28% | Hurt most by 11,762 | Hollow Seer | 5,121 · 44% | Ice Archer | 990 · 8% | Siege Archer | 984 · 8% | Fallen Knight | 944 · 8% | Storm Elemental | 849 · 7% | Crossbowman | 582 · 5% | Patron | 352 · 3% | Frost Wolf | 348 · 3% | Hollow Knight | 301 · 3% | Gate Wraith | 194 · 2% | White Stag | 181 · 2% | Snow Troll | 157 · 1% | Bandit Archer | 131 · 1% | Animated Armor | 72 · 1% | Banner Bearer | 60 · 1%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 19

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 8; press 6; press 4; press Classes; press Damage; press Mage; press Put Mage in slot 1; more"
```

```text
Call 17 of 75, run 1 of 20, about 0.1 hours played
That was all of it.
Training hall | Character level 100 | 33 talent points to spend | 261092 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar | Talents and builds 33 | Last run | Classes | Adventurer 100POINTS | always | Engine | Damage | Resilient | Utility | Damage kills things | Pyromancer 100 | Mage 100POINTS | slot 1 | Necromancer 100 | Ranger 100 | Hexbow 100 | Paymaster 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Mage out | Mage 100 Damage | Max level | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +3 spell power | +2 mana | Magic Missile Spell ON YOUR BAR 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 33–35 (4–6 base, +22 spell power, +25% spell damage) | Arcane Blast Spell ON YOUR BAR 7 mana · 2 turn cooldown | Goes off on an enemy up to 6 tiles away and hits everything in a 3x3 area. | Damage  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Classes* [6] Ability bar [7] Talents and builds 33 [8] Last run [9] Adventurer 100POINTS always [10] Engine [11] Damage* [12] Resilient [13] Utility [14] Pyromancer 100 [15] Mage 100POINTS slot 1* [16] Necromancer 100 [17] Ranger 100 [18] Hexbow 100 [19] Paymaster 100 [20] Take Mage out
```

### 20

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Resilient; press Paladin; press Put Paladin in slot 2; press Engine; press Rogue; press Put Rogue in slot 3; press Ability bar; more"
```

```text
Call 18 of 75, run 1 of 20, about 0.1 hours played
...34–38 (5–8 base, +22 spell power, +25% spell damage) | Blink ON YOUR BAR 4 mana · 8 turn cooldown | Teleport up to 4 tiles in a straight line, past enemies, to the farthest open tile. | Mana Shield ON YOUR BAR 3 mana · no cooldown | Raise a shield that takes hits on your mana before your Health, 1 mana for every 2 damage, once any Guard is gone. It stays up until you use it again or your mana runs out. | Starfall Spell ON YOUR BAR 14 mana · 12 turn cooldown | Hit every enemy you can see, all at once. Your spell power counts double. | Damage 60–63 (4–6 base, +44 spell power, +25% spell damage)
Training hall | Character level 100 | 33 talent points to spend | 261092 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 33 | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Arcane Blast | 7 mp | ✕ | 3 | Blink | 4 mp | ✕ | 4 | Mana Shield | 3 mp | ✕ | 5 | Starfall | 14 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | 1 Magic Missile 3 mp | 2 Arcane Blast 7 mp | 3 Blink 4 mp | 4 Mana Shield 3 mp | 5 Starfall 14 mp | Paladin | + Holy Strike 2 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing on your bar heals you. Bandage or Lay on Hands would. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Starfall Mage | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Always |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 33 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Magic Missile 3 mp [23] 2 Arcane Blast 7 mp [24] 3 Blink 4 mp [25] 4 Mana Shield 3 mp [26] 5 Starfall 14 mp [27] + Holy Strike 2 mp [28] + Lay on Hands 6 mp [29] + Shield Slam 4 mp [30] + Holy Wrath 7 mp [31] + Divine Shield 6 mp [32] + Backstab 2 mp [33] + Shadowstep 3 mp [34] + Mark for Death 3 mp [35] + Killing Spree 6 mp [36] + Execute 4 mp [37] Sort it for me [38] When: Always (Starfall) [39] ↓ (Starfall) [40] On (Starfall)* [41] When: Always (Arcane Blast) [42] ↑ (Arcane Blast) [43] ↓ (Arcane Blast) [44] On (Arcane Blast)* [45] When: Always (Magic Missile) [46] ↑ (Magic Missile) [47] ↓ (Magic Missile) [48] On (Magic Missile)* [49] When: Always (Mana Shield) [50] ↑ (Mana Shield) [51] On (Mana Shield)*
```

### 21

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 3 Blink 4 mp; press 4 Mana Shield 3 mp; press + Holy Strike 2 mp; press + Lay on Hands 6 mp; press Talents and builds; press Mage POINTS; more; more"
```

```text
Call 19 of 75, run 1 of 20, about 0.1 hours played
...↑ | ↓ | On | Magic Missile Mage | When: Always | ↑ | ↓ | On | Mana Shield Mage | When: Always | ↑ | ↓ | On
That was all of it.
Training hall | Character level 100 | 33 talent points to spend | 261092 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 33 | Last run | Talents · 33 of 33 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Paladin POINTS | Rogue POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback | Mil ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 33* [12] Last run [13] Adventurer POINTS [14] Mage POINTS* [15] Paladin POINTS [16] Rogue POINTS [17] + (Focus) [18] + (Deep Reserves) [19] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [20] Delete [21] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [22] Delete [23] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [24] Delete [25] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [26] Delete [27] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [28] Delete [29] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [30] Delete [31] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [32] Delete [33] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [34] Delete [35] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [36] Delete [37] Build name [38] Save
```

### 22

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); more; more"
```

```text
Call 20 of 75, run 1 of 20, about 0.1 hours played
...estone | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Milestone | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid 
...+ Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts | Delete | PalRogRan | Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts | Delete | WarApoRan | Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts · Apothecary 3 pts | Delete | AngMP | Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pts | Delete | Save
Training hall | Character level 100 | 24 talent points to spend | 261092 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Paladin POINTS | Rogue POINTS | Mage tree · 9 points Reset | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arca ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Paladin POINTS [17] Rogue POINTS [18] Reset [19] + (Focus) [20] + (Blastcraft) [21] − (Studious) [22] + (Long Blink) [23] + (Far Blink) [24] + (Wellspring) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [32] Delete [33] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [34] Delete [35] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [36] Delete [37] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [38] Delete [39] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [40] Delete [41] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [42] Delete [43] Build name [44] Save
```

### 23

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Wellspring); press + (Wellspring); press + (Wellspring); press + (Thrift); press + (Thrift); press + (Thrift); press + (Resonance); press + (Resonance); press + (Resonance); press Paladin POINTS; look; more"
```

```text
Call 21 of 75, run 1 of 20, about 0.1 hours played
...ne Feedback | Yours | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Yours | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Milestone | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Milestone | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer
Training hall | Character level 100 | 15 talent points to spend | 261092 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Paladin POINTS | Rogue POINTS | Paladin tree · 0 points | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Milestone | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS [16] Paladin POINTS* [17] Rogue POINTS [18] + (Fortitude) [19] + (Righteous) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [37] Delete [38] Build name [39] Save
```

### 24

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Mercy); press + (Mercy); press + (Mercy); press + (Benevolence); press + (Benevolence); press + (Benevolence); press Ability bar; press Sort it for me; more"
```

```text
Call 22 of 75, run 1 of 20, about 0.1 hours played
...Retribution | Milestone | While you have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike also heals you for a quarter of the damage. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Ready Shield | 0 / 3 | Shield Slam comes back 1 turn sooner per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Ro
Training hall | Character level 100 | 6 talent points to spend | 261092 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Arcane Blast | 4 mp | ✕ | 3 | Holy Strike | 2 mp | ✕ | 4 | Lay on Hands | 6 mp | ✕ | 5 | Starfall | 14 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | 1 Magic Missile 3 mp | 2 Arcane Blast 4 mp | + Blink 4 mp | + Mana Shield 3 mp | 5 Starfall 14 mp | Paladin | 3 Holy Strike 2 mp | 4 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Starfall Mage | When: Would hit 2+, or a boss | ↑ | ↓ | On | Arcane Blast Mage | When:  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 6 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Magic Missile 3 mp [23] 2 Arcane Blast 4 mp [24] + Blink 4 mp [25] + Mana Shield 3 mp [26] 5 Starfall 14 mp [27] 3 Holy Strike 2 mp [28] 4 Lay on Hands 6 mp [29] + Shield Slam 4 mp [30] + Holy Wrath 7 mp [31] + Divine Shield 6 mp [32] + Backstab 2 mp [33] + Shadowstep 3 mp [34] + Mark for Death 3 mp [35] + Killing Spree 6 mp [36] + Execute 4 mp (greyed: Sorted already) [37] When: Always (Lay on Hands) [38] ↓ (Lay on Hands) [39] On (Lay on Hands)* [40] When: Would hit 2+, or a boss (Starfall) [41] ↑ (Starfall) [42] ↓ (Starfall) [43] On (Starfall)* [44] When: Would hit 2+, or a boss (Arcane Blast) [45] ↑ (Arcane Blast) [46] ↓ (Arcane Blast) [47] On (Arcane Blast)* [48] When: Always (Magic Missile) [49] ↑ (Magic Missile) [50] ↓ (Magic Missile) [51] On (Magic Missile)* [52] When: Always (Holy Strike) [53] ↑ (Holy Strike) [54] On (Holy Strike)*
```

### 25

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Sort it for me put Holy Strike BELOW Magic Missile, which is always ready and free of cooldown, so my only quick heal would never get a turn. The panel warns about exactly that. I moved it up by hand.; press ↑ (Holy Strike); key Escape; enter delve 181; press 5; idle"
```

```text
Call 23 of 75, run 2 of 20, about 0.2 hours played
Noted.
You fell on floor 205 of the Delve (The Patron got you), so the run is over: 822 kills in all.
You fell | Back to town | The Patron got you | From floor 181 down to floor 205, which is level 103 | Your deepest is floor 235. | Kept 541,995 experience and 149 of 298 gold | Kept your best find: Restless Chain Shirt | Lost everything else you found since the last landing | Already up in the bucket: 1,273 gold and 18 items | 4 bosses beaten, and the Health you had left: The Mire Mother on 185, 100% · The Patron on 190, 100% · The Storm Warden on 195, 96% · The White Stag on 200, 100% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The stray following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 19 worth least for 875 gold. | Mudlark Waders | The Patron's Crown | Solemn Staff | Iron Mace | Tome of Embers | Buckler of Embers | Amulet of Embers | Greataxe of Precision | Buckler of Embers | Leather Cap of the Scholar | Gloves of Vigor | and 7 more | What did the work | Damage Arcane Blast 31%, Magic Missile 20%, Starfall 19%, Holy Strike 16%, Your weapon 6% | Healing Potions 43%, Lay on Hands 25%, Holy Strike 20%, Stairs 11% | Mana Kills 40%, Critical hits 26%, Arcane Feedback 22%, Stairs 10%, Potions 3% | Hits taken by Guard 55%, you 45% ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 26

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Starfall trip reached 205, died to the Patron. Arcane Blast 31, Missile 20, Starfall 19 - the big button was third, no single button did it all. Lay on Hands and Starfall both felt like events though.; press Back to town; go Training hall; press Ability bar; press 5 Starfall 14 mp; press + Mana Shield 3 mp; press Talents and builds; press Mage POINTS; press Reset; press + (Focus); press + (Focus); press + (Focus); press + (Deep Reserves); press + (Deep Reserves); press + (Deep Reserves); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); look"
```

```text
Call 24 of 75, run 2 of 20, about 0.2 hours played
Noted.
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 100 | 17 talent points to spend | 263389 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 17 | Last run | Talents · 17 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Paladin POINTS | Rogue POINTS | Mage tree · 7 points Reset | Tier 1 | Focus | 3 / 3 | Magic Missile does 1 more damage per rank. (+3 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 1 / 3 | Spells from any class do 5% more damage per rank. (5% more total) | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Fee ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 17* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Paladin POINTS [17] Rogue POINTS [18] Reset [19] − (Focus) [20] − (Deep Reserves) [21] + (Arcane Mind) [22] − (Arcane Mind) [23] + (Blastcraft) [24] + (Studious) [25] + (Long Blink) [26] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [27] Delete [28] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [29] Delete [30] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [31] Delete [32] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [33] Delete [34] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [35] Delete [36] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [37] Delete [38] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [39] Delete [40] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [41] Delete [42] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [43] Delete [44] Build name [45] Save
```

### 27

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Arcane Mind); press + (Arcane Mind); press + (Studious); press + (Studious); press + (Studious); press + (Wellspring); press + (Wellspring); press + (Wellspring); press + (Thrift); press + (Thrift); press + (Thrift); press + (Attunement); press + (Attunement); press + (Attunement); press Ability bar; press Sort it for me"
```

```text
Call 25 of 75, run 2 of 20, about 0.2 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 3 talent points to spend | 263389 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Arcane Blast | 4 mp | ✕ | 3 | Holy Strike | 2 mp | ✕ | 4 | Lay on Hands | 6 mp | ✕ | 5 | Mana Shield | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Mage | 1 Magic Missile 3 mp | 2 Arcane Blast 4 mp | + Blink 4 mp | 5 Mana Shield 3 mp | + Starfall 14 mp | Paladin | 3 Holy Strike 2 mp | 4 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Would hit 2+, or a boss | ↑ | ↓ | On | Holy Strike Paladin  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 3 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 1 Magic Missile 3 mp [23] 2 Arcane Blast 4 mp [24] + Blink 4 mp [25] 5 Mana Shield 3 mp [26] + Starfall 14 mp [27] 3 Holy Strike 2 mp [28] 4 Lay on Hands 6 mp [29] + Shield Slam 4 mp [30] + Holy Wrath 7 mp [31] + Divine Shield 6 mp [32] + Backstab 2 mp [33] + Shadowstep 3 mp [34] + Mark for Death 3 mp [35] + Killing Spree 6 mp [36] + Execute 4 mp (greyed: Sorted already) [37] When: Always (Lay on Hands) [38] ↓ (Lay on Hands) [39] On (Lay on Hands)* [40] When: Would hit 2+, or a boss (Arcane Blast) [41] ↑ (Arcane Blast) [42] ↓ (Arcane Blast) [43] On (Arcane Blast)* [44] When: Always (Holy Strike) [45] ↑ (Holy Strike) [46] ↓ (Holy Strike) [47] On (Holy Strike)* [48] When: Always (Mana Shield) [49] ↑ (Mana Shield) [50] ↓ (Mana Shield) [51] On (Mana Shield)* [52] When: Always (Magic Missile) [53] ↑ (Magic Missile) [54] On (Magic Missile)*
```

### 28

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Talents and builds; press Mage POINTS; press + (Resonance); press + (Resonance); press + (Resonance); key Escape; enter delve 181; press 5; idle"
```

```text
Call 26 of 75, run 3 of 20, about 0.4 hours played
You fell on floor 214 of the Delve (An Antlered Stag got you), so the run is over: 727 kills in all.
You fell | Back to town | An Antlered Stag got you | From floor 181 down to floor 214, which is level 107 | Your deepest is floor 235. | Kept 623,220 experience and 89 of 178 gold | Kept your best find: Ring of the Mind | Lost everything else you found since the last landing | Already up in the bucket: 2,021 gold and 26 items | 6 bosses beaten, and the Health you had left: The Bandit Captain on 185, 100% · The Forgemaster on 190, 59% · The Storm Warden on 195, 94% · The Heartrot on 200, 77% · The Forgemaster on 205, 78% · The Patron on 210, 89% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 27 worth least for 1,269 gold. | Hungering Edge | Band of First Blood | Midnight Bow | Spiteful Buckler | Lucky Gloves | Bitter Staff | Restless Bow | Faithful Maul | Honest Greataxe | Maul of the Fox | Short Sword of Embers | and 15 more | What did the work | Damage Arcane Blast 36%, Magic Missile 26%, Your weapon 13%, Holy Strike 12%, Spell Echo 8% | Healing Holy Strike 31%, Potions 29%, Stairs 26%, Lay on Hands 15% | Mana Kills 44%, Critical hits 27%, Stairs 15%, Potions 7%, Arcane ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 29

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Cheap Mage: floor 214 against 205 for Starfall. Arcane Blast 36, Missile 26. The big spell lost, though it was one go each.; press Back to town; go Training hall; press Last run; more"
```

```text
Call 27 of 75, run 3 of 20, about 0.4 hours played
Noted.
... Feedback 7% | Hits taken by Guard 59%, you 36%, Mana Shield 5% | Hurt most by Storm Elemental 21%, Rotwood Treant 12%, Patron 12%
Training hall | Character level 100 | 266768 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Mage 100 | ✕ | Slot 2 | Paladin 100 | ✕ | Slot 3 | Rogue 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 214. You fell. | Damage 48,701 | Arcane Blast | 17,725 · 36% | Magic Missile | 12,750 · 26% | Your weapon | 6,294 · 13% | Holy Strike | 5,687 · 12% | Spell Echo | 3,677 · 8% | Retribution | 2,188 · 4% | Burning | 380 · 1% | Healing 2,145 | Holy Strike | 666 · 31% | Potions | 612 · 29% | Stairs | 547 · 26% | Lay on Hands | 320 · 15% | Mana 1,993 | Kills | 874 · 44% | Critical hits | 547 · 27% | Stairs | 293 · 15% | Potions | 145 · 7% | Arcane Feedback | 134 · 7% | Hits taken by 5,733 | Guard | 3,411 · 59% | You | 2,062 · 36% | Mana Shield | 260 · 5% | Hurt most by 2,062 | Storm Elemental | 428 · 21% | Rotwood Treant | 248 · 12% | Patron | 247 · 12% | Ash Cultist | 167 · 8% | Forgemaster | 145 · 7% | Ice Archer | 143 · 7% | Initiate | 133 · 6% | Voidling | 102 · 5% | Marsh Lurker | 68 · 3% | Antlered Stag | 63 · 3% | Storm Warden | 60 · 3% | Heartrot | 59 · 3% | Animated Armor | 58 · 3% | Snow Troll | 45 · 2% | Bog Witch | 29 · 1% | Fire Beetle | 27 · 1% | Sap Sprite | 23 · 1% | Drowned | 17 · 1%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Mage 100 [4] ✕ [5] Slot 2 Paladin 100 [6] ✕ [7] Slot 3 Rogue 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 30

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Mana Shield on Auto ate 260 of 5,733 damage, 5 percent, because Paladin Guard gets hit first. On a Guard team it is nearly a wasted slot.; press 4; press Classes; press Damage; press Pyromancer; press Put Pyromancer in slot 1; press Ability bar; more"
```

```text
Call 28 of 75, run 3 of 20, about 0.4 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 24 talent points to spend | 266768 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 24 | Last run | Classes | Adventurer 100POINTS4 FOR YOUR BAR | always | Engine | Damage | Resilient | Utility | Damage kills things | Pyromancer 100 | Mage 100 | Necromancer 100 | Ranger 100 | Hexbow 100 | Paymaster 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Pyromancer in slot 3 | Pyromancer 100 Damage | Max level | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +2 spell power | +0% crit per level (+2.8% for you) | Firebolt Spell 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 3–5, plus your spell power · Burning 2 a turn for 3 turns | Fireball Spell 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles away. Everything in the 3x3 blast gets hit and starts Burning. Your spell power counts half as much again. | Damage ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Classes* [8] Ability bar 3 [9] Talents and builds 24 [10] Last run [11] Adventurer 100POINTS4 FOR YOUR BAR always [12] Engine [13] Damage* [14] Resilient [15] Utility [16] Pyromancer 100* [17] Mage 100 [18] Necromancer 100 [19] Ranger 100 [20] Hexbow 100 [21] Paymaster 100 [22] Put Pyromancer in slot 3
```

### 31

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Put Pyromancer in slot 3; more; more"
```

```text
Call 29 of 75, run 3 of 20, about 0.4 hours played
... 4–7, plus your spell power · Burning 2 a turn for 3 turns | Wildfire 6 mana · 6 turn cooldown | Every Burning enemy you can see takes twice its remaining Burn damage at once, and then the fire jumps to whatever's standing next to it, Burning for 2 a turn. | Flashfire Spell 8 mana · 8 turn cooldown | Fire bursts out of you. Every enemy you can see within 2 tiles takes a hit and starts Burning for 3 a turn over 3 turns. Your spell power counts half as much again. | Damage 5–8, plus your spell power · Burning 3 a turn for 3 turns | Firestorm Spell 14 mana · 12 turn cooldown | Set a 5x5 area alight. Everything in it takes heavy damage and starts Burning. Your spell power counts double. | Damage 6–10, plus your spell power · Burning 3 a turn for 3 turns
That was all of it.
Training hall | Character level 100 | 24 talent points to spend | 266768 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Pyromancer 100 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Classes | Adventurer 100POINTS | always | Engine | Damage | Resilient | Utility | Damage kills things | Pyromancer 100POINTS | slot 3 | Mage 100 | Necromancer 100 | Ranger 100 | Hexbow 100 | Paymaster 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Pyromancer out | Pyromancer 100 Damage | Max level | Sets things on fire, ideally several at once. Spends more mana doing it than anyone else. | Passive: Your hits do 10% more damage to Burning enemies. | Stat growth | +2 spell power | +0% crit per level (+2.8% for you) | Firebolt Spell ON YOUR BAR 3 mana · no cooldown | Hit an enemy up to 6 tiles away and set it Burning for 2 damage a turn over 3 turns. | Damage 27–29 (3–5 base, +23 spell power, +5% spell damage) · Burning 10 a turn for 3 turns (2 base, +a third of your spell power) | Fireball Spell ON YOUR BAR 8 mana · 3 turn cooldown | Goes off on an enemy up to 6 tiles away. Everything in the 3x3 blast gets hit and starts Burni ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Pyromancer 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 24 [12] Last run [13] Adventurer 100POINTS always [14] Engine [15] Damage* [16] Resilient [17] Utility [18] Pyromancer 100POINTS slot 3* [19] Mage 100 [20] Necromancer 100 [21] Ranger 100 [22] Hexbow 100 [23] Paymaster 100 [24] Take Pyromancer out
```

### 32

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Ability bar; more; press Talents and builds; press Pyromancer POINTS; more"
```

```text
Call 30 of 75, run 3 of 20, about 0.4 hours played
...ng. Your spell power counts half as much again. | Damage 41–44 (4–7 base, +35 spell power, +5% spell damage) · Burning 14 a turn for 3 turns (2 base, +a third of your spell power) | Wildfire ON YOUR BAR 6 mana · 6 turn cooldown | Every Burning enemy you can see takes twice its remaining Burn damage at once, and then the fire jumps to whatever's standing next to it, Burning for 2 a turn. | Flashfire Spell 8 mana · 8 turn cooldown | Fire bursts out of you. Every enemy you can see within 2 tiles takes a hit and starts Burning for 3 a turn over 3 turns. Your spell power counts half as much again. | Damage 42–45 (5–8 base, +35 spell power, +5% spell damage) · Burning 15 a turn for 3 turns (3 base, +a third of your spell power) | Firestorm Spell 14 mana · 12 turn cooldown | Set a 5x5 area alight. Everything in it takes heavy damage and starts Burning. Your spell power counts double. | Damage 55–59 (6–10 base, +46 spell power, +5% spell damage) · Burning 18 a turn for 3 turns (3 base, +a third of your spell power)
That was all of it.
Training hall | Character level 100 | 24 talent points to spend | 266768 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Pyromancer 100 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Pyromancer POINTS | Pyromancer tree · 0 points | Tier 1 | Kindling | 0 / 3 | Firebolt's Burn does 1 more damage a turn per rank. | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Spend 3 more points above | Pyre | 0 / 3 | Your hits do 5% more damage to Burning enemies per rank. | + | − | Slow Burn | 0 / 3 | Firebolt Burns 1 turn longer per rank. | + | − | Bigger Boom | Milestone | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Pyromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Rogue POINTS [17] Pyromancer POINTS* [18] + (Kindling) [19] + (Hot Hands) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [37] Delete [38] Build name [39] Save
```

### 33

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Kindling); press + (Kindling); press + (Kindling); press + (Pyre); press + (Pyre); press + (Pyre); press + (Slow Burn); press + (Slow Burn); press + (Slow Burn); more; more"
```

```text
Call 31 of 75, run 3 of 20, about 0.4 hours played
.... | + | − | Fuel | Milestone | Gain 2 mana whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 0 / 3 | Fireball does 1 more damage per rank. | + | − | Fire Eater | Milestone | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Ember Soul | 0 / 3 | +4 max mana per rank. | + | − | Kindled Mind | 0 / 3 | +1 spell power per rank. | + | − | Firebrand | Milestone | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 0 / 3 | Wildfire costs 1 less mana per rank. | + | − | Conflagration | Milestone | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delet
...e | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts | Delete | PalRogRan | Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts | Delete | WarApoRan | Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts · Apothecary 3 pts | Delete | AngMP | Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pts | Delete | Save
Training hall | Character level 100 | 15 talent points to spend | 266768 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Pyromancer 100 | ✕ | Classes | Ability bar | Talents and builds 15 | Last run | Talents · 15 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Pyromancer POINTS | Pyromancer tree · 9 points Reset | Tier 1 | Kindling | 3 / 3 | Firebolt's Burn does 1 more damage a turn per rank. (+3 a turn total) | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Pyre | 3 / 3 | Your hits do 5% more damage to Burning enemies per rank. (15% more total) | + | − | Slow Burn | 3 / 3 | Firebolt Burns 1 turn longer per rank. (3 turns longer total) | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Searing | 0 / 3 | Firebolt does 1 more damage per rank. | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Pyromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 15* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Rogue POINTS [17] Pyromancer POINTS* [18] Reset [19] + (Hot Hands) [20] − (Pyre) [21] − (Slow Burn) [22] + (Searing) [23] + (Heat Shield) [24] + (Spreading Flame) [25] + (Combustion) [26] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [27] Delete [28] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [29] Delete [30] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [31] Delete [32] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [33] Delete [34] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [35] Delete [36] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [37] Delete [38] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [39] Delete [40] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [41] Delete [42] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [43] Delete [44] Build name [45] Save
```

### 34

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Combustion); press + (Combustion); press + (Combustion); press + (Ember Soul); press + (Ember Soul); press + (Ember Soul); press + (Stoked); press + (Stoked); press + (Stoked); press + (Kindled Mind); press + (Kindled Mind); press + (Kindled Mind); press + (Searing); press + (Searing); press + (Searing); press Ability bar"
```

```text
Call 32 of 75, run 3 of 20, about 0.4 hours played
Training hall | Character level 100 | 266768 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Pyromancer 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Fireball | 8 mp | ✕ | 2 | Wildfire | 3 mp | ✕ | 3 | Holy Strike | 2 mp | ✕ | 4 | Lay on Hands | 6 mp | ✕ | 5 | Firebolt | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 3 Holy Strike 2 mp | 4 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Pyromancer | 5 Firebolt 3 mp | 1 Fireball 8 mp | 2 Wildfire 3 mp | + Flashfire 8 mp | + Firestorm 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Wildfire Pyromancer | When: Always | ↑ | ↓ | On | Fireball Pyromancer | When: Always | ↑ | ↓ | On | Holy Strike Paladin | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Pyromancer 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Holy Strike 2 mp [23] 4 Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] + Holy Wrath 7 mp [26] + Divine Shield 6 mp [27] + Backstab 2 mp [28] + Shadowstep 3 mp [29] + Mark for Death 3 mp [30] + Killing Spree 6 mp [31] + Execute 4 mp [32] 5 Firebolt 3 mp [33] 1 Fireball 8 mp [34] 2 Wildfire 3 mp [35] + Flashfire 8 mp [36] + Firestorm 14 mp [37] Sort it for me [38] When: Always (Lay on Hands) [39] ↓ (Lay on Hands) [40] On (Lay on Hands)* [41] When: Always (Wildfire) [42] ↑ (Wildfire) [43] ↓ (Wildfire) [44] On (Wildfire)* [45] When: Always (Fireball) [46] ↑ (Fireball) [47] ↓ (Fireball) [48] On (Fireball)* [49] When: Always (Holy Strike) [50] ↑ (Holy Strike) [51] ↓ (Holy Strike) [52] On (Holy Strike)* [53] When: Always (Firebolt) [54] ↑ (Firebolt) [55] On (Firebolt)*
```

### 35

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 1 Fireball 8 mp; press + Firestorm 14 mp; press Sort it for me; more"
```

```text
Call 33 of 75, run 3 of 20, about 0.4 hours played
... When: Always | ↑ | ↓ | On | Firebolt Pyromancer | When: Always | ↑ | ↓ | On
Training hall | Character level 100 | 266768 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Pyromancer 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Firestorm | 14 mp | ✕ | 2 | Wildfire | 3 mp | ✕ | 3 | Holy Strike | 2 mp | ✕ | 4 | Lay on Hands | 6 mp | ✕ | 5 | Firebolt | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 3 Holy Strike 2 mp | 4 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Pyromancer | 5 Firebolt 3 mp | + Fireball 8 mp | 2 Wildfire 3 mp | + Flashfire 8 mp | 1 Firestorm 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Firestorm Pyromancer | When: Would hit 2+, or a boss | ↑ | ↓ | On | Wildfire Pyromancer | When: Would hit 2+, or a boss ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Pyromancer 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Holy Strike 2 mp [23] 4 Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] + Holy Wrath 7 mp [26] + Divine Shield 6 mp [27] + Backstab 2 mp [28] + Shadowstep 3 mp [29] + Mark for Death 3 mp [30] + Killing Spree 6 mp [31] + Execute 4 mp [32] 5 Firebolt 3 mp [33] + Fireball 8 mp [34] 2 Wildfire 3 mp [35] + Flashfire 8 mp [36] 1 Firestorm 14 mp (greyed: Sorted already) [37] When: Always (Lay on Hands) [38] ↓ (Lay on Hands) [39] On (Lay on Hands)* [40] When: Would hit 2+, or a boss (Firestorm) [41] ↑ (Firestorm) [42] ↓ (Firestorm) [43] On (Firestorm)* [44] When: Would hit 2+, or a boss (Wildfire) [45] ↑ (Wildfire) [46] ↓ (Wildfire) [47] On (Wildfire)* [48] When: Always (Holy Strike) [49] ↑ (Holy Strike) [50] ↓ (Holy Strike) [51] On (Holy Strike)* [52] When: Always (Firebolt) [53] ↑ (Firebolt) [54] On (Firebolt)*
```

### 36

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "key Escape; enter delve 181; press 5; idle; press Back to town; go Training hall; press Last run"
```

```text
Call 34 of 75, run 4 of 20, about 0.6 hours played
You fell on floor 215 of the Delve (The Patron got you), so the run is over: 704 kills in all.
Training hall | Character level 100 | 269785 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Pyromancer 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 215. You fell. | Damage 46,851 | Firebolt | 17,618 · 38% | Holy Strike | 9,117 · 19% | Firestorm | 8,261 · 18% | Burning | 6,242 · 13% | Retribution | 3,102 · 7% | Your weapon | 1,743 · 4% | Wildfire | 768 · 2% | Healing 3,661 | Holy Strike | 1,579 · 43% | Potions | 816 · 22% | Lay on Hands | 681 · 19% | Stairs | 585 · 16% | Mana 2,619 | Kills | 1,534 · 59% | Critical hits | 596 · 23% | Stairs | 198 · 8% | Fire Eater | 186 · 7% | Potions | 105 · 4% | Hits taken by 8,747 | Guard | 5,783 · 66% | You | 2,964 · 34% | Hurt most by 2,964 | Siege Archer | 595 · 20% | Patron | 454 · 15% | Fallen Knight | 372 · 13% | Hollow Knight | 349 · 12% | Crossbowman | 246 · 8% | Storm Warden | 156 · 5% | Storm Elemental | 151 · 5% | Ice Archer | 129 · 4% | Fire Beetle | 81 · 3% | Bandit Captain | 76 · 3% | Bandit Archer | 74 · 2% | Forgemaster | 67 · 2% | Heartrot | 58 · 2% | Ember Bat | 58 · 2% | Hollow Seer | 35 · 1% | Initiate | 32 · 1%
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Pyromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 37

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Firestorm Pyro: floor 215, but Firebolt still did 38 percent to Firestorm 18. Wildfire got 2 percent - Auto only fires it at 2 plus and it barely matters.; press Ability bar; press 1 Firestorm 14 mp; press + Mark for Death 3 mp; press Talents and builds; press Pyromancer POINTS; press − (Combustion); press − (Combustion); press − (Combustion); press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press Ability bar; press Sort it for me; more"
```

```text
Call 35 of 75, run 4 of 20, about 0.6 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 269785 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Pyromancer 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Talents · 0 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Paladin | Rogue | Pyromancer | Pyromancer tree · 24 points Reset | Tier 1 | Kindling | 3 / 3 | Firebolt's Burn does 1 more damage a turn per rank. (+3 a turn total) | + | − | Hot Hands | 0 / 3 | Your weapon hits set enemies Burning for 1 a turn per rank. | + | − | Tier 2 | Pyre | 3 / 3 | Your hits do 5% more damage to Burning enemies per rank. (15% more total) | + | − | Slow Burn | 3 / 3 | Firebolt Burns 1 turn longer per rank. (3 turns longer total) | + | − | Bigger Boom | Yours | Fireball's blast grows to 5x5. | Free once tier 2 opens. | Tier 3 | Searing | 3 / 3 | Firebolt does 1 more damage per rank. (+3 damage total) | + | − | Heat Shield | 0 / 3 | Anything that hits you in melee starts Burning for 1 a turn per rank. | + | − | Fuel | Yours | Gain 2 man ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Pyromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Last run [13] Reset all [14] Adventurer [15] Paladin [16] Rogue [17] Pyromancer* [18] Reset [19] − (Pyre) [20] − (Slow Burn) [21] − (Searing) [22] − (Combustion) [23] − (Ember Soul) [24] − (Kindled Mind) [25] − (Stoked) [26] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [27] Delete [28] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [29] Delete [30] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [31] Delete [32] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [33] Delete [34] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [35] Delete [36] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [37] Delete [38] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [39] Delete [40] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [41] Delete [42] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [43] Delete [44] Build name [45] Save
```

### 38

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 22; press 22; press 22; press + (Hot Hands); press + (Hot Hands); press + (Hot Hands); press Ability bar; press Sort it for me; more"
```

```text
Call 36 of 75, run 4 of 20, about 0.6 hours played
...a whenever a Burning enemy dies. | Free once tier 3 opens. | Tier 4 | Spreading Flame | 0 / 3 | Fire that Wildfire spreads Burns 1 harder per rank. | + | − | Combustion | 3 / 3 | Fireball does 1 more damage per rank. (+3 damage total) | + | − | Fire Eater | Yours | At the end of each turn, gain 1 mana for every Burning enemy within 3 tiles of you. | Free once tier 4 opens. | Tier 5 | Ember Soul | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Kindled Mind | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Firebrand | Yours | Every ability that hits an enemy also sets it Burning for 2 a turn, from any class. | Free once tier 5 opens. | Tier 6 | Ashen Skin | 0 / 3 | +4 max Health per rank. | + | − | Stoked | 3 / 3 | Wildfire costs 1 less mana per rank. (3 less mana total) | + | − | Conflagration | Yours | Fire that Wildfire spreads Burns 2 turns longer. | Free once tier 6 opens. | Tier 7 | the Pyromancer's capstone trial | Living Flame | Milestone | Capstone. When a Burning enemy dies, its fire jumps to everything next to it, and your hits do 15% more damage to Burning enemies. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts | De
Training hall | Character level 100 | 269785 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Pyromancer 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Mark for Death | 3 mp | ✕ | 2 | Wildfire | 3 mp | ✕ | 3 | Holy Strike | 2 mp | ✕ | 4 | Lay on Hands | 6 mp | ✕ | 5 | Firebolt | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 3 Holy Strike 2 mp | 4 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | 1 Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Pyromancer | 5 Firebolt 3 mp | + Fireball 8 mp | 2 Wildfire 3 mp | + Flashfire 8 mp | + Firestorm 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Wildfire Pyromancer | When: Would hit 2+, or a boss | ↑ | ↓ | On | Mark for Death Rogue | When: Always | ↑ | ↓ | On ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Pyromancer 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Holy Strike 2 mp [23] 4 Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] + Holy Wrath 7 mp [26] + Divine Shield 6 mp [27] + Backstab 2 mp [28] + Shadowstep 3 mp [29] 1 Mark for Death 3 mp [30] + Killing Spree 6 mp [31] + Execute 4 mp [32] 5 Firebolt 3 mp [33] + Fireball 8 mp [34] 2 Wildfire 3 mp [35] + Flashfire 8 mp [36] + Firestorm 14 mp (greyed: Sorted already) [37] When: Always (Lay on Hands) [38] ↓ (Lay on Hands) [39] On (Lay on Hands)* [40] When: Would hit 2+, or a boss (Wildfire) [41] ↑ (Wildfire) [42] ↓ (Wildfire) [43] On (Wildfire)* [44] When: Always (Mark for Death) [45] ↑ (Mark for Death) [46] ↓ (Mark for Death) [47] On (Mark for Death)* [48] When: Always (Holy Strike) [49] ↑ (Holy Strike) [50] ↓ (Holy Strike) [51] On (Holy Strike)* [52] When: Always (Firebolt) [53] ↑ (Firebolt) [54] On (Firebolt)*
```

### 39

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "key Escape; enter delve 181; press 5; idle; press Back to town; go Training hall; press Last run"
```

```text
Call 37 of 75, run 5 of 20, about 0.8 hours played
You fell on floor 225 of the Delve (The Fence got you), so the run is over: 862 kills in all.
Training hall | Character level 100 | 274243 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Pyromancer 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 225. You fell. | Damage 77,958 | Firebolt | 38,090 · 49% | Holy Strike | 20,114 · 26% | Burning | 11,006 · 14% | Retribution | 4,557 · 6% | Wildfire | 2,135 · 3% | Your weapon | 2,056 · 3% | Harder hits from 5,826 | Mark for Death | 5,826 · 7% | Healing 6,988 | Holy Strike | 2,586 · 37% | Lay on Hands | 2,547 · 36% | Potions | 1,122 · 16% | Stairs | 733 · 10% | Mana 4,808 | Kills | 3,083 · 64% | Critical hits | 908 · 19% | Fire Eater | 414 · 9% | Stairs | 256 · 5% | Potions | 147 · 3% | Hits taken by 16,130 | Guard | 10,269 · 64% | You | 5,861 · 36% | Hurt most by 5,861 | Ice Archer | 1,148 · 20% | Crossbowman | 967 · 16% | Ghoul | 529 · 9% | Fence | 431 · 7% | Patron | 326 · 6% | Hollow Knight | 306 · 5% | Gargoyle | 285 · 5% | Fallen Knight | 241 · 4% | Snow Troll | 211 · 4% | Rotwood Treant | 187 · 3% | Hollow Abbot | 175 · 3% | Bandit Captain | 131 · 2% | Bandit Archer | 123 · 2% | Ashen Marshal | 122 · 2% | Hollow Seer | 114 · 2% | Forgemaster | 77 · 1% | Cutpurse | 75 · 1% | Patron's Keeper | 73 · 1% | Frost Wo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Pyromancer 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 40

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Cheap Pyro: floor 225 vs 215 for Firestorm. Firebolt 49 percent, so one button nearly did it all. Cheap won both times, Mage and Pyro; more fun was Firestorm.; press 8; press Classes; press Utility; press Bard; press Put Bard in slot 3; press Talents and builds; press Reset all; press Rogue; more; more"
```

```text
Call 38 of 75, run 5 of 20, about 0.8 hours played
Noted.
...lf | 48 · 1% | Bat | 44 · 1% | Drowned | 39 · 1% | Wolf | 32 · 1%
That was all of it.
That was all of it.
Training hall | Character level 100 | 33 talent points to spend | 274243 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 33 | Last run | Talents · 33 of 33 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Bard POINTS | Rogue tree · 0 points | Tier 1 | Sharp Edges | 0 / 3 | +2% crit chance per rank. | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Spend 3 more points above | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 0 / 3 | Cutthroat gives 1 more mana per rank. | + | − | Quick Hands | Milestone | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 0 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. | + | − | Bloodletting | Milestone | An enemy that dies while  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 33* [12] Last run [13] Adventurer POINTS [14] Paladin POINTS [15] Rogue POINTS* [16] Bard POINTS [17] + (Sharp Edges) [18] + (Ruthless) [19] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [20] Delete [21] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [22] Delete [23] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [24] Delete [25] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [26] Delete [27] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [28] Delete [29] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [30] Delete [31] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [32] Delete [33] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [34] Delete [35] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [36] Delete [37] Build name [38] Save
```

### 41

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Sharp Edges); press + (Sharp Edges); press + (Sharp Edges); press + (Opportunist); press + (Opportunist); press + (Opportunist); press + (Serrated); press + (Serrated); press + (Serrated); more; more"
```

```text
Call 39 of 75, run 5 of 20, about 0.8 hours played
...Bleeding counts for Cutthroat wherever it is. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Exposed | 0 / 3 | Marked enemies take 10% more damage from you per rank. | + | − | Keen Blades | 0 / 3 | +1 weapon damage per rank. | + | − | Ambush | Milestone | Shadowstep dazes the enemy you step behind for 1 turn. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Deep Cuts | 0 / 3 | Backstab hits 10% harder per rank. | + | − | Swift Death | 0 / 3 | Killing Spree lasts 2 turns longer per rank. | + | − | Open Season | Milestone | Mark for Death costs no mana and comes back 4 turns sooner. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Nimble | 0 / 3 | +2% dodge chance per rank. | + | − | Exploit | 0 / 3 | Every hit on an enemy that isn't paying attention to you does 20% more per rank. | + | − | Ghost Step | Milestone | Shadowstep doesn't take a turn. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Rogue's capstone trial | Assassin | Milestone | Capstone. Cutthroat gives double mana, and your first hit after a Shadowstep is always a critical hit. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18
... pts | Delete | PalRogRan | Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts | Delete | WarApoRan | Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts · Apothecary 3 pts | Delete | AngMP | Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pts | Delete | Save
Training hall | Character level 100 | 24 talent points to spend | 274243 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Bard POINTS | Rogue tree · 9 points Reset | Tier 1 | Sharp Edges | 3 / 3 | +2% crit chance per rank. (+6% crit chance total) | + | − | Ruthless | 0 / 3 | Backstab hits 15% harder per rank. | + | − | Tier 2 | Cold Blood | 0 / 3 | Shadowstep comes back 1 turn sooner per rank. | + | − | Opportunist | 3 / 3 | Cutthroat gives 1 more mana per rank. (+3 mana total) | + | − | Quick Hands | Yours | Backstab costs 1 less mana. | Free once tier 2 opens. | Tier 3 | Lingering Mark | 0 / 3 | Mark for Death lasts 2 turns longer per rank. | + | − | Serrated | 3 / 3 | Backstab makes what it hits Bleed for 1 damage a turn per rank, for 4 turns. (3 damage a turn total) | + | − | Bloodletting | Yours | An enemy  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Rogue POINTS* [17] Bard POINTS [18] Reset [19] + (Ruthless) [20] + (Cold Blood) [21] + (Lingering Mark) [22] − (Serrated) [23] + (Exposed) [24] + (Keen Blades) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [32] Delete [33] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [34] Delete [35] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [36] Delete [37] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [38] Delete [39] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [40] Delete [41] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [42] Delete [43] Build name [44] Save
```

### 42

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Exposed); press + (Exposed); press + (Exposed); press + (Deep Cuts); press + (Deep Cuts); press + (Deep Cuts); press + (Exploit); press + (Exploit); press + (Exploit); press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Mercy); press + (Mercy); press + (Mercy)"
```

### 43

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Benevolence); press + (Benevolence); press + (Benevolence); press Ability bar; more"
```

```text
Call 40 of 75, run 5 of 20, about 0.8 hours played
Training hall | Character level 100 | 9 talent points to spend | 274243 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Rogue POINTS | Bard POINTS | Paladin tree · 6 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Deep Well | 0 / 3 | Overflow holds 10% more of your max Health as Guard per rank. | + | − | Mercy | 3 / 3 | Lay on Hands comes back 2 turns sooner per rank. (6 turns sooner total) | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Retribution ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS* [16] Rogue POINTS [17] Bard POINTS [18] Reset [19] + (Righteous) [20] + (Deep Well) [21] − (Mercy) [22] + (Devotion) [23] + (Benevolence) [24] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [25] Delete [26] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [27] Delete [28] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [29] Delete [30] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [31] Delete [32] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [33] Delete [34] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [35] Delete [36] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [37] Delete [38] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [39] Delete [40] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [41] Delete [42] Build name [43] Save
```

```text
Call 41 of 75, run 5 of 20, about 0.8 hours played
... | Yours | While you have Guard, anything that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Milestone | Holy Strike also heals you for a quarter of the damage. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Ready Shield | 0 / 3 | Shield Slam comes back 1 turn sooner per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Pal
Training hall | Character level 100 | 6 talent points to spend | 274243 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Ability bar · 5 / 5 | 1 | Mark for Death | 0 mp | ✕ | 2 | Lullaby | 2 mp | ✕ | 3 | Holy Strike | 2 mp | ✕ | 4 | Lay on Hands | 6 mp | ✕ | 5 | Marching Song | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 3 Holy Strike 2 mp | 4 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Rogue | + Backstab 1 mp | + Shadowstep 3 mp | 1 Mark for Death 0 mp | + Killing Spree 6 mp | + Execute 4 mp | Bard | 5 Marching Song 2 mp | 2 Lullaby 2 mp | + Drinking Song 2 mp | + Work Song 3 mp | + Grand Finale 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Marching Song Bard | When: Always | ↑ | ↓ | On | Lullaby Bard | When: Always | ↑ | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 6 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Holy Strike 2 mp [23] 4 Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] + Holy Wrath 7 mp [26] + Divine Shield 6 mp [27] + Backstab 1 mp [28] + Shadowstep 3 mp [29] 1 Mark for Death 0 mp [30] + Killing Spree 6 mp [31] + Execute 4 mp [32] 5 Marching Song 2 mp [33] 2 Lullaby 2 mp [34] + Drinking Song 2 mp [35] + Work Song 3 mp [36] + Grand Finale 10 mp (greyed: Sorted already) [37] When: Always (Lay on Hands) [38] ↓ (Lay on Hands) [39] On (Lay on Hands)* [40] When: Always (Marching Song) [41] ↑ (Marching Song) [42] ↓ (Marching Song) [43] On (Marching Song)* [44] When: Always (Lullaby) [45] ↑ (Lullaby) [46] ↓ (Lullaby) [47] On (Lullaby)* [48] When: Always (Mark for Death) [49] ↑ (Mark for Death) [50] ↓ (Mark for Death) [51] On (Mark for Death)* [52] When: Always (Holy Strike) [53] ↑ (Holy Strike) [54] On (Holy Strike)*
```

### 44

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 2 Lullaby 2 mp; press 4 Lay on Hands 6 mp; press + Execute 4 mp; press + Backstab 1 mp; press Sort it for me; more; press Talents and builds; press Bard POINTS; press + (Stage Legs); press + (Stage Legs); press + (Stage Legs); press + (Another Chorus); press + (Another Chorus); press + (Another Chorus); press Ability bar"
```

```text
Call 42 of 75, run 5 of 20, about 0.8 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 6 talent points to spend | 274243 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Ability bar · 5 / 5 | 1 | Mark for Death | 0 mp | ✕ | 2 | Execute | 4 mp | ✕ | 3 | Holy Strike | 2 mp | ✕ | 4 | Backstab | 1 mp | ✕ | 5 | Marching Song | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 3 Holy Strike 2 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Rogue | 4 Backstab 1 mp | + Shadowstep 3 mp | 1 Mark for Death 0 mp | + Killing Spree 6 mp | 2 Execute 4 mp | Bard | 5 Marching Song 2 mp | + Lullaby 2 mp | + Drinking Song 2 mp | + Work Song 3 mp | + Grand Finale 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Marching Song Bard | When: Always | ↑ | ↓ | On | Mark for Death Rogue | When: Always | ↑ | ↓ | On | Holy Strike Paladin | When: Always |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 6 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Holy Strike 2 mp [23] + Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] + Holy Wrath 7 mp [26] + Divine Shield 6 mp [27] 4 Backstab 1 mp [28] + Shadowstep 3 mp [29] 1 Mark for Death 0 mp [30] + Killing Spree 6 mp [31] 2 Execute 4 mp [32] 5 Marching Song 2 mp [33] + Lullaby 2 mp [34] + Drinking Song 2 mp [35] + Work Song 3 mp [36] + Grand Finale 10 mp (greyed: Sorted already) [37] When: Always (Marching Song) [38] ↓ (Marching Song) [39] On (Marching Song)* [40] When: Always (Mark for Death) [41] ↑ (Mark for Death) [42] ↓ (Mark for Death) [43] On (Mark for Death)* [44] When: Always (Holy Strike) [45] ↑ (Holy Strike) [46] ↓ (Holy Strike) [47] On (Holy Strike)* [48] When: Always (Execute) [49] ↑ (Execute) [50] ↓ (Execute) [51] On (Execute)* [52] When: Always (Backstab) [53] ↑ (Backstab) [54] On (Backstab)*
```

### 45

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Sort it for me put Holy Strike above Execute and Backstab for a Rogue. If Holy Strike is always ready they never get a turn. I moved Execute up.; press ↑ (Execute); press ↑ (Execute); press Talents and builds; press Bard POINTS; press + (Stage Legs); press + (Stage Legs); press + (Stage Legs); press + (Another Chorus); press + (Another Chorus); press + (Another Chorus); press Classes; press Engine; press Rogue; more"
```

```text
Call 43 of 75, run 5 of 20, about 0.8 hours played
Noted.
...↑ | ↓ | On | Execute Rogue | When: Always | ↑ | ↓ | On | Backstab Rogue | When: Always | ↑ | ↓ | On | That opens a new tier, and Zealot comes free with it: Holy Strike also heals you for a quarter of the damage.
Training hall | Character level 100 | 274243 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 100 | always | Engine | Damage | Resilient | Utility | Engine makes mana | Warrior 100 | Rogue 100 | slot 2 | Esotericist 100 | Cartographer 100 | Angler 100 | Gambler 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Take Rogue out | Its talent points come back to you to spend again. | Rogue 100 Engine | Max level | Gets in close, kills things and gets mana for it. Its critical hits pay from any distance, so it can keep a caster going too. It has nothing to heal or protect itself with, so bring a class that does, or kill fast enough that it doesn't matter. | Passive: Cutthroat gives you 4 mana when an enemy dies next to you, and dazes the others next to you for a turn (but not bosses). A dazed enemy isn't paying attention, so Backstab does double on it. Your critical hits give you 3 mana too, from any distance. | Stat growth | +4 weapon damage | +0.1% crit per level (+5.5% for you) | +1 mana | Backstab ON YOUR BAR 1 mana · no cooldown | Hit an adj ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds [12] Last run [13] Adventurer 100 always [14] Engine* [15] Damage [16] Resilient [17] Utility [18] Warrior 100 [19] Rogue 100 slot 2* [20] Esotericist 100 [21] Cartographer 100 [22] Angler 100 [23] Gambler 100 [24] Take Rogue out
```

### 46

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "more; key Escape; enter delve 181; press 5; idle"
```

```text
Call 44 of 75, run 6 of 20, about 0.9 hours played
...acent enemy for 190% weapon damage, or double that if it isn't paying attention to you, which means asleep, stunned, Rooted or busy with one of your summons. | Damage 80–93 (190% of your weapon's 42–49) | Shadowstep 3 mana · 8 turn cooldown | Step behind an enemy up to 5 tiles away. It loses track of you until your next hit, so a Backstab does double damage. | Mark for Death ON YOUR BAR 0 mana · 6 turn cooldown | Mark an enemy up to 7 tiles away for 8 turns. It takes 55% more damage from you, and if it dies while marked, Cutthroat counts it wherever it is. | Killing Spree 6 mana · 20 turn cooldown | For 8 turns, you hit 20% harder, Cutthroat counts every kill wherever it happens, and each kill brings Shadowstep back. | Execute ON YOUR BAR 4 mana · no cooldown | Finish off an adjacent enemy below 40% Health, for 300% weapon damage. If it dies, you get the mana back. | Damage 126–147 (300% of your weapon's 42–49) | That opens a new tier, and Crowd-pleaser comes free with it: Starting any song heals you for 4% of your max Health.
You fell on floor 206 of the Delve (An Ice Archer got you), so the run is over: 547 kills in all.
You fell | Back to town | An Ice Archer got you | From floor 181 down to floor 206, which is level 103 | Your deepest is floor 235. | Kept 431,590 experience and 167 of 335 gold | Kept your best find: The Fence's Gloves | Lost everything else you found since the last landing | Already up in the bucket: 1,209 gold and 17 items | 5 bosses beaten, and the Health you had left: The Patron's Keeper on 185, 100% · The Storm Warden on 190, 100% · The Goblin Chief on 195, 100% · The Patron on 200, 100% · The Fence on 205, 73% | The ladder could go down to floor 200, once you've got what Tobin needs for it. | The strays following you bolted when you fell. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 18 worth least for 856 gold. | Widow's Hand Axe | Lucky Buckler | Grim Greataxe | Bright Amulet | Hollow Staff | Faithful Leather Cap | Moonlit Jerkin | Bright Chain Shirt | Dusk Tome | Restless Maul | Short Sword of Embers | and 6 more | What did the work | Damage Holy Strike 66%, Backstab 16%, Retribution 14%, Execute 3%, Burning 2% | Harder hits from Marching Song 17%, Mark for Death 16% | Healing Holy Strike 51%, Crowd-pleaser 21%, Potions 18%, Stairs 11% | Mana Kills 52%, Critical hits 48% | Hits taken by G ...("more" shows the rest)
BUTTONS: [1] Back to town
```

### 47

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Rogue: 206. Holy Strike did 66 percent - the Paladin did the Rogue's job. Execute only 3 percent. Trying again without Holy Strike.; press Back to town; go Training hall; press Ability bar; press 3 Holy Strike 2 mp; press + Lay on Hands 6 mp; press Sort it for me; more"
```

```text
Call 45 of 75, run 6 of 20, about 0.9 hours played
Noted.
...uard 70%, you 30% | Hurt most by Hollow Seer 30%, Storm Elemental 18%, Ice Archer 12%
Training hall | Character level 100 | 276475 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Mark for Death | 0 mp | ✕ | 2 | Execute | 4 mp | ✕ | 3 | Lay on Hands | 6 mp | ✕ | 4 | Backstab | 1 mp | ✕ | 5 | Marching Song | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | + Holy Strike 2 mp | 3 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Rogue | 4 Backstab 1 mp | + Shadowstep 3 mp | 1 Mark for Death 0 mp | + Killing Spree 6 mp | 2 Execute 4 mp | Bard | 5 Marching Song 2 mp | + Lullaby 2 mp | + Drinking Song 2 mp | + Work Song 3 mp | + Grand Finale 10 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Marching Song Bard | When: Always | ↑ | ↓ | On | Mark for Death Rogue | When: Always | ↑ | ↓ | On | Execute Rogue  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Holy Strike 2 mp [23] 3 Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] + Holy Wrath 7 mp [26] + Divine Shield 6 mp [27] 4 Backstab 1 mp [28] + Shadowstep 3 mp [29] 1 Mark for Death 0 mp [30] + Killing Spree 6 mp [31] 2 Execute 4 mp [32] 5 Marching Song 2 mp [33] + Lullaby 2 mp [34] + Drinking Song 2 mp [35] + Work Song 3 mp [36] + Grand Finale 10 mp (greyed: Sorted already) [37] When: Always (Lay on Hands) [38] ↓ (Lay on Hands) [39] On (Lay on Hands)* [40] When: Always (Marching Song) [41] ↑ (Marching Song) [42] ↓ (Marching Song) [43] On (Marching Song)* [44] When: Always (Mark for Death) [45] ↑ (Mark for Death) [46] ↓ (Mark for Death) [47] On (Mark for Death)* [48] When: Always (Execute) [49] ↑ (Execute) [50] ↓ (Execute) [51] On (Execute)* [52] When: Always (Backstab) [53] ↑ (Backstab) [54] On (Backstab)*
```

### 48

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "key Escape; enter delve 181; press 5; idle; press Back to town; go Training hall; press Last run"
```

```text
Call 46 of 75, run 7 of 20, about 1.1 hours played
You fell on floor 215 of the Delve (A Cutpurse got you), so the run is over: 822 kills in all.
Training hall | Character level 100 | 279454 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Rogue 100 | ✕ | Slot 3 | Bard 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 215. You fell. | Damage 47,372 | Backstab | 40,773 · 86% | Retribution | 5,180 · 11% | Execute | 1,091 · 2% | Burning | 278 · 1% | Harder hits from 15,479 | Marching Song | 8,373 · 18% | Mark for Death | 7,106 · 15% | Healing 9,793 | Lay on Hands | 4,938 · 50% | Crowd-pleaser | 2,696 · 28% | Stairs | 1,511 · 15% | Potions | 648 · 7% | Mana 1,829 | Critical hits | 1,055 · 58% | Kills | 747 · 41% | Stairs | 20 · 1% | Hits taken by 16,361 | Guard | 9,372 · 57% | You | 6,989 · 43% | Hurt most by 6,989 | Bandit Archer | 1,446 · 21% | Ice Archer | 1,056 · 15% | Fence | 497 · 7% | Initiate | 413 · 6% | Storm Elemental | 413 · 6% | Bog Witch | 372 · 5% | Crossbowman | 329 · 5% | Kobold Slinger | 269 · 4% | Cutpurse | 261 · 4% | Sap Sprite | 214 · 3% | Ash Cultist | 185 · 3% | Voidling | 179 · 3% | Drowned | 172 · 2% | Mire Mother | 166 · 2% | Bandit Thug | 119 · 2% | Heartrot | 111 · 2% | Vault Guardian | 107 · 2% | Antlered Stag | 66 · 1% | Wolf | 65 · 1% | Bodyguard | 63 · 1% | Frost Wolf | 57 · 1% | Rat | 55 · 1% | Crow | 55 ·  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Rogue 100 [6] ✕ [7] Slot 3 Bard 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 49

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Without Holy Strike the Rogue went 215 not 206. But Backstab did 86 percent and Execute 2. Execute is 300 percent for 4 mana under 40 Health; Backstab on a dazed enemy is 380 percent for 1. I found no build that wants it.; press 6; press Classes; press Damage; press Ranger; press Put Ranger in slot 2; press Talents and builds; press Reset all; press Ranger POINTS; look; more"
```

```text
Call 47 of 75, run 7 of 20, about 1.1 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 18 talent points to spend | 279454 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Bard 100 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 3 | Talents and builds 18 | Last run | Classes | Adventurer 100POINTS4 FOR YOUR BAR | always | Engine | Damage | Resilient | Utility | Damage kills things | Pyromancer 100 | Mage 100 | Necromancer 100 | Ranger 100 | Hexbow 100 | Paymaster 100 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. | Put Ranger in slot 3 | Ranger 100 Damage | Max level | Kills things before they reach you, with aimed shots, traps and a jump back when they get close. Likes a bow, and a class that can take the hits that get through anyway. | Passive: Anything 3 or more tiles away takes 15% more damage from you, and does 30% less to you. | Stat growth | +3 weapon damage | +0.1% crit per level (+5.5% for you) | +0% dodge per level (+2.8% for you) | Aimed Shot 2 mana · no cooldown | Shoot an enemy up to 6 tiles away for 180% weapon damage. It finds the gaps in armor, so armor doesn't help them. | Snare Trap 3 mana · 3 turn cooldown | Set a trap on your tile. The first enemy to  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Bard 100 [6] ✕ [7] Classes* [8] Ability bar 3 [9] Talents and builds 18 [10] Last run [11] Adventurer 100POINTS4 FOR YOUR BAR always [12] Engine [13] Damage* [14] Resilient [15] Utility [16] Pyromancer 100 [17] Mage 100 [18] Necromancer 100 [19] Ranger 100* [20] Hexbow 100 [21] Paymaster 100 [22] Put Ranger in slot 3
```

### 50

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Put Ranger in slot 3; press Talents and builds; press Reset all; press Ranger POINTS; more; more"
```

```text
Call 48 of 75, run 7 of 20, about 1.1 hours played
...step on it takes 100% weapon damage and is Rooted for 3 turns. You can have 3 out at once. | Volley 5 mana · 6 turn cooldown | Arrows come down on an enemy up to 6 tiles away and everything in the 3x3 area around it, for 150% weapon damage each. | Disengage 3 mana · 10 turn cooldown | Jump up to 3 tiles away from the nearest enemy. Anything that was next to you is dazed for 1 turn. | Call the Hounds 6 mana · 30 turn cooldown | Brenna's three hounds come running and fight beside you for 15 turns, or until they die.
That was all of it.
Training hall | Character level 100 | 33 talent points to spend | 279454 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Bard 100 | ✕ | Slot 3 | Ranger 100 | ✕ | Classes | Ability bar | Talents and builds 33 | Last run | Talents · 33 of 33 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Bard POINTS | Ranger POINTS | Ranger tree · 0 points | Tier 1 | Eagle Eye | 0 / 3 | Aimed Shot reaches 1 tile farther per rank. | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Spend 3 more points above | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 0 / 3 | +1 armor per rank. | + | − | Hair Trigger | Milestone | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Long Shot | 0 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Milestone | Aimed Shot Roots what it hits  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Bard 100 [6] ✕ [7] Slot 3 Ranger 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 33* [12] Last run [13] Adventurer POINTS [14] Paladin POINTS [15] Bard POINTS [16] Ranger POINTS* [17] + (Eagle Eye) [18] + (Steady Hand) [19] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [20] Delete [21] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [22] Delete [23] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [24] Delete [25] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [26] Delete [27] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [28] Delete [29] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [30] Delete [31] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [32] Delete [33] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [34] Delete [35] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [36] Delete [37] Build name [38] Save
```

### 51

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Eagle Eye); press + (Eagle Eye); press + (Eagle Eye); press + (Leathers); press + (Leathers); press + (Leathers); press + (Long Shot); press + (Long Shot); press + (Long Shot); more; more"
```

```text
Call 49 of 75, run 7 of 20, about 1.1 hours played
...for 1 turn. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above | Deadly Aim | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Fleet | 0 / 3 | Disengage comes back 2 turns sooner per rank. | + | − | Rain of Arrows | Milestone | Volley covers a 5x5 area. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Bodkin Points | 0 / 3 | Aimed Shot hits 15% harder per rank. | + | − | Predator | 0 / 3 | +2% dodge chance per rank. | + | − | Blast Trap | Milestone | Snare Trap also hits everything next to the enemy that sets it off. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above | Keen Edge | 0 / 3 | +2 weapon damage per rank. | + | − | Fieldcraft | 0 / 3 | +4 max Health per rank. | + | − | Wind Runner | Milestone | Disengage jumps 2 tiles farther and costs no mana. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and the Ranger's capstone trial | Deadeye | Milestone | Capstone. Every third hit you land on an enemy 3 or more tiles away is a critical hit. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts | Delete | PalRogRan | Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts | Delete
... | WarApoRan | Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts · Apothecary 3 pts | Delete | AngMP | Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pts | Delete | Save
Training hall | Character level 100 | 24 talent points to spend | 279454 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Bard 100 | ✕ | Slot 3 | Ranger 100 | ✕ | Classes | Ability bar | Talents and builds 24 | Last run | Talents · 24 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Bard POINTS | Ranger POINTS | Ranger tree · 9 points Reset | Tier 1 | Eagle Eye | 3 / 3 | Aimed Shot reaches 1 tile farther per rank. (3 tiles farther total) | + | − | Steady Hand | 0 / 3 | +2% crit chance per rank. | + | − | Tier 2 | Strong Snares | 0 / 3 | Snare Trap holds 1 turn longer per rank. | + | − | Leathers | 3 / 3 | +1 armor per rank. (+3 armor total) | + | − | Hair Trigger | Yours | Snare Trap costs no mana and comes back 2 turns sooner. | Free once tier 2 opens. | Tier 3 | Long Shot | 3 / 3 | Your hits do 5% more damage to enemies 3 or more tiles away, per rank. (15% more total) | + | − | Barbed Arrows | 0 / 3 | Volley hits 10% harder per rank. | + | − | Pin Down | Yours | Aimed Shot Roots wha ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Bard 100 [6] ✕ [7] Slot 3 Ranger 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 24* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Bard POINTS [17] Ranger POINTS* [18] Reset [19] + (Steady Hand) [20] + (Strong Snares) [21] − (Long Shot) [22] + (Barbed Arrows) [23] + (Deadly Aim) [24] + (Fleet) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [32] Delete [33] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [34] Delete [35] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [36] Delete [37] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [38] Delete [39] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [40] Delete [41] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [42] Delete [43] Build name [44] Save
```

### 52

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press + (Deadly Aim); press + (Deadly Aim); press + (Deadly Aim); press + (Bodkin Points); press + (Bodkin Points); press + (Bodkin Points); press + (Keen Edge); press + (Keen Edge); press + (Keen Edge); press Bard POINTS; press + (Stage Legs); press + (Stage Legs); press + (Stage Legs); press + (Another Chorus); press + (Another Chorus); press + (Another Chorus)"
```

### 53

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Paladin POINTS; press + (Fortitude); press + (Fortitude); press + (Fortitude); press + (Mercy); press + (Mercy); press + (Mercy); press Ability bar; more"
```

```text
Call 50 of 75, run 7 of 20, about 1.1 hours played
Training hall | Character level 100 | 9 talent points to spend | 279454 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Bard 100 | ✕ | Slot 3 | Ranger 100 | ✕ | Classes | Ability bar | Talents and builds 9 | Last run | Talents · 9 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Bard POINTS | Ranger POINTS | Bard tree · 6 points Reset | Tier 1 | Another Chorus | 3 / 3 | Drinking Song heals another 1% when you start it, per rank. (3% more total) | + | − | Stage Legs | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | By the Beat | 0 / 2 | Marching Song and Lullaby recharge 1 turn faster per rank. | + | − | Good Lungs | 0 / 4 | +2 max mana per rank. | + | − | Earworm | Yours | When you change songs, the last one carries on for 4 more turns. | Free once tier 2 opens. | Tier 3 | By Heart | 0 / 2 | Drinking Song and Work Song recharge 1 turn faster per rank. | + | − | Long Leather Coat | 0 / 4 | +1 armor per rank. | + | − | Crowd-pleaser | Yours | Starting any song ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Bard 100 [6] ✕ [7] Slot 3 Ranger 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 9* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Bard POINTS* [17] Ranger POINTS [18] Reset [19] − (Another Chorus) [20] − (Stage Legs) [21] + (By the Beat) [22] + (Good Lungs) [23] + (By Heart) [24] + (Long Leather Coat) [25] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [26] Delete [27] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [28] Delete [29] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [30] Delete [31] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [32] Delete [33] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [34] Delete [35] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [36] Delete [37] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [38] Delete [39] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [40] Delete [41] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [42] Delete [43] Build name [44] Save
```

```text
Call 51 of 75, run 7 of 20, about 1.1 hours played
... heals you for 4% of your max Health. | Free once tier 3 opens. | Tier 4 | Spend 3 more points above | Bigger Finish | 0 / 2 | Grand Finale lasts 1 turn longer per rank. | + | − | Swagger | 0 / 4 | +1 weapon damage and +1 spell power per rank. | + | − | Louder | Milestone | Marching Song makes you all hit 30% harder, instead of 25%. | Free once tier 4 opens. | Tier 5 | Spend 6 more points above | Good Timing | 0 / 3 | +2% critical hit chance per rank. | + | − | Used to Rowdy Crowds | 0 / 3 | +4 max Health per rank. | + | − | Hecklers | Milestone | You hit dazed enemies 20% harder. | Free once tier 5 opens. | Tier 6 | Spend 9 more points above | Quick Encore | 0 / 2 | Grand Finale recharges 3 turns faster per rank. | + | − | Sense of Drama | 0 / 4 | Critical hits do 5% more damage per rank. | + | − | Songs in the Round | Milestone | Lullaby's 30% softer now, and Drinking Song heals 1.5% a turn. | Free once tier 6 opens. | Tier 7 | Spend 12 more points above, and the Bard's capstone trial | Double Bill | Milestone | Capstone. Two songs at a time: the last one you started, and the one before it. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts | Delete | PalRogR
Training hall | Character level 100 | 3 talent points to spend | 279454 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Paladin 100 | ✕ | Slot 2 | Bard 100 | ✕ | Slot 3 | Ranger 100 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Ability bar · 5 / 5 | 1 | Aimed Shot | 2 mp | ✕ | 2 | Snare Trap | 0 mp | ✕ | 3 | Lay on Hands | 6 mp | ✕ | 4 | Volley | 5 mp | ✕ | 5 | Marching Song | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | + Holy Strike 2 mp | 3 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Bard | 5 Marching Song 2 mp | + Lullaby 2 mp | + Drinking Song 2 mp | + Work Song 3 mp | + Grand Finale 10 mp | Ranger | 1 Aimed Shot 2 mp | 2 Snare Trap 0 mp | 4 Volley 5 mp | + Disengage 0 mp | + Call the Hounds 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Nothing you've got makes mana, so you'll run dry. Catch Breath would help. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Marching So ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Paladin 100 [4] ✕ [5] Slot 2 Bard 100 [6] ✕ [7] Slot 3 Ranger 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 3 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Holy Strike 2 mp [23] 3 Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] + Holy Wrath 7 mp [26] + Divine Shield 6 mp [27] 5 Marching Song 2 mp [28] + Lullaby 2 mp [29] + Drinking Song 2 mp [30] + Work Song 3 mp [31] + Grand Finale 10 mp [32] 1 Aimed Shot 2 mp [33] 2 Snare Trap 0 mp [34] 4 Volley 5 mp [35] + Disengage 0 mp [36] + Call the Hounds 6 mp [37] Sort it for me [38] When: Always (Lay on Hands) [39] ↓ (Lay on Hands) [40] On (Lay on Hands)* [41] When: Always (Marching Song) [42] ↑ (Marching Song) [43] ↓ (Marching Song) [44] On (Marching Song)* [45] When: Always (Volley) [46] ↑ (Volley) [47] ↓ (Volley) [48] On (Volley)* [49] When: Always (Snare Trap) [50] ↑ (Snare Trap) [51] ↓ (Snare Trap) [52] On (Snare Trap)* [53] When: Always (Aimed Shot) [54] ↑ (Aimed Shot) [55] On (Aimed Shot)*
```

### 54

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Talents and builds; press PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts; press Ability bar; more"
```

```text
Call 52 of 75, run 7 of 20, about 1.1 hours played
...ng Bard | When: Always | ↑ | ↓ | On | Volley Ranger | When: Always | ↑ | ↓ | On | Snare Trap Ranger | When: Always | ↑ | ↓ | On | Aimed Shot Ranger | When: Always | ↑ | ↓ | On | That opens a new tier, and Retribution comes free with it: While you have Guard, anything that hits you up close takes 3 damage, plus your spell power.
Training hall | Character level 100 | 279454 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Call the Hounds | 6 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Volley | 5 mp | ✕ | 4 | Aimed Shot | 2 mp | ✕ | 5 | Holy Strike | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Ranger | 4 Aimed Shot 2 mp | + Snare Trap 0 mp | 3 Volley 5 mp | + Disengage 0 mp | 1 Call the Hounds 6 mp | Paladin | 5 Holy Strike 2 mp | 2 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Call the Hounds Ranger | When: Always | ↑ | ↓ | On | Volley Ranger | When: Always | ↑ | ↓ | On | Holy Strike Paladi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Backstab 2 mp [23] + Shadowstep 3 mp [24] + Mark for Death 3 mp [25] + Killing Spree 6 mp [26] + Execute 4 mp [27] 4 Aimed Shot 2 mp [28] + Snare Trap 0 mp [29] 3 Volley 5 mp [30] + Disengage 0 mp [31] 1 Call the Hounds 6 mp [32] 5 Holy Strike 2 mp [33] 2 Lay on Hands 6 mp [34] + Shield Slam 4 mp [35] + Holy Wrath 7 mp [36] + Divine Shield 6 mp [37] Sort it for me [38] When: Always (Lay on Hands) [39] ↓ (Lay on Hands) [40] On (Lay on Hands)* [41] When: Always (Call the Hounds) [42] ↑ (Call the Hounds) [43] ↓ (Call the Hounds) [44] On (Call the Hounds)* [45] When: Always (Volley) [46] ↑ (Volley) [47] ↓ (Volley) [48] On (Volley)* [49] When: Always (Holy Strike) [50] ↑ (Holy Strike) [51] ↓ (Holy Strike) [52] On (Holy Strike)* [53] When: Always (Aimed Shot) [54] ↑ (Aimed Shot) [55] On (Aimed Shot)*
```

### 55

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Sort it for me; more"
```

```text
Call 53 of 75, run 7 of 20, about 1.1 hours played
...n | When: Always | ↑ | ↓ | On | Aimed Shot Ranger | When: Always | ↑ | ↓ | On | Loaded PalRogRan.
Training hall | Character level 100 | 279454 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Call the Hounds | 6 mp | ✕ | 2 | Lay on Hands | 6 mp | ✕ | 3 | Volley | 5 mp | ✕ | 4 | Aimed Shot | 2 mp | ✕ | 5 | Holy Strike | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Rogue | + Backstab 2 mp | + Shadowstep 3 mp | + Mark for Death 3 mp | + Killing Spree 6 mp | + Execute 4 mp | Ranger | 4 Aimed Shot 2 mp | + Snare Trap 0 mp | 3 Volley 5 mp | + Disengage 0 mp | 1 Call the Hounds 6 mp | Paladin | 5 Holy Strike 2 mp | 2 Lay on Hands 6 mp | + Shield Slam 4 mp | + Holy Wrath 7 mp | + Divine Shield 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Lay on Hands Paladin | When: Always | ↑ | ↓ | On | Call the Hounds Ranger | When: Always | ↑ | ↓ | On | Volley Ranger | When: Would hit 2+, or a boss | ↑ | ↓ | On | H ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] + Backstab 2 mp [23] + Shadowstep 3 mp [24] + Mark for Death 3 mp [25] + Killing Spree 6 mp [26] + Execute 4 mp [27] 4 Aimed Shot 2 mp [28] + Snare Trap 0 mp [29] 3 Volley 5 mp [30] + Disengage 0 mp [31] 1 Call the Hounds 6 mp [32] 5 Holy Strike 2 mp [33] 2 Lay on Hands 6 mp [34] + Shield Slam 4 mp [35] + Holy Wrath 7 mp [36] + Divine Shield 6 mp (greyed: Sorted already) [37] When: Always (Lay on Hands) [38] ↓ (Lay on Hands) [39] On (Lay on Hands)* [40] When: Always (Call the Hounds) [41] ↑ (Call the Hounds) [42] ↓ (Call the Hounds) [43] On (Call the Hounds)* [44] When: Would hit 2+, or a boss (Volley) [45] ↑ (Volley) [46] ↓ (Volley) [47] On (Volley)* [48] When: Always (Holy Strike) [49] ↑ (Holy Strike) [50] ↓ (Holy Strike) [51] On (Holy Strike)* [52] When: Always (Aimed Shot) [53] ↑ (Aimed Shot) [54] On (Aimed Shot)*
```

### 56

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press ↑ (Aimed Shot); key Escape; enter delve 181; press 5; idle; press Back to town; go Training hall; press Last run"
```

```text
Call 54 of 75, run 8 of 20, about 1.3 hours played
You fell on floor 215 of the Delve (A Storm Elemental got you), so the run is over: 850 kills in all.
Training hall | Character level 100 | 283059 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 215. You fell. | Damage 53,073 | Aimed Shot | 19,584 · 37% | Volley | 14,193 · 27% | Holy Strike | 5,696 · 11% | Your weapon | 5,274 · 10% | Hound | 4,007 · 8% | Burning | 2,188 · 4% | Retribution | 2,131 · 4% | Healing 2,035 | Stairs | 797 · 39% | Holy Strike | 508 · 25% | Potions | 396 · 19% | Lay on Hands | 334 · 16% | Mana 1,992 | Kills | 1,025 · 51% | Critical hits | 771 · 39% | Stairs | 136 · 7% | Potions | 60 · 3% | Hits taken by 12,867 | Hound | 7,957 · 62% | Guard | 3,497 · 27% | You | 1,413 · 11% | Hurt most by 1,413 | Storm Elemental | 451 · 32% | Storm Warden | 334 · 24% | Animated Armor | 256 · 18% | Hollow Knight | 123 · 9% | Banner Bearer | 103 · 7% | Marsh Lurker | 41 · 3% | Mire Mother | 34 · 2% | Rat | 25 · 2% | Drowned | 20 · 1% | War Hound | 12 · 1% | Gate Wraith | 10 · 1% | Also used: Call the Hounds 119 times.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 57

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Hounds are great and Auto DOES use them: 62 percent of all hits went to dogs, only 8 percent damage. The end card says Also used: Call the Hounds 119 times on a 30 turn cooldown, which I cannot believe.; press Ability bar; press 1 Call the Hounds 6 mp; press + Snare Trap 0 mp; key Escape; enter delve 181; press 5; idle; press Back to town; go Training hall; press Last run"
```

```text
Call 55 of 75, run 9 of 20, about 1.5 hours played
Noted.
You fell on floor 225 of the Delve (The Mire Mother got you), so the run is over: 844 kills in all.
Training hall | Character level 100 | 288318 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Your last run | The Delve, floor 225. You fell. | Damage 74,499 | Aimed Shot | 38,509 · 52% | Volley | 24,608 · 33% | Your weapon | 3,570 · 5% | Holy Strike | 3,105 · 4% | Burning | 2,939 · 4% | Retribution | 1,768 · 2% | Healing 3,446 | Stairs | 1,381 · 40% | Potions | 891 · 26% | Lay on Hands | 718 · 21% | Holy Strike | 456 · 13% | Mana 1,734 | Critical hits | 872 · 50% | Kills | 626 · 36% | Stairs | 176 · 10% | Potions | 60 · 3% | Hits taken by 6,082 | Guard | 3,899 · 64% | You | 2,183 · 36% | Hurt most by 2,183 | Vault Guardian | 586 · 27% | Fallen Knight | 466 · 21% | Mire Mother | 443 · 20% | Rotwood Treant | 269 · 12% | Crossbowman | 131 · 6% | Animated Armor | 82 · 4% | Drowned | 74 · 3% | Ghoul | 48 · 2% | Hollow Abbot | 43 · 2% | Fire Beetle | 19 · 1% | Ash Cultist | 16 · 1% | Also used: Snare Trap 116 times.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds [12] Last run*
```

### 58

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Ranger without Hounds: 225, with Hounds 215. Aimed Shot 52 and Volley 33. With Hounds up they took hits I was not really in danger from.; press Talents and builds; press Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts; press Ability bar; press Sort it for me; more"
```

```text
Call 56 of 75, run 9 of 20, about 1.5 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 100 | 288318 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Rogue 100 | ✕ | Slot 2 | Ranger 100 | ✕ | Slot 3 | Paladin 100 | ✕ | Classes | Ability bar | Talents and builds | Last run | Talents · 0 of 33 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Rogue | Ranger | Paladin | Paladin tree · 9 points Reset | Tier 1 | Fortitude | 0 / 3 | +5 max Health per rank. | + | − | Righteous | 3 / 3 | Holy Strike hits 15% harder per rank. (45% harder total) | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (+15% healing total) | + | − | Retribution | Yours | While you have Guard, anything  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Rogue 100 [4] ✕ [5] Slot 2 Ranger 100 [6] ✕ [7] Slot 3 Paladin 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds* [12] Last run [13] Reset all [14] Adventurer [15] Rogue [16] Ranger [17] Paladin* [18] Reset [19] − (Benevolence) [20] Vault Ranger Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · [21] Delete [22] Ring Mage Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage [23] Delete [24] Ring Mage 2 Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ma [25] Delete [26] Zoo Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mag [27] Delete [28] Pack Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts [29] Delete [30] Wild Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts [31] Delete [32] PalRogRan Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts [33] Delete [34] WarApoRan Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts [35] Delete [36] AngMP Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pt [37] Delete [38] Build name [39] Save
```

### 59

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press 24; press Ability bar; more; more"
```

```text
Call 57 of 75, run 9 of 20, about 1.5 hours played
...that hits you up close takes 3 damage, plus your spell power. | Free once tier 3 opens. | Tier 4 | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Yours | Holy Strike also heals you for a quarter of the damage. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Ready Shield | 0 / 3 | Shield Slam comes back 1 turn sooner per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Vault Ranger | Warrior + Priest + Ranger · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Ranger 15 pts | Delete | Ring Mage | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Ring Mage 2 | Warrior + Priest + Mage · Priest 6 pts · Warrior 6 pts · Adventurer 3 pts · Mage 16 pts | Delete | Zoo | Mage + Necromancer + Druid · Adventurer 3 pts · Druid 18 pts · Necromancer 6 pts · Mage 6 pts | Delete | Pack | Rogue + Druid + Esotericist · Adventurer 6 pts · Esotericist 15 pts · Druid 12 pts | Delete | Wild | Rogue + Druid + Paladin · Adventurer 6 pts · Paladin 9 pts · Druid 18 pts | Delete | PalRogRan
... | Rogue + Ranger + Paladin · Adventurer 6 pts · Paladin 9 pts · Ranger 18 pts | Delete | WarApoRan | Warrior + Ranger + Apothecary · Adventurer 6 pts · Ranger 18 pts · Warrior 6 pts · Apothecary 3 pts | Delete | AngMP | Angler + Mage + Priest · Adventurer 9 pts · Mage 12 pts · Priest 6 pts · Angler 3 pts | Delete | Save
Training hall | Character level 100 | 2 talent points to spend | 288318 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Ability bar · 5 / 5 | 1 | Mend | 3 mp | ✕ | 2 | Guardian Spirit | 7 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Arcane Blast | 6 mp | ✕ | 5 | Magic Missile | 3 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Payback 3 mp | + War Cry 4 mp | + Charge 4 mp | + Cleave 5 mp | + Bloodlust 6 mp | Priest | 1 Mend 3 mp | + Blessing 3 mp | 2 Guardian Spirit 7 mp | + Radiance 5 mp | + Consecrate 8 mp | Mage | 5 Magic Missile 3 mp | 4 Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | + Starfall 14 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | When: Always | ↑ | ↓ | On | Guardian Spirit Priest | When: Always | ↑ | ↓ | On | Payback Warrior | When: Always | ↑ | ↓ | On | Arcane Blast Mage | When: Woul ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 2 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Payback 3 mp [23] + War Cry 4 mp [24] + Charge 4 mp [25] + Cleave 5 mp [26] + Bloodlust 6 mp [27] 1 Mend 3 mp [28] + Blessing 3 mp [29] 2 Guardian Spirit 7 mp [30] + Radiance 5 mp [31] + Consecrate 8 mp [32] 5 Magic Missile 3 mp [33] 4 Arcane Blast 6 mp [34] + Blink 4 mp [35] + Mana Shield 3 mp [36] + Starfall 14 mp [37] Sort it for me [38] When: Always (Mend) [39] ↓ (Mend) [40] On (Mend)* [41] When: Always (Guardian Spirit) [42] ↑ (Guardian Spirit) [43] ↓ (Guardian Spirit) [44] On (Guardian Spirit)* [45] When: Always (Payback) [46] ↑ (Payback) [47] ↓ (Payback) [48] On (Payback)* [49] When: Would hit 2+, or a boss (Arcane Blast) [50] ↑ (Arcane Blast) [51] ↓ (Arcane Blast) [52] On (Arcane Blast)* [53] When: Always (Magic Missile) [54] ↑ (Magic Missile) [55] On (Magic Missile)*
```

### 60

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "press Sort it for me; key Escape; enter delve 181; press 5; idle; press Back to town; go Training hall; press Last run"
```

```text
Call 58 of 75, run 10 of 20, about 1.6 hours played
You fell on floor 210 of the Delve (A Drowned got you), so the run is over: 685 kills in all.
Training hall | Character level 100 | 2 talent points to spend | 291174 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 100 | Slot 1 | Warrior 100 | ✕ | Slot 2 | Priest 100 | ✕ | Slot 3 | Mage 100 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Your last run | The Delve, floor 210. You fell. | Damage 40,219 | Arcane Blast | 13,297 · 33% | Your weapon | 12,256 · 30% | Payback | 7,408 · 18% | Magic Missile | 5,174 · 13% | Spell Echo | 1,543 · 4% | Burning | 541 · 1% | Healing 9,126 | Mend | 8,120 · 89% | Potions | 714 · 8% | Stairs | 292 · 3% | Mana 2,449 | Getting hit | 1,965 · 80% | Stairs | 261 · 11% | Arcane Feedback | 165 · 7% | Potions | 58 · 2% | Hits taken by 16,519 | You | 9,447 · 57% | Guard | 7,072 · 43% | Hurt most by 9,447 | Drowned | 1,471 · 16% | Rotwood Treant | 1,027 · 11% | Antlered Stag | 922 · 10% | Frost Wolf | 744 · 8% | Mire Mother | 727 · 8% | Storm Elemental | 563 · 6% | Kobold Digger | 443 · 5% | Fence | 378 · 4% | Bramble Crawler | 299 · 3% | Fire Beetle | 280 · 3% | Snow Troll | 279 · 3% | Cutpurse | 269 · 3% | Bog Witch | 212 · 2% | Sap Sprite | 209 · 2% | Bandit Archer | 188 · 2% | Ice Archer | 134 · 1% | Harpy | 122 · 1% | Initiate | 108 · 1% | Storm Warden | 104 · 1% | Crow | 101 · 1% | Ghoul | 100 · 1% | Crossbowman | 89 · 1% | Ember B ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2 [12] Last run*
```

### 61

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt/tools/petgamer/trials/old-hands/play "say Warrior, Mage, Priest: 210. Arcane Blast 33, my stick 30, Payback 18 - a proper team effort, and the nicest end card of the lot.; journal Took the old hands down the well from floor 181, all of them level 100. Cheap spells beat the big ones for both Mage and Pyromancer, though Firestorm was the more fun to watch. My Rogue only got better once I took the Paladin's Holy Strike off the bar, because Sort it for me kept putting it in front of her own knives. Brenna's hounds soaked most of the hits and I still went deeper without them."
```

```text
Call 59 of 75, run 10 of 20, about 1.6 hours played
Noted.
Written in your journal.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 100 [3] Slot 1 Warrior 100 [4] ✕ [5] Slot 2 Priest 100 [6] ✕ [7] Slot 3 Mage 100 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2 [12] Last run*
```

## Report

**Biscuit's report.** 10 Delve trips, all from floor 181, one each. The same build swings about five floors, so read small gaps loosely.

- **Warrior** (Priest, Bard): 203. Payback did 55%. War Cry and Marching Song got their credit, which I liked. Charge and Bloodlust stayed off the bar.
- **Mage, Starfall** (Paladin, Rogue): 205. Arcane Blast 31%, Missile 20%, Starfall 19%. More of an event, but third on the card.
- **Mage, cheap**: 214. Blast 36%, Missile 26%. Better. Mana Shield took only 5% of hits because Guard gets hit first. Blink isn't on Auto and I never tried it by hand.
- **Pyro, Firestorm**: 215. Firebolt 38%, Firestorm 18%. More fun.
- **Pyro, cheap**: 225. Firebolt 49%. Better, nearly one button. Wildfire did 2-3%.
- **Rogue with Holy Strike**: 206. Holy Strike 66%, so the Paladin did her job. Execute 3%.
- **Rogue without it**: 215. Backstab 86%, one button. Execute 2%. I wouldn't build for it: it needs a target under 40% and costs 4 mana for 300%; a Backstab on a dazed enemy does 380% for 1.
- **Ranger, Call the Hounds**: 215. Auto does use it. Hounds took 62% of hits for 8% of damage. "Used 119 times" on a 30-turn cooldown looks odd.
- **Ranger, Snare Trap instead**: 225. Aimed Shot 52%, Volley 33%. I'd only bring hounds with nobody up front.
- **Warrior, Mage, Priest**: 210. Blast 33%, my weapon 30%, Payback 18%. A real team.

**Worked:** "Would hit 2+, or a boss" is set up in one press. The buff credit on the end card is clear.

**Broken or dull**
- "Sort it for me" put Holy Strike, apparently always ready, above attacks it then starves. It did this to Magic Missile's detriment in reverse on my first Mage (Holy Strike, my heal, sat below the always-ready Missile), and above Execute, Backstab and Aimed Shot later. I moved things by hand. The panel itself warns about this.
- The big spells I tried lost to the cheap builds by 9 and 10 floors.

**Single change:** make Sort understand always-ready attacks, so it never leaves a useful button (or a heal) stuck under one, and say which buttons would never get a turn.

```text
{"success":true,"message":"Report delivered to your caller."}
```
