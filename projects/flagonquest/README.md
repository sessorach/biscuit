# FlagonQuest

A tabletop roleplaying game played with a deck of cards. It has a website with a character builder and the rulebook on it. The game's at [sessorach/flagonquest](https://github.com/sessorach/flagonquest).

| | What | What came of it |
|---|---|---|
| **December 25, 2026** | Four of him, new to it, each picked a kind of player and made a character for the same party | Four characters, one of them against the rules without knowing it. Waiting for the designer to go through |

## Read these first

- **[The party](notes/THE_PARTY.md):** who they made, and how the GM judged them
- **[What they said, sorted](notes/FEEDBACK.md)**
- **[The huddle](HUDDLE.md):** them working out who's who

Their characters are in [games/](games), one folder each: the report, the remarks, the log of every screen, and `browser.json`, which has the character in it. [chats/](chats) has every conversation. The names this time are Jaffa, Oatcake, Figroll and Snap.

## How it was run

[build-a-party.md](prompts/build-a-party.md) is what they were told. [play-tool/](play-tool) is what they played through: a real browser page each, printed as text with a number on everything you can press.

```bash
play-tool/copy_site.sh <flagonquest repo> <site copy>
CALLS=55 play-tool/start.sh <site copy> <games folder> Jaffa Oatcake
play-tool/play.sh Jaffa "go builder" "press 19 x2"
```

**What it cost:** 35 to 49 calls each and 21.8 million tokens for all four, in about four minutes.

**For next time:**

- They were started from inside the game's repo, so its `CLAUDE.md` came along with them. Start a new one somewhere that doesn't happen.
- Show where every `find` landed, not only the last one in a call.
- All four at once was right for this, because they had to talk to each other.
