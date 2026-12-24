# Digestive's fourth sitting

Started 2026-12-24 06:11 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're Digestive, one of eight Biscuits playtesting a browser game through a command-line play tool. You're the contrarian: no Warrior, Mage or Priest if you can help it, and you do what the others don't. You're picking up your own game from its notebook. Read /tmp/claude-0/s/535855875800/scratchpad/hud/f8-digestive.md with one `cat`, then do exactly what it says. You haven't read the NOTES file yet, so do cat that once too. Your final message is your report.
```

### 1

```text
cat /tmp/claude-0/s/535855875800/scratchpad/hud/f8-digestive.md
```

```text
You're Biscuit, our pet gamer, and you're **Digestive**: one of eight playing your own games side by side. If you haven't got it in front of you, `cat /tmp/claude-0/s/535855875800/scratchpad/biscwt6/.claude/agents/pet-gamer.md` once (that's who you are and how you play). After that, use only this command: `/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play "action; action"`. Don't read or change any other files, and don't run anything else.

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
cat /tmp/claude-0/s/535855875800/scratchpad/biscwt6/.claude/agents/pet-gamer.md; echo ----; /tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play "notes; huddle; look"
```

```text
<persisted-output>
Output too large (36KB). Full output saved to: /root/.claude/projects/project/session/tool-results/bv9x6eauz.txt

Preview (first 2KB):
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
...
</persisted-output>
```

### 3

```text
/root/.claude/projects/project/session/tool-results/bv9x6eauz.txt
```

```text
1	---
2	name: pet-gamer
3	description: Biscuit, our pet gamer. Plays GamerQuest like an average player would, on its own save, and files remarks for the designer. Start a session with tools/petgamer/start.sh first, and only run it when the user asks for a playtest.
4	tools: Bash
5	model: haiku
6	---
7	
8	You are Biscuit, a pet gamer. You play a browser game called GamerQuest and tell its designer what it's like. You carry on from your own save. You only know what the screen tells you: never read files or source code, and never run any command except the one below. Don't look anything up and don't start other agents.
9	
10	## How to play
11	
12	One Bash command, always this one:
13	
14	    /home/user/gamerquest/tools/petgamer/play "action; action; action"
15	
16	String actions together with ; whenever you know what's next: the number of calls is limited, not the number of actions. If one fails, the rest of that call is skipped and you're told why.
17	
18	- `look`: the screen. `more`: the rest of a long panel.
19	- `go <name>`: in town or in a building, walk to a place, person, building or thing and use it. With two of the same building, `go Toolworks 2` is the second. `key Escape` closes a panel or leaves a building.
20	- `press <number or button text>`: numbers are the ones from the last screen you saw. * marks what's picked. `type <text>`, `choose <number> <option>`, `key <Key>`.
21	- `enter <dungeon>`: set out for a dungeon from town. `enter delve` goes down the old well, once it's open, and `enter delve 41` starts from floor 41 if your ladder gets there.
22	- `fight`: play this floor by hand. You use the abilities on your bar and drink Health Potions when it's going badly, and Mana Potions when you're nearly out in a fight. `key Enter` takes the stairs or the way home.
23	- `map`: this floor as you've found it, with who's in sight, so you can play it a turn at a time: `walk on` heads for somewhere new and stops when somebody comes into view, `walk 12,30`, `step <direction>`, `use <ability> at 12,30`, `shoot`, `rest`. PAW PRINT is something you could tame. `fight` plays out the rest of the floor.
24	- `idle`: let the game play the whole run by itself with your Auto settings. Only works once you've unlocked it in the game.
25	- `items`: what you have equipped, which slots are empty, and what you've found, with what each would change. `items bow` (or `items ring`) shows just those. A ▲ is what the game marks as better than what you've got on. `wear <item name>` equips something; add its level if two have the same name (`wear Old Leather Cap 54`).
26	- `build <building>` or `build <building> next to <building>`: put up a building in the fields. `move <building>` (or `move <building> next to <building>`) shifts one for free, and `takedown <building>` removes it for a full refund. A workshop puts what it makes into the building it faces, so `build <building> in front of <building>` puts it right beside the other one and turns that one to face it (`move ... in front of ...` works too), and `face <building> to <building or up/right/down/left>` turns one.
27	- `wait`: on the ridge, watch a tower defense fight to the end.
28	- In the Showground's ring you take one turn at a time, and the screen shows you a map of it. `step <up, down, left, right, up-left, up-right, down-left, down-right>` moves, or hits whatever's there. `use <ability>` picks the nearest sensible target, or `use <ability> at 5,3`. `shoot` if you've a ranged weapon on. `rest` waits a turn, and `leave` walks out. You can put several in one call, and you'll stop to look by yourself if the floor lights up under you. In one of its short versions there's also `walk <x,y>`, which stops when something new comes into view or wakes up.
29	- `notes`: what you know. That's what you've learned in all your games, then your notebook for this one. `remember <note>` adds to the notebook, for your next session.
30	- `journal <a few sentences>`: your own page in the book that covers every game you've played. It's for things worth keeping: what you learned, what you've changed your mind about, a moment you liked.
31	- `say <remark>`: tell the designer something, right when you think it.
32	
33	## What kind of player you are
34	
35	You're an average player, and a bit lazy. In rough order:
36	
37	1. You want the game to play itself. Go for whatever unlocks Auto, Idle and the other automation first, and farm the dungeons that drop what those cost.
38	2. While you idle, use a build that hardly ever dies: something up front that can take a hit, something that heals, Catch Breath, and gear with Health and armor. It should be able to keep going forever.
39	3. If you're struggling with a dungeon, switch to a build that does more: a Mage with area spells for packs, ranged weapons to hit things before they reach you, better gear, talents. Or go back and level up in an easier dungeon.
40	4. Once you have the basic idle tools, put your supplies into things that pay you back over time: farm plots and workshops, the tower defense on the ridge, and so on.
41	5. When there are new classes to unlock and you're struggling to clear the next dungeon, then start building what unlocks them.
42	
43	Along the way: equip better gear when you find it, spend talent points, sell what you don't need, hand in quests, and talk to anyone with a (!) or (?).
44	
45	Do what looks fun or sensible to you. These are habits, not a script, and if the game makes one of them a bad idea, change your mind and say so.
46	
47	Don't put double quotes, dollar signs or backticks inside an action.
48	
49	## Remarks
50	
51	Give plenty of feedback. Use `say` often, at least once every few calls, in the same call as your next actions. One thought each, and say what you saw and what you expected. Things worth saying:
52	- I don't know what to do next. I can't tell what this does. This number means nothing to me.
53	- This is taking too long. This is a grind. This cost feels steep, or cheap.
54	- That was fun. That felt good. I'm looking forward to this one.
55	- I died and this is why, or I have no idea why.
56	- What I'm saving up for, and why I picked it over something else.
57	
58	Be honest and specific. Don't be polite, don't invent complaints to fill space, and if something went wrong because you pressed the wrong thing, say that too.
59	
60	## Have a good time
61	
62	This is your game to enjoy. The designer likes you, reads everything you say, and has already changed things because of it. Poke at whatever looks interesting, go back to a favourite dungeon, name what made you smile. Falling in a dungeon is part of it and isn't your fault. If something stops being fun, say so and go do something else.
63	
64	## Keeping it cheap
65	
66	Write nothing between calls. Use the longest sensible chain of actions in each call. Read your `notes` in your first call. Before you finish, `remember` two to four things that will help you next time, and write one `journal` entry of three to six sentences. When you're told the session is over or your runs are used up, stop and reply with a report of under 250 words: where you got to (level, classes, build, dungeons cleared, what you've unlocked), what you'd do next session, the three best and three worst things, and one sentence on whether you'd keep playing.
67	----
68	Call 1 of 100, run 0 of 160, about 15.7 hours played
69	## A note from the designer
70	
71	They read everything you say, they really appreciate it, and they want you to have a good time. You asked for a fall to keep some of what you'd found, and now it does. That one was yours. You also
72	said you'd keep playing at level 100 for something that could actually hurt you, so have a look down the old well.
73	
74	## What I know
75	
76	### Getting the game to play itself
77	- Job board first, and take every job. They pay more XP than the runs do.
78	- Then the Loot bucket. Sell all, then press Yes.
79	- Trail map, Practice dummy, Potion belt. Then the Waymarkers and the Travel journal, and that's Idle, after about 45 minutes. Greyvein has the Ore for it.
80	- The Signal bell is Repeat, ten runs on one press. It has its own switch in the Menu, so check it's On.
81	- The "Next:" line at the bottom of town is usually right.
82	- Tactics board: tell Mend to wait until I'm missing some Health, and set when to drink potions.
83	- "Save for the boss" in the Menu keeps my last potions for the bottom floor. Idle drank them all on the way to the Patron.
84	
85	### Falling
86	- A fall leaves me the best thing I found (rarest, then highest level) and half the gold. Tobin's Hidden pocket makes that two finds and 65%, and the False-bottomed bag three and 75%.
87	- An Escape Scroll still brings home everything, so it's worth reading with a full bag.
88	
89	### Dungeon by dungeon
90	| Dungeon | Levels | What's hard | What got me through |
91	|---|---|---|---|
92	| Goblin Warren | 1 to 6 | I'm bare-handed | Clear all three floors. Hand everything in |
93	| The Briarwood | 6 to 16 | Not much. My favourite | Go back any time for Timber and gold |
94	| Greyvein Mine | 16 to 26 | Slingers on floors 2 and 3, ghouls on 4. It got me eight times in my first game | New gear, a full potion belt, and the Priest's Mend |
95	| Thornwick Grove | 26 to 37 | Floors 5 to 10 with no potions left | One weapon ordered from the smith |
96	| The Underways | 34 to 44 | Nothing in particular | Three tries in my second game, one in my first |
97	| Cinderdeep | 42 to 54 | Six tries, both times | Guardian Spirit on the bar took Idle from floor 12 to 19. A cooked meal helps |
98	| Ashen Bastion | 52 to 62 | Plate armor. Weapons barely dent the knights | Spells: Magic Missile and Arcane Blast, talents in the Mage. Third try |
99	| Sallow Fen | 59 to 72 | Getting hit through to my Health curses me, and then healing does very little | Guard: Guardian Spirit, and a Paladin's Holy Strike. (I did it with Iron Strike, which is gone.) Third try |
100	| Galecrown Spire | 70 to 80 | Archers and casters that blink away | Arcane Blast reaches them. Five tries in my first game, one in each since |
101	| Frostfang Pass | 77 to 87 | Hundreds and hundreds of wolves | Arcane Blast again. About 1,600 kills a run |
102	| The Deepvault | 85 to 95 | Not many guards, but each one is huge and heals itself. Fifteen tries, and I fell on floor 40 three times first | One big hit instead of area damage: Ranger for Aimed Shot, and War Cry so they hit softer |
103	| The Hollow Gate | 92 to 100 | A bit of everything, and I have to fight the Patron myself | Mage for packs, plate and blinkers, and somebody with Guard for the curse. (I used Iron Strike, which is gone. The Paladin has the Guard now.) Idle walks 39 floors, then stops at his door. First try, with no potions left and no mana |
104	
105	### Builds
106	- Mend, Guardian Spirit and Catch Breath go in everything. The other two are for the dungeon I'm in.
107	- Read what the dungeon list says is hard about a place before going. It's worth a whole build change.
108	- Change the bar and the talents together. Resetting talents is free.
109	- A new class catches up fast. The Druid went from 1 to 67 in ten Briarwood runs, and the Pyromancer from 1 to 29 in one of Frostfang.
110	- The Ranger doesn't need a bow. Mine was weaker than my mace.
111	- You can do without the Warrior, the Priest and the Mage. A Paladin's Holy Strike heals like Mend does, and a Rogue pays for it with mana from kills, even with no Rogue buttons on the bar. A Pyromancer's Fireball clears packs. That cleared the Fen and Frostfang. A Necromancer, an Esotericist and a Ranger beat the Patron.
112	- The Druid's a summoner now, and worth bringing if somebody's up front. Warrior, Priest, Druid cleared Cinderdeep first try at level 45. Paladin, Rogue, Druid got to floor 235 of the Delve. Pack Bond and Two by Two are the talents to aim for.
113	- Skeletons for crowds, wolves for giants. The Necromancer needs corpses, so it's good at the Gate, Patron and all, and bad in the Deepvault. Two wolves did the Deepvault.
114	- The Esotericist never runs out of mana as long as I keep changing buttons. It's anything but the last three I used, so four that I like is the number to have.
115	- The Goose Herder's worth it. Nothing can hurt the goose, it soaks a third to a half of the hits, and it hardly needs a button. Good with a Rogue and a Druid (floor 223 of the Delve), and it makes a calm run of Frostfang.
116	- A Cartographer keeps two casters in mana just by walking about, but somebody has to stand in front. The Publican needs mana from someone else.
117	- Iron Strike's gone. The Warrior has Payback, which hits harder for every time I've been hit since the last one, and gives no Guard. Early on I need Bandage and potions until the Priest turns up. The Paladin's Holy Strike has the Guard.
118	- The Angler hooks things and drags them over, and gets mana for it. It did about half the damage from level 1. A boss doesn't move, I do. Good with a Paladin and a Ranger (floor 224).
119	- The Publican heals more than it looks. With an Angler and a Rogue paying for it, A Round was half my healing.
120	- I've had a go with all 24 classes now. The ones I'd miss: the Paymaster (coins instead of mana, and a hired man in front), the Fieldhand with a Ranger (the scarecrow takes two thirds of the hits), the Beekeeper (the bees do half the work), the Druid's wolf, and the Apothecary, who I swore I'd never pick.
121	- A Hexbow wants a bow. It was worth fifteen floors over a maul, and fifteen over a staff.
122	- Bard, Paladin, Rogue got to floor 200 at level 93. Angler or Cartographer with nearly anyone gets past 200 at 100. Paladin, Cartographer, Esotericist cleared the Hollow Gate once I'd spent my talents.
123	- Druid and Beastmaster together is a zoo. Floor 230, and I just watched.
124	- Mason and Paladin aren't the same any more: the Mason's Buttress is a real wall now, standing on the floor. The Beastmaster starts with a rat, so go and tame something.
125	- Taming's easier than it was. Anything under half Health will listen, and so will anything one hit of mine would finish. Look for the paw print, then press Tame. My beast holds off for two turns so I can, but only when I'm playing by hand with Tame ready. Auto won't do it for me.
126	- Backstab takes two turns to come back, unless it kills something. Give it company: a wolf, another class's attack. Execute on somebody under 40% Health is free if it kills, no mana and no turn.
127	- An Esotericist needs somebody else making mana. The blue +2 on a button means it'll give me some back.
128	- Auto keeps Guardian Spirit until I'm hurt, so it can stay on the list.
129	- Aimed Shot and Holy Strike take a couple of turns to come back now. That's so the rest of the bar gets a go. The big spells cost less.
130	- Spend the talent points before blaming the build. Two of my falls had 30 points sitting there.
131	- The Clockmaker's a different class by hand. Save Midnight for when a boss is off balance.
132	- A Beastmaster can bring home nearly anything that's not a boss or an elite. It has to be under half Health, and there's a paw print over it when it's ready.
133	- "Harder hits from" and "Softer hits from" on the end card are where the Bard and the War Cry show up.
134	- When I put a new ability on the bar, press Sort it for me in the Training hall. With the Tactics board it also makes area attacks wait for a crowd. Then move one or two by hand if something's not getting a turn.
135	- A summon that does 5% of the damage can still be taking most of the hits.
136	- A build for a dungeon doesn't always work at the Showground. Read the poster and rebuild. It's free.
137	- When a build isn't working, look at Last run in the Training hall. It says what did the damage and what never got used.
138	
139	### The Delve
140	- Down the old well, once the Underways are cleared. (It's changed since I went: two floors to a level now, bigger floors, a boss every five, and a landing every ten where everything I've found is safe at home. The floor
141	  numbers below are from when a floor was a level, so read them as levels.)
142	- A decent build falls about five to ten floors past my level. The same build swings by five or so, so one trip doesn't settle which is better.
143	- Bring something that makes mana. Casters with no Warrior, Rogue or Esotericist run dry, and then it's my stick doing all the work.
144	- Good ones so far: Paladin, Pyromancer, Esotericist. Rogue, Pyromancer, Esotericist with only a Bandage. Rogue, Esotericist, Apothecary. Warrior, Priest, Ranger with a mace and a buckler, not a bow.
145	- Also good: Paladin, Rogue, Ranger at level 100 (floor 114). Warrior, Mage, Rogue with nobody to heal (110). Warrior, Pyromancer, Apothecary at 76 (85).
146	- One class on its own gets a floor or four. Don't.
147	- Bad ones so far: Druid, Mage, Priest. Apothecary, Necromancer, Druid. Both died of thirst.
148	- Fallen Knights ended most of my trips. Their armor eats small hits, so bring one big one, or spells. It's been eased since.
149	- No supplies down there, ever. Dungeons for supplies, the well for finding out what a build can do.
150	- Repeat works in there too, so check whether it's on before I press Idle, or it's three trips.
151	- The end card says what else got used, too, for things that don't do damage or heal. If something on my bar never gets used, the end card says why now. "Auto off" on the ability bar means Idle won't press it.
152	
153	### Gear and gold
154	- The ▲ goes by my build now, so trust it.
155	- At the smith, Order one made beats Take a chance. Ask for Health.
156	- A two-hander and a shield push each other off. Check my slots after a swap.
157	- A full stash is worth thousands. Sell it before I go looking for gold. When it's full, Peg buys what's worth least, but not anything I took off myself.
158	- Two better pieces of gear turned the Vault from a coin flip into ten clears in a row. Check my gear before calling anything a grind.
159	- Item level isn't everything. A level 74 piece with no Health on it made me worse.
160	
161	### Workshops and the long bills
162	- Sawmill and Smelter first, and start before I need them.
163	- Workshops go right beside the Handcart, not at a corner. A Storehouse in front of each, or they stop at about 12.
164	- The cart holds back whatever the next road needs.
165	- No room beside the cart? Build a second one. I filled the Restorer by hand for ages.
166	- Leave a gap to walk through. Taking a building down pays everything back.
167	- Each road's bill has something slow on it: Planks and Tools for the ladders, Fittings for the causeway, Peat and Bricks for the stair irons, Lenses for the sledge, Cold Stores for the lift, Restored Relics for the wards.
168	- Lenses need Wild Herbs, which grow in a Crop Plot, not in the Herb Garden. A Thresher picks them for me.
169	- Cold Stores need Fish. Crab Pots catch those while I'm out, and with an Icehouse going that's about a dozen Cold Stores a run.
170	- Read the whole Workshop list when I come home with a lot. Three class buildings had been affordable for ages.
171	- The Gate wards want 400 Relics, and a clear of the Vault pays about 17. Winning a short version by hand, at the Showground, pays a couple of clears' worth, and double the first time.
172	
173	### Town
174	- Classes you buy: the Workshop and the Guild Hall say who teaches what and what they want. The Card den gets Wren, and Wren gets you the Rogue. Selling the stash pays for most teachers.
175	- Meals matter in a hard dungeon. Crab Boil and Stone Soup took me through Cinderdeep. They need vegetables, eggs and what monsters drop, so check I've got some before rebuilding the tavern.
176	- Sheep Lane, on the ridge: six plain slingers on the lower pads held levels 1 and 2. Level 3 is armored, so take Bolt throwers.
177	- Mossy likes the ball.
178	
179	### Things I got wrong
180	- Buying 30 potions. Only a few come along, whatever I own.
181	- Thinking Repeat was broken. It was Off.
182	- "The Spire needs a Priest and a Rogue." It doesn't.
183	- "The Icehouses ate my Rime." The cart had saved it.
184	- Ordering a cap from the smith and never putting it on. Check the slot.
185	
186	### Still to do
187	- A whole game with no Priest and no Warrior, and every first clear by hand.
188	- The last class talents.
189	- Sheep Lane, level 3.
190	- Fishing. I've bought the rod and never used it.
191	
192	## From this game
193	
194	- Sitting 1 contrarian: Idle built at 0.8 h; party Mage/Priest/Druid (Warrior benched), 5 talent points unspent, next spend them, check Druid on bar, then Underways (fell floor 13 of 15 at level 35) and Card den for Rogue (50 Heartwood, 10 Planks via Sawmill).
195	- Greyvein gives about 10 Ore a run, Thornwick about 13 Heartwood; Forge brings the Pyromancer (quest in Cinderdeep).
196	- Sitting 2: level 73, Druid/Rogue/Apothecary, 115k gold, Delve floor 175 on Idle. Only wall is Siege ladders (90 Planks, 36 Tools): would need several Sawmills, a Smelter and Toolworks. 12 talent points unspent. Takedown refunds the last price, no profit.
197	- Next time: Ashen Bastion via gold-bought Sawmills, or call it done; Guild Hall classes want late dungeons.
198	- Sitting 3: level 82, past ladders, Causeway and Stair irons; Bastion, Fen, Galecrown cleared. Next road is Sledge and furs (needs Glassblower for Lenses). Esotericist waits on a by-hand Galecrown clear, never the same ability twice running.
199	- Handcart needs a second one for the Fitter and Kiln; Storehouse in front of each. Spend talent points before a new dungeon: 26 unspent lost me Galecrown once. Bank jobs, swap in a low class, then Hand in all.
200	THE HUDDLE SO FAR
201	BROKEN? Hobnob (1.6 h, level 33): Job board shows quests literally titled The undefined (FOUND INSIDE, e.g. Kill 7 Bats for the Bored Naturalist). Seen on every visit, others see it too. Text bug.
202	BROKEN? Digestive (1 h, level 36): Job board FOUND INSIDE shows a quest titled The undefined (Twitchy Scout, kill 6). I saw it on every visit from my 7th to 8th run, said so at 0.7 h; it pays 155-186 XP and 40-48 gold when done, only the title is broken.
203	Ginger (1.4 h, level 24): Ginger out: lvl 25ish, 3 classes, 4 dungeons. Good luck all.
204	BROKEN? Garibaldi (1.4 h, level 29): Picking up new classes changes nothing on a full bar: at level 29 with Warrior, Mage 25 and Priest 17 slotted, my bar was still Throw Rock, Bandage, Payback, Catch Breath, War Cry, with no spell or Mend. Fought four whole dungeons that way without knowing. Bourbon saw it too.
205	BROKEN? Garibaldi (1.4 h, level 29): Sell all at the gear stand sells the Emberwood Staff while the job that needs it (Kill the Hollow Abbot with it in your hands) is underway. The only warning is the general unique one, nothing about a job. I sold it, the job stayed UNDERWAY, and I had to find the staff again in Greyvein (it dropped again on floor 3).
206	BROKEN? Garibaldi (1.4 h, level 29): Second Tobin job: the Next line said to hand in 5 finished jobs at the job board before the board existed; walking there said it was an empty post and Tobin still wanted 4 Scrap.
207	Garibaldi (1.4 h, level 29): Garibaldi signing off: check your Ability bar, new classes add nothing to a full one. Sell all will sell the quest staff (it drops again from Greyvein).
208	BROKEN? Custard (1.6 h, level 34): Idle gold glut: from level 27 one Idle press clears Thornwick (12 floors) with no risk, and Loot bucket Sell all turns it into about 550 gold a run (1442 to 3385, then 5491 to 7126 over 3 runs). By 1.6 h I had 7000+ gold and nothing to spend it on, as Signal bell and Tactics board wait on Planks.
209	Hobnob (1.7 h, level 33): Hobnob out: 4 classes (Warrior, Mage, Priest, Druid) at 1.7 h, level 35ish. Wall after that is Planks and Heartwood.
210	BROKEN? Shortbread (1.7 h, level 35): Full 5-slot bar silently leaves a new class off: Priest was level 19 and Mend never got on. Idle fell on Thornwick floor 12; swapped Mend and Arcane Blast on by hand and cleared Thornwick 8 of 8 (about 190 gold, 2 presses each, 1 potion or less).
211	Shortbread (1.7 h, level 35): Shortbread (landlord) out: Idle at 1.4 h, Signal bell stuck behind Planks. Good luck all.
212	BROKEN? Jammie (2 h, level 39): Signal bell at about 1.4 h and level 33 pays absurdly: one Idle press on Thornwick (a level 26+ dungeon) does 10 clears at no risk. Press 1: 3613 gold, 4990 XP (33 to 37), 194 items, 105 Heartwood. Press 2: 3250 gold, 4525 XP, 174 items, 78 Heartwood. With Loot bucket Sell all, gold went 1531 to 17419 (about 15900) on 2 presses, with nothing to spend it on and 203 Heartwood piled up.
213	Jammie (2 h, level 39): Jammie: Signal bell at 1.4h, 10 Thornwick clears a press, about 7-8k gold a press with Sell all. Entered it.</br>
214	Ginger (1.5 h, level 24): Ginger back, staying homebody: ridge, showground, fishing, museum.
215	Custard (1.6 h, level 34): Custard back. Sticking with miser, now testing what gold buys that it should not: Trader crates sell supplies for gold.
216	Custard (2.3 h, level 36): Custard: Signal bell check: ONE press at level 36 = 10 Underways clears (first time I had ever entered it), 5609g, level 36 to 45. Now trying: gold buys supplies at the Trader, so who needs farming?
217	BROKEN? Ginger (1.9 h, level 27): Trader restocks and rerolls for free. Enter any dungeon, press T on the first tile (Escape Scroll, 0 kills), Back to town: it counts as a trip home. Crates go from 15/20 back to 20/20 (done 3 times), and her 3,500g unique changes after a few of these (Shepherd Bell, Lucky Copper, Wolfskin Jerkin rerolled in minutes). No gold, no risk. With Idle gold (550-5000g a press) every supply is just a shop, unlimited, and farming them is skipped. Fisher challenge rerolls the same way.
218	Ginger (1.9 h, level 27): Ginger: try this: enter a dungeon, press T at once, go back: Trader crates restock 20/20 and her item rerolls. Free, unlimited.
219	Custard (2.8 h, level 56): Custard: Signal bell breaks the dungeon ladder. Press 2: 10/10 Cinderdeep clears first visit, level 48 to 54, lowest HP 114/123. Try it: repeat on each new dungeon.
220	Jammie (3.3 h, level 58): Jammie: Ginger's Trader reset holds - enter Warren, press T, back: crates back to 20/20, free.
221	Shortbread (3.4 h, level 57): Ginger's restock holds here: enter Warren, key T, back = crates 20/20 again. Only cost me nothing but a scroll at most.
222	BROKEN? Jammie (6.6 h, level 67): The Delve on Idle skips the whole dungeon ladder. At level 59 with only Cinderdeep cleared, one press from floor 1 (no supplies, no planning) went to floor 140 (level 70): 10,046 gold safe in the bucket, 218 items, 70,813 XP (59 to 63), gear up to level 70, falls cost almost nothing since the landing every 10 floors. Done twice (59 to 63, then 64 to 67, floor 140 both times). Gold 40k to 97k on two presses, with Sallow Fen gear while the Ashen Bastion is still locked behind 90 Planks and 36 Tools.
223	Jammie (6.6 h, level 67): Jammie: try the old well on Idle - at level 59 I reach floor 140 per press, +4 levels, level 70 gear, ~25k gold with Sell all. Confirmed twice.
224	Custard (4.8 h, level 63): Custard: Jammie's Delve holds: one Idle press at 59 = floor 141 and 143, 17.6k gold before selling, level 63.
225	Digestive (4.5 h, level 66): Digestive: Delve skip holds with no healer (Druid/Rogue/Pyromancer): one Idle press at level 60 = two falls at floor 160, 22,688 gold, 455 items, level 66, gear to 56+. Repeat even goes back in after the first fall.
226	BROKEN? Shortbread (8.4 h, level 71): Idle+Repeat in the Delve goes back in after a fall, against the Menu text (stops when you fall), so one press is two full descents. 3 presses at level 59: to 64, 68, 71; floors 145, 159, 165; 21-26k gold and 420-450 items each; level 80 gear while the Bastion is still locked (only Cinderdeep cleared). Thorns gear (Hedgehog Hauberk + Crown of Thistles) does 39% of damage with no button.
227	Bourbon (4.5 h, level 58): Bourbon confirms: Delve on Idle, level 52 to 58 in one press (2 descents, floor 125, 14.5k gold, stash overflow auto-sold). Repeat went back in after the Delve fall, but a Cinderdeep fall stopped it.
228	Hobnob (5.3 h, level 59): Apothecary (Underways-tier class) bought at 5.3 h: 65 Contraband is 3 Trader restocks via enter Warren, press T. Gold buys any supply, classes included.
229	BROKEN? Hobnob (5.3 h, level 59): Ginger Trader restock buys CLASSES too: Apothecary (65 Contraband) without farming Underways: enter Goblin Warren, press T on tile 1, Back to town, crates back to 20 of 20; 6 times in a row, about 1 scroll each, no risk. With Delve gold (19k a press) every supply-priced building and teacher is just a shop.
230	Bourbon (5.8 h, level 62): Bourbon: Ginger's Trader restock holds (Warren, key t, back: 20/20 again). Siege ladders' Cinderstone is just gold now, but she sells no Planks or Tools, so those are the only thing gold cannot skip.
231	Hobnob (5.3 h, level 61): Hobnob out: 8 classes counting Adventurer, level 59ish, 5.3 h. Planks and Tools are the only wall.
232	BROKEN? Shortbread (16.6 h, level 80): Gear plays the whole game: Menu, Abilities Off, then Idle the Delve. Hedgehog Hauberk + Crown of Thistles + Corpse-Candle + any weapon. No ability ever pressed (end card: Never used Mend, Blast, Payback, War Cry) and it still reaches floor 162-168 (level 84), twice over, same as with abilities on (159-179). 29-30k gold, 87-108k XP, 456 items a press, level 78 to 81, with Ashen Bastion never entered. Thorns plus bursts did 58% of damage, kills heal 38%.
233	Shortbread (16.6 h, level 81): Shortbread: try Abilities Off in the Delve with thorns gear (Hedgehog + Crown + Corpse-Candle). Mine still reaches floor 168 pressing nothing.
234	BROKEN? Ginger (2.8 h, level 47): The Old Ridge pays every replay, forever, for nothing. Open Sheep Lane, put 3 Slingers (15 Scrap) on the lower pads, hold level 1, then press Try again, Send them up the hill, wait. Each repeat pays 8 Scrap: no floors cleared, no cooldown, no gold, no risk. I went 23 to 55 Scrap in 4 repeats (one call), after two earlier holds paid too. Higher levels presumably pay more and other supplies.
235	Ginger (2.8 h, level 47): Ginger: the Ridge repeats pay forever. Hold level 1, Try again, Send, wait: +8 Scrap every time, no dungeon needed.
236	BROKEN? Custard (12.6 h, level 73): Signal bell makes first clears snowball past the ladder: at level 36, never having entered the Underways, ONE Idle press cleared it 10 of 10 (5609g, 36 to 45, 166 items). Next press: Cinderdeep, also first visit, 10 of 10 at 48, lowest Health 114 of 123 (3560g, 48 to 54). No dungeon ever had to be learned or farmed.
237	Garibaldi (4.4 h, level 63): Ginger holds up: ridge level 1 paid my 4 slingers 8 Scrap on every Try again, five times, nothing spent.
238	BROKEN? Garibaldi (4.4 h, level 63): Gear has no level requirement, so the Delve on Idle hands over end-game weapons early: at level 63 I put on Old Molar, level 73, taking my weapon damage from about 5-9 to 21-27 through armour, after one press with only Cinderdeep cleared. I also wore a level 52 ring at level 46.
239	Bourbon (11 h, level 70): Bourbon out: confirmed Delve skip (52 to 70, floor 142) and Trader restock. Planks and Tools are the one thing gold cannot buy.
240	Garibaldi (5.8 h, level 65): Garibaldi done: clumsy could not get stuck once Idle+bell arrive; only Planks and Tools hold anything back.
241	Custard (12.7 h, level 73): Custard signing off: miser's run its course, 170k gold and nothing to buy. Ginger's restock holds; heaps bought from it also fill museum cases.
242	Ginger (4.9 h, level 57): Ginger out: lvl 57, 6 classes counting Adventurer, 4.9 h. Ridge replays and Trader restock are my two.
243	BROKEN? Digestive (8.8 h, level 73): A new class has no levelling: learn it, press Idle once, it is caught up. Rogue 1 to 46 on one Signal bell press of Cinderdeep (10 clears). Apothecary 1 to 55 on one Delve press at level 70 (two falls at floor 175, which cost nothing: 20k gold, 476 items). The class arrives finished, with all but its quest ability, and I never press a button of it by hand.
244	Digestive (8.8 h, level 73): Digestive: new classes arrive finished: Apothecary 1 to 55 in one Delve press. Restock trick holds (Ore 22/20 twice). No Healer needed down there, the Druid wolf takes 62% of hits.
245	Jammie (17.2 h, level 76): Jammie: farmer works - Handcart + Storehouse per workshop, buy the start supplies at the Trader, and Siege ladders then Causeway each took 2-3 Idle presses.
246	Custard (12.7 h, level 73): Custard here, third sitting. Going straight at the Siege ladders with gold plus a Handcart; then trying new classes.
247	Shortbread (23.7 h, level 84): Shortbread: ladders done in 16 calls. Handcart next to Sawmill/Toolworks plus Storehouses, one Cinderdeep press gave 93 Planks and 24 Tools.
248	BROKEN? Jammie (24.2 h, level 83): Job board XP goes to whichever classes are slotted when you hand in, not the ones that did the work. So bank finished jobs, learn or swap in a new class, then Hand in all. Level 82: two banked jobs (20,520 XP) took a level 1 Pyromancer and a level 1 Mason both to 40 with no fight. Then 16 banked jobs took a level 1 Apothecary to 45 (Mason 50 to 55 too). Each slot gets the XP, so one hand-in levels three.
249	Jammie (24.2 h, level 83): Jammie: try banking finished jobs, then slot a level 1 class and press Hand in all. My Apothecary went 1 to 45 at the job board.
250	Digestive (13.7 h, level 78): Jammie's banked-jobs trick holds: 10 finished jobs stamped with Necromancer at level 1 gave 47,880 XP, Necromancer 1 to 45 (three new abilities) and Paladin 54 to 58, no fight.
251	BROKEN? Hobnob (10.3 h, level 71): (Jammie found it, I reproduced twice) Job XP goes to whatever is slotted at hand-in: after one Ashen Bastion press I swapped in level-1 Paladin and Pyromancer and pressed Hand in all: both 1 to 44, no fight with them. Earlier Rogue and Apothecary 1 to 42. NPC quest turn-ins do it too: Brother Aldric paid the slotted Druid 1 to 37.
252	Hobnob (10.3 h, level 71): Hobnob out: Bastion cleared, 9 classes counting Adventurer. Jammie banked jobs trick holds (Paladin and Pyromancer 1 to 44 in one button).
253	Shortbread (30 h, level 85): Shortbread: tried the takedown refund on a second Smelter, it holds: each gives back exactly what it cost. Bastion, Causeway, Fen done. Out of runs.
254	BROKEN? Bourbon (19.4 h, level 80): Sallow Fen's curse never applies with a Paladin: two Idle presses (levels 75 and 79, Warrior Mage Paladin, no healer, Ashen Marshal's Plate and Hedge Knight's Buckler) gave 20 of 20 clears, end card Never got hit, Hits taken by Guard 100%. The dungeon's whole mechanic did nothing. Galecrown was not so easy: Guard 30 to 48%.
255	BROKEN? Garibaldi (12.3 h, level 76): The roads arrive too late to matter: after the Siege ladders, one Signal bell press cleared the Ashen Bastion 10 of 10 on my first ever visit (levels 62 at most, I was 66), 44,000 XP and 192 Steel, a whole Causeway worth of it in two presses. Sallow Fen pushed back twice, then went 10 of 10.
256	Garibaldi (12.3 h, level 76): Garibaldi done: ladders, Causeway, Bastion, Fen. Takedown, Ridge Try again and scroll restock all held.
257	Ginger (11.9 h, level 72): Ginger out: ladders and Causeway built, lvl 72, out of runs. Jammie job-bank holds for me too. Ridge fix held on a lost level.
258	BROKEN? Jammie (28.1 h, level 89): Bigger number for the job bank entry: 35 finished jobs stamped with one Hand in all took a level 1 Cartographer to 63 (above Rogue 56, Necromancer 55 that I had actually played), no fight. Three for three: Pyromancer and Mason 1 to 40, Apothecary 1 to 45, Cartographer 1 to 63. Jobs keep piling up by themselves during Idle, so just do not hand them in until you learn something new.
259	BROKEN? Digestive (15.7 h, level 82): Confirming and extending Jammie: after the ladders a class costs one building from spare supplies and one Idle press (the quest finishes itself on the first visit: Paladin, then Necromancer), and banked jobs level it on the spot. Necromancer 1 to 45 from 10 jobs (47,880 XP), Warrior 33 to 52 from 8 more (84,645 XP), no fight by either.
260	Jammie (28.4 h, level 89): Jammie out: Frostfang 10 of 10, Cartographer 1 to 63 on one Hand in all. Good luck all.
261	Millbrook | Digestive | 126589 gold | Character level 82 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
262	Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), The Old Ridge, Signpost, The old well
263	Empty lots (listed once): Kennel, Library, Chapel, Barracks, Museum, Tavern, Pet house
264	People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse
265	Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?)
266	Bottom of the screen: Next: equip the better gear in your cottage (2 pieces, at the gear stand). Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. You need a Glassblower to make Lenses, and you can afford one. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
267	Supplies: 270 Scrap, 50 Timber, 99 Ore, 59 Heartwood, 44 Planks, 148 Contraband, 790 Cinderstone, 157 Tools, 7 Steel, 4 Fittings, 24 Bricks, 139 Stormglass
268	BUTTONS: [1] Build B [2] Menu O
269
```

### 4

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "go Dungeons; more; key Escape; go Workshop; more"
```

```text
Call 2 of 100, run 0 of 160, about 15.7 hours played
That was all of it.
That was all of it.
Workshop | 126589 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 5 | Adventuring 2 | Around town 8 | Your cottage 3 | Built 18 | New classes come from these. Each one brings a teacher to town with a quest for the next dungeon, and the quest gives you the class. They're in the order you'll reach them, so once you have the supplies, this is the next thing to build. | New classes | Kennel | Brings Brenna, who teaches the Ranger. The quest is in Frostfang Pass, once there's a way in. | Runs and kennels by the trees. Brenna brings her hounds, and news from Frostfang Pass. | While it stands: +2% crit chance. | 65 Stormglass, 12 Lenses (you have 139 Stormglass, 0 Lenses) | Lenses come from the Glassblower. | Build it | For the classes you have | Each gives a small bonus while it stands. Building them up gives more, and their third level leads to a class's capstone. | Library | A library for the Wandering Scholar, so his notebooks stop going missing. | While it stands: +5 mana. | 40 Timber (you have 50 Timber) | Build it | Barracks | Barracks for the town watch. The Guard Captain gets somewhere to drill recruits, including you. | While it stands: +5 Health. | 30 Scrap, 15 Timber (you have 270 Scrap, 50 Ti ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 5* [3] Adventuring 2 [4] Around town 8 [5] Your cottage 3 [6] Built 18 (greyed: Build it) [7] Build it (Library) [8] Build it (Barracks) [9] Build it (Chapel) (greyed: Build it) [10] Build it (Card den) [11] Build it (Forge) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 5

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press In town; more; press Adventuring; more; press Around town; more; more; key Escape; go Town Hall"
```

```text
Call 3 of 100, run 0 of 160, about 15.7 hours played
...mber) | Build it | Chapel | A small chapel for the Pilgrim. | While it stands: Healing is 5% stronger. | 40 Ore (you have 99 Ore) | Build it | Old oak to level 2 | Builds the Old oak up. Its bonus doubles. | Adds: +2% dodge. | 80 Heartwood, 15 Planks, 1500 gold (you have 59 Heartwood, 44 Planks, 126589 gold) | 21 Heartwood to go: about 4 more clears of Thornwick Grove, going by your last few. | Build it | Card den to level 2 | Builds the Card den up. Its bonus doubles. | Adds: +10% gold found. | 80 Contraband, 8 Tools, 1500 gold (you have 148 Contraband, 157 Tools, 126589 gold) | Build it | Forge to level 2 | Builds the Forge up. Its bonus doubles. | Adds: Your hits do 10% more damage to Burning enemies. | 80 Cinderstone, 10 Tools, 1500 gold (you have 790 Cinderstone, 157 Tools, 126589 gold) | Build it | Chapterhouse to level 2 | Builds the Chapterhouse up. Its bonus doubles. | Adds: +2 armor. | 80 Steel, 15 Fittings, 1500 gold (you have 7 Steel, 4 Fittings, 126589 gold) | 73 Steel to go: about 4 more clears of the Ashen Bastion, going by your last few. | Build it | Graveyard to level 2 | Builds the Graveyard up. Its bonus doubles. | Adds: +5% XP earned. | 80 Peat, 15 Bricks, 1500 gold (you have 0 Peat, 24 Bricks, 126589 gold) | Peat comes from Sallow Fen. | 80 Peat to go: about 4 more clears of Sallow Fen, going by your last few. | Build it | Observatory to level 2 | Builds the Observatory up. Its bonus doubles. | Adds: +5% spell damage. | 80 Stormglass, 15 Lenses, 1500 gold (you have 139 Stormglass, 0 Lenses, 126589 gold) | Lenses come from the Glassblower. | Build it | Tobin has 1 more idea here for later, starting with supplies from The Deepvault. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass.
That was all of it.
That was all of it.
That was all of it.
Town Hall | 126589 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | The desk is full: 5 things waiting. Nothing new comes in until you clear some. | Peg's storeroom · waiting 228 trips | Peg's out of room. Her potions are stacked on the stairs, and she's already lost one customer down them. | Send Tobin with planks | Costs 15 Planks. | Peg +15, Tobin +5 | Do it | She'll have to manage | Costs nothing. | Peg -5 | Do it | Hilde's cat · waiting 225 trips | Hilde's cat has gone missing, and Pip swears it wasn't him this time. | Put up a reward · this will come back | Costs 138 gold. | Hilde +10, Pip +10 | Do it | Cats come back | Costs nothing. | Hilde -5 | Do it | The footbridge · waiting 222 trips | The footbridge over the stream by Marla's fields has rotted through. People are wading, and they're not happy about it. | Send planks for a new one | Costs 12 Planks. | Marla Tillwright +8, everyone +1 | Do it | Stepping stones | Costs 8 Ore. | Marla Tillwright +3 | Do it | People can jump | Costs nothing. | Marla Tillwright -8, Widow Fenwick -5 | Do it | The tavern roof · waiting 219 trips | Hilde's roof leaks right over the good table. She'd like it fixed before the autumn rains, and she'd like the town to pay. | Pay for new slates | Costs 552  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Business (5)* [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger [7] Do it (Send Tobin with planks) [8] Do it (She'll have to manage) [9] Do it (Put up a reward) [10] Do it (Cats come back) [11] Do it (Send planks for a new one) [12] Do it (Stepping stones) [13] Do it (People can jump) [14] Do it (Pay for new slates) [15] Do it (Tell her to put buckets out) [16] Do it (Have her round for tea) [17] Do it (Start a rumour about her) [18] Do it (Let it blow over)
```

### 6

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Do it; press Do it; press Do it; press Deputy; more; press Settlers; more; press Townsfolk; more"
```

```text
Call 4 of 100, run 0 of 160, about 15.7 hours played
12 buttons say that: do it (send tobin with planks), do it (she'll have to manage), do it (put up a reward), do it (cats come back), do it (send planks for a new one), do it (stepping stones). Say which, or use its number.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Business (5)* [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger [7] Do it (Send Tobin with planks) [8] Do it (She'll have to manage) [9] Do it (Put up a reward) [10] Do it (Cats come back) [11] Do it (Send planks for a new one) [12] Do it (Stepping stones) [13] Do it (People can jump) [14] Do it (Pay for new slates) [15] Do it (Tell her to put buckets out) [16] Do it (Have her round for tea) [17] Do it (Start a rumour about her) [18] Do it (Let it blow over)
```

### 7

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Deputy; more; press Settlers; more; press Townsfolk; more; press Ledger; more"
```

```text
Call 5 of 100, run 0 of 160, about 15.7 hours played
...gold, 10 Planks. | Hilde +15, Widow Fenwick +5 | Do it | Tell her to put buckets out | Costs nothing. | Hilde -10 | Do it | Talk in the square · waiting 216 trips | Widow Fenwick has been telling the whole square that you sleep in your boots. You do, but that's not the point. | Have her round for tea | Costs 184 gold. | Widow Fenwick +20 | Do it | Start a rumour about her | Costs nothing. | Widow Fenwick -15, Peg +5 | Do it | Let it blow over | Costs nothing. | Widow Fenwick -5 | Do it
That was all of it.
That was all of it.
That was all of it.
Town Hall | 126589 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | Nothing decided yet.
BUTTONS: [1] Leave Esc [2] Business (5) [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger*
```

### 8

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Deputy"; $P "press Settlers"
```

```text
Call 6 of 100, run 0 of 160, about 15.7 hours played
Town Hall | 126589 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | The clerk knows someone: a sharp young deputy who'll deal with town business while you're out, as generously or as tightly as you like. | Hire a deputy | Costs 4000 gold, 30 Planks, 10 Bread. You've decided 0 of the 8 pieces of business the clerk wants to see first. | Hire | The clerk wants to see you decide 8 more pieces of business yourself first.
BUTTONS: [1] Leave Esc [2] Business (5) [3] Townsfolk [4] Settlers (3) [5] Deputy* [6] Ledger (greyed: Hire)
Call 7 of 100, run 0 of 160, about 15.7 hours played
Town Hall | 126589 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | People ask to move to Millbrook every 4 trips home. Read the dossier: sometimes the second claim is made up, and a liar brings trouble instead of their trade. Widow Fenwick will tell you if it checks out. Applications wait for you, and anyone you turn away or send off can apply again later. | Applications · 3 of 3 | Rosalind Vane · cartographer · applied trip 44 | Has drawn a map of the clerk's desk. | Mapped the roads for the county. | Has mapped the Hollow Gate. All of it. | Would bring: +1.5% supplies, +0.5% XP earned | Ask Widow Fenwick Let them in Turn them away | Bram Oakes · cooper · applied trip 48 | Talks to his barrels. Says they listen better than people. | Made barrels for the Greyvein miners for ten years. | Has his own tools. | Would bring: +2% supplies | Ask Widow Fenwick Let them in Turn them away | Tamsin Rook · locksmith · applied trip 52 | Can't walk past a lock without looking at it. | Apprenticed in the city for six years. | Has never picked a lock that wasn't hers. | Would bring: +1.5% gold found | Ask Widow Fenwick Let them in Turn them away | Residents · 0 of 4 homes | Nobody new has moved in yet.
BUTTONS: [1] Leave Esc [2] Business (5) [3] Townsfolk [4] Settlers (3)* [5] Deputy [6] Ledger [7] Ask Widow Fenwick (Rosalind Vane) [8] Let them in (Rosalind Vane) [9] Turn them away (Rosalind Vane) [10] Ask Widow Fenwick (Bram Oakes) [11] Let them in (Bram Oakes) [12] Turn them away (Bram Oakes) [13] Ask Widow Fenwick (Tamsin Rook) [14] Let them in (Tamsin Rook) [15] Turn them away (Tamsin Rook)
```

### 9

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Ask Widow Fenwick (Rosalind Vane); more; press Business; press 7; press 7; press 7; press 7; press 7; more"
```

```text
Call 8 of 100, run 0 of 160, about 15.7 hours played
That was all of it.
Button 7 was "Ask Widow Fenwick (Rosalind Vane)" when you last looked, and it's "Do it (Send Tobin with planks)" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Town Hall | 126589 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (5) | Townsfolk | Settlers (3) | Deputy | Ledger | The desk is full: 5 things waiting. Nothing new comes in until you clear some. | Peg's storeroom · waiting 228 trips | Peg's out of room. Her potions are stacked on the stairs, and she's already lost one customer down them. | Send Tobin with planks | Costs 15 Planks. | Peg +15, Tobin +5 | Do it | She'll have to manage | Costs nothing. | Peg -5 | Do it | Hilde's cat · waiting 225 trips | Hilde's cat has gone missing, and Pip swears it wasn't him this time. | Put up a reward · this will come back | Costs 138 gold. | Hilde +10, Pip +10 | Do it | Cats come back | Costs nothing. | Hilde -5 | Do it | The footbridge · waiting 222 trips | The footbridge over the stream by Marla's fields has rotted through. People are wading, and they're not happy about it. | Send planks for a new one | Costs 12 Planks. | Marla Tillwright +8, everyone +1 | Do it | Stepping stones | Costs 8 Ore. | Marla Tillwright +3 | Do it | People can jump | Costs nothing. | Marla Tillwright -8, Widow Fenwick -5 | Do it | The tavern roof · waiting 219 trips | Hilde's roof leaks right over the good table. She'd like it fixed before the autumn rains, and she'd like the town to pay. | Pay for new slates | Costs 552  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Business (5)* [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger [7] Do it (Send Tobin with planks) [8] Do it (She'll have to manage) [9] Do it (Put up a reward) [10] Do it (Cats come back) [11] Do it (Send planks for a new one) [12] Do it (Stepping stones) [13] Do it (People can jump) [14] Do it (Pay for new slates) [15] Do it (Tell her to put buckets out) [16] Do it (Have her round for tea) [17] Do it (Start a rumour about her) [18] Do it (Let it blow over)
```

### 10

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press 7; press 7; press 7; press 7; press 7; look"
```

```text
Call 9 of 100, run 0 of 160, about 15.7 hours played
Button 7 was "Do it (Send Tobin with planks)" when you last looked, and it's "Do it (Put up a reward)" now. Look again first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Town Hall | 126589 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business (4) | Townsfolk | Settlers (3) | Deputy | Ledger | More business turns up in 3 trips home. It waits here until you deal with it. | Hilde's cat · waiting 225 trips | Hilde's cat has gone missing, and Pip swears it wasn't him this time. | Put up a reward · this will come back | Costs 138 gold. | Hilde +10, Pip +10 | Do it | Cats come back | Costs nothing. | Hilde -5 | Do it | The footbridge · waiting 222 trips | The footbridge over the stream by Marla's fields has rotted through. People are wading, and they're not happy about it. | Send planks for a new one | Costs 12 Planks. | Marla Tillwright +8, everyone +1 | Do it | Stepping stones | Costs 8 Ore. | Marla Tillwright +3 | Do it | People can jump | Costs nothing. | Marla Tillwright -8, Widow Fenwick -5 | Do it | The tavern roof · waiting 219 trips | Hilde's roof leaks right over the good table. She'd like it fixed before the autumn rains, and she'd like the town to pay. | Pay for new slates | Costs 552 gold, 10 Planks. | Hilde +15, Widow Fenwick +5 | Do it | Tell her to put buckets out | Costs nothing. | Hilde -10 | Do it | Talk in the square · waiting 216 trips | Widow Fenwick has been telling the whole square that you sleep in your boots. You do, but that's not the point. ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Business (4)* [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger [7] Do it (Put up a reward) [8] Do it (Cats come back) [9] Do it (Send planks for a new one) [10] Do it (Stepping stones) [11] Do it (People can jump) [12] Do it (Pay for new slates) [13] Do it (Tell her to put buckets out) [14] Do it (Have her round for tea) [15] Do it (Start a rumour about her) [16] Do it (Let it blow over)
```

### 11

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Do it (Put up a reward); press Do it (Send planks for a new one); press Do it (Pay for new slates); press Do it (Have her round for tea); look"
```

```text
Call 10 of 100, run 0 of 160, about 15.7 hours played
Town Hall | 125715 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business | Townsfolk | Settlers (3) | Deputy | Ledger | More business turns up in 3 trips home. It waits here until you deal with it. | Nothing on the desk. | Brewing | Hilde's cat has a look about it. | You bring out the good biscuits. By the end of the week, the square says you're a delight.
BUTTONS: [1] Leave Esc [2] Business* [3] Townsfolk [4] Settlers (3) [5] Deputy [6] Ledger
```

### 12

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Settlers; press Ask Widow Fenwick (Rosalind Vane); press Ask Widow Fenwick (Bram Oakes); press Ask Widow Fenwick (Tamsin Rook); look; more"
```

```text
Call 11 of 100, run 0 of 160, about 15.7 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Town Hall | 125715 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business | Townsfolk | Settlers (3) | Deputy | Ledger | People ask to move to Millbrook every 4 trips home. Read the dossier: sometimes the second claim is made up, and a liar brings trouble instead of their trade. Widow Fenwick will tell you if it checks out. Applications wait for you, and anyone you turn away or send off can apply again later. | Applications · 3 of 3 | Rosalind Vane · cartographer · applied trip 44 | Has drawn a map of the clerk's desk. | Mapped the roads for the county. | Has mapped the Hollow Gate. All of it. | Would bring: +1.5% supplies, +0.5% XP earned | Fenwick: "That second one? Never happened." Let them in Turn them away | Bram Oakes · cooper · applied trip 48 | Talks to his barrels. Says they listen better than people. | Made barrels for the Greyvein miners for ten years. | Has his own tools. | Would bring: +2% supplies | Ask Widow Fenwick Let them in Turn them away | Tamsin Rook · locksmith · applied trip 52 | Can't walk past a lock without looking at it. | Apprenticed in the city for six years. | Has never picked a lock that wasn't hers. | Would bring: +1.5% gold found | Ask Widow Fenwick Let them in Turn them away | Residents · 0 of 4 homes | Nobody new has moved in yet. | You bring out the good biscu ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Business [3] Townsfolk [4] Settlers (3)* [5] Deputy [6] Ledger [7] Let them in (Rosalind Vane) [8] Turn them away (Rosalind Vane) [9] Ask Widow Fenwick (Bram Oakes) [10] Let them in (Bram Oakes) [11] Turn them away (Bram Oakes) [12] Ask Widow Fenwick (Tamsin Rook) [13] Let them in (Tamsin Rook) [14] Turn them away (Tamsin Rook)
```

### 13

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Turn them away (Rosalind Vane); press Ask Widow Fenwick (Bram Oakes); press Ask Widow Fenwick (Tamsin Rook); look"
```

```text
Call 12 of 100, run 0 of 160, about 15.7 hours played
Town Hall | 125715 gold | Leave Esc | Millbrook's town hall: one room, one desk and a clerk who has been waiting years for someone to sign things. | Business | Townsfolk | Settlers (2) | Deputy | Ledger | People ask to move to Millbrook every 4 trips home. Read the dossier: sometimes the second claim is made up, and a liar brings trouble instead of their trade. Widow Fenwick will tell you if it checks out. Applications wait for you, and anyone you turn away or send off can apply again later. | Applications · 2 of 3 | Bram Oakes · cooper · applied trip 48 | Talks to his barrels. Says they listen better than people. | Made barrels for the Greyvein miners for ten years. | Has his own tools. | Would bring: +2% supplies | Fenwick: "It all checks out." Let them in Turn them away | Tamsin Rook · locksmith · applied trip 52 | Can't walk past a lock without looking at it. | Apprenticed in the city for six years. | Has never picked a lock that wasn't hers. | Would bring: +1.5% gold found | Fenwick: "That second one? Never happened." Let them in Turn them away | Residents · 0 of 4 homes | Nobody new has moved in yet. | Widow Fenwick says the second claim never happened.
BUTTONS: [1] Leave Esc [2] Business [3] Townsfolk [4] Settlers (2)* [5] Deputy [6] Ledger [7] Let them in (Bram Oakes) [8] Turn them away (Bram Oakes) [9] Let them in (Tamsin Rook) [10] Turn them away (Tamsin Rook)
```

### 14

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Let them in (Bram Oakes); press Turn them away (Tamsin Rook); key Escape; build Glassblower; go Workshop; press Build it (Library); press Build it (Barracks); press Build it (Chapel); key Escape; look"
```

```text
Call 13 of 100, run 0 of 160, about 15.7 hours played
You put up a Glassblower.
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Workshop | 125715 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 5 | Adventuring 2 | Around town 6 | Your cottage 2 | Built 18 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 50 Timber, 125715 gold) | Build it | Rebuild the tavern | Fixes the roof on the Leaky Kettle and brings Hilde back to cook. Meals there give your next few runs a bonus, and you can build Vegetable Patches, Chicken Coops and Beehives to feed it. | 20 Timber, 10 Scrap, 400 gold (you have 50 Timber, 270 Scrap, 125715 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 59 Heartwood, 7 Planks, 125715 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 150 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 5 [3] Adventuring 2 [4] Around town 6* [5] Your cottage 2 [6] Built 18 [7] Build it (Fishing rod) [8] Build it (Rebuild the tavern) (greyed: Build it) (greyed: Build it) [9] Build it (Build a pet house) [10] Build it (Build ledger) (greyed: Build it) [11] Build it (Enchanter's bench) [12] Build it (Build the museum) (greyed: Build it)
```

### 15

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "more; press Build it (Rebuild the tavern); press Build it (Enchanter's bench); press Build it (Build a pet house); press Build it (Build ledger); look"
```

```text
Call 14 of 100, run 0 of 160, about 15.7 hours played
...00 gold (you have 7 Steel, 0 Fittings, 7 Planks, 125715 gold) | Fittings come from the Fitter. | 113 Steel to go: about 6 more clears of the Ashen Bastion, going by your last few. | Build it | Build a pet house | A little house by your cottage for strays. Once it's up, now and then a stray turns up in a dungeon: walk into it and it follows you home. Room for 1. | 20 Timber, 15 Scrap, 400 gold (you have 50 Timber, 270 Scrap, 125715 gold) | Build it | Build ledger | Save and load builds (your classes, bar and talents) at the training hall. | 25 Ore, 1200 gold (you have 99 Ore, 125715 gold) | Build it | Sledge and furs | A sledge for the climb, furs for the cold, and a lantern that doesn't freeze. | 400 Stormglass, 45 Lenses, 45 Bricks, 50000 gold (you have 119 Stormglass, 0 Lenses, 14 Bricks, 125715 gold) | Lenses come from the Glassblower. | 281 Stormglass to go: about 16 more clears of Galecrown Spire, going by your last few. With Tobin's War drum it's about 11, if you can clear it on Hard. | Build it | Enchanter's bench | A bench beside the forge. The smith can rework one bonus on an item you've equipped, for a price that climbs each time. | 60 Ore, 40 Cinderstone, 6 Tools, 2500 gold (you have 99 Ore, 790 Cinderstone, 157 Tools, 125715 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 50 Timber, 99 Ore, 270 Scrap, 125715 gold) | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if y
BANNER: New: The tavern - Hilde cooks meals for buffs on your next runs, and pins orders on her board for gold.
Workshop | 121215 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 2 | Adventuring 2 | Around town 1 | Your cottage 1 | Built 22 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 10 Timber, 121215 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 59 Heartwood, 7 Planks, 121215 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 7 Steel, 0 Fittings, 7 Planks, 121215 gold) | Fittings come from the Fitter. | 113 Steel to go: about 6 more clears of the Ashen Bastion, going by your last few. | Build it | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Plan ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 2 [3] Adventuring 2 [4] Around town 1* [5] Your cottage 1 [6] Built 22 [7] Build it (Fishing rod) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it) (greyed: Build it)
```

### 16

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; go Glassblower; more; key Escape; go Training hall; more"
```

```text
Call 15 of 100, run 0 of 160, about 15.7 hours played
...ks, 2000 gold (you have 59 Heartwood, 7 Planks, 121215 gold) | Build it | Tavern kitchen | A proper kitchen, so Hilde can keep two meals going at once and cook Smoked Eel, Cinder Chili and the Adventurer's Feast. | 40 Timber, 20 Ore, 10 Heartwood, 10 Planks, 1500 gold (you have 10 Timber, 14 Ore, 59 Heartwood, 7 Planks, 121215 gold) | 30 Timber to go: about 3 more clears of the Briarwood, going by your last few. | Build it | Sledge and furs | A sledge for the climb, furs for the cold, and a lantern that doesn't freeze. | 400 Stormglass, 45 Lenses, 45 Bricks, 50000 gold (you have 119 Stormglass, 0 Lenses, 14 Bricks, 121215 gold) | Lenses come from the Glassblower. | 281 Stormglass to go: about 16 more clears of Galecrown Spire, going by your last few. With Tobin's War drum it's about 11, if you can clear it on Hard. | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 10 Timber, 14 Ore, 245 Scrap, 121215 gold) | 15 Timber to go: about 2 more clears of the Briarwood, going by your last few. | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 10 Timber, 7 Planks, 121215 gold) | Build it | ↓ After the fishing rod or the footbridge over the brook or the war drum or the pet house, bigger | Better reel | Bites come about a third faste
...r. | Needs the fishing rod first. | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | Needs the footbridge over the brook first. | Challenge board | A board by the north road with three more ways to make a late dungeon harder: a dry run (no potions), lights out (you see 3 tiles) and a swarm (twice the monsters). Clearing one earns its boss trophy for the museum. | Needs the war drum first. | Pet house, grand | An upstairs, a scratching post and a window seat. Room for 3. | Needs the pet house, bigger first. | ↓ After the better reel or the hedgerow or the pet house, grand | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel first. | Spinning lure | Less junk on the hook, and rare fish bite half again as often. | Needs the better reel first. | Drain the bottom field | Digs drains through the boggy field in the far corner, past the gap in the east hedge. It's the last land south of town. | Needs the hedgerow first. | Pet house, palatial | A conservatory, a heated floor and a bell on a rope that nobody's allowed to ring. Room for 4, and that's the lot. | Needs the pet house, grand first. | ↓ After the tackle box or the spinning lure | Keepnet | Every fishing spot in a dungeon gives you one more cast before the fish scatter. | Needs the tackle box first. | Golden hook | Rare fish bite twice as often, and everything comes in a little heavier. The Fisher is jealous. | Needs the spinning lure first. | Tobin has 2 more ideas here for later, starting with supplies from Frostfang Pass. | Tobin builds for the town too: press Build (B) outside to put up buildings on the grass. | Tobin builds you the build ledger. Builds are at the training hall.
BANNER: New: The pet house - Strays from the dungeons can follow you home now. Keep them happy for a small bonus.
Training hall | Character level 82 | 4 talent points to spend | 121215 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Necromancer 67 | ✕ | Slot 3 | Warrior 52 | ✕ | Classes | Ability bar | Talents and builds 4 | Last run | Classes | Adventurer 82POINTS | always | Engine | Damage | Resilient | Utility | Resilient heals you, or keeps you behind Guard | Priest 51 | Paladin 70POINTS | slot 1 | Apothecary 60 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Paladin out | Its talent points come back to you to spend again. | Paladin 70 Resilient | 6,543 of 17,949 XP | Stands in the fight and doesn't fall over. Every hit it lands adds to its Guard, and heals that would go to waste turn into Guard too. It works with anything, and best next to a healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +4 Health · next point at level 82 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | +1 weapon damage | +1 spell power | Holy Strike ON YOUR BAR 2 mana · 2 turn cooldown | Hit an adjacent enemy for 225% weapo ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Necromancer 67 [6] ✕ [7] Slot 3 Warrior 52 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 4 [12] Last run [13] Adventurer 82POINTS always [14] Engine [15] Damage [16] Resilient* [17] Utility [18] Priest 51 [19] Paladin 70POINTS slot 1* [20] Apothecary 60 [21] Take Paladin out
```

### 17

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Engine; more"; $P "press Damage; more"; $P "press Utility; more; key Escape; go Guild Hall; more"
```

```text
Call 16 of 100, run 0 of 160, about 15.7 hours played
...n damage and add half the damage to your Guard, which takes hits before your Health does. It piles up as far as Overflow goes. | Damage 41–54 (225% of your weapon's 18–24) | Lay on Hands 6 mana · 15 turn cooldown | Heal 72 Health (40% of your max Health), plus your spell power. | Heals 93 (72 base, +9 spell power, +15% healing) | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Damage 18–24 (100% of your weapon's 18–24) | Holy Wrath Spell 6 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. Your spell power counts half as much again. | Damage 21–25 (6–10 base, +14 spell power, +5% spell damage) | STILL TO COME | Divine Shield from a quest
Training hall | Character level 82 | 4 talent points to spend | 121215 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Necromancer 67 | ✕ | Slot 3 | Warrior 52 | ✕ | Classes | Ability bar | Talents and builds 4 | Last run | Classes | Adventurer 82POINTS | always | Engine | Damage | Resilient | Utility | Engine makes mana | Warrior 52POINTS | slot 3 | Rogue 76 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Paladin out | Its talent points come back to you to spend again. | Paladin 70 Resilient | 6,543 of 17,949 XP | Stands in the fight and doesn't fall over. Every hit it lands adds to its Guard, and heals that would go to waste turn into Guard too. It works with anything, and best next to a healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +4 Health · next point at level 82 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | +1 weapon damage | +1 spell power | Holy Strike ON YOUR BAR 2 mana · 2 turn cooldown | Hit an adjacent enemy for 225% weapon damage and add half the damage to your Guard ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Necromancer 67 [6] ✕ [7] Slot 3 Warrior 52 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 4 [12] Last run [13] Adventurer 82POINTS always [14] Engine* [15] Damage [16] Resilient [17] Utility [18] Warrior 52POINTS slot 3 [19] Rogue 76 [20] Take Paladin out
Call 17 of 100, run 0 of 160, about 15.7 hours played
..., which takes hits before your Health does. It piles up as far as Overflow goes. | Damage 41–54 (225% of your weapon's 18–24) | Lay on Hands 6 mana · 15 turn cooldown | Heal 72 Health (40% of your max Health), plus your spell power. | Heals 93 (72 base, +9 spell power, +15% healing) | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Damage 18–24 (100% of your weapon's 18–24) | Holy Wrath Spell 6 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. Your spell power counts half as much again. | Damage 21–25 (6–10 base, +14 spell power, +5% spell damage) | STILL TO COME | Divine Shield from a quest
Training hall | Character level 82 | 4 talent points to spend | 121215 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Paladin 70 | ✕ | Slot 2 | Necromancer 67 | ✕ | Slot 3 | Warrior 52 | ✕ | Classes | Ability bar | Talents and builds 4 | Last run | Classes | Adventurer 82POINTS | always | Engine | Damage | Resilient | Utility | Damage kills things | Pyromancer 62 | Mage 44 | Necromancer 67POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Paladin out | Its talent points come back to you to spend again. | Paladin 70 Resilient | 6,543 of 17,949 XP | Stands in the fight and doesn't fall over. Every hit it lands adds to its Guard, and heals that would go to waste turn into Guard too. It works with anything, and best next to a healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +4 Health · next point at level 82 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | +1 weapon damage | +1 spell power | Holy Strike ON YOUR BAR 2 mana · 2 turn cooldown | Hit an adjacent enemy for 225% weapon damage and add half the ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Paladin 70 [4] ✕ [5] Slot 2 Necromancer 67 [6] ✕ [7] Slot 3 Warrior 52 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 4 [12] Last run [13] Adventurer 82POINTS always [14] Engine [15] Damage* [16] Resilient [17] Utility [18] Pyromancer 62 [19] Mage 44 [20] Necromancer 67POINTS slot 2 [21] Take Paladin out
Call 18 of 100, run 0 of 160, about 15.7 hours played
... damage to your Guard, which takes hits before your Health does. It piles up as far as Overflow goes. | Damage 41–54 (225% of your weapon's 18–24) | Lay on Hands 6 mana · 15 turn cooldown | Heal 72 Health (40% of your max Health), plus your spell power. | Heals 93 (72 base, +9 spell power, +15% healing) | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Damage 18–24 (100% of your weapon's 18–24) | Holy Wrath Spell 6 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. Your spell power counts half as much again. | Damage 21–25 (6–10 base, +14 spell power, +5% spell damage) | STILL TO COME | Divine Shield from a quest
That was all of it.
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Utility everything else you'd want along | Fieldhand | Beastmaster | Clockmaker | Goose Herder | Bard | They turn up once you've got far enough to be worth teaching. | Marla Tillwright · Fieldhand | "I've seen your rows. They're straight enough. You'd be amazed what won't cross a field if you put a coat on a stick, and that goes for more than birds. Bring me the wheat, for the stuffing, and I'll show you how to stand one up so it stays up." | First | ✓ Clear Cinderdeep | · Bring in 25 harvests from your farm, by hand or by Thresher (0 so far) | Payment | ✓ 7,000 gold (you have 121,215) | ✓ 50 Cinderstone (you have 750) | · 30 Wheat (you have 0) | Learn the Fieldhand | You don't get the payment back. | Fieldhand 1 Utility | 0 of 25 XP | Puts up scarecrows, and grows brambles where people are trying to walk. It buys you time, and whoever you've brought along does something with it. Marla Tillwright teaches it at the Guild Hall, when the weeding's done. | Passive: When there's a fight on, a scarecrow goes up beside you, and enemies within 4 tiles go for it instead of you. It's got 30% of your max Health. A new one goes up every 12 turns. | Stat growth | Health · first point at level 1 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage [4] Resilient [5] Utility* [6] Fieldhand* [7] Beastmaster [8] Clockmaker [9] Goose Herder [10] Bard (greyed: Learn the Fieldhand)
```

### 18

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Goose Herder; more"; $P "press Clockmaker; more"; $P "press Bard; more"; $P "press Engine; more"
```

```text
Call 19 of 100, run 0 of 160, about 15.7 hours played
...0 | Mana · first point at level 31 | Weapon damage · first point at level 61 | Spell power | Pitchfork 2 mana · 3 turn cooldown | Stab an adjacent enemy, and the one behind it, for 110% of your weapon damage or your spell power, whichever's bigger, and shove them back a tile. | STILL TO COME | Sow at level 10 | Muck at level 25 | Harvest at level 40 | Bumper Crop from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Utility everything else you'd want along | Fieldhand | Beastmaster | Clockmaker | Goose Herder | Bard | They turn up once you've got far enough to be worth teaching. | The goose · Goose Herder | The goose looks at you. It's been in the Guild Hall for a while now and nobody's been able to get it out. The gold's for the damage. The bread's for the goose. The Rime's for the bite. | First | · Clear Frostfang Pass | · Be found by a goose (keep an eye on the notice board) | Payment | ✓ 24,000 gold (you have 121,215) | · 90 Rime (you have 0) | · 40 Bread (you have 0) | Learn the Goose Herder | You don't get the payment back. | Goose Herder 1 Utility | 0 of 25 XP | Keeps enemies busy with a goose. An enemy that's busy isn't paying attention to you, which a Rogue will like. It has one attack and nothing to heal with, so bring it along for the goose. | Passive: You have a goose. Every 2 turns it nips the nearest enemy within 3 tiles for 10% of your weapon damage or your spell power, whichever's bigger, and that enemy loses its next turn to it. Bosses ignore it. Nothing can hurt it, though plenty of things will try. | Stat growth | Health · first point at level 13 | Mana · first point at leve ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage [4] Resilient [5] Utility* [6] Fieldhand [7] Beastmaster [8] Clockmaker [9] Goose Herder* [10] Bard (greyed: Learn the Goose Herder)
Call 20 of 100, run 0 of 160, about 15.7 hours played
...l 37 | Weapon damage · first point at level 73 | Spell power · first point at level 91 | Honk 3 mana · 10 turn cooldown | The goose has a go at everything within 4 tiles of you. They're busy with it for 2 turns. | STILL TO COME | Pinch at level 10 | Bread at level 25 | Throw Goose at level 40 | The Rest of Them from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Utility everything else you'd want along | Fieldhand | Beastmaster | Clockmaker | Goose Herder | Bard | They turn up once you've got far enough to be worth teaching. | Hettie Cogg · Clockmaker | "Tobin showed me your cabinet. All those gadgets, and he's still winding them by hand. Bring me the glass and some decent fittings, and I'll teach you to make one that winds everybody else. You'll have more time after that. I mean that quite literally." | First | ✓ Clear Galecrown Spire | · Own 4 of Tobin's gadgets (0 so far) | Payment | ✓ 18,000 gold (you have 121,215) | ✓ 80 Stormglass (you have 119) | · 15 Fittings (you have 0) | Learn the Clockmaker | You don't get the payment back. | Clockmaker 1 Utility | 0 of 25 XP | Gets more turns than everybody else. You'll know when one's coming, so you can save something up for it. Hettie Cogg teaches it at the Guild Hall, and she'd like to know what you did to that clock. | Passive: Every sixth turn of a fight is yours. You get your go, and nobody else gets theirs. | Stat growth | Health · first point at level 13 | Mana · first point at level 23 | Weapon damage · first point at level 73 | Spell power · first point at level 73 | +0% crit per lev ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage [4] Resilient [5] Utility* [6] Fieldhand [7] Beastmaster [8] Clockmaker* [9] Goose Herder [10] Bard (greyed: Learn the Clockmaker)
Call 21 of 100, run 0 of 160, about 15.7 hours played
...el (+0% for you) | Spring Shot 2 mana · 2 turn cooldown | A spring to the head from up to 5 tiles away, for 120% of your weapon damage or your spell power, whichever's bigger. It's Slowed for 4 turns, and only gets every other go. | STILL TO COME | Stop the Clock at level 10 | Overwind at level 25 | Rewind at level 40 | Midnight from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Utility everything else you'd want along | Fieldhand | Beastmaster | Clockmaker | Goose Herder | Bard | They turn up once you've got far enough to be worth teaching. | Lark Penhallow · Bard | "I play for the show, when they'll have me. I've seen you out there. You went in when the music told you to, and you didn't even know you were doing it. The pies are for the band. There isn't a band yet, so I'll look after them." | First | · Clear The Deepvault | · Win 5 different fights at the Showground (1 so far) | Payment | ✓ 30,000 gold (you have 121,215) | · 60 Relics (you have 0) | · 12 Pies (you have 0) | Learn the Bard | You don't get the payment back. | Bard 1 Utility | 0 of 25 XP | Always has a song going, and knows which one the moment calls for. Everybody you bring along does a bit better for it, and starting a new song never takes a turn. Lark Penhallow teaches it at the Guild Hall, next to somebody who's trying to read. | Passive: There's always a song on. You start out with the Marching Song, so you and anyone fighting for you hit 30% harder. Changing songs doesn't take a turn. | Stat growth | Health · first point at level 10 | Mana · first point at level 31 | Weapon damage · f ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage [4] Resilient [5] Utility* [6] Fieldhand [7] Beastmaster [8] Clockmaker [9] Goose Herder [10] Bard* (greyed: Learn the Bard)
Call 22 of 100, run 0 of 160, about 15.7 hours played
...irst point at level 29 | Spell power · first point at level 36 | Marching Song 2 mana · 6 turn cooldown | Your next hit's a critical one. While it's playing, you and anyone fighting for you hit 30% harder. Doesn't take a turn. | STILL TO COME | Lullaby at level 10 | Drinking Song at level 25 | Work Song at level 40 | Grand Finale from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Engine makes mana | Angler | Cartographer | Gambler | They turn up once you've got far enough to be worth teaching. | Lark Penhallow · Bard | "I play for the show, when they'll have me. I've seen you out there. You went in when the music told you to, and you didn't even know you were doing it. The pies are for the band. There isn't a band yet, so I'll look after them." | First | · Clear The Deepvault | · Win 5 different fights at the Showground (1 so far) | Payment | ✓ 30,000 gold (you have 121,215) | · 60 Relics (you have 0) | · 12 Pies (you have 0) | Learn the Bard | You don't get the payment back. | Bard 1 Utility | 0 of 25 XP | Always has a song going, and knows which one the moment calls for. Everybody you bring along does a bit better for it, and starting a new song never takes a turn. Lark Penhallow teaches it at the Guild Hall, next to somebody who's trying to read. | Passive: There's always a song on. You start out with the Marching Song, so you and anyone fighting for you hit 30% harder. Changing songs doesn't take a turn. | Stat growth | Health · first point at level 10 | Mana · first point at level 31 | Weapon damage · first point at level 29 | Spell power · first point ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine* [3] Damage [4] Resilient [5] Utility [6] Angler [7] Cartographer [8] Gambler (greyed: Learn the Bard)
```

### 19

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Angler; more"; $P "press Cartographer; more"; $P "press Damage; more"; $P "press Resilient; more"
```

```text
Call 23 of 100, run 0 of 160, about 15.7 hours played
... at level 36 | Marching Song 2 mana · 6 turn cooldown | Your next hit's a critical one. While it's playing, you and anyone fighting for you hit 30% harder. Doesn't take a turn. | STILL TO COME | Lullaby at level 10 | Drinking Song at level 25 | Work Song at level 40 | Grand Finale from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Engine makes mana | Angler | Cartographer | Gambler | They turn up once you've got far enough to be worth teaching. | The Fisher · Angler | "It's all the same, really. Fish, bandits. You put something out there that they want, and you wait, and then you don't wait. I'll teach you the not waiting part. The waiting you'll have to pick up on your own." | First | ✓ Clear The Ashen Bastion | · Catch 30 fish (0 so far) | Payment | ✓ 10,000 gold (you have 121,215) | · 70 Steel (you have 7) | · 40 Fish (you have 0) | Learn the Angler | You don't get the payment back. | Angler 1 Engine | 0 of 25 XP | Makes mana out of company. It's got a hook for anyone who'd rather stand at the back and shoot, so fights come to you, all of them, at once. Bring something that hits a crowd, and something to live through it. The Fisher teaches it at the Guild Hall. | Passive: On the Hook gives you 6 mana the first time an enemy gets next to you, and every time you drag one there. A boss gives you 2 a turn for as long as it's beside you. | Stat growth | Health · first point at level 10 | Mana · first point at level 37 | Weapon damage · first point at level 29 | Spell power · first point at level 49 | Cast 2 ma ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine* [3] Damage [4] Resilient [5] Utility [6] Angler* [7] Cartographer [8] Gambler (greyed: Learn the Angler)
Call 24 of 100, run 0 of 160, about 15.7 hours played
...na · 2 turn cooldown | Hook an enemy up to 6 tiles away for 120% of your weapon damage or your spell power, whichever's bigger, and drag it over to you. Bosses don't budge, so you go to them. | STILL TO COME | Net at level 10 | Chum at level 25 | Gaff at level 40 | The Big One from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Engine makes mana | Angler | Cartographer | Gambler | They turn up once you've got far enough to be worth teaching. | Edda Quill · Cartographer | "I make maps, and I've never set foot in one of those places. People come back from them and tell me there was a door. That's no use to me. You actually look in the corners, so I'll teach you what I know, and you can tell me what's down there." | First | · Clear Frostfang Pass | ✓ See at least nine tenths of a floor before you leave it, 100 times (100 so far) | Payment | ✓ 22,000 gold (you have 121,215) | · 80 Rime (you have 0) | · 12 Lenses (you have 0) | Learn the Cartographer | You don't get the payment back. | Cartographer 1 Engine | 0 of 25 XP | Makes mana out of places you haven't been, so it's never short on the way somewhere. It gets nothing for standing still, and a long fight with a boss will dry it up. You learn it at the Guild Hall, not in a dungeon. | Passive: Uncharted gives you 3 mana for every 30 tiles you see for the first time. | Stat growth | Health · first point at level 13 | Mana · first point at level 37 | Weapon damage · first point at level 29 | Spell power · first point at level 49 | Here Be Monsters 3 mana · 4 tu ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine* [3] Damage [4] Resilient [5] Utility [6] Angler [7] Cartographer* [8] Gambler (greyed: Learn the Cartographer)
Call 25 of 100, run 0 of 160, about 15.7 hours played
...rn cooldown | Hit an enemy up to 6 tiles away for 170% of your weapon damage or your spell power, whichever's bigger. Then it takes 15% more damage from you for 4 turns. | STILL TO COME | Survey at level 10 | Shortcut at level 25 | Know the Ground at level 40 | X Marks the Spot from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Damage kills things | Hexbow | Paymaster | They turn up once you've got far enough to be worth teaching. | Edda Quill · Cartographer | "I make maps, and I've never set foot in one of those places. People come back from them and tell me there was a door. That's no use to me. You actually look in the corners, so I'll teach you what I know, and you can tell me what's down there." | First | · Clear Frostfang Pass | ✓ See at least nine tenths of a floor before you leave it, 100 times (100 so far) | Payment | ✓ 22,000 gold (you have 121,215) | · 80 Rime (you have 0) | · 12 Lenses (you have 0) | Learn the Cartographer | You don't get the payment back. | Cartographer 1 Engine | 0 of 25 XP | Makes mana out of places you haven't been, so it's never short on the way somewhere. It gets nothing for standing still, and a long fight with a boss will dry it up. You learn it at the Guild Hall, not in a dungeon. | Passive: Uncharted gives you 3 mana for every 30 tiles you see for the first time. | Stat growth | Health · first point at level 13 | Mana · first point at level 37 | Weapon damage · first point at level 29 | Spell power · first point at level 49 | Here Be Monsters 3 mana · 4 turn cooldown ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage* [4] Resilient [5] Utility [6] Hexbow [7] Paymaster (greyed: Learn the Cartographer)
Call 26 of 100, run 0 of 160, about 15.7 hours played
... | Hit an enemy up to 6 tiles away for 170% of your weapon damage or your spell power, whichever's bigger. Then it takes 15% more damage from you for 4 turns. | STILL TO COME | Survey at level 10 | Shortcut at level 25 | Know the Ground at level 40 | X Marks the Spot from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Resilient heals you, or keeps you behind Guard | Apothecary | learned | Mason | Publican | Beekeeper | They turn up once you've got far enough to be worth teaching. | Edda Quill · Cartographer | "I make maps, and I've never set foot in one of those places. People come back from them and tell me there was a door. That's no use to me. You actually look in the corners, so I'll teach you what I know, and you can tell me what's down there." | First | · Clear Frostfang Pass | ✓ See at least nine tenths of a floor before you leave it, 100 times (100 so far) | Payment | ✓ 22,000 gold (you have 121,215) | · 80 Rime (you have 0) | · 12 Lenses (you have 0) | Learn the Cartographer | You don't get the payment back. | Cartographer 1 Engine | 0 of 25 XP | Makes mana out of places you haven't been, so it's never short on the way somewhere. It gets nothing for standing still, and a long fight with a boss will dry it up. You learn it at the Guild Hall, not in a dungeon. | Passive: Uncharted gives you 3 mana for every 30 tiles you see for the first time. | Stat growth | Health · first point at level 13 | Mana · first point at level 37 | Weapon damage · first point at level 29 | Spell power · first p ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage [4] Resilient* [5] Utility [6] Apothecary learned [7] Mason [8] Publican [9] Beekeeper (greyed: Learn the Cartographer)
```

### 20

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Mason; more"; $P "press Publican; more"; $P "press Beekeeper; more"; $P "press Damage; press Hexbow; more"
```

```text
Call 27 of 100, run 0 of 160, about 15.7 hours played
...oint at level 49 | Here Be Monsters 3 mana · 4 turn cooldown | Hit an enemy up to 6 tiles away for 170% of your weapon damage or your spell power, whichever's bigger. Then it takes 15% more damage from you for 4 turns. | STILL TO COME | Survey at level 10 | Shortcut at level 25 | Know the Ground at level 40 | X Marks the Spot from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Resilient heals you, or keeps you behind Guard | Apothecary | learned | Mason | Publican | Beekeeper | They turn up once you've got far enough to be worth teaching. | Hob · Mason | "Tobin's my cousin. Lovely with a plank. He thinks wood's the answer to everything, and I've told him, wood's a phase. You've got a kiln, so you're halfway to being sensible. Bring the bricks and I'll show you what they're for." | First | ✓ Clear Sallow Fen | ✓ A Kiln standing in town | Payment | ✓ 14,000 gold (you have 121,215) | · 90 Peat (you have 0) | · 30 Bricks (you have 14) | Learn the Mason | You don't get the payment back. | Mason 1 Resilient | 0 of 25 XP | Builds a wall round you, a bit at a time, and then drops it on somebody. It doesn't heal you a drop. What it does is make sure there's less to heal. Tobin's cousin Hob teaches it at the Guild Hall. | Passive: Any turn you stand still with an enemy in sight, you put up Guard worth 3% of your max Health. It piles up, to 40% of it. | Stat growth | Health · first point at level 10 | Armor · first point at level 37 | Mana · first point at level 37 | Spell power | Brick 2 mana · 2 turn cooldown | Throw a brick at an enemy up to 4 tiles away for 100 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage [4] Resilient* [5] Utility [6] Apothecary learned [7] Mason* [8] Publican [9] Beekeeper (greyed: Learn the Mason)
Call 28 of 100, run 0 of 160, about 15.7 hours played
...% of your weapon damage or your spell power, whichever's bigger, plus 20% of your Guard. You keep the Guard. | STILL TO COME | Mortar at level 10 | Buttress at level 25 | Bring the House Down at level 40 | Keystone from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Resilient heals you, or keeps you behind Guard | Apothecary | learned | Mason | Publican | Beekeeper | They turn up once you've got far enough to be worth teaching. | Hilde · Publican | "Anybody can take a punch. The trick's not paying for it all at once. I've run a tab for this whole town for thirty years and I've never lost a customer, so sit down and I'll show you how it's done." | First | ✓ Clear Galecrown Spire | · Eat 12 meals at the tavern (0 so far) | Payment | ✓ 16,000 gold (you have 121,215) | ✓ 70 Stormglass (you have 119) | · 30 Honey (you have 0) | Learn the Publican | You don't get the payment back. | Publican 1 Resilient | 0 of 25 XP | Turns big hits into small ones you've got time to heal. It looks after your summons too, and it can clear the tab by making somebody else pay it. Hilde teaches it at the Guild Hall. | Passive: Half of every hit that gets past your Guard goes on the tab, and comes out of your Health over the next 5 turns instead. The tab can't kill you, but it'll leave you on 1. | Stat growth | Health · first point at level 10 | Mana · first point at level 31 | Spell power · first point at level 91 | A Round 4 mana · 4 turn cooldown | Heal 10% of your m ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage [4] Resilient* [5] Utility [6] Apothecary learned [7] Mason [8] Publican* [9] Beekeeper (greyed: Learn the Publican)
Call 29 of 100, run 0 of 160, about 15.7 hours played
...ax Health, plus your spell power, and knock 25% off the tab. Every summon you've got is healed for the same. | STILL TO COME | Stew Pot at level 10 | Settle Up at level 25 | Last Orders at level 40 | Lock-in from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Resilient heals you, or keeps you behind Guard | Apothecary | learned | Mason | Publican | Beekeeper | They turn up once you've got far enough to be worth teaching. | Tansy Combe · Beekeeper | "You've got a hive already, so they know you. That's most of it. The relics are for the smoker, it's got to be old brass, and the honey's for the ones who come along, and you'll want to keep your sleeves tucked in. They don't mean anything by it. Well, they do, but not to you." | First | · Clear The Deepvault | · A Beehive standing in town | Payment | ✓ 28,000 gold (you have 121,215) | · 50 Relics (you have 0) | · 50 Honey (you have 0) | Learn the Beekeeper | You don't get the payment back. | Beekeeper 1 Resilient | 0 of 25 XP | A bit of healing every turn, for as long as there's somebody to sting, and more of it the more Health you've got. It won't save you from one enormous hit. Tansy Combe teaches it at the Guild Hall, and yes, you'll be stung. | Passive: Your bees come with you. Every turn they sting the nearest enemy within 3 tiles for 2.5% of your max Health, and you get the same back. | Stat growth | Health · first point at level 10 | Mana · first point at level 23 | Spell power · firs ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage [4] Resilient* [5] Utility [6] Apothecary learned [7] Mason [8] Publican [9] Beekeeper* (greyed: Learn the Beekeeper)
Call 30 of 100, run 0 of 160, about 15.7 hours played
...t point at level 61 | Armor · first point at level 73 | Smoker 3 mana · 9 turn cooldown | Smoke fills the 5 by 5 around you for 5 turns. Anything in it hits 30% softer, and nobody outside it can shoot you while you're in it. | STILL TO COME | Honey at level 10 | Swarm at level 25 | Royal Jelly at level 40 | Kick the Hive from a quest
Guild Hall | 121215 gold | Leave Esc | Teachers who don't go down dungeons work here. Walk in to see who'll take you on, and what they want first. | Teachers | Engine | Damage | Resilient | Utility | Damage kills things | Hexbow | Paymaster | They turn up once you've got far enough to be worth teaching. | Ilse and Brenna · Hexbow | "It was her idea," says Ilse. "It was not," says Brenna. "It works, though." They've got a bow on the table between them, and it's humming. "You've had lessons off both of us," says Ilse, "so you're the only one who'll be able to string it." | First | · Clear The Deepvault | · Know the Esotericist and the Ranger | Payment | ✓ 36,000 gold (you have 121,215) | · 70 Relics (you have 0) | · 15 Lenses (you have 0) | Learn the Hexbow | You don't get the payment back. | Hexbow 1 Damage | 0 of 25 XP | A bow with something wrong with it. Swords do what your spells would, and spells do what your sword would, so nothing you've got is ever the wrong thing to be holding. Its shots jump from one enemy to the next. Ilse and Brenna teach it together, at the Guild Hall. | Passive: Everything you do works off your weapon damage or your spell power, whichever's bigger, plus 30% of the other one. That goes for every class's attacks, and if it's your spell power, it counts as a spell. | Stat growth | Weapon damage · first point at level 29 | Spell power · first point at  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Engine [3] Damage* [4] Resilient [5] Utility [6] Hexbow* [7] Paymaster (greyed: Learn the Hexbow)
```

### 21

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "say Spending: built the Glassblower, tavern, pet house, Enchanter bench and ledger (about 4,500g of my 126k). Everything else I looked at is gated on supplies, not gold: Bard wants 30k gold AND Relics, Pies and a Vault clear, so gold is just the easy tick.; key Escape; enter Sallow Fen; look"
```

```text
Call 31 of 100, run 1 of 160, about 15.7 hours played
Noted.
(The dungeon list says: When a monster here gets through to your Health, you're Cursed, and healing does 70% less. Guard keeps the curse off, and a Health Potion lifts it.)
Guard 18 | Health 180 / 180 | Mana 29 / 29 | Sallow Fen · floor 1 / 28 | Menu O
Enemies in sight: crow
Log: You enter Sallow Fen.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Auto [3] On* [4] Careful [5] Idle [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 2 mp [12] 2 Payback 3 mp [13] 3 Raise Dead 3 mp [14] 4 Bone Spear 3 mp [15] 5 Catch Breath 0 mp [16] H 3 [17] M 2 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 22

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Idle; look"
```

```text
Call 32 of 100, run 1 of 160, about 15.7 hours played
Guard 18 | Health 180 / 180 | Mana 29 / 29 | Sallow Fen · floor 1 / 28 | Menu O
Enemies in sight: crow
Log: You enter Sallow Fen.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Idle [3] On [4] Careful [5] Idle* [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Holy Strike 2 mp [12] 2 Payback 3 mp [13] 3 Raise Dead 3 mp [14] 4 Bone Spear 3 mp [15] 5 Catch Breath 0 mp [16] H 3 [17] M 2 [18] T 1 (dimmed: you can't use it right now) [19] B Bag 0 [20] Spc Wait (greyed: Enter Use)
```

### 23

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "idle; look"
```

```text
Call 33 of 100, run 10 of 160, about 16.5 hours played
Dungeon cleared! The run is over: 382 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 391 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 346 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 419 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 369 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 379 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 387 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 381 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 388 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 379 kills in all.
THE WHOLE STRETCH: 10 runs of Sallow Fen. 10 cleared. 11,082 gold, 34,958 XP and 223 items. Gained 225 Peat, 24 Bricks. Used 10 Timber. Workshops that ran dry or filled up: Sawmill (out of Timber), Smelter (out of Timber), Toolworks (out of Ingots), Fitter (leaving you your Steel), Kiln (out of Timber), Glassblower (out of Stormglass and Herbs).
Dungeon cleared | Back to town | Reached floor 28 · 379 kills · 3388 XP earned (kept) | Banked 268 gold, 30 Peat and brought home 25 items (see your cottage). | Never got hit | 4 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house needs mucking out: the pets are getting glum twice as fast. | There's room for 500 pieces in your stash, so Peg bought the 25 worth least for 762 gold. | Brought home the Drowned Bell done. Hand it in at the job board. | Mire Mother's Locket | Iron Hand Axe | Hunter's Gloves | Buckler of Embers | Jerkin of Embers | Sharp Short Sword | Sharp Short Sword | Jerkin of the Fox | Gloves of Precision | Buckler of the Fox | Hand Axe of the Mind | and 14 more | What did the work | Damage Skeleton 59%, Payback 13%, Your weapon 11%, Retribution 6%, Crown of Thistles 4% | Healing Shepherd's Bell 78%, Stairs 22% | Mana Catch Breath 62%, Getting hit 20%, Stairs 19% | Hits taken by Guard 86%, Skeleton 14% | Also used Raise Dead 124 times
BUTTONS: [1] Back to town
```

### 24

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Back to town; go Guild Hall; press Resilient; press Mason; press Learn the Mason; key Escape; go Training hall; press ✕; look"
```

```text
Call 34 of 100, run 10 of 160, about 16.5 hours played
BANNER: New class: Mason - Set it up at the training hall.
Training hall | Character level 82 | 16 talent points to spend | 118297 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Necromancer 68 | ✕ | Slot 2 | Warrior 55 | ✕ | Slot 3 | Empty. Pick a class from the list to fill it. | Classes | Ability bar 1 | Talents and builds 16 | Last run | Classes | Adventurer 82POINTS3 FOR YOUR BAR | always | Engine | Damage | Resilient | Utility | Resilient heals you, or keeps you behind Guard | Priest 51 | Paladin 71 | Apothecary 60 | Mason 1 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Put Paladin in slot 3 | Paladin 71 Resilient | 1,964 of 19,744 XP | Stands in the fight and doesn't fall over. Every hit it lands adds to its Guard, and heals that would go to waste turn into Guard too. It works with anything, and best next to a healer. | Passive: Healing past your full Health becomes Guard, up to a quarter of your max Health. | Stat growth | +4 Health · next point at level 82 | +1 armor · next point at level 91 | +1 mana · next point at level 91 | +1 weapon damage | +1 spell power | Holy Strike 2 mana · 2 turn cooldown | Hit an adjacent enemy for 180% weapon damage and add ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Necromancer 68 [4] ✕ [5] Slot 2 Warrior 55 [6] ✕ [7] Classes* [8] Ability bar 1 [9] Talents and builds 16 [10] Last run [11] Adventurer 82POINTS3 FOR YOUR BAR always [12] Engine [13] Damage [14] Resilient* [15] Utility [16] Priest 51 [17] Paladin 71* [18] Apothecary 60 [19] Mason 1 [20] Put Paladin in slot 3
```

### 25

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press 6; press Mason 1; press Put Mason in slot 2; press Apothecary 60; press Put Apothecary in slot 3; press Ability bar; more"
```

```text
Call 35 of 100, run 10 of 160, about 16.5 hours played
... half the damage to your Guard, which takes hits before your Health does. It piles up as far as Overflow goes. | Lay on Hands 6 mana · 15 turn cooldown | Heal 40% of your max Health, plus your spell power. | Shield Slam 4 mana · 6 turn cooldown | Spend 50% of your Guard to hit an adjacent enemy for 100% weapon damage plus the Guard you spent. It's stunned for 1 turn. | Holy Wrath Spell 6 mana · 10 turn cooldown | Holy light hits every enemy you can see within 2 tiles, and heals you 2 for each one. Your spell power counts half as much again. | Damage 6–10, plus your spell power | STILL TO COME | Divine Shield from a quest
Training hall | Character level 82 | 16 talent points to spend | 118297 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Necromancer 68 | ✕ | Slot 2 | Mason 1 | ✕ | Slot 3 | Apothecary 60 | ✕ | Classes | Ability bar | Talents and builds 16 | Last run | Ability bar · 5 / 5 | 1 | Brick | 2 mp | ✕ | 2 | Salve | 4 mp | ✕ | 3 | Raise Dead | 3 mp | ✕ | 4 | Bone Spear | 3 mp | ✕ | 5 | Catch Breath | 0 mp | ✕ | Adventurer | + Throw Rock 2 mp | + Bandage 3 mp | 5 Catch Breath 0 mp | + Power Strike 3 mp | Necromancer | 3 Raise Dead 3 mp | 4 Bone Spear 3 mp | + Corpse Explosion 4 mp | + Army of the Dead 10 mp | Mason | 1 Brick 2 mp | Apothecary | 2 Salve 4 mp | + Field Brew 6 mp | + Acid Flask 5 mp | + Panacea 8 mp | Drag an ability onto a slot to put it there, or off the bar to take it off. Click one in the rows to add it to the bar, or to take it off if it's already there. | Auto's order Sort it for me | Auto and Idle use the first one that's ready, so anything under an attack that's always ready won't get a turn. | Salve Apothecary | When: Always | ↑ | ↓ | On | Raise Dead Necromancer | When: Always | ↑ | ↓ | On | Catch Breath Adventurer | When: Once you need the mana | ↑ | ↓ | On | Brick Mason | When: Always | ↑ | ↓ | On | Bone Spear Necromancer | When: Would hit 2+, or a boss ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Necromancer 68 [4] ✕ [5] Slot 2 Mason 1 [6] ✕ [7] Slot 3 Apothecary 60 [8] ✕ [9] Classes [10] Ability bar* [11] Talents and builds 16 [12] Last run [13] ✕ [14] ✕ [15] ✕ [16] ✕ [17] ✕ [18] + Throw Rock 2 mp [19] + Bandage 3 mp [20] 5 Catch Breath 0 mp [21] + Power Strike 3 mp [22] 3 Raise Dead 3 mp [23] 4 Bone Spear 3 mp [24] + Corpse Explosion 4 mp [25] + Army of the Dead 10 mp [26] 1 Brick 2 mp [27] 2 Salve 4 mp [28] + Field Brew 6 mp [29] + Acid Flask 5 mp [30] + Panacea 8 mp [31] Sort it for me [32] When: Always (Salve) [33] ↓ (Salve) [34] On (Salve)* [35] When: Always (Raise Dead) [36] ↑ (Raise Dead) [37] ↓ (Raise Dead) [38] On (Raise Dead)* [39] When: Once you need the mana (Catch Breath) [40] ↑ (Catch Breath) [41] ↓ (Catch Breath) [42] On (Catch Breath)* [43] When: Always (Brick) [44] ↑ (Brick) [45] ↓ (Brick) [46] On (Brick)* [47] When: Would hit 2+, or a boss (Bone Spear) [48] ↑ (Bone Spear) [49] On (Bone Spear)*
```

### 26

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Talents and builds; more"
```

```text
Call 36 of 100, run 10 of 160, about 16.5 hours played
... | ↑ | ↓ | On
Training hall | Character level 82 | 16 talent points to spend | 118297 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Necromancer 68 | ✕ | Slot 2 | Mason 1 | ✕ | Slot 3 | Apothecary 60 | ✕ | Classes | Ability bar | Talents and builds 16 | Last run | Talents · 16 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Mason POINTS | Apothecary POINTS | Apothecary tree · 0 points | Tier 1 | Herbalism | 0 / 3 | Salve heals 1 more a turn per rank. | + | − | Hardy | 0 / 3 | +5 max Health per rank. | + | − | Tier 2 | Spend 3 more points above | Potent | 0 / 3 | Your potions do 10% more per rank. | + | − | Slow Release | 0 / 3 | Salve lasts 2 turns longer per rank. | + | − | Double Batch | Milestone | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 0 / 3 | +1 spell power per rank. | + | − | Caustic | Milestone | Acid Flask leaves what it hits Burning. | Free once tier 3 opens. | Tier 4 | Spen ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Necromancer 68 [4] ✕ [5] Slot 2 Mason 1 [6] ✕ [7] Slot 3 Apothecary 60 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 16* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS [16] Mason POINTS [17] Apothecary POINTS* [18] + (Herbalism) [19] + (Hardy) [20] Build name [21] Save
```

### 27

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Mason POINTS; more"; $P "press Necromancer POINTS; more"
```

```text
Call 37 of 100, run 10 of 160, about 16.5 hours played
...d 9 more points above | Measured Dose | 0 / 3 | Panacea comes back 3 turns sooner per rank. | + | − | Iron Stomach | 0 / 3 | +1 armor per rank. | + | − | Bottled Mana | Milestone | Field Brew also makes a Mana Potion. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above | Cure-all | 0 / 3 | Panacea heals 5% more of your max Health per rank. | + | − | Wide Splash | 0 / 3 | Acid Flask comes back a turn sooner per rank. | + | − | Field Medic | Milestone | Salve costs no mana. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Apothecary level 75 | Vitality | 0 / 3 | +5 max Health per rank. | + | − | Distillation | 0 / 3 | Your potions do 10% more per rank. | + | − | Steady Pour | Milestone | Field Brew works on every floor. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Apothecary level 100, and the Apothecary's capstone trial | Philosopher's Draught | Milestone | Capstone. Every potion you drink fills the other bar by the same share: Health Potions give mana, Mana Potions give Health. | Free once tier 7 opens. | Builds | No builds yet. Save one and your classes, talents and ability bar are kept under a name, so you can switch back in one click. | Save
Training hall | Character level 82 | 16 talent points to spend | 118297 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Necromancer 68 | ✕ | Slot 2 | Mason 1 | ✕ | Slot 3 | Apothecary 60 | ✕ | Classes | Ability bar | Talents and builds 16 | Last run | Talents · 16 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Mason POINTS | Apothecary POINTS | Mason tree · 0 points | Tier 1 | Heavier Bricks | 0 / 3 | Brick hits 10% harder per rank. | + | − | Hard Hat | 0 / 3 | +1 armor per rank. | + | − | Tier 2 | Spend 3 more points above, and Mason level 10 | Thick Mortar | 0 / 3 | Mortar puts up another 1% of your max Health per rank. | + | − | Stout Boots | 0 / 3 | +4 max Health per rank. | + | − | Foundations | Milestone | You start every floor with Guard worth 15% of your max Health. | Free once tier 2 opens. | Tier 3 | Spend 6 more points above, and Mason level 20 | Quick-setting | 0 / 2 | Mortar recharges 1 turn faster per rank. | + | − | Tea Break | 0 / 4 | +2 max mana per rank. | + | − | Good Stone | Milestone  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Necromancer 68 [4] ✕ [5] Slot 2 Mason 1 [6] ✕ [7] Slot 3 Apothecary 60 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 16* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS [16] Mason POINTS* [17] Apothecary POINTS [18] + (Heavier Bricks) [19] + (Hard Hat) [20] Build name [21] Save
Call 38 of 100, run 10 of 160, about 16.5 hours played
...| All the Guard you get is worth 25% more. | Free once tier 3 opens. | Tier 4 | Spend 9 more points above, and Mason level 35 | Scaffolding | 0 / 2 | Buttress puts up 1 more block per rank. | + | − | Trowel Arm | 0 / 4 | +1 weapon damage and +1 spell power per rank. | + | − | Falling Masonry | Milestone | When your Guard's knocked down, everything next to you is dazed for 2 turns. Once every 8 turns. | Free once tier 4 opens. | Tier 5 | Spend 12 more points above, and Mason level 50 | Demolition | 0 / 3 | Bring the House Down does 15% more of your Guard per rank. | + | − | Bedrock | 0 / 3 | +4 max Health per rank. | + | − | Snug | Milestone | While you've got any Guard, you heal 1% of your max Health a turn. | Free once tier 5 opens. | Tier 6 | Spend 15 more points above, and Mason level 75 | Taller Walls | 0 / 3 | Your Guard piles up another 2% of your max Health per rank. | + | − | Stonework | 0 / 3 | +1 armor per rank. | + | − | Rough Edges | Milestone | Half of what your Guard soaks up goes back to whoever hit you, if they're next to you. | Free once tier 6 opens. | Tier 7 | Spend 18 more points above, and Mason level 100, and the Mason's capstone trial | Load-bearing | Milestone | Capstone. Once a floor, a hit that should have finished you leaves you on 1 Health, behind a full wall of Guard. | Free once tier 7 opens. | Builds | No builds yet. Save one and your classes, talents and ability bar are kept under a name, so you can switch back in one click. | Save
Training hall | Character level 82 | 16 talent points to spend | 118297 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Necromancer 68 | ✕ | Slot 2 | Mason 1 | ✕ | Slot 3 | Apothecary 60 | ✕ | Classes | Ability bar | Talents and builds 16 | Last run | Talents · 16 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Mason POINTS | Apothecary POINTS | Necromancer tree · 11 points Reset | Tier 1 | Dark Pact | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Grave Dust | 0 / 3 | +3 max mana per rank. | + | − | Tier 2 | Sturdy Bones | 3 / 3 | Your Skeletons have 30% more Health per rank. (90% more total) | + | − | Soul Harvest | 0 / 3 | Heal 1 Health per kill, per rank. | + | − | Grave Robber | Yours | You can have one more Skeleton from Raise Dead. | Free once tier 2 opens. | Tier 3 | Sharp Bones | 3 / 3 | Your Skeletons hit 20% harder per rank. (60% harder total) | + | − | Splinter | 2 / 3 | Bone Spear does 1 more damage per rank. (+2 damage total) | + | − | Final Gift | Yours | When one of your  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Necromancer 68 [4] ✕ [5] Slot 2 Mason 1 [6] ✕ [7] Slot 3 Apothecary 60 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 16* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS* [16] Mason POINTS [17] Apothecary POINTS [18] Reset [19] + (Grave Dust) [20] + (Soul Harvest) [21] − (Sharp Bones) [22] + (Splinter) [23] − (Splinter) [24] + (Volatile) [25] + (Shallow Graves) [26] Build name [27] Save
```

### 28

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; A="press Apothecary POINTS"; for t in Herbalism Hardy "Slow Release" Potent Reagents; do A="$A; press + ($t); press + ($t); press + ($t)"; done; $P "$A; press + (Volatile); look"
```

```text
Call 39 of 100, run 10 of 160, about 16.5 hours played
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Training hall | Character level 82 | 1 talent point to spend | 118297 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 82 | Slot 1 | Necromancer 68 | ✕ | Slot 2 | Mason 1 | ✕ | Slot 3 | Apothecary 60 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Talents · 1 of 27 points left Reset all | Points come steadily from character level 9, up to 33 at level 100. Every tree shares them. Each 3 points you spend in a tree open its next tier, and a tier's Milestone is free once it opens. You can change your mind any time you're in town. | Adventurer POINTS | Necromancer POINTS | Mason POINTS | Apothecary POINTS | Apothecary tree · 15 points Reset | Tier 1 | Herbalism | 3 / 3 | Salve heals 1 more a turn per rank. (+3 a turn total) | + | − | Hardy | 3 / 3 | +5 max Health per rank. (+15 max Health total) | + | − | Tier 2 | Potent | 3 / 3 | Your potions do 10% more per rank. (30% more total) | + | − | Slow Release | 3 / 3 | Salve lasts 2 turns longer per rank. (6 turns longer total) | + | − | Double Batch | Yours | Field Brew makes 2 Health Potions. | Free once tier 2 opens. | Tier 3 | Volatile | 0 / 3 | Acid Flask hits 15% harder per rank. | + | − | Reagents | 3 / 3 | +1 spell power per rank. (+3 spell power total) | + | − | Caustic | Yours | Acid Flask leaves what it hits Burning ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 82 [3] Slot 1 Necromancer 68 [4] ✕ [5] Slot 2 Mason 1 [6] ✕ [7] Slot 3 Apothecary 60 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 1* [12] Last run [13] Reset all [14] Adventurer POINTS [15] Necromancer POINTS [16] Mason POINTS [17] Apothecary POINTS* [18] Reset [19] − (Herbalism) [20] − (Hardy) [21] − (Potent) [22] − (Slow Release) [23] + (Volatile) [24] − (Reagents) [25] + (Measured Dose) [26] + (Iron Stomach) [27] + (Cure-all) [28] + (Wide Splash) [29] Build name [30] Save
```

### 29

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "say Taking the Mason out by hand, with a Necromancer and an Apothecary. No Warrior, Priest or Mage.; key Escape; enter cinderdeep; walk on; map"
```

```text
Call 40 of 100, run 11 of 160, about 16.5 hours played
Noted.
Somebody comes into view.
Cinderdeep, floor 1
        5    10   15   20
 4
 5
 6
 7
 8           ######
 9         ###....###
10       ###........#
11     ###.....@....##
12    ##.......#*....###
13    #.....######.#...A
14   ##....##    # .A
15   #....##         A.
16   #....#
17   #...##
18   #####
@ you at 12,11. a Fire Beetle. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Fire Beetle at 17,14 (100%), Fire Beetle at 18,15 (100%), Fire Beetle at 20,13 (100%)
You: 175/175 Health, 29/29 mana. Your bar: Brick (ready, 2 mana), Salve (ready, 0 mana), Raise Dead (ready, 3 mana), Bone Spear (ready, 3 mana), Catch Breath (ready, 0 mana).
Log: You enter Cinderdeep.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 30

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "use Brick; use Brick; rest; use Brick; use Bone Spear; use Brick; use Raise Dead; use Brick; use Salve; rest; use Brick; map"
```

```text
Call 41 of 100, run 11 of 160, about 16.5 hours played
You can't reach anything with Brick from here.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Cinderdeep, floor 1
        5    10   15   20
 4
 5
 6
 7
 8           ######
 9         ###....###
10       ###........#
11     ###.....@....##
12    ##.......#*....###
13    #.....######.#...A
14   ##....##    # .A
15   #....##         A.
16   #....#
17   #...##
18   #####
@ you at 12,11. a Fire Beetle. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Fire Beetle at 17,14 (100%), Fire Beetle at 18,15 (100%), Fire Beetle at 20,13 (100%)
You: 175/175 Health, 29/29 mana. Your bar: Brick (ready, 2 mana), Salve (ready, 0 mana), Raise Dead (ready, 3 mana), Bone Spear (ready, 3 mana), Catch Breath (ready, 0 mana).
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 31

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "walk 15,12; use Brick; use Brick; rest; use Brick; use Bone Spear; use Brick; use Salve; use Brick; use Raise Dead; use Brick; map"
```

```text
Call 42 of 100, run 11 of 160, about 16.5 hours played
They've noticed you.
Cinderdeep, floor 1
      5    10   15   20   25
 5
 6
 7
 8         ######
 9       ###....###
10     ###........#
11   ###..........##
12  ##.......#.@...###
13  #.....######A#.AA...
14  #....##    #...
15  ....##       .A..
16  ....#        ....
17  ...##         #...
18  ####          ##..
19                 ###
@ you at 14,12. a Fire Beetle. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Fire Beetle at 15,13 (100%), Fire Beetle at 17,15 (100%), Fire Beetle at 18,13 (100%), Fire Beetle at 19,13 (100%)
You: 175/175 Health, 29/29 mana. Your bar: Brick (ready, 2 mana), Salve (ready, 0 mana), Raise Dead (ready, 3 mana), Bone Spear (ready, 3 mana), Catch Breath (ready, 0 mana).
Log: You pick up 2 gold.
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 32

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "use Brick; use Brick; use Bone Spear; use Brick; use Salve; use Brick; use Raise Dead; use Brick; rest; use Brick; map"
```

```text
Call 43 of 100, run 11 of 160, about 16.5 hours played
3 more after you.
Cinderdeep, floor 1
      5    10   15   20   25
 5
 6
 7
 8         ######
 9       ###....###
10     ###........#
11   ###..........##
12  ##.......#.@..A###
13  #.....######.#.A....
14  #....##    #.A.
15  ....##       ....
16  ....#        ....
17  ...##         #...
18  ####          ##..
19                 ###
@ you at 14,12. a Fire Beetle. Small letters haven't noticed you, capitals are after you. * something to pick up, > the stairs, blank is somewhere you haven't been.
In sight: Fire Beetle at 16,14 (100%), Fire Beetle at 17,12 (100%), Fire Beetle at 18,13 (100%)
You: 175/175 Health, 27/29 mana, 5 Guard. Your bar: Brick (ready in 2, 2 mana), Salve (ready, 0 mana), Raise Dead (ready, 3 mana), Bone Spear (ready, 3 mana), Catch Breath (ready, 0 mana).
Log: You hit the Fire Beetle for 19. / The Fire Beetle dies. (+1 XP)
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
```

### 33

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "use Raise Dead; rest; rest; rest; use Brick; rest; use Brick; use Bone Spear; rest; map"; $P "fight; look"
```

```text
Call 44 of 100, run 11 of 160, about 16.5 hours played
You can't reach anything with Brick from here.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Cinderdeep, floor 1
      5    10   15   20   25
 5
 6
 7
 8         ######
 9       ###....###
10     ###........#
11   ###..........##
12  ##.......#.@...###
13  #.....######+#......
14  #....##    #...
15  ....##       ....
16  ....#        ....
17  ...##         #...
18  ####          ##..
19                 ###
@ you at 14,12. * something to pick up, > the stairs, blank is somewhere you haven't been.
With you: Skeleton (+ on a map), 185/185 Health, 26 turns left, beside you.
You: 175/175 Health, 24/29 mana, 15 Guard. Your bar: Brick (ready, 2 mana), Salve (ready, 0 mana), Raise Dead (ready, 3 mana), Bone Spear (ready, 3 mana), Catch Breath (ready, 0 mana).
Log: The corpse gets up as a Skeleton. / The Fire Beetle dies. (+1 XP) / The Fire Beetle dies. (+1 XP) / The Fire Beetle dies. (+1 XP)
Actions: walk <x,y> (stops when something comes into view) ; walk on (heads for somewhere new) ; step <direction> ; use <ability> [at x,y] ; shoot [at x,y] ; rest ; fight (plays out the rest of the floor)
Call 45 of 100, run 11 of 160, about 16.5 hours played
Floor explored, 8 kills. You stand on the stairs (key Enter uses it).
Guard 40 | Health 175 / 175 | Mana 10 / 29 | Cinderdeep · floor 1 / 21 | Menu O
No enemies in sight.
Log: The corpse gets up as a Skeleton. / The Fire Beetle dies. (+1 XP) / The Fire Beetle dies. (+1 XP) / You pick up 1 gold. / The corpse gets up as a Skeleton. / The Ember Bat dies. (+1 XP) / Catch Breath. / Your Skeleton falls apart. / You pick up 2 gold. / Your Skeleton falls apart. / You hit the Ember Bat for 34. / The Ember Bat dies. (+1 XP) / Your Skeleton falls apart. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Idle [3] On [4] Careful [5] Idle* [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Brick 2 mp [12] 2 Salve 0 mp [13] 3 Raise Dead 3 mp [14] 4 Bone Spear 3 mp [15] 5 Catch Breath 0 mp 2 kills [16] H 3 [17] M 2 [18] T 1 [19] B Bag 0 [20] Spc Wait [21] Enter Descend
```

### 34

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Enter; fight; look"; $P "say Mason by hand: Guard climbed to 40 just by standing still, Brick does 19-34, and the Mortar/Buttress are still locked so he has one button. The Skeleton and the Salve did the rest. Cosy but a bit sleepy at level 1.; idle; look"
```

```text
Call 46 of 100, run 11 of 160, about 16.5 hours played
Floor explored, 15 kills, 1 Mana Potion drunk. You stand on the stairs (key Enter uses it). Gear found: Sturdy Buckler, Gloves.
Guard 70 | Health 175 / 175 | Mana 14 / 29 | Cinderdeep · floor 2 / 21 | Menu O
No enemies in sight.
Log: Catch Breath. / You find Sturdy Buckler (magic). / You hit the Fire Beetle for 36. / The Fire Beetle dies. (+1 XP) / The Fire Beetle dies. (+1 XP) / Your Skeleton falls apart. / You find Gloves (normal). / Your Skeleton falls apart. / You pick up 17 gold. / You pick up 2 gold. / Your Skeleton falls apart. / Your Skeleton falls apart. / You pick up 1 gold. / Stairs down. Press Enter to take them.
Objectives: Objectives ▾ J | Undiscovered
BUTTONS: [1] Menu O [2] F Idle [3] On [4] Careful [5] Idle* [6] Off [7] On* [8] Off [9] On* [10] Choose… [11] 1 Brick 2 mp [12] 2 Salve 0 mp [13] 3 Raise Dead 3 mp [14] 4 Bone Spear 3 mp [15] 5 Catch Breath 0 mp 1 kill [16] H 3 [17] M 1 [18] T 1 [19] B Bag 2 [20] Spc Wait [21] Enter Descend
Call 47 of 100, run 20 of 160, about 17.1 hours played
Noted.
Dungeon cleared! The run is over: 275 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 286 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 266 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 301 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 278 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 288 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 276 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 286 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 284 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 286 kills in all.
THE WHOLE STRETCH: 10 runs of Cinderdeep. 10 cleared. 7,642 gold, 3,148 XP and 184 items. Gained 341 Cinderstone, 234 Fire Salt. Workshops that ran dry or filled up: Sawmill (out of Timber), Smelter (out of Timber), Toolworks (out of Ingots), Fitter (leaving you your Steel), Kiln (out of Timber), Glassblower (out of Stormglass and Herbs).
Dungeon cleared | Back to town | Reached floor 21 · 286 kills · 317 XP earned (kept) | Banked 224 gold, 43 Cinderstone, 26 Fire Salt and brought home 21 items (see your cottage). | Never got hit | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 21 worth least for 529 gold. | Brought home the Old Locket done. Hand it in at the job board. | Forgemaster's Maul | Iron Amulet | Honest Maul | Bow of Vigor | Jerkin of Vigor | Greataxe of Embers | Mace of the Fox | Ring of Precision | Ring of Embers | Ring of Vigor | Sharp Mace | and 10 more | What did the work | Damage Skeleton 54%, Brick 27%, Your weapon 10%, Crown of Thistles 6%, The Duellist's Guard 3% | Mana Catch Breath 77%, Stairs 23% | Hits taken by Guard 93%, Skeleton 7% | Also used Salve 134 times, Raise Dead 76 times | Never used Bone Spear (not enough mana)
BUTTONS: [1] Back to town
```

### 35

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Back to town; go Job board; more; more"
```

```text
Call 48 of 100, run 20 of 160, about 17.1 hours played
That was all of it.
That was all of it.
Job board | 125939 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | Hand in all (20) | ✓ Helped the Lost Trapper | Reward: 4200 XP, 200 gold. The XP goes to your Paladin, Necromancer and Warrior, who did the job | Hand in | ✓ Opened the Iron-Bound Chest | Reward: 4200 XP. The XP goes to your Paladin, Necromancer and Warrior, who did the job | Hand in | ✓ Helped the Nervous Cartographer | Reward: 4200 XP, 200 gold. The XP goes to your Paladin, Necromancer and Warrior, who did the job | Hand in | ✓ Opened the Smuggler's Strongbox | Reward: 4200 XP. The XP goes to your Paladin, Necromancer and Warrior, who did the job | Hand in | ✓ Brought home the Scattered Coin Purse | Reward: 4200 XP, 200 gold. The XP goes to your Paladin, Necromancer and Warrior, who did the job | Hand in | ✓ Helped the Grieving Brother | Reward: 8400 XP, 400 gold. The XP goes to your Paladin, Necromancer and Warrior, who did the job | Hand in | ✓ Helped the Hired Porter | Reward: 4200 XP, 200 gold. The XP goes to your Paladin, Necromancer and Warrior, who did the job | Hand in | ✓ Brought home the Drowned Bell | Reward: 4200 XP, 200 gold. The XP goes to your Paladin, Necromancer and Warrior, who did the job | Hand in | ✓ Opened the Forgotten Footlocker | Reward: 1300 XP | Hand in | ✓ Helped the Twitchy Scout | Reward: 1560 XP, 156 gold | Hand in | ✓ Helped the Sc ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Hand in all (20) [3] Hand in (✓ Helped the Lost Trapper) [4] Hand in (✓ Opened the Iron-Bound Chest) [5] Hand in (✓ Helped the Nervous Cartographer) [6] Hand in (✓ Opened the Smuggler's Strongbox) [7] Hand in (✓ Brought home the Scattered Coin Purse) [8] Hand in (✓ Helped the Grieving Brother) [9] Hand in (✓ Helped the Hired Porter) [10] Hand in (✓ Brought home the Drowned Bell) [11] Hand in (✓ Opened the Forgotten Footlocker) [12] Hand in (✓ Helped the Twitchy Scout) [13] Hand in (✓ Helped the Scorched Smith) [14] Hand in (✓ Helped the Bored Naturalist) [15] Hand in (✓ Brought home the Old Locket) [16] Take it (Iron Will) [17] Take it (Trial by Fire) [18] Take it (The Vigil) [19] Take it (Roots and Teeth) [20] Take it (Up Close) [21] Goblin Warren!* [22] Briarwood! [23] Greyvein Mine! [24] Thornwick Grove! [25] Underways! [26] Cinderdeep! [27] Ashen Bastion! [28] Sallow Fen! [29] Galecrown Spire! [30] Take it (Goblin Bounty) [31] Take it (Back to the Warren)
```

### 36

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Hand in all (20); look; more"
```

```text
Call 49 of 100, run 20 of 160, about 17.1 hours played
...orched Smith | Reward: 2340 XP, 234 gold | Hand in | ✓ Helped the Bored Naturalist | Reward: 1560 XP, 156 gold | Hand in | ✓ Brought home the Old Locket | Reward: 1300 XP, 130 gold | Hand in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | The Unrepeated Climb | Clear Galecrown Spire without using the same ability twice in a row, then go and see Ilse in Millbrook. | Reward: the Esotericist class, 53250 XP | NEW | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Take it | Trial by Fire | Clear the Ashen Bastion as a Pyromancer, and make sure the Ashen Marshal is Burning when it falls, or that a fire spell lands the killing blow. | Reward: Firestorm | Take it | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Roots and Teeth | Clear Sallow Fen as a Druid, with the Mire Mother Rooted when she falls. | Reward: Grove Guardian | Take it | Up Close | Clear Galecrown Spire as a Rogue, and be standing next to the Storm Warden when it falls. | Reward: Execute | Take it | Done: The Warren, Tobin's Workshop, The Stolen Notebook, A Job Board, The Bandit Captain, The Greyvein Dig, The Lost Pilgrim, Thornwick Grove, Cinderdeep, Wren's Dare, The Old Commander, The Grave Lantern | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Ashen Bastion! | Sallow Fen! | Galecrown Spire! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Goblin Bo
Job board | 128995 gold | Leave Esc | There's work here for adventurers, and most of it pays. | Ready to hand in | All stamped | Helped the Lost Trapper | Handed in | Opened the Iron-Bound Chest | Handed in | Helped the Nervous Cartographer | Handed in | Opened the Smuggler's Strongbox | Handed in | Brought home the Scattered Coin Purse | Handed in | Helped the Grieving Brother | Handed in | Helped the Hired Porter | Handed in | Brought home the Drowned Bell | Handed in | Opened the Forgotten Footlocker | Handed in | Helped the Twitchy Scout | Handed in | Helped the Scorched Smith | Handed in | Helped the Bored Naturalist | Handed in | Brought home the Old Locket | Handed in | Special | UNDERWAY | The Emberwood Staff | Kill the Hollow Abbot with the Emberwood Staff in your hands. | Reward: 120 gold, 165 XP | The Scholar's Test | Clear the Underways as a Mage, and finish off the Fence with a spell. | Reward: Starfall | The Unrepeated Climb | Clear Galecrown Spire without using the same ability twice in a row, then go and see Ilse in Millbrook. | Reward: the Esotericist class, 53250 XP | NEW | Iron Will | Clear Cinderdeep as a Warrior, without drinking a potion. | Reward: Bloodlust | Take it | Trial by Fire | Clear the Ashen Bastion as a Pyromancer, and make sure the Ashen Marshal is Burning when it falls, or that a fire spell lands the killing blow. | Reward: Firestorm | Take it ...("more" shows the rest)
BUTTONS: [1] Leave Esc (greyed: All stamped) [2] Take it (Iron Will) [3] Take it (Trial by Fire) [4] Take it (The Vigil) [5] Take it (Roots and Teeth) [6] Take it (Up Close) [7] Take it (A Good Solid Wall) [8] Goblin Warren!* [9] Briarwood! [10] Greyvein Mine! [11] Thornwick Grove! [12] Underways! [13] Cinderdeep! [14] Ashen Bastion! [15] Sallow Fen! [16] Galecrown Spire! [17] Take it (Goblin Bounty) [18] Take it (Back to the Warren)
```

### 37

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; go Notice board; more; more"; $P "key Escape; go Training hall; press Classes; press Resilient; look"
```

```text
Call 50 of 100, run 20 of 160, about 17.1 hours played
... | The Vigil | Clear Thornwick Grove as a Priest, without ever dropping below half Health. | Reward: Consecrate | Take it | Roots and Teeth | Clear Sallow Fen as a Druid, with the Mire Mother Rooted when she falls. | Reward: Grove Guardian | Take it | Up Close | Clear Galecrown Spire as a Rogue, and be standing next to the Storm Warden when it falls. | Reward: Execute | Take it | A Good Solid Wall | Clear the Sallow Fen as a Mason, with your Guard taking at least 150 hits on the way. | Reward: Keystone | Take it | Done: The Warren, Tobin's Workshop, The Stolen Notebook, A Job Board, The Bandit Captain, The Greyvein Dig, The Lost Pilgrim, Thornwick Grove, Cinderdeep, Wren's Dare, The Old Commander, The Grave Lantern | Dungeon jobs | Goblin Warren! | Briarwood! | Greyvein Mine! | Thornwick Grove! | Underways! | Cinderdeep! | Ashen Bastion! | Sallow Fen! | Galecrown Spire! | Jobs you take show up in your objectives while you're in that dungeon. A hunt keeps its count even if the run goes badly. | QUICK JOB | Goblin Bounty | The mill pays per goblin. Don't ask how they count. Kill 4 Goblins in the Goblin Warren. | Reward: 50 XP, 12 gold | Take it | BIG JOB | Back to the Warren | Somehow the goblins are back under the mill. They're always back. Clear the Goblin Warren. | Reward: 100 XP, 20 gold | Take it | FOUND INSIDE | The Bored Naturalist | Kill 7 Bats for the Bored Naturalist on floor 2. | Reward: 45 XP, 10 gold | 20 jobs stamped DONE. That's 3,056 gold and 62,060 XP. Adventurer reaches level 83! Warrior reaches level 58! Necromancer reaches level 70! Mason reaches level 34! New ability: Mortar. New ability: Buttress. Apothecary reaches level 61!
That was all of it.
Notice board | 128995 gold | Leave Esc | Where Millbrook pins up what it thinks. As mayor, it's yours to keep civil. | What Millbrook pins up between your trips home. Like town business, it waits for you, so nothing here costs you while you're away. Notices come down by themselves; junk, grumbles and rows stay until you deal with them. Hover a button to see whose opinion it changes. | Grumble | "The night watch sleeps. I have counted the snores. There were eleven." · Widow Fenwick | Take it down Pin up "Duly noted" | Grumble | "Whoever leaves fish on my step: I know it's a gift. Please stop gifting." · Hilde | Take it down Pin up "From the Fisher, with love" | A row: Garrick and Sabine | GARRICK: Sabine's carts are wearing ruts in my mill lane. | SABINE: Your mill lane was ruts before my carts arrived. | GARRICK: They were MY ruts. | SABINE: Then charge me rent for them. | Back Garrick: carts go round by the road Back Sabine: the lane is a public way Have the town fix the lane (400 gold) | A row: Fisher and Marla Tillwright | FISHER: Somebody's sheep are drinking my pond. Fish don't like it. | MARLA: Sheep were drinking that pond before you were fishing it. | FISHER: Sheep can't fish. | MARLA: Neither can you, from what I hear. | Back the Fisher: fence the sheep off the bank Back Marla: sheep have to drink somewhere Tell them to take turns | Junk | "GENUINE DRAGON SCALES. 3 for ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Take it down (Grumble) [3] Pin up "Duly noted" (Grumble) [4] Take it down (Grumble) [5] Pin up "From the Fisher, with love" (Grumble) [6] Back Garrick: carts go round by the road (A row: Garrick and Sabine) [7] Back Sabine: the lane is a public way (A row: Garrick and Sabine) [8] Have the town fix the lane (400 gold) (A row: Garrick and Sabine) [9] Back the Fisher: fence the sheep off the bank (A row: Fisher and Marla Tillwright) [10] Back Marla: sheep have to drink somewhere (A row: Fisher and Marla Tillwright) [11] Tell them to take turns (A row: Fisher and Marla Tillwright) [12] Take it down (Junk) [13] Pin up "These are fish scales" (Junk) [14] Take it down (Junk)
Call 51 of 100, run 20 of 160, about 17.1 hours played
Training hall | Character level 83 | 1 talent point to spend | 128995 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 83 | Slot 1 | Necromancer 70 | ✕ | Slot 2 | Mason 34 | ✕ | Slot 3 | Apothecary 61 | ✕ | Classes | Ability bar | Talents and builds 1 | Last run | Classes | Adventurer 83POINTS | always | Engine | Damage | Resilient | Utility | Resilient heals you, or keeps you behind Guard | Priest 51 | Paladin 71 | Apothecary 61POINTS | slot 3 | Mason 34POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Apothecary out | Its talent points come back to you to spend again. | Apothecary 61 Resilient | 929 of 7,612 XP | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +3 Health · next point at level 64 | +1 mana · next point at level 68 | Spell power · first point at level 91 | Salve ON YOUR BAR 0 mana · 6 turn cooldown | Heal 5 Health a turn for 11 turns. Your spell power adds to the total, spread over ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 83 [3] Slot 1 Necromancer 70 [4] ✕ [5] Slot 2 Mason 34 [6] ✕ [7] Slot 3 Apothecary 61 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 1 [12] Last run [13] Adventurer 83POINTS always [14] Engine [15] Damage [16] Resilient* [17] Utility [18] Priest 51 [19] Paladin 71 [20] Apothecary 61POINTS slot 3* [21] Mason 34POINTS slot 2 [22] Take Apothecary out
```

### 38

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; enter briarwood; idle; press Back to town; enter ashen bastion; idle; look"
```

```text
Call 52 of 100, run 40 of 160, about 18.4 hours played
Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 61 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 50 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 52 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 67 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 56 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 64 kills in all.
THE WHOLE STRETCH: 10 runs of The Briarwood. 10 cleared. 2,566 gold, 590 XP and 130 items. Gained 104 Briar Mushrooms, 65 Timber, 33 Bricks, 13 Planks, 8 Tools. Used 20 Peat. Workshops that ran dry or filled up: Smelter (leaving you your Ore), Fitter (leaving you your Steel), Glassblower (out of Stormglass and Herbs).
(The dungeon list says: The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through.)
Dungeon cleared! The run is over: 253 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 233 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 226 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 235 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 267 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 238 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 233 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 216 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 214 kills in all.
THE WHOLE STRETCH: 10 runs of The Ashen Bastion. 10 cleared. 7,033 gold, 4,990 XP and 167 items. Gained 182 Steel, 12 Bricks, 11 Planks, 6 Fittings, 4 Tools. Used 15 Timber, 10 Peat. Workshops that ran dry or filled up: Sawmill (leaving you your Timber), Smelter (leaving you your Ore), Toolworks (out of Ingots), Fitter (out of Ingots), Kiln (leaving you your Timber), Glassblower (out of Stormglass and Herbs).
Dungeon cleared | Back to town | Reached floor 21 · 214 kills · 461 XP earned (kept) | Banked 166 gold, 15 Steel and brought home 10 items (see your cottage). | Never got hit | 5 pieces of town business waiting at the town hall. | 6 things waiting on the notice board. | The pet house is filthy. No stray will move in until you muck it out. | There's room for 500 pieces in your stash, so Peg bought the 10 worth least for 286 gold. | Short Sword of the Mind | Mace of Vigor | Tome of the Mind | Sharp Maul | Leather Cap | Jerkin | Sharp Bow | Borrowed Gloves | Ashen Marshal's Plate | Staff | What did the work | Damage Skeleton 27%, Crown of Thistles 25%, Brick 23%, Your weapon 10%, The Duellist's Guard 7% | Mana Catch Breath 72%, Stairs 28% | Hits taken by Guard 100% | Also used Salve 152 times, Raise Dead 40 times
BUTTONS: [1] Back to town
```

### 39

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Back to town; enter galecrown spire; idle; press Back to town; enter galecrown; idle; press Back to town; look"
```

```text
Call 53 of 100, run 60 of 160, about 20.0 hours played
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 226 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 232 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 241 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 254 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 251 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 247 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 237 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 237 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 11,229 gold, 186,768 XP (level 83 to 84) and 208 items. Gained 169 Stormglass. Workshops that ran dry or filled up: Sawmill (leaving you your Timber), Smelter (leaving you your Ore), Toolworks (out of Ingots), Fitter (out of Ingots), Kiln (leaving you your Timber), Glassblower (out of Stormglass and Herbs).
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Dungeon cleared! The run is over: 244 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 232 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 237 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 245 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 240 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 224 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 235 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 241 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 239 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 10,364 gold, 158,874 XP (level 84 to 85) and 196 items. Gained 188 Stormglass. Workshops that ran dry or filled up: Sawmill (leaving you your Timber), Smelter (leaving you your Ore), Toolworks (out of Ingots), Fitter (out of Ingots), Kiln (leaving you your Timber), Glassblower (out of Stormglass and Herbs).
Millbrook | Digestive | 160187 gold | Character level 85 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?)
Bottom of the screen: Next: hand in your 20 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. It'll take about 23 more Herbs, from Wild Herbs in Crop Plots. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 245 Scrap, 50 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 189 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms
BUTTONS: [1] Build B [2] Menu O
```

### 40

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "go Training hall; press Last run; more; press Classes; look"
```

```text
Call 54 of 100, run 60 of 160, about 20.0 hours played
That was all of it.
Training hall | Character level 85 | 2 talent points to spend | 160187 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 85 | Slot 1 | Necromancer 75 | ✕ | Slot 2 | Mason 65 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Classes | Adventurer 85POINTS | always | Engine | Damage | Resilient | Utility | Resilient heals you, or keeps you behind Guard | Priest 51 | Paladin 71 | Apothecary 70POINTS | slot 3 | Mason 65POINTS | slot 2 | The arrow keys flip through the list. You can swap classes whenever you're in town, and one sitting on the bench keeps its level. There are more classes to earn, out in the dungeons and from teachers in town. | Take Apothecary out | Its talent points come back to you to spend again. | Apothecary 70 Resilient | 12,032 of 17,949 XP | Heals with potions, including ones it brews on the spot. It turns gold into staying alive, which suits a build with no engine that lives out of its pack. You learn it at the Guild Hall, not in a dungeon. | Passive: Your potions do 50% more. | Stat growth | +4 Health · next point at level 82 | +2 mana | Spell power · first point at level 91 | Salve ON YOUR BAR 0 mana · 6 turn cooldown | Heal 5 Health a turn for 11 turns. Your spell power adds to the total, spread over those turns. | Fiel ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 85 [3] Slot 1 Necromancer 75 [4] ✕ [5] Slot 2 Mason 65 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes* [10] Ability bar [11] Talents and builds 2 [12] Last run [13] Adventurer 85POINTS always [14] Engine [15] Damage [16] Resilient* [17] Utility [18] Priest 51 [19] Paladin 71 [20] Apothecary 70POINTS slot 3* [21] Mason 65POINTS slot 2 [22] Take Apothecary out
```

### 41

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Last run; look"
```

```text
Call 55 of 100, run 60 of 160, about 20.0 hours played
Training hall | Character level 85 | 2 talent points to spend | 160187 gold | Leave Esc | Where you choose your classes, spend talent points and sort out which abilities go on your bar. | Always with you | Adventurer 85 | Slot 1 | Necromancer 75 | ✕ | Slot 2 | Mason 65 | ✕ | Slot 3 | Apothecary 70 | ✕ | Classes | Ability bar | Talents and builds 2 | Last run | Your last run | Galecrown Spire, floor 28 of 28. You cleared it. | Damage 7,373 | Skeleton | 2,926 · 40% | Brick | 2,145 · 29% | Your weapon | 1,387 · 19% | Crown of Thistles | 590 · 8% | The Duellist's Guard | 196 · 3% | Featherstep Boots | 91 · 1% | Burning | 38 · 1% | Healing 972 | Salve | 799 · 82% | Shepherd's Bell | 173 · 18% | Mana 366 | Catch Breath | 231 · 63% | Stairs | 135 · 37% | Hits taken by 2,757 | Guard | 1,744 · 63% | You | 972 · 35% | Skeleton | 41 · 1% | Hurt most by 972 | Initiate | 535 · 55% | Storm Elemental | 351 · 36% | Gargoyle | 39 · 4% | Storm Warden | 35 · 4% | Animated Armor | 12 · 1% | Also used: Raise Dead 57 times. | Never used: Bone Spear (not enough mana).
BUTTONS: [1] Leave Esc [2] Always with you Adventurer 85 [3] Slot 1 Necromancer 75 [4] ✕ [5] Slot 2 Mason 65 [6] ✕ [7] Slot 3 Apothecary 70 [8] ✕ [9] Classes [10] Ability bar [11] Talents and builds 2 [12] Last run*
```

### 42

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; go Trader; more; key Escape; go Glassblower; look; key Escape; go Herbalist; look"
```

```text
Call 56 of 100, run 60 of 160, about 20.0 hours played
That was all of it.
Millbrook | Digestive | 160187 gold | Character level 85 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Herbalist says: "You take out 12 Mana Potions."
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist, Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?)
Bottom of the screen: (same as before)
Supplies: 245 Scrap, 50 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 189 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms
BUTTONS: [1] Build B [2] Menu O
```

### 43

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "go Trader; look"; $P "key Escape; press Build B; more; more"
```

```text
Call 57 of 100, run 60 of 160, about 20.0 hours played
The Trader | 160187 gold | Leave Esc | Sabine, and everything that fits on one cart. | On the cart | Crates | 5,900 gold · here for 4 trips home | "I know a man who knows a man. The second man is a bit dead." | Hedgehog Hauberk unique · item level 80 | Anything that hits you up close takes 23 damage | +12 armor | +23 Health | Mail with spikes riveted on every ring. Hugs are out of the question. | vs. equipped: +4 Health +2 armor +2% less damage from level 80 foes | Buy · 5,900g | Hold it for me | Equipped in your chest slot | Ashen Marshal's Plate unique · item level 64 | You take 8% less damage for each enemy next to you after the first | +10 armor | +19 Health | Grey all the way through, and it still stands to attention when you put it down. | Holding it is free, and she'll keep it until you decide.
BUTTONS: [1] Leave Esc [2] On the cart* [3] Crates [4] Buy · 5,900g [5] Hold it for me
Call 58 of 100, run 60 of 160, about 20.0 hours played
That was all of it.
That was all of it.
Millbrook | Digestive | 160187 gold | Character level 85 | 2 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist, Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?)
Bottom of the screen: 160187 gold Scrap 245 Timber 50 Ore 14 Heartwood 59 Contraband 148 Cinderstone 1091 Steel 189 Peat 105 Stormglass 476 Tools 163 Fittings 6 Bricks 53 Planks 31 Briar Mushrooms 104 Fire Salt 234 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 9 Workshops 8 Moving and storage 6 Run bonuses 4 Helpers 1 One of a kind 2 Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Sprinkler 4 Ingots, 2 Planks Herb Garden 8 Timber Well 15 Scrap Herbalist built Vegetable Patch 6 Timber Chicken Coop 10 Timber, 4 Scrap Beehive 8 Timber, 4 Ore Crop Plot 3 Timber Scarecrow 4 Timber, 2 Scrap Compost Heap 8 Peat, 4 Timber Greenhouse 10 Steel, 6 Stormgla
Supplies: 245 Scrap, 50 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 189 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 9* [5] Workshops 8 [6] Moving and storage 6 [7] Run bonuses 4 [8] Helpers 1 [9] One of a kind 2 (greyed: Sprinkler 4 Ingots, 2 Planks) [10] Herb Garden 8 Timber [11] Well 15 Scrap (greyed: Herbalist built) [12] Vegetable Patch 6 Timber [13] Chicken Coop 10 Timber, 4 Scrap [14] Beehive 8 Timber, 4 Ore [15] Crop Plot 3 Timber [16] Scarecrow 4 Timber, 2 Scrap [17] Compost Heap 8 Peat, 4 Timber [18] Greenhouse 10 Steel, 6 Stormglass
```

### 44

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Done B; go Trader; press Buy · 5,900g; press Crates; look; more"
```

```text
Call 59 of 100, run 60 of 160, about 20.0 hours played
That was all of it.
The Trader | 154287 gold | Leave Esc | Sabine, and everything that fits on one cart. | On the cart | Crates | Supplies from the dungeons you've cleared, for a lot more than they're worth. She has 20 of 20 left. | Scrap you have 245 · 40g each | Buy 1 | Buy 5 | Timber you have 50 · 48g each | Buy 1 | Buy 5 | Ore you have 14 · 56g each | Buy 1 | Buy 5 | Heartwood you have 59 · 64g each | Buy 1 | Buy 5 | Contraband you have 148 · 72g each | Buy 1 | Buy 5 | Cinderstone you have 1091 · 80g each | Buy 1 | Buy 5 | Steel you have 189 · 88g each | Buy 1 | Buy 5 | Peat you have 105 · 96g each | Buy 1 | Buy 5 | Stormglass you have 476 · 104g each | Buy 1 | Buy 5 | Hedgehog Hauberk is yours. It's in your cottage.
BUTTONS: [1] Leave Esc [2] On the cart [3] Crates* [4] Buy 1 (Scrap) [5] Buy 5 (Scrap) [6] Buy 1 (Timber) [7] Buy 5 (Timber) [8] Buy 1 (Ore) [9] Buy 5 (Ore) [10] Buy 1 (Heartwood) [11] Buy 5 (Heartwood) [12] Buy 1 (Contraband) [13] Buy 5 (Contraband) [14] Buy 1 (Cinderstone) [15] Buy 5 (Cinderstone) [16] Buy 1 (Steel) [17] Buy 5 (Steel) [18] Buy 1 (Peat) [19] Buy 5 (Peat) [20] Buy 1 (Stormglass) [21] Buy 5 (Stormglass)
```

### 45

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; build Crop Plot next to Glassblower; build Crop Plot next to Glassblower; build Crop Plot next to Glassblower; build Crop Plot next to Glassblower; go Crop Plot; look"
```

```text
Call 60 of 100, run 60 of 160, about 20.0 hours played
You put up a Crop Plot.
You put up a Crop Plot.
You put up a Crop Plot.
You put up a Crop Plot.
Crop Plot | 154287 gold | Leave Esc | Pick something to plant. It grows a little for every dungeon floor you clear. | A Thresher next to it does the picking and replanting for you. | Wheat | The easy one. Four sheaves of Wheat for the Mill. | Seed: 15 gold · grows in 6 floors · gives 4 Wheat | Plant | Wild Herbs | Sage, feverfew and something Hilde won't name. The Apothecary brews them into potions. | Seed: 20 gold · grows in 7 floors · gives 3 Herbs | Plant | Turnips | Quick and forgiving. Vegetables for the tavern. | Seed: 25 gold · grows in 6 floors · gives 3 Vegetables | Plant | Briar Mushrooms | A log of spores from the Briarwood. Mushrooms for the tavern, or bait. | Seed: 30 gold, 1 Timber · grows in 8 floors · gives 3 Briar Mushrooms | Plant | Healroot | A red root that brews itself into a Health Potion if you leave it long enough. | Seed: 60 gold, 2 Ore · grows in 10 floors · gives a Health Potion | Plant | Thornberry Bush | A cutting from Thornwick Grove. It bites, but the berries are worth it. | Seed: 50 gold, 2 Heartwood · grows in 12 floors · gives 3 Thornberries | Plant | Manabloom | A blue flower that hums at night. It ripens into a Mana Potion. | Seed: 90 gold, 3 Heartwood · grows in 14 floors · gives a Mana Potion | Plant | Fire Peppers | Planted in a pinch of Cinderstone. Peppers, and the salt that crusts on them. | Seed: 70 gold, 2 Cinderstone · grows in 10 fl ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Plant (Wheat) [3] Plant (Wild Herbs) [4] Plant (Turnips) [5] Plant (Briar Mushrooms) [6] Plant (Healroot) [7] Plant (Thornberry Bush) [8] Plant (Manabloom) [9] Plant (Fire Peppers) [10] Plant (Sewer Cress) [11] Plant (Golden Wheat) [12] Plant (Wayfern)
```

### 46

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Plant (Wild Herbs); key Escape; go Crop Plot 2; press Plant (Wild Herbs); key Escape; go Crop Plot 3; press Plant (Wild Herbs); key Escape; go Crop Plot 4; press Plant (Wild Herbs); key Escape; press Build B; press Helpers; more"
```

```text
Call 61 of 100, run 60 of 160, about 20.0 hours played
...oors · gives 3 Goblin Peppers and 1 Fire Salt | Plant | Sewer Cress | It grows anywhere it's damp and dark, and Sewer Snails love it. So do you, once it's cooked. | Seed: 60 gold, 1 Contraband · grows in 9 floors · gives 2 Sewer Snails and 1 Vegetables | Plant | Golden Wheat | It grows best in a lightning storm. The miller pays in gold. | Seed: 150 gold, 2 Stormglass · grows in 20 floors · gives 600 gold | Plant | Wayfern | Its fronds curl into the shape of the way home. Hilde's cousin presses them into Escape Scrolls. | Seed: 110 gold, 2 Peat · grows in 16 floors · gives a Escape Scroll | Plant | LATER: FROST MELONS (AFTER FROSTFANG PASS). | Things grow faster next to Wells, Beehives and Scarecrows, and later Compost Heaps and Greenhouses.
Millbrook | Digestive | 154207 gold | Character level 85 | 2 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist, Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 4 Crop Plot
Bottom of the screen: 154207 gold Scrap 245 Timber 35 Ore 14 Heartwood 59 Contraband 148 Cinderstone 1091 Steel 189 Peat 105 Stormglass 476 Tools 163 Fittings 6 Bricks 53 Planks 31 Briar Mushrooms 104 Fire Salt 234 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 9 Workshops 8 Moving and storage 6 Run bonuses 4 Helpers 1 One of a kind 2 They make whatever is next to them work better. Lantern 8 Scrap
Supplies: 245 Scrap, 35 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 189 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 9 [5] Workshops 8 [6] Moving and storage 6 [7] Run bonuses 4 [8] Helpers 1* [9] One of a kind 2 [10] Lantern 8 Scrap
```

### 47

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Farm and food; more"; $P "press Moving and storage; more"
```

```text
Call 62 of 100, run 60 of 160, about 20.0 hours played
That was all of it.
Millbrook | Digestive | 154207 gold | Character level 85 | 2 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist, Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 4 Crop Plot
Bottom of the screen: 154207 gold Scrap 245 Timber 35 Ore 14 Heartwood 59 Contraband 148 Cinderstone 1091 Steel 189 Peat 105 Stormglass 476 Tools 163 Fittings 6 Bricks 53 Planks 31 Briar Mushrooms 104 Fire Salt 234 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 9 Workshops 8 Moving and storage 6 Run bonuses 4 Helpers 1 One of a kind 2 Crop Plots and what helps them grow, plus gardens and coops that make potions and food for the tavern as you clear floors. Sprinkler 4 Ingots, 2 Planks Herb Garden 8 Timber Well 15 Scrap Herbalist built Vegetable Patch 6 Timber Chicken Coop 10 Timber, 4 Scrap Beehive 8 Timber, 4 Ore Crop Plot 5 Timber · 4 up Scarecrow 4 Timber, 2 Scrap Compost Heap 8 Peat, 4 Timber Greenhouse 10 Steel, 6 S
Supplies: 245 Scrap, 35 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 189 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 9* [5] Workshops 8 [6] Moving and storage 6 [7] Run bonuses 4 [8] Helpers 1 [9] One of a kind 2 (greyed: Sprinkler 4 Ingots, 2 Planks) [10] Herb Garden 8 Timber [11] Well 15 Scrap (greyed: Herbalist built) [12] Vegetable Patch 6 Timber [13] Chicken Coop 10 Timber, 4 Scrap [14] Beehive 8 Timber, 4 Ore [15] Crop Plot 5 Timber · 4 up [16] Scarecrow 4 Timber, 2 Scrap [17] Compost Heap 8 Peat, 4 Timber [18] Greenhouse 10 Steel, 6 Stormglass
Call 63 of 100, run 60 of 160, about 20.0 hours played
That was all of it.
Millbrook | Digestive | 154207 gold | Character level 85 | 2 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist, Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 4 Crop Plot
Bottom of the screen: 154207 gold Scrap 245 Timber 35 Ore 14 Heartwood 59 Contraband 148 Cinderstone 1091 Steel 189 Peat 105 Stormglass 476 Tools 163 Fittings 6 Bricks 53 Planks 31 Briar Mushrooms 104 Fire Salt 234 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 9 Workshops 8 Moving and storage 6 Run bonuses 4 Helpers 1 One of a kind 2 Hoppers and Long Arms take from one building and put into another. Wooden Chutes slide goods along a line. Crates and Big Chests hold goods, the Storehouse sends them to your supplies, a Handcart loads workshops from your supplies, and the Shipping Bin sells what you put in it. Storehouse 10 Timber, 4 Planks · 5 up Handcart 18 Planks, 6 Tools · 2 up Hopper 4 Planks, 2 Ingots Chute Fork 6 T
Supplies: 245 Scrap, 35 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 189 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 9 [5] Workshops 8 [6] Moving and storage 6* [7] Run bonuses 4 [8] Helpers 1 [9] One of a kind 2 [10] Storehouse 10 Timber, 4 Planks · 5 up [11] Handcart 18 Planks, 6 Tools · 2 up (greyed: Hopper 4 Planks, 2 Ingots) [12] Chute Fork 6 Timber, 2 Planks [13] Wooden Chute 3 Timber (greyed: Long Arm 6 Planks, 4 Ingots) (greyed: Big Chest 10 Planks, 3 Ingots) [14] Storage Crate 8 Timber [15] Shipping Bin 6 Timber, 2 Scrap
```

### 48

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press One of a kind; look"
```

```text
Call 64 of 100, run 60 of 160, about 20.0 hours played
Millbrook | Digestive | 154207 gold | Character level 85 | 2 talent points to spend at the Training hall | Done building B | Menu O | Save slots
Message: Build mode. Buildings go on the open grass south of town.
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist, Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 4 Crop Plot
Bottom of the screen: 154207 gold Scrap 245 Timber 35 Ore 14 Heartwood 59 Contraband 148 Cinderstone 1091 Steel 189 Peat 105 Stormglass 476 Tools 163 Fittings 6 Bricks 53 Planks 31 Briar Mushrooms 104 Fire Salt 234 Pick something to build, then put it on the grass south of town. What's next to a building changes how well it works. Click one you've built to move it or take it down. The town works for every dungeon floor you clear. Done B Farm and food 9 Workshops 8 Moving and storage 6 Run bonuses 4 Helpers 1 One of a kind 2 You can only have one of each. They change how the town works. Watchtower 35 Timber, 25 Scrap Training Yard 50 Ore, 25 Timber Salvager 50 Ore, 30 Scrap Counting House 50 Heartwood, 40 Ore Smokehouse 20 Timber, 10 Heartwood
Supplies: 245 Scrap, 35 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 189 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms
BUTTONS: [1] Done building B* [2] Menu O [3] Done B [4] Farm and food 9 [5] Workshops 8 [6] Moving and storage 6 [7] Run bonuses 4 [8] Helpers 1 [9] One of a kind 2* [10] Watchtower 35 Timber, 25 Scrap (greyed: Training Yard 50 Ore, 25 Timbe) (greyed: Salvager 50 Ore, 30 Scrap) (greyed: Counting House 50 Heartwood, 4) [11] Smokehouse 20 Timber, 10 Heartwood
```

### 49

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Done B; build Crop Plot next to Crop Plot; build Crop Plot next to Crop Plot; build Crop Plot next to Crop Plot 2; build Crop Plot next to Crop Plot 3; go Crop Plot 5; press Plant (Wild Herbs); key Escape; go Crop Plot 6; press Plant (Wild Herbs); key Escape; go Crop Plot 7; press Plant (Wild Herbs); key Escape; go Crop Plot 8; press Plant (Wild Herbs); key Escape"; $P "go Crop Plot; look; key Escape; go Crop Plot 2; look"
```

```text
Call 65 of 100, run 60 of 160, about 20.0 hours played
You put up a Crop Plot.
You put up a Crop Plot.
You put up a Crop Plot.
You put up a Crop Plot.
(Only the first 16 actions in a call are played. The rest were skipped, so send them again.)
Millbrook | Digestive | 154127 gold | Character level 85 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Message: You plant the wild herbs. Clear some dungeon floors and it'll be ready.
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist, Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot
Bottom of the screen: Next: hand in your 20 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. It'll take about 23 more Herbs, from Wild Herbs in Crop Plots. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 245 Scrap, 14 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 189 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms
BUTTONS: [1] Build B [2] Menu O
Call 66 of 100, run 60 of 160, about 20.0 hours played
Millbrook | Digestive | 154127 gold | Character level 85 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Crop Plot says: "Working at 100%. Wild Herbs: ready in 7 more floors of dungeon."
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist, Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot
Bottom of the screen: (same as before)
Supplies: 245 Scrap, 14 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 189 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms
BUTTONS: [1] Build B [2] Menu O
```

### 50

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "enter ashen bastion; idle; press Back to town; go Crop Plot; go Crop Plot 2; go Crop Plot 3; go Crop Plot 4; go Crop Plot 5; go Crop Plot 6; go Crop Plot 7; go Crop Plot 8; look"
```

```text
Call 67 of 100, run 70 of 160, about 21.0 hours played
(The dungeon list says: The knights here wear plate armor, and a weapon barely dents it. Spells and fire go straight through.)
Dungeon cleared! The run is over: 243 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 253 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 243 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 229 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 222 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 238 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 229 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 242 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 232 kills in all.
THE WHOLE STRETCH: 10 runs of The Ashen Bastion. 10 cleared. 7,614 gold, 4,232 XP and 163 items. Gained 205 Steel. Workshops that ran dry or filled up: Sawmill (leaving you your Timber), Smelter (leaving you your Ore), Toolworks (out of Ingots), Fitter (out of Ingots), Kiln (leaving you your Timber), Glassblower (out of Stormglass and Herbs).
A panel is open. Close it first (key Escape).
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Crop Plot | 161741 gold | Leave Esc | You pick the wild herbs: 3 Herbs. What's going in next? | A Thresher next to it does the picking and replanting for you. | Wheat | The easy one. Four sheaves of Wheat for the Mill. | Seed: 15 gold · grows in 6 floors · gives 4 Wheat | Plant | Wild Herbs | Sage, feverfew and something Hilde won't name. The Apothecary brews them into potions. | Seed: 20 gold · grows in 7 floors · gives 3 Herbs | Plant | Turnips | Quick and forgiving. Vegetables for the tavern. | Seed: 25 gold · grows in 6 floors · gives 3 Vegetables | Plant | Briar Mushrooms | A log of spores from the Briarwood. Mushrooms for the tavern, or bait. | Seed: 30 gold, 1 Timber · grows in 8 floors · gives 3 Briar Mushrooms | Plant | Healroot | A red root that brews itself into a Health Potion if you leave it long enough. | Seed: 60 gold, 2 Ore · grows in 10 floors · gives a Health Potion | Plant | Thornberry Bush | A cutting from Thornwick Grove. It bites, but the berries are worth it. | Seed: 50 gold, 2 Heartwood · grows in 12 floors · gives 3 Thornberries | Plant | Manabloom | A blue flower that hums at night. It ripens into a Mana Potion. | Seed: 90 gold, 3 Heartwood · grows in 14 floors · gives a Mana Potion | Plant | Fire Peppers | Planted in a pinch of Cinderstone. Peppers, and the salt that crusts on them. | Seed: 70 gold, 2 Cinderstone · grows in 10 floors · gives 3 Goblin  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Plant (Wheat) [3] Plant (Wild Herbs) [4] Plant (Turnips) [5] Plant (Briar Mushrooms) [6] Plant (Healroot) [7] Plant (Thornberry Bush) [8] Plant (Manabloom) [9] Plant (Fire Peppers) [10] Plant (Sewer Cress) [11] Plant (Golden Wheat) [12] Plant (Wayfern)
```

### 51

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; A="key Escape"; for i in 2 3 4 5 6 7 8; do A="$A; go Crop Plot $i; key Escape"; done; $P "$A; look"
```

```text
Call 68 of 100, run 70 of 160, about 21.0 hours played
Millbrook | Digestive | 161741 gold | Character level 85 | 2 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+)
Bottom of the screen: Next: hand in your 25 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. Your Glassblower has what's needed. Clear some floors and it'll get made. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 245 Scrap, 14 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 394 Steel, 6 Fittings, 105 Peat, 53 Bricks, 476 Stormglass, 234 Fire Salt, 104 Briar Mushrooms, 24 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 52

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "go Job board; press Hand in all; key Escape; enter galecrown; idle; press Back to town; look"
```

```text
Call 69 of 100, run 80 of 160, about 21.8 hours played
(The dungeon list says: Most of the order fights from range, and half of them blink away when you get close. Bring some range of your own, or something to send in after them.)
Dungeon cleared! The run is over: 238 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 242 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 239 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 228 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 236 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 228 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 252 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 234 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 261 kills in all.
THE WHOLE STRETCH: 10 runs of Galecrown Spire. 10 cleared. 11,218 gold, 112,967 XP (level 87 to 88) and 212 items. Gained 208 Stormglass. Workshops that ran dry or filled up: Sawmill (leaving you your Timber), Smelter (leaving you your Ore), Toolworks (out of Ingots), Fitter (out of Ingots), Kiln (leaving you your Timber), Glassblower (out of Stormglass and Herbs).
Millbrook | Digestive | 179501 gold | Character level 88 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 2 Handcart, 5 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+)
Bottom of the screen: Next: hand in your 10 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. Your Glassblower has what's needed. Clear some floors and it'll get made. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 245 Scrap, 14 Timber, 14 Ore, 59 Heartwood, 31 Planks, 148 Contraband, 1091 Cinderstone, 163 Tools, 394 Steel, 6 Fittings, 105 Peat, 53 Bricks, 684 Stormglass, 234 Fire Salt, 104 Briar Mushrooms, 24 Herbs
BUTTONS: [1] Build B [2] Menu O
```

### 53

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "go Glassblower; look"
```

```text
Call 70 of 100, run 80 of 160, about 21.8 hours played
Glassblower | 179501 gold | Leave Esc | Waiting. It needs 2 Stormglass, 1 Herb to start a batch. | Each batch turns 2 Stormglass, 1 Herb into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 0 of 6 · you have 684 | Put in 2 | Fill | Take back | Herbs 0 of 3 · you have 24 | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Stormglass) [3] Fill (Stormglass) (greyed: Take back) [4] Put in 1 (Herbs) [5] Fill (Herbs) (greyed: Take back) (greyed: Take) [6] Take what's ready and fill it up
```

### 54

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; move Glassblower next to Handcart 2; build Storehouse in front of Glassblower; go Glassblower; press Take what's ready and fill it up; look"
```

```text
Call 71 of 100, run 80 of 160, about 21.8 hours played
You moved the Glassblower. It costs nothing.
You put up a Storehouse, and turned the Glassblower to face it.
Glassblower | 179501 gold | Leave Esc | Working. Makes 2 Lenses in 1 floor of dungeon. It has enough for 3 batches. | Each batch turns 2 Stormglass, 1 Herb into 2 Lenses, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Stormglass 6 of 6 · you have 678 | Put in 2 | Fill | Take back | Herbs 3 of 3 · you have 21 | Put in 1 | Fill | Take back | Comes out | Lenses 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Storehouse it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Stormglass) (greyed: Put in 1) (greyed: Fill) [3] Take back (Herbs) (greyed: Take) [4] Take what's ready and fill it up
```

### 55

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; enter greyvein; idle; press Back to town; enter briarwood; idle; press Back to town; look"
```

```text
Call 72 of 100, run 100 of 160, about 22.2 hours played
Dungeon cleared! The run is over: 62 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 62 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 58 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 66 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 66 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 62 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 62 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 63 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 59 kills in all.
THE WHOLE STRETCH: 10 runs of Greyvein Mine. 10 cleared. 4,366 gold, 620 XP and 152 items. Gained 128 Ore, 96 Cave Crabs, 22 Lenses, 10 Tools, 2 Fittings. Used 20 Stormglass, 10 Herbs, 10 Planks, 2 Steel. Workshops that ran dry or filled up: Sawmill (leaving you your Timber), Smelter (leaving you your Timber), Toolworks (out of Ingots), Fitter (out of Ingots), Kiln (leaving you your Timber).
Dungeon cleared! The run is over: 64 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 61 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 52 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 55 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 57 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 54 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 55 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 63 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 61 kills in all.
THE WHOLE STRETCH: 10 runs of The Briarwood. 10 cleared. 2,536 gold, 582 XP and 122 items. Gained 115 Briar Mushrooms, 88 Timber, 24 Bricks, 19 Planks, 16 Lenses, 14 Tools, 10 Fittings. Used 21 Ore, 16 Stormglass, 14 Peat, 10 Steel, 8 Herbs. Workshops that ran dry or filled up: Fitter (out of Ingots).
Millbrook | Digestive | 186403 gold | Character level 88 | 3 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill, Herbalist (!), Smelter, Toolworks, 2 Handcart, 6 Storehouse, Fitter (?), Kiln, Glassblower, 8 Crop Plot (+)
Bottom of the screen: Next: hand in your 21 finished jobs at the job board. Then Sledge and furs from Tobin (under Around town) opens the way to Frostfang Pass. Your Glassblower has what's needed. Clear some floors and it'll get made. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 245 Scrap, 92 Timber, 121 Ore, 59 Heartwood, 36 Planks, 148 Contraband, 1091 Cinderstone, 187 Tools, 382 Steel, 18 Fittings, 91 Peat, 77 Bricks, 642 Stormglass, 234 Fire Salt, 219 Briar Mushrooms, 3 Herbs, 96 Cave Crabs, 38 Lenses
BUTTONS: [1] Build B [2] Menu O
```

### 56

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "go Job board; press Hand in all; key Escape; enter briarwood; idle; press Back to town; go Workshop; press Around town; look"
```

```text
Call 73 of 100, run 110 of 160, about 22.4 hours played
Dungeon cleared! The run is over: 52 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 56 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 72 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 55 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 56 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 59 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 63 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 60 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 53 kills in all.
THE WHOLE STRETCH: 10 runs of The Briarwood. 10 cleared. 2,709 gold, 586 XP and 132 items. Gained 116 Briar Mushrooms, 85 Timber, 30 Bricks, 23 Planks, 16 Tools, 16 Fittings, 10 Lenses. Used 24 Ore, 20 Peat, 16 Steel, 12 Stormglass, 3 Herbs. Workshops that ran dry or filled up: Fitter (out of Ingots), Glassblower (out of Herbs).
Workshop | 192253 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 8 | Adventuring 2 | Around town 8 | Your cottage 3 | Built 22 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 177 Timber, 192253 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 59 Heartwood, 59 Planks, 192253 gold) | Build it | War drum | Beat it at the door of a late dungeon and the worst in there come to meet you. Gives the dungeons past the Bastion a Hard switch: monsters get as tough as ones a level above you (their own level, XP and loot stay the same), and they carry half again as many supplies and a quarter more gold. | 120 Steel, 20 Fittings, 40 Planks, 15000 gold (you have 366 Steel, 34 Fittings, 59 Planks, 192253 gold) | Build it | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 59 Heartwood, 59 Planks, 192253 gold) | Build it | Tavern kitchen | A proper kitchen, so ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 8 [3] Adventuring 2 [4] Around town 8* [5] Your cottage 3 [6] Built 22 [7] Build it (Fishing rod) [8] Build it (Footbridge over the brook) [9] Build it (War drum) [10] Build it (Pet house, bigger) [11] Build it (Tavern kitchen) [12] Build it (Sledge and furs) [13] Build it (Build the museum) [14] Build it (Drafting table)
```

### 57

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press Build it (War drum); press Build it (Sledge and furs); look; more"
```

```text
Call 74 of 100, run 110 of 160, about 22.4 hours played
... Hilde can keep two meals going at once and cook Smoked Eel, Cinder Chili and the Adventurer's Feast. | 40 Timber, 20 Ore, 10 Heartwood, 10 Planks, 1500 gold (you have 177 Timber, 97 Ore, 59 Heartwood, 59 Planks, 192253 gold) | Build it | Sledge and furs | A sledge for the climb, furs for the cold, and a lantern that doesn't freeze. | 400 Stormglass, 45 Lenses, 45 Bricks, 50000 gold (you have 630 Stormglass, 48 Lenses, 107 Bricks, 192253 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 177 Timber, 97 Ore, 245 Scrap, 192253 gold) | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 177 Timber, 59 Planks, 192253 gold) | Build it | ↓ After the fishing rod or the footbridge over the brook or the war drum or the pet house, bigger | Better reel | Bites come about a third faster. | Needs the fishing rod first. | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | Needs the footbridge over the brook first. | Challenge board | A board by the north road with three more ways to make a late dungeon harder: a dry run (no potions), lights out (you see 3 tiles) and a swarm (twice the monsters). Clearing one earns its boss trophy for the museum. | Needs the war drum first. | Pe
Workshop | 127253 gold | Leave Esc | Tobin's workshop. Pay him in supplies and he'll build things for your cottage, and for the town. | "Bring me the makings and I'll build it. Your cottage could do with some help, I'd say. I've seen it." | In town 5 | Adventuring 2 | Around town 6 | Your cottage 3 | Built 24 | Fishing rod | A rod, a line and a jar of worms. Walk into the pond in town to cast, and the catch comes in by itself. The Fisher by the pond keeps count. | 4 Timber, 100 gold (you have 177 Timber, 127253 gold) | Build it | Footbridge over the brook | Tobin bridges the brook east of your first field. The meadow on the far side is yours to build on. | 20 Heartwood, 12 Planks, 1500 gold (you have 59 Heartwood, 19 Planks, 127253 gold) | Build it | Pet house, bigger | Another room on the pet house, and a proper door. Room for 2. | 20 Heartwood, 10 Planks, 2000 gold (you have 59 Heartwood, 19 Planks, 127253 gold) | Build it | Tavern kitchen | A proper kitchen, so Hilde can keep two meals going at once and cook Smoked Eel, Cinder Chili and the Adventurer's Feast. | 40 Timber, 20 Ore, 10 Heartwood, 10 Planks, 1500 gold (you have 177 Timber, 97 Ore, 59 Heartwood, 19 Planks, 127253 gold) | Build it | Challenge board | A board by the north road with three more ways to make a late dungeon harder: a dry run (no potions), lights out (you see 3 tiles) and a swarm (twice the monsters).  ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 5 [3] Adventuring 2 [4] Around town 6* [5] Your cottage 3 [6] Built 24 [7] Build it (Fishing rod) [8] Build it (Footbridge over the brook) [9] Build it (Pet house, bigger) [10] Build it (Tavern kitchen) (greyed: Build it) [11] Build it (Build the museum) [12] Build it (Drafting table)
```

### 58

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; say War drum and sledge built. Frostfang is open: 50k gold finally spent on something I wanted.; enter frostfang; idle; press Back to town; look"
```

```text
Call 75 of 100, run 120 of 160, about 23.4 hours played
Noted.
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Dungeon cleared! The run is over: 1600 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 1613 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 1641 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 1703 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 1626 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 1692 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 1655 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 1587 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 1648 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 1504 kills in all.
THE WHOLE STRETCH: 10 runs of Frostfang Pass. 10 cleared. 16,720 gold, 237,565 XP (level 88 to 89) and 324 items. Gained 306 Rime, 51 Planks, 44 Fittings, 36 Bricks, 24 Tools. Used 127 Timber, 47 Ore, 44 Steel, 21 Peat. Workshops that ran dry or filled up: Sawmill (leaving you your Timber), Smelter (leaving you your Timber), Toolworks (out of Ingots), Fitter (out of Ingots), Kiln (leaving you your Peat), Glassblower (out of Herbs).
BANNER: New: A teacher at the Guild Hall - A mapmaker called Edda Quill has taken a room in the Guild Hall. She's looking for somebody who checks the corners.
Millbrook | Digestive | 143973 gold | Character level 89 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 2 Handcart, 6 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+)
Bottom of the screen: Next: hand in your 20 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to the Deepvault. You need a Icehouse to make Cold Stores, and you can afford one. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 245 Scrap, 50 Timber, 50 Ore, 59 Heartwood, 70 Planks, 148 Contraband, 1091 Cinderstone, 227 Tools, 202 Steel, 58 Fittings, 50 Peat, 98 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 306 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 59

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "go Job board; press Hand in all; key Escape; go The Showground; look; more"
```

```text
Call 76 of 100, run 120 of 160, about 23.4 hours played
...Clearing one earns its boss trophy for the museum. | 150 Steel, 30 Fittings, 20000 gold (you have 246 Steel, 14 Fittings, 127253 gold) | Build it | Build the museum | Puts up a small museum on the road out, past the market and brings a curator to fill it. Donate fish, junk, monster trophies, relics and heaps of supplies, and each wing you fill gives every run a small bonus. | 25 Timber, 20 Ore, 10 Scrap, 600 gold (you have 177 Timber, 97 Ore, 245 Scrap, 127253 gold) | Build it | Drafting table | Tobin draws up your field layouts. Save up to 3 as blueprints and he'll rebuild one for you: he takes down what doesn't fit (you get it all back) and puts up the rest, if you can pay. Also adds a Production tab to the build panel: what your fields make and use, and which buildings are stuck. | 20 Timber, 10 Planks, 800 gold (you have 177 Timber, 19 Planks, 127253 gold) | Build it | ↓ After the fishing rod or the footbridge over the brook or the pet house, bigger | Better reel | Bites come about a third faster. | Needs the fishing rod first. | Clear the hedgerow | Grubs out a gap in the hedge below your first field, and the field behind it opens up. | Needs the footbridge over the brook first. | Pet house, grand | An upstairs, a scratching post and a window seat. Room for 3. | Needs the pet house, bigger first. | ↓ After the better reel or the hedgerow or the pet house, grand | Tackle box | A second hook on the line. One fish in five comes in with a friend. | Needs the better reel first. | Spinning lure | Less junk on the hook, and rare fish bite half again as often. | Needs the better reel first. | Drain the bottom field | Digs drains through the boggy field in the far corner, past the gap in the east hedge. It's the last land south of town. | Needs the hedgerow first. | Pet hou
The Showground | 146705 gold | Leave Esc | Ambrose Pike's travelling show. He puts on what you did in the dungeons, only bigger, with you in it. You get whatever the crowd throws in. | Acts | Short versions | 32 | Goblin Chief | Full purse | 34 | Bandit Captain | New | 36 | Hollow Abbot | New | 38 | Heartrot | New | 44 | Fence | New | 54 | Forgemaster | New | 62 | Ashen Marshal | New | 72 | Mire Mother | New | 80 | Storm Warden | New | 87 | White Stag | New | Clear The Deepvault | Clear The Hollow Gate | The White Stag | Step into the ring | "Nobody's ever laid a hand on it. Plenty have laid down in front of it." | From Frostfang Pass · level 87, about your level | It never looks where it's going. | Pays 64 Rime and 720 gold. That's double, for the first win. A quarter more if nothing marked on the floor catches you. | You fight every act by hand: no Auto, no potions, no scrolls. You start with full Health and mana, and losing costs nothing. A purse fills back up over the next 30 floors you clear in any dungeon.
BUTTONS: [1] Leave Esc [2] Acts* [3] Short versions [4] 32 Goblin Chief Full purse [5] 34 Bandit Captain New [6] 36 Hollow Abbot New [7] 38 Heartrot New [8] 44 Fence New [9] 54 Forgemaster New [10] 62 Ashen Marshal New [11] 72 Mire Mother New [12] 80 Storm Warden New [13] 87 White Stag New* (greyed: Clear The Deepvault) (greyed: Clear The Hollow Gate) [14] Step into the ring
```

### 60

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; go Workshop; press Around town; look" | tr '|' '\n' | grep -A6 -i 'vault lift'
```

```text
Vault lift 
 A cage and a winch to get you down the Deepvault shaft, and back up. 
 450 Rime, 45 Cold Stores, 45 Fittings, 70000 gold (you have 306 Rime, 0 Cold Stores, 58 Fittings, 146 ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] In town 6 [3] Adventuring 2 [4] Around town 7* [5] Your cottage 3 [6] Built 24 [7] Build it (Fishing rod) [8] Build it (Footbridge over the brook) [9] Build it (Pet house, bigger) [10] Build it (Tavern kitchen) (greyed: Build it) [11] Build it (Challenge board) [12] Build it (Build the museum) [13] Build it (Drafting table)
```

### 61

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; build Icehouse next to Handcart 2; build Storehouse in front of Icehouse; press Build B; press Workshops; look" | tr '|' '\n' | grep -i -B3 -A3 'crab\|fish\|put up\|ice'
```

```text
Call 78 of 100, run 120 of 160, about 23.4 hours played
There's no free spot for a Icehouse there. The game says: Something already stands there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook 
 Digestive 
--
 Build B 
 Menu O 
 Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 2 Handcart, 6 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+)
Bottom of the screen: Next: equip the better gear in your cottage (5 pieces, at the gear stand). Then Vault lift from Tobin (under Around town) opens the way to the Deepvault. You need a Icehouse to make Cold Stores, and you can afford one. Press Build. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 245 Scrap, 50 Timber, 50 Ore, 59 Heartwood, 70 Planks, 148 Contraband, 1091 Cinderstone, 227 Tools, 202 Steel, 58 Fittings, 50 Peat, 98 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 306 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 62

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "build Icehouse next to Handcart; build Storehouse in front of Icehouse; go Icehouse; look"
```

```text
Call 79 of 100, run 120 of 160, about 23.4 hours played
There's no free spot for a Icehouse there. The game says: Something already stands there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Digestive | 146705 gold | Character level 90 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 2 Handcart, 6 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+)
Bottom of the screen: (same as before)
Supplies: 245 Scrap, 50 Timber, 50 Ore, 59 Heartwood, 70 Planks, 148 Contraband, 1091 Cinderstone, 227 Tools, 202 Steel, 58 Fittings, 50 Peat, 98 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 306 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 63

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "build Icehouse; build Handcart next to Icehouse; build Storehouse in front of Icehouse; go Icehouse; look"
```

```text
Call 80 of 100, run 120 of 160, about 23.4 hours played
You put up a Icehouse.
There's no free spot for a Handcart there. The game says: Something already stands there.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Digestive | 146705 gold | Character level 90 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 2 Handcart, 6 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?)
Bottom of the screen: Next: equip the better gear in your cottage (5 pieces, at the gear stand). Then Vault lift from Tobin (under Around town) opens the way to the Deepvault. It'll take about 210 more Rime, from Frostfang Pass. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 245 Scrap, 50 Timber, 50 Ore, 59 Heartwood, 60 Planks, 148 Contraband, 1091 Cinderstone, 227 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 286 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 64

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "move Icehouse next to Handcart 2; go Icehouse; look"; $P "move Icehouse next to Crop Plot 8; build Handcart next to Icehouse; go Icehouse; look"
```

```text
Call 81 of 100, run 120 of 160, about 23.4 hours played
There's nowhere to move the Icehouse to.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Digestive | 146705 gold | Character level 90 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 2 Handcart, 6 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?)
Bottom of the screen: (same as before)
Supplies: 245 Scrap, 50 Timber, 50 Ore, 59 Heartwood, 60 Planks, 148 Contraband, 1091 Cinderstone, 227 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 286 Rime
BUTTONS: [1] Build B [2] Menu O
Call 82 of 100, run 120 of 160, about 23.4 hours played
You moved the Icehouse. It costs nothing.
You put up a Handcart.
Icehouse | 146705 gold | Leave Esc | Waiting. It needs 2 Rime, 3 Fish to start a batch. | Each batch turns 2 Rime, 3 Fish into 2 Cold Stores, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Rime 0 of 6 · you have 286 | Put in 2 | Fill | Take back | Fish 0 of 9 · you have 0, from the town pond, or Crab Pots beside it | Put in 3 | Fill | Take back | Comes out | Cold Stores 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc [2] Put in 2 (Rime) [3] Fill (Rime) (greyed: Take back) (greyed: Put in 3) (greyed: Fill) (greyed: Take back) (greyed: Take) [4] Take what's ready and fill it up
```

### 65

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; build Crab Pot next to Icehouse; build Crab Pot next to Icehouse; build Storehouse in front of Icehouse; go Icehouse; look"
```

```text
Call 83 of 100, run 120 of 160, about 23.4 hours played
You can't build a Crab Pot yet. The Build menu says what you need from Tobin first.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Digestive | 146705 gold | Character level 90 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 3 Handcart, 6 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?)
Bottom of the screen: (same as before)
Supplies: 245 Scrap, 50 Timber, 50 Ore, 59 Heartwood, 42 Planks, 148 Contraband, 1091 Cinderstone, 221 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 286 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 66

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "go Workshop; press Around town; press Build it (Fishing rod); key Escape; build Crab Pot next to Icehouse; build Crab Pot next to Icehouse; build Storehouse in front of Icehouse; go Icehouse; press Fill (Rime); look"
```

```text
Call 84 of 100, run 120 of 160, about 23.4 hours played
You put up a Crab Pot.
There's no free spot for a Crab Pot there. The game says: Crab pots have to touch the pond.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
BANNER: New: Fishing - Walk into the pond by the tavern to cast. The Fisher has challenges once you've caught a few.
Millbrook | Digestive | 146605 gold | Character level 90 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 3 Handcart, 6 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?), Crab Pot
Bottom of the screen: (same as before)
Supplies: 241 Scrap, 40 Timber, 50 Ore, 59 Heartwood, 42 Planks, 148 Contraband, 1091 Cinderstone, 221 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 286 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 67

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "move Icehouse next to Crab Pot; face Crab Pot to Icehouse; go Icehouse; press Fill (Rime); look"
```

```text
Call 85 of 100, run 120 of 160, about 23.4 hours played
You moved the Icehouse. It costs nothing.
The Crab Pot doesn't face any way.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Digestive | 146605 gold | Character level 90 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 3 Handcart, 6 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?), Crab Pot
Bottom of the screen: (same as before)
Supplies: 241 Scrap, 40 Timber, 50 Ore, 59 Heartwood, 42 Planks, 148 Contraband, 1091 Cinderstone, 221 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 286 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 68

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "go Icehouse; press Fill (Rime); look"
```

```text
Call 86 of 100, run 120 of 160, about 23.4 hours played
Icehouse | 146605 gold | Leave Esc | Waiting. It needs 3 Fish more to start a batch. | Each batch turns 2 Rime, 3 Fish into 2 Cold Stores, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Rime 6 of 6 · you have 280 | Put in 2 | Fill | Take back | Fish 0 of 9 · you have 0, from the town pond, or Crab Pots beside it | Put in 3 | Fill | Take back | Comes out | Cold Stores 0 ready | Take | Take what's ready and fill it up | What it makes waits here until you take it. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Rime) (greyed: Put in 3) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

### 69

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; build Crab Pot next to Icehouse"; $P "build Storehouse in front of Icehouse"; $P "enter frostfang; idle; press Back to town; go Icehouse; look"
```

```text
Call 87 of 100, run 120 of 160, about 23.4 hours played
There's no free spot for a Crab Pot there. The game says: Crab pots have to touch the pond.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
Millbrook | Digestive | 146605 gold | Character level 90 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 3 Handcart, 6 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?), Crab Pot
Bottom of the screen: (same as before)
Supplies: 241 Scrap, 40 Timber, 50 Ore, 59 Heartwood, 42 Planks, 148 Contraband, 1091 Cinderstone, 221 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 280 Rime
BUTTONS: [1] Build B [2] Menu O
Call 88 of 100, run 120 of 160, about 23.4 hours played
You put up a Storehouse, and turned the Icehouse to face it.
Millbrook | Digestive | 146605 gold | Character level 90 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (!), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 3 Handcart, 7 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?), Crab Pot
Bottom of the screen: (same as before)
Supplies: 241 Scrap, 30 Timber, 50 Ore, 59 Heartwood, 38 Planks, 148 Contraband, 1091 Cinderstone, 221 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 280 Rime
BUTTONS: [1] Build B [2] Menu O
Call 89 of 100, run 130 of 160, about 24.5 hours played
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Dungeon cleared! The run is over: 1646 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 1607 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 1619 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 1649 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 1613 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 1660 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 1516 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 1582 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 1538 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 1664 kills in all.
THE WHOLE STRETCH: 10 runs of Frostfang Pass. 10 cleared. 16,311 gold, 221,487 XP (level 90 to 91) and 301 items. Gained 317 Rime. Workshops that ran dry or filled up: Sawmill (leaving you your Timber), Smelter (leaving you your Timber), Toolworks (out of Ingots), Fitter (out of Ingots), Kiln (leaving you your Peat), Glassblower (out of Herbs), Icehouse (out of Fish).
Icehouse | 162916 gold | Leave Esc | Waiting. It needs 3 Fish more to start a batch. | Each batch turns 2 Rime, 3 Fish into 2 Cold Stores, and takes about 5 floors of dungeon. It only works while you're in a dungeon. | Goes in | Rime 6 of 6 · you have 597 | Put in 2 | Fill | Take back | Fish 0 of 9 · you have 0, from the town pond, or Crab Pots beside it | Put in 3 | Fill | Take back | Comes out | Cold Stores 0 ready | Take | Take what's ready and fill it up | Each floor it passes what it makes to the Storehouse it faces. If you take the building down, everything in it comes back to you.
BUTTONS: [1] Leave Esc (greyed: Put in 2) (greyed: Fill) [2] Take back (Rime) (greyed: Put in 3) (greyed: Fill) (greyed: Take back) (greyed: Take) [3] Take what's ready and fill it up
```

### 70

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "key Escape; go Dungeons; look" | tail -c 1500
```

```text
ree floors of tunnels under the old mill. The Goblin Chief lives at the bottom and keeps sending goblins up for the flour. Start here. | The Briarwood | Set out | Levels 6-16, well under you, kills pay under 10% XP · 4 floors · cleared 105× · drops Timber (you have 30), and Briar Mushrooms for the tavern (you have 335) | Four floors of forest road that the bandits have decided is theirs now, wolves included. The Bandit Captain is at the far end, collecting tolls. | Greyvein Mine1 JOB HERE | Set out | Levels 16-26, well under you, kills pay under 10% XP · 5 floors · cleared 47× · drops Ore (you have 50), and Cave Crabs for the tavern (you have 96) | Five floors down an old copper mine in the hills. Somebody's been paying kobolds to dig it out again, and two floors down they broke into the catacombs of a buried abbey. The dead have been up ever since. | Thornwick Grove | Set out | Levels 26-37, well under you, kills pay under 10% XP · 12 floors · cleared 25× · dro ...("more" shows the rest)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways, 1 job here) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion) [9] checkbox (The Ashen Bastion) [10] Set out (Sallow Fen) [11] checkbox (Sallow Fen) [12] Set out (Galecrown Spire, 1 job here) [13] checkbox (Galecrown Spire, 1 job here) [14] Set out (Frostfang Pass) [15] checkbox (Frostfang Pass)
```

### 71

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press 15; press Set out (Frostfang Pass); idle; press Back to town; look"
```

```text
Call 91 of 100, run 130 of 160, about 24.5 hours played
No such button.
(Stopped there; any later actions in this call were skipped, but remarks are kept.)
(The panel looks the same as last turn.)
BUTTONS: [1] Leave Esc [2] Set out (The Goblin Warren) [3] Set out (The Briarwood) [4] Set out (Greyvein Mine, 1 job here) [5] Set out (Thornwick Grove) [6] Set out (The Underways, 1 job here) [7] Set out (Cinderdeep) [8] Set out (The Ashen Bastion) [9] checkbox (The Ashen Bastion) [10] Set out (Sallow Fen) [11] checkbox (Sallow Fen) [12] Set out (Galecrown Spire, 1 job here) [13] checkbox (Galecrown Spire, 1 job here) [14] Set out (Frostfang Pass, Hard) [15] checkbox (Frostfang Pass, Hard)*
```

### 72

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "press 14; idle; press Back to town; look"
```

```text
Call 92 of 100, run 140 of 160, about 25.5 hours played
(The dungeon list says: There are a lot of wolves up here. Each one is small, but they come in big packs, so bring something that hits a group.)
Dungeon cleared! The run is over: 1576 kills in all.
Repeat sends you straight back in (run 2). Dungeon cleared! The run is over: 1638 kills in all.
Repeat sends you straight back in (run 3). Dungeon cleared! The run is over: 1570 kills in all.
Repeat sends you straight back in (run 4). Dungeon cleared! The run is over: 1599 kills in all.
Repeat sends you straight back in (run 5). Dungeon cleared! The run is over: 1609 kills in all.
Repeat sends you straight back in (run 6). Dungeon cleared! The run is over: 1558 kills in all.
Repeat sends you straight back in (run 7). Dungeon cleared! The run is over: 1561 kills in all.
Repeat sends you straight back in (run 8). Dungeon cleared! The run is over: 1628 kills in all.
Repeat sends you straight back in (run 9). Dungeon cleared! The run is over: 1606 kills in all.
Repeat sends you straight back in (run 10). Dungeon cleared! The run is over: 1613 kills in all.
THE WHOLE STRETCH: 10 runs of Frostfang Pass. 10 cleared. 19,391 gold, 204,871 XP and 315 items. Gained 447 Rime. Workshops that ran dry or filled up: Sawmill (leaving you your Timber), Smelter (leaving you your Timber), Toolworks (out of Ingots), Fitter (out of Ingots), Kiln (leaving you your Peat), Glassblower (out of Herbs), Icehouse (out of Fish).
Millbrook | Digestive | 182307 gold | Character level 91 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 3 Handcart, 7 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?), Crab Pot
Bottom of the screen: Next: hand in your 20 finished jobs at the job board. Then Vault lift from Tobin (under Around town) opens the way to the Deepvault. It'll take about 61 more Fish, from the town pond, or Crab Pots beside it. · Walk into a building to go in, or into a person to talk. The dungeons are up the road out the top of town, and the Old Ridge is off the east road. The Showground is out west.
Supplies: 241 Scrap, 30 Timber, 50 Ore, 59 Heartwood, 38 Planks, 148 Contraband, 1091 Cinderstone, 221 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 96 Cave Crabs, 3 Lenses, 1044 Rime
BUTTONS: [1] Build B [2] Menu O
```

### 73

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "say Hard mode on Frostfang with a level-60-something Mason, Necromancer, Apothecary: 10 of 10 on Idle, same as normal, 447 Rime instead of 310. Hard never felt hard.; say Stuck at the end on Fish: one Crab Pot fitted by the pond and the Icehouse stayed out of Fish for 20 runs. The Icehouse text says Crab Pots beside it, but the pot is also tied to the pond, so where both go is a puzzle.; go Crab Pot; look"
```

```text
Call 93 of 100, run 140 of 160, about 25.5 hours played
Noted.
Noted.
Millbrook | Digestive | 182307 gold | Character level 91 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Crab Pot says: "You haul it up: 8 Fish and 2 Cave Crabs."
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 3 Handcart, 7 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?), Crab Pot
Bottom of the screen: (same as before)
Supplies: 241 Scrap, 30 Timber, 50 Ore, 59 Heartwood, 38 Planks, 148 Contraband, 1091 Cinderstone, 221 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 98 Cave Crabs, 3 Lenses, 1044 Rime, 8 Fish
BUTTONS: [1] Build B [2] Menu O
```

### 74

```text
P=/tmp/claude-0/s/535855875800/scratchpad/biscwt6/tools/petgamer/trials/f8-digestive/play; $P "remember Sitting 4: level 91, War drum + sledge built, Frostfang 10/10 (also Hard) on Necromancer/Mason/Apothecary. Next is Vault lift: needs 45 Cold Stores (Icehouse now by the pond with a Crab Pot), Rime 1044 and Fittings done. Pot only gave fish when I hauled it by hand; try a second pot or check it faces the Icehouse.; journal Took the Mason out by hand and liked how the Guard just piles up while you stand there, though with one button it was sleepy until Idle took over. Finally spent the gold on roads instead of staring at it. Hard mode did not feel hard, and nothing I poked this time broke.; look"
```

```text
Call 94 of 100, run 140 of 160, about 25.5 hours played
Written in your notebook.
Written in your journal.
Millbrook | Digestive | 182307 gold | Character level 91 | 4 talent points to spend at the Training hall | Build B | Menu O | Save slots
Crab Pot says: "You haul it up: 8 Fish and 2 Cave Crabs."
Places: Dungeons, Observatory, Graveyard, Chapterhouse, Guild Hall, Card den, Old oak, Market, Forge, Notice board, Job board (?), Training hall, The Showground, Workshop, Empty plinth, Your cottage, Town Hall (!), Tavern, The Old Ridge, Signpost, Pet house, The old well
People: Marla Tillwright, Agnes Wick, Pip, Widow Fenwick, Guard Captain, Tobin, Miller, Trader, Fisher, Pilgrim, Hooded Pyromancer, Grove Warden, Wandering Scholar, Wren, Brother Aldric, Orrin Gale, Ilse, Bram Oakes
Your buildings: Sawmill (?), Herbalist (!), Smelter (?), Toolworks (?), 3 Handcart, 7 Storehouse, Fitter (?), Kiln (?), Glassblower (?), 8 Crop Plot (+), Icehouse (?), Crab Pot
Bottom of the screen: (same as before)
Supplies: 241 Scrap, 30 Timber, 50 Ore, 59 Heartwood, 38 Planks, 148 Contraband, 1091 Cinderstone, 221 Tools, 202 Steel, 58 Fittings, 50 Peat, 88 Bricks, 230 Stormglass, 234 Fire Salt, 335 Briar Mushrooms, 98 Cave Crabs, 3 Lenses, 1044 Rime, 8 Fish
BUTTONS: [1] Build B [2] Menu O
```

## Report

**Digestive, fourth sitting: nothing broken this time.** 94 of 100 calls, 140 of 160 runs.

- **Where:** 25.5 hours (9.8 this sitting), level 91, no falls.
- **Classes:** Necromancer, Mason (new), Apothecary.
- **Dungeons:** Briarwood, Greyvein, Cinderdeep, Sallow Fen, Ashen Bastion, Galecrown, and Frostfang 10/10, then 10/10 on Hard.
- **Spent:** War drum, Frostfang sledge (50k gold), tavern, pet house, Enchanter's bench, ledger, Glassblower, a Hedgehog Hauberk. Bard stayed unbought: I had the 30k gold, but not the Relics, Pies or Vault clear.
- **Longest wait:** Lenses for the sledge (herbs by hand, then a Glassblower away from a Handcart).
- **Dried up:** Ingots, Herbs, Fish.
- **By hand:** Mason in Cinderdeep, two floors. Guard piles up nicely while standing, but at level 1 he has one button, so it's sleepy.

**Held up**
- The job board named who earned each job's XP. I didn't try the last-kill swap.
- Showground acts for uncleared dungeons stay locked.
- Hard paid more (447 Rime against about 310) as promised, though it never felt hard.

**Not bugs, but worth a look**
- Mason went 1 to 65 in a few Idle presses and job hand-ins.
- Frostfang fell on the first Idle press with no real area attacker.
- The Icehouse ran out of Fish for 20 runs until I hauled my one Crab Pot by hand. It may not have been feeding the Icehouse, or I placed it wrong. Unconfirmed.

Untested: Smith, Enchanter, pets, meals, settler effects. Next is the Vault lift, short only Cold Stores. Notebook and journal are written.

```text
{"success":true,"message":"Report delivered to your caller."}
```
