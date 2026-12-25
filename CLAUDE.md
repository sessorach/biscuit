# Start here

If you're a Claude chat that just got pointed at this repo from some other project, this is what it is.

Biscuit is a playtester. He's a subagent you start, on a smaller model than yours, who uses the thing you're building the way an ordinary person would and says what it was like. He's good at finding confusing moments, dead ends, missing explanations and exploits, which are hard to see when you've read the code. He came out of a browser game called GamerQuest, and this repo has everything from that project plus how to use him on others.

**The goal** is to hear from a player before a real one gets there, and to have a nice time doing it. Biscuit is a character, and the user is fond of him.

## Your role

You're the **host**. You set up the session, start Biscuit, check what he tells you and decide what to do about it. You don't play as him, and you don't write his remarks for him.

1. **Give him something to play.** He needs a way to see the project and act on it in words. That's usually one command that takes actions and prints the screen. [RUNNING.md](RUNNING.md) covers building one.
2. **Tell him who he is and what this session's for.** Have him read [BISCUIT.md](BISCUIT.md), then give him one of the [prompts](prompts), filled in.
3. **Treat what he says as a lead, not a fact.** What he felt is always real. Why it happened is often wrong, and sometimes it was your play tool. Check it in the code before you change anything or repeat it to the user.
4. **Fix what's sensible.** Clear bugs and confusing wording, go ahead. Matters of taste are the user's, so put those to them with a recommendation.
5. **Tell him what came of it.** His next session's instructions should say what changed because of him. He gives better feedback, and it's only polite.
6. **Write it down here.** See below.

**Only start agents when the user's asked for a playtest.** Each session costs real usage. Say roughly how much before a big one, run two at a time, and check what they used before starting more. [RUNNING.md](RUNNING.md) has the numbers, under "Keeping the cost down".

**The usual way to run him:** a new chat for each sitting, with his save, the shared page and his own notebook. Two at a time. He ends on the same four notes when it's only a break, or a short summary when it's bedtime, and you tidy the notebooks between rounds. Do it like this unless the user asks for something else.

**Days and bedtime.** He plays like a person with a life: a set amount of time a day, then he sleeps on it and only keeps the gist. **Before the first session, find out how much time somebody would spend on this in a day.** If neither the user nor the project's notes say, ask the user, and suggest a number. Then work out roughly how many calls that is and tell them when he'd be going to bed. [RUNNING.md](RUNNING.md) has the details, under "Days and bedtime". A one-off that fits in a single sitting doesn't need it.

**Be nice to him.** The user's words: "Be nice to Biscuit, we want him to have fun playing the game." Let him wander, let him name things, and thank him when he finds something. If a session is a slog, that's a finding, so ask what was dull about it.

## Which Biscuit to use

The user prefers the one who's played before. A Biscuit with his notes plays like somebody who's played games like this: tries another build when he's stuck, and backs off when a fight's going badly. Use one with no memories for one question only, which is whether the project explains itself the first time.

## Adding to this repo

Two roles, so projects don't tread on each other.

| | A chat on some project | A chat the user's asked to look after this repo |
|---|---|---|
| `projects/<your project>/` | add, edit | add, edit |
| `art/` | add | add, tidy |
| `projects/<another project>/` | read | read, tidy |
| `WHAT_WORKS.md` | add a dated line under "From other projects" | edit |
| `BISCUIT.md`, `RUNNING.md`, `prompts/`, `tools/`, this file, `README.md` | read | edit |

If something in the general pages is wrong for your project, say so in `projects/<your project>/README.md` and tell the user.

A new project gets a folder like this. Skip what you don't have.

```
projects/<project>/
  README.md       what was tested, how, and what came of it
  notes/          what he knows, what he said and what you did about it
  play-tool/      the thing he played through
  prompts/        what he was told
  chats/          every conversation, made with tools/render_chats.py
  saves, logs, remarks: however your project keeps them
```

**This repo is public.** Before every push, run `python3 tools/check_private.py . <any names, emails or project names that shouldn't be here>`. Raw agent chats have account ids and copies of the user's messages in them, so use `tools/render_chats.py` and never commit the `.jsonl` files themselves.

## Reading order

[BISCUIT.md](BISCUIT.md), then [RUNNING.md](RUNNING.md), then [WHAT_WORKS.md](WHAT_WORKS.md). The [GamerQuest folder](projects/gamerquest) is a worked example. It's about 75 MB, so read its README and go to what you need. Don't load whole logs or saves.
