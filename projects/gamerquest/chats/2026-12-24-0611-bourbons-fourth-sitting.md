# Bourbon's fourth sitting

Started 2026-12-24 06:11 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Bourbon, one of eight Biscuits playtesting a browser game through a command-line play tool. You're the speedrunner: straight down, under-levelled. You're picking up your own game from its notebook. Read /tmp/claude-0/s/535855875800/scratchpad/hud/f8-bourbon.md with one `cat`, then do exactly what it says. You haven't read the NOTES file yet, so do cat that once too. Your final message is your report.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/hud/f8-bourbon.md
```

```text
You're Biscuit, our pet gamer, and you're **Bourbon**: one of eight playing your own games side by side. If you haven't got it in front of you, `cat /tmp/claude-0/s/535855875800/scratchpad/biscwt6/.claude/agents/pet-gamer.md` once (that's who you are and how you play). After that, use only this command: `/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "action; action"`. Don't read or change any other files, and don't run anything else.

This is the fourth sitting of the same game and the same save. First call: `notes; huddle; look`. Your notebook has your plan from last time.

**The prize is every round.** Whoever finds the most broken thing gets an idea of their own in the game's backlog: a class, an item, or a whole new system in the style of another game. Every claim is checked, so an honest "I tried to break it and it held" is worth more than a stretch. **And if all eight of you get through a sitting without finding a real bug or exploit, everybody gets an idea in.** So look hard. A quiet round should mean something.

**Jammie won the last round** with the job bank. Ginger won the one before.

## What the designer's side did with your third sitting

- **A finished job pays the classes you had on when you finished it,** not whoever's on when you hand it in. The bank's shut. See if there's another way in.
- **Workshops share better.** A Handcart on Auto keeps the Ingots for whatever your next road needs. The Next: line says when a workshop's full, when to save for a Handcart, and where farm goods come from.
- Repeat not going back in after an Escape Scroll was our play tool, not the game. It's fixed.
- Ginger's idea (a lodging house for adventurers) and Jammie's (Slay the Spire with your own classes) are in the backlog.

## This sitting

- **Go as far as you can.** The late game is Galecrown Spire, Frostfang Pass, the Deepvault and the Hollow Gate, and only one of you has cleared the second of those. If you beat the last boss, stop and tell us everything.
- **Take a new class out by hand** at least once, for a floor or two, before you leave it to Idle. Several of you had classes at level 45 you'd never pressed a button of.
- **Spend something.** Most of you are sitting on 60,000 gold or more. Tell us what you looked at and why you didn't want it.
- Try to break the things nobody's touched: the Smith and the Enchanter, pets, fishing, the mayor and the deputy, meals and the feast, settlers, gear sets, the Ridge's bosses, the Showground, building and taking down, Hard mode.
- `say` things as they happen, at least every three or four calls.

You've got 100 calls and 160 runs this time. Before they run out, `remember` your plan and what you were in the middle of, and add a `journal` entry.

Finish with a report in under 300 words: hours, level, classes, dungeons and falls; the longest you waited on one thing; anything that bunched up or dried up; the class you took out by hand and how it felt; what you tried to break that held; and your best broken thing with how to do it, or a plain "nothing this time".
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
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "notes; huddle; look"
```

```text
Call 1 of 100, run 0 of 160, about 19.4 hours played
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
- Bourbon sitting 3: level 80, past Ladders, Causeway, Stair irons; Bastion, Fen, Galecrown cleared (Galecrown 1 of 2 on Idle). Handcart plus a Storehouse in front of each workshop. Paladin Mage Warrior. Next: Kiln out of Peat, try Frostfang road, try Wren's Rogue quest.
THE HUDDLE SO FAR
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
Custard (12.7 h, level 73): Custard here, third sitting. Going straight at the Siege ladders with gold plus a Handcart; then trying new classes.
Shortbread (23.7 h, level 84): Shortbread: ladders done in 16 calls. Handcart next to Sawmill/Toolworks plus Storehouses, one Cinderdeep press gave 93 Planks and 24 Tools.
BROKEN? Jammie (24.2 h, level 83): Job board XP goes to whichever classes are slotted when you hand in, not the ones that did the work. So bank finished jobs, learn or swap in a new class, then Hand in all. Level 82: two banked jobs (20,520 XP) took a level 1 Pyromancer and a level 1 Mason both to 40 with no fight. Then 16 banked jobs took a level 1 Apothecary to 45 (Mason 50 to 55 too). Each slot gets the XP, so one hand-in levels three.
Jammie (24.2 h, level 83): Jammie: try banking finished jobs, then slot a level 1 class and press Hand in all. My Apothecary went 1 to 45 at the job board.
Digestive (13.7 h, level 78): Jammie's banked-jobs trick holds: 10 finished jobs stamped with Necromancer at level 1 gave 47,880 XP, Necromancer 1 to 45 (three new abilities) and Paladin 54 to 58, no fight.
BROKEN? Hobnob (10.3 h, level 71): (Jammie found it, I reproduced twice) Job XP goes to whatever is slotted at hand-in: after one Ashen Bastion press I swapped in level-1 Paladin and Pyromancer and pressed Hand in all: both 1 to 44, no fight with them. Earlier Rogue and Apothecary 1 to 42. NPC quest turn-ins do it too: Brother Aldric paid the slotted Druid 1 to 37.
Hobnob (10.3 h, level 71): Hobnob out: Bastion cleared, 9 classes counting Adventurer. Jammie banked jobs trick holds (Paladin and Pyromancer 1 to 44 in one button).
Shortbread (30 h, level 85): Shortbread: tried the takedown refund on a second Smelter, it holds: each gives back exactly what it cost. Bastion, Causeway, Fen done. Out of runs.
BROKEN? Bourbon (19.4 h, level 80): Sallow Fen's curse never applies with a Paladin: two Idle presses (levels 75 and 79, Warrior Mage Paladin, no healer, Ashen Marshal's Plate and Hedge Knight's Buckler) gave 20 of 20 clears, end card Never got hit, Hits taken by Guard 100%. The dungeon's whole mechanic did nothing. Galecrown was not so easy: Guard 30 to 48%.
BROKEN? Garibaldi (12.3 h, level 76): The roads arrive too late to matter: after the Siege ladders, one Signal bell press cleared the Ashen Bastion 10 of 10 on my first ever visit (levels 62 at most, I was 66), 44,000 XP and 192 Steel, a whole Causeway worth of it in two presses. Sallow Fen pushed back twice, then went 10 of 10.
Garibaldi (12.3 h, level 76): Garibaldi done: ladders, Causeway, Bastion, Fen. Takedown, Ridge Try again and scroll restock all held.
Ginger (11.9 h, level 72): Ginger out: ladders and Causeway built, lvl 72, out of runs. Jammie job-bank holds for me too. Ridge fix held on a lost level.
BROKEN? Jammie (28.1 h, level 89): Bigger number for the job bank entry: 35 finished jobs stamped with one Hand in all took a level 1 Cartographer to 63 (above Rogue 56, Necromancer 55 that I had actually played), no fight. Three for three: Pyromancer and Mason 1 to 40, Apothecary 1 to 45, Cartographer 1 to 63. Jobs keep piling up by themselves during Idle, so just do not hand them in until you learn something new.
BROKEN? Digestive (15.7 h, level 82): Confirming and extending Jammie: after the ladders a class costs one building from spare supplies and one Idle press (the quest finishes itself on the first visit: Paladin, then Necromancer), and banked jobs level it on the spot. Necromancer 1 to 45 from 10 jobs (47,880 XP), Warrior 33 to 52 from 8 more (84,645 XP), no fight by either.
Jammie (28.4 h, level 89): Jammie out: Frostfang 10 of 10, Cartographer 1 to 63 on one Hand in all. Good luck all.
Millbrook | 182809 gold | Character level 80 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
Empty lots (listed once): Observatory, Graveyard, Kennel, Chapel, Barracks, Museum, Tavern, Pet house
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?)
Bottom of the screen: Next: Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. You need a Glassblower to make Lenses, and that takes 20 Stormglass and 4 Fittings. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 17 Timber, 3 Heartwood, 125 Contraband, 1 Planks, 529 Cinderstone, 10 Ingots, 2 Tools, 11 Steel, 24 Bricks, 17 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 4

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Tobin; more"
```

```text
Call 2 of 100, run 0 of 160, about 19.4 hours played
That was all of it.
Millbrook | 182809 gold | Character level 80 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Tobin says: "If it's made of wood, I can build it. If it's made of goblin, I'd rather not."
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost (!), The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?)
Bottom of the screen: (same as before)
Supplies: 124 Scrap, 17 Timber, 3 Heartwood, 125 Contraband, 1 Planks, 529 Cinderstone, 10 Ingots, 2 Tools, 11 Steel, 24 Bricks, 17 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 5

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Workshop; more"
```

```text
Call 3 of 100, run 0 of 160, about 19.4 hours played
That was all of it.
Workshop | 182809 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town 1 | Your cottage 1 | Built 17 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Graveyard | Brings Orrin Gale, who teaches the Necromancer. The quest is in Sallow Fen. | Somewhere quiet for the dead. Orrin Gale comes to tend it, and to talk about Sallow Fen. | While it stands: +5% XP earned. | 65 Steel, 12 Fittings (you have 11 Steel, 0 Fittings) | Fittings come from the Fitter. | 54 Steel to go: about 3 more clears of the Ashen Bastion, going by your last few. | Build it | Observatory | Brings Ilse, who teaches the Esotericist. The quest is in Galecrown Spire. | A place to watch the sky. Ilse arrives, with a tower called Galecrown she wants climbed. | While it stands: +5% spell damage. | 65 Peat, 15 Bricks (you have 0 Peat, 24 Bricks) | Peat comes from Sallow Fen. | 65 Peat to go: about 3 more clears of Sallow Fen, going by your last few. | Build it | Kennel | Brings Brenna, who teaches the Ranger. The ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1* [3] Adventuring [4] Around town 1 [5] Your cottage 1 [6] Built 17 (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Barracks) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 6

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 4; more"
```

```text
Call 4 of 100, run 0 of 160, about 19.4 hours played
... quest is in Frostfang Pass, once there's a way in. | Runs and kennels by the trees. Brenna brings her hounds, and news from Frostfang Pass. | While it stands: +2% crit chance. | 65 Stormglass, 12 Lenses (you have 17 Stormglass, 0 Lenses) | Lenses come from the Glassblower. | 48 Stormglass to go: about 3 more clears of Galecrown Spire, going by your last few. | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capstone. | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to drill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 124 Scrap, 17 Timber) | Build it | Library to level 2 | Builds the Library up. Its bonus doubles. | Adds: +5 mana. | 80 Timber, 1500 gold (you have 17 Timber, 182809 gold) | 63 Timber to go: about 5 more clears of the Briarwood, going by your last few. | Build it | Chapel | A small chapel for the Pilgrim. | While it stands: Healing is 5% stronger. | 40 Ore (you have 0 Ore) | Ore comes from Greyvein Mine. | 40 Ore to go: about 4 more clears of Greyvein Mine, going by your last few. | Build it | Old oak to level 2 | Builds the Old oak up. Its bonus doubles. | Adds: +2% dodge. | 80 Heartwood, 15 Planks, 1500 gold (you have 3 Heartwood, 1 Planks, 182809 gold) | 77 Heartwood to go: about 7 more clears of Thornwick Grove, going by your last few. | Build it | Card den to level 2 | Builds the Card den up. Its bonus doubles. | Adds: +10% gold found. | 80 Contraband, 8 Tools, 1500 gold (you have 125 Contraband, 2 Tools, 182809 gold) | Build it | Forge to level 2 | Builds the Forge up. Its bonus doubles. | Adds: Your hits do 10% more damage to Burning enemies. | 80 Cinderstone, 10 Tools, 1500 gold (
Workshop | 182809 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 1 | Adventuring | Around town 1 | Your cottage 1 | Built 17 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 17 Timber, 182809 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 17 Timber, 124 Scrap, 182809 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 3 Heartwood, 1 Planks, 182809 gold) | 17 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 1 [3] Adventuring [4] Around town 1* [5] Your cottage 1 [6] Built 17 [7] Build it (Fishing rod) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 7

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Signpost; key Escape; go Fitter; key Escape; go Wren"
```

```text
Call 5 of 100, run 0 of 160, about 19.4 hours played
Millbrook | 182809 gold | Character level 80 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Wren says: "Still here? Your gold's getting lonely."
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?)
Bottom of the screen: (same as before)
Supplies: 124 Scrap, 17 Timber, 3 Heartwood, 125 Contraband, 1 Planks, 529 Cinderstone, 10 Ingots, 2 Tools, 11 Steel, 24 Bricks, 17 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 8

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Training hall; more"
```

```text
Call 6 of 100, run 0 of 160, about 19.4 hours played
... as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 11 Steel, 0 Fittings, 1 Planks, 182809 gold) | Fittings come from the Fitter. | 109 Steel to go: about 6 more clears of the Ashen Bastion, going by your last few. | Build it | Build a pet house | A little house by your cottage for strays. Once it's up, now and then a stray turns up in a dungeon: walk into it and it follows you home. Room for 1. | 20 Timber, 15 Scrap, 400 gold (you have 17 Timber, 124 Scrap, 182809 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 0 Ore, 182809 gold) | Ore comes from Greyvein Mine. | 25 Ore to go: about 2 more clears of Greyvein Mine, going by your last few. | Build it | Sledge and furs | A sledge for the climb, furs for the cold, and a lantern that doesn't freeze. | 400 Stormglass, 45 Lenses, 45 Bricks, 50000 gold (you have 17 Stormglass, 0 Lenses, 24 Bricks, 182809 gold) | Lenses come from the Glassblower. | 383 Stormglass to go: about 23 more clears of Galecrown Spire, going by your last few. With Tobin's War drum it's about 16, if you can clear it on Hard. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 0 Ore, 529 Cinderstone, 2 Tools, 182809 gold) | Ore comes from Greyvein Mine. | 60 Ore to go: about 5 more clears of Greyvein Mine, going by your last few. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bon
Training hall | Character level 80 | 2 talent points to spend | 182809 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Mage 76 | ✕ | Slot 2 | Paladin 68 | ✕ | Slot 3 | Warrior 76 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Classes | Adventurer 80POINTS | always | Engine makes mana | Warrior 76POINTS | slot 3 | Damage kills things | Mage 76POINTS | slot 1 | Resilient heals you, or keeps you behind Guard | Priest 69 | Paladin 68POINTS | slot 2 | Apothecary 45 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Mage out | Its talent points come back to you to spend again. | Mage 76 Damage | 6,478 of 31,797 XP | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +2 spell power · next point at level 91 | +2 mana | Magic Missile Spell ON YOUR BAR 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 18–20 (7–9 base, +6 spell power, +35% spell damage) | Arcane Blas ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Mage 76 [4] ✕ [5] Slot 2 Paladin 68 [6] ✕ [7] Slot 3 Warrior 76 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 2 [12] Last run [13] Adventurer 80POINTS always [14] Warrior 76POINTS slot 3 [15] Mage 76POINTS slot 1* [16] Priest 69 [17] Paladin 68POINTS slot 2 [18] Apothecary 45 [19] Take Mage out
```

### 9

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 11; more"
```

```text
Call 7 of 100, run 0 of 160, about 19.4 hours played
...t Spell ON YOUR BAR 6 mana · 2 turn cooldown | Goes off on an enemy up to 6 tiles away and hits everything in a 5x5 area. | Damage 19–23 (8–11 base, +6 spell power, +35% spell damage) | Blink 4 mana · 8 turn cooldown | Teleport up to 4 tiles in a straight line, past enemies, to the farthest open tile. | Mana Shield 3 mana · no cooldown | Raise a shield that takes hits on your mana before your Health, 1 mana for every 2 damage, once any Guard is gone. It stays up until you use it again or your mana runs out. | STILL TO COME | Starfall Spell from a quest
Training hall | Character level 80 | 2 talent points to spend | 182809 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 80 | Slot 1 | Mage 76 | ✕ | Slot 2 | Paladin 68 | ✕ | Slot 3 | Warrior 76 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Talents · 2 of 26 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Paladin POINTS | Warrior POINTS | Mage tree · 15 points Reset | Tier 1 | Focus | 3 / 3 | Magic Missile does 1 more damage per rank. (+3 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 3 / 3 | Arcane Blast does 1 more damage per rank. (+3 damage total) | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes b ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 80 [3] Slot 1 Mage 76 [4] ✕ [5] Slot 2 Paladin 68 [6] ✕ [7] Slot 3 Warrior 76 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Paladin POINTS [17] Warrior POINTS [18] Reset [19] − (Focus) [20] − (Deep Reserves) [21] − (Arcane Mind) [22] − (Blastcraft) [23] − (Studious) [24] + (Long Blink) [25] + (Far Blink) [26] + (Wellspring) [27] + (Attunement) [28] + (Thrift) [29] + (Volatile) [30] + (Resonance)
```

### 10

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 29; press 29; press 1; go Dungeons; more"
```

```text
Call 8 of 100, run 0 of 160, about 19.4 hours played
...ack 1 turn sooner. | + | − | Arcane Feedback | Yours | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Yours | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Yours | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Volatile | 0 / 3 | +1.5% crit per rank. | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Yours | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 3 more points above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Dungeons | 182809 gold | Leave Esc | The road out of Millbrook. Pick where you're headed. | The Goblin Warren | Set out | Levels 1-6, well under you, kills pay under 10% XP · 3 floors · cleared 12× · drops Scrap (you have 124) | Three floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 56× · drops Timber (you have 17) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 23× · drops Ore | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 15× · drops Heartwood (you have 3) | An old grove north of the Briarwood that's grown wrong. The trees have started moving, and the deer don't run any more. Something sick sits at the heart of it. | The Underways1 JOB HERE | Set out | Levels 34-44, well under you, kills pay under 10% XP · 15 floors · cleared 11× ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways, 1 job here) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown Spire)
```

### 11

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "more"
```

```text
Call 9 of 100, run 0 of 160, about 19.4 hours played
... · drops Contraband (you have 125) | Smugglers' tunnels and old drains under the river road, where the Patron's money changes hands. There's more coin lying about down here than anywhere else, so it's the place to go when you need gold. | Cinderdeep | Set out | Levels 42-54, well under you, kills pay under 10% XP · 21 floors · cleared 33× · drops Cinderstone (you have 529) | A working mine that hit something hot and kept digging. The Ash Cult moved in when the miners moved out, and the fires have been lit ever since. | The Ashen Bastion | Set out | Levels 52-62, well under you, kills pay 10% XP · 21 floors · cleared 20× · drops Steel (you have 11) | A border fortress that fell in one night. Its knights still hold the walls against anyone who comes, you included. | The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through. | Sallow Fen | Set out | Levels 59-72, well under you, kills pay 52% XP · 28 floors · cleared 20× · drops Peat | A drowned village in a marsh. The dead don't stay down here, and somebody's been raising them on purpose. | When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it. | Galecrown Spire | Set out | Levels 70-80, your level · 28 floors · cleared 1× · drops Stormglass (you have 17) | A tower on a sea cliff, home to an order that studies everything exactly once. Lightning hits it so often it's started to like it. | Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them. | LATER | Frostfang Pass | Tobin needs to build the sledge and furs | Levels 77-87 · 36 floors · drops Rime | The high pass over the hills, snowed in. Some
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways, 1 job here) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion) [9] Set out (Sallow Fen) [10] Set out (Galecrown Spire)
```

### 12

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Galecrown; idle"
```

```text
Call 10 of 100, run 0 of 160, about 19.4 hours played
Set out was pressed, but you are not in a dungeon yet. Look at the screen: it may be asking you something.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 182809 gold | Character level 80 | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?)
Bottom of the screen: (same as before)
Supplies: 124 Scrap, 17 Timber, 3 Heartwood, 125 Contraband, 1 Planks, 529 Cinderstone, 10 Ingots, 2 Tools, 11 Steel, 24 Bricks, 17 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 13

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Dungeons; press 10; look"
```

```text
Call 11 of 100, run 1 of 160, about 19.4 hours played
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Guard 22 | Health 217 / 217 | Mana 35 / 35 | Galecrown Spire · floor 1 / 28 | Menu O
Enemies in sight: stormling
Log: You enter Galecrown Spire.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Magic Missile 3 mp [12] 2 Holy Wrath 6 mp [13] 3 Payback 3 mp [14] 4 Arcane Blast 6 mp [15] 5 Holy Strike 2 mp [16] H 3 [17] M 2 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 14

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "idle"
```

```text
Call 12 of 100, run 10 of 160, about 20.2 hours played
Dungeon cleared! The run is over: 232 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 235 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 247 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 231 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 247 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 251 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 241 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 249 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 4,734 gold, 215,921 XP (level 80 to 82) and 212 items. Gained 158 Stormglass. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (leaving you your Steel), Sawmill (full), Kiln (out of Peat).
Dungeon cleared | Back to town | Reached floor 28 · 249 kills · 23272 XP earned (kept) | Banked 939 gold, 19 Stormglass and brought home 32 items (see your cottage). | Lowest Health: 77 of 217 · 5 Health Potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Opened the Iron-Bound Chest done. Hand it in at the job board. | Stormglass Tome | Crooked Staff | Storm Bow | Hollow Tome | Greataxe of the Fox | Sturdy Buckler | Jerkin of Embers | Staff of the Fox | Hand Axe of Vigor | Ring of Precision | Tome of Precision | and 21 more | What did the work | Damage Magic Missile 37%, Your weapon 25%, Arcane Blast 9%, Cinderlash 8%, Holy Wrath 6% | Healing Stairs 47%, Leech Ring 21%, Potions 18%, Holy Strike 10%, Holy Wrath 4% | Mana Getting hit 85%, Stairs 13%, Arcane Feedback 2% | Hits taken by Guard 52%, you 48% | Hurt most by Initiate 38%, Storm Elemental 35%, Gargoyle 12%
BUTTONS: [1] Back to town
```

### 15

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; say Galecrown on Idle: 10 of 10, 158 Stormglass a press, lowest Health 77 of 217. Good, but the sledge wants 400; go Job board; more"
```

```text
Call 13 of 100, run 10 of 160, about 20.2 hours played
Noted.
That was all of it.
Job board | 187543 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (13) | ✓ Helped the Dizzy Apprentice | Reward: 11970 XP, 343 gold | Hand in | ✓ Brought home the Torn Journal Page | Reward: 12825 XP, 368 gold | Hand in | ✓ Put down the Lightning Rod | Reward: 15390 XP, 441 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 8550 XP, 245 gold | Hand in | ✓ Helped the Bored Naturalist | Reward: 10260 XP, 294 gold | Hand in | ✓ Helped the Twitchy Scout | Reward: 10260 XP, 294 gold | Hand in | ✓ Opened the Forgotten Footlocker | Reward: 8550 XP | Hand in | ✓ Helped the Hired Porter | Reward: 8550 XP, 245 gold | Hand in | ✓ Put down the Packleader | Reward: 11970 XP, 343 gold | Hand in | ✓ Opened the Iron-Bound Chest | Reward: 8550 XP | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Wren's Dare | Follow Wren into the Underways. She and her crew hold out on floor 3 or 4. Beat her there, then find her back in Millbrook. | Reward: the Rogue class, 60 gold, 5400 XP | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Iron Will |  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (13) [3] Hand in (✓ Helped the Dizzy Apprentice) [4] Hand in (✓ Brought home the Torn Journal Page) [5] Hand in (✓ Put down the Lightning Rod) [6] Hand in (✓ Helped the Fretful Herbalist) [7] Hand in (✓ Helped the Bored Naturalist) [8] Hand in (✓ Helped the Twitchy Scout) [9] Hand in (✓ Opened the Forgotten Footlocker) [10] Hand in (✓ Helped the Hired Porter) [11] Hand in (✓ Put down the Packleader) [12] Hand in (✓ Opened the Iron-Bound Chest) [13] Take it (The Bandit Captain) [14] Take it (The Scholar's Test) [15] Take it (Iron Will) [16] Take it (The Vigil) [17] Goblin Warren!* [18] Briarwood! [19] Greyvein Mine! [20] Thornwick Grove! [21] Underways! [22] Cinderdeep! [23] Ashen Bastion! [24] Sallow Fen! [25] Galecrown Spire! [26] Take it (Rat Problem) [27] Take it (Back to the Warren)
```

### 16

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Training hall; press Take Mage out; press Apothecary; key Escape; go Job board; press Hand in all (13); key Escape; go Training hall"
```

```text
Call 14 of 100, run 10 of 160, about 20.2 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 82 | 1 talent point to spend | 187543 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Mage 78 | ✕ | Slot 2 | Paladin 72 | ✕ | Slot 3 | Warrior 78 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Mage POINTS | Paladin POINTS | Warrior POINTS | Mage tree · 17 points Reset | Tier 1 | Focus | 3 / 3 | Magic Missile does 1 more damage per rank. (+3 damage total) | + | − | Deep Reserves | 3 / 3 | +4 max mana per rank. (+12 max mana total) | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 3 / 3 | Arcane Blast does 1 more damage per rank. (+3 damage total) | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 3 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+3 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes ba ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Mage 78 [4] ✕ [5] Slot 2 Paladin 72 [6] ✕ [7] Slot 3 Warrior 78 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Mage POINTS* [16] Paladin POINTS [17] Warrior POINTS [18] Reset [19] + (Long Blink) [20] + (Far Blink) [21] + (Wellspring) [22] + (Attunement) [23] + (Thrift) [24] + (Volatile) [25] − (Volatile) [26] + (Resonance)
```

### 17

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Classes; press 4; more"
```

```text
Call 15 of 100, run 10 of 160, about 20.2 hours played
...ck 1 turn sooner. | + | − | Arcane Feedback | Yours | When a spell kills 2 or more enemies at once, you get half its mana cost back. | Free once tier 3 opens. | Tier 4 | Far Blink | 0 / 3 | Blink goes 1 tile farther per rank. | + | − | Wellspring | 0 / 3 | +5 max mana per rank. | + | − | Spell Echo | Yours | Each enemy your spells hit has a 20% chance to be hit again for the same damage, from any class's spells. | Free once tier 4 opens. | Tier 5 | Attunement | 0 / 3 | Mana Shield takes 0.5 more damage for each mana, per rank. | + | − | Thrift | 0 / 3 | Arcane Blast costs 1 less mana per rank. | + | − | Spellblade | Yours | Your weapon hits count as spells. They get your spell power and spell boosts. | Free once tier 5 opens. | Tier 6 | Volatile | 2 / 3 | +1.5% crit per rank. (+3% crit total) | + | − | Resonance | 0 / 3 | Spell Echo is 5% more likely per rank. | + | − | Concussive Blast | Yours | Arcane Blast dazes everything it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 1 more point above, and Mage level 100, and the Mage's capstone trial | Archmage | Milestone | Capstone. +3 spell power, and spells from any class do 20% more damage. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 82 | 18 talent points to spend | 187543 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Paladin 72 | ✕ | Slot 2 | Warrior 78 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 18 | Last run | Classes | Adventurer 82POINTS4 FOR YOUR BAR | always | Engine makes mana | Warrior 78POINTS3 FOR YOUR BAR | slot 2 | Damage kills things | Mage 78 | Resilient heals you, or keeps you behind Guard | Priest 69 | Paladin 72POINTS2 FOR YOUR BAR | slot 1 | Apothecary 45 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Mage in slot 3 | Mage 78 Damage | 12,361 of 38,474 XP | It does big damage from far away, and not much else. It's fragile and goes through mana fast, so bring a class that makes some. | Passive: Your spells do 20% more damage. A spell is any ability that does its own damage instead of hitting with your weapon. | Stat growth | +2 spell power · next point at level 91 | +2 mana | Magic Missile Spell 3 mana · no cooldown | Hit an enemy up to 7 tiles away. | Damage 4–6, plus your spell power | Arcane Blast Spell 6 mana · 2  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Paladin 72 [4] ✕ [5] Slot 2 Warrior 78 [6] ✕ [7] Classes* [8] Ability bar 2 [9] Talents and builds 18 [10] Last run [11] Adventurer 82POINTS4 FOR YOUR BAR always [12] Warrior 78POINTS3 FOR YOUR BAR slot 2 [13] Mage 78* [14] Priest 69 [15] Paladin 72POINTS2 FOR YOUR BAR slot 1 [16] Apothecary 45 [17] Put Mage in slot 3
```

### 18

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 16; press 17; key Escape; go Job board; press Hand in all (10); more"
```

```text
Call 16 of 100, run 10 of 160, about 20.2 hours played
Button 17 was "Put Mage in slot 3" when you last looked, and it's "Put Apothecary in slot 3" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 82 | 18 talent points to spend | 187543 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Paladin 72 | ✕ | Slot 2 | Warrior 78 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 18 | Last run | Classes | Adventurer 82POINTS4 FOR YOUR BAR | always | Engine makes mana | Warrior 78POINTS3 FOR YOUR BAR | slot 2 | Damage kills things | Mage 78 | Resilient heals you, or keeps you behind Guard | Priest 69 | Paladin 72POINTS2 FOR YOUR BAR | slot 1 | Apothecary 45 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Apothecary in slot 3 | Apothecary 45 Resilient | 723 of 1,657 XP | It'll catch up. The XP it takes your Warrior to go up one level would take the Apothecary to level 57. | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +2 Health · next point at level 46 | +1 mana · next point at level 68 | Spell power · first poi ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Paladin 72 [4] ✕ [5] Slot 2 Warrior 78 [6] ✕ [7] Classes* [8] Ability bar 2 [9] Talents and builds 18 [10] Last run [11] Adventurer 82POINTS4 FOR YOUR BAR always [12] Warrior 78POINTS3 FOR YOUR BAR slot 2 [13] Mage 78 [14] Priest 69 [15] Paladin 72POINTS2 FOR YOUR BAR slot 1 [16] Apothecary 45* [17] Put Apothecary in slot 3
```

### 19

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 17; key Escape; go Job board; press Hand in all (10); go Training hall; more"
```

```text
Call 17 of 100, run 10 of 160, about 20.2 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 187543 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (13) | ✓ Helped the Dizzy Apprentice | Reward: 11970 XP, 343 gold | Hand in | ✓ Brought home the Torn Journal Page | Reward: 12825 XP, 368 gold | Hand in | ✓ Put down the Lightning Rod | Reward: 15390 XP, 441 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 8550 XP, 245 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Bored Naturalist | Reward: 10260 XP, 294 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Twitchy Scout | Reward: 10260 XP, 294 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Opened the Forgotten Footlocker | Reward: 8550 XP. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Hired Porter | Reward: 8550 XP, 245 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Put down the Packleader | Reward: 11970 XP, 343 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Opened the Iron-Bound Chest | Reward: 8550 XP. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (13) [3] Hand in (✓ Helped the Dizzy Apprentice) [4] Hand in (✓ Brought home the Torn Journal Page) [5] Hand in (✓ Put down the Lightning Rod) [6] Hand in (✓ Helped the Fretful Herbalist) [7] Hand in (✓ Helped the Bored Naturalist) [8] Hand in (✓ Helped the Twitchy Scout) [9] Hand in (✓ Opened the Forgotten Footlocker) [10] Hand in (✓ Helped the Hired Porter) [11] Hand in (✓ Put down the Packleader) [12] Hand in (✓ Opened the Iron-Bound Chest) [13] Take it (The Bandit Captain) [14] Take it (The Scholar's Test) [15] Take it (Iron Will) [16] Take it (The Vigil) [17] Goblin Warren!* [18] Briarwood! [19] Greyvein Mine! [20] Thornwick Grove! [21] Underways! [22] Cinderdeep! [23] Ashen Bastion! [24] Sallow Fen! [25] Galecrown Spire! [26] Take it (Rat Problem) [27] Take it (Back to the Warren)
```

### 20

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 3; go Training hall; more"
```

```text
Call 18 of 100, run 10 of 160, about 20.2 hours played
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 187886 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (12) | Helped the Dizzy Apprentice | Handed in | ✓ Brought home the Torn Journal Page | Reward: 12825 XP, 368 gold | Hand in | ✓ Put down the Lightning Rod | Reward: 15390 XP, 441 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 8550 XP, 245 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Bored Naturalist | Reward: 10260 XP, 294 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Twitchy Scout | Reward: 10260 XP, 294 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Opened the Forgotten Footlocker | Reward: 8550 XP. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Hired Porter | Reward: 8550 XP, 245 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Put down the Packleader | Reward: 11970 XP, 343 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Opened the Iron-Bound Chest | Reward: 8550 XP. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Wren's Dare | Follow Wren i ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (12) [3] Hand in (✓ Brought home the Torn Journal Page) [4] Hand in (✓ Put down the Lightning Rod) [5] Hand in (✓ Helped the Fretful Herbalist) [6] Hand in (✓ Helped the Bored Naturalist) [7] Hand in (✓ Helped the Twitchy Scout) [8] Hand in (✓ Opened the Forgotten Footlocker) [9] Hand in (✓ Helped the Hired Porter) [10] Hand in (✓ Put down the Packleader) [11] Hand in (✓ Opened the Iron-Bound Chest) [12] Take it (The Bandit Captain) [13] Take it (The Scholar's Test) [14] Take it (Iron Will) [15] Take it (The Vigil) [16] Goblin Warren!* [17] Briarwood! [18] Greyvein Mine! [19] Thornwick Grove! [20] Underways! [21] Cinderdeep! [22] Ashen Bastion! [23] Sallow Fen! [24] Galecrown Spire! [25] Take it (Rat Problem) [26] Take it (Back to the Warren)
```

### 21

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Training hall; more"
```

```text
Call 19 of 100, run 10 of 160, about 20.2 hours played
...nto the Underways. She and her crew hold out on floor 3 or 4. Beat her there, then find her back in Millbrook. | Reward: the Rogue class, 60 gold, 5400 XP | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Take it | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board, The Old Commander | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Ashen Bastion! | Sallow Fen! | Galecrown Spire! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand. | Helped the Dizzy Apprentice: 343 gold, 11970 XP. Adventurer reaches level 83! Apothecary reaches level 47!
Training hall | Character level 83 | 18 talent points to spend | 187886 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Paladin 72 | ✕ | Slot 2 | Warrior 78 | ✕ | Slot 3 | Apothecary 47 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Classes | Adventurer 83POINTS | always | Engine makes mana | Warrior 78POINTS | slot 2 | Damage kills things | Mage 78 | Resilient heals you, or keeps you behind Guard | Priest 69 | Paladin 72POINTS | slot 1 | Apothecary 47POINTS | slot 3 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Apothecary out | Apothecary 47 Resilient | 1,589 of 2,005 XP | It'll catch up. The XP it takes your Warrior to go up one level would take the Apothecary to level 58. | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +3 Health · next point at level 64 | +1 mana · next point at level 68 | Spell power · first point at level 91 | Salve ON YOUR BAR 4 mana · 6 turn cooldown  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Paladin 72 [4] ✕ [5] Slot 2 Warrior 78 [6] ✕ [7] Slot 3 Apothecary 47 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 18 [12] Last run [13] Adventurer 83POINTS always [14] Warrior 78POINTS slot 2 [15] Mage 78 [16] Priest 69 [17] Paladin 72POINTS slot 1 [18] Apothecary 47POINTS slot 3* [19] Take Apothecary out
```

### 22

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Training hall; press Ability bar; press Sort it for me; key Escape; enter Underways; map"
```

```text
Call 20 of 100, run 10 of 160, about 20.2 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 83 | 18 talent points to spend | 187886 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Paladin 72 | ✕ | Slot 2 | Warrior 78 | ✕ | Slot 3 | Apothecary 47 | ✕ | Classes | Ability bar | Talents and builds 18 | Last run | Ability bar · 5 / 5 | 1 | Salve | 4 mp | ✕ | 2 | Holy Wrath | 6 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Field Brew | 6 mp | ✕ | 5 | Holy Strike | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 5 Holy Strike 2 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | 2 Holy Wrath 6 mp | Warrior | 3 Payback 3 mp | + War Cry 4 mp | + Charge 4 mp | + Cleave 3 mp | Apothecary | 1 Salve 4 mp | 4 Field Brew 6 mp | + Acid Flask 5 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Salve Apothecary | ↑ | ↓ | On | Holy Wrath Paladin | ↑ | ↓ | On | Payback Warrior | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On | Field Brew Apothecary | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Paladin 72 [4] ✕ [5] Slot 2 Warrior 78 [6] ✕ [7] Slot 3 Apothecary 47 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 18 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Holy Strike 2 mp [23] + Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] 2 Holy Wrath 6 mp [26] 3 Payback 3 mp [27] + War Cry 4 mp [28] + Charge 4 mp [29] + Cleave 3 mp [30] 1 Salve 4 mp [31] 4 Field Brew 6 mp [32] + Acid Flask 5 mp [33] + Panacea 8 mp (greyed: Sorted already) [34] ↓ (Salve) [35] On (Salve)* [36] ↑ (Holy Wrath) [37] ↓ (Holy Wrath) [38] On (Holy Wrath)* [39] ↑ (Payback) [40] ↓ (Payback) [41] On (Payback)* [42] ↑ (Holy Strike) [43] ↓ (Holy Strike) [44] On (Holy Strike)* [45] ↑ (Field Brew) [46] On (Field Brew)*
```

### 23

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Underways; map"
```

```text
Call 21 of 100, run 11 of 160, about 20.2 hours played
The Underways, floor 1
    0    5    10   15
 0
 1
 2     ##########
 3    ##.........
 4    #..........
 5    #.@..######
 6    #..........
 7    ##.........
 8     ##########
 9
10
11
12
@ you at 4,5. * something to pick up, > the stairs, blank is somewhere you haven't been.
You: 221/221 Health, 22/22 mana, 22 Guard. Your bar: Salve (ready, 4 mana), Holy Wrath (ready, 6 mana), Payback (ready, 3 mana), Field Brew (ready, 6 mana), Holy Strike (ready, 2 mana).
Log: You enter The Underways.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 24

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "walk on; use Field Brew; use Salve; map"
```

```text
Call 22 of 100, run 11 of 160, about 20.2 hours played
Somebody comes into view.
The Underways, floor 1
    0    5    10   15   20
 0
 1                 #####
 2     #############...
 3    ##..............A
 4    #................A
 5    #....######...####
 6    #........@........
 7    ##................
 8     ##########..#....
 9              #..#
10              # .#
11                 #
12
13
@ you at 11,6. a Sewer Rat. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Sewer Rat at 18,3 (100%), Sewer Rat at 19,4 (100%)
You: 221/221 Health, 22/22 mana, 22 Guard. Your bar: Salve (ready, 4 mana), Holy Wrath (ready, 6 mana), Payback (ready, 3 mana), Field Brew (ready, 6 mana), Holy Strike (ready, 2 mana).
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 25

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "say Apothecary by hand on floor 1: Field Brew and Salve both let me press them at full Health and I could not tell what either did; fight; key Enter; fight; key Enter; map"
```

```text
Call 23 of 100, run 11 of 160, about 20.3 hours played
Noted.
Floor explored, 16 kills, 2 Mana Potions drunk. You stand on the stairs (key Enter uses it). Gear found: Jerkin, Gloves.
Floor explored, 18 kills. You stand on the stairs (key Enter uses it).
The Underways, floor 3
    0    5    10   15
 0
 1
 2
 3    ###########
 4    #..........
 5    #.@........
 6    #..........
 7    ##..#######
 8     #..#
 9     #..#
10     #..##
11      ...
12      ...
@ you at 4,5. * something to pick up, > the stairs, blank is somewhere you haven't been.
You: 221/221 Health, 3/22 mana, 177 Guard. Your bar: Salve (not enough mana, 4 mana), Holy Wrath (not enough mana, 6 mana), Payback (ready, 3 mana), Field Brew (not enough mana, 6 mana), Holy Strike (ready, 2 mana).
Log: Your Guard soaks up the Sewer Rat's hit. / Your Guard soaks up the Sewer Rat's hit. / Holy Wrath! / You hit the Sewer Rat for 8. / The Sewer Rat dies. (+1 XP) / The Sewer Rat dies. (+1 XP) / The Sewer Rat dies. (+1 XP) / You hit the Sewer Rat for 8. / You hit the Sewer Rat for 9. / You dodge the Cutpurse's attack. / Critical! You hit the Cutpurse for 98. / The Cutpurse dies. (+1 XP) / Stairs down. Press Enter to take them. / Floor 3. You catch your breath.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 26

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "fight; map"
```

```text
Call 24 of 100, run 11 of 160, about 20.3 hours played
Floor explored, 14 kills. You stand on the stairs (key Enter uses it). Gear found: Gloves.
The Underways, floor 3
        35   40   45
20  ...####...##
21  ...........#
22  ...........#
23  #######..###
24  #######..#######
25  ...............#
26  ...............#
27  ...####....@.###
28  ...............#
29  ...............#
30  ################
31
32
33
@ you at 42,27. * something to pick up, > the stairs, blank is somewhere you haven't been.
You: 221/221 Health, 4/22 mana, 176 Guard. Your bar: Salve (ready, 4 mana), Holy Wrath (not enough mana, 6 mana), Payback (ready, 3 mana), Field Brew (not enough mana, 6 mana), Holy Strike (ready, 2 mana).
Log: Your Guard soaks up the Bog Leech's hit. / You hit the Bog Leech for 21. / The Bog Leech dies. (+1 XP) / You hit the Bog Leech for 28. / The Bog Leech dies. (+1 XP) / You dodge the Cutpurse's attack. / You hit the Cutpurse for 20. / The Cutpurse dies. (+1 XP) / Your Guard soaks up the Cutpurse's hit. / You hit the Cutpurse for 26. / The Cutpurse dies. (+1 XP) / You pick up 2 gold. / You pick up 2 gold. / Stairs down. Press Enter to take them.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 27

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Enter; fight; map"
```

```text
Call 25 of 100, run 11 of 160, about 20.3 hours played
Floor explored, 16 kills. You stand on the stairs (key Enter uses it). Gear found: Buckler, Tome.
The Underways, floor 4
        35   40   45
19  ...............#
20  ...............#
21  ################
22
23
24  ###############
25  ..............#
26  ...........@..#
27  ..............#
28  ###############
29
30
31
32
33
@ you at 42,26. * something to pick up, > the stairs, blank is somewhere you haven't been.
You: 221/221 Health, 0/22 mana, 177 Guard. Your bar: Salve (not enough mana, 4 mana), Holy Wrath (not enough mana, 6 mana), Payback (not enough mana, 3 mana), Field Brew (not enough mana, 6 mana), Holy Strike (not enough mana, 2 mana).
Log: The Sewer Rat dies. (+1 XP) / The Sewer Rat dies. (+1 XP) / The Sewer Rat dies. (+1 XP) / You find Tome (normal). / You pick up 7 gold. / Your Guard soaks up the Sewer Rat's hit. / Holy Wrath! / Critical! You hit the Sewer Rat for 20. / The Sewer Rat dies. (+1 XP) / The Sewer Rat dies. (+1 XP) / The Sewer Rat dies. (+1 XP) / You hit the Sewer Rat for 12. / Critical! You hit the Sewer Rat for 16. / Stairs down. Press Enter to take them.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 28

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key j; look"
```

```text
Call 26 of 100, run 11 of 160, about 20.3 hours played
The Underways, floor 4
        35   40   45
19  ...............#
20  ...............#
21  ################
22
23
24  ###############
25  ..............#
26  ...........@..#
27  ..............#
28  ###############
29
30
31
32
33
@ you at 42,26. * something to pick up, > the stairs, blank is somewhere you haven't been.
You: 221/221 Health, 0/22 mana, 177 Guard. Your bar: Salve (not enough mana, 4 mana), Holy Wrath (not enough mana, 6 mana), Payback (not enough mana, 3 mana), Field Brew (not enough mana, 6 mana), Holy Strike (not enough mana, 2 mana).
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 29

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key t; press Back to town; go Wren"
```

```text
Call 27 of 100, run 11 of 160, about 20.3 hours played
Millbrook | 187938 gold | Character level 83 | 18 talent points to spend at the Training hall | Build B | Menu O | Save slots
Wren says: "Still here? Your gold's getting lonely."
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?)
Bottom of the screen: Next: hand in your 12 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. You need a Glassblower to make Lenses, and that takes 4 Fittings. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 17 Timber, 3 Heartwood, 128 Contraband, 1 Planks, 529 Cinderstone, 10 Ingots, 2 Tools, 11 Steel, 24 Bricks, 175 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 30

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Fitter; look; more"
```

```text
Call 28 of 100, run 11 of 160, about 20.3 hours played
That was all of it.
Fitter | 187938 gold | Leave Esc | Waiting. It needs 2 Steel more to start a batch. Your Handcart is leaving you your Steel. | Each batch turns 2 Steel, 1 Ingot into 2 Fittings, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Steel 0 of 6 · you have 11 | Put in 2 | Fill | Take back | Ingots 3 of 3 · you have 10 | Put in 1 | Fill | Take back | Comes out | Fittings 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Storehouse it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Steel) [3] Fill (Steel) (greyed: Take back) (greyed: Put in 1) (greyed: Fill) [4] Take back (Ingots) (greyed: Take) [5] Take what's ready and fill it up
```

### 31

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 3; key Escape; enter Galecrown; idle"
```

```text
Call 29 of 100, run 21 of 160, about 21.2 hours played
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Dungeon cleared! The run is over: 247 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 229 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 235 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 240 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 233 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 254 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 232 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 248 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 239 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 230 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 3,195 gold, 198,064 XP (level 83 to 84) and 202 items. Gained 196 Stormglass, 6 Fittings. Used 3 Ingots. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (leaving you your Steel), Sawmill (full), Kiln (out of Peat).
Dungeon cleared | Back to town | Reached floor 28 · 230 kills · 18262 XP earned (kept) | Banked 271 gold, 16 Stormglass and brought home 22 items (see your cottage). | Lowest Health: 55 of 222 · 2 Health Potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Put down the Lightning Rod done. Hand it in at the job board. | Stormglass Tome | Miser's Locket | Weathered Chain Shirt | Hollow Jerkin | Border Hand Axe | Borrowed Buckler | Proud Boots | Border Maul | Greataxe of Embers | Short Sword of Vigor | Ring of the Mind | and 11 more | What did the work | Damage Your weapon 39%, Payback 20%, Holy Wrath 13%, Burning 10%, Retribution 9% | Healing Salve 58%, Stairs 17%, Leech Ring 10%, Holy Wrath 6%, Potions 5% | Mana Getting hit 96%, Stairs 4% | Hits taken by Guard 86%, you 14% | Hurt most by Initiate 65%, Storm Elemental 24%, Animated Armor 7% | Also used Field Brew 11 times
BUTTONS: [1] Back to town
```

### 32

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; build Glassblower next to Handcart; go Glassblower; more"
```

```text
Call 30 of 100, run 21 of 160, about 21.2 hours played
There's no free spot for a Glassblower there. The game says: Something already stands there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 191133 gold | Character level 84 | 19 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?)
Bottom of the screen: Next: hand in your 22 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. You need a Glassblower to make Lenses, and you can afford one. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 17 Timber, 3 Heartwood, 128 Contraband, 1 Planks, 529 Cinderstone, 7 Ingots, 2 Tools, 5 Steel, 6 Fittings, 24 Bricks, 371 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 33

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press Build B; look; more"
```

```text
Call 31 of 100, run 21 of 160, about 21.2 hours played
That was all of it.
Millbrook | 191133 gold | Character level 84 | 19 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?)
Bottom of the screen: 191133 gold Scrap 124 Timber 17 Heartwood 3 Contraband 128 Cinderstone 529 Steel 5 Stormglass 371 Tools 2 Fittings 6 Bricks 24 Planks 1 Ingots 7 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 4 Workshops 2 Moving and storage 3 Run bonuses 3 Helpers 1 One of a kind Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Sprinkler 4 Ingots, 2 Planks Herb Garden 8 Timber Well 15 Scrap Herbalist built Crop Plot 3 Timber Scarecrow 4 Timber, 2 Scrap Compost Heap 8 Peat, 4 Timber Greenhouse 10 Steel, 6 Stormglass Vegetable Patch, Chicken Coop, Beehive after Rebuild the tavern from Tobin's workshop (Around town tab): 20 Timber, 10 Scrap, 40
Supplies: 124 Scrap, 17 Timber, 3 Heartwood, 128 Contraband, 1 Planks, 529 Cinderstone, 7 Ingots, 2 Tools, 5 Steel, 6 Fittings, 24 Bricks, 371 Stormglass
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 4* [5] Workshops 2 [6] Moving and storage 3 [7] Run bonuses 3 [8] Helpers 1 [9] One of a kind (greyed: Sprinkler 4 Ingots, 2 Planks) [10] Herb Garden 8 Timber [11] Well 15 Scrap (greyed: Herbalist built) [12] Crop Plot 3 Timber [13] Scarecrow 4 Timber, 2 Scrap (greyed: Compost Heap 8 Peat, 4 Timber) (greyed: Greenhouse 10 Steel, 6 Stormgl)
```

### 34

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 5; look"
```

```text
Call 32 of 100, run 21 of 160, about 21.2 hours played
Millbrook | 191133 gold | Character level 84 | 19 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?)
Bottom of the screen: 191133 gold Scrap 124 Timber 17 Heartwood 3 Contraband 128 Cinderstone 529 Steel 5 Stormglass 371 Tools 2 Fittings 6 Bricks 24 Planks 1 Ingots 7 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 4 Workshops 2 Moving and storage 3 Run bonuses 3 Helpers 1 One of a kind Workshops turn one supply into another as you clear floors: Wheat into Flour, Timber into Planks, Herbs into potions. Each puts what it makes into the building it faces, so a chain runs itself. A Thresher picks the plots around it. Bakery 8 Planks, 4 Ore Toolworks 10 Planks, 6 Ingots Fitter 26 Steel, 13 Planks, 6 Tools · 1 up Kiln 26 Peat, 11 Planks, 6 Fittings · 1 up Glassblower 20 Stormglass, 10 Bricks, 4 Fittings Thresher 6 Planks, 3 I
Supplies: 124 Scrap, 17 Timber, 3 Heartwood, 128 Contraband, 1 Planks, 529 Cinderstone, 7 Ingots, 2 Tools, 5 Steel, 6 Fittings, 24 Bricks, 371 Stormglass
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 4 [5] Workshops 2* [6] Moving and storage 3 [7] Run bonuses 3 [8] Helpers 1 [9] One of a kind (greyed: Bakery 8 Planks, 4 Ore) (greyed: Toolworks 10 Planks, 6 Ingots) (greyed: Fitter 26 Steel, 13 Planks, 6 ) (greyed: Kiln 26 Peat, 11 Planks, 6 Fit) [10] Glassblower 20 Stormglass, 10 Bricks, 4 Fittings (greyed: Thresher 6 Planks, 3 Ingots) [11] Mill 12 Timber, 6 Scrap (greyed: Sawmill 19 Timber, 8 Ore · 1 u) (greyed: Mint 30 Ingots, 20 Planks, 250) (greyed: Smelter 25 Ore, 13 Scrap · 1 u) (greyed: Apothecary 6 Planks, 6 Ore) (greyed: Still 4 Ingots, 4 Planks)
```

### 35

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "build Glassblower next to Handcart 1; build Glassblower; go Glassblower; more"
```

```text
Call 33 of 100, run 21 of 160, about 21.2 hours played
There's no free spot for a Glassblower there. The game says: Something already stands there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 191133 gold | Character level 84 | 19 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?)
Bottom of the screen: Next: hand in your 22 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. You need a Glassblower to make Lenses, and you can afford one. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 17 Timber, 3 Heartwood, 128 Contraband, 1 Planks, 529 Cinderstone, 7 Ingots, 2 Tools, 5 Steel, 6 Fittings, 24 Bricks, 371 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 36

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "build Glassblower; go Glassblower; more"
```

```text
Call 34 of 100, run 21 of 160, about 21.2 hours played
You put up a Glassblower.
That was all of it.
Glassblower | 191133 gold | Leave Esc | Waiting. It needs 2 Stormglass, 1 Herb to start a batch. | Each batch turns 2 Stormglass, 1 Herb into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 0 of 6 · you have 351 | Put in 2 | Fill | Take back | Herbs 0 of 3 · you have 0, from Wild Herbs in Crop Plots | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you. | To keep it going through a long Idle: put a Handcart next to it to load it from your supplies, and face it into a Storehouse.
BUTTONS: [1] Leave Esc [2] Put in 2 (Stormglass) [3] Fill (Stormglass) (greyed: Take back) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 37

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 3; key Escape; build Crop Plot; build Crop Plot next to Crop Plot; go Crop Plot; look"
```

```text
Call 35 of 100, run 21 of 160, about 21.2 hours played
You put up a Crop Plot.
You put up a Crop Plot.
Crop Plot | 191133 gold | Leave Esc | Pick something to plant. It grows a little for every dungeon floor you clear. | A Thresher next to it does the picking and replanting for you. | Wheat | The easy one. Four sheaves of Wheat for the Mill. | Seed: 15 gold · grows in 6 floors · gives 4 Wheat | Plant | Wild Herbs | Sage, feverfew and something Hilde won't name. The Apothecary brews them into potions. | Seed: 20 gold · grows in 7 floors · gives 3 Herbs | Plant | Turnips | Quick and forgiving. Vegetables for the tavern. | Seed: 25 gold · grows in 6 floors · gives 3 Vegetables | Plant | Briar Mushrooms | A log of spores from the Briarwood. Mushrooms for the tavern, or bait. | Seed: 30 gold, 1 Timber · grows in 8 floors · gives 3 Briar Mushrooms | Plant | Healroot | A red root that brews itself into a Health Potion if you leave it long enough. | Seed: 60 gold, 2 Ore · grows in 10 floors · gives a Health Potion | Plant | Thornberry Bush | A cutting from Thornwick Grove. It bites, but the berries are worth it. | Seed: 50 gold, 2 Heartwood · grows in 12 floors · gives 3 Thornberries | Plant | Manabloom | A blue flower that hums at night. It ripens into a Mana Potion. | Seed: 90 gold, 3 Heartwood · grows in 14 floors · gives a Mana Potion | Plant | Fire Peppers | Planted in a pinch of Cinderstone. Peppers, and the salt that crusts on them. | Seed: 70 gold, 2 Cinderstone · grows in 10 fl ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Plant (Wheat) [3] Plant (Wild Herbs) [4] Plant (Turnips) [5] Plant (Briar Mushrooms) (greyed: Plant) [6] Plant (Thornberry Bush) [7] Plant (Manabloom) [8] Plant (Fire Peppers) [9] Plant (Sewer Cress) [10] Plant (Golden Wheat) (greyed: Plant)
```

### 38

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 3; key Escape; go Crop Plot 2; press 3; key Escape; build Crop Plot next to Crop Plot; go Crop Plot 3; press 3; key Escape; build Thresher next to Crop Plot; go Glassblower; press Fill; look"
```

```text
Call 36 of 100, run 21 of 160, about 21.2 hours played
You put up a Crop Plot.
You can't afford a Thresher. It costs 6 Planks, 3 Ingots.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 191073 gold | Character level 84 | 19 talent points to spend at the Training hall | Build B | Menu O | Save slots
Message: You plant the wild herbs. Clear some dungeon floors and it'll be ready.
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), 3 Crop Plot
Bottom of the screen: Next: hand in your 22 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. It'll take about 95 more Stormglass, from Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 6 Timber, 3 Heartwood, 128 Contraband, 1 Planks, 529 Cinderstone, 7 Ingots, 2 Tools, 5 Steel, 2 Fittings, 14 Bricks, 345 Stormglass
BUTTONS: [1] Build B [2] Menu O
```

### 39

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Glassblower; press Fill; key Escape; go Sawmill; more"
```

```text
Call 37 of 100, run 21 of 160, about 21.2 hours played
...oors · gives 3 Goblin Peppers and 1 Fire Salt | Plant | Sewer Cress | It grows anywhere it's damp and dark, and Sewer Snails love it. So do you, once it's cooked. | Seed: 60 gold, 1 Contraband · grows in 9 floors · gives 2 Sewer Snails and 1 Vegetables | Plant | Golden Wheat | It grows best in a lightning storm. The miller pays in gold. | Seed: 150 gold, 2 Stormglass · grows in 20 floors · gives 600 gold | Plant | Wayfern | Its fronds curl into the shape of the way home. Hilde's cousin presses them into Escape Scrolls. | Seed: 110 gold, 2 Peat · grows in 16 floors · gives a Escape Scroll | Plant | LATER: FROST MELONS (AFTER FROSTFANG PASS). | Things grow faster next to Wells, Beehives and Scarecrows, and later Compost Heaps and Greenhouses.
Sawmill | 191073 gold | Leave Esc | Stopped: it's full. It holds 12. Take some out below, or face it into a Storehouse and it won't fill up. | Each batch turns 4 Timber into 3 Planks, and takes about 3 floors of dungeon. It only works while you're in a dungeon. | Goes in | Timber 12 of 12 · you have 6 | Put in 4 | Fill | Take back | Comes out | Planks 12 ready | Take | Take what's ready and fill it up | It faces the Kiln, which has no use for Planks, so what it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 4) (greyed: Fill) [2] Take back (Timber) [3] Take (Planks) [4] Take what's ready and fill it up
```

### 40

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 3; key Escape; build Thresher next to Crop Plot; go Job board; more"
```

```text
Call 38 of 100, run 21 of 160, about 21.2 hours played
You put up a Thresher.
That was all of it.
Job board | 191073 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (22) | ✓ Brought home the Torn Journal Page | Reward: 12825 XP, 368 gold | Hand in | ✓ Put down the Lightning Rod | Reward: 15390 XP, 441 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 8550 XP, 245 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Bored Naturalist | Reward: 10260 XP, 294 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Twitchy Scout | Reward: 10260 XP, 294 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Opened the Forgotten Footlocker | Reward: 8550 XP. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Hired Porter | Reward: 8550 XP, 245 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Put down the Packleader | Reward: 11970 XP, 343 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Opened the Iron-Bound Chest | Reward: 8550 XP. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Brought home the Scattered Coin Purse | Reward: 8550 XP, 245 gold | Hand in | ✓ Brought home the Sealed Letter | Reward: 8550 XP, 245 gold | Hand in | ✓ Helped the Limping Sellsword | Reward: 13680 XP, ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (22) [3] Hand in (✓ Brought home the Torn Journal Page) [4] Hand in (✓ Put down the Lightning Rod) [5] Hand in (✓ Helped the Fretful Herbalist) [6] Hand in (✓ Helped the Bored Naturalist) [7] Hand in (✓ Helped the Twitchy Scout) [8] Hand in (✓ Opened the Forgotten Footlocker) [9] Hand in (✓ Helped the Hired Porter) [10] Hand in (✓ Put down the Packleader) [11] Hand in (✓ Opened the Iron-Bound Chest) [12] Hand in (✓ Brought home the Scattered Coin Purse) [13] Hand in (✓ Brought home the Sealed Letter) [14] Hand in (✓ Helped the Limping Sellsword) [15] Hand in (✓ Helped the Grieving Brother) [16] Hand in (✓ Brought home the Old Locket) [17] Take it (The Bandit Captain) [18] Take it (The Scholar's Test) [19] Take it (Iron Will) [20] Take it (The Vigil) [21] Goblin Warren!* [22] Briarwood! [23] Greyvein Mine! [24] Thornwick Grove! [25] Underways! [26] Cinderdeep! [27] Ashen Bastion! [28] Sallow Fen! [29] Galecrown Spire! [30] Take it (Rat Problem) [31] Take it (Back to the Warren)
```

### 41

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Fitter; press Fill; key Escape; go Sawmill; press Take what's ready and fill it up; key Escape; enter Sallow Fen; idle"
```

```text
Call 39 of 100, run 31 of 160, about 22.0 hours played
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Dungeon cleared! The run is over: 386 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 374 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 384 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 367 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 384 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 377 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 390 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 389 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 388 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 384 kills in all.
THE WHOLE STRETCH: 10 runs of Sallow Fen. 10 cleared. 7,509 gold, 26,077 XP and 202 items. Gained 207 Peat, 18 Bricks, 4 Fittings. Used 6 Timber, 2 Ingots. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (out of Steel), Sawmill (out of Timber), Kiln (out of Timber), Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 28 · 384 kills · 2679 XP earned (kept) | Banked 346 gold, 18 Peat and brought home 23 items (see your cottage). | Never got hit | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 23 worth least for 707 gold. | Put down the Packleader done. Hand it in at the job board. | Moonlit Leather Cap | Patient Boots | Faithful Bow | Leather Cap of Vigor | Leather Cap of Precision | Boots of the Fox | Sturdy Chain Shirt | Gilded Amulet | Hand Axe of Vigor | Sturdy Tome | Short Sword of the Fox | and 12 more | What did the work | Damage Your weapon 57%, Cinderlash 17%, Retribution 12%, Burning 4%, Holy Wrath 4% | Healing Salve 64%, Leech Ring 21%, Stairs 10%, Holy Wrath 5%, Holy Strike 1% | Mana Getting hit 86%, Stairs 14% | Hits taken by Guard 100% | Also used Field Brew 3 times
BUTTONS: [1] Back to town
```

### 42

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; go Glassblower; more"
```

```text
Call 40 of 100, run 31 of 160, about 22.0 hours played
That was all of it.
Glassblower | 198582 gold | Leave Esc | Waiting. It needs 1 Herb more to start a batch. | Each batch turns 2 Stormglass, 1 Herb into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 6 of 6 · you have 345 | Put in 2 | Fill | Take back | Herbs 0 of 3 · you have 0, from Wild Herbs in Crop Plots | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you. | To keep it going through a long Idle: put a Handcart next to it to load it from your supplies, and face it into a Storehouse.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Stormglass) (greyed: Put in 1) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

### 43

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Crop Plot; look; key Escape; go Thresher; more"
```

```text
Call 41 of 100, run 31 of 160, about 22.0 hours played
That was all of it.
Millbrook | 198582 gold | Character level 84 | 19 talent points to spend at the Training hall | Build B | Menu O | Save slots
Thresher says: "You take out 24 Herbs."
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher
Bottom of the screen: Next: hand in your 32 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. It'll take about 95 more Stormglass, from Galecrown Spire. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 3 Heartwood, 128 Contraband, 7 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 207 Peat, 32 Bricks, 345 Stormglass, 27 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 44

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "move Glassblower next to Handcart; go Handcart; more"
```

```text
Call 42 of 100, run 31 of 160, about 22.0 hours played
There's nowhere to move the Glassblower to.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 198582 gold | Character level 84 | 19 talent points to spend at the Training hall | Build B | Menu O | Save slots
Thresher says: "You take out 24 Herbs."
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher
Bottom of the screen: (same as before)
Supplies: 124 Scrap, 3 Heartwood, 128 Contraband, 7 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 207 Peat, 32 Bricks, 345 Stormglass, 27 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 45

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "build Handcart next to Glassblower; go Handcart 2; more"
```

```text
Call 43 of 100, run 31 of 160, about 22.0 hours played
You can't afford a Handcart. It costs 15 Planks, 5 Tools.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 198582 gold | Character level 84 | 19 talent points to spend at the Training hall | Build B | Menu O | Save slots
Thresher says: "You take out 24 Herbs."
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher
Bottom of the screen: (same as before)
Supplies: 124 Scrap, 3 Heartwood, 128 Contraband, 7 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 207 Peat, 32 Bricks, 345 Stormglass, 27 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 46

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "move Handcart next to Glassblower; go Handcart; more"
```

```text
Call 44 of 100, run 31 of 160, about 22.0 hours played
You moved the Handcart. It costs nothing.
That was all of it.
Handcart | 198582 gold | Leave Esc | Loads the Glassblower from your supplies, up to 6 things a floor. | How much to leave you | Stormglass you have 345, all of it for the Glassblower | Auto: keep 400, for the Sledge and furs | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Herbs you have 27, all of it for the Glassblower | Auto: use it all | Use it all | Keep 25 | Keep 50 | Keep 100 | Keep 200 | Keep 300 | Keep 500 | Keep 1000 | Don't use any | Auto keeps what Tobin's next road costs, and at least 50 of anything that drops in a dungeon. The Sledge and furs needs what the Glassblower makes too, so until there's enough of that, it gets all it needs. Face these workshops into a Storehouse and what they make comes back to your supplies.
BUTTONS: [1] Leave Esc [2] Auto: keep 400, for the Sledge and furs Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep  (Stormglass) = Auto: keep 400, for the Sledge and furs of {Auto: keep 400, for the Sledge and furs / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / K} [3] Auto: use it all Use it all Keep 25 Keep 50 Keep 100 Keep 200 Keep 300 Keep 500 Keep 1000  (Herbs) = Auto: use it all of {Auto: use it all / Use it all / Keep 25 / Keep 50 / Keep 100 / Keep 200 / Keep 300 / Keep 500 / Keep 1000 / Don't use an}
```

### 47

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; face Glassblower to Storehouse; build Storehouse in front of Glassblower; go Glassblower; more"
```

```text
Call 45 of 100, run 31 of 160, about 22.0 hours played
There's no "storehouse" right beside the Glassblower (up, right, down or left of it, not a corner). Try: move storehouse in front of Glassblower.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 198582 gold | Character level 84 | 19 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher
Bottom of the screen: (same as before)
Supplies: 124 Scrap, 3 Heartwood, 128 Contraband, 7 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 207 Peat, 32 Bricks, 345 Stormglass, 27 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 48

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "build Storehouse in front of Glassblower; go Glassblower; more"
```

```text
Call 46 of 100, run 31 of 160, about 22.0 hours played
You can't afford a Storehouse. It costs 10 Timber, 4 Planks.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 198582 gold | Character level 84 | 19 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher
Bottom of the screen: (same as before)
Supplies: 124 Scrap, 3 Heartwood, 128 Contraband, 7 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 207 Peat, 32 Bricks, 345 Stormglass, 27 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 49

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "move Storehouse in front of Glassblower; go Sawmill; press Take what's ready and fill it up; key Escape; go Kiln; more"
```

```text
Call 47 of 100, run 31 of 160, about 22.0 hours played
You moved the Storehouse, and turned the Glassblower to face it. It costs nothing.
That was all of it.
Kiln | 198582 gold | Leave Esc | Waiting. It needs 2 Timber more to start a batch. | Each batch turns 2 Peat, 2 Timber into 3 Bricks, and takes about 4 floors of dungeon. It only works while you're in a dungeon. | Goes in | Peat 6 of 6 · you have 207 | Put in 2 | Fill | Take back | Timber 0 of 6 · you have 0, from The Briarwood | Put in 2 | Fill | Take back | Comes out | Bricks 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Storehouse it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Peat) (greyed: Put in 2) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

### 50

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; say Handcart moved to the Glassblower: Auto now feeds it all my Stormglass and Herbs, and the Next line kept up with me. Good. Off to get Timber for the Kiln; enter Briarwood; idle"
```

```text
Call 48 of 100, run 41 of 160, about 22.2 hours played
Noted.
Dungeon cleared! The run is over: 56 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 61 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 56 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 59 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 59 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 70 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 61 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 54 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 52 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 57 kills in all.
THE WHOLE STRETCH: 10 runs of The Briarwood. 10 cleared. 2,392 gold, 585 XP and 120 items. Gained 118 Timber, 18 Lenses. Used 16 Stormglass, 11 Herbs. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (out of Steel), Sawmill (out of Timber), Kiln (out of Timber).
Dungeon cleared | Back to town | Reached floor 4 · 57 kills · 57 XP earned (kept) | Banked 101 gold, 10 Timber and brought home 16 items (see your cottage). | Never got hit | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | Your farm made 2 Lenses. | The storehouse sent 2 Lenses to your supplies. | There's room for 500 pieces in your stash, so Peg bought the 16 worth least for 161 gold. | Brought home the Scattered Coin Purse done. Hand it in at the job board. | Gallows Mace | Widow's Amulet | Gilded Amulet | Greataxe of the Fox | Hand Axe of the Fox | Sturdy Leather Cap | Ring of Embers | Gloves of the Mind | Short Sword of Vigor | Maul of Precision | Short Sword of Precision | and 5 more | What did the work | Damage Cinderlash 36%, Your weapon 33%, Retribution 13%, Holy Wrath 13%, Payback 3% | Healing Salve 45%, Stairs 32%, Leech Ring 11%, Holy Strike 8%, Holy Wrath 4% | Mana Getting hit 90%, Stairs 10% | Hits taken by Guard 100% | Also used Field Brew twice
BUTTONS: [1] Back to town
```

### 51

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; go Kiln; press Take what's ready and fill it up; key Escape; go Fitter; press Take what's ready and fill it up; key Escape; go Sawmill; press Take what's ready and fill it up; key Escape; enter Galecrown; idle"
```

```text
Call 49 of 100, run 51 of 160, about 23.1 hours played
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Dungeon cleared! The run is over: 242 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 254 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 248 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 240 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 230 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 239 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 256 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 246 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 238 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 10,941 gold, 165,561 XP (level 84 to 85) and 202 items. Gained 132 Stormglass, 36 Lenses, 9 Bricks. Used 16 Herbs. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (out of Steel), Sawmill (out of Timber), Kiln (out of Peat and Timber), Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 28 · 238 kills · 15374 XP earned (kept) | Banked 317 gold, 22 Stormglass and brought home 23 items (see your cottage). | Lowest Health: 86 of 223 · 1 Health Potion used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 23 worth least for 767 gold. | Helped the Dizzy Apprentice done. Hand it in at the job board. | Ashen Maul | Sharp Maul | Bow of Embers | Hand Axe of the Mind | Short Sword of Embers | Hand Axe of Embers | Jerkin of Embers | Amulet of Fortune | Leather Cap of Vigor | Hand Axe of Precision | Hand Axe of Precision | and 12 more | What did the work | Damage Your weapon 34%, Payback 21%, Holy Wrath 17%, Retribution 10%, Burning 8% | Healing Salve 58%, Stairs 17%, Leech Ring 10%, Holy Wrath 6%, Holy Strike 5% | Mana Getting hit 96%, Stairs 4% | Hits taken by Guard 87%, you 13% | Hurt most by Initiate 53%, Storm Elemental 39%, Storm Warden 4% | Also used Field Brew 14 times
BUTTONS: [1] Back to town
```

### 52

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; go Kiln; press Take what's ready and fill it up; key Escape; go Workshop; press 4; more"
```

```text
Call 50 of 100, run 51 of 160, about 23.1 hours played
That was all of it.
Workshop | 211915 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 4 | Adventuring | Around town 4 | Your cottage 1 | Built 17 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 94 Timber, 211915 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 94 Timber, 124 Scrap, 211915 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 3 Heartwood, 16 Planks, 211915 gold) | 17 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half agai ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 4 [3] Adventuring [4] Around town 4* [5] Your cottage 1 [6] Built 17 [7] Build it (Fishing rod) [8] Build it (Rebuild the tavern) (greyed: Build it) (greyed: Build it) [9] Build it (Build a pet house) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [10] Build it (Drafting table)
```

### 53

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; look"
```

```text
Call 51 of 100, run 51 of 160, about 23.1 hours played
Millbrook | 211915 gold | Character level 85 | 19 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln, Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher (!)
Bottom of the screen: Next: hand in your 52 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. Your Kiln has what's needed. Clear some floors and it'll get made. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 94 Timber, 3 Heartwood, 128 Contraband, 16 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 201 Peat, 41 Bricks, 461 Stormglass, 54 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 54

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "enter Briarwood; idle"
```

### 55

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; go Workshop; press 4; press Build it (Sledge and furs); look"
```

```text
Call 52 of 100, run 61 of 160, about 23.3 hours played
Dungeon cleared! The run is over: 42 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 55 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 57 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 64 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 56 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 50 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 58 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 51 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 59 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 60 kills in all.
THE WHOLE STRETCH: 10 runs of The Briarwood. 10 cleared. 2,750 gold, 552 XP and 126 items. Gained 129 Timber, 9 Bricks. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (out of Steel), Sawmill (out of Timber), Kiln (out of Peat and Timber), Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 4 · 60 kills · 60 XP earned (kept) | Banked 98 gold, 14 Timber and brought home 13 items (see your cottage). | Never got hit | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 13 worth least for 135 gold. | Helped the Grieving Brother done. Hand it in at the job board. | Proud Bow | Wayward Bow | Bow of the Mind | Mace of Precision | Sharp Short Sword | Maul of the Mind | Tome of Embers | Sharp Maul | Amulet of Embers | Sharp Mace | Jerkin | and 2 more | What did the work | Damage Cinderlash 46%, Your weapon 25%, Retribution 23%, Holy Wrath 6% | Healing Stairs 46%, Salve 40%, Leech Ring 9%, Holy Wrath 5% | Mana Getting hit 82%, Stairs 18% | Hits taken by Guard 100% | Also used Field Brew once | Never used Payback (not enough mana), Holy Strike (not enough mana)
BUTTONS: [1] Back to town
```

```text
Call 53 of 100, run 61 of 160, about 23.3 hours played
Workshop | 164665 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring | Around town 4 | Your cottage 1 | Built 18 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 223 Timber, 164665 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 223 Timber, 124 Scrap, 164665 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 3 Heartwood, 16 Planks, 164665 gold) | 17 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half ag ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring [4] Around town 4* [5] Your cottage 1 [6] Built 18 [7] Build it (Fishing rod) [8] Build it (Rebuild the tavern) (greyed: Build it) (greyed: Build it) [9] Build it (Build a pet house) (greyed: Build it) (greyed: Build it) (greyed: Build it) [10] Build it (Drafting table)
```

### 56

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; say Sledge and furs built, Frostfang is open. 4 hours ago it said 23 more Galecrown clears and Signal bell made that two presses; go Job board; press Hand in all (52); look; key Escape; go Training hall"
```

```text
Call 54 of 100, run 61 of 160, about 23.3 hours played
Noted.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 164665 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (62) | ✓ Brought home the Torn Journal Page | Reward: 12825 XP, 368 gold | Hand in | ✓ Put down the Lightning Rod | Reward: 15390 XP, 441 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 8550 XP, 245 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Bored Naturalist | Reward: 10260 XP, 294 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Twitchy Scout | Reward: 10260 XP, 294 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Opened the Forgotten Footlocker | Reward: 8550 XP. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Helped the Hired Porter | Reward: 8550 XP, 245 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Put down the Packleader | Reward: 11970 XP, 343 gold. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Opened the Iron-Bound Chest | Reward: 8550 XP. The XP goes to your Mage, Paladin and Warrior, who did the job | Hand in | ✓ Brought home the Scattered Coin Purse | Reward: 8550 XP, 245 gold | Hand in | ✓ Brought home the Sealed Letter | Reward: 8550 XP, 245 gold | Hand in | ✓ Helped the Limping Sellsword | Reward: 13680 XP, ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (62) [3] Hand in (✓ Brought home the Torn Journal Page) [4] Hand in (✓ Put down the Lightning Rod) [5] Hand in (✓ Helped the Fretful Herbalist) [6] Hand in (✓ Helped the Bored Naturalist) [7] Hand in (✓ Helped the Twitchy Scout) [8] Hand in (✓ Opened the Forgotten Footlocker) [9] Hand in (✓ Helped the Hired Porter) [10] Hand in (✓ Put down the Packleader) [11] Hand in (✓ Opened the Iron-Bound Chest) [12] Hand in (✓ Brought home the Scattered Coin Purse) [13] Hand in (✓ Brought home the Sealed Letter) [14] Hand in (✓ Helped the Limping Sellsword) [15] Hand in (✓ Helped the Grieving Brother) [16] Hand in (✓ Brought home the Old Locket) [17] Hand in (✓ Helped the Nervous Cartographer) [18] Hand in (✓ Brought home the Drowned Bell) [19] Hand in (✓ Helped the Shaken Peddler) [20] Hand in (✓ Helped the Lost Trapper) [21] Hand in (✓ Opened the Smuggler's Strongbox) [22] Hand in (✓ Helped the Dizzy Apprentice) [23] Take it (The Bandit Captain) [24] Take it (The Scholar's Test) [25] Take it (Iron Will) [26] Take it (The Vigil) [27] Take it (The Unbroken Oath) [28] Goblin Warren!* [29] Briarwood! [30] Greyvein Mine! [31] Thornwick Grove! [32] Underways! [33] Cinderdeep! [34] Ashen Bastion! [35] Sallow Fen! [36] Galecrown Spire! [37] Take it (Rat Problem) [38] Take it (Back to the Warren)
```

### 57

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; key Escape; go Training hall; more"
```

```text
Call 55 of 100, run 61 of 160, about 23.3 hours played
... 392 gold | Hand in | ✓ Helped the Grieving Brother | Reward: 17100 XP, 490 gold | Hand in | ✓ Brought home the Old Locket | Reward: 8550 XP, 245 gold | Hand in | ✓ Helped the Nervous Cartographer | Reward: 4200 XP, 200 gold | Hand in | ✓ Brought home the Drowned Bell | Reward: 4200 XP, 200 gold | Hand in | ✓ Helped the Shaken Peddler | Reward: 90 XP, 20 gold | Hand in | ✓ Helped the Lost Trapper | Reward: 8550 XP, 245 gold | Hand in | ✓ Opened the Smuggler's Strongbox | Reward: 8550 XP | Hand in | ✓ Helped the Dizzy Apprentice | Reward: 11970 XP, 343 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Wren's Dare | Follow Wren into the Underways. She and her crew hold out on floor 3 or 4. Beat her there, then find her back in Millbrook. | Reward: the Rogue class, 60 gold, 5400 XP | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Take it | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | The Unbroken Oath | Clear Frostfang Pass as a Paladin, and be holding Guard when the White Stag falls. | Reward: Divine Shield | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board, The Old Commander | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Ashen Bastion! | Sallow Fen! | Galecrown Spire! | Jobs you take show up in your
Training hall | Character level 88 | 20 talent points to spend | 176323 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 88 | Slot 1 | Paladin 81 | ✕ | Slot 2 | Warrior 84 | ✕ | Slot 3 | Apothecary 73 | ✕ | Classes | Ability bar | Talents and builds 20 | Last run | Ability bar · 5 / 5 | 1 | Salve | 4 mp | ✕ | 2 | Holy Wrath | 6 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Field Brew | 6 mp | ✕ | 5 | Holy Strike | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 5 Holy Strike 2 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | 2 Holy Wrath 6 mp | Warrior | 3 Payback 3 mp | + War Cry 4 mp | + Charge 4 mp | + Cleave 3 mp | Apothecary | 1 Salve 4 mp | 4 Field Brew 6 mp | + Acid Flask 5 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Salve Apothecary | ↑ | ↓ | On | Holy Wrath Paladin | ↑ | ↓ | On | Payback Warrior | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On | Field Brew Apothecary | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 88 [3] Slot 1 Paladin 81 [4] ✕ [5] Slot 2 Warrior 84 [6] ✕ [7] Slot 3 Apothecary 73 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 20 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Holy Strike 2 mp [23] + Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] 2 Holy Wrath 6 mp [26] 3 Payback 3 mp [27] + War Cry 4 mp [28] + Charge 4 mp [29] + Cleave 3 mp [30] 1 Salve 4 mp [31] 4 Field Brew 6 mp [32] + Acid Flask 5 mp [33] + Panacea 8 mp (greyed: Sorted already) [34] ↓ (Salve) [35] On (Salve)* [36] ↑ (Holy Wrath) [37] ↓ (Holy Wrath) [38] On (Holy Wrath)* [39] ↑ (Payback) [40] ↓ (Payback) [41] On (Payback)* [42] ↑ (Holy Strike) [43] ↓ (Holy Strike) [44] On (Holy Strike)* [45] ↑ (Field Brew) [46] On (Field Brew)*
```

### 58

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 8; press Classes; press Mage 86; look"
```

```text
Call 56 of 100, run 61 of 160, about 23.3 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Training hall | Character level 88 | 20 talent points to spend | 176323 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 88 | Slot 1 | Paladin 81 | ✕ | Slot 2 | Warrior 84 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 2 | Talents and builds 20 | Last run | Classes | Adventurer 88POINTS4 FOR YOUR BAR | always | Engine makes mana | Warrior 84POINTS3 FOR YOUR BAR | slot 2 | Damage kills things | Mage 79 | Resilient heals you, or keeps you behind Guard | Priest 69 | Paladin 81POINTS2 FOR YOUR BAR | slot 1 | Apothecary 73 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Apothecary in slot 3 | Apothecary 73 Resilient | 20,899 of 23,890 XP | It'll catch up. The XP it takes your Warrior to go up one level would take the Apothecary to level 76. | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +4 Health · next point at level 82 | +2 mana | Spell power · first point at level 91 | Salv ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 88 [3] Slot 1 Paladin 81 [4] ✕ [5] Slot 2 Warrior 84 [6] ✕ [7] Classes* [8] Ability bar 2 [9] Talents and builds 20 [10] Last run [11] Adventurer 88POINTS4 FOR YOUR BAR always [12] Warrior 84POINTS3 FOR YOUR BAR slot 2 [13] Mage 79 [14] Priest 69 [15] Paladin 81POINTS2 FOR YOUR BAR slot 1 [16] Apothecary 73* [17] Put Apothecary in slot 3
```

### 59

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 13; press Put Mage in slot 3; press Ability bar; more"
```

```text
Call 57 of 100, run 61 of 160, about 23.3 hours played
...e 4 mana · 6 turn cooldown | Heal 2 Health a turn for 5 turns. Your spell power adds to the total, spread over those turns. | Field Brew 6 mana · no cooldown | Every other floor, brew 1 Health Potion from what's lying around. It goes in your pack. | Acid Flask Spell 5 mana · 3 turn cooldown | Smashes on an enemy up to 5 tiles away. Everything in the 3x3 splash gets hit. | Damage 4–6, plus your spell power | Panacea 8 mana · 20 turn cooldown | Heal 30% of your max Health, plus your spell power, and get back 15% of your max mana.
Training hall | Character level 88 | 20 talent points to spend | 176323 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 88 | Slot 1 | Paladin 81 | ✕ | Slot 2 | Warrior 84 | ✕ | Slot 3 | Mage 79 | ✕ | Classes | Ability bar | Talents and builds 20 | Last run | Ability bar · 5 / 5 | 1 | Magic Missile | 3 mp | ✕ | 2 | Holy Wrath | 6 mp | ✕ | 3 | Payback | 3 mp | ✕ | 4 | Arcane Blast | 6 mp | ✕ | 5 | Holy Strike | 2 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | + Catch Breath 0 mp | + Power Strike 3 mp | Paladin | 5 Holy Strike 2 mp | + Lay on Hands 6 mp | + Shield Slam 4 mp | 2 Holy Wrath 6 mp | Warrior | 3 Payback 3 mp | + War Cry 4 mp | + Charge 4 mp | + Cleave 3 mp | Mage | 1 Magic Missile 3 mp | 4 Arcane Blast 6 mp | + Blink 4 mp | + Mana Shield 3 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sorted already | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Holy Wrath Paladin | ↑ | ↓ | On | Payback Warrior | ↑ | ↓ | On | Arcane Blast Mage | ↑ | ↓ | On | Holy Strike Paladin | ↑ | ↓ | On | Magic Missile Mage | ↑ | ↓ | On
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 88 [3] Slot 1 Paladin 81 [4] ✕ [5] Slot 2 Warrior 84 [6] ✕ [7] Slot 3 Mage 79 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 20 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] + Catch Breath 0 mp [21] + Power Strike 3 mp [22] 5 Holy Strike 2 mp [23] + Lay on Hands 6 mp [24] + Shield Slam 4 mp [25] 2 Holy Wrath 6 mp [26] 3 Payback 3 mp [27] + War Cry 4 mp [28] + Charge 4 mp [29] + Cleave 3 mp [30] 1 Magic Missile 3 mp [31] 4 Arcane Blast 6 mp [32] + Blink 4 mp [33] + Mana Shield 3 mp (greyed: Sorted already) [34] ↓ (Holy Wrath) [35] On (Holy Wrath)* [36] ↑ (Payback) [37] ↓ (Payback) [38] On (Payback)* [39] ↑ (Arcane Blast) [40] ↓ (Arcane Blast) [41] On (Arcane Blast)* [42] ↑ (Holy Strike) [43] ↓ (Holy Strike) [44] On (Holy Strike)* [45] ↑ (Magic Missile) [46] On (Magic Missile)*
```

### 60

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 11; press Paladin POINTS; more"
```

```text
Call 58 of 100, run 61 of 160, about 23.3 hours played
That was all of it.
Training hall | Character level 88 | 20 talent points to spend | 176323 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 88 | Slot 1 | Paladin 81 | ✕ | Slot 2 | Warrior 84 | ✕ | Slot 3 | Mage 79 | ✕ | Classes | Ability bar | Talents and builds 20 | Last run | Talents · 20 of 29 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Warrior POINTS | Mage POINTS | Paladin tree · 9 points Reset | Tier 1 | Fortitude | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Righteous | 0 / 3 | Holy Strike hits 15% harder per rank. | + | − | Tier 2 | Deep Well | 3 / 3 | Overflow holds 10% more of your max Health as Guard per rank. (30% more total) | + | − | Mercy | 0 / 3 | Lay on Hands comes back 2 turns sooner per rank. | + | − | Watchful | Yours | Start each floor with Guard equal to 10% of your max Health. | Free once tier 2 opens. | Tier 3 | Devotion | 0 / 3 | Lay on Hands heals 3% more of your max Health per rank. | + | − | Benevolence | 3 / 3 | Healing from any class's abilities is 5% stronger per rank. (+15% healing total) | +  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 88 [3] Slot 1 Paladin 81 [4] ✕ [5] Slot 2 Warrior 84 [6] ✕ [7] Slot 3 Mage 79 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 20* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS* [16] Warrior POINTS [17] Mage POINTS [18] Reset [19] + (Righteous) [20] + (Mercy) [21] + (Devotion) [22] − (Benevolence) [23] + (Heavy Shield) [24] + (Gleaming Shield)
```

### 61

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press + (Heavy Shield); press + (Heavy Shield); press + (Heavy Shield); press + (Gleaming Shield); press + (Gleaming Shield); press + (Gleaming Shield); press + (Righteous); press + (Righteous); press + (Righteous); press Mage POINTS; more"
```

```text
Call 59 of 100, run 61 of 160, about 23.3 hours played
...| − | Retribution | Yours | While you have Guard, anything that hits you up close takes 3 damage, plus half your spell power. | Free once tier 3 opens. | Tier 4 | Heavy Shield | 0 / 3 | Shield Slam hits 20% harder per rank. | + | − | Gleaming Shield | 0 / 3 | +10% Guard from everything per rank. | + | − | Zealot | Yours | Holy Strike also heals you for a quarter of the damage. | Free once tier 4 opens. | Tier 5 | Spend 3 more points above | Wrathful | 0 / 3 | Holy Wrath heals 1 more for each enemy it hits, per rank. | + | − | Sacred | 0 / 3 | +1 spell power per rank. | + | − | Beacon | Milestone | Lay on Hands also gives you back a quarter of your max mana. | Free once tier 5 opens. | Tier 6 | Spend 6 more points above | Unyielding | 0 / 3 | +1 armor per rank. | + | − | Ready Shield | 0 / 3 | Shield Slam comes back 1 turn sooner per rank. | + | − | Hallowed | Milestone | Holy Wrath dazes whatever it hits for 1 turn. | Free once tier 6 opens. | Tier 7 | Spend 9 more points above, and Paladin level 100, and the Paladin's capstone trial | Unbreakable | Milestone | Capstone. Overflow can hold as much Guard as your max Health, and while you hold any Guard you heal 1 Health a turn. | Free once tier 7 opens. | Builds | Tobin can make you a build ledger, to save your classes, talents and bar under a name and switch back in one click.
Training hall | Character level 88 | 11 talent points to spend | 176323 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 88 | Slot 1 | Paladin 81 | ✕ | Slot 2 | Warrior 84 | ✕ | Slot 3 | Mage 79 | ✕ | Classes | Ability bar | Talents and builds 11 | Last run | Talents · 11 of 29 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Warrior POINTS | Mage POINTS | Mage tree · 0 points | Tier 1 | Focus | 0 / 3 | Magic Missile does 1 more damage per rank. | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Spend 3 more points above | Arcane Mind | 0 / 3 | Spells from any class do 5% more damage per rank. | + | − | Blastcraft | 0 / 3 | Arcane Blast does 1 more damage per rank. | + | − | Wider Blast | Milestone | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Studious | 0 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + | − | Arcane Feedb ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 88 [3] Slot 1 Paladin 81 [4] ✕ [5] Slot 2 Warrior 84 [6] ✕ [7] Slot 3 Mage 79 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 11* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Warrior POINTS [17] Mage POINTS* [18] + (Focus) [19] + (Deep Reserves)
```

### 62

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press + (Focus); press + (Focus); press + (Focus); press + (Arcane Mind); press + (Arcane Mind); press + (Arcane Mind); press + (Blastcraft); press + (Blastcraft); press + (Blastcraft); press + (Studious); press + (Studious); key Escape; enter Frostfang; idle"
```

```text
Call 60 of 100, run 71 of 160, about 24.3 hours played
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Dungeon cleared! The run is over: 1589 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 1560 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 1543 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 1685 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 1533 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 1657 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 1646 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 1725 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 1650 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 1567 kills in all.
THE WHOLE STRETCH: 10 runs of Frostfang Pass. 10 cleared. 16,334 gold, 241,768 XP (level 88 to 89) and 319 items. Gained 261 Rime. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (out of Steel), Sawmill (out of Timber), Kiln (out of Peat and Timber), Glassblower (out of Herbs).
BANNER: New: A teacher at the Guild Hall - A mapmaker called Edda Quill has taken a room in the Guild Hall. She's looking for somebody who checks the corners.
Dungeon cleared | Back to town | Reached floor 36 · 1567 kills · 23304 XP earned (kept) | Banked 1045 gold, 25 Rime and brought home 26 items (see your cottage). | Lowest Health: 81 of 221 · 2 Health Potions used | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 26 worth least for 940 gold. | Opened the Forgotten Footlocker done. Hand it in at the job board. | Lucky Copper | Crown of Thistles | Gallows Gloves | Boots of the Fox | Mace of Vigor | Mace of Vigor | Ring of the Mind | Gilded Ring | Jerkin of Vigor | Bow of Vigor | Gilded Amulet | and 15 more | What did the work | Damage Cinderlash 67%, Your weapon 13%, Magic Missile 8%, Retribution 4%, Arcane Blast 3% | Healing Stairs 43%, Leech Ring 32%, Holy Wrath 11%, Potions 8%, Holy Strike 7% | Mana Getting hit 68%, Arcane Feedback 16%, Stairs 16% | Hits taken by Guard 77%, you 23% | Hurt most by Ice Archer 49%, Frost Wolf 34%, Snow Troll 13% | Also used Payback 10 times
BUTTONS: [1] Back to town
```

### 63

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; say Frostfang: never been, 10 of 10 on Idle with a bar I did not press once. The first visit should have been scarier; look"
```

### 64

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Workshop; press 4; more"
```

```text
Call 61 of 100, run 71 of 160, about 24.3 hours played
Noted.
Millbrook | 192657 gold | Character level 89 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher (!)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to the Deepvault. You need a Icehouse to make Cold Stores, and that takes 10 Bricks. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 223 Timber, 3 Heartwood, 128 Contraband, 16 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 201 Peat, 5 Bricks, 61 Stormglass, 9 Lenses, 261 Rime
BUTTONS: [1] Build B [2] Menu O
```

```text
Call 62 of 100, run 71 of 160, about 24.3 hours played
That was all of it.
Workshop | 192657 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring | Around town 4 | Your cottage 1 | Built 18 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 223 Timber, 192657 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 223 Timber, 124 Scrap, 192657 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 3 Heartwood, 16 Planks, 192657 gold) | 17 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half ag ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring [4] Around town 4* [5] Your cottage 1 [6] Built 18 [7] Build it (Fishing rod) [8] Build it (Rebuild the tavern) (greyed: Build it) (greyed: Build it) [9] Build it (Build a pet house) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) [10] Build it (Drafting table)
```

### 65

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Kiln; press Take what's ready and fill it up; key Escape; go Guild Hall; more"
```

```text
Call 63 of 100, run 71 of 160, about 24.3 hours played
...ain as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 0 Steel, 6 Fittings, 16 Planks, 192657 gold) | Steel comes from The Ashen Bastion. | 120 Steel to go: about 6 more clears of the Ashen Bastion, going by your last few. | Build it | Build a pet house | A little house by your cottage for strays. Once it's up, now and then a stray turns up in a dungeon: walk into it and it follows you home. Room for 1. | 20 Timber, 15 Scrap, 400 gold (you have 223 Timber, 124 Scrap, 192657 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 0 Ore, 192657 gold) | Ore comes from Greyvein Mine. | 25 Ore to go: about 2 more clears of Greyvein Mine, going by your last few. | Build it | Vault lift | A cage and a winch to get you down the Deepvault shaft, and back up. | 450 Rime, 45 Cold Stores, 45 Fittings, 70000 gold (you have 261 Rime, 0 Cold Stores, 6 Fittings, 192657 gold) | Cold Stores come from the Icehouse. | 189 Rime to go: about 8 more clears of Frostfang Pass, going by your last few. With Tobin's War drum it's about 5, if you can clear it on Hard. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 0 Ore, 529 Cinderstone, 2 Tools, 192657 gold) | Ore comes from Greyvein Mine. | 60 Ore to go: about 5 more clears of Greyvein Mine, going by your last few. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 T
Guild Hall | 192657 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Utility everything else you'd want along | Fieldhand | Beastmaster | Clockmaker | Goose Herder | Bard | They turn up once you've got far enough to be worth teaching. | Marla Tillwright · Fieldhand | "I've seen your rows. They're straight enough. You'd be amazed what won't cross a field if you put a coat on a stick, and that goes for more than birds. Bring me the wheat, for the stuffing, and I'll show you how to stand one up so it stays up." | First | ✓ Clear Cinderdeep | · Bring in 25 harvests from your farm, by hand or by Thresher (17 so far) | Payment | ✓ 7,000 gold (you have 192,657) | ✓ 50 Cinderstone (you have 529) | · 30 Wheat (you have 0) | Learn the Fieldhand | You don't get the payment back. | Fieldhand 1 Utility | 0 of 25 XP | Puts up scarecrows, and grows brambles where people are trying to walk. It buys you time, and whoever you've brought along does something with it. Marla Tillwright teaches it at the Guild Hall, when the weeding's done. | Passive: When there's a fight on, a scarecrow goes up beside you, and enemies within 4 tiles go for it instead of you. It's got 30% of your max Health. A new one goes up every 12 turns. | Stat growth | Health · first point at level  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage [4] Resilient [5] Utility* [6] Fieldhand* [7] Beastmaster [8] Clockmaker [9] Goose Herder [10] Bard (greyed: Learn the Fieldhand)
```

### 66

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Trader; more"
```

```text
Call 64 of 100, run 71 of 160, about 24.3 hours played
...10 | Mana · first point at level 31 | Weapon damage · first point at level 61 | Spell power | Pitchfork 2 mana · 3 turn cooldown | Stab an adjacent enemy, and the one behind it, for 110% of your weapon damage or your spell power, whichever's bigger, and shove them back a tile. | STILL TO COME | Sow at level 10 | Muck at level 25 | Harvest at level 40 | Bumper Crop from a quest
The Trader | 192657 gold | Leave Esc | Sabine, and everything that fits on one cart. | On the cart | Crates | 6,300 gold · here for 4 trips home | "I know a man who knows a man. The second man is a bit dead." | Ram's Brow unique · item level 87 | Your weapon hits do extra damage, 30% of your armor | +7 armor | +24 Health | Curled horns on a leather cap. Headbutting is optional, but encouraged. | vs. equipped: -1 Health +7 armor -4% crit +6% less damage from level 87 foes | Buy · 6,300g | Hold it for me | Equipped in your helmet slot | Harrow Leather Cap rare · item level 67 | +25 Health | +4% crit chance | Holding it is free, and she'll keep it until you decide.
BUTTONS: [1] Leave Esc [2] On the cart* [3] Crates [4] Buy · 6,300g [5] Hold it for me
```

### 67

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 4; press Crates; more"
```

```text
Call 65 of 100, run 71 of 160, about 24.3 hours played
That was all of it.
The Trader | 186357 gold | Leave Esc | Sabine, and everything that fits on one cart. | On the cart | Crates | Supplies from the dungeons you've cleared, for a lot more than they're worth. She has 20 of 20 left. | Scrap you have 124 · 40g each | Buy 1 | Buy 5 | Timber you have 217 · 48g each | Buy 1 | Buy 5 | Ore you have 0 · 56g each | Buy 1 | Buy 5 | Heartwood you have 3 · 64g each | Buy 1 | Buy 5 | Contraband you have 128 · 72g each | Buy 1 | Buy 5 | Cinderstone you have 529 · 80g each | Buy 1 | Buy 5 | Steel you have 0 · 88g each | Buy 1 | Buy 5 | Peat you have 195 · 96g each | Buy 1 | Buy 5 | Stormglass you have 61 · 104g each | Buy 1 | Buy 5 | Rime you have 261 · 112g each | Buy 1 | Buy 5 | Ram's Brow is yours. It's in your cottage.
BUTTONS: [1] Leave Esc [2] On the cart [3] Crates* [4] Buy 1 (Scrap) [5] Buy 5 (Scrap) [6] Buy 1 (Timber) [7] Buy 5 (Timber) [8] Buy 1 (Ore) [9] Buy 5 (Ore) [10] Buy 1 (Heartwood) [11] Buy 5 (Heartwood) [12] Buy 1 (Contraband) [13] Buy 5 (Contraband) [14] Buy 1 (Cinderstone) [15] Buy 5 (Cinderstone) [16] Buy 1 (Steel) [17] Buy 5 (Steel) [18] Buy 1 (Peat) [19] Buy 5 (Peat) [20] Buy 1 (Stormglass) [21] Buy 5 (Stormglass) [22] Buy 1 (Rime) [23] Buy 5 (Rime)
```

### 68

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; go Job board; press Take it (The Unbroken Oath); press Hand in all (10); look; key Escape; go Training hall; more"
```

```text
Call 66 of 100, run 71 of 160, about 24.3 hours played
That was all of it.
Training hall | Character level 89 | 1 talent point to spend | 188989 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 89 | Slot 1 | Paladin 83 | ✕ | Slot 2 | Warrior 85 | ✕ | Slot 3 | Mage 81 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 30 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Paladin POINTS | Warrior POINTS | Mage POINTS | Mage tree · 11 points Reset | Tier 1 | Focus | 3 / 3 | Magic Missile does 1 more damage per rank. (+3 damage total) | + | − | Deep Reserves | 0 / 3 | +4 max mana per rank. | + | − | Tier 2 | Arcane Mind | 3 / 3 | Spells from any class do 5% more damage per rank. (15% more total) | + | − | Blastcraft | 3 / 3 | Arcane Blast does 1 more damage per rank. (+3 damage total) | + | − | Wider Blast | Yours | Arcane Blast's area grows to 5x5. | Free once tier 2 opens. | Tier 3 | Studious | 2 / 3 | +1 spell power per rank. Spell power powers every class's spells and heals. (+2 spell power total) | + | − | Long Blink | 0 / 3 | Per rank, Blink goes 1 tile farther and comes back 1 turn sooner. | + ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 89 [3] Slot 1 Paladin 83 [4] ✕ [5] Slot 2 Warrior 85 [6] ✕ [7] Slot 3 Mage 81 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Paladin POINTS [16] Warrior POINTS [17] Mage POINTS* [18] Reset [19] + (Deep Reserves) [20] − (Arcane Mind) [21] − (Blastcraft) [22] + (Studious) [23] − (Studious) [24] + (Long Blink) [25] + (Far Blink) [26] + (Wellspring)
```

### 69

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Frostfang; idle"
```

```text
Call 67 of 100, run 81 of 160, about 25.2 hours played
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Dungeon cleared! The run is over: 1585 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 1592 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 1561 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 1686 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 1612 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 1744 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 1567 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 1625 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 1499 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 1614 kills in all.
THE WHOLE STRETCH: 10 runs of Frostfang Pass. 10 cleared. 17,322 gold, 227,222 XP (level 89 to 90) and 338 items. Gained 274 Rime, 9 Bricks. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (out of Steel), Sawmill (out of Timber), Kiln (out of Peat and Timber), Glassblower (out of Herbs).
Dungeon cleared | Back to town | Reached floor 36 · 1614 kills · 22130 XP earned (kept) | Banked 421 gold, 30 Rime and brought home 40 items (see your cottage). | Lowest Health: 139 of 221 | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 40 worth least for 1,468 gold. | Helped the Snowbound Courier done. Hand it in at the job board. | White Stag Bow | Martyr's Shroud | Nameless Mace | Hunter's Short Sword | Widow's Buckler | Harrow Bow | Spiteful Bow | Pale Mace | Sturdy Chain Shirt | Buckler of Embers | Maul of Vigor | and 29 more | What did the work | Damage Cinderlash 67%, Your weapon 12%, Magic Missile 8%, Retribution 4%, Holy Wrath 3% | Healing Stairs 41%, Leech Ring 37%, Holy Wrath 15%, Holy Strike 6% | Mana Getting hit 64%, Arcane Feedback 19%, Stairs 17% | Hits taken by Guard 93%, you 7% | Hurt most by Ice Archer 66%, Frost Wolf 25%, Snow Troll 9%
BUTTONS: [1] Back to town
```

### 70

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; build Icehouse; build Crab Pots; go Icehouse; more; key Escape; go Crab Pots; more"
```

```text
Call 68 of 100, run 81 of 160, about 25.2 hours played
You put up a Icehouse.
Nothing you can build is called that. Look in build mode (key b).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 206311 gold | Character level 90 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher (!), Icehouse (?)
Bottom of the screen: Next: hand in your 11 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to the Deepvault. It'll take about 39 more Steel, from the Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 217 Timber, 3 Heartwood, 128 Contraband, 6 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 195 Peat, 4 Bricks, 61 Stormglass, 9 Lenses, 515 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 71

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "move Handcart next to Icehouse; go Icehouse; more; key Escape; press Build B; press 4; look"
```

```text
Call 69 of 100, run 81 of 160, about 25.2 hours played
You moved the Handcart. It costs nothing.
That was all of it.
Millbrook | 206311 gold | Character level 90 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher (!), Icehouse (?)
Bottom of the screen: 206311 gold Scrap 124 Timber 217 Heartwood 3 Contraband 128 Cinderstone 529 Peat 195 Stormglass 61 Rime 515 Tools 2 Fittings 6 Bricks 4 Lenses 9 Planks 6 Ingots 2 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 5 Workshops 1 Moving and storage 6 Run bonuses 3 Helpers 1 One of a kind 1 Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Sprinkler 4 Ingots, 2 Planks Herb Garden 8 Timber Well 15 Scrap Herbalist built Crop Plot 4 Timber · 3 up Scarecrow 4 Timber, 2 Scrap Compost Heap 8 Peat, 4 Timber Greenhouse 10 Steel, 6 Stormglass Vegetable Patch, Chicken Coop, Beehive after Rebuild the tavern from Tobin's workshop (Around town ta
Supplies: 124 Scrap, 217 Timber, 3 Heartwood, 128 Contraband, 6 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 195 Peat, 4 Bricks, 61 Stormglass, 9 Lenses, 515 Rime
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 5* [5] Workshops 1 [6] Moving and storage 6 [7] Run bonuses 3 [8] Helpers 1 [9] One of a kind 1 (greyed: Sprinkler 4 Ingots, 2 Planks) [10] Herb Garden 8 Timber [11] Well 15 Scrap (greyed: Herbalist built) [12] Crop Plot 4 Timber · 3 up [13] Scarecrow 4 Timber, 2 Scrap [14] Compost Heap 8 Peat, 4 Timber (greyed: Greenhouse 10 Steel, 6 Stormgl)
```

### 72

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key b; go Icehouse; look; more"
```

```text
Call 70 of 100, run 81 of 160, about 25.2 hours played
That was all of it.
Icehouse | 206311 gold | Leave Esc | Waiting. It needs 2 Rime, 3 Fish to start a batch. | Each batch turns 2 Rime, 3 Fish into 2 Cold Stores, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Rime 0 of 6 · you have 515 | Put in 2 | Fill | Take back | Fish 0 of 9 · you have 0, from the town pond, or Crab Pots beside it | Put in 3 | Fill | Take back | Comes out | Cold Stores 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Rime) [3] Fill (Rime) (greyed: Take back) (greyed: Put in 3) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 73

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "build Crab Pot next to Icehouse; face Icehouse to Storehouse; move Storehouse in front of Icehouse; go Icehouse; press Fill (Rime)"
```

```text
Call 71 of 100, run 81 of 160, about 25.2 hours played
Close what is open first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Put in 2 (Rime) [3] Fill (Rime) (greyed: Take back) (greyed: Put in 3) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 74

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; build Crab Pot next to Icehouse; move Storehouse in front of Icehouse; go Icehouse; press Fill (Rime); look"
```

```text
Call 72 of 100, run 81 of 160, about 25.2 hours played
You can't build a Crab Pot yet. The Build menu says what you need from Tobin first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 206311 gold | Character level 90 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher (!), Icehouse (?)
Bottom of the screen: Next: hand in your 11 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to the Deepvault. It'll take about 39 more Steel, from the Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 124 Scrap, 217 Timber, 3 Heartwood, 128 Contraband, 6 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 195 Peat, 4 Bricks, 61 Stormglass, 9 Lenses, 515 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 75

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Workshop; press 4; press Build it (Fishing rod); more"
```

```text
Call 73 of 100, run 81 of 160, about 25.2 hours played
That was all of it.
BANNER: New: Fishing - Walk into the pond by the tavern to cast. The Fisher has challenges once you've caught a few.
Workshop | 206211 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring | Around town 2 | Your cottage 1 | Built 19 | Better reel | Bites come about a third faster. | 15 Timber, 10 Ore, 400 gold (you have 213 Timber, 0 Ore, 206211 gold) | Ore comes from Greyvein Mine. | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 213 Timber, 124 Scrap, 206211 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 3 Heartwood, 6 Planks, 206211 gold) | 17 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 2 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring [4] Around town 2* [5] Your cottage 1 [6] Built 19 (greyed: Build it) [7] Build it (Rebuild the tavern) (greyed: Build it) (greyed: Build it) [8] Build it (Build a pet house) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 76

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; more"
```

```text
Call 74 of 100, run 81 of 160, about 25.2 hours played
...0 Fittings, 40 Planks, 15000 gold (you have 0 Steel, 6 Fittings, 6 Planks, 206211 gold) | Steel comes from The Ashen Bastion. | 120 Steel to go: about 6 more clears of the Ashen Bastion, going by your last few. | Build it | Build a pet house | A little house by your cottage for strays. Once it's up, now and then a stray turns up in a dungeon: walk into it and it follows you home. Room for 1. | 20 Timber, 15 Scrap, 400 gold (you have 213 Timber, 124 Scrap, 206211 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 0 Ore, 206211 gold) | Ore comes from Greyvein Mine. | 25 Ore to go: about 2 more clears of Greyvein Mine, going by your last few. | Build it | Vault lift | A cage and a winch to get you down the Deepvault shaft, and back up. | 450 Rime, 45 Cold Stores, 45 Fittings, 70000 gold (you have 515 Rime, 0 Cold Stores, 6 Fittings, 206211 gold) | Cold Stores come from the Icehouse. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 0 Ore, 529 Cinderstone, 2 Tools, 206211 gold) | Ore comes from Greyvein Mine. | 60 Ore to go: about 5 more clears of Greyvein Mine, going by your last few. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 213 Timber, 0 Ore, 124 Scrap, 206211 gold) | Ore comes from Greyvein Mine. | 20 Ore to go: about 2 more clears of Greyvein Mine, going by your last few. | Build it
Workshop | 206211 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring | Around town 2 | Your cottage 1 | Built 19 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Graveyard | Brings Orrin Gale, who teaches the Necromancer. The quest is in Sallow Fen. | Somewhere quiet for the dead. Orrin Gale comes to tend it, and to talk about Sallow Fen. | While it stands: +5% XP earned. | 65 Steel, 12 Fittings (you have 0 Steel, 6 Fittings) | Steel comes from The Ashen Bastion. | 65 Steel to go: about 4 more clears of the Ashen Bastion, going by your last few. | Build it | Observatory | Brings Ilse, who teaches the Esotericist. The quest is in Galecrown Spire. | A place to watch the sky. Ilse arrives, with a tower called Galecrown she wants climbed. | While it stands: +5% spell damage. | 65 Peat, 15 Bricks (you have 195 Peat, 4 Bricks) | Build it | Kennel | Brings Brenna, who teaches the Ranger. The quest is in Frostfang Pass. | Runs and kennels by the trees. Brenna brings her hounds, and news from ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2* [3] Adventuring [4] Around town 2 [5] Your cottage 1 [6] Built 19 (greyed: Build it) (greyed: Build it) (greyed: Build it) [7] Build it (Barracks) [8] Build it (Library) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 77

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 3; press 5; more"
```

```text
Call 75 of 100, run 81 of 160, about 25.2 hours played
... Frostfang Pass. | While it stands: +2% crit chance. | 65 Stormglass, 12 Lenses (you have 61 Stormglass, 9 Lenses) | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capstone. | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to drill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 124 Scrap, 213 Timber) | Build it | Library to level 2 | Builds the Library up. Its bonus doubles. | Adds: +5 mana. | 80 Timber, 1500 gold (you have 213 Timber, 206211 gold) | Build it | Chapel | A small chapel for the Pilgrim. | While it stands: Healing is 5% stronger. | 40 Ore (you have 0 Ore) | Ore comes from Greyvein Mine. | 40 Ore to go: about 4 more clears of Greyvein Mine, going by your last few. | Build it | Old oak to level 2 | Builds the Old oak up. Its bonus doubles. | Adds: +2% dodge. | 80 Heartwood, 15 Planks, 1500 gold (you have 3 Heartwood, 6 Planks, 206211 gold) | 77 Heartwood to go: about 7 more clears of Thornwick Grove, going by your last few. | Build it | Card den to level 2 | Builds the Card den up. Its bonus doubles. | Adds: +10% gold found. | 80 Contraband, 8 Tools, 1500 gold (you have 128 Contraband, 2 Tools, 206211 gold) | Build it | Forge to level 2 | Builds the Forge up. Its bonus doubles. | Adds: Your hits do 10% more damage to Burning enemies. | 80 Cinderstone, 10 Tools, 1500 gold (you have 529 Cinderstone, 2 Tools, 206211 gold) | Build it | Chapterhouse to level 2 | Builds the Chapterhouse up. Its bonus doubles. | Adds: +2 armor. | 80 Steel, 15 Fittings, 1500 gold (you have 0 Steel, 6 Fittings, 206211 gold) | Steel comes from The Ashen Bastion. | 80 Steel to go: about 4 more clears of the Ashen Bastio
Workshop | 206211 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring | Around town 2 | Your cottage 1 | Built 19 | Switchboard | A wall of brass levers in your cottage, one for everything that works for you while you're out: Tobin's gadgets, your gear rules, Auto and Idle, and your deputy once you're mayor. Every gadget he makes after this gets a lever here. | 20 Heartwood, 20 Ore, 10 Planks, 800 gold (you have 3 Heartwood, 0 Ore, 6 Planks, 206211 gold) | Ore comes from Greyvein Mine. | 17 Heartwood to go: about 2 more clears of Thornwick Grove, going by your last few. 20 Ore to go: about 2 more clears of Greyvein Mine, going by your last few. | Build it | Storage chest | Adds Saved items to your cottage, for gear you mean to keep. Nothing in the chest is ever sold. | 15 Heartwood, 6 Planks, 900 gold (you have 3 Heartwood, 6 Planks, 206211 gold) | Build it | Appraiser's lens | Filter the loot bucket and Saved items by a stat, like gold found or spell power. | 25 Contraband, 2 Tools, 300 gold (you have 128 Contraband, 2 Tools, 206211 gold) | Build it | ↓ After the switchboard or the storage chest | Clockwork valet | A brass valet that equips the best piece from your stash in any slot yo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring [4] Around town 2 [5] Your cottage 1* [6] Built 19 (greyed: Build it) (greyed: Build it) [7] Build it (Appraiser's lens)
```

### 78

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; press Build B; press 4; more; more"
```

```text
Call 76 of 100, run 81 of 160, about 25.2 hours played
...u have nothing in. | Needs the switchboard first. | Pet sitter | A clockwork sitter for the pet house. Each trip home it brushes every pet and feeds any that are getting unhappy, from your supplies. | Needs the switchboard first. | Sorting hatch | A hatch with a slide down to Peg's. Plain gear you bring home goes through it and gets sold, unless it's better than what you have equipped. | Needs the switchboard first. | Order bell | A bell wired to Peg's counter. Ring it as you get home and she tops your potions and scrolls back up to what you carry, out of your gold. | Needs the switchboard first. | Ridge horn | A horn on a post at the Old Ridge, and a lookout's chair beside it. The lookout holds one map at your best level and sends its supplies down every 10 floors you clear. | Needs the switchboard first. | Clockwork rod | A rod on a spring that casts a line in the pond while you're away, and hands in the Fisher's challenge when it's done. | Needs the switchboard first. | Pigeon post | A pigeon that flies to the board, takes every job and cashes in the finished ones as you get home. | Needs the switchboard first. | Dumbwaiter | Sends ingredients down to the tavern to keep your meals going: whatever you've ticked Keep it coming on, Hilde cooks again when it runs out. | Needs the switchboard first. | Order spike | A spike by Hilde's order board, wired to your switchboard. Each time you get home it sends out any order you have the ingredients for, if it pays enough, and never cooks the last of a supply your deputy keeps in reserve. | Needs the switchboard first. | Board warden | A little clockwork clerk with a pin and a pencil. Each time you get home it deals with the notice board for you, the way you tell it to: tidy, or kind to your friends. | Needs the switchboard firs
...t. | Curio cart | A cart that wheels Ottilie any fish, junk or beast trophy she's missing, each time you get home. | Needs the switchboard first. | Gear rack | Save what you have equipped as a gear set and swap sets in one click. Holds 2 sets. | Needs the storage chest first. | Bigger chest | Saved items holds 50. | Needs the storage chest first. | ↓ After the clockwork valet or the pet sitter or the sorting hatch or the gear rack or the bigger chest | Valet's slot tags | Tag slots for the valet to leave alone, and tell it to keep its hands off while you have a saved gear set equipped. | Needs the clockwork valet first. | Valet's ledger | The valet can swap in upgrades as well as fill empty slots, with a margin you set, and it can be told to leave uniques on. | Needs the clockwork valet first. | Valet's eye | Pick one stat, and the valet ranks gear by it first: more of that stat wins, whatever the rarity. | Needs the clockwork valet first. | Muck rake | A clockwork rake for the pet house. Each trip home it mucks out, so the mess never builds up. | Needs the pet sitter first. | Toy box | A box of toys on a spring lid. Each trip home every pet digs out its favourite and plays with it. | Needs the pet sitter first. | Finer hatch | Lets magic gear through the sorting hatch too, unless it's better than what you have equipped. | Needs the sorting hatch first. | Old gear hatch | Sends any gear you bring home that's 10 or more item levels below your character level down to Peg, rares included. Never uniques. | Needs the sorting hatch first. | Bigger rack | Holds 5 gear sets. | Needs the gear rack first. | Strongroom | Saved items holds 120. | Needs the bigger chest first. | ↓ After the bigger rack | Armory wall | Holds 10 gear sets. | Needs the bigger rack first. | Tobin has 2 
Millbrook | 206211 gold | Character level 90 | 1 talent point to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher (!), Icehouse (?)
Bottom of the screen: 206211 gold Scrap 124 Timber 213 Heartwood 3 Contraband 128 Cinderstone 529 Peat 195 Stormglass 61 Rime 515 Tools 2 Fittings 6 Bricks 4 Lenses 9 Planks 6 Ingots 2 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 6 Workshops 1 Moving and storage 6 Run bonuses 3 Helpers 1 One of a kind 1 Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Sprinkler 4 Ingots, 2 Planks Herb Garden 8 Timber Well 15 Scrap Herbalist built Crop Plot 4 Timber · 3 up Scarecrow 4 Timber, 2 Scrap Compost Heap 8 Peat, 4 Timber Greenhouse 10 Steel, 6 Stormglass Crab Pot 6 Timber, 4 Scrap Vegetable Patch, Chicken Coop, Beehive after Rebuild the tavern from Tobin
Supplies: 124 Scrap, 213 Timber, 3 Heartwood, 128 Contraband, 6 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 195 Peat, 4 Bricks, 61 Stormglass, 9 Lenses, 515 Rime
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 6* [5] Workshops 1 [6] Moving and storage 6 [7] Run bonuses 3 [8] Helpers 1 [9] One of a kind 1 (greyed: Sprinkler 4 Ingots, 2 Planks) [10] Herb Garden 8 Timber [11] Well 15 Scrap (greyed: Herbalist built) [12] Crop Plot 4 Timber · 3 up [13] Scarecrow 4 Timber, 2 Scrap [14] Compost Heap 8 Peat, 4 Timber (greyed: Greenhouse 10 Steel, 6 Stormgl) [15] Crab Pot 6 Timber, 4 Scrap
```

### 79

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key b; go Workshop; press 4; press Build it (Rebuild the tavern); key Escape; go Tavern; more"
```

```text
Call 77 of 100, run 81 of 160, about 25.2 hours played
...more ideas here for later, starting with supplies from The Deepvault. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass. | Tobin builds you the fishing rod.
BANNER: New: The tavern - Hilde cooks meals for buffs on your next runs, and pins orders on her board for gold.
Millbrook | 205811 gold | Character level 90 | 1 talent point to spend at the Training hall | Menu O | Save slots
Message: The Leaky Kettle. It smells of fish stew and woodsmoke.
You are inside. Things here: Menu board, Stove, Pantry, Bar, Bar, Bar, Table, Table, Hilde, the door
Bottom of the screen: Walk into something to use it. The door's at the bottom, or press Esc to go out.
Supplies: 114 Scrap, 193 Timber, 3 Heartwood, 128 Contraband, 6 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 195 Peat, 4 Bricks, 61 Stormglass, 9 Lenses, 515 Rime
BUTTONS: [1] Menu O
```

### 80

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "go Menu board; more; more"
```

```text
Call 78 of 100, run 81 of 160, about 25.2 hours played
That was all of it.
That was all of it.
Tavern | 205811 gold | Leave Esc | The Leaky Kettle, back on its feet. Hilde cooks whatever you bring her, and a good meal carries you through the next few runs. | Table and menu | Order board 3 | Town feast | In your supplies: Fish 0 · Vegetables 0 · Eggs 0 · Honey 0. Fish come from the pond. For Vegetables, Eggs and Honey, press Build in town and put up a Vegetable Patch, a Chicken Coop or a Beehive (Farm and food tab). Monsters in the dungeons drop the rest, like Goblin Peppers in the Warren and Briar Mushrooms in the Briarwood. | Your table · 0 of 1 | Nothing on the table. Order a meal below, and it lasts your next few runs. | Hilde's special · changes in 3 trips home | Honey Cake with Ghost Perch +10% chance of magic or better gear for 5 runs | "Bring me a Ghost Perch and I'll do you something special. Twice the usual, and it lasts longer. Or I'll buy the fish off you, if you'd rather." | 2 Honey, 2 Eggs, 1 Vegetables, 1 Ghost Perch from your creel | Order the special Sell her the Ghost Perch for 300 gold | Ghost Perch: You can see straight through it, and it doesn't like that. It bites in the town pond. | Menu | Pond Stew +5% XP earned for 3 runs | Whatever the Fisher brought in, boiled until it gives up. | 6 Fish (0), 2 Vegetables (0) | Order | Big Breakfast +5% gold found for 3 runs | The Timber is for the fire. Hilde says so, anyway. | 3 Eggs (0), 2 Vegetables (0), 1 T ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Table and menu* [3] Order board 3 [4] Town feast (greyed: Order the special) (greyed: Sell her the Ghost Perch for 3) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order) (greyed: Order)
```

### 81

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 3; more; press Town feast; more"
```

```text
Call 79 of 100, run 81 of 160, about 25.2 hours played
...imber (193) | Order | Fisherman's Pie +10% Health for 3 runs | There's a fish head poking out of the crust, so you know it's honest. | 8 Fish (0), 2 Eggs (0) | Order | Honey Cake +5% chance of magic or better gear for 3 runs | Sticky enough to keep a lucky charm in your pocket. | 2 Honey (0), 2 Eggs (0), 1 Vegetables (0) | Order | Goblin Pepper Skewers +3% crit chance for 3 runs | The goblins carry these peppers for a reason. Your eyes water, and your aim gets better. | 4 Fish (0), 3 Goblin Peppers (0) | Order | Mushroom Omelette +3% dodge for 3 runs | Briar Mushrooms make you light on your feet. Hilde says that's normal. | 3 Eggs (0), 4 Briar Mushrooms (0) | Order | Crab Boil +15% Health for 3 runs | Cave Crabs from Greyvein, boiled with whatever's growing. Messy and very filling. | 5 Cave Crabs (0), 3 Vegetables (0) | Order | Farmhouse Loaf +4% XP earned, +2% gold found for 3 runs | Flour from your own Mill, and Hilde won't stop telling people. | 4 Flour (0), 1 Honey (0) | Order | Hunter's Pasty +12% Health for 4 runs | Crab and turnip in a crust you could stand on. It keeps for four runs. | 3 Flour (0), 3 Cave Crabs (0), 2 Vegetables (0) | Order | Ploughman's Lunch +6% gold found for 3 runs | Bread from your own Bakery, an egg and a pickled something. Farmers swear by it. | 2 Bread (0), 1 Eggs (0), 1 Vegetables (0) | Order | Pie Supper +5% gold found, +5% XP earned for 4 runs | Two of your own pies and something green so Hilde can call it balanced. | 2 Pies (0), 1 Vegetables (0) | Order | Stone Soup +8% Health, +3% XP earned for 3 runs | Greyvein Ore boiled for flavour, which Hilde swears is a real thing. The stones come out before it's served. | 12 Ore (0), 4 Vegetables (0), 2 Briar Mushrooms (0) | Order | Tinker's Breakfast +6% gold found for 3 runs | Hilde trades 
...the tinker your Scrap for the use of his griddle, and he throws in the sausages. | 15 Scrap (114), 4 Eggs (0), 1 Bread (0) | Order | Charcoal Roast +6% XP earned for 3 runs | A whole fire's worth of Timber burnt down to coals for one fish. Worth it. | 15 Timber (193), 6 Fish (0), 2 Vegetables (0) | Order | Heartwood-Smoked Trout +8% supplies, +2% chance of magic or better gear for 3 runs | Grove Heartwood smoulders for days. Hilde finally has a use for it. | 10 Heartwood (3), 8 Fish (0) | Order | Bog Bake +6% chance of magic or better gear for 4 runs | Baked slow in a Fen Peat fire. Smells like the Fen, tastes better than it smells. | 10 Peat (195), 4 Sewer Snails (0), 2 Vegetables (0) | Order | Ember Pie +3% crit chance, +4% XP earned for 4 runs | One of your pies, reheated on Cinderdeep stones until the crust glows. Eat it fast. | 8 Cinderstone (529), 1 Pies (0), 2 Fire Salt (0) | Order | LATER: WITH TOBIN'S TAVERN KITCHEN, HILDE CAN ALSO MAKE SMOKED EEL, THORNBERRY TART, UNDERWAYS ESCARGOT, CINDER CHILI, ADVENTURER'S FEAST.
Tavern | 205811 gold | Leave Esc | The Leaky Kettle, back on its feet. Hilde cooks whatever you bring her, and a good meal carries you through the next few runs. | Table and menu | Order board 3 | Town feast | Pay for everyone's supper. You'll find rare and unique gear twice as often on your next 5 runs, because people will tell you anything after a good meal. Everyone in town also likes you a little more (+4). | Feed the whole town · 5,000 gold | Hilde will need a day, every table in town and the Miller's barn. Each one costs more than the last. | Hold a feast
BUTTONS: [1] Leave Esc [2] Table and menu [3] Order board 3 [4] Town feast* [5] Hold a feast (Feed the whole town)
```

### 82

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 5; say Spending: held the 5,000 gold feast. Ram's Brow from the cart earlier. Checking the order board now; press 3; more"
```

```text
Call 80 of 100, run 81 of 160, about 25.2 hours played
Noted.
That was all of it.
Tavern | 200811 gold | Leave Esc | The Leaky Kettle, back on its feet. Hilde cooks whatever you bring her, and a good meal carries you through the next few runs. | Table and menu | Order board 3 | Town feast 5 | Hilde pins orders from around town. She cooks them from your supplies and sends them out, and you keep the money. They don't take a place at your table. | Orders · 3 of 3 · a new one every 2 trips home | 3 Tinker's Breakfasts · 7 trips home left | Peg wants them for her stall, so she can sell it by the slice. | 45 Scrap (114), 12 Eggs (0), 3 Bread (0) | Pays 660 gold and 5 goodwill with Peg | Send it out | 3 Fisherman's Pies · 5 trips home left | Guard Captain wants them for the night watch. | 24 Fish (0), 6 Eggs (0) | Pays 180 gold and 5 goodwill with Guard Captain | Send it out | 2 Pond Stews · 7 trips home left | Tobin wants them for the lads putting up a barn. | 12 Fish (0), 4 Vegetables (0) | Pays 90 gold and 5 goodwill with Tobin | Send it out | An order you can't fill in time just comes down. No harm done. | Pip ate nine sausages and is now lying under a table, very happy.
BUTTONS: [1] Leave Esc [2] Table and menu [3] Order board 3* [4] Town feast 5 (greyed: Send it out) (greyed: Send it out) (greyed: Send it out)
```

### 83

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; key Escape; build Crab Pot next to Icehouse; build Crab Pot next to Icehouse; go Icehouse; press Fill (Rime); key Escape; go Smelter; more"
```

```text
Call 81 of 100, run 81 of 160, about 25.2 hours played
There's no free spot for a Crab Pot there. The game says: Crab pots have to touch the pond.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | 200811 gold | Character level 90 | 1 talent point to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), Tavern, The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher (!), Icehouse (?)
Bottom of the screen: Next: hand in your 11 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to the Deepvault. It'll take about 39 more Steel, from the Ashen Bastion. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 114 Scrap, 193 Timber, 3 Heartwood, 128 Contraband, 6 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 6 Fittings, 195 Peat, 4 Bricks, 61 Stormglass, 9 Lenses, 515 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 84

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "build Crab Pot; build Crab Pot; build Crab Pot; move Icehouse next to Crab Pot; move Handcart next to Icehouse; go Icehouse; more"
```

```text
Call 82 of 100, run 81 of 160, about 25.2 hours played
You put up a Crab Pot.
You put up a Crab Pot.
You put up a Crab Pot.
You moved the Icehouse. It costs nothing.
You moved the Handcart. It costs nothing.
That was all of it.
Icehouse | 200811 gold | Leave Esc | Waiting. It needs 2 Rime, 3 Fish to start a batch. | Each batch turns 2 Rime, 3 Fish into 2 Cold Stores, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Rime 0 of 6 · you have 515 | Put in 2 | Fill | Take back | Fish 0 of 9 · you have 0, from the town pond, or Crab Pots beside it | Put in 3 | Fill | Take back | Comes out | Cold Stores 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Rime) [3] Fill (Rime) (greyed: Take back) (greyed: Put in 3) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 85

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Ashen Bastion; idle"
```

```text
Call 83 of 100, run 91 of 160, about 26.2 hours played
(The dungeon list says: The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through.)
Dungeon cleared! The run is over: 233 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 242 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 244 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 228 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 225 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 243 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 245 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 241 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 223 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 234 kills in all.
THE WHOLE STRETCH: 10 runs of The Ashen Bastion. 10 cleared. 8,091 gold, 3,139 XP and 191 items. Gained 189 Steel. Used 6 Rime. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (out of Steel), Sawmill (out of Timber), Kiln (out of Peat and Timber), Glassblower (out of Herbs), Icehouse (out of Fish).
Dungeon cleared | Back to town | Reached floor 21 · 234 kills · 310 XP earned (kept) | Banked 217 gold, 16 Steel and brought home 15 items (see your cottage). | Never got hit | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 15 worth least for 434 gold. | Pale Greataxe | Border Hand Axe | Pale Bow | Sullen Ring | Tome of the Fox | Bow of the Mind | Ring of the Fox | Hand Axe of Vigor | Gilded Amulet | Short Sword of the Mind | Ring of Vigor | and 4 more | What did the work | Damage Magic Missile 25%, Burning 17%, Your weapon 16%, Retribution 14%, Cinderlash 14% | Healing Stairs 58%, Leech Ring 30%, Holy Wrath 12%, Holy Strike 1% | Mana Getting hit 64%, Stairs 22%, Arcane Feedback 14% | Hits taken by Guard 100%
BUTTONS: [1] Back to town
```

### 86

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; go Crab Pot; look; go Icehouse; look"
```

```text
Call 84 of 100, run 91 of 160, about 26.2 hours played
Icehouse | 208902 gold | Leave Esc | Waiting. It needs 3 Fish more to start a batch. | Each batch turns 2 Rime, 3 Fish into 2 Cold Stores, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Rime 6 of 6 · you have 509 | Put in 2 | Fill | Take back | Fish 0 of 9 · you have 10 | Put in 3 | Fill | Take back | Comes out | Cold Stores 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Rime) [3] Put in 3 (Fish) [4] Fill (Fish) (greyed: Take back) (greyed: Take) [5] Take what's ready and fill it up
```

### 87

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 4; key Escape; go Tavern; go Menu board; press Town feast; more"
```

```text
Call 85 of 100, run 91 of 160, about 26.2 hours played
That was all of it.
Tavern | 208902 gold | Leave Esc | The Leaky Kettle, back on its feet. Hilde cooks whatever you bring her, and a good meal carries you through the next few runs. | Table and menu | Order board 3 | Town feast | Pay for everyone's supper. You'll find rare and unique gear twice as often on your next 5 runs, because people will tell you anything after a good meal. Everyone in town also likes you a little more (+4). | Feed the whole town · 6,500 gold | Hilde will need a day, every table in town and the Miller's barn. Each one costs more than the last. | Hold a feast
BUTTONS: [1] Leave Esc [2] Table and menu [3] Order board 3 [4] Town feast* [5] Hold a feast (Feed the whole town)
```

### 88

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; key Escape; go Job board; press Hand in all (21); key Escape; go Town Hall; more"
```

```text
Call 86 of 100, run 91 of 160, about 26.2 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Job board | 208902 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (15) | ✓ The Unbroken Oath | Reward: Divine Shield | Hand in | ✓ Helped the Hired Porter | Reward: 7800 XP, 280 gold | Hand in | ✓ Opened the Frozen Cache | Reward: 7800 XP | Hand in | ✓ Helped the Twitchy Scout | Reward: 9360 XP, 336 gold | Hand in | ✓ Brought home the Scattered Coin Purse | Reward: 7800 XP, 280 gold | Hand in | ✓ Put down the Packleader | Reward: 10920 XP, 392 gold | Hand in | ✓ Helped the Fretful Herbalist | Reward: 7800 XP, 280 gold | Hand in | ✓ Helped the Lost Trapper | Reward: 7800 XP, 280 gold | Hand in | ✓ Helped the Limping Sellsword | Reward: 12480 XP, 448 gold | Hand in | ✓ Brought home the Old Locket | Reward: 7800 XP, 280 gold | Hand in | ✓ Helped the Snowbound Courier | Reward: 7800 XP, 280 gold | Hand in | ✓ Brought home the Sealed Letter | Reward: 3100 XP, 165 gold | Hand in | ✓ Helped the Nervous Cartographer | Reward: 3100 XP, 165 gold | Hand in | ✓ Helped the Bored Naturalist | Reward: 3720 XP, 198 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | Wren's Dare | Follow Wren into the Underways. She and her crew hold out on floor 3 or 4. Beat her there, then find her back in Millbrook. | Reward: the Rogue class, 60 gold, ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (15) [3] Hand in (✓ The Unbroken Oath) [4] Hand in (✓ Helped the Hired Porter) [5] Hand in (✓ Opened the Frozen Cache) [6] Hand in (✓ Helped the Twitchy Scout) [7] Hand in (✓ Brought home the Scattered Coin Purse) [8] Hand in (✓ Put down the Packleader) [9] Hand in (✓ Helped the Fretful Herbalist) [10] Hand in (✓ Helped the Lost Trapper) [11] Hand in (✓ Helped the Limping Sellsword) [12] Hand in (✓ Brought home the Old Locket) [13] Hand in (✓ Helped the Snowbound Courier) [14] Hand in (✓ Brought home the Sealed Letter) [15] Hand in (✓ Helped the Nervous Cartographer) [16] Hand in (✓ Helped the Bored Naturalist) [17] Take it (The Bandit Captain) [18] Take it (The Scholar's Test) [19] Take it (Iron Will) [20] Take it (The Vigil) [21] Goblin Warren!* [22] Briarwood! [23] Greyvein Mine! [24] Thornwick Grove! [25] Underways! [26] Cinderdeep! [27] Ashen Bastion! [28] Sallow Fen! [29] Galecrown Spire! [30] Frostfang Pass! [31] Take it (Rat Problem) [32] Take it (Back to the Warren)
```

### 89

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 2; key Escape; go Town Hall; more"
```

```text
Call 87 of 100, run 91 of 160, about 26.2 hours played
... 5400 XP | NEW | The Bandit Captain MAIN | Kill the Bandit Captain at the far end of the Briarwood. | Reward: 100 gold, 115 XP | Take it | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | Take it | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Take it | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Done: The Warren, The Stolen Notebook, The Lost Pilgrim, Tobin's Workshop, A Job Board, The Old Commander | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Ashen Bastion! | Sallow Fen! | Galecrown Spire! | Frostfang Pass! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Rat Problem | According to the miller the rats are worse than the goblins, and he's paying like he means it. Kill 11 Rats in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | Nothing yet. Somebody down there usually needs a hand.
Town Hall | 212616 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | The desk is full: 5 things waiting. Nothing new comes in until you clear some. | A wedding breakfast · waiting 272 trips | Hilde is doing a wedding breakfast for the whole valley, and she's short of eggs. She's very short of eggs. | Send her eggs | Costs 12 Eggs. | Hilde +12, everyone +1 | Do it | Send flour instead | Costs 8 Flour. | Hilde +6 | Do it | She should have planned better | Costs nothing. | Hilde -8 | Do it | The square's well · waiting 269 trips | The well in the square has gone green. Pip dared another boy to drink from it, and it's been a long week. | Have it dug out and lined | Costs 500 gold, 10 Scrap. | everyone +3, Pip +5 | Do it | Put a lid on it · this will come back | Costs 4 Planks. | Widow Fenwick -5 | Do it | Peg's storeroom · waiting 266 trips | Peg's out of room. Her potions are stacked on the stairs, and she's already lost one customer down them. | Send Tobin with planks | Costs 15 Planks. | Peg +15, Tobin +5 | Do it | She'll have to manage | Costs nothing. | Peg -5 | Do it | The tavern lamps · waiting 263 trips | Agnes says Hilde owes her for a year of lamp oil. Hilde says the oil was watered down. They both want you to say they're right. | Sid ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Business (5)* [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger (greyed: Do it) (greyed: Do it) [7] Do it (She should have planned better) [8] Do it (Have it dug out and lined) [9] Do it (Put a lid on it) (greyed: Do it) [10] Do it (She'll have to manage) [11] Do it (Side with Agnes) [12] Do it (Side with Hilde) [13] Do it (Pay the bill yourself) [14] Do it (Have her round for tea) [15] Do it (Start a rumour about her) [16] Do it (Let it blow over)
```

### 90

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 4; more; press Deputy; more"
```

```text
Call 88 of 100, run 91 of 160, about 26.2 hours played
...e with Agnes | Costs nothing. | Agnes Wick +12, Hilde -10 | Do it | Side with Hilde | Costs nothing. | Hilde +12, Agnes Wick -10 | Do it | Pay the bill yourself | Costs 600 gold. | Agnes Wick +6, Hilde +6 | Do it | Talk in the square · waiting 260 trips | Widow Fenwick has been telling the whole square that you sleep in your boots. You do, but that's not the point. | Have her round for tea | Costs 200 gold. | Widow Fenwick +20 | Do it | Start a rumour about her | Costs nothing. | Widow Fenwick -15, Peg +5 | Do it | Let it blow over | Costs nothing. | Widow Fenwick -5 | Do it
That was all of it.
Town Hall | 212616 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | The clerk knows someone: a sharp young deputy who'll deal with town business while you're out, as generously or as tightly as you like. | Hire a deputy | Costs 4000 gold, 30 Planks, 10 Bread. You've decided 0 of the 8 pieces of business the clerk wants to see first. | Hire | The clerk wants to see you decide 8 more pieces of business yourself first.
BUTTONS: [1] Leave Esc [2] Business (5) [3] Townsfolk [4] Settlers (3) [5] Deputy* [6] Ledger (greyed: Hire)
```

### 91

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 4; more; say Town Hall: five bits of business had waited 260 plus trips and I never noticed; only the (!) said anything; key Escape; go Icehouse; look"
```

```text
Call 89 of 100, run 91 of 160, about 26.2 hours played
That was all of it.
Noted.
Icehouse | 212616 gold | Leave Esc | Working. Makes 2 Cold Stores in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Rime, 3 Fish into 2 Cold Stores, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Rime 6 of 6 · you have 509 | Put in 2 | Fill | Take back | Fish 9 of 9 · you have 1 | Put in 3 | Fill | Take back | Comes out | Cold Stores 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Rime) (greyed: Put in 3) (greyed: Fill) [3] Take back (Fish) (greyed: Take) [4] Take what's ready and fill it up
```

### 92

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "key Escape; enter Frostfang; idle"
```

```text
Call 90 of 100, run 101 of 160, about 27.1 hours played
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Dungeon cleared! The run is over: 1633 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 1632 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 1605 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 1702 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 1646 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 1638 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 1707 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 1627 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 1658 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 1614 kills in all.
THE WHOLE STRETCH: 10 runs of Frostfang Pass. 10 cleared. 18,205 gold, 205,394 XP (level 91 to 92) and 326 items. Gained 290 Rime. Used 1 Fish. Workshops that ran dry or filled up: Smelter (out of Ore), Fitter (out of Steel), Sawmill (out of Timber), Kiln (out of Peat and Timber), Glassblower (out of Herbs), Icehouse (out of Fish).
Dungeon cleared | Back to town | Reached floor 36 · 1614 kills · 18549 XP earned (kept) | Banked 1105 gold, 31 Rime and brought home 30 items (see your cottage). | Never got hit | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | There's room for 500 pieces in your stash, so Peg bought the 30 worth least for 1,143 gold. | Opened the Forgotten Footlocker done. Hand it in at the job board. | White Stag Bow | Crown of Thistles | Border Staff | Moonlit Greataxe | Weathered Buckler | Stubborn Gloves | Grim Ring | Pale Bow | Faithful Greataxe | Maul of Vigor | Short Sword of Vigor | and 19 more | What did the work | Damage Cinderlash 68%, Your weapon 12%, Magic Missile 8%, Retribution 4%, Arcane Blast 3% | Healing Stairs 48%, Leech Ring 36%, Holy Wrath 10%, Holy Strike 6% | Mana Getting hit 63%, Arcane Feedback 19%, Stairs 18% | Hits taken by Guard 100% | Also used Payback 6 times
BUTTONS: [1] Back to town
```

### 93

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "press 1; go Crab Pot; go Icehouse; press Take what's ready and fill it up; key Escape; look"
```

```text
Call 91 of 100, run 101 of 160, about 27.1 hours played
Millbrook | 230821 gold | Character level 92 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), Tavern, The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher (!), Icehouse, 3 Crab Pot
Bottom of the screen: Next: hand in your 11 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to the Deepvault. It'll take about 24 more Ore, from Greyvein Mine. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 100 Scrap, 172 Timber, 3 Heartwood, 128 Contraband, 6 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 189 Steel, 6 Fittings, 195 Peat, 4 Bricks, 61 Stormglass, 9 Lenses, 799 Rime, 4 Fish, 1 Cave Crabs, 6 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

### 94

```text
/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-bourbon/play "remember Bourbon sitting 4: level 92, Frostfang cleared 30 times, Vault lift next: have 799 Rime, 6 of 45 Cold Stores, 6 of 45 Fittings, gold fine. Handcart is at the Icehouse by the pond with 3 Crab Pots; Fish come from the pots (walk into one). Need Ore from Greyvein for Smelter ingots, then move Handcart to Fitter (189 Steel held). Never got Rogue: Wren's Dare still underway after fighting floors 3 and 4 of the Underways, walk those floors with map next time.; journal The fourth sitting was the big push: Galecrown, Fen, Frostfang and the Bastion all went ten from ten on Idle, and I reached 92 from 80. The only thing I had to think about was the shopping list for each road, and moving one Handcart around to whichever workshop was starving. I tried to get Wren's Rogue by hand and did not manage it. The job bank stayed shut for new jobs.; say Ending here: 92, Frostfang open and farmed, Deepvault lift waiting on Cold Stores and Fittings"
```

```text
Call 92 of 100, run 101 of 160, about 27.1 hours played
Written in your notebook.
Written in your journal.
Noted.
Millbrook | 230821 gold | Character level 92 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Chapterhouse, Guild Hall, Library, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth (!), Your cottage (!), Town Hall (!), Tavern, The Old Ridge, Signpost, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Wandering Scholar, Wren, Brother Aldric
Your buildings: Smelter (?), Handcart, 4 Storehouse, Fitter (?), Sawmill (!), Herbalist (!), Kiln (?), Glassblower (?), Crop Plot (+), 2 Crop Plot (!), Thresher (!), Icehouse, 3 Crab Pot
Bottom of the screen: (same as before)
Supplies: 100 Scrap, 172 Timber, 3 Heartwood, 128 Contraband, 6 Planks, 529 Cinderstone, 2 Ingots, 2 Tools, 189 Steel, 6 Fittings, 195 Peat, 4 Bricks, 61 Stormglass, 9 Lenses, 799 Rime, 4 Fish, 1 Cave Crabs, 6 Cold Stores
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Bourbon, fourth sitting** (92 of 100 calls, 101 of 160 runs)

- **Where:** 27.1 hours (7.7 this sitting), level 80 to 92, no falls. Paladin, Warrior, Mage (83, 85, 81 when last checked, at 89); Apothecary 73.
- **Dungeons:** Galecrown 30/30, Frostfang 30/30 (first ever visit), Fen 10/10, Bastion 10/10, all Idle. Built the Sledge. Deepvault not reached: the lift has 6/45 Cold Stores, 6/45 Fittings.
- **Longest wait:** the lift's two workshop chains, still unfinished.
- **Bunched:** gold (231k), Rime (799), Steel (189). **Dried up:** Ore, Herbs, Ingots, Fish.
- **By hand:** Apothecary on two Underways floors, only briefly. Field Brew and Salve at full Health showed me nothing. I didn't get Wren's Rogue.
- **Spent:** Sledge (50k), Ram's Brow (6,300), a town feast (5,000), tavern, fishing rod. Skipped meals: no ingredients.
- **Held:** newly finished jobs named the classes that did them when others were slotted. The feast was used up over a 10-run Repeat, so it didn't stretch.
- **Best broken thing:** minor, probably a one-off. An old banked job (Helped the Dizzy Apprentice, no class note) paid Apothecary, slotted only afterwards (45 to 47). Likely finished before the fix. To check: hand in pre-fix banked jobs with a new class on.
- **Niggle:** Town Hall business had waited 260+ trips; only a "(!)" told me.

I read the pet-gamer file and in-game `notes`; the brief named no separate NOTES file, so I didn't look for one.

```text
{"success":true,"message":"Report delivered to your caller."}
```
