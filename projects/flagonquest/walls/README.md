# Wall of Ice and Wall of Fire

**In short:** Ice did far more than its price in this corridor, and Fire did about what it was priced for. [Replay of the Ice fight](ice.html).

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
