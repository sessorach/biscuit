# What Taunts do when enemies follow the designer's rule

Two fights so far. The first is below, and [the second](#the-second-fight-halfway-over-the-ford) is where the Taunt really had something to do.

A trial of the running brief (`--brief`), and the first of up to four Taunt fights. December 26, 2026. Set up before anybody played:

- **The question:** a Taunted enemy goes for its Taunter, all else equal, but isn't forced. How often does it still go for somebody else, and why?
- **What the designer expects:** a player who Taunts an enemy generally ends up being attacked by it.
- **What we count:** every attack by a Taunted enemy: who at, how far the Taunter was, and the GM's reason.
- **The setup:** [the ford](../balance/ford.json), the same Level 3 party as [set A](../balance/party/A), and the same decks as the first ford fight (seed 1). Ignoring a Taunt gives Bad Luck once, as it's written.
- **What's different from that first fight:** the GM follows the designer's rule on Taunts and only sees how hurt people look, and everybody plays from the brief.

## What happened

The party won in round 7 with nobody Down. [Replay](ford-1.html), [log and remarks](fights/ford-1).

- **All 14 attacks by Taunted enemies went at Browndog, the Taunter.** In the first ford fight, where the GM was free to choose, 8 of 9 went past her.
- **The Taunt probably wasn't why.** The GM said 12 of the 14 would have picked her anyway. She was next to the axes and the worst hurt the archers could see, because Beornhard was behind his own Wall of Shadows.
  > GM, round 4: "Ashleigh at 6,6 is ... softer, but Browndog is the worst hurt he can see, so without the Taunt he would still pick Browndog."
- **The one clear change:** round 6, when Fen would have backed off and shot somebody else.
- **By the odds, ignoring it still paid.** Leaving distance out, attacking Ashleigh with Bad Luck was worth more average Health than attacking Browndog in 13 of the 14, and with Bad Luck twice in 9. The GM's rule holds a Taunt together, more than the penalty does.
- **So this doesn't settle double Bad Luck.** Nobody ignored the Taunt.
- **Going last cost Browndog's party.** Beornhard went from 10 Health to 1 before the Taunt landed.

## What went wrong

- **The brief crashed on Beornhard's turns from round 3 (the host's bug, now fixed).** He played from the GM's descriptions and threw three Lances at Hatch, who was already Down. The evening took about 94 minutes. It hasn't been played with since the fix.
- **Beornhard shot through his own shadow wall** in rounds 4 to 6 without Heavy Cover's Bad Luck twice. Read off the map by eye. The round 5 shot Downed Mudge, so that one's doubtful.
- **He undercounted Raise Spirits** in rounds 1 and 2. Both attacks hit anyway.
- **The Gainsay example in the prompts was wrong.** It answers a weapon attack on him, not a Spell. Corrected, and it never came up.
- **Tokens:** about 6.9 million by the same estimate, using the sizes the Biscuits really finished at. No saving shown. See [TESTING.md](../TESTING.md).

## Before the next one

- Put somebody soft in plain sight and in easy reach of a Taunted enemy.
- Show the GM what armor and weapons people have. It had to ask.
- Ask the designer: does Frightened end when whoever caused it is Down? It stayed on Browndog after Vesper dropped. The Taunted rule says it does end.
- The other three fights haven't been approved.

## The second fight: halfway over the ford

December 26, 2026. [Replay](ford-2.html), [log and remarks](fights/ford-2), [encounter](ford-open.json), [prompts](prompts/ford-2).

**What changed from the first:** the party starts strung out in open water with Ashleigh nearest the enemy, the GM's brief shows what everybody's wearing, and Frightened ends when its source is Down. The seed is 3, not 1. It was picked from the turn order alone, so that Browndog wouldn't go last.

- **All 12 attacks by Taunted enemies went at Browndog, and for 9 the GM wanted somebody else:** Ashleigh 8 times, Beornhard once. Browndog lost 4 Health to them.
- **Before the Taunt,** Reed, Vesper and Fen all attacked Ashleigh, who lost 7. Afterwards nobody did.
- **Nobody took the Bad Luck,** so double Bad Luck is still untested.
  > GM: "With bows and range 8 magic, 'too far' never happens."
- **By the odds, Ashleigh wasn't worth it.** Heroic Inspiration gave her Protected 6, so attacks on her averaged about 0. Only Hatch gave something up (1.7 against Beornhard, 0 against Browndog).
- **More Bad Luck can mean slightly more damage.** Against Dodge 14 an archer nearly always hits, and each extra card can still add an Extra Success. Fen at Ashleigh in round 5: 0.17 with Bad Luck once, 0.24 with it twice. Tiny, but it's the wrong way round.
- **Too easy** for the party, says the GM. Won in round 5, nobody Down.
- **Cost:** about 4 million tokens by the same sums as before, and 9 and a half minutes.

**Slips**

- Sable's player put one hit on Reed twice (4 Health too much). Browndog's player typed a Fire mace as Physical on four hits (1 Health too little each).
- The host told the GM that softest means the lightest armor first. The designer's rule is the worst hurt first. Ashleigh was both, so no target changed.
- The host's prompt said Light Cover isn't Luck. It is, once, against Parry and Dodge. The GM moved archers for clear lines and never used it. Both are fixed in [test-gm.md](../prompts/test-gm.md).
- In the first fight, Beornhard's level 2 War Magic was dealt as 12. By the sheet it's 10.

**Next:** open ground is settled well enough. [The testbed](../testbed/README.md) has places where a Taunted enemy has a reason not to come.
