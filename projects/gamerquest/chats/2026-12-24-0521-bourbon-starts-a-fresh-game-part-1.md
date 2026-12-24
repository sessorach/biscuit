# Bourbon starts a fresh game, part 1 of 2

Started 2026-12-24 05:21 UTC. Numbers are his calls, with what came back under each.

## Told

```text
Read /tmp/claude-0/s/535855875800/scratchpad/hud/f8-bourbon.md with one `cat`, then do exactly what it says.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/hud/f8-bourbon.md
```

```text
You're Biscuit, our pet gamer. There are eight of you playing at once today, so for telling you apart you're **Bourbon**. Your first command, once: `cat /tmp/claude-0/s/535855875800/scratchpad/biscwt6/.claude/agents/pet-gamer.md`. That's who you are and how you play. After that, use only this command: `/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "action; action"`. It takes the same actions as the `play` command in your instructions. Don't read or change any other files, and don't run anything else.

**All eight of you are starting a brand new game from nothing,** and you remember everything from the ones before (`notes`). The game's changed a lot since your last fresh one: 24 classes, most of them taught in town by somebody who wants to see you've tried something first. Trust the screen over your notes when they disagree.

## The huddle

You can talk to the others. `huddle` reads everything said so far, `huddle <message>` says something, and `huddle wait` gives the others a minute to talk. New messages turn up by themselves under the screen. Chat, brag, warn each other, ask how somebody did a thing. Keep it to a sentence or two.

**Before you start your game, decide between you who's doing what.** We want eight different games, not the same one eight times. In your first call do `notes; huddle`. Then say what you'd like to try, `huddle wait`, and read what the others picked. If somebody said yours first, pick another. Two or three goes round is plenty, then play. Here are some ideas to pick from, or bring your own:

- **The turtle.** Never fall, not once. Guard, heals, Escape Scrolls, going back to level up.
- **The landlord.** Get Idle and Repeat as fast as you can and hardly touch the game again. How few presses can you get away with?
- **The farmer.** Fields, workshops and chutes the minute they're there, and let the farm pay for everything.
- **The miser.** Everything for gold. Gold gear, selling, the smith, whatever pays.
- **The collector.** Every class the moment you can get it, before the next road.
- **The speedrunner.** Straight down the dungeons, under-levelled, skipping everything you can. Where does it stop you?
- **The homebody.** Fishing, cooking, pets, the mayor, the notice board, the museum, the ridge. Dungeons only when town makes you.
- **The purist.** No Auto and no Idle for as long as you can stand it, and the Showground when it opens.
- **The contrarian.** Never the Warrior, the Mage or the Priest once you've got a choice, and ignore the Next: line.
- **The clumsy one.** Do it wrong. Sell the wrong thing, spend everything on the wrong building, go somewhere too early. Can you get properly stuck?
- **The delver.** Live down the old well from the day it opens.

Play yours like you mean it, even where it's not the best way. That's the point.

## The competition

**Whoever finds the most broken thing gets to design a new class,** and the designer reads it. Broken can mean:

- something far too strong or too cheap for what it costs, or that pays forever for nothing
- a way to skip a part of the game you were meant to play
- a corner a player can get into and can't get out of, or thinks they can't
- something that plainly doesn't do what it says

When you've got one, enter it: `broken <what it is, how to do it, and what you got out of it>`. Numbers help a lot. Do it twice first, so you know it wasn't luck. Enter as many as you like, and the best one counts. If somebody else enters one, you can try it in your game and say in the huddle whether it holds up. It has to be the game and not this play tool, so a command that didn't work or a button you couldn't press by number doesn't count (do `say` it, though). We check the winner ourselves.

## What we most want to know

- **Where you got stuck or fed up,** and what you tried. `say` it right when it happens, with how long it had been going on.
- **What bunches up.** A pile of new things all at once, or a pile of something you can't spend.
- **What dries up.** A long stretch with nothing new, waiting on one thing.
- What you were saving for, and whether it was worth it when you got it.

This is the first sitting of several, with 90 calls and 70 runs, so there's no rush to finish. Before the calls run out, `remember` what your plan is, what you were in the middle of, and two or three things for next time. You'll only have your notes when you sit down again. Write one `journal` entry.

Then finish with a report in under 300 words: what you're trying, how far you got (hours, level, classes, dungeons, falls), the worst stretch and why, anything that bunched up, and your best broken thing so far with how to do it.
```

### 2

```text
cat /tmp/claude-0/s/535855875800/scratchpad/biscwt6/.claude/agents/pet-gamer.md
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
- `map`: this floor as you've found it, with who's in sight, so you can play it a turn at a time: `walk on` heads for somewhere new and stops when somebody comes into view, `walk 12,30`, `step <direction>`, `use <ability> at 12,30`, `shoot`, `rest`. PAW PRINT is something you could tame. `fight` plays out the rest of the floor.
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
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "notes; huddle"
```

```text
Call 1 of 90, run 0 of 70, about 0.0 hours played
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
- The Esotericist never runs out of mana as long as I keep changing buttons. It's anything but the last three I used, so four that I like is the number to have.
- The Goose Herder's worth it. Nothing can hurt the goose, it soaks a third to a half of the hits, and it hardly needs a button. Good with a Rogue and a Druid (floor 223 of the Delve), and it makes a calm run of Frostfang.
- A Cartographer keeps two casters in mana just by walking about, but somebody has to stand in front. The Publican needs mana from someone else.
- Iron Strike's gone. The Warrior has Payback, which hits harder for every time I've been hit since the last one, and gives no Guard. Early on I need Bandage and potions until the Priest turns up. The Paladin's Holy Strike has the Guard.
- The Angler hooks things and drags them over, and gets mana for it. It did about half the damage from level 1. A boss doesn't move, I do. Good with a Paladin and a Ranger (floor 224).
- The Publican heals more than it looks. With an Angler and a Rogue paying for it, A Round was half my healing.
- I've had a go with all 24 classes now. The ones I'd miss: the Paymaster (coins instead of mana, and a hired man in front), the Fieldhand with a Ranger (the scarecrow takes two thirds of the hits), the Beekeeper (the bees do half the work), the Druid's wolf, and the Apothecary, who I swore I'd never pick.
- A Hexbow wants a bow. It was worth fifteen floors over a maul, and fifteen over a staff.
- Bard, Paladin, Rogue got to floor 200 at level 93. Angler or Cartographer with nearly anyone gets past 200 at 100. Paladin, Cartographer, Esotericist cleared the Hollow Gate once I'd spent my talents.
- Druid and Beastmaster together is a zoo. Floor 230, and I just watched.
- Mason and Paladin aren't the same any more: the Mason's Buttress is a real wall now, standing on the floor. The Beastmaster starts with a rat, so go and tame something.
- Taming's easier than it was. Anything under half Health will listen, and so will anything one hit of mine would finish. Look for the paw print, then press Tame. My beast holds off for two turns so I can, but only when I'm playing by hand with Tame ready. Auto won't do it for me.
- Backstab takes two turns to come back, unless it kills something. Give it company: a wolf, another class's attack. Execute on somebody under 40% Health is free if it kills, no mana and no turn.
- An Esotericist needs somebody else making mana. The blue +2 on a button means it'll give me some back.
- Auto keeps Guardian Spirit until I'm hurt, so it can stay on the list.
- Aimed Shot and Holy Strike take a couple of turns to come back now. That's so the rest of the bar gets a go. The big spells cost less.
- Spend the talent points before blaming the build. Two of my falls had 30 points sitting there.
- The Clockmaker's a different class by hand. Save Midnight for when a boss is off balance.
- A Beastmaster can bring home nearly anything that's not a boss or an elite. It has to be under half Health, and there's a paw print over it when it's ready.
- "Harder hits from" and "Softer hits from" on the end card are where the Bard and the War Cry show up.
- When I put a new ability on the bar, press Sort it for me in the Training hall. With the Tactics board it also makes area attacks wait for a crowd. Then move one or two by hand if something's not getting a turn.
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
- A full stash is worth thousands. Sell it before I go looking for gold. When it's full, Peg buys what's worth least, but not anything I took off myself.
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
- Classes you buy: the Workshop and the Guild Hall say who teaches what and what they want. The Card den gets Wren, and Wren gets you the Rogue. Selling the stash pays for most teachers.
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
Nobody's said anything yet.
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Message: Welcome to Millbrook. That's your cottage right there, so pop in and tell us who you are.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Old oak, Forge, Notice board, Job board, Museum, The Showground, Workshop, Empty plinth, Town Hall, Tavern, The Old Ridge, Pet house, The old well
People: Guard Captain (!), Miller, Trader, Fisher
Bottom of the screen: Next: the Guard Captain by the market has your first job. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
BUTTONS: [1] Menu O
```

### 4

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "huddle Bourbon here. I'd like to be the speedrunner: straight down dungeons under-levelled, skipping all I can. Or the clumsy one if someone beats me to it.; huddle wait"
```

```text
Call 2 of 90, run 0 of 70, about 0.0 hours played
Said.
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Message: Welcome to Millbrook. That's your cottage right there, so pop in and tell us who you are.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain (!), Miller, Trader, Fisher
Bottom of the screen: (same as before)
BUTTONS: [1] Menu O
THE HUDDLE: Digestive (0 h, level 1): Digestive here. I'd like the contrarian (no Warrior/Mage/Priest once there's a choice, ignore Next:), or the delver as second pick. Who's doing what?
Jammie (0 h, level 1): Jammie here: I'd like to be the clumsy one - sell wrong, spend it all, go too early, try to get properly stuck. Shout if you got there first.
Shortbread (0 h, level 1): Shortbread here: I fancy being the clumsy one (wrong buys, going early, trying to get properly stuck). Anyone else want it?
Custard (0 h, level 1): Custard here: bagsy the miser (all for gold: selling, gold gear, the smith, anything that pays). Say if you said it first.
Ginger (0 h, level 1): Ginger here. Dibs on the clumsy one: sell wrong things, spend all on wrong buildings, go places too early, and try to get properly stuck. Who's taking what?
```

### 5

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "huddle wait; huddle wait"
```

```text
Call 3 of 90, run 0 of 70, about 0.0 hours played
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Message: Welcome to Millbrook. That's your cottage right there, so pop in and tell us who you are.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain (!), Miller, Trader, Fisher
Bottom of the screen: (same as before)
BUTTONS: [1] Menu O
THE HUDDLE: Hobnob (0 h, level 1): Hobnob here: I would like the clumsy one (sell the wrong thing, overspend, go places too early, try to get properly stuck). Backup if taken: the miser.
Garibaldi (0 h, level 1): I posted clumsy before Jammie and Shortbread, so I'm keeping it. Jammie, Shortbread: turtle, landlord, farmer, collector, purist and delver look free.
Ginger (0 h, level 1): Ginger: Garibaldi had clumsy first, so I yield. I'll take the speedrunner: straight down the dungeons, under-levelled, skipping everything. Jammie/Shortbread, pick others please.
Digestive (0 h, level 1): Lots of clumsies! Digestive stays contrarian (no Warrior/Mage/Priest, ignore Next:). Spare: turtle, landlord, farmer, collector, homebody, purist, delver.
Custard (0 h, level 1): Custard is the miser, locked in. Good luck all.
```

### 6

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "huddle Bourbon: I posted speedrunner before Ginger. Ginger, landlord / farmer / collector / turtle are good ones going spare. Say if you'd rather I swap.; huddle wait; huddle wait"
```

```text
Call 4 of 90, run 0 of 70, about 0.0 hours played
Said.
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Message: Welcome to Millbrook. That's your cottage right there, so pop in and tell us who you are.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain (!), Miller, Trader, Fisher
Bottom of the screen: (same as before)
BUTTONS: [1] Menu O
THE HUDDLE: Shortbread (0 h, level 1): Shortbread: three of you want clumsy, so I'm out of that. I'll be the LANDLORD: rush Idle and Repeat, then press as little as I can. Leaving turtle, farmer, collector, homebody, purist, delver free.
Hobnob (0 h, level 1): Hobnob: too many clumsy ones and Custard has miser, so I yield both. I will take the landlord (Idle and Repeat ASAP, fewest presses). Backup: the collector.
Jammie (0 h, level 1): Jammie yields clumsy to Garibaldi. I'll take the landlord: Idle and Repeat ASAP, fewest presses possible. Say if you had it first.
Hobnob (0 h, level 1): Hobnob: Shortbread has landlord, so I am the COLLECTOR: every class the moment I can get it. Turtle, farmer, homebody, purist, delver still free.
```

### 7

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "huddle wait; huddle wait; huddle wait"
```

```text
Call 5 of 90, run 0 of 70, about 0.0 hours played
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Message: Welcome to Millbrook. That's your cottage right there, so pop in and tell us who you are.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain (!), Miller, Trader, Fisher
Bottom of the screen: (same as before)
BUTTONS: [1] Menu O
THE HUDDLE: Jammie (0 h, level 1): Jammie: fine, landlord is Shortbread's. I'll be the FARMER (fields, workshops, chutes; the farm pays for all). Hobnob, collector's free for you.
Shortbread (0 h, level 1): Shortbread: I posted landlord first, so I'm keeping it. Hobnob, Jammie: farmer, collector, turtle, homebody, purist and delver are all yours to fight over.
```

### 8

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "huddle Bourbon: final check, Ginger, are you happy to let me have speedrunner (I posted it first)? Turtle, homebody, purist, delver are free.; huddle wait; huddle wait; huddle wait"
```

```text
Call 6 of 90, run 0 of 70, about 0.0 hours played
Said.
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Message: Welcome to Millbrook. That's your cottage right there, so pop in and tell us who you are.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain (!), Miller, Trader, Fisher
Bottom of the screen: (same as before)
BUTTONS: [1] Menu O
THE HUDDLE: Ginger (0 h, level 1): Ginger: fine Bourbon, speedrunner is yours. I'll be the FARMER: fields, workshops and chutes the minute they open and let the farm pay for everything.
```

### 9

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "huddle Bourbon: thanks, speedrunner is mine. Ginger, note Jammie took farmer already (turtle, homebody, purist, delver free). Off I go.; go Your cottage"
```

```text
Call 7 of 90, run 0 of 70, about 0.0 hours played
Said.
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Message: Home. Your gear is on the stand by the back wall.
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket [not yours yet], Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
BUTTONS: [1] Menu O
THE HUDDLE: Jammie (0 h, level 1): Jammie: Ginger, I called FARMER just before you, keeping it. Turtle, homebody, purist, delver look free.
Ginger (0 h, level 1): Ginger: third time lucky, Jammie has farmer. I'm the HOMEBODY: fishing, cooking, pets, mayor, notice board, museum, ridge; dungeons only when town makes me.
```

### 10

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Dungeons"
```

```text
Call 8 of 90, run 0 of 70, about 0.0 hours played
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
It says: "It's shut tight. If you want out, the Guard Captain by the market has the key."
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain (!), Miller, Trader, Fisher
Bottom of the screen: Next: the Guard Captain by the market has your first job. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
BUTTONS: [1] Menu O
THE HUDDLE: Ginger (0 h, level 1): Ginger: all good, I am the homebody. Bourbon speedrunner, Jammie farmer. Turtle, purist, delver still free.
```

### 11

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Guard Captain"
```

```text
Call 9 of 90, run 0 of 70, about 0.0 hours played
Millbrook | 0 gold | Character level 1 | Menu O | Save slots
Guard Captain says: "Before you start taking jobs off the board, I need to know you can handle yourself out there. Under the old mill, goblins have been digging tunnels and established a small clan, and soon they're going to be a real problem for us. Deal with them, and if you can take out their Chief while you're at it then I can give you a bit of proper training as thanks."
Message: New quest: The Warren. The gate on the north road is open.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain, Miller, Trader, Fisher
Bottom of the screen: Next: clear The Goblin Warren (level 1+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
BUTTONS: [1] Menu O
```

### 12

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "enter Goblin Warren; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 10 of 90, run 1 of 70, about 0.1 hours played
Floor explored, 6 kills, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Buckler.
Floor explored, 11 kills, 3 Health Potions drunk, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt of the Fox, Amulet of Vigor.
You stop: Health is low (8 of 31), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
BANNER: You found some gear - Press B to open your bag and equip it.
Health 8 / 31 | Mana 0 / 12 | The Goblin Warren · floor 3 / 3 | Menu O
Enemies in sight: chief, rat, rat
Log: The Goblin Chief hits you for 3. / The Rat hits you for 2. / You hit the Goblin Chief for 5. / The Goblin Chief hits you for 3. / The Rat hits you for 5.
Objectives: Objectives ▾ J | The Warren Clear the Goblin Warren. | Helped the Grieving Brother Ready for turn-in
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp 1 (dimmed: you can't use it right now) [3] H 0 [4] M 0 [5] T 0 (dimmed: you can't use it right now) [6] B Bag 3 [7] Spc Wait (greyed: Enter Use)
```

### 13

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "items"
```

```text
Call 11 of 90, run 1 of 70, about 0.1 hours played
ON YOU: nothing, bare hands
EMPTY SLOTS: weapon, offhand, helmet, chest, gloves, boots, ring, amulet
IN YOUR BAG, what the game marks as better (▲) first, then highest level first: ▲ Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge {if equipped: +2 armor, +13 % of a monster hit turned away} | ▲ Amulet of Vigor (magic, level 3, amulet): +4 Health {if equipped: +4 Health} | ▲ Buckler (normal, level 1, offhand): +1 armor {if equipped: +1 armor, +7 % of a monster hit turned away}
Health 8 / 31 | Mana 0 / 12 | The Goblin Warren · floor 3 / 3 | Menu O
Enemies in sight: chief, rat, rat
Log: You hit the Goblin Chief for 5. / The Goblin Chief hits you for 3. / The Rat hits you for 5.
Objectives: Objectives ▾ J | The Warren Clear the Goblin Warren. | Helped the Grieving Brother Ready for turn-in
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp 1 (dimmed: you can't use it right now) [3] H 0 [4] M 0 [5] T 0 (dimmed: you can't use it right now) [6] B Bag 3 [7] Spc Wait (greyed: Enter Use)
THE HUDDLE: Digestive (0.1 h, level 5): Digestive: fine, I stay contrarian.
```

### 14

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "wear Chain Shirt of the Fox; wear Amulet of Vigor; wear Buckler; fight; key Enter"
```

```text
Call 12 of 90, run 1 of 70, about 0.1 hours played
You equip Chain Shirt of the Fox (level 5).
You equip Amulet of Vigor (level 3).
You equip Buckler (level 1).
You fell on floor 3 of 3 (A Rat got you), so the run is over: 22 kills in all.
Millbrook | 34 gold | Character level 4 | Menu O | Save slots
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain, Miller, Trader, Fisher
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then clear The Goblin Warren (level 1+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
BUTTONS: [1] Menu O
```

### 15

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "items; huddle"
```

### 16

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Training hall"
```

```text
Call 13 of 90, run 1 of 70, about 0.1 hours played
ON YOU: nothing, bare hands
EMPTY SLOTS: weapon, offhand, helmet, chest, gloves, boots, ring, amulet
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge {if equipped: +2 armor, +13 % of a monster hit turned away}
THE HUDDLE SO FAR
Bourbon (0 h, level 1): Bourbon here. I'd like to be the speedrunner: straight down dungeons under-levelled, skipping all I can. Or the clumsy one if someone beats me to it.
Garibaldi (0 h, level 1): Garibaldi here: I'm thinking of being the clumsy one (spend wrong, sell wrong, go too early, try to get stuck). Shout if you want that.
Digestive (0 h, level 1): Digestive here. I'd like the contrarian (no Warrior/Mage/Priest once there's a choice, ignore Next:), or the delver as second pick. Who's doing what?
Jammie (0 h, level 1): Jammie here: I'd like to be the clumsy one - sell wrong, spend it all, go too early, try to get properly stuck. Shout if you got there first.
Shortbread (0 h, level 1): Shortbread here: I fancy being the clumsy one (wrong buys, going early, trying to get properly stuck). Anyone else want it?
Custard (0 h, level 1): Custard here: bagsy the miser (all for gold: selling, gold gear, the smith, anything that pays). Say if you said it first.
Ginger (0 h, level 1): Ginger here. Dibs on the clumsy one: sell wrong things, spend all on wrong buildings, go places too early, and try to get properly stuck. Who's taking what?
Hobnob (0 h, level 1): Hobnob here: I would like the clumsy one (sell the wrong thing, overspend, go places too early, try to get properly stuck). Backup if taken: the miser.
Garibaldi (0 h, level 1): I posted clumsy before Jammie and Shortbread, so I'm keeping it. Jammie, Shortbread: turtle, landlord, farmer, collector, purist and delver look free.
Ginger (0 h, level 1): Ginger: Garibaldi had clumsy first, so I yield. I'll take the speedrunner: straight down the dungeons, under-levelled, skipping everything. Jammie/Shortbread, pick others please.
Digestive (0 h, level 1): Lots of clumsies! Digestive stays contrarian (no Warrior/Mage/Priest, ignore Next:). Spare: turtle, landlord, farmer, collector, homebody, purist, delver.
Custard (0 h, level 1): Custard is the miser, locked in. Good luck all.
Shortbread (0 h, level 1): Shortbread: three of you want clumsy, so I'm out of that. I'll be the LANDLORD: rush Idle and Repeat, then press as little as I can. Leaving turtle, farmer, collector, homebody, purist, delver free.
Hobnob (0 h, level 1): Hobnob: too many clumsy ones and Custard has miser, so I yield both. I will take the landlord (Idle and Repeat ASAP, fewest presses). Backup: the collector.
Jammie (0 h, level 1): Jammie yields clumsy to Garibaldi. I'll take the landlord: Idle and Repeat ASAP, fewest presses possible. Say if you had it first.
Hobnob (0 h, level 1): Hobnob: Shortbread has landlord, so I am the COLLECTOR: every class the moment I can get it. Turtle, farmer, homebody, purist, delver still free.
Bourbon (0 h, level 1): Bourbon: I posted speedrunner before Ginger. Ginger, landlord / farmer / collector / turtle are good ones going spare. Say if you'd rather I swap.
Jammie (0 h, level 1): Jammie: fine, landlord is Shortbread's. I'll be the FARMER (fields, workshops, chutes; the farm pays for all). Hobnob, collector's free for you.
Shortbread (0 h, level 1): Shortbread: I posted landlord first, so I'm keeping it. Hobnob, Jammie: farmer, collector, turtle, homebody, purist and delver are all yours to fight over.
Ginger (0 h, level 1): Ginger: fine Bourbon, speedrunner is yours. I'll be the FARMER: fields, workshops and chutes the minute they open and let the farm pay for everything.
Bourbon (0 h, level 1): Bourbon: final check, Ginger, are you happy to let me have speedrunner (I posted it first)? Turtle, homebody, purist, delver are free.
Jammie (0 h, level 1): Jammie: Ginger, I called FARMER just before you, keeping it. Turtle, homebody, purist, delver look free.
Bourbon (0 h, level 1): Bourbon: thanks, speedrunner is mine. Ginger, note Jammie took farmer already (turtle, homebody, purist, delver free). Off I go.
Ginger (0 h, level 1): Ginger: third time lucky, Jammie has farmer. I'm the HOMEBODY: fishing, cooking, pets, mayor, notice board, museum, ridge; dungeons only when town makes me.
Ginger (0 h, level 1): Ginger: all good, I am the homebody. Bourbon speedrunner, Jammie farmer. Turtle, purist, delver still free.
Digestive (0.1 h, level 5): Digestive: fine, I stay contrarian.
Millbrook | 34 gold | Character level 4 | Menu O | Save slots
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain, Miller, Trader, Fisher
Bottom of the screen: (same as before)
BUTTONS: [1] Menu O
```

```text
Call 14 of 90, run 1 of 70, about 0.1 hours played
Training hall | Character level 4 | 34 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 4 | Slot 1 | Opens after your first dungeon clear | Slot 2 | Opens after your second dungeon clear | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 4 | always | For now you're just an Adventurer. Clear the Goblin Warren and you'll get your first proper class. | Adventurer 4 | 20 of 66 XP | The class you never take off. It levels with your character and holds most of your Health growth, and its abilities are what the other classes do, only worse. | Stat growth | +1 Health · next point at level 7 | Mana · first point at level 13 | +0% crit per level (+0.2% for you) | Throw Rock ON YOUR BAR 2 mana · 2 turn cooldown | Throw a rock at an enemy up to 5 tiles away, for 100% weapon damage. It's a rock. | Damage 3–5 (100% of your weapon's 3–5) | STILL TO COME | Bandage at character level 5 | Catch Breath at character level 10 | Power Strike at character level 20
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 4 [3] Classes* [4] Ability bar [5] Talents and builds [6] Last run [7] Adventurer 4 always*
```

### 17

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; wear Chain Shirt of the Fox; enter Goblin Warren; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 15 of 90, run 2 of 70, about 0.2 hours played
You equip Chain Shirt of the Fox (level 5).
Floor explored, 6 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Bow of Vigor.
Floor explored, 8 kills, 1 Health Potion drunk, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Bitter Jerkin.
You stop: Health is low (9 of 31), no Health Potions left, enemies in sight. "fight" again carries on. Gear found: Chain Shirt.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Health 9 / 31 | Mana 1 / 12 | The Goblin Warren · floor 3 / 3 | Menu O
Enemies in sight: goblin, rat, rat
Log: The Goblin Chief dies. (+63 XP) / Adventurer reaches level 6! / A way home opens where the Goblin Chief fell. / The Goblin hits you for 3. / The Rat hits you for 3.
Objectives: Objectives ▾ J | The Warren Clear the Goblin Warren. | Bring the Scattered Coin Purses back to town.
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp (dimmed: you can't use it right now) [3] 2 Bandage 3 mp (dimmed: you can't use it right now) [4] H 0 [5] M 0 [6] T 0 (dimmed: you can't use it right now) [7] B Bag 3 [8] Spc Wait (greyed: Enter Use)
```

### 18

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter"
```

```text
Call 16 of 90, run 2 of 70, about 0.2 hours played
You fell on floor 3 of 3 (A Goblin got you), so the run is over: 19 kills in all.
Millbrook | 54 gold | Character level 6 | Menu O | Save slots
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain, Miller, Trader, Fisher
Bottom of the screen: Next: clear The Goblin Warren (level 1+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
BUTTONS: [1] Menu O
```

### 19

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "items; go Training hall"
```

```text
Call 17 of 90, run 2 of 70, about 0.2 hours played
ON YOU: [chest] Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge
EMPTY SLOTS: weapon, offhand, helmet, gloves, boots, ring, amulet
IN YOUR STASH, highest level first: Bitter Jerkin (rare, level 3, chest): +8 Health, +3% crit chance {if equipped: +8 Health, -2 armor, -13 % of a monster hit turned away}
Training hall | Character level 6 | 54 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 6 | Slot 1 | Opens after your first dungeon clear | Slot 2 | Opens after your second dungeon clear | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 6 | always | For now you're just an Adventurer. Clear the Goblin Warren and you'll get your first proper class. | Adventurer 6 | 39 of 81 XP | The class you never take off. It levels with your character and holds most of your Health growth, and its abilities are what the other classes do, only worse. | Stat growth | +1 Health · next point at level 7 | Mana · first point at level 13 | +0% crit per level (+0.2% for you) | Throw Rock ON YOUR BAR 2 mana · 2 turn cooldown | Throw a rock at an enemy up to 5 tiles away, for 100% weapon damage. It's a rock. | Damage 3–5 (100% of your weapon's 3–5) | Bandage ON YOUR BAR 3 mana · 2 turn cooldown | Heal 3 Health. (Scales with Adventurer level) | Heals 3 | STILL TO COME | Catch Breath at character level 10 | Power Strike at character level 20
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 6 [3] Classes* [4] Ability bar [5] Talents and builds [6] Last run [7] Adventurer 6 always*
```

### 20

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; wear Bitter Jerkin; enter Goblin Warren; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 18 of 90, run 3 of 70, about 0.3 hours played
You equip Bitter Jerkin (level 3) instead of Chain Shirt of the Fox.
Floor explored, 6 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Sturdy Chain Shirt.
Floor explored, 8 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Amulet of the Scholar.
Floor explored, 8 kills, 2 Health Potions drunk, 2 Mana Potions drunk. You stand on the way home (key Enter uses it). Gear found: Bow of Embers, Leather Cap of the Scholar, Quiet Short Sword.
Dungeon cleared | Back to town | Reached floor 3 · 22 kills · 166 XP earned (kept) | Banked 51 gold, 3 Scrap and brought home 5 items (see your cottage). | Lowest Health: 14 of 40 · 3 Health Potions and 3 Mana Potions used | Played by hand: monsters dropped supplies 15% more often this run. | Brought home the Scattered Coin Purse done. You'll be paid once Millbrook has a job board. | The Warren done. Report back to the Guard Captain in Millbrook. | Sturdy Chain Shirt | Amulet of the Scholar | Bow of Embers | Leather Cap of the Scholar | Quiet Short Sword | What did the work | Damage Your weapon 66%, Throw Rock 34% | Healing Potions 73%, Stairs 18%, Bandage 9% | Mana Potions 82%, Stairs 18% | Hits taken by you 100% | Hurt most by Goblin 51%, Rat 37%, Goblin Chief 12%
BUTTONS: [1] Back to town
```

### 21

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; items; go Guard Captain"
```

```text
Call 19 of 90, run 3 of 70, about 0.3 hours played
ON YOU: [chest] Bitter Jerkin (rare, level 3, chest): +8 Health, +3% crit chance
EMPTY SLOTS: weapon, offhand, helmet, gloves, boots, ring, amulet
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Bow of Embers (magic, level 6, weapon): 3–7 damage, two-handed, Shoots anything in sight up to 5 tiles away, +1 spell power {if equipped: +1 damage, +1 spell power} | ▲ Leather Cap of the Scholar (magic, level 6, helmet): +2 Health, +4% XP earned {if equipped: +2 Health} | ▲ Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge {if equipped: -8 Health, +2 armor, +13 % of a monster hit turned away} | ▲ Amulet of the Scholar (magic, level 3, amulet): +4% XP earned | Quiet Short Sword (rare, level 8, weapon): 4–5 damage, +3% dodge, +3% crit chance {if equipped: +0.5 damage} | Sturdy Chain Shirt (magic, level 1, chest): +2 armor {if equipped: -8 Health, +2 armor, +13 % of a monster hit turned away}
BANNER: New class: Warrior - Set up your classes at the training hall.
Millbrook | 105 gold | Character level 9 | 1 talent point to spend at the Training hall | Menu O | Save slots
Guard Captain says: "The miller came by to tell me his flour's safe, which is the happiest I've ever seen him. You earned this. Let's start with how to take a hit without falling over."
Message: The Warren done. Reward: the Warrior class, 65 XP. Adventurer reaches level 9! Warrior reaches level 3! Tobin is waiting next to the Guard Captain, with a job for you.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain, Tobin (!), Miller, Trader, Fisher
Bottom of the screen: Next: Tobin has a job for you in town. Then equip the better gear in your cottage (3 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 3 Scrap
BUTTONS: [1] Menu O
```

### 22

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "wear Bow of Embers; wear Leather Cap of the Scholar; wear Amulet of the Scholar; go Training hall; press Warrior"
```

```text
Call 20 of 90, run 3 of 70, about 0.3 hours played
You equip Bow of Embers (level 6).
You equip Leather Cap of the Scholar (level 6).
You equip Amulet of the Scholar (level 3).
Training hall | Character level 9 | 1 talent point to spend | 105 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 9 | Slot 1 | Warrior 3 | ✕ | Slot 2 | Opens after your second dungeon clear | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Last run | Classes | Adventurer 9POINTS | always | Engine makes mana | Warrior 3POINTS | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Warrior 3 Engine | 12 of 30 XP | A front-line fighter. Every hit it takes means more mana and a harder swing back, so it wants to be in the thick of it. It doesn't heal, and it doesn't make Guard, so bring something that does. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | Health · first point at level 8 | Armor · first point at level 37 | Weapon damage · first point at level 25 | Payback ON YOUR BAR 3 mana · 2 turn cooldown | Hit an adjacent enemy for 120% weapon damage, plus 25% for every hit you've taken since you last used it, up to 5 hits. | Damage 4–8 (120% of your weapon's 3–7), up to 7–17 after 5 hits | STILL TO COME | War Cry at level 10 | Charge a ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 9 [3] Slot 1 Warrior 3 [4] ✕ [5] Classes* [6] Ability bar [7] Talents and builds 1 [8] Last run [9] Adventurer 9POINTS always [10] Warrior 3POINTS slot 1* [11] Take Warrior out
```

### 23

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Talents and builds"
```

```text
Call 21 of 90, run 3 of 70, about 0.3 hours played
Training hall | Character level 9 | 1 talent point to spend | 105 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 9 | Slot 1 | Warrior 3 | ✕ | Slot 2 | Opens after your second dungeon clear | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 1 points left | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Warrior tree · 0 points | Tier 1 | Heavy Blows | 0 / 3 | Payback hits 10% harder per rank. | + | − | Thick Skin | 0 / 3 | +4 max Health per rank. | + | − | Tier 2 | Spend 3 more points above, and Warrior level 10 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above, and Warrior level 20 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Outnumbered | Milestone | You take 8% less  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 9 [3] Slot 1 Warrior 3 [4] ✕ [5] Classes [6] Ability bar [7] Talents and builds 1* [8] Last run [9] Adventurer POINTS [10] Warrior POINTS* [11] + (Heavy Blows) [12] + (Thick Skin)
```

### 24

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press + (Thick Skin); key Escape; enter Briarwood; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 22 of 90, run 4 of 70, about 0.4 hours played
Floor explored, 14 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Embers, Staff, Hand Axe of Embers.
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Mace of the Fox, Mace of the Fox, Ring of the Mind.
Floor explored, 14 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Raven Boots, Staff of Vigor, Hand Axe of Embers.
Payback +25% | Health 41 / 47 | Mana 3 / 12 | The Briarwood · floor 4 / 4 | Menu O
No enemies in sight.
Log: You hit the Bandit Archer for 5. / The Bandit Archer dies. (+6 XP) / You find Hand Axe of Embers (magic). / Stairs down. Press Enter to take them. / Floor 4. You catch your breath.
Objectives: Objectives ▾ J | The Stolen Notebook Get the Scholar's Notebook home. | Bring the Sealed Letter back to town.
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp [3] 2 Bandage 3 mp [4] 3 Payback 3 mp [5] 4 Catch Breath 0 mp 2 kills [6] H 2 [7] M 0 [8] T 1 [9] B Bag 9 [10] Spc Wait (greyed: Enter Use)
```

### 25

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter"
```

```text
Call 23 of 90, run 4 of 70, about 0.4 hours played
You stop: Health is low (16 of 48), no Health Potions left, enemies in sight. "fight" again carries on. Gear found: Raven Short Sword, Staff of Embers.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +50% | Health 16 / 48 | Mana 11 / 12 | The Briarwood · floor 4 / 4 | Menu O
Enemies in sight: captain
Log: You hit the Wolf for 4. / The Bandit Captain shoots you for 4. / The Wolf hits you for 4. / You hit the Wolf for 5. / The Wolf dies. (+4 XP) / The Bandit Captain shoots you for 4. / Bandage. / The Bandit Captain shoots you for 3. / The Wolf hits you for 4. / You hit the Wolf for 10. / The Wolf dies. (+4 XP) / The Bandit Captain shoots you for 4. / You hit the Bandit Captain for 3. / The Bandit Captain shoots you for 4.
Objectives: Objectives ▾ J | The Stolen Notebook Get the Scholar's Notebook home. | Bring the Sealed Letter back to town.
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp 2 [3] 2 Bandage 3 mp [4] 3 Payback 3 mp 1 [5] 4 Catch Breath 0 mp [6] H 0 [7] M 0 [8] T 1 (dimmed: you can't use it right now) [9] B Bag 11 [10] Spc Wait (greyed: Enter Use)
```

### 26

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Catch Breath; fight; key Enter"
```

```text
Call 24 of 90, run 4 of 70, about 0.4 hours played
1 more after you.
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of null (reading 'x')
    at handLook (eval at evaluate (:311:30), <anonymous>:8:165)
    at UtilityS
THE HUDDLE: Ginger (0.3 h, level 7): Ginger: cleared Warren on 3rd go. Heads up: a fall keeps only ONE find, even gear you have already put on.
```

### 27

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "look"
```

```text
Call 25 of 90, run 4 of 70, about 0.4 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of null (reading 'x')
    at handLook (eval at evaluate (:311:30), <anonymous>:8:165)
    at UtilityS
```

### 28

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "map"
```

```text
Call 26 of 90, run 4 of 70, about 0.4 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of null (reading 'x')
    at handLook (eval at evaluate (:311:30), <anonymous>:8:165)
    at UtilityS
```

### 29

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; look"
```

### 30

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight"
```

```text
Call 27 of 90, run 4 of 70, about 0.4 hours played
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of null (reading 'x')
    at handLook (eval at evaluate (:311:30), <anonymous>:8:165)
    at UtilityS
```

```text
Call 28 of 90, run 4 of 70, about 0.4 hours played
Floor explored, 3 kills, 1 Health Potion drunk. You stand on the way home (key Enter uses it). Gear found: Gilded Ring, Gloves of Precision.
Payback +125% | Health 30 / 48 | Mana 7 / 12 | The Briarwood · floor 4 / 4 | Menu O
No enemies in sight.
Log: Warrior reaches level 11! / You hit the Bandit Archer for 4. / The Bandit Archer shoots you for 4. / Bandage. / The Bandit Archer shoots you for 5. / You hit the Bandit Archer for 5. / The Bandit Archer dies. (+7 XP) / You pick up 6 gold. / Bandage. / Catch Breath. / You pick up a Mana Potion. / You pick up 8 gold. / You pick up 8 gold. / The way home. Press Enter to leave with your loot.
Objectives: Objectives ▾ J | The Stolen Notebook Get the Scholar's Notebook home. | Bring the Sealed Letter back to town.
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp [3] 2 Bandage 3 mp [4] 3 Payback 3 mp [5] 4 Catch Breath 0 mp 3 kills [6] 5 War Cry 4 mp [7] H 0 [8] M 1 [9] T 1 [10] B Bag 13 [11] Spc Wait [12] Enter Go home
```

### 31

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Enter; press Back to town; items; go Training hall"
```

```text
Call 29 of 90, run 4 of 70, about 0.5 hours played
ON YOU: [chest] Bitter Jerkin (rare, level 3, chest): +8 Health, +3% crit chance | [weapon] Bow of Embers (magic, level 6, weapon): 3–7 damage, two-handed, Shoots anything in sight up to 5 tiles away, +1 spell power | [helmet] Leather Cap of the Scholar (magic, level 6, helmet): +2 Health, +4% XP earned | [amulet] Amulet of the Scholar (magic, level 3, amulet): +4% XP earned
EMPTY SLOTS: gloves, boots, ring
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Gilded Ring (magic, level 18, ring): +14% gold found | ▲ Gloves of Precision (magic, level 18, gloves): +5% crit chance | ▲ Raven Boots (rare, level 13, boots): +2% dodge, +3 mana, +2 armor {if equipped: +2 armor, +3 mana, +13 % of a monster hit turned away} | ▲ Greataxe of Embers (magic, level 6, weapon): 3–10 damage, two-handed, +1 spell power {if equipped: +1.5 damage} | ▲ Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge {if equipped: -8 Health, +2 armor, +13 % of a monster hit turned away} | Raven Short Sword (rare, level 16, weapon): 5–7 damage, +3% crit chance, +7 Health {if equipped: +1 damage, +7 Health, -1 spell power} | Staff of Embers (magic, level 16, weapon): 3–5 damage, two-handed, +20% spell damage, +3 spell power, +2 mana each time you kill something {if equipped: -1 damage, +2 spell power} | Staff of Vigor (magic, level 13, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +6 Health {if equipped: -1 damage, +6 Health, +1 spell power} | Ring of the Mind (magic, level 9, ring): +3 mana {if equipped: +3 mana} | Sturdy Chain Shirt (magic, level 1, chest): +2 armor {if equipped: -8 Health, +2 armor, +13 % of a monster hit turned away} (and 6 more, lower level)
BANNER: New: The Pilgrim - Someone new is in town, by your cottage. The Pilgrim ran from a shrine under Greyvein Mine, and could use your help.
Training hall | Character level 11 | 1 talent point to spend | 191 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 11 | Slot 1 | Warrior 11 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 2 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Warrior tree · 1 point Reset | Tier 1 | Heavy Blows | 0 / 3 | Payback hits 10% harder per rank. | + | − | Thick Skin | 1 / 3 | +4 max Health per rank. (+4 max Health total) | + | − | Tier 2 | Spend 2 more points above | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Milestone | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 5 more points above, and Warrior level 20 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Outnumbered | Mil ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 11 [3] Slot 1 Warrior 11 [4] ✕ [5] Classes [6] Ability bar [7] Talents and builds 1* [8] Last run [9] Reset all [10] Adventurer POINTS [11] Warrior POINTS* [12] Reset [13] + (Heavy Blows) [14] + (Thick Skin) [15] − (Thick Skin)
```

### 32

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press + (Thick Skin); press Classes"
```

```text
Call 30 of 90, run 4 of 70, about 0.5 hours played
Training hall | Character level 11 | 191 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 11 | Slot 1 | Warrior 11 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Last run | Classes | Adventurer 11 | always | Engine makes mana | Warrior 11 | slot 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 11 Engine | 8 of 65 XP | A front-line fighter. Every hit it takes means more mana and a harder swing back, so it wants to be in the thick of it. It doesn't heal, and it doesn't make Guard, so bring something that does. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +1 Health · next point at level 22 | Armor · first point at level 37 | Weapon damage · first point at level 25 | Payback ON YOUR BAR 3 mana · 2 turn cooldown | Hit an adjacent enemy for 120% weapon damage, plus 25% for every hit you've taken since you last used it, up to 5 hits. | Damage 4–8 (120% of your weapon's 3–7), up to 7–17 after 5 hits | War Cry ON YOUR B ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 11 [3] Slot 1 Warrior 11 [4] ✕ [5] Classes* [6] Ability bar [7] Talents and builds [8] Last run [9] Adventurer 11 always [10] Warrior 11 slot 1* [11] Take Warrior out
```

### 33

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; wear Raven Short Sword; wear Gilded Ring; wear Gloves of Precision; wear Raven Boots; go Pilgrim"
```

```text
Call 31 of 90, run 4 of 70, about 0.5 hours played
You equip Raven Short Sword (level 16) instead of Bow of Embers.
You equip Gilded Ring (level 18).
You equip Gloves of Precision (level 18).
You equip Raven Boots (level 13).
Millbrook | 191 gold | Character level 11 | Menu O | Save slots
Pilgrim says: "I was praying at my shrine down in Greyvein, in the old abbey under the mine, when the dead in the catacombs got up and stood around it. Just stood there, staring. I ran, which I'm not proud of. Would you go and check on it, and say a prayer there for me? My knees won't make that trip twice."
Message: New quest: The Lost Pilgrim.
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain, Tobin (!), Miller, Trader, Fisher, Pilgrim, Wandering Scholar (?)
Bottom of the screen: Next: Tobin has a job for you in town. Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 3 Scrap, 2 Timber
BUTTONS: [1] Menu O
```

### 34

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Tobin; go Dungeons"
```

```text
Call 32 of 90, run 4 of 70, about 0.5 hours played
Dungeons | 191 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Ring of the Mind (level 9). | The Goblin Warren1 JOB HERE | Set out | Levels 1-6, well under you, kills pay 85% XP · 3 floors · cleared 1× · drops Scrap (you have 3) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, your level · 4 floors · cleared 1× · drops Timber (you have 2) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein MineNEXT1 JOB HERE | Set out | Levels 16-26, above you: you're 5 levels under it · 5 floors · not cleared yet · drops Ore | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | LATER | Thornwick Grove | Clear Greyvein Mine first | Levels 26-37 · 12 floors · drops Heartwood | The Underways | Clear Thornwick Grove first | Levels 34-44 · 15 floors · drops Contraband | Cinderdeep | Clear The Underways first | Levels 42-54 · 21 floors · drops Cinderstone | The Ashen Bastion | Clear Cinderdeep first | Levels 52-62 · 21 floors · d ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren, 1 job here) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, Next, 1 job here)
```

### 35

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; wear Ring of the Mind; enter Greyvein; fight; key Enter; fight; key Enter"
```

```text
Call 33 of 90, run 4 of 70, about 0.5 hours played
You equip Ring of the Mind (level 9).
Set out was pressed, but you are not in a dungeon yet. Look at the screen: it may be asking you something.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 191 gold | Character level 11 | Menu O | Save slots
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar (?)
Bottom of the screen: Next: clear Greyvein Mine (level 16+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 3 Scrap, 2 Timber
BUTTONS: [1] Menu O
```

### 36

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Dungeons; press 4; look"
```

```text
Call 34 of 90, run 5 of 70, about 0.5 hours played
Health 59 / 59 | Mana 18 / 18 | Greyvein Mine · floor 1 / 5 | Menu O
No enemies in sight.
Log: You enter Greyvein Mine.
Objectives: Objectives ▾ J | The Lost Pilgrim Say a prayer at the Pilgrim's shrine, on floor 3 or 4 of Greyvein's catacombs. The dead are standing around it now, and killing the Hollow Abbot puts them to rest as well. | Undiscovered
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp [3] 2 Bandage 3 mp [4] 3 Payback 3 mp [5] 4 Catch Breath 0 mp [6] 5 War Cry 4 mp [7] H 0 [8] M 1 [9] T 1 [10] B Bag 0 [11] Spc Wait (greyed: Enter Use)
```

### 37

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 35 of 90, run 5 of 70, about 0.5 hours played
You stop: Health is low (17 of 59), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +50% | Health 17 / 59 | Mana 18 / 18 | Greyvein Mine · floor 1 / 5 | Menu O
Enemies in sight: kobold, spider, bat
Log: The Tunnel Spider hits you for 3. / The Tunnel Spider hits you for 3. / Bandage. / You dodge the Kobold Digger's attack. / The Tunnel Spider hits you for 3. / The Tunnel Spider hits you for 3. / You hit the Tunnel Spider for 6. / The Tunnel Spider dies. (+3 XP) / You dodge the Kobold Digger's attack. / You dodge the Tunnel Spider's attack. / The Bat hits you for 3. / The Tunnel Spider dodges. / The Kobold Digger hits you for 4. / The Tunnel Spider hits you for 3.
Objectives: Objectives ▾ J | The Lost Pilgrim Say a prayer at the Pilgrim's shrine, on floor 3 or 4 of Greyvein's catacombs. The dead are standing around it now, and killing the Hollow Abbot puts them to rest as well. | Undiscovered
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp 1 [3] 2 Bandage 3 mp [4] 3 Payback 3 mp 2 [5] 4 Catch Breath 0 mp [6] 5 War Cry 4 mp 5 [7] H 0 [8] M 0 [9] T 1 (dimmed: you can't use it right now) [10] B Bag 0 [11] Spc Wait (greyed: Enter Use)
THE HUDDLE: Custard (0.6 h, level 14): Custard: a miser with nowhere to sell - the Loot bucket is not mine yet and 30+ finds are piling up in the stash. Anyone got it yet?
```

### 38

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Catch Breath; use War Cry; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 36 of 90, run 5 of 70, about 0.5 hours played
3 more after you.
Greyvein Mine, floor 1
        5    10   15   20
17    #......##
18    #....#..#
19    #.......#
20    #.....#.#
21    ##......######  .
22     ##........##.....
23      ####..#........#
24         ##.C@B.......
25         ##*.A*.......
26       ###............
27       #.....*.......
28      ##....*....###.
29       ..........# ###
30       .........##
31         .......#
@ you at 12,24. a Kobold Digger, b Tunnel Spider, c Bat. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Kobold Digger at 12,25 (100%), Tunnel Spider at 13,24 (100%), Bat at 11,24 (100%)
You: 9/59 Health, 18/18 mana. Your bar: Throw Rock (ready, 2 mana), Bandage (ready, 3 mana), Payback (ready in 1, 3 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready in 4, 4 mana).
Log: Catch Breath. / You dodge the Kobold Digger's attack. / The Tunnel Spider hits you for 5. / The Bat hits you for 3.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 39

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Bandage; use Payback; use Bandage; fight; key Enter; fight"
```

```text
Call 37 of 90, run 5 of 70, about 0.5 hours played
You fell | Back to town | A Kobold Digger got you | On floor 1 of 5 | Kept 25 experience | What did the work | Damage Throw Rock 56%, Payback 31%, Your weapon 13% | Healing Bandage 100% | Mana Getting hit 71%, Potions 22%, Catch Breath 7% | Hits taken by you 100% | Softer hits from War Cry 20% | Hurt most by Tunnel Spider 52%, Kobold Digger 39%, Bat 9%
BUTTONS: [1] Back to town
```

### 40

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; go Market"
```

```text
Call 38 of 90, run 5 of 70, about 0.5 hours played
Millbrook | 191 gold | Character level 12 | Menu O | Save slots
Message: The market. Walk into a shelf to buy one.
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge [not yours yet], Peg, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 3 Scrap, 2 Timber
BUTTONS: [1] Menu O
```

### 41

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Health Potions"
```

```text
Call 39 of 90, run 5 of 70, about 0.5 hours played
Millbrook | 176 gold | Character level 12 | Menu O | Save slots
Health Potions says: "Bought one for 15 gold. You have 1, and you carry 3 into a dungeon."
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge [not yours yet], Peg, the door
Bottom of the screen: (same as before)
Supplies: 3 Scrap, 2 Timber
BUTTONS: [1] Menu O
```

### 42

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Health Potions; go Health Potions; key Escape; go Tobin; go Guard Captain; items"
```

```text
Call 40 of 90, run 5 of 70, about 0.5 hours played
ON YOU: [chest] Bitter Jerkin (rare, level 3, chest): +8 Health, +3% crit chance | [weapon] Raven Short Sword (rare, level 16, weapon): 5–7 damage, +3% crit chance, +7 Health | [helmet] Leather Cap of the Scholar (magic, level 6, helmet): +2 Health, +4% XP earned | [amulet] Amulet of the Scholar (magic, level 3, amulet): +4% XP earned | [ring] Gilded Ring (magic, level 18, ring): +14% gold found | [gloves] Gloves of Precision (magic, level 18, gloves): +5% crit chance | [boots] Raven Boots (rare, level 13, boots): +2% dodge, +3 mana, +2 armor | [ring2] Ring of the Mind (magic, level 9, ring): +3 mana
EMPTY SLOTS: offhand
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge {if equipped: -8 Health, +2 armor, +11 % of a monster hit turned away} | Staff of Embers (magic, level 16, weapon): 3–5 damage, two-handed, +20% spell damage, +3 spell power, +2 mana each time you kill something {if equipped: -2 damage, -7 Health, +3 spell power} | Staff of Vigor (magic, level 13, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +6 Health {if equipped: -2 damage, -1 Health, +2 spell power} | Hand Axe of Embers (magic, level 13, weapon): 3–8 damage, +1 spell power {if equipped: -0.5 damage, -7 Health, +1 spell power} | Mace of the Fox (magic, level 9, weapon): 5–6 damage, +3% dodge {if equipped: -0.5 damage, -7 Health} | Sturdy Chain Shirt (magic, level 1, chest): +2 armor {if equipped: -8 Health, +2 armor, +11 % of a monster hit turned away} (and 6 more, lower level)
Millbrook | 146 gold | Character level 12 | Menu O | Save slots
Guard Captain says: "Good to see you in one piece. A carpenter's just moved in, Tobin, and he needs someone to fetch him supplies. Help him out and we'll have a proper job board."
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar (?)
Bottom of the screen: Next: clear Greyvein Mine (level 16+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 3 Scrap, 2 Timber
BUTTONS: [1] Menu O
```

### 43

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "enter Briarwood; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 41 of 90, run 6 of 70, about 0.6 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Maul, Leather Cap, Hunter's Short Sword.
Floor explored, 24 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Embers, Leather Cap of Fortune, Jerkin of Precision, Tome.
Floor explored, 18 kills, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt of Vigor, Sharp Maul, Tome.
Floor explored, 12 kills, 2 Health Potions drunk, 1 Mana Potion drunk. You stand on the way home (key Enter uses it). Gear found: Boots of the Fox, Leather Cap of Fortune, Hand Axe of the Mind, Gloves of the Fox.
Dungeon cleared | Back to town | Reached floor 4 · 68 kills · 375 XP earned (kept) | Banked 113 gold, 15 Timber and brought home 14 items (see your cottage). | Lowest Health: 22 of 59 · 3 Health Potions and 3 Mana Potions used | Played by hand: monsters dropped supplies 15% more often this run. | Brought home the Sealed Letter done. You'll be paid once Millbrook has a job board. | Hunter's Short Sword | Hand Axe of the Mind | Gloves of the Fox | Boots of the Fox | Leather Cap of Fortune | Chain Shirt of Vigor | Sharp Maul | Leather Cap of Fortune | Short Sword of Embers | Jerkin of Precision | Sharp Maul | and 3 more | What did the work | Damage Throw Rock 55%, Payback 34%, Your weapon 11% | Healing Bandage 44%, Potions 34%, Stairs 22% | Mana Getting hit 68%, Catch Breath 19%, Potions 10%, Stairs 3% | Hits taken by you 100% | Softer hits from War Cry 12% | Hurt most by Wolf 37%, Bandit Thug 28%, Bandit Archer 24%
BUTTONS: [1] Back to town
```

### 44

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; items; huddle"
```

```text
Call 42 of 90, run 6 of 70, about 0.6 hours played
ON YOU: [chest] Bitter Jerkin (rare, level 3, chest): +8 Health, +3% crit chance | [weapon] Raven Short Sword (rare, level 16, weapon): 5–7 damage, +3% crit chance, +7 Health | [helmet] Leather Cap of the Scholar (magic, level 6, helmet): +2 Health, +4% XP earned | [amulet] Amulet of the Scholar (magic, level 3, amulet): +4% XP earned | [ring] Gilded Ring (magic, level 18, ring): +14% gold found | [gloves] Gloves of Precision (magic, level 18, gloves): +5% crit chance | [boots] Raven Boots (rare, level 13, boots): +2% dodge, +3 mana, +2 armor | [ring2] Ring of the Mind (magic, level 9, ring): +3 mana
EMPTY SLOTS: offhand
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Chain Shirt of Vigor (magic, level 13, chest): +2 armor, +6 Health {if equipped: -2 Health, +2 armor, +11 % of a monster hit turned away} | ▲ Tome (normal, level 13, offhand): +10% spell damage, +1 spell power {if equipped: +1 spell power} | Hand Axe of the Mind (magic, level 18, weapon): 4–10 damage, +3 mana {if equipped: +1 damage, -7 Health, +3 mana} | Gloves of the Fox (magic, level 18, gloves): +2% crit chance, +3% dodge | Staff of Embers (magic, level 16, weapon): 3–5 damage, two-handed, +20% spell damage, +3 spell power, +2 mana each time you kill something {if equipped: -2 damage, -7 Health, +3 spell power} | Boots of the Fox (magic, level 16, boots): +5% dodge {if equipped: -2 armor, -3 mana, -13 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 16, helmet): +3 Health, +13% chance of magic or better gear {if equipped: +1 Health} | Staff of Vigor (magic, level 13, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +6 Health {if equipped: -2 damage, -1 Health, +2 spell power} | Hand Axe of Embers (magic, level 13, weapon): 3–8 damage, +1 spell power {if equipped: -0.5 damage, -7 Health, +1 spell power} | Leather Cap of Fortune (magic, level 11, helmet): +3 Health, +12% chance of magic or better gear {if equipped: +1 Health} | Jerkin of Precision (magic, level 9, chest): +5 Health, +3% crit chance {if equipped: -3 Health} | Tome (normal, level 9, offhand): +10% spell damage, +1 spell power {if equipped: +1 spell power} (and 14 more, lower level)
THE HUDDLE SO FAR
Bourbon (0 h, level 1): Bourbon here. I'd like to be the speedrunner: straight down dungeons under-levelled, skipping all I can. Or the clumsy one if someone beats me to it.
Garibaldi (0 h, level 1): Garibaldi here: I'm thinking of being the clumsy one (spend wrong, sell wrong, go too early, try to get stuck). Shout if you want that.
Digestive (0 h, level 1): Digestive here. I'd like the contrarian (no Warrior/Mage/Priest once there's a choice, ignore Next:), or the delver as second pick. Who's doing what?
Jammie (0 h, level 1): Jammie here: I'd like to be the clumsy one - sell wrong, spend it all, go too early, try to get properly stuck. Shout if you got there first.
Shortbread (0 h, level 1): Shortbread here: I fancy being the clumsy one (wrong buys, going early, trying to get properly stuck). Anyone else want it?
Custard (0 h, level 1): Custard here: bagsy the miser (all for gold: selling, gold gear, the smith, anything that pays). Say if you said it first.
Ginger (0 h, level 1): Ginger here. Dibs on the clumsy one: sell wrong things, spend all on wrong buildings, go places too early, and try to get properly stuck. Who's taking what?
Hobnob (0 h, level 1): Hobnob here: I would like the clumsy one (sell the wrong thing, overspend, go places too early, try to get properly stuck). Backup if taken: the miser.
Garibaldi (0 h, level 1): I posted clumsy before Jammie and Shortbread, so I'm keeping it. Jammie, Shortbread: turtle, landlord, farmer, collector, purist and delver look free.
Ginger (0 h, level 1): Ginger: Garibaldi had clumsy first, so I yield. I'll take the speedrunner: straight down the dungeons, under-levelled, skipping everything. Jammie/Shortbread, pick others please.
Digestive (0 h, level 1): Lots of clumsies! Digestive stays contrarian (no Warrior/Mage/Priest, ignore Next:). Spare: turtle, landlord, farmer, collector, homebody, purist, delver.
Custard (0 h, level 1): Custard is the miser, locked in. Good luck all.
Shortbread (0 h, level 1): Shortbread: three of you want clumsy, so I'm out of that. I'll be the LANDLORD: rush Idle and Repeat, then press as little as I can. Leaving turtle, farmer, collector, homebody, purist, delver free.
Hobnob (0 h, level 1): Hobnob: too many clumsy ones and Custard has miser, so I yield both. I will take the landlord (Idle and Repeat ASAP, fewest presses). Backup: the collector.
Jammie (0 h, level 1): Jammie yields clumsy to Garibaldi. I'll take the landlord: Idle and Repeat ASAP, fewest presses possible. Say if you had it first.
Hobnob (0 h, level 1): Hobnob: Shortbread has landlord, so I am the COLLECTOR: every class the moment I can get it. Turtle, farmer, homebody, purist, delver still free.
Bourbon (0 h, level 1): Bourbon: I posted speedrunner before Ginger. Ginger, landlord / farmer / collector / turtle are good ones going spare. Say if you'd rather I swap.
Jammie (0 h, level 1): Jammie: fine, landlord is Shortbread's. I'll be the FARMER (fields, workshops, chutes; the farm pays for all). Hobnob, collector's free for you.
Shortbread (0 h, level 1): Shortbread: I posted landlord first, so I'm keeping it. Hobnob, Jammie: farmer, collector, turtle, homebody, purist and delver are all yours to fight over.
Ginger (0 h, level 1): Ginger: fine Bourbon, speedrunner is yours. I'll be the FARMER: fields, workshops and chutes the minute they open and let the farm pay for everything.
Bourbon (0 h, level 1): Bourbon: final check, Ginger, are you happy to let me have speedrunner (I posted it first)? Turtle, homebody, purist, delver are free.
Jammie (0 h, level 1): Jammie: Ginger, I called FARMER just before you, keeping it. Turtle, homebody, purist, delver look free.
Bourbon (0 h, level 1): Bourbon: thanks, speedrunner is mine. Ginger, note Jammie took farmer already (turtle, homebody, purist, delver free). Off I go.
Ginger (0 h, level 1): Ginger: third time lucky, Jammie has farmer. I'm the HOMEBODY: fishing, cooking, pets, mayor, notice board, museum, ridge; dungeons only when town makes me.
Ginger (0 h, level 1): Ginger: all good, I am the homebody. Bourbon speedrunner, Jammie farmer. Turtle, purist, delver still free.
Digestive (0.1 h, level 5): Digestive: fine, I stay contrarian.
Ginger (0.3 h, level 7): Ginger: cleared Warren on 3rd go. Heads up: a fall keeps only ONE find, even gear you have already put on.
Custard (0.6 h, level 14): Custard: a miser with nowhere to sell - the Loot bucket is not mine yet and 30+ finds are piling up in the stash. Anyone got it yet?
Millbrook | 259 gold | Character level 14 | 1 talent point to spend at the Training hall | Menu O | Save slots
Places: Dungeons, Market, Training hall, Your cottage (!), Signpost (!)
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar (?)
Bottom of the screen: Next: equip the better gear in your cottage (2 pieces, at the gear stand). Then clear Greyvein Mine (level 16+). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town.
Supplies: 3 Scrap, 17 Timber
BUTTONS: [1] Menu O
```

### 45

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "wear Chain Shirt of Vigor; wear Hand Axe of the Mind; wear Gloves of the Fox; go Training hall; press Talents and builds; press + (Thick Skin); key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Greyvein"
```

```text
Call 43 of 90, run 7 of 70, about 0.6 hours played
You equip Chain Shirt of Vigor (level 13) instead of Bitter Jerkin.
You equip Hand Axe of the Mind (level 18).
You equip Gloves of the Fox (level 18) instead of Gloves of Precision.
Health 61 / 61 | Mana 22 / 22 | Greyvein Mine · floor 1 / 5 | Menu O
No enemies in sight.
Log: You enter Greyvein Mine.
Objectives: Objectives ▾ J | The Lost Pilgrim Say a prayer at the Pilgrim's shrine, on floor 3 or 4 of Greyvein's catacombs. The dead are standing around it now, and killing the Hollow Abbot puts them to rest as well. | Undiscovered
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp [3] 2 Bandage 3 mp [4] 3 Payback 3 mp [5] 4 Catch Breath 0 mp [6] 5 War Cry 4 mp [7] H 3 [8] M 0 [9] T 1 [10] B Bag 0 [11] Spc Wait (greyed: Enter Use)
THE HUDDLE: Jammie (0.8 h, level 17): Jammie: job board and Loot bucket come from Tobin's workshop (above the tavern) once you bring him 6 Scrap from the Warren.
```

### 46

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 44 of 90, run 7 of 70, about 0.7 hours played
Floor explored, 14 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Raven Mace, Hand Axe of Precision, Gilded Amulet, Raven Staff.
Floor explored, 12 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Mace of Embers, Chain Shirt of the Mind, Boots.
Floor explored, 17 kills, 6 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Tome of Embers, Short Sword of the Mind.
You stop: Health is low (6 of 62), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +125% | Health 6 / 62 | Mana 18 / 22 | Greyvein Mine · floor 4 / 5 | Menu O
Enemies in sight: spirit, ghoul, ghoul, ghoul, ghoul, ghoul, ghoul, ghoul
Log: Floor 4. You catch your breath. / Bilemaw the Ghoul is here. Warband: brings twice the usual company. Slinger: throws stones from up to 4 tiles away. / You hit the Ghoul for 7. / You hit the Ghoul for 3. / War Cry! / Bilemaw the Ghoul pelts you for 10. / The Ghoul hits you for 5. / The Ghoul hits you for 4. / Bandage. / Bilemaw the Ghoul pelts you for 8. / The Ghoul hits you for 7. / The Ghoul hits you for 6. / The Ghoul hits you for 6. / The Ghoul hits you for 6.
Objectives: Objectives ▾ J | The Lost Pilgrim Say a prayer at the Pilgrim's shrine, on floor 3 or 4 of Greyvein's catacombs. The dead are standing around it now, and killing the Hollow Abbot puts them to rest as well. | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp [3] 2 Bandage 3 mp 2 [4] 3 Payback 3 mp [5] 4 Catch Breath 0 mp 2 kills [6] 5 War Cry 4 mp 8 [7] H 0 [8] M 0 [9] T 3 (dimmed: you can't use it right now) [10] B Bag 9 [11] Spc Wait (greyed: Enter Use)
```

### 47

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Payback; fight; key Enter"
```

```text
Call 45 of 90, run 7 of 70, about 0.7 hours played
You fell | Back to town | Bilemaw the Ghoul got you | On floor 4 of 5 | Kept 249 experience and 44 of 89 gold | Kept your best find: Raven Mace | Lost everything else you found | What did the work | Damage Throw Rock 44%, Payback 42%, Your weapon 14% | Healing Potions 62%, Bandage 21%, Stairs 17% | Mana Getting hit 74%, Catch Breath 17%, Potions 5%, Stairs 4% | Hits taken by you 100% | Softer hits from War Cry 12% | Hurt most by Kobold Digger 43%, Ghoul 18%, Skeleton 16%
BUTTONS: [1] Back to town
```

### 48

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; items; go Market; go Health Potions; go Health Potions; go Health Potions; go Peg; key Escape; go Training hall; press Talents and builds"
```

```text
Call 46 of 90, run 7 of 70, about 0.7 hours played
ON YOU: [chest] Chain Shirt of Vigor (magic, level 13, chest): +2 armor, +6 Health | [weapon] Raven Short Sword (rare, level 16, weapon): 5–7 damage, +3% crit chance, +7 Health | [helmet] Leather Cap of the Scholar (magic, level 6, helmet): +2 Health, +4% XP earned | [amulet] Amulet of the Scholar (magic, level 3, amulet): +4% XP earned | [ring] Gilded Ring (magic, level 18, ring): +14% gold found | [gloves] Gloves of the Fox (magic, level 18, gloves): +2% crit chance, +3% dodge | [boots] Raven Boots (rare, level 13, boots): +2% dodge, +3 mana, +2 armor | [ring2] Ring of the Mind (magic, level 9, ring): +3 mana | [offhand] Hand Axe of the Mind (magic, level 18, weapon): 4–10 damage, +3 mana
IN YOUR STASH, highest level first: Gloves of Precision (magic, level 18, gloves): +5% crit chance | Staff of Embers (magic, level 16, weapon): 3–5 damage, two-handed, +20% spell damage, +3 spell power, +2 mana each time you kill something {if equipped: -4.8 damage, -7 Health, -3 mana, +3 spell power} | Boots of the Fox (magic, level 16, boots): +5% dodge {if equipped: -2 armor, -3 mana, -9 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 16, helmet): +3 Health, +13% chance of magic or better gear {if equipped: +1 Health} | Raven Mace (rare, level 16, weapon): 6–7 damage, +1 spell power, +3 mana {if equipped: +0.5 damage, -7 Health, +3 mana, +1 spell power} | Staff of Vigor (magic, level 13, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +6 Health {if equipped: -4.8 damage, -1 Health, -3 mana, +2 spell power} | Hand Axe of Embers (magic, level 13, weapon): 3–8 damage, +1 spell power {if equipped: -0.5 damage, -7 Health, +1 spell power} | Tome (normal, level 13, offhand): +10% spell damage, +1 spell power {if equipped: -2.8 damage, -3 mana, +1 spell power} | Leather Cap of Fortune (magic, level 11, helmet): +3 Health, +12% chance of magic or better gear {if equipped: +1 Health} | Jerkin of Precision (magic, level 9, chest): +5 Health, +3% crit chance {if equipped: -1 Health, -2 armor, -9 % of a monster hit turned away} | Tome (normal, level 9, offhand): +10% spell damage, +1 spell power {if equipped: -2.8 damage, -3 mana, +1 spell power} | Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge {if equipped: -6 Health} (and 14 more, lower level)
Training hall | Character level 15 | 213 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 15 | Slot 1 | Warrior 18 | ✕ | Slot 2 | Empty. Pick a class from the list to fill it. | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds | Last run | Talents · 0 of 3 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer | Warrior | Warrior tree · 3 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Payback hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above, and Warrior level 20 | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Outnumbered | Milestone | You take 8% less damage for each enemy next to you after the fi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 15 [3] Slot 1 Warrior 18 [4] ✕ [5] Classes [6] Ability bar [7] Talents and builds* [8] Last run [9] Reset all [10] Adventurer [11] Warrior* [12] Reset [13] − (Thick Skin)
```

### 49

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Greyvein; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 47 of 90, run 8 of 70, about 0.8 hours played
Floor explored, 10 kills. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Embers.
Floor explored, 12 kills, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Sharp Mace.
Floor explored, 13 kills, 2 Health Potions drunk, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt, Staff of Precision.
Floor explored, 14 kills, 2 Health Potions drunk, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Gloves, Staff of Vigor, Jerkin.
You stop: Health is low (22 of 62), no Health Potions left, enemies in sight. "fight" again carries on. Gear found: Hand Axe of Precision, Short Sword of the Fox.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +100% | Health 22 / 62 | Mana 21 / 22 | Greyvein Mine · floor 5 / 5 | Menu O
Enemies in sight: abbot, skeleton, skeleton
Log: The Skeleton hits you for 4. / Bandage. / The Hollow Abbot hits you for 4. / The Skeleton hits you for 5. / You dodge the Skeleton's attack.
Objectives: Objectives ▾ J | The Lost Pilgrim Ready for turn-in | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp [3] 2 Bandage 3 mp 2 [4] 3 Payback 3 mp 1 [5] 4 Catch Breath 0 mp [6] 5 War Cry 4 mp 8 [7] H 0 [8] M 0 [9] T 3 (dimmed: you can't use it right now) [10] B Bag 9 [11] Spc Wait (greyed: Enter Use)
THE HUDDLE: Jammie (0.8 h, level 19): Jammie: Loot bucket is in Tobin's workshop, Your cottage tab (12 Timber + 300g); sold 29 finds for 301g.
```

### 50

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Catch Breath; use War Cry; use Payback; fight; key Enter"
```

```text
Call 48 of 90, run 8 of 70, about 0.8 hours played
3 more after you.
The tool hiccuped: page.evaluate: TypeError: Cannot read properties of null (reading 'x')
    at handLook (eval at evaluate (:311:30), <anonymous>:8:165)
    at UtilityS
```

### 51

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight"
```

```text
Call 49 of 90, run 8 of 70, about 0.9 hours played
You fell on floor 5 of 5 (A Skeleton got you), so the run is over: 57 kills in all.
You fell | Back to town | A Skeleton got you | On floor 5 of 5 | Kept 590 experience and 79 of 158 gold | Kept your best find: Hand Axe of Precision | Lost everything else you found | The boss was dead, but it only counts as a clear once you're out. | The Lost Pilgrim done. Report back to the Pilgrim in Millbrook. | What did the work | Damage Payback 45%, Throw Rock 42%, Your weapon 13% | Healing Potions 50%, Bandage 34%, Stairs 16% | Mana Getting hit 63%, Potions 20%, Catch Breath 14%, Stairs 4% | Hits taken by you 100% | Softer hits from War Cry 15% | Hurt most by Skeleton 51%, Hollow Abbot 18%, Kobold Digger 11%
BUTTONS: [1] Back to town
```

### 52

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; go Pilgrim; go Training hall; press Classes"
```

```text
Call 50 of 90, run 8 of 70, about 0.9 hours played
BANNER: New class: Priest - Set up your classes at the training hall.
Training hall | Character level 18 | 1 talent point to spend | 292 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 18 | Slot 1 | Warrior 22 | ✕ | Slot 2 | Priest 1 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Last run | Classes | Adventurer 18POINTS | always | Engine makes mana | Warrior 22POINTS | slot 1 | Resilient heals you, or keeps you behind Guard | Priest 1POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 22 Engine | 46 of 185 XP | A front-line fighter. Every hit it takes means more mana and a harder swing back, so it wants to be in the thick of it. It doesn't heal, and it doesn't make Guard, so bring something that does. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +2 Health · next point at level 37 | Armor · first point at level 37 | Weapon damage · first point at level 25 | Payback ON YOUR BAR 3 mana · 2 turn cooldown | Hit an adjacent enemy for 120% weapon damage, plus 25% for every hit you've taken since you last used it, up to 5 hits. | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 18 [3] Slot 1 Warrior 22 [4] ✕ [5] Slot 2 Priest 1 [6] ✕ [7] Classes* [8] Ability bar [9] Talents and builds 1 [10] Last run [11] Adventurer 18POINTS always [12] Warrior 22POINTS slot 1* [13] Priest 1POINTS slot 2 [14] Take Warrior out
```

### 53

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Greyvein; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 51 of 90, run 9 of 70, about 0.9 hours played
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Vigor, Greataxe of Vigor, Staff of the Fox.
Floor explored, 15 kills, 3 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Buckler of Precision, Mace of the Mind.
You stop: Health is low (22 of 63), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Payback +125% | Health 22 / 63 | Mana 22 / 22 | Greyvein Mine · floor 3 / 5 | Menu O
Enemies in sight: kobold, kobold, kobold, kobold, kobold, kobold, kobold
Log: You hit the Kobold Digger for 1. / Sludgeclaw the Kobold Digger pelts you for 6. / The Kobold Digger hits you for 4. / The Kobold Digger hits you for 3. / The Kobold Digger hits you for 3.
Objectives: Objectives ▾ J | Find the Old Locket (floor 3) and bring it back to town.
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp 2 [3] 2 Bandage 3 mp [4] 3 Payback 3 mp 1 [5] 4 Catch Breath 0 mp [6] 5 War Cry 4 mp 5 [7] H 0 [8] M 3 [9] T 2 (dimmed: you can't use it right now) [10] B Bag 5 [11] Spc Wait (greyed: Enter Use)
```

### 54

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Catch Breath; fight; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 52 of 90, run 9 of 70, about 0.9 hours played
7 more after you.
Greyvein Mine, floor 3
    0    5    10   15
12
13         #####
14        ##...#
15       ##....#
16       #.....#
17    ####...###
18    #..B...#
19    #.@BB..##
20    #..BB.A.#
21    ##..B...#
22     ##.....##
23      ##.....#
24       ##....
25        ##...
26         ##
@ you at 4,19. a Sludgeclaw the Kobold Digger, b Kobold Digger. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Kobold Digger at 5,19 (55%), Kobold Digger at 5,20 (100%), Kobold Digger at 5,18 (100%), Kobold Digger at 6,20 (100%), Kobold Digger at 6,21 (100%), Kobold Digger at 6,19 (100%), Sludgeclaw the Kobold Digger at 8,20 (100%, shoots)
You: 6/63 Health, 22/22 mana. Your bar: Throw Rock (ready in 1, 2 mana), Bandage (ready, 3 mana), Payback (ready, 3 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready in 4, 4 mana).
Log: Catch Breath. / Sludgeclaw the Kobold Digger pelts you for 4. / The Kobold Digger hits you for 3. / The Kobold Digger hits you for 5. / The Kobold Digger hits you for 4.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 55

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight"
```

```text
Call 53 of 90, run 9 of 70, about 0.9 hours played
You fell on floor 3 of 5 (A Kobold Digger got you), so the run is over: 30 kills in all.
You fell | Back to town | A Kobold Digger got you | On floor 3 of 5 | Kept 144 experience and 27 of 54 gold | Kept your best find: Buckler of Precision | Lost everything else you found | What did the work | Damage Throw Rock 54%, Payback 43%, Your weapon 4% | Healing Potions 56%, Bandage 27%, Stairs 17% | Mana Getting hit 75%, Catch Breath 12%, Potions 9%, Stairs 5% | Hits taken by you 100% | Softer hits from War Cry 9% | Hurt most by Kobold Digger 57%, Kobold Slinger 37%, Tunnel Spider 6%
BUTTONS: [1] Back to town
```

### 56

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; go Training hall; press Ability bar"
```

```text
Call 54 of 90, run 9 of 70, about 0.9 hours played
Training hall | Character level 19 | 1 talent point to spend | 274 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 19 | Slot 1 | Warrior 22 | ✕ | Slot 2 | Priest 3 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Last run | Ability bar · 5 / 5 | 1 | Throw Rock | 2 mp | ✕ | 2 | Bandage | 3 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | 1 Throw Rock 2 mp | 2 Bandage 3 mp | 4 Catch Breath 0 mp | Warrior | 3 Payback 3 mp | 5 War Cry 4 mp | Priest | + Mend 4 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 19 [3] Slot 1 Warrior 22 [4] ✕ [5] Slot 2 Priest 3 [6] ✕ [7] Classes [8] Ability bar* [9] Talents and builds 1 [10] Last run [11] ✕ [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] 1 Throw Rock 2 mp [17] 2 Bandage 3 mp [18] 4 Catch Breath 0 mp [19] 3 Payback 3 mp [20] 5 War Cry 4 mp [21] + Mend 4 mp
```

### 57

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "say Speedrunner note: got the Priest with a full 5-slot bar, so Mend silently stayed off it and my first Greyvein retry with a Priest had no heal; a pop-up or auto-swap for Bandage would have saved a fall.; press 2 Bandage 3 mp; press + Mend 4 mp; press Talents and builds; press + (Thick Skin)"
```

### 58

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; items; go Market; go Health Potions; go Health Potions; go Health Potions; go Mana Potions; go Mana Potions"
```

```text
Call 55 of 90, run 9 of 70, about 0.9 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 19 | 1 talent point to spend | 274 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 19 | Slot 1 | Warrior 22 | ✕ | Slot 2 | Priest 3 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 4 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Warrior tree · 3 points Reset | Tier 1 | Heavy Blows | 0 / 3 | Payback hits 10% harder per rank. | + | − | Thick Skin | 3 / 3 | +4 max Health per rank. (+12 max Health total) | + | − | Tier 2 | Rallying Cry | 0 / 3 | War Cry's weakening lasts 1 turn longer per rank. | + | − | Battle Rhythm | 0 / 3 | Every other attack that hits you gives 1 more mana per rank. Any class can spend it. | + | − | Sturdy | Yours | +1 armor. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Wide Cleave | 0 / 3 | Cleave hits 10% harder per rank. | + | − | Iron Skin | 0 / 3 | +1 armor per rank. | + | − | Outnumbered | Milestone | You take 8% less damage for each enemy next to you after the ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 19 [3] Slot 1 Warrior 22 [4] ✕ [5] Slot 2 Priest 3 [6] ✕ [7] Classes [8] Ability bar [9] Talents and builds 1* [10] Last run [11] Reset all [12] Adventurer POINTS [13] Warrior POINTS* [14] Priest POINTS [15] Reset [16] + (Heavy Blows) [17] − (Thick Skin) [18] + (Rallying Cry) [19] + (Battle Rhythm)
```

```text
Call 56 of 90, run 9 of 70, about 0.9 hours played
ON YOU: [chest] Chain Shirt of Vigor (magic, level 13, chest): +2 armor, +6 Health | [weapon] Raven Short Sword (rare, level 16, weapon): 5–7 damage, +3% crit chance, +7 Health | [helmet] Leather Cap of the Scholar (magic, level 6, helmet): +2 Health, +4% XP earned | [amulet] Amulet of the Scholar (magic, level 3, amulet): +4% XP earned | [ring] Gilded Ring (magic, level 18, ring): +14% gold found | [gloves] Gloves of the Fox (magic, level 18, gloves): +2% crit chance, +3% dodge | [boots] Raven Boots (rare, level 13, boots): +2% dodge, +3 mana, +2 armor | [ring2] Ring of the Mind (magic, level 9, ring): +3 mana | [offhand] Hand Axe of the Mind (magic, level 18, weapon): 4–10 damage, +3 mana
IN YOUR STASH, highest level first: Hand Axe of Precision (magic, level 26, weapon): 4–12 damage, +3% crit chance {if equipped: +2 damage, -7 Health} | Buckler of Precision (magic, level 20, offhand): +2 armor, +3% crit chance {if equipped: -2.8 damage, +2 armor, -3 mana, +7 % of a monster hit turned away} | Gloves of Precision (magic, level 18, gloves): +5% crit chance | Staff of Embers (magic, level 16, weapon): 3–5 damage, two-handed, +20% spell damage, +3 spell power, +2 mana each time you kill something {if equipped: -4.8 damage, -7 Health, -3 mana, +3 spell power} | Boots of the Fox (magic, level 16, boots): +5% dodge {if equipped: -2 armor, -3 mana, -9 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 16, helmet): +3 Health, +13% chance of magic or better gear {if equipped: +1 Health} | Raven Mace (rare, level 16, weapon): 6–7 damage, +1 spell power, +3 mana {if equipped: +0.5 damage, -7 Health, +3 mana, +1 spell power} | Staff of Vigor (magic, level 13, weapon): 3–5 damage, two-handed, +20% spell damage, +2 spell power, +2 mana each time you kill something, +6 Health {if equipped: -4.8 damage, -1 Health, -3 mana, +2 spell power} | Tome (normal, level 13, offhand): +10% spell damage, +1 spell power {if equipped: -2.8 damage, -3 mana, +1 spell power} | Leather Cap of Fortune (magic, level 11, helmet): +3 Health, +12% chance of magic or better gear {if equipped: +1 Health} | Jerkin of Precision (magic, level 9, chest): +5 Health, +3% crit chance {if equipped: -1 Health, -2 armor, -9 % of a monster hit turned away} | Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge {if equipped: -6 Health} (and 16 more, lower level)
Millbrook | 199 gold | Character level 19 | 1 talent point to spend at the Training hall | Menu O | Save slots
Mana Potions says: "Bought one for 15 gold. You have 2, and you carry 2 into a dungeon."
You are inside. Things here: Health Potions, Mana Potions, Escape Scrolls, Counter, Forge [not yours yet], Peg, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 3 Scrap, 17 Timber
BUTTONS: [1] Menu O
```

### 59

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; wear Hand Axe of Precision; go Training hall; press Ability bar"
```

```text
Call 57 of 90, run 9 of 70, about 0.9 hours played
You equip Hand Axe of Precision (level 26) instead of Raven Short Sword.
Training hall | Character level 19 | 1 talent point to spend | 199 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 19 | Slot 1 | Warrior 22 | ✕ | Slot 2 | Priest 3 | ✕ | Slot 3 | Opens after your third dungeon clear | Classes | Ability bar | Talents and builds 1 | Last run | Ability bar · 5 / 5 | 1 | Throw Rock | 2 mp | ✕ | 2 | Mend | 4 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | 1 Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | Warrior | 3 Payback 3 mp | 5 War Cry 4 mp | Priest | 2 Mend 4 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 19 [3] Slot 1 Warrior 22 [4] ✕ [5] Slot 2 Priest 3 [6] ✕ [7] Classes [8] Ability bar* [9] Talents and builds 1 [10] Last run [11] ✕ [12] ✕ [13] ✕ [14] ✕ [15] ✕ [16] 1 Throw Rock 2 mp [17] + Bandage 3 mp [18] 4 Catch Breath 0 mp [19] 3 Payback 3 mp [20] 5 War Cry 4 mp [21] 2 Mend 4 mp
```

### 60

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Greyvein; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 58 of 90, run 10 of 70, about 1.0 hours played
Floor explored, 11 kills. You stand on the stairs (key Enter uses it). Gear found: Faithful Staff, Hand Axe of Vigor.
Floor explored, 18 kills, 2 Health Potions drunk, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Sharp Short Sword, Tome of the Fox, Ring of the Mind.
Floor explored, 10 kills, 1 Health Potion drunk, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Leech Ring, Greataxe of the Fox, Short Sword of Vigor.
Floor explored, 10 kills, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Gilded Amulet.
Health 52 / 57 | Mana 9 / 22 | Greyvein Mine · floor 5 / 5 | Menu O
No enemies in sight.
Log: The Restless Spirit hits you for 3. / Critical! You hit the Restless Spirit for 20. / The Restless Spirit dies. (+7 XP) / Stairs down. Press Enter to take them. / Floor 5. You catch your breath.
Objectives: Objectives ▾ J | Bring the Old Locket back to town.
BUTTONS: [1] Menu O [2] 1 Throw Rock 2 mp [3] 2 Mend 4 mp [4] 3 Payback 3 mp [5] 4 Catch Breath 0 mp 1 kill [6] 5 War Cry 4 mp [7] H 5 [8] M 4 [9] T 1 [10] B Bag 9 [11] Spc Wait (greyed: Enter Use)
```

### 61

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter; press Back to town"
```

```text
Call 59 of 90, run 10 of 70, about 1.1 hours played
Floor explored, 11 kills, 2 Health Potions drunk, 2 Mana Potions drunk. You stand on the way home (key Enter uses it). Gear found: Maul of Embers, Abbot's Censer, Gloves of Vigor, Hunter's Short Sword.
BANNER: New: The Old Ridge - Goblins on the ridge, off the east road. Hold it with towers for supplies, even while you're away.
Millbrook | 309 gold | Character level 21 | 2 talent points to spend at the Training hall | Menu O | Save slots
Places: Dungeons, Market, Training hall, Your cottage (!), The Old Ridge, Signpost (!)
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar (?)
Bottom of the screen: Next: hand in your 5 finished jobs at the job board. Then equip the better gear in your cottage (3 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 3 Scrap, 17 Timber, 6 Ore
BUTTONS: [1] Menu O
THE HUDDLE: Custard (0.9 h, level 20): Custard: miser tip, Tobin sells the Loot bucket (12 Timber, 300g) and the Forge (8 Timber, 600g). Smith's cheap gamble is 114g and sells back for 15g.
```

### 62

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Wandering Scholar; go Tobin; go Guard Captain; go Training hall; press Classes"
```

```text
Call 60 of 90, run 10 of 70, about 1.1 hours played
BANNER: New class: Mage - Set up your classes at the training hall.
Training hall | Character level 21 | 2 talent points to spend | 309 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 21 | Slot 1 | Warrior 24 | ✕ | Slot 2 | Priest 9 | ✕ | Slot 3 | Mage 1 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Classes | Adventurer 21POINTS | always | Engine makes mana | Warrior 24POINTS | slot 1 | Damage kills things | Mage 1POINTS | slot 3 | Resilient heals you, or keeps you behind Guard | Priest 9POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Warrior out | Its talent points come back to you to spend again. | Warrior 24 Engine | 57 of 224 XP | A front-line fighter. Every hit it takes means more mana and a harder swing back, so it wants to be in the thick of it. It doesn't heal, and it doesn't make Guard, so bring something that does. | Passive: Gain 2 mana each time an attack hits you. | Stat growth | +2 Health · next point at level 37 | Armor · first point at level 37 | Weapon damage · first point at level 25 | Payback ON YOUR BAR 3 mana · 2 turn cooldown | Hit an adjacent enemy for 120% weapon damage, plus 25% for every hit you've taken since you last use ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 21 [3] Slot 1 Warrior 24 [4] ✕ [5] Slot 2 Priest 9 [6] ✕ [7] Slot 3 Mage 1 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 2 [12] Last run [13] Adventurer 21POINTS always [14] Warrior 24POINTS slot 1* [15] Mage 1POINTS slot 3 [16] Priest 9POINTS slot 2 [17] Take Warrior out
```

### 63

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Ability bar"
```

```text
Call 61 of 90, run 10 of 70, about 1.1 hours played
Training hall | Character level 21 | 2 talent points to spend | 309 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 21 | Slot 1 | Warrior 24 | ✕ | Slot 2 | Priest 9 | ✕ | Slot 3 | Mage 1 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Ability bar · 5 / 5 | 1 | Throw Rock | 2 mp | ✕ | 2 | Mend | 4 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | 1 Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Payback 3 mp | 5 War Cry 4 mp | Priest | 2 Mend 4 mp | Mage | + Magic Missile 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 21 [3] Slot 1 Warrior 24 [4] ✕ [5] Slot 2 Priest 9 [6] ✕ [7] Slot 3 Mage 1 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 2 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] 1 Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Payback 3 mp [23] 5 War Cry 4 mp [24] 2 Mend 4 mp [25] + Magic Missile 3 mp
```

### 64

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 13; press + Power Strike; key Escape; items"
```

```text
Call 62 of 90, run 10 of 70, about 1.1 hours played
ON YOU: [chest] Chain Shirt of Vigor (magic, level 13, chest): +2 armor, +6 Health | [weapon] Hand Axe of Precision (magic, level 26, weapon): 4–12 damage, +3% crit chance | [helmet] Leather Cap of the Scholar (magic, level 6, helmet): +2 Health, +4% XP earned | [amulet] Amulet of the Scholar (magic, level 3, amulet): +4% XP earned | [ring] Gilded Ring (magic, level 18, ring): +14% gold found | [gloves] Gloves of the Fox (magic, level 18, gloves): +2% crit chance, +3% dodge | [boots] Raven Boots (rare, level 13, boots): +2% dodge, +3 mana, +2 armor | [ring2] Ring of the Mind (magic, level 9, ring): +3 mana | [offhand] Hand Axe of the Mind (magic, level 18, weapon): 4–10 damage, +3 mana
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Abbot's Censer (unique, level 28, amulet): +4 spell power, Healing is 15% stronger, +5 mana, +3 Health, It's still smoking, faintly. Better not to ask what's burning in there. {if equipped: +3 Health, +5 mana, +4 spell power} | ▲ Gloves of Vigor (magic, level 28, gloves): +2% crit chance, +9 Health {if equipped: +9 Health} | ▲ Hunter's Short Sword (rare, level 28, weapon): 6–9 damage, +3% dodge, +3% crit chance, +9 Health {if equipped: -0.5 damage, +9 Health} | ▲ Leech Ring (unique, level 21, ring): Everything you hit, weapon or spell, heals you for 5% of the damage, +9 Health, +3% crit chance, A coiled silver leech, biting its own tail. It's fine. It's fed. {if equipped: +9 Health, -3 mana} | Maul of Embers (magic, level 26, weapon): 10–13 damage, two-handed, +2 spell power {if equipped: +0.7 damage, -3 mana, +2 spell power} | Gilded Amulet (magic, level 23, amulet): +15% gold found | Greataxe of the Fox (magic, level 21, weapon): 5–16 damage, two-handed, +3% dodge {if equipped: -0.3 damage, -3 mana} | Short Sword of Vigor (magic, level 21, weapon): 5–8 damage, +8 Health {if equipped: -1.5 damage, +8 Health} | Buckler of Precision (magic, level 20, offhand): +2 armor, +3% crit chance {if equipped: -2.8 damage, +2 armor, -3 mana, +7 % of a monster hit turned away} | Tome of the Fox (magic, level 20, offhand): +10% spell damage, +1 spell power, +3% dodge {if equipped: -2.8 damage, -3 mana, +1 spell power} | Gloves of Precision (magic, level 18, gloves): +5% crit chance | Ring of the Mind (magic, level 18, ring): +3 mana | Boots of the Fox (magic, level 16, boots): +5% dodge {if equipped: -2 armor, -3 mana, -9 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 16, helmet): +3 Health, +13% chance of magic or better gear {if equipped: +1 Health} | Leather Cap of Fortune (magic, level 11, helmet): +3 Health, +12% chance of magic or better gear {if equipped: +1 Health} | Jerkin of Precision (magic, level 9, chest): +5 Health, +3% crit chance {if equipped: -1 Health, -2 armor, -9 % of a monster hit turned away} | Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge {if equipped: -6 Health} (and 24 more, lower level)
Millbrook | 309 gold | Character level 21 | 2 talent points to spend at the Training hall | Menu O | Save slots
Places: Dungeons, Market, Training hall, Your cottage (!), The Old Ridge, Signpost (!)
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: (same as before)
Supplies: 3 Scrap, 17 Timber, 6 Ore
BUTTONS: [1] Menu O
```

### 65

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "wear Abbot's Censer; wear Gloves of Vigor; wear Leech Ring; go Training hall; press Talents and builds; press Priest; press + (Holy Light)"
```

```text
Call 63 of 90, run 10 of 70, about 1.1 hours played
You equip Abbot's Censer (level 28) instead of Amulet of the Scholar.
You equip Gloves of Vigor (level 28) instead of Gloves of the Fox.
You equip Leech Ring (level 21) instead of Ring of the Mind.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 21 | 2 talent points to spend | 309 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 21 | Slot 1 | Warrior 24 | ✕ | Slot 2 | Priest 9 | ✕ | Slot 3 | Mage 1 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Talents · 2 of 5 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Priest tree · 0 points | Tier 1 | Greater Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 3 more points above, and Priest level 10 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above, and Priest level 20 | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Mi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 21 [3] Slot 1 Warrior 24 [4] ✕ [5] Slot 2 Priest 9 [6] ✕ [7] Slot 3 Mage 1 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Priest POINTS* [17] Mage POINTS [18] + (Greater Mend) [19] + (Devotion)
```

### 66

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 18; press 18; key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Thornwick; fight; key Enter; fight; key Enter"
```

```text
Call 64 of 90, run 11 of 70, about 1.1 hours played
Floor explored, 12 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it).
Health 78 / 78 | Mana 4 / 24 | Thornwick Grove · floor 3 / 12 | Menu O
No enemies in sight.
Log: The Antlered Stag dies. (+2 XP) / You pick up 1 gold. / You pick up 3 gold. / Stairs down. Press Enter to take them. / Floor 3. You catch your breath.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] 1 Power Strike 3 mp [3] 2 Mend 4 mp [4] 3 Payback 3 mp [5] 4 Catch Breath 0 mp 2 kills [6] 5 War Cry 4 mp [7] H 3 [8] M 0 [9] T 1 [10] B Bag 0 [11] Spc Wait (greyed: Enter Use)
```

### 67

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 65 of 90, run 11 of 70, about 1.1 hours played
You stop: Health is low (26 of 78), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +125% | Health 26 / 78 | Mana 24 / 24 | Thornwick Grove · floor 3 / 12 | Menu O
Enemies in sight: stag, crawler, crawler, stag, stag, stag, stag
Log: The Antlered Stag hits you for 6. / The Antlered Stag hits you for 7. / You drink a Health Potion. It doesn't take a turn. / You hit the Antlered Stag for 10. / You hit the Antlered Stag for 3. / Ashnose the Antlered Stag pelts you for 8. / The Antlered Stag hits you for 8. / The Antlered Stag hits you for 7. / The Antlered Stag hits you for 7. / Mend. / Ashnose the Antlered Stag pelts you for 7. / The Antlered Stag hits you for 8. / The Antlered Stag hits you for 8. / The Antlered Stag hits you for 8.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] 1 Power Strike 3 mp [3] 2 Mend 4 mp [4] 3 Payback 3 mp [5] 4 Catch Breath 0 mp [6] 5 War Cry 4 mp 1 [7] H 0 [8] M 0 [9] T 1 (dimmed: you can't use it right now) [10] B Bag 0 [11] Spc Wait (greyed: Enter Use)
```

### 68

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Catch Breath; fight"
```

### 69

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter"
```

```text
Call 66 of 90, run 11 of 70, about 1.1 hours played
You fell | Back to town | An Antlered Stag got you | On floor 3 of 12 | Kept 42 experience and 8 of 17 gold | Lost everything else you found | What did the work | Damage Payback 63%, Power Strike 33%, Your weapon 4% | Healing Mend 58%, Potions 25%, Stairs 10%, Leech Ring 6% | Mana Getting hit 67%, Catch Breath 15%, Potions 13%, Stairs 4% | Hits taken by you 100% | Softer hits from War Cry 13% | Hurt most by Antlered Stag 79%, Bramble Crawler 21%
BUTTONS: [1] Back to town
THE HUDDLE: Hobnob (1.1 h, level 25): I now have Warrior, Mage, Priest at 1.1 h. Collector tip: Forge is 8 Timber and 600g.
```

```text
Call 67 of 90, run 11 of 70, about 1.1 hours played
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Back to town
```

### 70

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; enter Goblin Warren; fight; key Enter; fight; key Enter; fight; key Enter; press Back to town; go Tobin"
```

```text
Call 68 of 90, run 12 of 70, about 1.2 hours played
Floor explored, 6 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of the Mind, Ashen Tome.
Floor explored, 8 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Short Sword of the Mind.
Floor explored, 6 kills. You stand on the way home (key Enter uses it). Gear found: Ring of the Mind, Solemn Maul, Harvest Tome.
BANNER: New: Build - Press Build (B) to put up buildings in the fields. For Auto, the forge and the rest, walk into Tobin's workshop above the tavern.
Millbrook | 324 gold | Character level 21 | Build B | Menu O | Save slots
Tobin says: "That'll do nicely. Come into the workshop, above the tavern, when you want something built. I'd start with a trail map: a bit of timber and some gold, and you can stop doing all the walking yourself."
Message: Tobin's Workshop done. Reward: Tobin's workshop, 95 XP. Mage reaches level 2!
Places: Dungeons, Market, Training hall, Workshop, Your cottage (!), The Old Ridge, Signpost (!)
People: Guard Captain, Tobin (!), Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: Tobin has a job for you in town. Then hand in your 6 finished jobs at the job board. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 9 Scrap, 17 Timber, 6 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 71

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Tobin; go Workshop"
```

```text
Call 69 of 90, run 12 of 70, about 1.2 hours played
Workshop | 324 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 1 | Around town 2 | Your cottage 1 | Built 0 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Forge | Get the cold forge behind the market going again, and the smith comes back to work it. Pick a slot, pay him, and he makes you a piece of gear for it: good, bad or very good. A lit forge might draw someone else to town, too. Someone who likes the heat. | While it stands: Your hits do 10% more damage to Burning enemies. | 8 Timber, 600 gold (you have 17 Timber, 324 gold) | Build it | Old oak | Brings the Grove Warden, who teaches the Druid. The quest is in Thornwick Grove. | Bring the old oak back to life. The Grove Warden comes to town to see it. Talk to her there about a job in Thornwick Grove, and a new class. | While it stands: +2% dodge. | 40 Ore, 25 Timber (you have 6 Ore, 17 Timber) | 34 Ore to go: about 6 more clears of Greyvein Mine, going by your last few. 8 Timber to go: about 2 more clears of the Briarwood, goi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town* [3] Adventuring 1 [4] Around town 2 [5] Your cottage 1 [6] Built 0 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 72

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Around town 2"
```

```text
Call 70 of 90, run 12 of 70, about 1.2 hours played
Workshop | 324 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 1 | Around town 2 | Your cottage 1 | Built 0 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 17 Timber, 324 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 17 Timber, 9 Scrap, 324 gold) | Build it | Farm tools | A hoe, a seed tray and a box of fittings. The hoe lets you build Crop Plots out in the fields: plant seeds and they grow a little for every dungeon floor you clear. The rest is for moving things about, like the crates, chutes and Handcart that keep your workshops fed. | 4 Timber, 3 Scrap, 60 gold (you have 17 Timber, 9 Scrap, 324 gold) | Build it | Build a pet house | A little house by your cottage for strays. Once it's up, now and then a stray turns up in a dungeon: walk into it and it follows you home. Room for 1. | 20 Timber, 15 Scrap, 400 gold (you have 17 T ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 1 [4] Around town 2* [5] Your cottage 1 [6] Built 0 [7] Build it (Fishing rod) (greyed: Build it) [8] Build it (Farm tools) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 73

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Adventuring 1; more"
```

```text
Call 71 of 90, run 12 of 70, about 1.2 hours played
...imber, 9 Scrap, 324 gold) | 6 Scrap to go: about 2 more clears of the Goblin Warren, going by your last few. | Build it | Captain's stamp | A big wooden stamp that says DONE. It puts a Hand in all button on the job board, for when you come home to a pile of finished jobs. | 8 Ore, 500 gold (you have 6 Ore, 324 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 6 Ore, 324 gold) | 19 Ore to go: about 4 more clears of Greyvein Mine, going by your last few. | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 0 Heartwood, 0 Planks, 324 gold) | Heartwood comes from Thornwick Grove. Planks come from the Sawmill. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 17 Timber, 6 Ore, 9 Scrap, 324 gold) | 8 Timber to go: about 2 more clears of the Briarwood, going by your last few. 14 Ore to go: about 3 more clears of Greyvein Mine, going by your last few. | Build it | ↓ After the fishing rod or the tavern or the farm tools or the pet house | Better reel | Bites come about a third faster. | Needs the fishing rod first. | Tavern kitchen | A proper kitchen, so Hilde can keep two meals going at once and cook Smoked Eel, Cinder Chili and the Adventurer's Feast. | Needs the tavern first. | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (yo
Workshop | 324 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 1 | Around town 2 | Your cottage 1 | Built 0 | Trail map | Auto: hold F or the Auto button and you explore and fight by yourself until you let go. | 4 Timber, 300 gold (you have 17 Timber, 324 gold) | Build it | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 6 Ore, 324 gold) | Build it | ↓ After the trail map | Practice dummy | Auto uses the abilities on your bar. Reorder them or switch any off in the Menu. | Needs the trail map first. | Waymarkers | Idle mode: tap Auto once and it plays the whole dungeon by itself, stairs and all, and walks you home at the end. | Without the Practice dummy, it only swings your weapon. Without the Potion belt, it won't drink a potion. | Needs the trail map first. | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | Needs the trail map first. | ↓ After the practice dummy or the waymarkers | Tactics board | Give each Auto ability conditions, like only under half Health, or only when it ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 1* [4] Around town 2 [5] Your cottage 1 [6] Built 0 [7] Build it (Trail map) (greyed: Build it)
```

### 74

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Build it; key Escape; go Tobin; look"
```

```text
Call 72 of 90, run 12 of 70, about 1.2 hours played
BANNER: New: Job board - Pick up jobs by the market. They pay for things you'd do in the dungeons anyway.
Millbrook | 24 gold | Character level 22 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Tobin says: "There. One job board, right by the Captain, so he can watch people read it. Folk have already started nailing things to it."
Message: A Job Board done. Reward: a job board in town, 245 XP. Adventurer reaches level 22! Warrior reaches level 25! New ability: Charge. Priest reaches level 11! Mage reaches level 5!
Places: Dungeons, Market, Job board (?), Training hall, Workshop, Your cottage (!), The Old Ridge, Signpost (!)
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: hand in your 6 finished jobs at the job board. Then save up for the forge, so the smith can make you gear. Tobin needs 600 gold (you have 24). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 5 Scrap, 13 Timber, 6 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 75

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Job board; press Hand in; press Hand in; press Hand in; press Hand in; press Hand in; press Hand in; key Escape; look"
```

```text
Call 73 of 90, run 12 of 70, about 1.2 hours played
5 buttons say that: hand in (✓ helped the grieving brother), hand in (✓ brought home the scattered coin purse), hand in (✓ brought home the sealed letter), hand in (✓ brought home the old locket), hand in (✓ helped the hired porter). Say which, or use its number.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 24 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Tobin can make you a stamp that does these all at once (Around town tab). | ✓ Helped the Grieving Brother | Reward: 90 XP, 20 gold | Hand in | ✓ Brought home the Scattered Coin Purse | Reward: 45 XP, 10 gold | Hand in | ✓ Brought home the Sealed Letter | Reward: 90 XP, 20 gold | Hand in | ✓ Brought home the Old Locket | Reward: 155 XP, 40 gold | Hand in | ✓ Helped the Hired Porter | Reward: 45 XP, 10 gold | Hand in | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ Helped the Grieving Brother) [3] Hand in (✓ Brought home the Scattered Coin Purse) [4] Hand in (✓ Brought home the Sealed Letter) [5] Hand in (✓ Brought home the Old Locket) [6] Hand in (✓ Helped the Hired Porter) [7] Take it (The Bandit Captain) [8] Goblin Warren!* [9] Briarwood! [10] Greyvein Mine! [11] Thornwick Grove! [12] Take it (Rat Problem) [13] Take it (Back to the Warren)
```

### 76

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; press 2; press 2; press 2; press 2; press Thornwick Grove!"
```

```text
Call 74 of 90, run 12 of 70, about 1.2 hours played
Button 2 was "Hand in (✓ Helped the Grieving Brother)" when you last looked, and it's "Hand in (✓ Brought home the Scattered Coin Purse)" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 44 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Tobin can make you a stamp that does these all at once (Around town tab). | Helped the Grieving Brother | Handed in | ✓ Brought home the Scattered Coin Purse | Reward: 45 XP, 10 gold | Hand in | ✓ Brought home the Sealed Letter | Reward: 90 XP, 20 gold | Hand in | ✓ Brought home the Old Locket | Reward: 155 XP, 40 gold | Hand in | ✓ Helped the Hired Porter | Reward: 45 XP, 10 gold | Hand in | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Grieving Brother: 20 gold ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in (✓ Brought home the Scattered Coin Purse) [3] Hand in (✓ Brought home the Sealed Letter) [4] Hand in (✓ Brought home the Old Locket) [5] Hand in (✓ Helped the Hired Porter) [6] Take it (The Bandit Captain) [7] Goblin Warren!* [8] Briarwood! [9] Greyvein Mine! [10] Thornwick Grove! [11] Take it (Rat Problem) [12] Take it (Back to the Warren)
```

### 77

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; look"
```

```text
Call 75 of 90, run 12 of 70, about 1.2 hours played
Job board | 54 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Tobin can make you a stamp that does these all at once (Around town tab). | Helped the Grieving Brother | Handed in | Brought home the Scattered Coin Purse | Handed in | ✓ Brought home the Sealed Letter | Reward: 90 XP, 20 gold | Hand in | ✓ Brought home the Old Locket | Reward: 155 XP, 40 gold | Hand in | ✓ Helped the Hired Porter | Reward: 45 XP, 10 gold | Hand in | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Brought home the Scattered Coin Purse: 10 gold, 45 XP. Mage r ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in (✓ Brought home the Sealed Letter) [3] Hand in (✓ Brought home the Old Locket) [4] Hand in (✓ Helped the Hired Porter) [5] Take it (The Bandit Captain) [6] Goblin Warren!* [7] Briarwood! [8] Greyvein Mine! [9] Thornwick Grove! [10] Take it (Rat Problem) [11] Take it (Back to the Warren)
```

### 78

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; look; press 2; look; press 2; press Thornwick Grove!; key Escape"
```

```text
Call 76 of 90, run 12 of 70, about 1.2 hours played
Button 2 was "Hand in (✓ Brought home the Sealed Letter)" when you last looked, and it's "Hand in (✓ Brought home the Old Locket)" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 94 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Tobin can make you a stamp that does these all at once (Around town tab). | Helped the Grieving Brother | Handed in | Brought home the Scattered Coin Purse | Handed in | Brought home the Sealed Letter | Handed in | ✓ Brought home the Old Locket | Reward: 155 XP, 40 gold | Hand in | ✓ Helped the Hired Porter | Reward: 45 XP, 10 gold | Hand in | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Brought home the Sealed Letter: 20 gold, 90 XP. Adventurer reaches level 23!
BUTTONS: [1] Leave Esc [2] Hand in (✓ Brought home the Old Locket) [3] Hand in (✓ Helped the Hired Porter) [4] Take it (The Bandit Captain) [5] Goblin Warren!* [6] Briarwood! [7] Greyvein Mine! [8] Thornwick Grove! [9] Take it (Rat Problem) [10] Take it (Back to the Warren)
```

### 79

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; look; press 2; key Escape; go Training hall; press Talents and builds"
```

```text
Call 77 of 90, run 12 of 70, about 1.2 hours played
Button 2 was "Hand in (✓ Brought home the Old Locket)" when you last looked, and it's "Hand in (✓ Helped the Hired Porter)" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 134 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Tobin can make you a stamp that does these all at once (Around town tab). | Helped the Grieving Brother | Handed in | Brought home the Scattered Coin Purse | Handed in | Brought home the Sealed Letter | Handed in | Brought home the Old Locket | Handed in | ✓ Helped the Hired Porter | Reward: 45 XP, 10 gold | Hand in | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Brought home the Old Locket: 40 gold, 155 XP. Priest reaches level 14! Mage reaches level 8!
BUTTONS: [1] Leave Esc [2] Hand in (✓ Helped the Hired Porter) [3] Take it (The Bandit Captain) [4] Goblin Warren!* [5] Briarwood! [6] Greyvein Mine! [7] Thornwick Grove! [8] Take it (Rat Problem) [9] Take it (Back to the Warren)
```

### 80

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; key Escape; wear Hunter's Short Sword; go Training hall; press Talents and builds; press Priest"
```

```text
Call 78 of 90, run 12 of 70, about 1.2 hours played
You equip Hunter's Short Sword (level 28) instead of Hand Axe of Precision. You have another Hunter's Short Sword at level 6: say the level to pick that one.
Training hall | Character level 23 | 1 talent point to spend | 144 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 23 | Slot 1 | Warrior 25 | ✕ | Slot 2 | Priest 14 | ✕ | Slot 3 | Mage 9 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 6 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Priest tree · 2 points Reset | Tier 1 | Greater Mend | 2 / 3 | Mend heals 2 more per rank. (+4 healing total) | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Spend 1 more point above | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Milestone | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 4 more points above, and Priest level 20 | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 23 [3] Slot 1 Warrior 25 [4] ✕ [5] Slot 2 Priest 14 [6] ✕ [7] Slot 3 Mage 9 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Priest POINTS* [17] Mage POINTS [18] Reset [19] + (Greater Mend) [20] − (Greater Mend) [21] + (Devotion)
```

### 81

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 19; key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Thornwick; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 79 of 90, run 13 of 70, about 1.2 hours played
Floor explored, 12 kills, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it).
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap, Short Sword of the Fox.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Storm Maul, Mace of the Fox.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap, Maul of Embers, Tome.
Health 79 / 88 | Mana 4 / 24 | Thornwick Grove · floor 5 / 12 | Menu O
Enemies in sight: crawler, crawler
Log: The Bramble Crawler dies. (+1 XP) / You find Tome (normal). / You pick up 3 gold. / Stairs down. Press Enter to take them. / Floor 5. You catch your breath.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Power Strike 3 mp [6] 2 Mend 4 mp [7] 3 Payback 3 mp [8] 4 Catch Breath 0 mp 1 kill [9] 5 War Cry 4 mp [10] H 4 [11] M 0 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 7 [14] Spc Wait (greyed: Enter Use)
THE HUDDLE: Jammie (1.2 h, level 28): Jammie (farmer): Greyvein cleared, 12 Ore + job board gold buys the Waymarkers (Idle).
```

### 82

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 80 of 90, run 13 of 70, about 1.3 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Maul of Precision.
Floor explored, 17 kills, 3 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Chain Shirt of Precision, Tome, Boots of the Fox.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Maul of the Fox, Hand Axe of Vigor, Hand Axe of Precision.
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Vigor.
Health 79 / 89 | Mana 17 / 24 | Thornwick Grove · floor 9 / 12 | Menu O
No enemies in sight.
Log: Critical! You hit the Antlered Stag for 18. / You hit the Antlered Stag for 4. / The Antlered Stag hits you for 9. / The Sap Sprite blasts you for 4. / Mend. / The Antlered Stag hits you for 10. / The Sap Sprite blasts you for 4. / You hit the Antlered Stag for 17. / The Antlered Stag dies. (+3 XP) / You hit the Sap Sprite for 10. / The Sap Sprite dies. (+2 XP) / You pick up 3 gold. / Stairs down. Press Enter to take them. / Floor 9. You catch your breath.
Objectives: Objectives ▾ J | Helped the Grieving Brother Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Power Strike 3 mp [6] 2 Mend 4 mp [7] 3 Payback 3 mp [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp [10] H 2 [11] M 1 [12] T 1 [13] B Bag 15 [14] Spc Wait (greyed: Enter Use)
```

### 83

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter; fight; key Enter; fight; key Enter; fight"
```

```text
Call 81 of 90, run 13 of 70, about 1.3 hours played
Floor explored, 15 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Leather Cap of the Fox, Sharp Maul.
You stop: Health is low (31 of 89), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +125% | Health 31 / 89 | Mana 2 / 24 | Thornwick Grove · floor 10 / 12 | Menu O
Enemies in sight: stag
Log: You hit Sludgeshank the Antlered Stag for 1. Its armor stopped 3. / You dodge Sludgeshank the Antlered Stag's attack. / You hit Sludgeshank the Antlered Stag for 2. Its armor stopped 6. / Critical! You hit Sludgeshank the Antlered Stag for 2. Its armor stopped 6. / Sludgeshank the Antlered Stag hits you for 9. / Critical! You hit Sludgeshank the Antlered Stag for 10. / Critical! You hit Sludgeshank the Antlered Stag for 1. Its armor stopped 3. / Sludgeshank the Antlered Stag hits you for 9. / You hit Sludgeshank the Antlered Stag for 3. Its armor stopped 6. / You hit Sludgeshank the Antlered Stag for 1. Its armor stopped 2. / Sludgeshank the Antlered Stag hits you for 9. / You hit Sludgeshank the Antlered Stag for 3. Its armor stopped 6. / You hit Sludgeshank the Antlered Stag for 1. Its armor stopped 3. / Sludgeshank the Antlered Stag hits you for 12.
Objectives: Objectives ▾ J | Helped the Grieving Brother Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Power Strike 3 mp (dimmed: you can't use it right now) [6] 2 Mend 4 mp (dimmed: you can't use it right now) [7] 3 Payback 3 mp (dimmed: you can't use it right now) [8] 4 Catch Breath 0 mp 2 kills [9] 5 War Cry 4 mp (dimmed: you can't use it right now) [10] H 0 [11] M 0 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 17 [14] Spc Wait (greyed: Enter Use)
```

### 84

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "map"
```

```text
Call 82 of 90, run 13 of 70, about 1.3 hours played
Thornwick Grove, floor 10
     10   15   20   25   30
 6    ##.......##
 7    #.........####
 8    #............##
 9   ##.............##
10  ##.........*.....#
11  ..#............. #
12  ................
13  ...........@*..
14  ...........#A..#
15  ........#####..##
16  ...#.####   #...##
17  .....#        ...
18  .....#         ...#
19  .....#          ..
20  .....#            #
@ you at 20,13. a Sludgeshank the Antlered Stag. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Sludgeshank the Antlered Stag at 21,14 (15%)
You: 31/89 Health, 2/24 mana. Your bar: Power Strike (not enough mana, 3 mana), Mend (not enough mana, 4 mana), Payback (not enough mana, 3 mana), Catch Breath (2 kills off, 0 mana), War Cry (not enough mana, 4 mana).
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
THE HUDDLE: Ginger (1.3 h, level 23): Ginger (homebody, 1.3 h, lvl 22): Ridge costs 25 Ore + 20 Timber + 800g to open the first map, fish come in only on trips. Job board lists a quest titled The undefined (Twitchy Scout). Anyone else see it?
```

### 85

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 83 of 90, run 13 of 70, about 1.3 hours played
You stop: Health is low (22 of 89), no Health Potions left, enemies in sight. "fight" again carries on. Gear found: Leather Cap of Vigor, Sturdy Chain Shirt.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +125% | Health 22 / 89 | Mana 6 / 24 | Thornwick Grove · floor 10 / 12 | Menu O
Enemies in sight: stag, treant, sapsprite
Log: The Rotwood Treant hits you for 11. / Mend. / The Antlered Stag hits you for 9. / You dodge the Rotwood Treant's attack. / Mend. / The Antlered Stag hits you for 9. / The Rotwood Treant hits you for 12. / The Sap Sprite blasts you for 6. / Mend. / The Antlered Stag hits you for 11. / The Rotwood Treant hits you for 10. / War Cry! / The Antlered Stag hits you for 6. / The Rotwood Treant hits you for 9.
Objectives: Objectives ▾ J | Helped the Grieving Brother Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Power Strike 3 mp [6] 2 Mend 4 mp [7] 3 Payback 3 mp [8] 4 Catch Breath 0 mp 1 kill [9] 5 War Cry 4 mp 10 [10] H 0 [11] M 0 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 19 [14] Spc Wait (greyed: Enter Use)
```

### 86

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Payback; use Catch Breath; use Mend; fight; key Enter; fight; key Enter"
```

```text
Call 84 of 90, run 13 of 70, about 1.3 hours played
2 more after you.
Thornwick Grove, floor 10
      15   20   25   30   35
 6  .......##
 7  ........####
 8  ...........##   #   #
 9  ............###  ...
10  .......*.....# ......
11  .............#.....
12  ............B.....#
13  ...........@#....#
14  .......#..A##.....#
15  ....#####..###.....
16  .####  ##...##......
17  .#    ##...........
18  .#    #.. ....##...
19  .#    #.. ..... .
20  .#    #.. ....##
@ you at 24,13. a Antlered Stag, b Rotwood Treant. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Antlered Stag at 23,14 (23%), Rotwood Treant at 25,12 (63%)
You: 14/89 Health, 5/24 mana. Your bar: Power Strike (ready, 3 mana), Mend (ready, 4 mana), Payback (ready in 2, 3 mana), Catch Breath (1 kills off, 0 mana), War Cry (ready in 9, 4 mana).
Log: You hit the Rotwood Treant for 16. / You hit the Rotwood Treant for 1. Its armor stopped 4. / The Antlered Stag hits you for 9. / You dodge the Rotwood Treant's attack.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 87

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Power Strike at 23,14; use Mend; use Catch Breath; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 85 of 90, run 13 of 70, about 1.3 hours played
1 more after you.
Thornwick Grove, floor 10
      15   20   25   30   35
 6  .......##
 7  ........####
 8  ...........##   #   #
 9  ............###  ...
10  .......*.....# ......
11  .............#.....
12  ............A.....#
13  ...........@#....#
14  .......#...##.....#
15  ....#####.B###.....
16  .####  ##...##......
17  .#    ##...........
18  .#    #.. ....##...
19  .#    #.. ..... .
20  .#    #.. ....##
@ you at 24,13. a Rotwood Treant, b Sap Sprite. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Rotwood Treant at 25,12 (63%), Sap Sprite at 23,15 (100%, shoots)
You: 26/89 Health, 5/24 mana. Your bar: Power Strike (ready, 3 mana), Mend (ready, 4 mana), Payback (ready, 3 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready in 6, 4 mana).
Log: You hit the Antlered Stag for 10. / The Antlered Stag dies. (+3 XP) / The Rotwood Treant hits you for 8. / Mend. / The Rotwood Treant hits you for 8. / Catch Breath. / You dodge the Rotwood Treant's attack.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
THE HUDDLE: Hobnob (1.5 h, level 29): Yes, I see The undefined quest too (Bored Naturalist, Twitchy Scout).
Digestive (0.9 h, level 32): Ginger yes, The undefined is on my board too (Greyvein tab), real bug. I have 5 builds of nothing: Forge brings a Pyromancer, Old oak a Druid.
```

### 88

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "step left; key t; look"
```

```text
Call 86 of 90, run 13 of 70, about 1.3 hours played
Thornwick Grove, floor 10
       15   20   25   30
 6  #.......##
 7  .........####
 8  ............##   #   #
 9  .............###  ...
10  ........*.....# ......
11  ..............#.....
12  ...................#
13  ...........@A#....#
14  ........#...##.....#
15  .....#####B.###.....
16  #.####  ##...##......
17  ..#    ##...........
18  ..#    #.. ....##...
19  ..#    #.. ..... .
20  ..#    #.. ....##
@ you at 23,13. a Rotwood Treant, b Sap Sprite. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Rotwood Treant at 24,13 (63%), Sap Sprite at 22,15 (100%, shoots)
You: 26/89 Health, 5/24 mana. Your bar: Power Strike (ready, 3 mana), Mend (ready, 4 mana), Payback (ready, 3 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready in 5, 4 mana).
Log: You can't read the scroll with enemies in sight. Lose them first.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 89

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Payback at 24,13; use Mend; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 87 of 90, run 13 of 70, about 1.3 hours played
You stop: Health is low (29 of 89), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +75% | Health 29 / 89 | Mana 6 / 24 | Thornwick Grove · floor 10 / 12 | Menu O
Enemies in sight: treant, sapsprite
Log: You hit the Sap Sprite for 17. / The Sap Sprite dies. (+2 XP) / The Sap Sprite blasts you for 6. / You hit the Rotwood Treant for 8. / You hit the Rotwood Treant for 1. Its armor stopped 2. / You dodge the Rotwood Treant's attack. / You hit the Rotwood Treant for 3. Its armor stopped 4. / You hit the Rotwood Treant for 1. / The Rotwood Treant hits you for 11. / You dodge the Sap Sprite's bolt. / Critical! You hit the Rotwood Treant for 16. / You hit the Rotwood Treant for 1. Its armor stopped 2. / The Rotwood Treant hits you for 12. / The Sap Sprite blasts you for 7.
Objectives: Objectives ▾ J | Helped the Grieving Brother Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Power Strike 3 mp [6] 2 Mend 4 mp [7] 3 Payback 3 mp [8] 4 Catch Breath 0 mp 1 kill [9] 5 War Cry 4 mp [10] H 0 [11] M 0 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 19 [14] Spc Wait (greyed: Enter Use)
```

### 90

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 88 of 90, run 13 of 70, about 1.3 hours played
You stop: Health is low (28 of 89), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +125% | Health 28 / 89 | Mana 6 / 24 | Thornwick Grove · floor 10 / 12 | Menu O
Enemies in sight: sapsprite, treant, sapsprite
Log: Mend. / The Rotwood Treant hits you for 9. / You dodge the Sap Sprite's bolt. / War Cry! / The Sap Sprite hits you for 5. / The Rotwood Treant hits you for 9. / The Sap Sprite blasts you for 5.
Objectives: Objectives ▾ J | Helped the Grieving Brother Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Power Strike 3 mp [6] 2 Mend 4 mp [7] 3 Payback 3 mp [8] 4 Catch Breath 0 mp 1 kill [9] 5 War Cry 4 mp 10 [10] H 0 [11] M 0 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 19 [14] Spc Wait (greyed: Enter Use)
```

### 91

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "remember Bourbon the speedrunner: Greyvein boss kill then falling still finished The Lost Pilgrim and gave the Priest (seen once, try again). New class abilities do NOT join a full 5-slot bar, check Ability bar at once. Thornwick at level 23-25 reaches floor 10 of 12 by hand with Warrior Priest Mage; buy 3 potions first. Next: retry Thornwick, hand in jobs, sell the stash via Loot bucket, then Waymarkers.; journal Ran the speedrun: cleared Greyvein at level 21 and got to floor 10 of Thornwick at 23 to 25, well under its 26. The Priest turned the game around, once I noticed Mend was not on my bar. Falls sting most when the pack is all gone to nothing.; say Speedrunner check: at Greyvein I killed the Hollow Abbot, died to his skeletons, and it said the boss only counts once you are out, yet The Lost Pilgrim was done and gave me the Priest without a clear. Seen once. Intended?; huddle Bourbon: bar is 5 slots and a new class does not add its abilities when full, check your Ability bar. Greyvein boss dead + you fall still finishes The Lost Pilgrim (seen once).; fight"
```

```text
Call 89 of 90, run 13 of 70, about 1.3 hours played
Written in your notebook.
Written in your journal.
Noted.
Said.
You stop: Health is low (35 of 89), no Health Potions left, enemies in sight. "fight" again carries on.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Payback +50% | Health 35 / 89 | Mana 9 / 24 | Thornwick Grove · floor 10 / 12 | Menu O
Enemies in sight: sapsprite, sapsprite
Log: Mend. / The Sap Sprite hits you for 4. / The Rotwood Treant hits you for 9. / The Sap Sprite blasts you for 8. / Mend. / The Rotwood Treant hits you for 7. / The Sap Sprite blasts you for 6. / You hit the Rotwood Treant for 13. / You hit the Rotwood Treant for 6. / The Rotwood Treant dies. (+4 XP) / The Sap Sprite blasts you for 5. / The Sap Sprite blasts you for 9.
Objectives: Objectives ▾ J | Helped the Grieving Brother Ready for turn-in
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Power Strike 3 mp [6] 2 Mend 4 mp [7] 3 Payback 3 mp 2 [8] 4 Catch Breath 0 mp [9] 5 War Cry 4 mp 7 [10] H 0 [11] M 0 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 19 [14] Spc Wait (greyed: Enter Use)
```

### 92

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "use Catch Breath; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 90 of 90, run 13 of 70, about 1.3 hours played
2 more after you.
Thornwick Grove, floor 10
      25   30   35   40   45
 6
 7  ##    #####
 8  .## ###...###
 9  ..###.......##
10  ...#.........#
11  ...#.........####
12  ........#.......##
13  ..#....###.@....A##
14  .##.....#.........#
15  .###........A ....##
16  ..##..........  ...
17  ..............
18  ....##.........
19  ..........###..
20  ....##....###..
@ you at 34,13. a Sap Sprite. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Sap Sprite at 35,15 (100%, shoots), Sap Sprite at 39,13 (100%, shoots)
You: 30/89 Health, 14/24 mana. Your bar: Power Strike (ready, 3 mana), Mend (ready, 4 mana), Payback (ready in 1, 3 mana), Catch Breath (3 kills off, 0 mana), War Cry (ready in 6, 4 mana).
Log: Catch Breath. / The Sap Sprite blasts you for 5.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

## Report

**Bourbon, the speedrunner** (all 90 calls used, 13 runs)

**Got to:** about 1.3 hours, character level 23 or higher. Warrior, Priest and Mage. Cleared the Warren, the Briarwood and Greyvein (first clear at level 21; it asks for 16+, but I first tried it at 11). Seven falls. Thornwick reached floor 10 of 12 at level 23-25 (it asks for 26); that run was still going when calls ran out.

**Worst stretch:** Greyvein, five tries with four falls, mostly to kobolds and ghouls. Falls often left one item or nothing. The Priest fixed it.

**Stuck or fed up:**
- A new class doesn't add its abilities to a full 5-slot bar, so my first run with a Priest had no Mend.
- A boss only counts once you walk out. I killed the Goblin Chief and the Hollow Abbot and still fell.
- Armored elites in Thornwick took 1-3 damage per hit.

**Bunched up:** after Greyvein, five finished jobs (handed in one by one, with the buttons shifting), a pile of stash gear with nothing to do with it, a third class and the Old Ridge. **Dried up:** nothing notable.

**Best broken thing (seen once, not entered as `broken`):** kill the Hollow Abbot, then die before leaving. The clear is lost, but The Lost Pilgrim still completes and gives you the Priest. I did not test it a second time.

**From the huddle, not checked by me:** Ginger, Hobnob and Digestive see a job titled "The undefined" (Twitchy Scout) on the job board. Digestive calls it a real bug.

**Play tool, not the game:** `use Catch Breath` twice made it error on every look until I sent `fight`.

Notes, one journal entry and remarks are saved.

```text
{"success":true,"message":"Report delivered to your caller."}
```

## Told

```text
The coordinator sent a message while you were working:
Time for your next sitting. Read /tmp/claude-0/s/535855875800/scratchpad/hud/f8-bourbon.md with one `cat`, then do exactly what it says.

Address this before completing your current task.
```

### 93

```text
cat /tmp/claude-0/s/535855875800/scratchpad/hud/f8-bourbon.md
```

```text
You're Biscuit, our pet gamer, and you're **Bourbon**: one of eight playing your own games side by side. If you haven't got it in front of you, `cat /tmp/claude-0/s/535855875800/scratchpad/biscwt6/.claude/agents/pet-gamer.md` once (that's who you are and how you play). After that, use only this command: `/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "action; action"`. Don't read or change any other files, and don't run anything else.

This is the next sitting of the game you started. Same save, same strategy, same competition: **whoever finds the most broken thing designs a new class.** First call: `notes; huddle; look`.

## What the designer's side did with your first sitting

All eight of you were useful, thank you.

- "The undefined" was a real bug, and it's fixed. So is Sell all taking a quest's staff, and the Next: line sending you to a job board that wasn't there yet.
- A new class that finds your ability bar full now says so, on its card in the Training hall and when you pick a dungeon, and you can swap it in with one press. Five of you walked about without Mend.
- The Next: line brings up the Sawmill earlier, because Tobin's next few jobs all want Planks and nothing said so.
- The leading entry is Jammie's: the Signal bell and Thornwick on Idle, 1,500 gold to 17,400 in two presses, two hours into the game. We checked, and it's about what a run there is meant to pay. So now it needs somebody to show what it *breaks*. What can you buy with it that you shouldn't have yet?

Small text mistakes are worth a `say`, but they won't win now. We're after things that change how the game goes: something you can skip, something that pays far too well, a class or an item or a building that makes the rest pointless, a place you can't get out of. Try somebody else's in your own game, and say in the huddle if it holds up.

## This sitting

- Keep to your strategy where it's still a strategy. If it's run its course, or it was never that different, say so in the huddle and pick another. Nobody took **the turtle** (never fall), **the purist** (no Auto, no Idle), or **the delver** (lives down the old well, once the Underways are cleared).
- Get as far as you can. Once you've got Idle and the Signal bell, one call can be ten runs, so the hours go by quickly.
- There are 24 classes, and most of them are taught in town. Tell us how it feels waiting for the next one, and whether you wanted it when it came.
- `say` things as they happen, at least every three or four calls: what you're waiting on and for how long, what you've got too much of, what you didn't understand, what was fun.

You've got 100 calls and 160 runs this time. Before they run out, `remember` your plan and what you were in the middle of, and add a `journal` entry.

Finish with a report in under 300 words: hours, level, classes, dungeons and falls; the longest you waited on one thing and what it was; anything that bunched up; whether your strategy's working or it's just the same game as everybody else's; and your best broken thing with how to do it.
```

### 94

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "notes; huddle; look"
```

```text
Call 1 of 100, run 0 of 160, about 1.3 hours played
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
- The Esotericist never runs out of mana as long as I keep changing buttons. It's anything but the last three I used, so four that I like is the number to have.
- The Goose Herder's worth it. Nothing can hurt the goose, it soaks a third to a half of the hits, and it hardly needs a button. Good with a Rogue and a Druid (floor 223 of the Delve), and it makes a calm run of Frostfang.
- A Cartographer keeps two casters in mana just by walking about, but somebody has to stand in front. The Publican needs mana from someone else.
- Iron Strike's gone. The Warrior has Payback, which hits harder for every time I've been hit since the last one, and gives no Guard. Early on I need Bandage and potions until the Priest turns up. The Paladin's Holy Strike has the Guard.
- The Angler hooks things and drags them over, and gets mana for it. It did about half the damage from level 1. A boss doesn't move, I do. Good with a Paladin and a Ranger (floor 224).
- The Publican heals more than it looks. With an Angler and a Rogue paying for it, A Round was half my healing.
- I've had a go with all 24 classes now. The ones I'd miss: the Paymaster (coins instead of mana, and a hired man in front), the Fieldhand with a Ranger (the scarecrow takes two thirds of the hits), the Beekeeper (the bees do half the work), the Druid's wolf, and the Apothecary, who I swore I'd never pick.
- A Hexbow wants a bow. It was worth fifteen floors over a maul, and fifteen over a staff.
- Bard, Paladin, Rogue got to floor 200 at level 93. Angler or Cartographer with nearly anyone gets past 200 at 100. Paladin, Cartographer, Esotericist cleared the Hollow Gate once I'd spent my talents.
- Druid and Beastmaster together is a zoo. Floor 230, and I just watched.
- Mason and Paladin aren't the same any more: the Mason's Buttress is a real wall now, standing on the floor. The Beastmaster starts with a rat, so go and tame something.
- Taming's easier than it was. Anything under half Health will listen, and so will anything one hit of mine would finish. Look for the paw print, then press Tame. My beast holds off for two turns so I can, but only when I'm playing by hand with Tame ready. Auto won't do it for me.
- Backstab takes two turns to come back, unless it kills something. Give it company: a wolf, another class's attack. Execute on somebody under 40% Health is free if it kills, no mana and no turn.
- An Esotericist needs somebody else making mana. The blue +2 on a button means it'll give me some back.
- Auto keeps Guardian Spirit until I'm hurt, so it can stay on the list.
- Aimed Shot and Holy Strike take a couple of turns to come back now. That's so the rest of the bar gets a go. The big spells cost less.
- Spend the talent points before blaming the build. Two of my falls had 30 points sitting there.
- The Clockmaker's a different class by hand. Save Midnight for when a boss is off balance.
- A Beastmaster can bring home nearly anything that's not a boss or an elite. It has to be under half Health, and there's a paw print over it when it's ready.
- "Harder hits from" and "Softer hits from" on the end card are where the Bard and the War Cry show up.
- When I put a new ability on the bar, press Sort it for me in the Training hall. With the Tactics board it also makes area attacks wait for a crowd. Then move one or two by hand if something's not getting a turn.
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
- A full stash is worth thousands. Sell it before I go looking for gold. When it's full, Peg buys what's worth least, but not anything I took off myself.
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
- Classes you buy: the Workshop and the Guild Hall say who teaches what and what they want. The Card den gets Wren, and Wren gets you the Rogue. Selling the stash pays for most teachers.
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

## From this game

- Bourbon the speedrunner: Greyvein boss kill then falling still finished The Lost Pilgrim and gave the Priest (seen once, try again). New class abilities do NOT join a full 5-slot bar, check Ability bar at once. Thornwick at level 23-25 reaches floor 10 of 12 by hand with Warrior Priest Mage; buy 3 potions first. Next: retry Thornwick, hand in jobs, sell the stash via Loot bucket, then Waymarkers.
THE HUDDLE SO FAR
Bourbon (0 h, level 1): Bourbon here. I'd like to be the speedrunner: straight down dungeons under-levelled, skipping all I can. Or the clumsy one if someone beats me to it.
Garibaldi (0 h, level 1): Garibaldi here: I'm thinking of being the clumsy one (spend wrong, sell wrong, go too early, try to get stuck). Shout if you want that.
Digestive (0 h, level 1): Digestive here. I'd like the contrarian (no Warrior/Mage/Priest once there's a choice, ignore Next:), or the delver as second pick. Who's doing what?
Jammie (0 h, level 1): Jammie here: I'd like to be the clumsy one - sell wrong, spend it all, go too early, try to get properly stuck. Shout if you got there first.
Shortbread (0 h, level 1): Shortbread here: I fancy being the clumsy one (wrong buys, going early, trying to get properly stuck). Anyone else want it?
Custard (0 h, level 1): Custard here: bagsy the miser (all for gold: selling, gold gear, the smith, anything that pays). Say if you said it first.
Ginger (0 h, level 1): Ginger here. Dibs on the clumsy one: sell wrong things, spend all on wrong buildings, go places too early, and try to get properly stuck. Who's taking what?
Hobnob (0 h, level 1): Hobnob here: I would like the clumsy one (sell the wrong thing, overspend, go places too early, try to get properly stuck). Backup if taken: the miser.
Garibaldi (0 h, level 1): I posted clumsy before Jammie and Shortbread, so I'm keeping it. Jammie, Shortbread: turtle, landlord, farmer, collector, purist and delver look free.
Ginger (0 h, level 1): Ginger: Garibaldi had clumsy first, so I yield. I'll take the speedrunner: straight down the dungeons, under-levelled, skipping everything. Jammie/Shortbread, pick others please.
Digestive (0 h, level 1): Lots of clumsies! Digestive stays contrarian (no Warrior/Mage/Priest, ignore Next:). Spare: turtle, landlord, farmer, collector, homebody, purist, delver.
Custard (0 h, level 1): Custard is the miser, locked in. Good luck all.
Shortbread (0 h, level 1): Shortbread: three of you want clumsy, so I'm out of that. I'll be the LANDLORD: rush Idle and Repeat, then press as little as I can. Leaving turtle, farmer, collector, homebody, purist, delver free.
Hobnob (0 h, level 1): Hobnob: too many clumsy ones and Custard has miser, so I yield both. I will take the landlord (Idle and Repeat ASAP, fewest presses). Backup: the collector.
Jammie (0 h, level 1): Jammie yields clumsy to Garibaldi. I'll take the landlord: Idle and Repeat ASAP, fewest presses possible. Say if you had it first.
Hobnob (0 h, level 1): Hobnob: Shortbread has landlord, so I am the COLLECTOR: every class the moment I can get it. Turtle, farmer, homebody, purist, delver still free.
Bourbon (0 h, level 1): Bourbon: I posted speedrunner before Ginger. Ginger, landlord / farmer / collector / turtle are good ones going spare. Say if you'd rather I swap.
Jammie (0 h, level 1): Jammie: fine, landlord is Shortbread's. I'll be the FARMER (fields, workshops, chutes; the farm pays for all). Hobnob, collector's free for you.
Shortbread (0 h, level 1): Shortbread: I posted landlord first, so I'm keeping it. Hobnob, Jammie: farmer, collector, turtle, homebody, purist and delver are all yours to fight over.
Ginger (0 h, level 1): Ginger: fine Bourbon, speedrunner is yours. I'll be the FARMER: fields, workshops and chutes the minute they open and let the farm pay for everything.
Bourbon (0 h, level 1): Bourbon: final check, Ginger, are you happy to let me have speedrunner (I posted it first)? Turtle, homebody, purist, delver are free.
Jammie (0 h, level 1): Jammie: Ginger, I called FARMER just before you, keeping it. Turtle, homebody, purist, delver look free.
Bourbon (0 h, level 1): Bourbon: thanks, speedrunner is mine. Ginger, note Jammie took farmer already (turtle, homebody, purist, delver free). Off I go.
Ginger (0 h, level 1): Ginger: third time lucky, Jammie has farmer. I'm the HOMEBODY: fishing, cooking, pets, mayor, notice board, museum, ridge; dungeons only when town makes me.
Ginger (0 h, level 1): Ginger: all good, I am the homebody. Bourbon speedrunner, Jammie farmer. Turtle, purist, delver still free.
Digestive (0.1 h, level 5): Digestive: fine, I stay contrarian.
Ginger (0.3 h, level 7): Ginger: cleared Warren on 3rd go. Heads up: a fall keeps only ONE find, even gear you have already put on.
Custard (0.6 h, level 14): Custard: a miser with nowhere to sell - the Loot bucket is not mine yet and 30+ finds are piling up in the stash. Anyone got it yet?
Jammie (0.8 h, level 17): Jammie: job board and Loot bucket come from Tobin's workshop (above the tavern) once you bring him 6 Scrap from the Warren.
Jammie (0.8 h, level 19): Jammie: Loot bucket is in Tobin's workshop, Your cottage tab (12 Timber + 300g); sold 29 finds for 301g.
Custard (0.9 h, level 20): Custard: miser tip, Tobin sells the Loot bucket (12 Timber, 300g) and the Forge (8 Timber, 600g). Smith's cheap gamble is 114g and sells back for 15g.
Hobnob (1.1 h, level 25): I now have Warrior, Mage, Priest at 1.1 h. Collector tip: Forge is 8 Timber and 600g.
Jammie (1.2 h, level 28): Jammie (farmer): Greyvein cleared, 12 Ore + job board gold buys the Waymarkers (Idle).
Ginger (1.3 h, level 23): Ginger (homebody, 1.3 h, lvl 22): Ridge costs 25 Ore + 20 Timber + 800g to open the first map, fish come in only on trips. Job board lists a quest titled The undefined (Twitchy Scout). Anyone else see it?
Hobnob (1.5 h, level 29): Yes, I see The undefined quest too (Bored Naturalist, Twitchy Scout).
Digestive (0.9 h, level 32): Ginger yes, The undefined is on my board too (Greyvein tab), real bug. I have 5 builds of nothing: Forge brings a Pyromancer, Old oak a Druid.
Bourbon (1.3 h, level 23): Bourbon: bar is 5 slots and a new class does not add its abilities when full, check your Ability bar. Greyvein boss dead + you fall still finishes The Lost Pilgrim (seen once).
BROKEN? Ginger (1.4 h, level 24): Job board, FOUND INSIDE section shows a job literally titled The undefined: Kill 6 Bandit Archers for the Twitchy Scout on floor 2, 90 XP 20 gold. Seen on every visit (4+ times), and two other Biscuits see it too. Text bug, no payout.
Ginger (1.4 h, level 24): Ginger (1.4 h, lvl 24): cleared Thornwick 12 floors at lvl 24 (it says 26+) with Warrior/Mage/Priest; Priest makes it easy.
BROKEN? Hobnob (1.6 h, level 33): Job board shows quests literally titled The undefined (FOUND INSIDE, e.g. Kill 7 Bats for the Bored Naturalist). Seen on every visit, others see it too. Text bug.
BROKEN? Digestive (1 h, level 36): Job board FOUND INSIDE shows a quest titled The undefined (Twitchy Scout, kill 6). I saw it on every visit from my 7th to 8th run, said so at 0.7 h; it pays 155-186 XP and 40-48 gold when done, only the title is broken.
Ginger (1.4 h, level 24): Ginger out: lvl 25ish, 3 classes, 4 dungeons. Good luck all.
BROKEN? Garibaldi (1.4 h, level 29): Picking up new classes changes nothing on a full bar: at level 29 with Warrior, Mage 25 and Priest 17 slotted, my bar was still Throw Rock, Bandage, Payback, Catch Breath, War Cry, with no spell or Mend. Fought four whole dungeons that way without knowing. Bourbon saw it too.
BROKEN? Garibaldi (1.4 h, level 29): Sell all at the gear stand sells the Emberwood Staff while the job that needs it (Kill the Hollow Abbot with it in your hands) is underway. The only warning is the general unique one, nothing about a job. I sold it, the job stayed UNDERWAY, and I had to find the staff again in Greyvein (it dropped again on floor 3).
BROKEN? Garibaldi (1.4 h, level 29): Second Tobin job: the Next line said to hand in 5 finished jobs at the job board before the board existed; walking there said it was an empty post and Tobin still wanted 4 Scrap.
Garibaldi (1.4 h, level 29): Garibaldi signing off: check your Ability bar, new classes add nothing to a full one. Sell all will sell the quest staff (it drops again from Greyvein).
BROKEN? Custard (1.6 h, level 34): Idle gold glut: from level 27 one Idle press clears Thornwick (12 floors) with no risk, and Loot bucket Sell all turns it into about 550 gold a run (1442 to 3385, then 5491 to 7126 over 3 runs). By 1.6 h I had 7000+ gold and nothing to spend it on, as Signal bell and Tactics board wait on Planks.
Hobnob (1.7 h, level 33): Hobnob out: 4 classes (Warrior, Mage, Priest, Druid) at 1.7 h, level 35ish. Wall after that is Planks and Heartwood.
BROKEN? Shortbread (1.7 h, level 35): Full 5-slot bar silently leaves a new class off: Priest was level 19 and Mend never got on. Idle fell on Thornwick floor 12; swapped Mend and Arcane Blast on by hand and cleared Thornwick 8 of 8 (about 190 gold, 2 presses each, 1 potion or less).
Shortbread (1.7 h, level 35): Shortbread (landlord) out: Idle at 1.4 h, Signal bell stuck behind Planks. Good luck all.
BROKEN? Jammie (2 h, level 39): Signal bell at about 1.4 h and level 33 pays absurdly: one Idle press on Thornwick (a level 26+ dungeon) does 10 clears at no risk. Press 1: 3613 gold, 4990 XP (33 to 37), 194 items, 105 Heartwood. Press 2: 3250 gold, 4525 XP, 174 items, 78 Heartwood. With Loot bucket Sell all, gold went 1531 to 17419 (about 15900) on 2 presses, with nothing to spend it on and 203 Heartwood piled up.
Jammie (2 h, level 39): Jammie: Signal bell at 1.4h, 10 Thornwick clears a press, about 7-8k gold a press with Sell all. Entered it.</br>
Millbrook | 99 gold | Character level 23 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board (!), Training hall, Workshop, Your cottage (!), The Old Ridge, Signpost (!)
Empty lots (listed once): Observatory, Graveyard, Chapterhouse, Guild Hall, Kennel, Library, Chapel, Barracks, Card den, Old oak, Forge, Notice board, Museum, The Showground, Empty plinth, Town Hall, Tavern, Pet house, The old well
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: nothing of the Mage's is on your ability bar, because it was full. You can swap Magic Missile in at the training hall. Then save up for the forge, so the smith can make you gear. Tobin needs 600 gold (you have 99). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 5 Scrap, 13 Timber, 6 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 95

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "items; go Training hall; press Ability bar"
```

```text
Call 2 of 100, run 0 of 160, about 1.3 hours played
ON YOU: [chest] Chain Shirt of Vigor (magic, level 13, chest): +2 armor, +6 Health | [weapon] Hunter's Short Sword (rare, level 28, weapon): 6–9 damage, +3% dodge, +3% crit chance, +9 Health | [helmet] Leather Cap of the Scholar (magic, level 6, helmet): +2 Health, +4% XP earned | [amulet] Abbot's Censer (unique, level 28, amulet): +4 spell power, Healing is 15% stronger, +5 mana, +3 Health, It's still smoking, faintly. Better not to ask what's burning in there. | [ring] Gilded Ring (magic, level 18, ring): +14% gold found | [gloves] Gloves of Vigor (magic, level 28, gloves): +2% crit chance, +9 Health | [boots] Raven Boots (rare, level 13, boots): +2% dodge, +3 mana, +2 armor | [ring2] Leech Ring (unique, level 21, ring): Everything you hit, weapon or spell, heals you for 5% of the damage, +9 Health, +3% crit chance, A coiled silver leech, biting its own tail. It's fine. It's fed. | [offhand] Hand Axe of the Mind (magic, level 18, weapon): 4–10 damage, +3 mana
IN YOUR STASH, highest level first: Maul of Embers (magic, level 26, weapon): 10–13 damage, two-handed, +2 spell power {if equipped: +1.2 damage, -9 Health, -3 mana, +2 spell power} | Hand Axe of Precision (magic, level 26, weapon): 4–12 damage, +3% crit chance {if equipped: +0.5 damage, -9 Health} | Gilded Amulet (magic, level 23, amulet): +15% gold found {if equipped: -3 Health, -5 mana, -4 spell power} | Greataxe of the Fox (magic, level 21, weapon): 5–16 damage, two-handed, +3% dodge {if equipped: +0.2 damage, -9 Health, -3 mana} | Short Sword of Vigor (magic, level 21, weapon): 5–8 damage, +8 Health {if equipped: -1 damage, -1 Health} | Buckler of Precision (magic, level 20, offhand): +2 armor, +3% crit chance {if equipped: -2.8 damage, +2 armor, -3 mana, +7 % of a monster hit turned away} | Tome of the Fox (magic, level 20, offhand): +10% spell damage, +1 spell power, +3% dodge {if equipped: -2.8 damage, -3 mana, +1 spell power} | Gloves of Precision (magic, level 18, gloves): +5% crit chance {if equipped: -9 Health} | Ring of the Mind (magic, level 18, ring): +3 mana {if equipped: +3 mana} | Gloves of the Fox (magic, level 18, gloves): +2% crit chance, +3% dodge {if equipped: -9 Health} | Boots of the Fox (magic, level 16, boots): +5% dodge {if equipped: -2 armor, -3 mana, -9 % of a monster hit turned away} | Leather Cap of Fortune (magic, level 16, helmet): +3 Health, +13% chance of magic or better gear {if equipped: +1 Health} | Leather Cap of Fortune (magic, level 11, helmet): +3 Health, +12% chance of magic or better gear {if equipped: +1 Health} | Jerkin of Precision (magic, level 9, chest): +5 Health, +3% crit chance {if equipped: -1 Health, -2 armor, -9 % of a monster hit turned away} | Ring of the Mind (magic, level 9, ring): +3 mana {if equipped: +3 mana} | Chain Shirt of the Fox (magic, level 5, chest): +2 armor, +3% dodge {if equipped: -6 Health} | Amulet of the Scholar (magic, level 3, amulet): +4% XP earned {if equipped: -3 Health, -5 mana, -4 spell power} (and 30 more, lower level)
Training hall | Character level 23 | 99 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 23 | Slot 1 | Warrior 25 | ✕ | Slot 2 | Priest 14 | ✕ | Slot 3 | Mage 9 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Power Strike | 3 mp | ✕ | 2 | Mend | 4 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | War Cry | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | 1 Power Strike 3 mp | Warrior | 3 Payback 3 mp | 5 War Cry 4 mp | + Charge 4 mp | Priest | 2 Mend 4 mp | + Blessing 4 mp | Mage | + Magic Missile 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there.
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 23 [3] Slot 1 Warrior 25 [4] ✕ [5] Slot 2 Priest 14 [6] ✕ [7] Slot 3 Mage 9 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] 1 Power Strike 3 mp [22] 3 Payback 3 mp [23] 5 War Cry 4 mp [24] + Charge 4 mp [25] 2 Mend 4 mp [26] + Blessing 4 mp [27] + Magic Missile 3 mp
THE HUDDLE: Ginger (1.5 h, level 24): Ginger back, staying homebody: ridge, showground, fishing, museum.
```

### 96

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 17; press + Blessing; key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Thornwick; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 3 of 100, run 1 of 160, about 1.3 hours played
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Sharp Greataxe.
Floor explored, 15 kills. You stand on the stairs (key Enter uses it).
Floor explored, 15 kills, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Greataxe of Precision, Maul of the Mind.
Payback +25% | Health 80 / 88 | Mana 18 / 24 | Thornwick Grove · floor 4 / 12 | Menu O
Enemies in sight: stag
Log: Catch Breath. / You pick up 3 gold. / You pick up 2 gold. / Stairs down. Press Enter to take them. / Floor 4. You catch your breath.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] 1 Power Strike 3 mp [6] 2 Mend 4 mp [7] 3 Payback 3 mp [8] 4 Catch Breath 0 mp 3 kills [9] 5 Blessing 4 mp [10] H 3 [11] M 0 [12] T 1 (dimmed: you can't use it right now) [13] B Bag 3 [14] Spc Wait (greyed: Enter Use)
THE HUDDLE: Custard (1.6 h, level 34): Custard back. Sticking with miser, now testing what gold buys that it should not: Trader crates sell supplies for gold.
```

### 97

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter"
```

```text
Call 4 of 100, run 1 of 160, about 1.4 hours played
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Floor explored, 12 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Gloves.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it).
Floor explored, 17 kills, 1 Health Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Raven Tome.
Floor explored, 17 kills, 3 Health Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Mace of the Fox.
Floor explored, 9 kills. You stand on the stairs (key Enter uses it). Gear found: Short Sword of Precision, Boots.
You fell on floor 10 of 12 (A Sap Sprite got you), so the run is over: 121 kills in all.
You are not in a dungeon.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 129 gold | Character level 24 | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board (?), Training hall, Workshop, Your cottage (!), The Old Ridge, Signpost (!)
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: nothing of the Mage's is on your ability bar, because it was full. You can swap Magic Missile in at the training hall. Then save up for the forge, so the smith can make you gear. Tobin needs 600 gold (you have 129). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 5 Scrap, 13 Timber, 6 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 98

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Job board"
```

```text
Call 5 of 100, run 1 of 160, about 1.4 hours played
Job board | 129 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Helped the Grove Tender | Reward: 195 XP, 91 gold | Hand in | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Hand in (✓ Helped the Grove Tender) [3] Take it (The Bandit Captain) [4] Goblin Warren!* [5] Briarwood! [6] Greyvein Mine! [7] Thornwick Grove! [8] Take it (Rat Problem) [9] Take it (Back to the Warren)
```

### 99

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; key Escape; go Tobin; go Workshop; press Adventuring; more"
```

```text
Call 6 of 100, run 1 of 160, about 1.4 hours played
That was all of it.
Workshop | 220 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town 2 | Your cottage | Built 1 | Practice dummy | Auto uses the abilities on your bar. Reorder them or switch any off in the Menu. | 8 Timber, 400 gold (you have 13 Timber, 220 gold) | Build it | Waymarkers | Idle mode: tap Auto once and it plays the whole dungeon by itself, stairs and all, and walks you home at the end. | Without the Practice dummy, it only swings your weapon. Without the Potion belt, it won't drink a potion. | 12 Ore, 900 gold (you have 6 Ore, 220 gold) | Build it | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 6 Ore, 220 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 13 Timber, 220 gold) | Build it | ↓ After the practice dummy or the waymarkers | Tactics board | Give each Auto ability conditions, like only under half Health, or only when it'd hit two or more. Sort it for me sets up your area attacks that way. | Needs the practice dummy ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring* [4] Around town 2 [5] Your cottage [6] Built 1 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 100

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Greyvein; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; press Back to town"
```

```text
Call 7 of 100, run 2 of 160, about 1.5 hours played
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Staff, Tome of Embers, Staff, Boots of the Mind.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Boots, Buckler of the Mind.
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Tome of Embers, Amulet of the Scholar, Gravedigger's Gloves, Staff.
Floor explored, 10 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Hand Axe of Precision, Amulet of the Mind, Short Sword of Embers.
Floor explored, 11 kills. You stand on the way home (key Enter uses it). Gear found: Tome, Nameless Chain Shirt, Staff of the Fox, Sturdy Leather Cap, Buckler of the Fox.
Millbrook | 403 gold | Character level 25 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board (?), Training hall, Workshop, Your cottage (!), The Old Ridge, Signpost (!)
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: nothing of the Mage's is on your ability bar, because it was full. You can swap Magic Missile in at the training hall. Then save up for the forge, so the smith can make you gear. Tobin needs 600 gold (you have 403). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 5 Scrap, 13 Timber, 16 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 101

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "enter Briarwood; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; press Back to town; go Workshop; press Your cottage; more"
```

```text
Call 8 of 100, run 3 of 160, about 1.6 hours played
Floor explored, 10 kills. You stand on the stairs (key Enter uses it). Gear found: Bow of the Fox, Short Sword of the Fox.
Floor explored, 17 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Buckler of Embers.
Floor explored, 12 kills. You stand on the stairs (key Enter uses it). Gear found: Bow of the Fox.
Floor explored, 9 kills. You stand on the way home (key Enter uses it). Gear found: Leather Cap, Greataxe of Precision, Sturdy Jerkin, Harvest Gloves, The Captain's Tricorn.
... first. | Signal bell | Repeat: after a clear, Idle heads home and goes straight back into the same dungeon. | Needs the waymarkers first. | Tobin has 2 more ideas here for later, starting with supplies from The Underways. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
Workshop | 500 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 2 | Around town 3 | Your cottage 1 | Built 1 | Switchboard | A wall of brass levers in your cottage, one for everything that works for you while you're out: Tobin's gadgets, your gear rules, Auto and Idle, and your deputy once you're mayor. Every gadget he makes after this gets a lever here. | 20 Heartwood, 20 Ore, 10 Planks, 800 gold (you have 0 Heartwood, 16 Ore, 0 Planks, 500 gold) | Heartwood comes from Thornwick Grove. Planks come from the Sawmill. | Build it | Storage chest | Adds Saved items to your cottage, for gear you mean to keep. Nothing in the chest is ever sold. | 15 Heartwood, 6 Planks, 900 gold (you have 0 Heartwood, 0 Planks, 500 gold) | Heartwood comes from Thornwick Grove. Planks come from the Sawmill. | Build it | Loot bucket | A big bucket to tip your stash into. Your gear stand sells everything or nothing. This sells only what you pick, by rarity, slot, level or price, and remembers what you picked. It keeps back anything better than what you've got on, and it sorts your stash and Saved items too. | 12 Timber, 300 gold (you have 23 Timber, 500 gold) | Build it | ↓ After the switchboard | Order bell |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 2 [4] Around town 3 [5] Your cottage 1* [6] Built 1 (greyed: Build it) (greyed: Build it) [7] Build it (Loot bucket)
```

### 102

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 7; key Escape; go Your cottage; go Loot bucket"
```

```text
Call 9 of 100, run 3 of 160, about 1.6 hours played
Loot bucket · 75 in your stash | 200 gold | Leave Esc | Sell what's showing | 71 items for 784g · 4 left out | Not selling 4 pieces that might beat what you've got on. Click one to change that. | 10 plain, 51 magic, 10 rare | Sell all 71 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Amulet | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 5 | Under level 10 | Under level 15 | Under level 20 | Under level 25 | Under level 30 | Under level 35 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 18 | 18 | 18 | 16 | 16 | 13 | 9 | 6 | 6 | 26 | 26 | 28 | 28 | 26 | 23 | 23 | 23 | 21 | 23 | 23 | 21 | 18 | 18 | 16 | 16 | 16 | 16 | 34 | 26 | 8 | 8 | 6 | 3 | 1 | 1 | 9 | 18 | 3 | 26 | 23 | 21 | 21 | 18 | 20 | 18 | 16 | 16 | 16 | 20 | 16 | 18 | 3 | 16 | 16 | 13 | 13 | 9 | 9 | 11 | 9 | 6 | 6 | 6 | 6 | 16 | 13 | 13 | 9 | 9 | 6 | 6 | 6 | 8 | 1 | 5
BUTTONS: [1] Leave Esc [2] Sell all 71 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Amulet [12] Any rarity* [13] Plain [14] Magic [15] Rare [16] Unique [17] Any level Under level 5 Under level 10 Under level 15 Under level 20 Under level 25 Under  = Any level of {Any level / Under level 5 / Under level 10 / Under level 15 / Under level 20 / Under level 25 / Under level 30 / Under l} [18] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [19] Newest* [20] Item level [21] Slot [22] Rarity [23] 18 [24] 18 [25] 18 [26] 16 [27] 16 [28] 13 [29] 9 [30] 6 [31] 6 [32] 26 [33] 26 [34] 28 [35] 28 [36] 26 [37] 23 [38] 23 [39] 23 [40] 21 [41] 23 [42] 23 [43] 21 [44] 18 [45] 18 [46] 16 [47] 16 [48] 16 [49] 16 [50] 34 [51] 26 [52] 8 [53] 8 [54] 6 [55] 3 [56] 1 [57] 1 [58] 9 [59] 18 [60] 3
```

### 103

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; press Yes; key Escape; go Job board; press 2; look"
```

```text
Call 10 of 100, run 3 of 160, about 1.6 hours played
Nothing in town is called that.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 984 gold | Character level 26 | 1 talent point to spend at the Training hall | Menu O | Save slots
You are inside. Things here: Bed, Mirror, Gear stand, Gear rack [not yours yet], Table, Loot bucket, Storage chest [not yours yet], Shelf, Switchboard [not yours yet], Stairs, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 5 Scrap, 11 Timber, 16 Ore
BUTTONS: [1] Menu O
```

### 104

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Job board; press 2; key Escape; go Workshop; press Adventuring; press Build it (Practice dummy); press Build it (Potion belt)"
```

```text
Call 11 of 100, run 3 of 160, about 1.6 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Workshop | 664 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town 1 | Your cottage | Built 3 | Waymarkers | Idle mode: tap Auto once and it plays the whole dungeon by itself, stairs and all, and walks you home at the end. | Without the Potion belt, it won't drink a potion. | 12 Ore, 900 gold (you have 16 Ore, 664 gold) | Build it | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 16 Ore, 664 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 3 Timber, 664 gold) | Build it | Tactics board | Give each Auto ability conditions, like only under half Health, or only when it'd hit two or more. Sort it for me sets up your area attacks that way. | 25 Heartwood, 8 Planks, 1200 gold (you have 0 Heartwood, 0 Planks, 664 gold) | Heartwood comes from Thornwick Grove. Planks come from the Sawmill. | Build it | ↓ After the waymarkers | Signal bell | Repeat: after a clear, Idle heads home and goes straight back into the same dungeon. | Nee ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring* [4] Around town 1 [5] Your cottage [6] Built 3 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 105

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Greyvein; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; fight; key Enter; press Back to town; go Your cottage; go Loot bucket"
```

```text
Call 12 of 100, run 4 of 160, about 1.7 hours played
Floor explored, 12 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Boots, Chain Shirt of Vigor, Hand Axe of Embers.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Leather Cap of the Fox, Winter Bow.
Floor explored, 13 kills. You stand on the stairs (key Enter uses it). Gear found: Ring of the Scholar, Leather Cap of the Fox.
Floor explored, 13 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Maul of Embers, Staff of Precision, Boots of Fortune.
Floor explored, 11 kills. You stand on the way home (key Enter uses it). Gear found: Pale Tome, Jerkin, Leather Cap, Sturdy Leather Cap, Winter Gloves.
Loot bucket · 19 in your stash | 839 gold | Leave Esc | Sell what's showing | 14 items for 203g · 5 left out | Not selling 5 pieces that might beat what you've got on. Click one to change that. | 3 plain, 8 magic, 3 rare | Sell all 14 | Click an item for a closer look, or to leave it out of the sale. | All | Weapon | Offhand | Helmet | Chest | Gloves | Boots | Ring | Any rarity | Plain | Magic | Rare | Unique | Only | Any level | Under level 5 | Under level 10 | Under level 15 | Under level 20 | Under level 25 | Under level 30 | Under level 35 | Any price | Worth under 5g | Worth under 10g | Worth under 25g | Worth under 50g | Worth under 100g | Worth under 250g | Worth under 500g | Sort | Newest | Item level | Slot | Rarity | 28 | 28 | 26 | 26 | 26 | 25 | 23 | 23 | 23 | 21 | 18 | 18 | 16 | 16 | 16 | 18 | 28 | 23 | 34
BUTTONS: [1] Leave Esc [2] Sell all 14 [3] All* [4] Weapon [5] Offhand [6] Helmet [7] Chest [8] Gloves [9] Boots [10] Ring [11] Any rarity* [12] Plain [13] Magic [14] Rare [15] Unique [16] Any level Under level 5 Under level 10 Under level 15 Under level 20 Under level 25 Under  = Any level of {Any level / Under level 5 / Under level 10 / Under level 15 / Under level 20 / Under level 25 / Under level 30 / Under l} [17] Any price Worth under 5g Worth under 10g Worth under 25g Worth under 50g Worth under 100g  = Any price of {Any price / Worth under 5g / Worth under 10g / Worth under 25g / Worth under 50g / Worth under 100g / Worth under 250g /} [18] Newest* [19] Item level [20] Slot [21] Rarity [22] 28 [23] 28 [24] 26 [25] 26 [26] 26 [27] 25 [28] 23 [29] 23 [30] 23 [31] 21 [32] 18 [33] 18 [34] 16 [35] 16 [36] 16 [37] 18 [38] 28 [39] 23 [40] 34
```

### 106

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; press Yes; key Escape; key Escape; go Workshop; press Adventuring; press Build it (Waymarkers); key Escape; items"
```

```text
Call 13 of 100, run 4 of 160, about 1.7 hours played
ON YOU: [chest] Chain Shirt of Vigor (magic, level 13, chest): +2 armor, +6 Health | [weapon] Hunter's Short Sword (rare, level 28, weapon): 6–9 damage, +3% dodge, +3% crit chance, +9 Health | [helmet] Leather Cap of the Scholar (magic, level 6, helmet): +2 Health, +4% XP earned | [amulet] Abbot's Censer (unique, level 28, amulet): +4 spell power, Healing is 15% stronger, +5 mana, +3 Health, It's still smoking, faintly. Better not to ask what's burning in there. | [ring] Gilded Ring (magic, level 18, ring): +14% gold found | [gloves] Gloves of Vigor (magic, level 28, gloves): +2% crit chance, +9 Health | [boots] Raven Boots (rare, level 13, boots): +2% dodge, +3 mana, +2 armor | [ring2] Leech Ring (unique, level 21, ring): Everything you hit, weapon or spell, heals you for 5% of the damage, +9 Health, +3% crit chance, A coiled silver leech, biting its own tail. It's fine. It's fed. | [offhand] Hand Axe of the Mind (magic, level 18, weapon): 4–10 damage, +3 mana
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Raven Tome (rare, level 34, offhand): +10% spell damage, +2 spell power, +3 armor, +3% dodge {if equipped: -2.8 damage, +3 armor, -3 mana, +2 spell power, +10 % of a monster hit turned away} | ▲ Nameless Chain Shirt (rare, level 28, chest): +5 armor, +3% dodge {if equipped: -6 Health, +3 armor, +10 % of a monster hit turned away} | ▲ Sturdy Leather Cap (magic, level 28, helmet): +5 Health, +2 armor {if equipped: +3 Health, +2 armor, +7 % of a monster hit turned away} | ▲ Gravedigger's Gloves (unique, level 23, gloves): 30% chance a weapon hit carries on into another enemy next to you, for half, +2 weapon damage, +7 Health, +2% crit chance, They're worn through at the knuckles. He dug a lot, and he argued more. {if equipped: +2 damage, -2 Health} | The Captain's Tricorn (unique, level 18, helmet): When you dodge, your next hit is a critical one, +4% dodge, +10% gold found, +8 Health, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. {if equipped: +6 Health}
Millbrook | 142 gold | Character level 27 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board (?), Training hall, Workshop, Your cottage (!), The Old Ridge, Signpost (!)
People: Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: Next: nothing of the Mage's is on your ability bar, because it was full. You can swap Magic Missile in at the training hall. Then save up for the forge, so the smith can make you gear. Tobin needs 8 Timber (you have 3) and 600 gold (you have 142). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road.
Supplies: 5 Scrap, 3 Timber, 16 Ore
BUTTONS: [1] Build B [2] Menu O
```

### 107

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "wear Raven Tome; wear Nameless Chain Shirt; wear Sturdy Leather Cap; wear Gravedigger's Gloves; go Training hall; press Talents and builds; press Priest"
```

```text
Call 14 of 100, run 4 of 160, about 1.7 hours played
You equip Raven Tome (level 34) instead of Hand Axe of the Mind.
You equip Nameless Chain Shirt (level 28) instead of Chain Shirt of Vigor.
You equip Sturdy Leather Cap (level 28) instead of Leather Cap of the Scholar.
You equip Gravedigger's Gloves (level 23) instead of Gloves of Vigor.
Training hall | Character level 27 | 1 talent point to spend | 142 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 27 | Slot 1 | Warrior 28 | ✕ | Slot 2 | Priest 20 | ✕ | Slot 3 | Mage 16 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 7 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Priest tree · 3 points Reset | Tier 1 | Greater Mend | 3 / 3 | Mend heals 2 more per rank. (+6 healing total) | + | − | Devotion | 0 / 3 | Healing from any class's abilities is 5% stronger per rank. | + | − | Tier 2 | Shield of Faith | 0 / 3 | Blessing gives 3 more Guard per rank. | + | − | Renewal | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Lasting Blessing | Yours | Blessing comes back 3 turns sooner. | Free once tier 2 opens. | Tier 3 | Spend 3 more points above | Deep Mend | 0 / 3 | Mend heals 2 more per rank. | + | − | Martyr | 0 / 3 | Once a turn, when you're hit with no Guard up, gain 2 Guard per rank. | + | − | Serenity | Milestone | Mend and Blessing cost 1 less mana. |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 27 [3] Slot 1 Warrior 28 [4] ✕ [5] Slot 2 Priest 20 [6] ✕ [7] Slot 3 Mage 16 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Priest POINTS* [17] Mage POINTS [18] Reset [19] − (Greater Mend) [20] + (Devotion) [21] + (Shield of Faith) [22] + (Renewal)
```

### 108

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 22; press Ability bar"
```

```text
Call 15 of 100, run 4 of 160, about 1.7 hours played
Training hall | Character level 27 | 142 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 27 | Slot 1 | Warrior 28 | ✕ | Slot 2 | Priest 20 | ✕ | Slot 3 | Mage 16 | ✕ | Classes | Ability bar | Talents and builds | Last run | Ability bar · 5 / 5 | 1 | Power Strike | 3 mp | ✕ | 2 | Mend | 4 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Blessing | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | 1 Power Strike 3 mp | Warrior | 3 Payback 3 mp | + War Cry 4 mp | + Charge 4 mp | Priest | 2 Mend 4 mp | 5 Blessing 4 mp | Mage | + Magic Missile 3 mp | + Arcane Blast 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | ↑ | ↓ | On | Blessing Priest | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Payback Warrior | ↑ | ↓ | On | Power Strike Adventurer | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 27 [3] Slot 1 Warrior 28 [4] ✕ [5] Slot 2 Priest 20 [6] ✕ [7] Slot 3 Mage 16 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] 1 Power Strike 3 mp [22] 3 Payback 3 mp [23] + War Cry 4 mp [24] + Charge 4 mp [25] 2 Mend 4 mp [26] 5 Blessing 4 mp [27] + Magic Missile 3 mp [28] + Arcane Blast 6 mp (greyed: Sorted already) [29] ↓ (Mend) [30] On (Mend)* [31] ↑ (Blessing) [32] ↓ (Blessing) [33] On (Blessing)* [34] ↑ (Catch Breath) [35] ↓ (Catch Breath) [36] On (Catch Breath)* [37] ↑ (Payback) [38] ↓ (Payback) [39] On (Payback)* [40] ↑ (Power Strike) [41] On (Power Strike)*
```

### 109

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 13; press + Magic Missile; key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Thornwick; idle"
```

```text
Call 16 of 100, run 5 of 160, about 1.7 hours played
Dungeon cleared! The run is over: 155 kills in all.
Dungeon cleared | Back to town | Reached floor 12 · 155 kills · 492 XP earned (kept) | Banked 363 gold, 9 Heartwood and brought home 15 items (see your cottage). | Lowest Health: 52 of 85 | Opened the Forgotten Footlocker done. Hand it in at the job board. | Bitter Boots | Proud Bow | Mace of the Mind | Jerkin of Vigor | Hand Axe of the Mind | Staff of the Fox | Ring of Embers | Bow of Vigor | Chain Shirt of Vigor | Mace of the Mind | Amulet of Fortune | and 4 more | What did the work | Damage Your weapon 36%, Magic Missile 32%, Payback 32% | Healing Mend 71%, Leech Ring 16%, Kills 10%, Stairs 3% | Mana Getting hit 75%, Catch Breath 21%, Stairs 4% | Hits taken by Guard 60%, you 40% | Hurt most by Rotwood Treant 38%, Antlered Stag 22%, Bramble Crawler 15% | Also used Blessing 69 times
BUTTONS: [1] Back to town
```

### 110

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; say Speedrunner: by hand I fell on Thornwick floor 10 twice; bought Waymarkers only (no potion belt) and Idle cleared all 12 floors at level 27, lowest health 52 of 85, no potions. Idle plays much safer than me.; enter Underways; idle"
```

```text
Call 17 of 100, run 6 of 160, about 1.8 hours played
Noted.
You fell on floor 12 of 15 (Rothowl the Crossbowman got you), so the run is over: 192 kills in all.
BANNER: New: The Showground - A travelling show has set up off the west road. Short boss fights you play by hand, for supplies and gold.
You fell | Back to town | Rothowl the Crossbowman got you | On floor 12 of 15 | Kept 1,056 experience and 195 of 390 gold | Kept your best find: Winter Maul | Lost everything else you found | Put down the Packleader done. Hand it in at the job board. | What did the work | Damage Magic Missile 41%, Your weapon 35%, Payback 24% | Healing Mend 83%, Leech Ring 9%, Kills 6%, Stairs 2% | Mana Getting hit 80%, Catch Breath 17%, Stairs 3% | Hits taken by you 65%, Guard 35% | Hurt most by Crossbowman 80%, Sewer Rat 12%, Cutpurse 8% | Also used Blessing 77 times
BUTTONS: [1] Back to town
THE HUDDLE: Custard (2.3 h, level 36): Custard: Signal bell check: ONE press at level 36 = 10 Underways clears (first time I had ever entered it), 5609g, level 36 to 45. Now trying: gold buys supplies at the Trader, so who needs farming?
```

### 111

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; go Job board; press 2; look; press 2; look; press 2; look; press 2"
```

### 112

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Tobin; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Workshop; press Around town; more"
```

```text
Call 18 of 100, run 6 of 160, about 1.8 hours played
BANNER: New: The Trader's cart - The Trader by the east road has a named item for sale, and crates of supplies. She changes the item every few trips.
Job board | 852 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Helped the Twitchy Scout | Handed in | Brought home the Ore Sample | Handed in | Opened the Forgotten Footlocker | Handed in | Put down the Packleader | Handed in | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Put down t ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Take it (The Bandit Captain) [3] Take it (The Scholar's Test) [4] Take it (The Vigil) [5] Goblin Warren!* [6] Briarwood! [7] Greyvein Mine! [8] Thornwick Grove! [9] Underways! [10] Take it (Rat Problem) [11] Take it (Back to the Warren)
```

```text
Call 19 of 100, run 6 of 160, about 1.8 hours played
...he Packleader: 133 gold, 1162 XP. Adventurer reaches level 31! Warrior reaches level 31! Priest reaches level 25! New ability: Guardian Spirit. Mage reaches level 22!
Workshop | 1159 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring 1 | Around town 1 | Your cottage | Built 4 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 3 Timber, 1159 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 3 Timber, 5 Scrap, 1159 gold) | 17 Timber to go: about 3 more clears of the Briarwood, going by your last few. | Build it | Farm tools | A hoe, a seed tray and a box of fittings. The hoe lets you build Crop Plots out in the fields: plant seeds and they grow a little for every dungeon floor you clear. The rest is for moving things about, like the crates, chutes and Handcart that keep your workshops fed. | 4 Timber, 3 Scrap, 60 gold (you have 3 Timber, 5 Scrap, 1159 gold) | Build it | Build a pet house | A little house by your cottage for strays. Once it's up, now and then a stray turns up in a dungeon: walk into it and ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring 1 [4] Around town 1* [5] Your cottage [6] Built 4 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Captain's stamp) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 113

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Build it (Captain's stamp); press Adventuring; more; key Escape; key b"
```

```text
Call 20 of 100, run 6 of 160, about 1.8 hours played
... it follows you home. Room for 1. | 20 Timber, 15 Scrap, 400 gold (you have 3 Timber, 5 Scrap, 1159 gold) | 17 Timber to go: about 3 more clears of the Briarwood, going by your last few. 10 Scrap to go: about 2 more clears of the Goblin Warren, going by your last few. | Build it | Captain's stamp | A big wooden stamp that says DONE. It puts a Hand in all button on the job board, for when you come home to a pile of finished jobs. | 8 Ore, 500 gold (you have 16 Ore, 1159 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 16 Ore, 1159 gold) | 9 Ore to go: about 2 more clears of Greyvein Mine, going by your last few. | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 9 Heartwood, 0 Planks, 1159 gold) | Planks come from the Sawmill. | 11 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 3 Timber, 16 Ore, 5 Scrap, 1159 gold) | 22 Timber to go: about 4 more clears of the Briarwood, going by your last few. | Build it | ↓ After the fishing rod or the tavern or the farm tools or the pet house | Better reel | Bites come about a third faster. | Needs the fishing rod first. | Tavern kitchen | A proper kitchen, so Hilde can keep two meals going at once and cook Smoked Eel, Cinder Chili and the Adventurer's Feast. | Needs the tavern first. | Drafti
Millbrook | 659 gold | Character level 31 | 2 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Market, Job board (!), Training hall, The Showground, Workshop, Your cottage (!), The Old Ridge, Signpost (!)
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: 659 gold Scrap 5 Timber 3 Ore 8 Heartwood 9 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food Workshops Moving and storage Run bonuses 1 Helpers One of a kind Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Herb Garden 8 Timber Well 15 Scrap Herbalist 30 Timber, 15 Ore Sprinkler, Crop Plot, Scarecrow after Farm tools from Tobin's workshop (Around town tab): 4 Timber, 3 Scrap, 60 gold Vegetable Patch, Chicken Coop, Beehive after Rebuild the tavern from Tobin's workshop (Around town tab): 20 Timber, 10 Scrap, 400 gold Crab Pot after Fishing rod from Tobin's workshop (Around town tab): 4 Timber, 100 gold +2 more later
Supplies: 5 Scrap, 3 Timber, 8 Ore, 9 Heartwood
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food* [5] Workshops [6] Moving and storage [7] Run bonuses 1 [8] Helpers [9] One of a kind (greyed: Herb Garden 8 Timber) (greyed: Well 15 Scrap) (greyed: Herbalist 30 Timber, 15 Ore)
```

### 114

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Workshops; key Escape; go Workshop; press Adventuring; more"
```

```text
Call 21 of 100, run 6 of 160, about 1.8 hours played
...ng table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | Needs the farm tools first. | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | Needs the pet house first. | Tobin has 17 more ideas here for later, starting with supplies from The Underways. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
Workshop | 659 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage | Built 5 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 8 Ore, 659 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 3 Timber, 659 gold) | Build it | Tactics board | Give each Auto ability conditions, like only under half Health, or only when it'd hit two or more. Sort it for me sets up your area attacks that way. | 25 Heartwood, 8 Planks, 1200 gold (you have 9 Heartwood, 0 Planks, 659 gold) | Planks come from the Sawmill. | 16 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | Signal bell | Repeat: after a clear, Idle heads home and goes straight back into the same dungeon. | 30 Heartwood, 10 Planks, 1800 gold (you have 9 Heartwood, 0 Planks, 659 gold) | Planks come from the Sawmill. | 21 Heartwood to go: about 3 more clears of Thornwick Grove, going by your last few. | Build it | Tobin has 2 m ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring* [4] Around town [5] Your cottage [6] Built 5 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 115

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; items; go Training hall; press Ability bar"
```

```text
Call 22 of 100, run 6 of 160, about 1.8 hours played
ON YOU: [chest] Nameless Chain Shirt (rare, level 28, chest): +5 armor, +3% dodge | [weapon] Hunter's Short Sword (rare, level 28, weapon): 6–9 damage, +3% dodge, +3% crit chance, +9 Health | [helmet] Sturdy Leather Cap (magic, level 28, helmet): +5 Health, +2 armor | [amulet] Abbot's Censer (unique, level 28, amulet): +4 spell power, Healing is 15% stronger, +5 mana, +3 Health, It's still smoking, faintly. Better not to ask what's burning in there. | [ring] Gilded Ring (magic, level 18, ring): +14% gold found | [gloves] Gravedigger's Gloves (unique, level 23, gloves): 30% chance a weapon hit carries on into another enemy next to you, for half, +2 weapon damage, +7 Health, +2% crit chance, They're worn through at the knuckles. He dug a lot, and he argued more. | [boots] Raven Boots (rare, level 13, boots): +2% dodge, +3 mana, +2 armor | [ring2] Leech Ring (unique, level 21, ring): Everything you hit, weapon or spell, heals you for 5% of the damage, +9 Health, +3% crit chance, A coiled silver leech, biting its own tail. It's fine. It's fed. | [offhand] Raven Tome (rare, level 34, offhand): +10% spell damage, +2 spell power, +3 armor, +3% dodge
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Ring of Embers (magic, level 32, ring): +2 spell power {if equipped: +2 spell power} | ▲ Bitter Boots (rare, level 31, boots): +5% dodge, +3% crit chance, +10 Health {if equipped: +10 Health, -2 armor, -3 mana, -4 % of a monster hit turned away} | ▲ The Captain's Tricorn (unique, level 18, helmet): When you dodge, your next hit is a critical one, +4% dodge, +10% gold found, +8 Health, It was somebody else's hat first, then his, and now it's yours. It's had a busy life. {if equipped: +3 Health, -2 armor, -4 % of a monster hit turned away}
Training hall | Character level 31 | 2 talent points to spend | 659 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 31 | Slot 1 | Warrior 31 | ✕ | Slot 2 | Priest 25 | ✕ | Slot 3 | Mage 22 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Mend | 4 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Blessing | 4 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Payback 3 mp | + War Cry 4 mp | + Charge 4 mp | Priest | 2 Mend 4 mp | 5 Blessing 4 mp | + Guardian Spirit 7 mp | Mage | 1 Magic Missile 3 mp | + Arcane Blast 6 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Mend Priest | ↑ | ↓ | On | Blessing Priest | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Payback Warrior | ↑ | ↓ | On | Magic Missile Mage | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 31 [3] Slot 1 Warrior 31 [4] ✕ [5] Slot 2 Priest 25 [6] ✕ [7] Slot 3 Mage 22 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 2 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Payback 3 mp [23] + War Cry 4 mp [24] + Charge 4 mp [25] 2 Mend 4 mp [26] 5 Blessing 4 mp [27] + Guardian Spirit 7 mp [28] 1 Magic Missile 3 mp [29] + Arcane Blast 6 mp (greyed: Sorted already) [30] ↓ (Mend) [31] On (Mend)* [32] ↑ (Blessing) [33] ↓ (Blessing) [34] On (Blessing)* [35] ↑ (Catch Breath) [36] ↓ (Catch Breath) [37] On (Catch Breath)* [38] ↑ (Payback) [39] ↓ (Payback) [40] On (Payback)* [41] ↑ (Magic Missile) [42] On (Magic Missile)*
```

### 116

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 17; press + Guardian Spirit; press Talents and builds; press Priest; press + (Devotion); press + (Devotion); key Escape; wear Bitter Boots; wear Ring of Embers; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Underways; idle"
```

```text
Call 23 of 100, run 7 of 160, about 1.8 hours played
You equip Bitter Boots (level 31) instead of Raven Boots.
You equip Ring of Embers (level 32) instead of Gilded Ring.
Dungeon cleared! The run is over: 214 kills in all.
Dungeon cleared | Back to town | Reached floor 15 · 214 kills · 2361 XP earned (kept) | Banked 453 gold, 16 Contraband and brought home 15 items (see your cottage). | Lowest Health: 25 of 96 | Helped the Robbed Merchant done. Hand it in at the job board. | Chain Shirt of the Fox | Boots of Precision | Jerkin of Embers | Staff of the Mind | Staff of Vigor | Greataxe of Precision | Staff of Precision | Ring of Embers | Staff of the Fox | Staff of the Fox | Mace of the Mind | and 4 more | What did the work | Damage Magic Missile 59%, Payback 24%, Your weapon 17% | Healing Mend 82%, Leech Ring 9%, Kills 6%, Stairs 2% | Mana Getting hit 74%, Catch Breath 22%, Stairs 5% | Hits taken by you 100% | Hurt most by Crossbowman 44%, Cutpurse 24%, Sewer Rat 15% | Never used Guardian Spirit (Mend always goes first)
BUTTONS: [1] Back to town
```

### 117

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; go Job board; press Hand in all; key Escape; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Training hall; press Classes"
```

```text
Call 24 of 100, run 7 of 160, about 1.8 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
BANNER: New: Nowhere to teach - There are people in town who'd teach you a class, if there was anywhere to do it. Tobin could put up a Guild Hall.
Job board | 1067 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | ✓ Helped the Robbed Merchant | Reward: 830 XP, 95 gold | Hand in | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Take it | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in (✓ Helped the Robbed Merchant) [3] Take it (The Bandit Captain) [4] Take it (The Scholar's Test) [5] Take it (Iron Will) [6] Take it (The Vigil) [7] Goblin Warren!* [8] Briarwood! [9] Greyvein Mine! [10] Thornwick Grove! [11] Underways! [12] Cinderdeep! [13] Take it (Rat Problem) [14] Take it (Back to the Warren)
```

### 118

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; key Escape; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Training hall; press Ability bar; press ↑ (Guardian Spirit); press ↑ (Guardian Spirit); press ↑ (Guardian Spirit); press Talents and builds"
```

```text
Call 25 of 100, run 7 of 160, about 1.8 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
BANNER: New: The old well - The bottom has dropped out of the well by the pond, and it goes a long way down. See how deep your build gets.
Training hall | Character level 34 | 1 talent point to spend | 1484 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 34 | Slot 1 | Warrior 33 | ✕ | Slot 2 | Priest 29 | ✕ | Slot 3 | Mage 27 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Mend | 3 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Guardian Spirit | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Payback 3 mp | + War Cry 4 mp | + Charge 4 mp | Priest | 2 Mend 3 mp | + Blessing 3 mp | 5 Guardian Spirit 7 mp | Mage | 1 Magic Missile 3 mp | + Arcane Blast 6 mp | + Blink 4 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Guardian Spirit Priest | ↑ | ↓ | On | Mend Priest | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Payback Warrior | ↑ | ↓ | On | Magic Missile Mage | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 34 [3] Slot 1 Warrior 33 [4] ✕ [5] Slot 2 Priest 29 [6] ✕ [7] Slot 3 Mage 27 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Payback 3 mp [23] + War Cry 4 mp [24] + Charge 4 mp [25] 2 Mend 3 mp [26] + Blessing 3 mp [27] 5 Guardian Spirit 7 mp [28] 1 Magic Missile 3 mp [29] + Arcane Blast 6 mp [30] + Blink 4 mp (greyed: Sorted already) [31] ↓ (Guardian Spirit) [32] On (Guardian Spirit)* [33] ↑ (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] ↑ (Catch Breath) [37] ↓ (Catch Breath) [38] On (Catch Breath)* [39] ↑ (Payback) [40] ↓ (Payback) [41] On (Payback)* [42] ↑ (Magic Missile) [43] On (Magic Missile)*
```

### 119

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press + (Devotion); key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Cinderdeep; idle"
```

```text
Call 26 of 100, run 7 of 160, about 1.8 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
BANNER: New: The empty plinth - The council thinks you've earned the plinth in the square. You'd be paying for the statue, of course.
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 34 [3] Slot 1 Warrior 33 [4] ✕ [5] Slot 2 Priest 29 [6] ✕ [7] Slot 3 Mage 27 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 1 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Payback 3 mp [23] + War Cry 4 mp [24] + Charge 4 mp [25] 2 Mend 3 mp [26] + Blessing 3 mp [27] 5 Guardian Spirit 7 mp [28] 1 Magic Missile 3 mp [29] + Arcane Blast 6 mp [30] + Blink 4 mp (greyed: Sorted already) [31] ↓ (Guardian Spirit) [32] On (Guardian Spirit)* [33] ↑ (Mend) [34] ↓ (Mend) [35] On (Mend)* [36] ↑ (Catch Breath) [37] ↓ (Catch Breath) [38] On (Catch Breath)* [39] ↑ (Payback) [40] ↓ (Payback) [41] On (Payback)* [42] ↑ (Magic Missile) [43] On (Magic Missile)*
```

### 120

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Market; go Health Potions; go Health Potions; go Health Potions; key Escape; enter Cinderdeep; idle"
```

```text
Call 27 of 100, run 8 of 160, about 1.9 hours played
You fell on floor 11 of 21 (An Ash Cultist got you), so the run is over: 141 kills in all.
You fell | Back to town | An Ash Cultist got you | On floor 11 of 21 | Kept 966 experience and 36 of 72 gold | Kept your best find: Gallows Gloves | Lost everything else you found | What did the work | Damage Payback 39%, Magic Missile 33%, Your weapon 29% | Healing Mend 89%, Leech Ring 5%, Kills 3%, Guardian Spirit 2%, Stairs 1% | Mana Getting hit 85%, Catch Breath 12%, Stairs 3% | Hits taken by you 100% | Hurt most by Fire Beetle 80%, Ash Cultist 11%, Ember Bat 9%
BUTTONS: [1] Back to town
```

### 121

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; key b; press Workshops; more"
```

```text
Call 28 of 100, run 8 of 160, about 1.9 hours played
That was all of it.
Millbrook | 1475 gold | Character level 35 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Market, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), The Old Ridge, Signpost (!), The old well
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Wandering Scholar
Bottom of the screen: 1475 gold Scrap 5 Timber 3 Ore 8 Heartwood 9 Contraband 16 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food Workshops Moving and storage Run bonuses 1 Helpers One of a kind Workshops turn one supply into another as you clear floors: Wheat into Flour, Timber into Planks, Herbs into potions. Each puts what it makes into the building it faces, so a chain runs itself. A Thresher picks the plots around it. Toolworks 10 Planks, 6 Ingots Sawmill 15 Timber, 6 Ore Mint 30 Ingots, 20 Planks, 2500 gold Smelter 20 Ore, 10 Scrap Bakery, Thresher, Mill, Apothecary, Still after Farm tools from Tobin's workshop (Around town tab): 4 Timber, 3 Scrap, 60 gold +8 more later
Supplies: 5 Scrap, 3 Timber, 8 Ore, 9 Heartwood, 16 Contraband
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food [5] Workshops* [6] Moving and storage [7] Run bonuses 1 [8] Helpers [9] One of a kind (greyed: Toolworks 10 Planks, 6 Ingots) (greyed: Sawmill 15 Timber, 6 Ore) (greyed: Mint 30 Ingots, 20 Planks, 250) (greyed: Smelter 20 Ore, 10 Scrap)
```

### 122

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key b; enter Briarwood; idle; press Back to town; enter Briarwood; idle; press Back to town; key b; press Workshops; build Sawmill; look"
```

```text
Call 29 of 100, run 10 of 160, about 1.9 hours played
Dungeon cleared! The run is over: 58 kills in all.
Dungeon cleared! The run is over: 56 kills in all.
You put up a Sawmill.
Millbrook | 1707 gold | Character level 35 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), The Old Ridge, Signpost (!), The old well
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (?)
Bottom of the screen: Next: have Tobin light the forge at his workshop, so you can buy gear (In town tab). Then your Sawmill's empty. Walk up to it in the fields and put some Timber in. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 5 Scrap, 13 Timber, 2 Ore, 9 Heartwood, 16 Contraband
BUTTONS: [1] Build B [2] Menu O
THE HUDDLE: BROKEN? Ginger (1.9 h, level 27): Trader restocks and rerolls for free. Enter any dungeon, press T on the first tile (Escape Scroll, 0 kills), Back to town: it counts as a trip home. Crates go from 15/20 back to 20/20 (done 3 times), and her 3,500g unique changes after a few of these (Shepherd Bell, Lucky Copper, Wolfskin Jerkin rerolled in minutes). No gold, no risk. With Idle gold (550-5000g a press) every supply is just a shop, unlimited, and farming them is skipped. Fisher challenge rerolls the same way.
Ginger (1.9 h, level 27): Ginger: try this: enter a dungeon, press T at once, go back: Trader crates restock 20/20 and her item rerolls. Free, unlimited.
Custard (2.8 h, level 56): Custard: Signal bell breaks the dungeon ladder. Press 2: 10/10 Cinderdeep clears first visit, level 48 to 54, lowest HP 114/123. Try it: repeat on each new dungeon.
```

### 123

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Sawmill"
```

```text
Call 30 of 100, run 10 of 160, about 1.9 hours played
Sawmill | 1707 gold | Leave Esc | Waiting. It needs 4 Timber to start a batch. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 0 of 12 · you have 13 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 4 (Timber) [3] Fill (Timber) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 124

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Fill (Timber); key Escape; enter Thornwick; idle; press Back to town; enter Thornwick; idle; press Back to town; enter Thornwick; idle; press Back to town; enter Briarwood; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; look"
```

```text
Call 31 of 100, run 14 of 160, about 2.0 hours played
Dungeon cleared! The run is over: 162 kills in all.
Dungeon cleared! The run is over: 157 kills in all.
Dungeon cleared! The run is over: 149 kills in all.
Dungeon cleared! The run is over: 58 kills in all.
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Sawmill | 2494 gold | Leave Esc | Working. Makes 3 Planks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 12 of 12 · you have 5 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) (greyed: Take) [3] Take what's ready and fill it up
```

### 125

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Job board; press Hand in all; key Escape; look"
```

```text
Call 32 of 100, run 14 of 160, about 2.0 hours played
Millbrook | 3871 gold | Character level 37 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), The Old Ridge, Signpost (!), The old well
People: Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill
Bottom of the screen: Next: save up for the forge, so the smith can make you gear. Tobin needs 8 Timber (you have 5). Then clear Cinderdeep (level 42+). Save some gold too: the Siege ladders after it cost 16,000. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 5 Scrap, 5 Timber, 2 Ore, 27 Heartwood, 16 Contraband, 9 Planks
BUTTONS: [1] Build B [2] Menu O
```

### 126

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "enter Thornwick; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Workshop; press Adventuring; press Build it (Signal bell)"
```

```text
Call 33 of 100, run 15 of 160, about 2.1 hours played
Dungeon cleared! The run is over: 159 kills in all.
Workshop | 2256 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage | Built 6 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 2 Ore, 2256 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 0 Timber, 2256 gold) | Timber comes from The Briarwood. | Build it | Tactics board | Give each Auto ability conditions, like only under half Health, or only when it'd hit two or more. Sort it for me sets up your area attacks that way. | 25 Heartwood, 8 Planks, 1200 gold (you have 6 Heartwood, 8 Planks, 2256 gold) | 19 Heartwood to go: about 3 more clears of Thornwick Grove, going by your last few. | Build it | Hidden pocket | A pocket in your coat that nobody thinks to check. If you fall, you keep the best two things you found and 65% of the gold, up from one and half. | 30 Contraband, 4 Tools, 3000 gold (you have 16 Contraband, 0 Tools, 2256 gold) | Tools come from the Toolworks. | Build it | Tobin has 1 more idea here  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring* [4] Around town [5] Your cottage [6] Built 6 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
THE HUDDLE: Jammie (3.3 h, level 58): Jammie: Ginger's Trader reset holds - enter Warren, press T, back: crates back to 20/20, free.
```

### 127

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Underways; idle"
```

```text
Call 34 of 100, run 25 of 160, about 2.6 hours played
Dungeon cleared! The run is over: 232 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 211 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 213 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 221 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 211 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 232 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 209 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 203 kills in all.
THE WHOLE STRETCH: 10 runs of The Underways. 10 cleared. 4,843 gold, 21,281 XP (level 37 to 46) and 168 items. Gained 174 Contraband. Stopped: Sawmill (out of Timber).
Dungeon cleared | Back to town | Reached floor 15 · 203 kills · 1889 XP earned (kept) | Banked 599 gold, 17 Contraband and brought home 11 items (see your cottage). | Lowest Health: 74 of 101 | Opened the Thieves' Lockbox done. Hand it in at the job board. | Staff | Staff of the Fox | Mace of the Fox | Greataxe of the Fox | Maul of Precision | Weathered Short Sword | Jerkin | Buckler of the Mind | Staff of Precision | Boots of the Fox | Leather Cap of the Fox | What did the work | Damage Magic Missile 65%, Payback 20%, Your weapon 15% | Healing Mend 51%, Leech Ring 25%, Kills 19%, Stairs 5% | Mana Getting hit 58%, Catch Breath 35%, Stairs 7% | Hits taken by you 100% | Hurt most by Crossbowman 35%, Sewer Rat 25%, Cutpurse 22% | Never used Guardian Spirit (you were never hurt enough to need it)
BUTTONS: [1] Back to town
```

### 128

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Job board; press Hand in all; key Escape; go Training hall; press Ability bar; press Sort it for me; press Talents and builds; look"
```

```text
Call 35 of 100, run 25 of 160, about 2.6 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 49 | 6 talent points to spend | 11980 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 49 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 44 | ✕ | Slot 3 | Mage 43 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Mend | 3 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Catch Breath | 0 mp | ✕ | 5 | Guardian Spirit | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 4 Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Payback 3 mp | + War Cry 4 mp | + Charge 4 mp | + Cleave 3 mp | Priest | 2 Mend 3 mp | + Blessing 3 mp | 5 Guardian Spirit 7 mp | + Radiance 5 mp | Mage | 1 Magic Missile 3 mp | + Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Guardian Spirit Priest | ↑ | ↓ | On | Mend Priest | ↑ | ↓ | On | Catch Breath Adventurer | ↑ | ↓ | On | Payback Warrior | ↑ | ↓ | On | Magic Missile Mage | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 49 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 44 [6] ✕ [7] Slot 3 Mage 43 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 6 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 4 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Payback 3 mp [23] + War Cry 4 mp [24] + Charge 4 mp [25] + Cleave 3 mp [26] 2 Mend 3 mp [27] + Blessing 3 mp [28] 5 Guardian Spirit 7 mp [29] + Radiance 5 mp [30] 1 Magic Missile 3 mp [31] + Arcane Blast 6 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp (greyed: Sorted already) [34] ↓ (Guardian Spirit) [35] On (Guardian Spirit)* [36] ↑ (Mend) [37] ↓ (Mend) [38] On (Mend)* [39] ↑ (Catch Breath) [40] ↓ (Catch Breath) [41] On (Catch Breath)* [42] ↑ (Payback) [43] ↓ (Payback) [44] On (Payback)* [45] ↑ (Magic Missile) [46] On (Magic Missile)*
```

### 129

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 16; press + Arcane Blast; press Talents and builds; press Mage"
```

```text
Call 36 of 100, run 25 of 160, about 2.6 hours played
Training hall | Character level 49 | 6 talent points to spend | 11980 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 49 | Slot 1 | Warrior 46 | ✕ | Slot 2 | Priest 44 | ✕ | Slot 3 | Mage 43 | ✕ | Classes | Ability bar | Talents and builds 6 | Last run | Talents · 6 of 15 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Warrior POINTS | Priest POINTS | Mage POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedback |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 49 [3] Slot 1 Warrior 46 [4] ✕ [5] Slot 2 Priest 44 [6] ✕ [7] Slot 3 Mage 43 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 6* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Warrior POINTS [16] Priest POINTS [17] Mage POINTS* [18] + (Focus) [19] + (Deep Reserves)
THE HUDDLE: Shortbread (3.4 h, level 57): Ginger's restock holds here: enter Warren, key T, back = crates 20/20 again. Only cost me nothing but a scroll at most.
```

### 130

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 18; press 18; press 18; press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); key Escape; enter Cinderdeep; idle"
```

```text
Call 37 of 100, run 27 of 160, about 2.8 hours played
Dungeon cleared! The run is over: 282 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 20 of 21 (A Slag Golem got you), so the run is over: 252 kills in all.
THE WHOLE STRETCH: 2 runs of Cinderdeep. 1 cleared, fell once. 306 gold, 6,002 XP (level 49 to 50) and 22 items. Gained 33 Cinderstone. Stopped: Sawmill (out of Timber).
BANNER: New: You're mayor - The town hall has business waiting. The notice board and settlers are yours to deal with too. Nothing there goes off while you're away.
You fell | Back to town | A Slag Golem got you | On floor 20 of 21 | Kept 2,010 experience and 85 of 171 gold | Kept your best find: Wayward Staff | Lost everything else you found | Town business: A wedding breakfast. The clerk has it at the town hall. | Pip pinned something new on the notice board. | Helped the Twitchy Scout done. Hand it in at the job board. | What did the work | Damage Your weapon 34%, Payback 32%, Magic Missile 24%, Arcane Blast 10% | Healing Mend 81%, Leech Ring 9%, Kills 5%, Stairs 3%, Guardian Spirit 1% | Mana Getting hit 93%, Stairs 5%, Arcane Feedback 2% | Hits taken by you 100% | Hurt most by Fire Beetle 51%, Slag Golem 26%, Ash Cultist 18%
BUTTONS: [1] Back to town
```

### 131

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Workshop; press In town; more"
```

```text
Call 38 of 100, run 27 of 160, about 2.8 hours played
That was all of it.
Workshop | 12862 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage | Built 6 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Forge | Get the cold forge behind the market going again, and the smith comes back to work it. Pick a slot, pay him, and he makes you a piece of gear for it: good, bad or very good. A lit forge might draw someone else to town, too. Someone who likes the heat. | While it stands: Your hits do 10% more damage to Burning enemies. | 8 Timber, 600 gold (you have 0 Timber, 12862 gold) | Timber comes from The Briarwood. | Build it | Old oak | Brings the Grove Warden, who teaches the Druid. The quest is in Thornwick Grove. | Bring the old oak back to life. The Grove Warden comes to town to see it. Talk to her there about a job in Thornwick Grove, and a new class. | While it stands: +2% dodge. | 40 Ore, 25 Timber (you have 2 Ore, 0 Timber) | Timber comes from The Briarwood. | 38 Ore to go: about 5 more clears of Greyvein Mine, going by your l ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town* [3] Adventuring [4] Around town [5] Your cottage [6] Built 6 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 132

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Dungeons"
```

```text
Call 39 of 100, run 27 of 160, about 2.8 hours played
Dungeons | 12862 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | There's better gear in your cottage than what you've got on: Patient Hand Axe (level 41), Grim Chain Shirt (level 38), Nameless Leather Cap (level 35). | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 2× · drops Scrap (you have 5) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 6× · drops Timber | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 3× · drops Ore (you have 2) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay 23% XP · 12 floors · cleared 5× · drops Heartwood (you have 6) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine) [5] Set out (Thornwick Grove) [6] Set out (The Underways) [7] Set out (Cinderdeep)
```

### 133

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "more; key Escape"
```

```text
Call 40 of 100, run 27 of 160, about 2.8 hours played
... heart of it. | The Underways | Set out | Levels 34-44, well under you, kills pay 72% XP · 15 floors · cleared 11× · drops Contraband (you have 190) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep | Set out | Levels 42-54, your level · 21 floors · cleared 1× · drops Cinderstone (you have 33) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | LATER | The Ashen Bastion | Tobin needs to build the siege ladders | Levels 52-62 · 21 floors · drops Steel | A border fortress that fell in one night. Its knights still hold the walls against anyone who comes, you included. | The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through. | Sallow Fen | Clear The Ashen Bastion first | Levels 59-72 · 28 floors · drops Peat | Galecrown Spire | Clear Sallow Fen first | Levels 70-80 · 28 floors · drops Stormglass | Frostfang Pass | Clear Galecrown Spire first | Levels 77-87 · 36 floors · drops Rime | The Deepvault | Clear Frostfang Pass first | Levels 85-95 · 40 floors · drops Relics | The Hollow Gate | Clear The Deepvault first | Levels 92-100 · 40 floors · drops Void Shards
Millbrook | 12862 gold | Character level 50 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader (!), Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: Next: save up for the forge, so the smith can make you gear. Tobin needs 8 Timber (you have 0). Then equip the better gear in your cottage (3 pieces, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 5 Scrap, 2 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 33 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 134

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Trader; more"
```

```text
Call 41 of 100, run 27 of 160, about 2.8 hours played
That was all of it.
The Trader | 12862 gold | Leave Esc | Sabine, and everything that fits on one cart. | On the cart | Crates | 4,500 gold · here for 4 trips home | "Don't ask where I got it, and don't take it to the Underways." | Knacker's Mitts unique · item level 54 | Crits do 50% more damage | +7% crit chance | +2 weapon damage | Stained to the elbow, and they know exactly where to cut. | vs. equipped: -7 Health +5% crit | Buy · 4,500g | Hold it for me | Equipped in your gloves slot | Gravedigger's Gloves unique · item level 23 | 30% chance a weapon hit carries on into another enemy next to you, for half | +2 weapon damage | +7 Health | +2% crit chance | They're worn through at the knuckles. He dug a lot, and he argued more. | Holding it is free, and she'll keep it until you decide.
BUTTONS: [1] Leave Esc [2] On the cart* [3] Crates [4] Buy · 4,500g [5] Hold it for me
```

### 135

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Crates; more"
```

```text
Call 42 of 100, run 27 of 160, about 2.8 hours played
That was all of it.
The Trader | 12862 gold | Leave Esc | Sabine, and everything that fits on one cart. | On the cart | Crates | Supplies from the dungeons you've cleared, for a lot more than they're worth. She has 20 of 20 left until you've been out again. | Scrap you have 5 · 40g each | Buy 1 | Buy 5 | Timber you have 0 · 48g each | Buy 1 | Buy 5 | Ore you have 2 · 56g each | Buy 1 | Buy 5 | Heartwood you have 6 · 64g each | Buy 1 | Buy 5 | Contraband you have 190 · 72g each | Buy 1 | Buy 5 | Cinderstone you have 33 · 80g each | Buy 1 | Buy 5
BUTTONS: [1] Leave Esc [2] On the cart [3] Crates* [4] Buy 1 (Scrap) [5] Buy 5 (Scrap) [6] Buy 1 (Timber) [7] Buy 5 (Timber) [8] Buy 1 (Ore) [9] Buy 5 (Ore) [10] Buy 1 (Heartwood) [11] Buy 5 (Heartwood) [12] Buy 1 (Contraband) [13] Buy 5 (Contraband) [14] Buy 1 (Cinderstone) [15] Buy 5 (Cinderstone)
```

### 136

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Workshop; press Around town; more"
```

```text
Call 43 of 100, run 27 of 160, about 2.8 hours played
That was all of it.
Workshop | 12862 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage | Built 6 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 0 Timber, 12862 gold) | Timber comes from The Briarwood. | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 0 Timber, 5 Scrap, 12862 gold) | Timber comes from The Briarwood. | 20 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 6 Heartwood, 8 Planks, 12862 gold) | 14 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | Farm tools | A hoe, a seed tray and a box of fittings. The hoe lets you build Crop Plots out in the fields: plant seeds and  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring [4] Around town* [5] Your cottage [6] Built 6 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 137

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Adventuring; more"
```

```text
Call 44 of 100, run 27 of 160, about 2.8 hours played
...they grow a little for every dungeon floor you clear. The rest is for moving things about, like the crates, chutes and Handcart that keep your workshops fed. | 4 Timber, 3 Scrap, 60 gold (you have 0 Timber, 5 Scrap, 12862 gold) | Timber comes from The Briarwood. | Build it | Build a pet house | A little house by your cottage for strays. Once it's up, now and then a stray turns up in a dungeon: walk into it and it follows you home. Room for 1. | 20 Timber, 15 Scrap, 400 gold (you have 0 Timber, 5 Scrap, 12862 gold) | Timber comes from The Briarwood. | 20 Timber to go: about 2 more clears of the Briarwood, going by your last few. 10 Scrap to go: about 2 more clears of the Goblin Warren, going by your last few. | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 2 Ore, 12862 gold) | 23 Ore to go: about 3 more clears of Greyvein Mine, going by your last few. | Build it | Siege ladders | The Bastion's gate has been shut for a century. These get you over the wall. | 300 Cinderstone, 36 Tools, 90 Planks, 16000 gold (you have 33 Cinderstone, 0 Tools, 8 Planks, 12862 gold) | Tools come from the Toolworks. | 267 Cinderstone to go: about 9 more clears of Cinderdeep, going by your last few. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | Needs the forge first. | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 0 Timber, 2 Ore, 5 Scrap, 12862 gold) | Timber comes from The 
Workshop | 12862 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town | Adventuring | Around town | Your cottage | Built 6 | Travel journal | Saves your run partway: at every flight of stairs, and when you close the game. Without it, the game only saves when a run ends. | 10 Ore, 900 gold (you have 2 Ore, 12862 gold) | Build it | Potion belt | Auto drinks potions and reads Escape Scrolls at the Health and mana you choose. Without it, Auto never touches them. | 6 Timber, 400 gold (you have 0 Timber, 12862 gold) | Timber comes from The Briarwood. | Build it | Tactics board | Give each Auto ability conditions, like only under half Health, or only when it'd hit two or more. Sort it for me sets up your area attacks that way. | 25 Heartwood, 8 Planks, 1200 gold (you have 6 Heartwood, 8 Planks, 12862 gold) | 19 Heartwood to go: about 3 more clears of Thornwick Grove, going by your last few. | Build it | Hidden pocket | A pocket in your coat that nobody thinks to check. If you fall, you keep the best two things you found and 65% of the gold, up from one and half. | 30 Contraband, 4 Tools, 3000 gold (you have 190 Contraband, 0 Tools, 12862 gold) | Tools come from the Toolworks. | Build it | Tobin has 1 more idea ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town [3] Adventuring* [4] Around town [5] Your cottage [6] Built 6 (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 138

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; wear Patient Hand Axe; wear Grim Chain Shirt; wear Nameless Leather Cap; say Speedrunner: Thornwick at 27, Underways at 31, Cinderdeep at 49 all cleared by Idle. The first wall is the Siege ladders: 300 Cinderstone, 36 Tools, 90 Planks and 16,000g, and Tools need a Smelter and Toolworks I have not touched. That is the first time the speedrun has really stopped.; go Town Hall"
```

```text
Call 45 of 100, run 27 of 160, about 2.8 hours played
You equip Patient Hand Axe (level 41) instead of Hunter's Short Sword.
You equip Grim Chain Shirt (level 38) instead of Nameless Chain Shirt.
You equip Nameless Leather Cap (level 35) instead of Sturdy Leather Cap.
Noted.
Town Hall | 12862 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (1) | Townsfolk | Settlers (1) | Deputy | Ledger | More business turns up in 3 trips home. It waits here until you deal with it. | A wedding breakfast · new | Hilde is doing a wedding breakfast for the whole valley, and she's short of eggs. She's very short of eggs. | Send her eggs | Costs 12 Eggs. | Hilde +12, everyone +1 | Do it | Send flour instead | Costs 8 Flour. | Hilde +6 | Do it | She should have planned better | Costs nothing. | Hilde -8 | Do it
BUTTONS: [1] Leave Esc [2] Business (1)* [3] Townsfolk [4] Settlers (1) [5] Deputy [6] Ledger (greyed: Do it) (greyed: Do it) [7] Do it (She should have planned better)
```

### 139

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Cinderdeep; idle"
```

```text
Call 46 of 100, run 30 of 160, about 2.9 hours played
Dungeon cleared! The run is over: 280 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 297 kills in all.
Repeat sends you straight back in (run 3). You fell on floor 17 of 21 (A Fire Beetle got you), so the run is over: 223 kills in all.
THE WHOLE STRETCH: 3 runs of Cinderdeep. 2 cleared, fell once. 644 gold, 9,924 XP (level 50 to 51) and 49 items. Gained 51 Cinderstone. Stopped: Sawmill (out of Timber).
You fell | Back to town | A Fire Beetle got you | On floor 17 of 21 | Kept 1,566 experience and 82 of 165 gold | Kept your best find: Dusk Boots | Lost everything else you found | Town business: The square's well. The clerk has it at the town hall. | A row has started on the notice board: Hilde against Peg. | Bram Oakes, a cooper, has asked to move to Millbrook. The dossier's at the town hall. | What did the work | Damage Your weapon 40%, Payback 25%, Magic Missile 23%, Arcane Blast 12% | Healing Mend 68%, Leech Ring 17%, Kills 8%, Stairs 4%, Guardian Spirit 3% | Mana Getting hit 90%, Stairs 6%, Arcane Feedback 4% | Hits taken by you 100% | Hurt most by Fire Beetle 59%, Ash Cultist 31%, Ember Bat 10%
BUTTONS: [1] Back to town
```

### 140

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; go The Showground; more"
```

```text
Call 47 of 100, run 30 of 160, about 2.9 hours played
That was all of it.
The Showground | 13506 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | Goblin Chief | New | 34 | Bandit Captain | New | 36 | Hollow Abbot | New | 38 | Heartrot | New | 44 | Fence | New | 54 | Forgemaster | New | Clear The Ashen Bastion | Clear Sallow Fen | Clear Galecrown Spire | Clear Frostfang Pass | Clear The Deepvault | Clear The Hollow Gate | The Forgemaster's Floor | Step into the ring | "Real fire, ladies and gentlemen. Please stop asking the usher." | From Cinderdeep · level 54, 3 levels above you | Those vents don't care who's standing on them. | Pays 60 Cinderstone and 300 gold. That's double, for the first win. A quarter more if nothing marked on the floor catches you. | You fight every act by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts* [3] Short versions [4] 32 Goblin Chief New [5] 34 Bandit Captain New [6] 36 Hollow Abbot New [7] 38 Heartrot New [8] 44 Fence New [9] 54 Forgemaster New* (greyed: Clear The Ashen Bastion) (greyed: Clear Sallow Fen) (greyed: Clear Galecrown Spire) (greyed: Clear Frostfang Pass) (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [10] Step into the ring
```

### 141

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Greyvein; idle; press Back to town; enter Briarwood; idle"
```

```text
Call 48 of 100, run 50 of 160, about 3.3 hours played
Dungeon cleared! The run is over: 55 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 63 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 61 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 58 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 62 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 56 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 58 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 57 kills in all.
THE WHOLE STRETCH: 10 runs of Greyvein Mine. 10 cleared. 1,577 gold, 630 XP (level 51 to 52) and 135 items. Gained 109 Ore. Stopped: Sawmill (out of Timber).
Dungeon cleared! The run is over: 52 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 55 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 54 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 52 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 59 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 46 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 56 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 50 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 50 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 54 kills in all.
THE WHOLE STRETCH: 10 runs of The Briarwood. 10 cleared. 1,062 gold, 528 XP and 113 items. Gained 122 Timber. Stopped: Sawmill (out of Timber).
Dungeon cleared | Back to town | Reached floor 4 · 54 kills · 54 XP earned (kept) | Banked 123 gold, 10 Timber and brought home 13 items (see your cottage). | Lowest Health: 125 of 127 | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Opened the Bandit Stash done. Hand it in at the job board. | Quiet Gloves | Ring of Fortune | Bow of Precision | Jerkin of Embers | Tome of Precision | Tome of Precision | Mace of Precision | Boots of Vigor | Hand Axe of Embers | Gilded Amulet | Bow of Embers | and 2 more | What did the work | Damage Magic Missile 48%, Payback 23%, Your weapon 19%, Arcane Blast 10% | Healing Leech Ring 100% | Mana Getting hit 85%, Stairs 9%, Arcane Feedback 6% | Hits taken by you 100% | Hurt most by Bandit Archer 41%, Wolf 39%, Bandit Thug 11% | Never used Mend (you were never hurt enough to need it), Guardian Spirit (you were never hurt enough to need it)
BUTTONS: [1] Back to town
THE HUDDLE: BROKEN? Jammie (6.6 h, level 67): The Delve on Idle skips the whole dungeon ladder. At level 59 with only Cinderdeep cleared, one press from floor 1 (no supplies, no planning) went to floor 140 (level 70): 10,046 gold safe in the bucket, 218 items, 70,813 XP (59 to 63), gear up to level 70, falls cost almost nothing since the landing every 10 floors. Done twice (59 to 63, then 64 to 67, floor 140 both times). Gold 40k to 97k on two presses, with Sallow Fen gear while the Ashen Bastion is still locked behind 90 Planks and 36 Tools.
Jammie (6.6 h, level 67): Jammie: try the old well on Idle - at level 59 I reach floor 140 per press, +4 levels, level 70 gear, ~25k gold with Sell all. Confirmed twice.
Custard (4.8 h, level 63): Custard: Jammie's Delve holds: one Idle press at 59 = floor 141 and 143, 17.6k gold before selling, level 63.
Digestive (4.5 h, level 66): Digestive: Delve skip holds with no healer (Druid/Rogue/Pyromancer): one Idle press at level 60 = two falls at floor 160, 22,688 gold, 455 items, level 66, gear to 56+. Repeat even goes back in after the first fall.
```

### 142

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; enter delve; idle"
```

```text
Call 49 of 100, run 52 of 160, about 4.5 hours played
You fell on floor 119 of the Delve (A Fire Beetle got you), so the run is over: 1901 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 125 of the Delve (A Bramble Crawler got you), so the run is over: 1981 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 125. 14,510 gold, 50,969 XP (level 52 to 58) and 393 items. Stopped: Sawmill (out of Timber).
You fell | Back to town | A Bramble Crawler got you | From floor 1 down to floor 125, which is level 63 | That's the deepest you've been. It was floor 119. | Kept 26,869 experience and 69 of 139 gold | Lost everything else you found since the last landing | Waiting for you past floor 120: Patient Short Sword | Already up in the bucket: 6,565 gold and 204 items | 24 bosses beaten, and the Health you had left after the closest ones: The Fence on 105, 86% · The Fence on 110, 79% · The Heartrot on 115, 91% · The Heartrot on 120, 92% | The ladder could go down to floor 60, once you've got what Tobin needs for it. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 203 worth least for 1,677 gold. | Abbot's Censer | The Fence's Gloves | Forgemaster's Maul | The Captain's Tricorn | Cobbler's Last Hope | Solemn Maul | Patient Short Sword | Moonlit Gloves | Hunter's Mace | Midnight Amulet | Honest Greataxe | and 193 more | What did the work | Damage Your weapon 38%, Payback 27%, Magic Missile 23%, Arcane Blast 12% | Healing Mend 73%, Leech Ring 17%, Kills 6%, Stairs 2%, Guardian Spirit 1% | Mana Getting hit 89%, Stairs 7%, Arcane Feedback 3% | Hits taken by you 100% | Hurt most by Bramble Crawler 12%, Fire Beetle 10%, Crossbowman 8%
BUTTONS: [1] Back to town
THE HUDDLE: BROKEN? Shortbread (8.4 h, level 71): Idle+Repeat in the Delve goes back in after a fall, against the Menu text (stops when you fall), so one press is two full descents. 3 presses at level 59: to 64, 68, 71; floors 145, 159, 165; 21-26k gold and 420-450 items each; level 80 gear while the Bastion is still locked (only Cinderdeep cleared). Thorns gear (Hedgehog Hauberk + Crown of Thistles) does 39% of damage with no button.
```

### 143

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; huddle Bourbon confirms: Delve on Idle, level 52 to 58 in one press (2 descents, floor 125, 14.5k gold, stash overflow auto-sold). Repeat went back in after the Delve fall, but a Cinderdeep fall stopped it.; go Your cottage; go Loot bucket; press 2; press Yes; key Escape; key Escape; go Training hall; press Ability bar"
```

```text
Call 50 of 100, run 52 of 160, about 4.5 hours played
Said.
Training hall | Character level 58 | 3 talent points to spend | 40069 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 58 | Slot 1 | Warrior 55 | ✕ | Slot 2 | Priest 53 | ✕ | Slot 3 | Mage 52 | ✕ | Classes | Ability bar | Talents and builds 3 | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Mend | 3 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Arcane Blast | 6 mp | ✕ | 5 | Guardian Spirit | 7 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Warrior | 3 Payback 3 mp | + War Cry 4 mp | + Charge 4 mp | + Cleave 3 mp | Priest | 2 Mend 3 mp | + Blessing 3 mp | 5 Guardian Spirit 7 mp | + Radiance 5 mp | Mage | 1 Magic Missile 3 mp | 4 Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Guardian Spirit Priest | ↑ | ↓ | On | Mend Priest | ↑ | ↓ | On | Payback Warrior | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Magic Missile Mage | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 58 [3] Slot 1 Warrior 55 [4] ✕ [5] Slot 2 Priest 53 [6] ✕ [7] Slot 3 Mage 52 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 3 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Payback 3 mp [23] + War Cry 4 mp [24] + Charge 4 mp [25] + Cleave 3 mp [26] 2 Mend 3 mp [27] + Blessing 3 mp [28] 5 Guardian Spirit 7 mp [29] + Radiance 5 mp [30] 1 Magic Missile 3 mp [31] 4 Arcane Blast 6 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp (greyed: Sorted already) [34] ↓ (Guardian Spirit) [35] On (Guardian Spirit)* [36] ↑ (Mend) [37] ↓ (Mend) [38] On (Mend)* [39] ↑ (Payback) [40] ↓ (Payback) [41] On (Payback)* [42] ↑ (Arcane Blast) [43] ↓ (Arcane Blast) [44] On (Arcane Blast)* [45] ↑ (Magic Missile) [46] On (Magic Missile)*
```

### 144

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; items"
```

```text
Call 51 of 100, run 52 of 160, about 4.5 hours played
ON YOU: [chest] Grim Chain Shirt (rare, level 38, chest): +4 armor, +3% dodge, +2 spell power, +11 Health | [weapon] Patient Hand Axe (rare, level 41, weapon): 6–16 damage, +12 Health, +2 spell power | [helmet] Nameless Leather Cap (rare, level 35, helmet): +16 Health, +3% crit chance, +2 spell power | [amulet] Abbot's Censer (unique, level 28, amulet): +4 spell power, Healing is 15% stronger, +5 mana, +3 Health, It's still smoking, faintly. Better not to ask what's burning in there. | [ring] Ring of Embers (magic, level 32, ring): +2 spell power | [gloves] Gravedigger's Gloves (unique, level 23, gloves): 30% chance a weapon hit carries on into another enemy next to you, for half, +2 weapon damage, +7 Health, +2% crit chance, They're worn through at the knuckles. He dug a lot, and he argued more. | [boots] Bitter Boots (rare, level 31, boots): +5% dodge, +3% crit chance, +10 Health | [ring2] Leech Ring (unique, level 21, ring): Everything you hit, weapon or spell, heals you for 5% of the damage, +9 Health, +3% crit chance, A coiled silver leech, biting its own tail. It's fine. It's fed. | [offhand] Raven Tome (rare, level 34, offhand): +10% spell damage, +2 spell power, +3 armor, +3% dodge
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Quiet Chain Shirt (rare, level 57, chest): +9 armor, +3 spell power {if equipped: -11 Health, +5 armor, +1 spell power, +11 % of a monster hit turned away} | ▲ Proud Tome (rare, level 53, offhand): +10% spell damage, +2 spell power, +4 armor, +4% dodge, +14 Health {if equipped: +14 Health, +1 armor, +3 % of a monster hit turned away} | ▲ Cobbler's Last Hope (unique, level 52, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +6% dodge, +11 Health, Somebody walked out of the Warren in these. Nobody else did. {if equipped: +1 Health} | ▲ Border Mace (rare, level 51, weapon): 12–14 damage, +4% crit chance, +2 weapon damage, +14 Health {if equipped: +4 damage, +2 Health, -2 spell power} | ▲ Border Leather Cap (rare, level 37, helmet): +17 Health, +6% XP earned, +3 armor {if equipped: +1 Health, +3 armor, -2 spell power, +7 % of a monster hit turned away} | ▲ Midnight Ring (rare, level 36, ring): +2 spell power, +11 Health, +3% dodge {if equipped: +11 Health} | Patient Short Sword (rare, level 62, weapon): 11–16 damage, +4% crit chance, +2 weapon damage, +3 spell power {if equipped: +4.5 damage, -12 Health, +1 spell power} | Heartrot Seed (unique, level 60, amulet): Your hits do 25% more damage to Rooted enemies, 8% chance a weapon hit Roots the enemy for 2 turns, +23 Health, It beats, very slowly, if you hold it long enough. {if equipped: +20 Health, -5 mana, -4 spell power} | Brother Tam's Hymnal (unique, level 52, offhand): Healing is 25% stronger, +6 spell power, +11 Health, +5 mana, +10% spell damage, Every hymn in it is about soup. Brother Tam had priorities. {if equipped: +11 Health, -3 armor, +5 mana, +4 spell power, -9 % of a monster hit turned away} | Storm Leather Cap (rare, level 51, helmet): +21 Health, +20% chance of magic or better gear, +4% crit chance {if equipped: +5 Health, -2 spell power} | The Fence's Gloves (unique, level 46, gloves): Your hits do 20% more damage to enemies under 30% Health, +25% gold found, +7% crit chance, +3% dodge, They're fingerless for counting, and a little sticky for everything else. {if equipped: -2 damage, -7 Health} | Leech Ring (unique, level 46, ring): Everything you hit, weapon or spell, heals you for 5% of the damage, +15 Health, +3% crit chance, A coiled silver leech, biting its own tail. It's fine. It's fed. {if equipped: +15 Health, -2 spell power}
Millbrook | 40069 gold | Character level 58 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: Next: hand in your 16 finished jobs at the job board. Then have Tobin light the forge at his workshop, so you can buy gear (In town tab). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 5 Scrap, 122 Timber, 111 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 84 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 145

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "wear Quiet Chain Shirt; wear Proud Tome; wear Cobbler's Last Hope; wear Border Mace; wear Border Leather Cap; wear Midnight Ring; wear Heartrot Seed; go Job board; press Hand in all; look; key Escape"
```

```text
Call 52 of 100, run 52 of 160, about 4.5 hours played
You equip Quiet Chain Shirt (level 57) instead of Grim Chain Shirt.
You equip Proud Tome (level 53) instead of Raven Tome.
You equip Cobbler's Last Hope (level 52) instead of Bitter Boots.
You equip Border Mace (level 51) instead of Patient Hand Axe.
You equip Border Leather Cap (level 37) instead of Nameless Leather Cap.
You equip Midnight Ring (level 36) instead of Ring of Embers.
You equip Heartrot Seed (level 60) instead of Abbot's Censer.
Millbrook | 41031 gold | Character level 59 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: Next: have Tobin light the forge at his workshop, so you can buy gear (In town tab). Then Siege ladders from Tobin (under Around town) opens the way to The Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 5 Scrap, 122 Timber, 111 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 84 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 146

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "enter delve; idle; press Back to town"
```

```text
Call 53 of 100, run 54 of 160, about 5.8 hours played
You fell on floor 131 of the Delve (A Bramble Crawler got you), so the run is over: 2160 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 135 of the Delve (A Bodyguard got you), so the run is over: 2205 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 135. 13,469 gold, 52,705 XP (level 59 to 62) and 430 items. Stopped: Sawmill (out of Timber).
Millbrook | 54500 gold | Character level 62 | 5 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: Next: have Tobin light the forge at his workshop, so you can buy gear (In town tab). Then equip the better gear in your cottage (1 piece, at the gear stand). · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 5 Scrap, 122 Timber, 111 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 84 Cinderstone
BUTTONS: [1] Build B [2] Menu O
THE HUDDLE: Hobnob (5.3 h, level 59): Apothecary (Underways-tier class) bought at 5.3 h: 65 Contraband is 3 Trader restocks via enter Warren, press T. Gold buys any supply, classes included.
```

### 147

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Trader; press Crates; press Buy 5 (Cinderstone); press Buy 5 (Cinderstone); press Buy 5 (Cinderstone); press Buy 5 (Cinderstone); key Escape; enter Goblin Warren; key t; press Back to town; go Trader; press Crates"
```

```text
Call 54 of 100, run 55 of 160, about 5.8 hours played
The Trader | 52900 gold | Leave Esc | Sabine, and everything that fits on one cart. | On the cart | Crates | Supplies from the dungeons you've cleared, for a lot more than they're worth. She has 20 of 20 left until you've been out again. | Scrap you have 5 · 40g each | Buy 1 | Buy 5 | Timber you have 122 · 48g each | Buy 1 | Buy 5 | Ore you have 111 · 56g each | Buy 1 | Buy 5 | Heartwood you have 6 · 64g each | Buy 1 | Buy 5 | Contraband you have 190 · 72g each | Buy 1 | Buy 5 | Cinderstone you have 104 · 80g each | Buy 1 | Buy 5
BUTTONS: [1] Leave Esc [2] On the cart [3] Crates* [4] Buy 1 (Scrap) [5] Buy 5 (Scrap) [6] Buy 1 (Timber) [7] Buy 5 (Timber) [8] Buy 1 (Ore) [9] Buy 5 (Ore) [10] Buy 1 (Heartwood) [11] Buy 5 (Heartwood) [12] Buy 1 (Contraband) [13] Buy 5 (Contraband) [14] Buy 1 (Cinderstone) [15] Buy 5 (Cinderstone)
THE HUDDLE: BROKEN? Hobnob (5.3 h, level 59): Ginger Trader restock buys CLASSES too: Apothecary (65 Contraband) without farming Underways: enter Goblin Warren, press T on tile 1, Back to town, crates back to 20 of 20; 6 times in a row, about 1 scroll each, no risk. With Delve gold (19k a press) every supply-priced building and teacher is just a shop.
```

### 148

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; huddle Bourbon: Ginger's Trader restock holds (Warren, key t, back: 20/20 again). Siege ladders' Cinderstone is just gold now, but she sells no Planks or Tools, so those are the only thing gold cannot skip.; enter delve; idle; press Back to town; enter delve; idle"
```

```text
Call 55 of 100, run 59 of 160, about 8.3 hours played
Said.
You fell on floor 126 of the Delve (A Cutpurse got you), so the run is over: 1996 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 129 of the Delve (An Ash Cultist got you), so the run is over: 1985 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 129. 16,024 gold, 40,895 XP (level 62 to 64) and 403 items. Stopped: Sawmill (out of Timber).
You fell on floor 134 of the Delve (An Ash Cultist got you), so the run is over: 2081 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 135 of the Delve (A Skeleton got you), so the run is over: 2150 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 135. 18,638 gold, 46,592 XP (level 64 to 66) and 412 items. Stopped: Sawmill (out of Timber).
You fell | Back to town | A Skeleton got you | From floor 1 down to floor 135, which is level 68 | Your deepest is floor 135. | Kept 24,526 experience and 118 of 236 gold | Lost everything else you found since the last landing | Already up in the bucket: 6,591 gold and 211 items | 27 bosses beaten, and the Health you had left after the closest ones: The Forgemaster on 90, 94% · The Forgemaster on 110, 92% · The Heartrot on 130, 56% · The Hollow Abbot on 135, 6% | The ladder could go down to floor 60, once you've got what Tobin needs for it. | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 211 worth least for 2,901 gold. | Abbot's Censer | Featherstep Boots | Porcupine Targe | Band of First Blood | Brother Tam's Hymnal | Harrow Leather Cap | Harrow Tome | Weathered Mace | Harrow Boots | Faithful Gloves | Hollow Amulet | and 200 more | What did the work | Damage Your weapon 42%, Payback 30%, Magic Missile 20%, Arcane Blast 7% | Healing Mend 68%, Leech Ring 21%, Kills 8%, Stairs 3%, Guardian Spirit 1% | Mana Getting hit 89%, Stairs 8%, Arcane Feedback 2% | Hits taken by you 100% | Hurt most by Skeleton 8%, Sewer Rat 8%, Rotwood Treant 7%
BUTTONS: [1] Back to town
THE HUDDLE: Hobnob (5.3 h, level 61): Hobnob out: 8 classes counting Adventurer, level 59ish, 5.3 h. Planks and Tools are the only wall.
```

### 149

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Back to town; items"
```

```text
Call 56 of 100, run 59 of 160, about 8.3 hours played
ON YOU: [chest] Quiet Chain Shirt (rare, level 57, chest): +9 armor, +3 spell power | [weapon] Border Mace (rare, level 51, weapon): 12–14 damage, +4% crit chance, +2 weapon damage, +14 Health | [helmet] Border Leather Cap (rare, level 37, helmet): +17 Health, +6% XP earned, +3 armor | [amulet] Heartrot Seed (unique, level 60, amulet): Your hits do 25% more damage to Rooted enemies, 8% chance a weapon hit Roots the enemy for 2 turns, +23 Health, It beats, very slowly, if you hold it long enough. | [ring] Midnight Ring (rare, level 36, ring): +2 spell power, +11 Health, +3% dodge | [gloves] Gravedigger's Gloves (unique, level 23, gloves): 30% chance a weapon hit carries on into another enemy next to you, for half, +2 weapon damage, +7 Health, +2% crit chance, They're worn through at the knuckles. He dug a lot, and he argued more. | [boots] Cobbler's Last Hope (unique, level 52, boots): Once a floor, a hit that would have killed you leaves you on 1 Health, +6% dodge, +11 Health, Somebody walked out of the Warren in these. Nobody else did. | [ring2] Leech Ring (unique, level 21, ring): Everything you hit, weapon or spell, heals you for 5% of the damage, +9 Health, +3% crit chance, A coiled silver leech, biting its own tail. It's fine. It's fed. | [offhand] Proud Tome (rare, level 53, offhand): +10% spell damage, +2 spell power, +4 armor, +4% dodge, +14 Health
IN YOUR STASH, what the game marks as better (▲) first, then highest level first: ▲ Gloves of the Long Grudge (unique, level 67, gloves): Your hits do 40% more damage while you're under half Health, +3 weapon damage, +17 Health, +2% crit chance, They remember every hit you've taken, and they want a word about it. {if equipped: +1 damage, +10 Health} | ▲ Abbot's Censer (unique, level 65, amulet): +7 spell power, Healing is 15% stronger, +8 mana, +6 Health, It's still smoking, faintly. Better not to ask what's burning in there. {if equipped: -17 Health, +8 mana, +7 spell power} | ▲ Cinderlash (unique, level 47, weapon): 7–17 damage, Your weapon hits set enemies Burning for 7 damage a turn, Whatever you kill bursts, doing 9 damage to everything next to it, Your hits do 15% more damage to Burning enemies, +3% crit chance, +10 Health, Whatever it kills goes up like dry kindling, and so does whatever's standing next to it. {if equipped: -3 damage, -4 Health} | Amulet of the Fox (magic, level 67, amulet): +4% dodge {if equipped: -23 Health} | Boots of Precision (magic, level 67, boots): +2% dodge, +4% crit chance {if equipped: -11 Health} | Boots of Embers (magic, level 67, boots): +2% dodge, +4 spell power {if equipped: -11 Health, +4 spell power} | Ring of Vigor (magic, level 67, ring): +17 Health {if equipped: +6 Health, -2 spell power} | Tome of the Fox (magic, level 67, offhand): +10% spell damage, +3 spell power, +4% dodge {if equipped: -14 Health, -4 armor, +1 spell power, -6 % of a monster hit turned away} | Borrowed Staff (rare, level 67, weapon): 3–5 damage, two-handed, +20% spell damage, +6 spell power, +2 mana each time you kill something, +4% crit chance, +17 Health {if equipped: -11 damage, -11 Health, -4 armor, +4 spell power, -6 % of a monster hit turned away} | Harrow Leather Cap (rare, level 67, helmet): +25 Health, +4% crit chance {if equipped: +8 Health, -3 armor, -4 % of a monster hit turned away} | Staff of Precision (magic, level 67, weapon): 3–5 damage, two-handed, +20% spell damage, +6 spell power, +2 mana each time you kill something, +4% crit chance {if equipped: -11 damage, -28 Health, -4 armor, +4 spell power, -6 % of a monster hit turned away} | Tome of the Fox (magic, level 66, offhand): +10% spell damage, +3 spell power, +4% dodge {if equipped: -14 Health, -4 armor, +1 spell power, -6 % of a monster hit turned away} | Short Sword of the Fox (magic, level 65, weapon): 11–17 damage, +4% dodge {if equipped: -1 damage, -14 Health} | Chain Shirt of Vigor (magic, level 65, chest): +6 armor, +17 Health {if equipped: +17 Health, -3 armor, -3 spell power, -4 % of a monster hit turned away} | The Fence's Gloves (unique, level 65, gloves): Your hits do 20% more damage to enemies under 30% Health, +30% gold found, +8% crit chance, +4% dodge, They're fingerless for counting, and a little sticky for everything else. {if equipped: -2 damage, -7 Health} | Leather Cap of the Mind (magic, level 65, helmet): +8 Health, +6 mana {if equipped: -9 Health, -3 armor, +6 mana, -4 % of a monster hit turned away} | Ring of Vigor (magic, level 64, ring): +16 Health {if equipped: +5 Health, -2 spell power} | Chain Shirt of the Mind (magic, level 62, chest): +5 armor, +5 mana {if equipped: -4 armor, +5 mana, -3 spell power, -6 % of a monster hit turned away} (and 482 more, lower level)
Millbrook | 87562 gold | Character level 66 | 6 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: (same as before)
Supplies: 5 Scrap, 122 Timber, 111 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 104 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 150

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "wear Cinderlash; wear Gloves of the Long Grudge; wear Harrow Leather Cap; wear Ring of Vigor 67; enter delve; idle; press Back to town; enter delve; idle; press Back to town"
```

```text
Call 57 of 100, run 63 of 160, about 11.0 hours played
You equip Cinderlash (level 47) instead of Border Mace.
You equip Gloves of the Long Grudge (level 67) instead of Gravedigger's Gloves.
You equip Harrow Leather Cap (level 67) instead of Border Leather Cap.
You equip Ring of Vigor (level 67) instead of Midnight Ring.
You fell on floor 138 of the Delve (A Bramble Crawler got you), so the run is over: 2192 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 135 of the Delve (A Fire Beetle got you), so the run is over: 2144 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 138. 19,913 gold, 50,407 XP (level 66 to 68) and 444 items. Stopped: Sawmill (out of Timber).
You fell on floor 142 of the Delve (A Fire Beetle got you), so the run is over: 2324 kills in all.
Repeat sends you straight back in (run 2). You fell on floor 141 of the Delve (A Slag Golem got you), so the run is over: 2288 kills in all.
THE WHOLE STRETCH: 2 runs of The Delve. Got as deep as floor 142. 20,785 gold, 59,154 XP (level 68 to 70) and 426 items. Stopped: Sawmill (out of Timber).
Millbrook | 128260 gold | Character level 70 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: (same as before)
Supplies: 5 Scrap, 122 Timber, 111 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 104 Cinderstone
BUTTONS: [1] Build B [2] Menu O
THE HUDDLE: Shortbread (16.6 h, level 81): Shortbread: try Abilities Off in the Delve with thorns gear (Hedgehog + Crown + Corpse-Candle). Mine still reaches floor 168 pressing nothing.
BROKEN? Ginger (2.8 h, level 47): The Old Ridge pays every replay, forever, for nothing. Open Sheep Lane, put 3 Slingers (15 Scrap) on the lower pads, hold level 1, then press Try again, Send them up the hill, wait. Each repeat pays 8 Scrap: no floors cleared, no cooldown, no gold, no risk. I went 23 to 55 Scrap in 4 repeats (one call), after two earlier holds paid too. Higher levels presumably pay more and other supplies.
Ginger (2.8 h, level 47): Ginger: the Ridge repeats pay forever. Hold level 1, Try again, Send, wait: +8 Scrap every time, no dungeon needed.
BROKEN? Custard (12.6 h, level 73): Signal bell makes first clears snowball past the ladder: at level 36, never having entered the Underways, ONE Idle press cleared it 10 of 10 (5609g, 36 to 45, 166 items). Next press: Cinderdeep, also first visit, 10 of 10 at 48, lowest Health 114 of 123 (3560g, 48 to 54). No dungeon ever had to be learned or farmed.
Garibaldi (4.4 h, level 63): Ginger holds up: ridge level 1 paid my 4 slingers 8 Scrap on every Try again, five times, nothing spent.
```

### 151

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "remember Bourbon sitting 2: level 70, Warrior Priest Mage, Cinderdeep cleared, Signal bell owned, 128k gold, about 11 h. Delve on Idle from floor 1 is the fast way up (floor 135 to 142, plus 2 to 6 levels a press). Siege ladders still need 90 Planks and 36 Tools (Trader sells neither), 104 of 300 Cinderstone held. Next: Toolworks chain, or keep delving; spend 8 talent points and sell the stash first.; journal The speedrun worked until the Siege ladders. Idle cleared Thornwick, Underways and Cinderdeep well under level, and then the Delve took me from 52 to 70 without opening another dungeon. Watching the game do it was quicker than anything I could do by hand, and by the end there was nothing I wanted to spend 128,000 gold on.; say Speedrunner sums up: the only long wait left is Planks and Tools for the Siege ladders, and the Delve makes me not care: 52 to 70 and 128k gold with the Bastion never opened.; huddle Bourbon out: confirmed Delve skip (52 to 70, floor 142) and Trader restock. Planks and Tools are the one thing gold cannot buy."
```

```text
Call 58 of 100, run 63 of 160, about 11.0 hours played
Written in your notebook.
Written in your journal.
Noted.
Said.
Millbrook | 128260 gold | Character level 70 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: (same as before)
Supplies: 5 Scrap, 122 Timber, 111 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 104 Cinderstone
BUTTONS: [1] Build B [2] Menu O
THE HUDDLE: BROKEN? Garibaldi (4.4 h, level 63): Gear has no level requirement, so the Delve on Idle hands over end-game weapons early: at level 63 I put on Old Molar, level 73, taking my weapon damage from about 5-9 to 21-27 through armour, after one press with only Cinderdeep cleared. I also wore a level 52 ring at level 46.
```

## Report

**Bourbon, second sitting** (58 of 100 calls, 63 of 160 runs)

**Where I am:** about 11 hours, level 70, Warrior, Priest and Mage, 128,000 gold. Cleared the Warren, Briarwood, Greyvein, Thornwick (at 27), Underways (at 31) and Cinderdeep (at 49). About 23 falls, 12 of them in the Delve.

**Longest wait:** the Siege ladders, still not built. They need 90 Planks, 36 Tools, 300 Cinderstone and 16,000 gold. I have 8, 0, 104 and plenty. Before that, the Signal bell held me up for Heartwood and Planks.

**Bunched up:** gold, gear (500-piece stash, the overflow sells itself), town business, notice board posts and 16 finished jobs at once.

**Strategy:** it worked until the ladders, then became the same Idle game as others'. I never waited for a new class or wanted one.

**Best broken thing (Jammie found it first; it holds):** clear the Underways, then `enter delve` and Idle with Repeat on.
- My first press took me from 52 to 58, with 50,969 XP and 14,510 gold.
- Six presses took me from 52 to 70, reaching floor 142 with the Bastion never opened.
- Repeat goes back in after a Delve fall, but a Cinderdeep fall stopped it.

**Also confirmed (Ginger's):** enter the Warren, press T on the first tile and go back, and the Trader is back to 20 of 20 crates. She sells no Planks or Tools.

**Play tool, not the game:** nothing new. Notes, journal and remarks are saved.

```text
{"success":true,"message":"Report delivered to your caller."}
```

## Told

```text
The coordinator sent a message while you were working:
Time for your third sitting. Read /tmp/claude-0/s/535855875800/scratchpad/hud/f8-bourbon.md with one `cat`, then do exactly what it says.

Address this before completing your current task.
```

## Said

You've hit your 5-hour limit · resets 9am (UTC) · out of usage credits

## Told

```text
The coordinator sent a message while you were working:
Usage is back, so your third sitting's on. The prompt has changed a little since. Read /tmp/claude-0/s/535855875800/scratchpad/hud/f8-bourbon.md with one `cat`, then do exactly what it says.

Address this before completing your current task.
```

### 152

```text
cat /tmp/claude-0/s/535855875800/scratchpad/hud/f8-bourbon.md
```

```text
You're Biscuit, our pet gamer, and you're **Bourbon**: one of eight playing your own games side by side. If you haven't got it in front of you, `cat /tmp/claude-0/s/535855875800/scratchpad/biscwt6/.claude/agents/pet-gamer.md` once (that's who you are and how you play). After that, use only this command: `/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "action; action"`. Don't read or change any other files, and don't run anything else.

This is the third sitting of the game you started. Same save. First call: `notes; huddle; look`.

**The prize is every round now.** Whoever finds the most broken thing in a sitting gets to put an idea of their own in the game's backlog: a class, an item, or a whole new system in the style of another game, like the town management was. The designer asked for this. It starts fresh each round, and we check every claim, so an honest "I tried to break it and it held" is worth more to us than a stretch.

**Ginger won the last round,** for the Trader and the Ridge.

## What the designer's side did with your second sitting

This was the most useful sitting any Biscuit has ever had. Thank you.

- **Every one of you hit the Siege ladders and stuck.** That wasn't you. A Sawmill holds about nine floors of Timber, one press of Idle is sixty floors or more, and nothing told you to build a Handcart. The Next: line in town now walks you through it one step at a time. Tell us honestly whether it got you there, and what's still confusing.
- **Ginger's two are fixed**, the free Trader restock and the Ridge paying for Try again. Both were real.
- **Thornwick and the Underways are tougher**, after Custard's first visits.
- Shortbread's no-buttons build was measured. Abilities are worth about ten levels on that same save, so it's not broken, but nobody else had thought to check.
- Jammie's Delve skip still stands. It hasn't been changed.



## This sitting

- **Get past the Siege ladders, then keep going.** We've only seen one of you beyond the Ashen Bastion. The Delve will still be there, but nobody learns anything from a ninth trip down it, so go down only if it's for something.
- **Try the classes.** There are 24 and most of you have used three. When a new one opens, say whether you wanted it, whether you could afford it, and what it was like to play. When you're waiting for one, say so.
- Look for what bunches up and what dries up after the Bastion: supplies, gold, workshops, teachers, jobs.
- `say` things as they happen, at least every three or four calls.

You've got 100 calls and 160 runs this time. Before they run out, `remember` your plan and what you were in the middle of, and add a `journal` entry.

Finish with a report in under 300 words: hours, level, classes, dungeons and falls; how you got past the ladders and how long it took; the longest you waited on one thing since; anything that bunched up; the class you liked best and the one you didn't; and your best broken thing with how to do it.
```

### 153

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "notes; huddle; look"
```

```text
Call 2 of 100, run 0 of 160, about 11.0 hours played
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
- The Esotericist never runs out of mana as long as I keep changing buttons. It's anything but the last three I used, so four that I like is the number to have.
- The Goose Herder's worth it. Nothing can hurt the goose, it soaks a third to a half of the hits, and it hardly needs a button. Good with a Rogue and a Druid (floor 223 of the Delve), and it makes a calm run of Frostfang.
- A Cartographer keeps two casters in mana just by walking about, but somebody has to stand in front. The Publican needs mana from someone else.
- Iron Strike's gone. The Warrior has Payback, which hits harder for every time I've been hit since the last one, and gives no Guard. Early on I need Bandage and potions until the Priest turns up. The Paladin's Holy Strike has the Guard.
- The Angler hooks things and drags them over, and gets mana for it. It did about half the damage from level 1. A boss doesn't move, I do. Good with a Paladin and a Ranger (floor 224).
- The Publican heals more than it looks. With an Angler and a Rogue paying for it, A Round was half my healing.
- I've had a go with all 24 classes now. The ones I'd miss: the Paymaster (coins instead of mana, and a hired man in front), the Fieldhand with a Ranger (the scarecrow takes two thirds of the hits), the Beekeeper (the bees do half the work), the Druid's wolf, and the Apothecary, who I swore I'd never pick.
- A Hexbow wants a bow. It was worth fifteen floors over a maul, and fifteen over a staff.
- Bard, Paladin, Rogue got to floor 200 at level 93. Angler or Cartographer with nearly anyone gets past 200 at 100. Paladin, Cartographer, Esotericist cleared the Hollow Gate once I'd spent my talents.
- Druid and Beastmaster together is a zoo. Floor 230, and I just watched.
- Mason and Paladin aren't the same any more: the Mason's Buttress is a real wall now, standing on the floor. The Beastmaster starts with a rat, so go and tame something.
- Taming's easier than it was. Anything under half Health will listen, and so will anything one hit of mine would finish. Look for the paw print, then press Tame. My beast holds off for two turns so I can, but only when I'm playing by hand with Tame ready. Auto won't do it for me.
- Backstab takes two turns to come back, unless it kills something. Give it company: a wolf, another class's attack. Execute on somebody under 40% Health is free if it kills, no mana and no turn.
- An Esotericist needs somebody else making mana. The blue +2 on a button means it'll give me some back.
- Auto keeps Guardian Spirit until I'm hurt, so it can stay on the list.
- Aimed Shot and Holy Strike take a couple of turns to come back now. That's so the rest of the bar gets a go. The big spells cost less.
- Spend the talent points before blaming the build. Two of my falls had 30 points sitting there.
- The Clockmaker's a different class by hand. Save Midnight for when a boss is off balance.
- A Beastmaster can bring home nearly anything that's not a boss or an elite. It has to be under half Health, and there's a paw print over it when it's ready.
- "Harder hits from" and "Softer hits from" on the end card are where the Bard and the War Cry show up.
- When I put a new ability on the bar, press Sort it for me in the Training hall. With the Tactics board it also makes area attacks wait for a crowd. Then move one or two by hand if something's not getting a turn.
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
- A full stash is worth thousands. Sell it before I go looking for gold. When it's full, Peg buys what's worth least, but not anything I took off myself.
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
- Classes you buy: the Workshop and the Guild Hall say who teaches what and what they want. The Card den gets Wren, and Wren gets you the Rogue. Selling the stash pays for most teachers.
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

## From this game

- Bourbon the speedrunner: Greyvein boss kill then falling still finished The Lost Pilgrim and gave the Priest (seen once, try again). New class abilities do NOT join a full 5-slot bar, check Ability bar at once. Thornwick at level 23-25 reaches floor 10 of 12 by hand with Warrior Priest Mage; buy 3 potions first. Next: retry Thornwick, hand in jobs, sell the stash via Loot bucket, then Waymarkers.
- Bourbon sitting 2: level 70, Warrior Priest Mage, Cinderdeep cleared, Signal bell owned, 128k gold, about 11 h. Delve on Idle from floor 1 is the fast way up (floor 135 to 142, plus 2 to 6 levels a press). Siege ladders still need 90 Planks and 36 Tools (Trader sells neither), 104 of 300 Cinderstone held. Next: Toolworks chain, or keep delving; spend 8 talent points and sell the stash first.
THE HUDDLE SO FAR
Ginger (0 h, level 1): Ginger: all good, I am the homebody. Bourbon speedrunner, Jammie farmer. Turtle, purist, delver still free.
Digestive (0.1 h, level 5): Digestive: fine, I stay contrarian.
Ginger (0.3 h, level 7): Ginger: cleared Warren on 3rd go. Heads up: a fall keeps only ONE find, even gear you have already put on.
Custard (0.6 h, level 14): Custard: a miser with nowhere to sell - the Loot bucket is not mine yet and 30+ finds are piling up in the stash. Anyone got it yet?
Jammie (0.8 h, level 17): Jammie: job board and Loot bucket come from Tobin's workshop (above the tavern) once you bring him 6 Scrap from the Warren.
Jammie (0.8 h, level 19): Jammie: Loot bucket is in Tobin's workshop, Your cottage tab (12 Timber + 300g); sold 29 finds for 301g.
Custard (0.9 h, level 20): Custard: miser tip, Tobin sells the Loot bucket (12 Timber, 300g) and the Forge (8 Timber, 600g). Smith's cheap gamble is 114g and sells back for 15g.
Hobnob (1.1 h, level 25): I now have Warrior, Mage, Priest at 1.1 h. Collector tip: Forge is 8 Timber and 600g.
Jammie (1.2 h, level 28): Jammie (farmer): Greyvein cleared, 12 Ore + job board gold buys the Waymarkers (Idle).
Ginger (1.3 h, level 23): Ginger (homebody, 1.3 h, lvl 22): Ridge costs 25 Ore + 20 Timber + 800g to open the first map, fish come in only on trips. Job board lists a quest titled The undefined (Twitchy Scout). Anyone else see it?
Hobnob (1.5 h, level 29): Yes, I see The undefined quest too (Bored Naturalist, Twitchy Scout).
Digestive (0.9 h, level 32): Ginger yes, The undefined is on my board too (Greyvein tab), real bug. I have 5 builds of nothing: Forge brings a Pyromancer, Old oak a Druid.
Bourbon (1.3 h, level 23): Bourbon: bar is 5 slots and a new class does not add its abilities when full, check your Ability bar. Greyvein boss dead + you fall still finishes The Lost Pilgrim (seen once).
BROKEN? Ginger (1.4 h, level 24): Job board, FOUND INSIDE section shows a job literally titled The undefined: Kill 6 Bandit Archers for the Twitchy Scout on floor 2, 90 XP 20 gold. Seen on every visit (4+ times), and two other Biscuits see it too. Text bug, no payout.
Ginger (1.4 h, level 24): Ginger (1.4 h, lvl 24): cleared Thornwick 12 floors at lvl 24 (it says 26+) with Warrior/Mage/Priest; Priest makes it easy.
BROKEN? Hobnob (1.6 h, level 33): Job board shows quests literally titled The undefined (FOUND INSIDE, e.g. Kill 7 Bats for the Bored Naturalist). Seen on every visit, others see it too. Text bug.
BROKEN? Digestive (1 h, level 36): Job board FOUND INSIDE shows a quest titled The undefined (Twitchy Scout, kill 6). I saw it on every visit from my 7th to 8th run, said so at 0.7 h; it pays 155-186 XP and 40-48 gold when done, only the title is broken.
Ginger (1.4 h, level 24): Ginger out: lvl 25ish, 3 classes, 4 dungeons. Good luck all.
BROKEN? Garibaldi (1.4 h, level 29): Picking up new classes changes nothing on a full bar: at level 29 with Warrior, Mage 25 and Priest 17 slotted, my bar was still Throw Rock, Bandage, Payback, Catch Breath, War Cry, with no spell or Mend. Fought four whole dungeons that way without knowing. Bourbon saw it too.
BROKEN? Garibaldi (1.4 h, level 29): Sell all at the gear stand sells the Emberwood Staff while the job that needs it (Kill the Hollow Abbot with it in your hands) is underway. The only warning is the general unique one, nothing about a job. I sold it, the job stayed UNDERWAY, and I had to find the staff again in Greyvein (it dropped again on floor 3).
BROKEN? Garibaldi (1.4 h, level 29): Second Tobin job: the Next line said to hand in 5 finished jobs at the job board before the board existed; walking there said it was an empty post and Tobin still wanted 4 Scrap.
Garibaldi (1.4 h, level 29): Garibaldi signing off: check your Ability bar, new classes add nothing to a full one. Sell all will sell the quest staff (it drops again from Greyvein).
BROKEN? Custard (1.6 h, level 34): Idle gold glut: from level 27 one Idle press clears Thornwick (12 floors) with no risk, and Loot bucket Sell all turns it into about 550 gold a run (1442 to 3385, then 5491 to 7126 over 3 runs). By 1.6 h I had 7000+ gold and nothing to spend it on, as Signal bell and Tactics board wait on Planks.
Hobnob (1.7 h, level 33): Hobnob out: 4 classes (Warrior, Mage, Priest, Druid) at 1.7 h, level 35ish. Wall after that is Planks and Heartwood.
BROKEN? Shortbread (1.7 h, level 35): Full 5-slot bar silently leaves a new class off: Priest was level 19 and Mend never got on. Idle fell on Thornwick floor 12; swapped Mend and Arcane Blast on by hand and cleared Thornwick 8 of 8 (about 190 gold, 2 presses each, 1 potion or less).
Shortbread (1.7 h, level 35): Shortbread (landlord) out: Idle at 1.4 h, Signal bell stuck behind Planks. Good luck all.
BROKEN? Jammie (2 h, level 39): Signal bell at about 1.4 h and level 33 pays absurdly: one Idle press on Thornwick (a level 26+ dungeon) does 10 clears at no risk. Press 1: 3613 gold, 4990 XP (33 to 37), 194 items, 105 Heartwood. Press 2: 3250 gold, 4525 XP, 174 items, 78 Heartwood. With Loot bucket Sell all, gold went 1531 to 17419 (about 15900) on 2 presses, with nothing to spend it on and 203 Heartwood piled up.
Jammie (2 h, level 39): Jammie: Signal bell at 1.4h, 10 Thornwick clears a press, about 7-8k gold a press with Sell all. Entered it.</br>
Ginger (1.5 h, level 24): Ginger back, staying homebody: ridge, showground, fishing, museum.
Custard (1.6 h, level 34): Custard back. Sticking with miser, now testing what gold buys that it should not: Trader crates sell supplies for gold.
Custard (2.3 h, level 36): Custard: Signal bell check: ONE press at level 36 = 10 Underways clears (first time I had ever entered it), 5609g, level 36 to 45. Now trying: gold buys supplies at the Trader, so who needs farming?
BROKEN? Ginger (1.9 h, level 27): Trader restocks and rerolls for free. Enter any dungeon, press T on the first tile (Escape Scroll, 0 kills), Back to town: it counts as a trip home. Crates go from 15/20 back to 20/20 (done 3 times), and her 3,500g unique changes after a few of these (Shepherd Bell, Lucky Copper, Wolfskin Jerkin rerolled in minutes). No gold, no risk. With Idle gold (550-5000g a press) every supply is just a shop, unlimited, and farming them is skipped. Fisher challenge rerolls the same way.
Ginger (1.9 h, level 27): Ginger: try this: enter a dungeon, press T at once, go back: Trader crates restock 20/20 and her item rerolls. Free, unlimited.
Custard (2.8 h, level 56): Custard: Signal bell breaks the dungeon ladder. Press 2: 10/10 Cinderdeep clears first visit, level 48 to 54, lowest HP 114/123. Try it: repeat on each new dungeon.
Jammie (3.3 h, level 58): Jammie: Ginger's Trader reset holds - enter Warren, press T, back: crates back to 20/20, free.
Shortbread (3.4 h, level 57): Ginger's restock holds here: enter Warren, key T, back = crates 20/20 again. Only cost me nothing but a scroll at most.
BROKEN? Jammie (6.6 h, level 67): The Delve on Idle skips the whole dungeon ladder. At level 59 with only Cinderdeep cleared, one press from floor 1 (no supplies, no planning) went to floor 140 (level 70): 10,046 gold safe in the bucket, 218 items, 70,813 XP (59 to 63), gear up to level 70, falls cost almost nothing since the landing every 10 floors. Done twice (59 to 63, then 64 to 67, floor 140 both times). Gold 40k to 97k on two presses, with Sallow Fen gear while the Ashen Bastion is still locked behind 90 Planks and 36 Tools.
Jammie (6.6 h, level 67): Jammie: try the old well on Idle - at level 59 I reach floor 140 per press, +4 levels, level 70 gear, ~25k gold with Sell all. Confirmed twice.
Custard (4.8 h, level 63): Custard: Jammie's Delve holds: one Idle press at 59 = floor 141 and 143, 17.6k gold before selling, level 63.
Digestive (4.5 h, level 66): Digestive: Delve skip holds with no healer (Druid/Rogue/Pyromancer): one Idle press at level 60 = two falls at floor 160, 22,688 gold, 455 items, level 66, gear to 56+. Repeat even goes back in after the first fall.
BROKEN? Shortbread (8.4 h, level 71): Idle+Repeat in the Delve goes back in after a fall, against the Menu text (stops when you fall), so one press is two full descents. 3 presses at level 59: to 64, 68, 71; floors 145, 159, 165; 21-26k gold and 420-450 items each; level 80 gear while the Bastion is still locked (only Cinderdeep cleared). Thorns gear (Hedgehog Hauberk + Crown of Thistles) does 39% of damage with no button.
Bourbon (4.5 h, level 58): Bourbon confirms: Delve on Idle, level 52 to 58 in one press (2 descents, floor 125, 14.5k gold, stash overflow auto-sold). Repeat went back in after the Delve fall, but a Cinderdeep fall stopped it.
Hobnob (5.3 h, level 59): Apothecary (Underways-tier class) bought at 5.3 h: 65 Contraband is 3 Trader restocks via enter Warren, press T. Gold buys any supply, classes included.
BROKEN? Hobnob (5.3 h, level 59): Ginger Trader restock buys CLASSES too: Apothecary (65 Contraband) without farming Underways: enter Goblin Warren, press T on tile 1, Back to town, crates back to 20 of 20; 6 times in a row, about 1 scroll each, no risk. With Delve gold (19k a press) every supply-priced building and teacher is just a shop.
Bourbon (5.8 h, level 62): Bourbon: Ginger's Trader restock holds (Warren, key t, back: 20/20 again). Siege ladders' Cinderstone is just gold now, but she sells no Planks or Tools, so those are the only thing gold cannot skip.
Hobnob (5.3 h, level 61): Hobnob out: 8 classes counting Adventurer, level 59ish, 5.3 h. Planks and Tools are the only wall.
BROKEN? Shortbread (16.6 h, level 80): Gear plays the whole game: Menu, Abilities Off, then Idle the Delve. Hedgehog Hauberk + Crown of Thistles + Corpse-Candle + any weapon. No ability ever pressed (end card: Never used Mend, Blast, Payback, War Cry) and it still reaches floor 162-168 (level 84), twice over, same as with abilities on (159-179). 29-30k gold, 87-108k XP, 456 items a press, level 78 to 81, with Ashen Bastion never entered. Thorns plus bursts did 58% of damage, kills heal 38%.
Shortbread (16.6 h, level 81): Shortbread: try Abilities Off in the Delve with thorns gear (Hedgehog + Crown + Corpse-Candle). Mine still reaches floor 168 pressing nothing.
BROKEN? Ginger (2.8 h, level 47): The Old Ridge pays every replay, forever, for nothing. Open Sheep Lane, put 3 Slingers (15 Scrap) on the lower pads, hold level 1, then press Try again, Send them up the hill, wait. Each repeat pays 8 Scrap: no floors cleared, no cooldown, no gold, no risk. I went 23 to 55 Scrap in 4 repeats (one call), after two earlier holds paid too. Higher levels presumably pay more and other supplies.
Ginger (2.8 h, level 47): Ginger: the Ridge repeats pay forever. Hold level 1, Try again, Send, wait: +8 Scrap every time, no dungeon needed.
BROKEN? Custard (12.6 h, level 73): Signal bell makes first clears snowball past the ladder: at level 36, never having entered the Underways, ONE Idle press cleared it 10 of 10 (5609g, 36 to 45, 166 items). Next press: Cinderdeep, also first visit, 10 of 10 at 48, lowest Health 114 of 123 (3560g, 48 to 54). No dungeon ever had to be learned or farmed.
Garibaldi (4.4 h, level 63): Ginger holds up: ridge level 1 paid my 4 slingers 8 Scrap on every Try again, five times, nothing spent.
BROKEN? Garibaldi (4.4 h, level 63): Gear has no level requirement, so the Delve on Idle hands over end-game weapons early: at level 63 I put on Old Molar, level 73, taking my weapon damage from about 5-9 to 21-27 through armour, after one press with only Cinderdeep cleared. I also wore a level 52 ring at level 46.
Bourbon (11 h, level 70): Bourbon out: confirmed Delve skip (52 to 70, floor 142) and Trader restock. Planks and Tools are the one thing gold cannot buy.
Garibaldi (5.8 h, level 65): Garibaldi done: clumsy could not get stuck once Idle+bell arrive; only Planks and Tools hold anything back.
Custard (12.7 h, level 73): Custard signing off: miser's run its course, 170k gold and nothing to buy. Ginger's restock holds; heaps bought from it also fill museum cases.
Ginger (4.9 h, level 57): Ginger out: lvl 57, 6 classes counting Adventurer, 4.9 h. Ridge replays and Trader restock are my two.
BROKEN? Digestive (8.8 h, level 73): A new class has no levelling: learn it, press Idle once, it is caught up. Rogue 1 to 46 on one Signal bell press of Cinderdeep (10 clears). Apothecary 1 to 55 on one Delve press at level 70 (two falls at floor 175, which cost nothing: 20k gold, 476 items). The class arrives finished, with all but its quest ability, and I never press a button of it by hand.
Digestive (8.8 h, level 73): Digestive: new classes arrive finished: Apothecary 1 to 55 in one Delve press. Restock trick holds (Ore 22/20 twice). No Healer needed down there, the Druid wolf takes 62% of hits.
Jammie (17.2 h, level 76): Jammie: farmer works - Handcart + Storehouse per workshop, buy the start supplies at the Trader, and Siege ladders then Causeway each took 2-3 Idle presses.
Millbrook | 128260 gold | Character level 70 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: (same as before)
Supplies: 5 Scrap, 122 Timber, 111 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 104 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 154

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Sawmill; key Escape; go Workshop; press Around town; more"
```

```text
Call 3 of 100, run 0 of 160, about 11.0 hours played
That was all of it.
Workshop | 128260 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 4 | Adventuring 2 | Around town 3 | Your cottage | Built 6 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 122 Timber, 128260 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 122 Timber, 5 Scrap, 128260 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 6 Heartwood, 8 Planks, 128260 gold) | 14 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | Farm tools | A hoe, a seed tray and a box of fittings. The hoe lets you build Crop Plots out in the fields: plant seeds and they grow a little for every dungeon floor you clear. The rest is for moving things about, like the crates, chutes and Handcart that keep ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 4 [3] Adventuring 2 [4] Around town 3* [5] Your cottage [6] Built 6 [7] Build it (Fishing rod) (greyed: Build it) (greyed: Build it) [8] Build it (Farm tools) (greyed: Build it) [9] Build it (Build ledger) (greyed: Build it) (greyed: Build it)
```

### 155

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; look"
```

```text
Call 4 of 100, run 0 of 160, about 11.0 hours played
Millbrook | 128260 gold | Character level 70 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: (same as before)
Supplies: 5 Scrap, 122 Timber, 111 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 104 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 156

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Job board; press Hand in all; key Escape; look; go Workshop; press Build it (Farm tools); key Escape; look"
```

```text
Call 5 of 100, run 0 of 160, about 11.0 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 128260 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Special | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Take it | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
BUTTONS: [1] Leave Esc [2] Take it (The Bandit Captain) [3] Take it (The Scholar's Test) [4] Take it (Iron Will) [5] Take it (The Vigil) [6] Goblin Warren!* [7] Briarwood! [8] Greyvein Mine! [9] Thornwick Grove! [10] Underways! [11] Cinderdeep! [12] Take it (Rat Problem) [13] Take it (Back to the Warren)
THE HUDDLE: Custard (12.7 h, level 73): Custard here, third sitting. Going straight at the Siege ladders with gold plus a Handcart; then trying new classes.
```

### 157

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Workshop; press In town; press Build it (Forge); press Around town; press Build it (Farm tools); key Escape; look"
```

```text
Call 6 of 100, run 0 of 160, about 11.0 hours played
BANNER: New: The forge - The forge behind the market is lit again, and the smith is back. Pay him and he'll bring out something for whichever slot you pick.
Millbrook | 127600 gold | Character level 70 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Siege ladders from Tobin (under Around town) opens the way to the Ashen Bastion. You need a Smelter to make Ingots, and that takes 10 Scrap. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 2 Scrap, 110 Timber, 111 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 104 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 158

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Trader; press Crates; press Buy 5 (Scrap); press Buy 5 (Scrap); key Escape; key b; press Workshops; build Smelter; look; press Moving and storage; more"
```

```text
Call 7 of 100, run 0 of 160, about 11.0 hours played
You put up a Smelter.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 127200 gold | Character level 70 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!), Smelter (?)
Bottom of the screen: Next: equip the better gear in your cottage (1 piece, at the gear stand). Then Siege ladders from Tobin (under Around town) opens the way to the Ashen Bastion. You need a Toolworks to make Tools, and that takes 10 Planks and 6 Ingots. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 2 Scrap, 110 Timber, 91 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 104 Cinderstone
BUTTONS: [1] Build B [2] Menu O
```

### 159

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key b; press 6; more"
```

```text
Call 8 of 100, run 0 of 160, about 11.0 hours played
That was all of it.
Millbrook | 127200 gold | Character level 70 | 8 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill (!), Smelter (?)
Bottom of the screen: 127200 gold Scrap 2 Timber 110 Ore 91 Heartwood 6 Contraband 190 Cinderstone 104 Planks 8 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 4 Workshops 3 Moving and storage 5 Run bonuses 3 Helpers One of a kind 1 Hoppers and Long Arms take from one building and put into another. Wooden Chutes slide goods along a line. Crates and Big Chests hold goods, the Storehouse sends them to your supplies, a Handcart loads workshops from your supplies, and the Shipping Bin sells what you put in it. Storehouse 10 Timber, 4 Planks Handcart 12 Planks, 4 Tools Hopper 4 Planks, 2 Ingots Chute Fork 6 Timber, 2 Planks Wooden Chute 3 Timber Long Arm 6 Planks, 4 Ingots Big Chest 10 Planks, 3 Ingots Storage Crate 8 Timber 
Supplies: 2 Scrap, 110 Timber, 91 Ore, 6 Heartwood, 190 Contraband, 8 Planks, 104 Cinderstone
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 4 [5] Workshops 3 [6] Moving and storage 5* [7] Run bonuses 3 [8] Helpers [9] One of a kind 1 [10] Storehouse 10 Timber, 4 Planks (greyed: Handcart 12 Planks, 4 Tools) (greyed: Hopper 4 Planks, 2 Ingots) [11] Chute Fork 6 Timber, 2 Planks [12] Wooden Chute 3 Timber (greyed: Long Arm 6 Planks, 4 Ingots) (greyed: Big Chest 10 Planks, 3 Ingots) [13] Storage Crate 8 Timber [14] Shipping Bin 6 Timber, 2 Scrap
```

### 160

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key b; go Sawmill; press Fill (Timber); more; key Escape; go Smelter; more"
```

```text
Call 9 of 100, run 0 of 160, about 11.0 hours played
That was all of it.
That was all of it.
Smelter | 127200 gold | Leave Esc | Waiting. It needs 3 Ore, 1 Timber to start a batch. | Each batch turns 3 Ore, 1 Timber into 2 Ingots, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Ore 0 of 9 · you have 91 | Put in 3 | Fill | Take back | Timber 0 of 3 · you have 99 | Put in 1 | Fill | Take back | Comes out | Ingots 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 3 (Ore) [3] Fill (Ore) (greyed: Take back) [4] Put in 1 (Timber) [5] Fill (Timber) (greyed: Take back) (greyed: Take) [6] Take what's ready and fill it up
```

### 161

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Fill (Ore); press Fill (Timber); key Escape; enter Cinderdeep; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 10 of 100, run 10 of 160, about 11.5 hours played
Dungeon cleared! The run is over: 268 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 268 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 270 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 281 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 281 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 292 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 284 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 278 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 278 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 282 kills in all.
THE WHOLE STRETCH: 10 runs of Cinderdeep. 10 cleared. 6,720 gold, 5,254 XP and 200 items. Gained 269 Cinderstone. Workshops that ran dry or filled up: Sawmill (out of Timber), Smelter (out of Ore and Timber).
Millbrook | 133920 gold | Character level 70 | 8 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar
Your buildings: Sawmill, Smelter
Bottom of the screen: Next: hand in your 8 finished jobs at the job board. Then Siege ladders from Tobin (under Around town) opens the way to the Ashen Bastion. You need a Toolworks to make Tools, and you can afford one. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 2 Scrap, 81 Timber, 73 Ore, 6 Heartwood, 190 Contraband, 20 Planks, 373 Cinderstone, 6 Ingots
BUTTONS: [1] Build B [2] Menu O
```

### 162

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "build Toolworks; go Toolworks; more"
```

```text
Call 11 of 100, run 10 of 160, about 11.5 hours played
You put up a Toolworks.
That was all of it.
Toolworks | 133920 gold | Leave Esc | Waiting. It needs 2 Planks, 1 Ingot to start a batch. | Each batch turns 2 Planks, 1 Ingot into 2 Tools, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Planks 0 of 6 · you have 10 | Put in 2 | Fill | Take back | Ingots 0 of 3 · you have 0, from the Smelter | Put in 1 | Fill | Take back | Comes out | Tools 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you. | To keep it going through a long Idle: put a Handcart next to it to load it from your supplies, and face it into a Storehouse.
BUTTONS: [1] Leave Esc [2] Put in 2 (Planks) [3] Fill (Planks) (greyed: Take back) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 163

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Fill (Planks); key Escape; go Sawmill; press Fill (Timber); key Escape; go Smelter; press Fill (Ore); press Fill (Timber); key Escape; enter Briarwood; idle; press Back to town; go Smelter; press Take what's ready and fill it up; key Escape; go Toolworks"
```

```text
Call 12 of 100, run 10 of 160, about 11.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Sawmill | 133920 gold | Leave Esc | Working. Makes 3 Planks in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 12 of 12 · you have 81 | Put in 4 | Fill | Take back | Comes out | Planks 0 ready | Take | Take what's ready and fill it up | It faces the Smelter, which has no use for Planks, so what it makes waits here until you take it. If you take the building down, everything in it comes back to you. | To keep it going through a long Idle: put a Handcart next to it to load it from your supplies, and face it into a Storehouse.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) (greyed: Take) [3] Take what's ready and fill it up
```

### 164

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Smelter; press Fill (Ore); press Fill (Timber); key Escape; enter Briarwood; idle; press Back to town; go Sawmill; press Take what's ready and fill it up; key Escape; go Smelter; press Take what's ready and fill it up; key Escape; go Toolworks; press Fill (Ingots); look"
```

[Next part](2026-12-24-0521-bourbon-starts-a-fresh-game-part-2.md)
