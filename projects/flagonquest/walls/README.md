# Wall of Ice and Wall of Fire

**In short:** Ice is worth whatever the map makes it: far more than its price in a corridor, and nothing in [an open field](#the-third-fight-the-same-thing-in-an-open-field), where a straight line ended up as the enemy's cover. [Boxing one enemy in](#the-fourth-fight-the-open-field-again-remembering-last-time) worked in the same field. Fire did about what it was priced for. Replays: [the corridor](ice.html), [the field](open.html), [the field again](open-again.html).

Two fights, December 26, 2026, following [TESTING.md](../TESTING.md). This part was written before anybody played.

- **The question:** what are the two walls worth in a real fight? The simulator can't play either of them, so both prices are judgment calls.
- **What the designer expects:** Wall of Fire (Level 4, 8 XP) was priced on 3 attacks a fight, hitting 38% of the time. Wall of Ice (Level 3, 6 XP) was priced on blocked attacks and detours, with one hit from a Level 3 enemy breaking a space.
- **What we count:** for Fire, every attack the wall makes, who on, and the Health it takes. For Ice, the AP enemies spend breaking it or going round, and the turns where somebody couldn't attack because of it. For both, how often it got in the party's own way, and what the same 2 AP would've done as an attack.
- **The setup:** [both ends of the corridor](../testbed/encounters/crypt.json). It's three meters wide, so one wall can shut it. The same Level 3 party as before, except that Beornhard gives up Wall of Shadows, Warmage's Reserves and one of his two small War Magics (4 + 6 + 4 XP) for the two walls (6 + 8). Two fights with different decks.
- **What's different from the standard rules:** the players say a plan, hear each other's, and speak once more before the fight. The table makes the walls' and the statues' attacks. Rulings on what a wall blocks are in [rulings.md](../table/rulings.md), because the cards don't say.

**Changed after the first fight, before the second.** In the first, Oatcake picked Ice to shut the corridor ("fire only burns, ice stops them") and kept Fire to throw at one enemy, where it made a single attack. Playing the same thing again would mostly tell us about Ice twice. So in the second Beornhard has Wall of Fire and no Wall of Ice, with his second small War Magic back (4 of the 6 XP). Now we'd see what Fire does when it's the only wall there is.

## What happened

| | Fight 1: both walls | Fight 2: only Fire |
|---|---|---|
| Result | Won in round 7, Sable Down | Won in round 5, nobody Down |
| Wall of Ice | 3 layers across the corridor, round 1. The three behind it had 8 turns before it broke and made no attacks. 4 hacks, 8 AP | Didn't have it |
| Wall of Fire | Around Tobble, round 2: 1 attack, 1 hit, 3 Health | 3 deep across the corridor, round 1: 4 attacks, 2 hits, 6 Health |
| Player turns with nobody to attack because of the wall | 3, all in round 3 | About 3, in rounds 4 and 5 |

### Wall of Ice (Level 3, 6 XP)

- **It bought three rounds of four against two.** By the odds, those 8 attacks were worth roughly 9 Health if the two fighters had gone for Browndog, up to about 15 on softer people. It was priced at about 6.
- **It delays attacks, it doesn't cancel them.** Those three still had to be fought, so don't read the 9 to 15 as Health saved.
- **One hit from Knock broke a space,** as the notes expected. Crane's 7 damage took two. Making it three layers deep is what made it last.
- **It shut the party out as well.** Sable, Ashleigh and Beornhard all named round 3 or the ice as their dullest part.
- **This was its best map.** Nine spaces shut a corridor three wide, three times over. In the open, people walk round it. Don't change the price on this alone.

### Wall of Fire (Level 4, 8 XP)

- **The pricing guess holds up.** It assumed 3 attacks a fight at 38%. We saw 1 and 4, and those five had a 37% chance to hit on average (3 did hit). By the odds that's 0.7 and 4.8 Health for the casting. One War Magic for the same AP is worth 2 to 3.6 on one enemy.
- **It didn't stop a single attack.** Lisk ran through all three layers and stabbed Beornhard the same turn. Crane coughed over it every round.
- **It put them off all the same.** After Lisk, nobody chose to go through. Knock stepped out of it "because he saw what the fire did to Lisk", and Crane "will not walk into it".
- **It helped the enemy with the range.** Crane sat behind it, and Browndog and Beornhard had no way to get at him in rounds 4 and 5.
- **Depth counts.** Each space attacks separately, so three deep was three attacks on Lisk. Somebody the wall lands on can walk off on their own turn with nothing more to pay than the spaces they cross. Knock stood in it for a round and got one attack.

### For the designer

- **Neither card says what gets through.** Can you see, shoot, cast or shout through ice? Is fire any cover? Browndog's player had to ask about shouting, and Sable's guessed wrong about fire. Our answers are in [rulings.md](../table/rulings.md).
- **Ice wants a test in the open** before anybody touches its price.

## Did they act like people?

- **The planning round worked as a plan and not as an argument.** All four said nearly the same thing the first time. In fight 1 Oatcake talked the others out of Fire: "fire only burns, ice stops them walking, seeing and casting".
- **They read the map too well.** They called out safe squares by number before anybody had moved.
- **The GM was too obedient again.** It says a real one would have let Crane ignore the Taunt and finish Beornhard.
- **They sat on spare AP.** In round 3 of the Ice fight Sable was hurt, had two potions, and ended her turn with 3 AP.

## What was played wrong

- **The brutes and the priest never got their Protected in fight 2,** 1 a turn each. That made them softer, mostly Tobble and Knock. The table does it now.
- **Protected and Necrotic should cancel.** On Browndog they didn't in fight 2, which saved her 2 Health. The table does it now.
- **Sable took Bad Luck twice for shooting through fire** in round 5 of fight 2, because our prompt still said any conjured wall is Heavy Cover. Both shots hit anyway. The prompt's fixed.
- **Fight 1, round 6:** Crane was one Good Luck short against Sable, and Lisk's Parting Shot was flipped late.
- **Not checked:** the players' own Luck beyond Harried. The table's fixes have only been played by the test bot.

**Cost:** about 21 minutes for the two, and roughly 11 to 12 million tokens, worked out from final sizes and number of calls.

**Can't be separated:** the two fights had different decks and different spells, so don't compare who won, or how fast.

# The third fight: the same thing in an open field

Asked for by the designer after the first two. Written before anybody played.

- **The question:** what's Wall of Ice worth when there's room to walk round it?
- **What changes:** only the map. It's [the same five enemies](open.json) in the same places, the same character sheets as fight 1 (both walls) and the same decks. The field is 13 meters across and one casting covers 9 spaces, so it can't be shut. There are no statues.
- **What else is different:** the table now does the brutes' Protected and lets Necrotic cancel it, which it didn't in fight 1.
- **What we count:** enemy turns with no attack because of the ice, AP spent hacking or going round, and player turns with nobody to attack. In the corridor that was 8 turns, 8 AP and 3 turns.

## What happened

Stopped after round 9 with the enemies ahead. Prior, Tobble and Lisk were Down, Knock had 1 Health and Crane was unhurt. Sable, Browndog and Beornhard were Down. [Round by round](open.html).

| | Corridor | Open field |
|---|---|---|
| Cast | Round 1, three layers, on three enemies | Round 2, one straight line of 9, against Crane only |
| Enemy turns with no attack because of it | 8 | 0 |
| What it cost them | 8 AP of hacking | One extra move, once |
| Afterwards | Broken through in round 3 | Crane's cover until the end |

- **It stopped nothing.** Crane walked round the north end and attacked on his next turn: "the gap is one walk away".
- **Then it worked for him.** He'd "worked out that it works both ways". From round 4 he finished every turn behind it: a move out, an attack, a move back, for the full 4 AP. From rounds 3 to 9 he took off 34 Health and put somebody Down four times. Nobody tried to hurt him all fight.
- **Browndog's, Sable's and Beornhard's players and the GM all brought it up.** Annoying: "Crane popping out, shooting and hiding". Arrows couldn't reach him on their own turns, and we couldn't find a rule for waiting till somebody steps out.
- **The better idea never happened.** Oatcake planned to box Crane in, "8 squares around him", and everybody agreed. In round 1 two enemies were lined up for the big War Magic, so he took that. By round 2 he'd changed his mind and drew a line. Crane's 7 damage only does 2 to ice, so one layer would cost him 4 AP to break. That's a whole turn for 2 AP. Not tried.
- **Don't blame the ice for the loss.** Sable went Down twice in round 1, before it was cast. Out in the open, four of the five enemies got at her that round.
- **Fire did fine and got unlucky:** 7 attacks at an average 33% to hit, and 1 hit, which finished Lisk. Over the three fights it's made 1, 4 and 7 attacks, against the 3 it was priced on. The brutes just stood in it, because they were Taunted by somebody next to it.

## Did they act like people?

- **They dropped a plan they'd all agreed on,** and nobody asked what happened to it. A table would have.
- **Nobody went after Crane.** For six rounds they talked about him and hit whoever was closest. A person would have sent somebody round the ice, or at least stood out of his line. Two of them named that themselves.
- **The GM was cleverer than before,** because the prompt now asks it to use the place. It said a friendly one would have let Crane "get cocky and stay out".

## What was played wrong

- **Two potions worked through Necrotic,** in rounds 5 and 6, so Browndog and Sable each got up when they shouldn't have. The party did better than it should have. Figroll spotted it. The table does Necrotic now.
- **`keep` refused a card** after the deck had been shuffled. Fixed.
- **Not checked:** the players' own Luck beyond Harried.

**Cost:** 16 minutes and roughly 8 million tokens, worked out the same way.

# The fourth fight: the open field again, remembering last time

Asked for by the designer: give them a quick rundown of how it went, a bit of foresight and a slight push to work together and stick to their plans, and see how the fight changes. Written before anybody played.

- **What changes:** only the players' [notebooks](notebook-again/Beornhard.md), which now have a page on last time and end with "agree who does what in the first two rounds, and then really do it". It says what happened, and not what to do about it.
- **What stays:** the same field, enemies, sheets and starting decks. The GM isn't told anything about last time.
- **What else is different:** Necrotic now eats potions, which it didn't last time. That makes it a bit harder on the party.
- **What we count:** whether they do what they planned, whether anybody goes after Crane, his attacks and the Health they take, who goes Down, and what the ice stops.

## What happened

Better, and still not a win. Stopped after round 9 with Tobble, Prior, Knock and Lisk Down and Crane on 11 of 14. Sable, Browndog and Beornhard were Down, and Ashleigh was unhurt. [Round by round](open-again.html).

| | Last time | Remembering |
|---|---|---|
| Enemies Down at the end | 3 of 5 | 4 of 5 |
| Times somebody in the party went Down | 8 | 4 |
| Health the party lost to attacks | 69 | 43 |
| Health the enemies lost | 61 | 77 |
| Crane's turns with no attack because of the ice | 0 | 2 |
| Health Crane took off from round 3 on | 34 | 27 |
| Health Crane lost | 0 | 3 |

- **They argued, settled it and stuck to it.** Three of them wanted Crane dead first. Oatcake wanted the box. Snap: "NO ice box. It hides Crane from my arrows too and we lost to ice last time." On the second go two people swapped sides past each other, and the GM had to ask Oatcake what he was actually doing. Then he boxed Crane in with Sable lying Down next to him, "as agreed".
- **The box worked.** Eight spaces for 2 AP in round 1. Crane broke one space over rounds 2 and 3 and attacked nobody. He attacked for about 4.5 Health a turn after that, so it held up about 9. The GM only hacked once a turn. Twice a turn would have got him out in one, so call it 4.5 to 9 against a price of about 6.
- **The plan ended when the ice did.** They'd agreed what to do if the box failed ("everyone on Crane"), and nobody did it. Instead they agreed to stay 8 m away until Knock was Down. He moves up to 5 m first, so 8 m was never far enough.
- **Stepping in, attacking and stepping out isn't only about cover.** He did it from the hole in rounds 4 and 5, and across open ground from round 6. He put Browndog, Sable and Beornhard Down in rounds 7, 8 and 9. It was the main complaint again, from the GM and all four players.
- **Fire:** 9 attacks, 4 hits, 10 Health. It caught four enemies at once when it was cast. Over four fights it's made 1, 4, 7 and 9, against the 3 it was priced on. The last two were out in the open, with enemies Taunted into standing in it.

## Did they act like people?

- **More than before:** the argument, lending each other Kings, calling out Crane's range, and dropping Prior because he kept getting Tobble back up.
- **Nobody charged Crane, again.** Everybody complained about him for six rounds.
- **They kept to the plan a bit too well.** A person would probably have poured a potion into Sable before building the box. Oatcake said so himself.
- **They miscounted his reach** and never worked out why "8 m away" kept failing.

## What was played wrong

- **Ashleigh cleared Sable's Necrotic while she was Down,** by shouting at her. The GM ruled a moment later that she couldn't, but it stood, and the potion worked because of it.
- **Tobble was one Good Luck short** on his round 1 hit on Sable. He hit anyway.
- **Not checked:** the players' own Luck beyond Harried.

**Can't be separated:** remembering, the nudge and plain luck. It's one fight each way. Sable went Down once in round 1 and not twice, which helped too. Potions not working through Necrotic pushed the other way.

**Cost:** 16 minutes and roughly 9 million tokens, worked out the same way.
