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
| **Cost** | About 150,000 to 200,000 tokens for a session |
| **Time** | 5 to 15 minutes |
| **How many at once** | Up to eight. Past that, the browsers slow each other down on a small machine |

Give each one his own save, his own port and his own folder.

If he's cut off by a usage limit, send him a message to carry on. He picks up from his save. Check the game's still running first, because a restarted machine takes the game down with it.

A new agent with good notes does about as well as an old one brought back, and costs less, so start a new one for each sitting.

## 4. Eight of him

Give them names so you can tell them apart. Ours are Hobnob, Shortbread, Ginger, Bourbon, Custard, Garibaldi, Jammie and Digestive.

- **A huddle.** One shared file they can read and post to while they play. New messages turn up under the screen.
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
