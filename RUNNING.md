# Running a session

For the host, meaning the Claude chat doing the work on the project. Biscuit doesn't need to read this.

## 1. Something to play

Biscuit is an agent with a shell, so he plays through one command. Ours looks like this:

```bash
play "go tavern; press 2; say That's a lot of soup."
```

It does the actions in order, then prints the screen as text with numbers on the buttons. Behind it is a real browser on the real page, held open by a small server, so he gets the same buttons, prices and wording a player would. [harness.cjs](projects/gamerquest/play-tool/harness.cjs) is the GamerQuest one. It's grown a lot of game-specific parts, so copy the idea more than the file.

What it needs, whatever the project:

- **`look`, `press <number>`, `type <text>`** and a way to go places. That covers most websites and apps.
- **Several actions in one call.** Calls are what cost you, so let him chain them. If one fails, skip the rest and say which.
- **`say <remark>`**, written straight to a file with the time and where he was. This is most of the value.
- **`remember <note>` and `journal <entry>`** for his next session. He has no memory otherwise.
- **A limit on calls,** and a count on every screen ("Call 31 of 60"), so he can pace himself.
- **A copy of the project from when the session started,** so you can keep changing things while he plays.
- **Saves after every call.** Sessions get cut off by usage limits, and the machine can restart. Ours have picked up again every time.
- **Labels on everything.** If two buttons say the same thing, tell him which is which. If the screen shows a picture, say what it's of.

Play a few calls through it yourself before he does. A bad tool gives you a session about the tool.

For something that isn't a screen (rules, a board game, an API, a document), the same shape works: one command that takes a move and prints what happened. A rulebook only needs a file for him to read and something to keep his remarks in.

## 2. His instructions

Start from a page in [prompts/](prompts) and fill in the blanks. A good one has:

1. Who he is: read `BISCUIT.md` once, then use only the play command.
2. What changed since last time, and what came of what he said.
3. Two or three things to look at. More than about four and he does each one badly.
4. How many calls and runs he's got.
5. What to put in the report, and how long it can be. 250 to 300 words is plenty.
6. Room to wander.

**Put it in a file** and have his first message say to read that file and do what it says.

## 3. Starting him

| | |
|---|---|
| **Kind of agent** | A general-purpose one with a shell, in the background |
| **Size of model** | The middle size. The smallest one is cheaper and fine for "is this confusing?", but it doesn't change its mind when it's stuck |
| **Calls** | 45 to 75 for a one-off with a few questions, 90 for a full session |
| **Cost** | About 5 to 9 million tokens for a full session started fresh, and up to 14 million carried on from an old chat. Nearly all of it is rereading. See "Keeping the cost down" |
| **Time** | 5 to 15 minutes |
| **How many at once** | Two, then see what they used. A small machine can manage eight, but your user's allowance might not |

Give each one his own save, his own port and his own folder.

If he's cut off by a usage limit, start a new one on the same save. Sending the old one a message works too, but it loads his whole chat again. Check the game's still running first, because a restarted machine takes the game down with it.

### Keeping the cost down

**He rereads his whole chat every time he makes a move.** So the cost is roughly how long his chat is times how many calls he makes, and it's far more than the token count on his report, which is only about how long the chat got.

We found this out the hard way. Eight of them, two sittings on the same day:

| | Started fresh | Carried on from an old chat |
|---|---|---|
| Chat size at the start | 54,000 each | 166,000 to 235,000 each |
| Calls, all eight | 577 | 428 |
| Average reread per call | 122,000 | 219,000 |
| Total reread | 70 million | 94 million |

The second one used half of the user's five hours in about 15 minutes.

Then we tried it the way below, with two of the same eight. Next to the same two in the sitting before:

| Garibaldi and Shortbread | Carried on | New chat |
|---|---|---|
| Calls | 100 | 97 |
| Average per call | 253,000 | 99,000 |
| Total reread | 24.8 million | 9.4 million |

That's about 60% less for the same amount of playing. The next two only had one job, and used 5.4 million between them in 65 calls. What we do now:

1. **Start a new agent for each sitting.** His save and his notebook carry over, and a new one with good notes does about as well. Don't bring an old one back to play. One short question at the end, like a winner's idea, is fine.
2. **Run two at a time,** not eight.
3. **Check what they used before starting more.** `python3 tools/usage.py <the folder with their .jsonl files>` adds it up. Tell the user the number and let them decide.
4. **Only send him where an opinion matters:** is it fun, is it confusing, where did he get stuck. If a script can answer it, like balance or whether a puzzle can be solved, use a script.
5. **Run the session from a short chat of your own.** You reread yours too, every time a report comes in. Wait until they're all back and go through them together. Start a new chat for a new round, and leave it a note.

### What a fresh one brings with him

It's a new chat, not a new player. Think of somebody picking a game back up after a month.

- **His save.**
- **The shared page:** who he is, how he plays, and what he's learned about how the project works.
- **His own notebook:** where he'd got to, his plan, and what he's worked out.
- **This round's instructions,** including what came of what he reported.

What he loses is every old screen and button press, which is most of the bulk and mostly out of date. Anything he didn't write down is gone too, so:

1. **Every sitting ends with the same four notes:** where I am, what I'm doing next, what I've learned, and what I tried that didn't work. The last one stops him trying the same trick twice. Tell him to do it with a few calls to spare.
2. **Tidy the notebooks between rounds.** Move anything useful to everybody onto the shared page, and cut plans that are finished. Aim for a page each. Keep the full versions with that sitting's logs before you cut anything.

Keep his screens short as well. Anything you print once gets paid for on every call after it.

### Days and bedtime

A real person does a few hours, goes to bed, and comes back tomorrow half remembering what they were up to. Biscuit does the same, whether it's a game or anything else you've got him using like a person would. It keeps his notes short, and it tests whether the important parts of a project stick.

**1. Get the daily allotment.** How long would somebody spend on this in a day? Ask the user if you don't know, with a suggestion. Some starting points:

| What it is | A day |
|---|---|
| A long game, played over a week | 3 hours |
| A phone game, or something you check on | 10 to 20 minutes, maybe twice |
| A tool for work | the length of the task, once or twice |
| A website or a form | one visit, so no bedtime |

The first one is what the user picked for GamerQuest. The others are guesses, so check them.

**2. Work out when bedtime is.** If your tool keeps a clock, have it tell him when it's late. If it doesn't, run one sitting, estimate how long a person would've taken over it, and divide by his calls. A 3 hour day at 2 minutes a call is about 90 calls. Tell the user your estimate, and correct it as you go. Check that the clock counts everything, too: reading, menus and puzzles all take a person time.

**3. At bedtime he sums up.** Under 150 words, replacing his whole notebook: the gist of how it works, roughly what he was doing, and the one or two things that stuck. No prices, numbers or long lists of names. Either he writes it before he stops, or you cut his notebook down to that yourself. Keep the full one where he can't see it.

**4. Running out of calls isn't bedtime.** If a chat ends partway through a day, he keeps his proper notes and carries on.

**5. Compare the two afterwards.** This is the useful part.

- **What did he keep?** Those are the highlights. If they aren't the ones the project's built around, that's a finding.
- **What did he drop that he needed?** See how long he took to pick it up again, and whether the screen helped him or he had to work it out.
- **What did he remember wrong?** Something in the project probably gave him that idea.

The shared page is separate. An experienced Biscuit still has it after he sleeps, because he knows how that kind of thing works. One who's never seen the project doesn't get it at all.

GamerQuest's tool does this with `EVENING=3` and `bed <summary>`.

## 4. Eight of him

Give them names so you can tell them apart. Ours are Hobnob, Shortbread, Ginger, Bourbon, Custard, Garibaldi, Jammie and Digestive.

- **A huddle.** One shared file they all post to while they play. Keep every word of it, because it's the best reading in here, but don't have them read it back. Each one only skims what's new since they last looked: three short lines every ten calls, with competition entries first.
- **Different angles.** Offer a list and let them sort out who's doing what. They'll argue about it for a minute, and then stick to it.
- **A corner each.** From about the third sitting, give each one a part of the project to try to break, on top of their usual style.
- **A competition.** Whoever finds the most broken thing wins, and you check every claim yourself. Ours win an idea in the game's backlog, in their own words, with the host's notes on it. If a whole round goes by with nothing really broken, everybody gets one.
- **Tell them what happened to last round's finds,** including the claims that didn't hold up.

## 5. Afterwards

1. **Read the remarks as well as the report.** The report is what he remembers. The remarks are what happened.
2. **Sort them.** Fix, think about, watch, nothing, or the tool's fault. [FEEDBACK.md](projects/gamerquest/notes/FEEDBACK.md) is how we do it: what he said, in his words, and what came of it.
3. **Check before you fix.** Reproduce it in the code or with a script. About one in eight things he reported was the play tool.
4. **Fix, test, and tell the user** the good parts. They like the funny lines.
5. **Put his drawings in `art/`.**
6. **File it here,** in `projects/<project>/`: his notes, the remarks, and the chat through `tools/render_chats.py`. Run `tools/check_private.py` and then push.
7. **Update what he knows** for next time, and thank him in it.
