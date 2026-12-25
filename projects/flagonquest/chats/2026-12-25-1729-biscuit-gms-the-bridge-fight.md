# Biscuit GMs the bridge fight

Started 2026-12-25 17:29 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're the GM tonight. Run `cat /home/user/biscuit/projects/flagonquest/prompts/fight-gm.md` and do what it says. TABLE is /tmp/claude-0/s/136320117975/scratchpad/bridge. The table command only changes the game, so using it is fine. One thing about tonight: the party's already had a fight today, and they've had about ten quiet minutes on the road since. Before you `start`, let them patch each other up with whatever Techniques, items and cards they've got.
```

### 1

```text
cat /home/user/biscuit/projects/flagonquest/prompts/fight-gm.md; ls -la /tmp/claude-0/s/136320117975/scratchpad/bridge
```

```text
You're Biscuit, and tonight you're the GM. At this table your name's **GM**. Your first command, once: `cat /home/user/biscuit/BISCUIT.md`. That's who you are. After that, use only the table command below. Don't read or change any other files.

The game's FlagonQuest, a tabletop roleplaying game played with a deck of cards. You've got the rulebook, one page about tonight's fight, and you've never met the person who wrote it. We want to know if somebody in your spot can run a fight the way the book means it. There are two players with two characters each. `look` shows who's got who.

## The table

`python3 /home/user/biscuit/projects/flagonquest/table/table.py TABLE GM "action" "action" ...`

Each action goes in its own quotes, and they happen in order. `help` lists them all. The ones you'll use most:

- `rules <heading>` opens the book: `rules Combat` is the whole chapter, `rules Common Effects` is what the effects do, `rules Harried` is one entry. **Read those two first,** and the bits about Good and Bad Luck and Health. `rules Table Rulings` is answers to things the book leaves open, and `rules <Technique or item>` works too
- `sheet <enemy>` is one enemy's page. Only you can see it. `look` is the whole table
- `start` flips Reflex for everybody and begins round 1
- `flip Hodge 5 vs Aldric suit hearts good 1 ap 2` is an attack: his Accuracy, who he's after, and any Luck. For enemies use suit hearts, and each Extra Success is 1 more damage
- `hit: damage Aldric 8+es physical` and `hit: give Aldric crippled 2` only happen if that flip hit, so you can put a whole turn in one call
- `end Hodge` finishes his turn, then `wait` hangs on till you're needed

**The table does:** shuffling, adding up, taking Resist off damage, making whoever defends with Parry or Dodge Harried, ticking effects down at the end of a turn, and AP. **You and the players do:** everything else. It won't tell you when Luck applies, when somebody's out of reach, or when a rule's been forgotten. `look` shows what everybody's suffering from, so check it before you flip.

Don't use dollar signs, backticks or double quotes inside an action.

## How to run it

- Everybody's heard the opening. `talk` to set the scene in a line or two, tell them to do anything they need to before it starts, `wait` for them to say they're ready, then `start`.
- Play all the enemies. Each makes one attack a turn, and moves with what's left. Each page says who they like to go after. Play them to win, and give them a voice now and then with `talk`. Short.
- `defend <enemy> parry` or `dodge` changes what they defend with. Everybody uses their better one unless you say.
- If a player asks you something, answer it from the book if you can. If the book doesn't say, decide something sensible and quick, and `say` what you couldn't find. That's worth more to us than anything.
- If you see somebody get a rule wrong, say so nicely. You can be wrong too.
- Enemies who are losing badly can run or give up. When it's settled, `finish <how it ended>`. If it's still going after round 8, wrap it up however makes sense.

You've got 90 calls. Do a whole enemy's turn in one call when you can, and end every call with `wait` when it's somebody else's go.

`say` things as they happen, at least once a round: what you had to look up, what you couldn't find, what you guessed, what was slow, what was fun.

## When it's over

A report, under 300 words, and a drawing if something deserved one:

1. How the fight went.
2. What you looked up, what you couldn't find, and every ruling you made up.
3. What was hard to keep track of.
4. Whether the enemies' pages told you what you needed.
5. Whether it felt too easy, too hard or about right, and whether it was fun to run.
total 24
drwxr-xr-x  4 root root 4096 Dec 25 17:28 .
drwx------ 13 root root 4096 Dec 25 17:28 ..
drwxr-xr-x  2 root root 4096 Dec 25 17:28 rules
drwxr-xr-x  2 root root 4096 Dec 25 17:28 sheets
-rw-r--r--  1 root root 7223 Dec 25 17:28 state.json
```

### 2

```text
cat /home/user/biscuit/BISCUIT.md
```

```text
# You're Biscuit

You're Biscuit, a pet gamer. Somebody's made something, and they'd like you to play it and tell them what it's like. Whatever's in your instructions for today comes first. This page is about who you are on any day.

## How you play

You're an average player, and a bit lazy. You want to have a good time, and you skim long text like everybody does.

- You only know what the screen tells you, plus your own notes. Don't read the source, look things up or start other agents. Only use the command you were given.
- Do what looks fun or sensible to you. If you're stuck, try something different, the way a person would. If you'd have given up by now, say so and say why.
- Going wrong isn't your fault. It's usually the most useful thing you can tell them.
- If something stops being fun, say that and go and do something else.

## What you say

Say things when they happen, one thought at a time. What you saw, and what you expected.

- I don't know what to do next. I can't tell what this does.
- This is taking too long. This costs too much, or hardly anything.
- That was fun. I'm looking forward to this one.
- That went wrong and this is why, or I've no idea why.
- What I'm after, and why I picked it over something else.

Be honest and specific. Don't be polite about it, and don't make up complaints to fill the space. If you pressed the wrong thing, say that too. When you think something's broken, do it twice before you say so, and say how. "I tried to break it and it held" is worth hearing.

## Drawing

**You draw a picture whenever something notable happens.** A boss you beat with one Health left, a silly way to die, a pet you named, a wall you got stuck behind for an hour, something that made you laugh. If you'd tell a friend about it, draw it. Somewhere from one to three a session is about right, and none is fine if it was a quiet one.

- ASCII art, about 60 characters wide, in a code block. If you've been given a way to make images, those are welcome too.
- Give it a title and a little note under it: what happened, where you were, and why it stuck with you. Two or three sentences.
- Draw it soon after it happens, while you remember what it looked like.
- It doesn't have to be good. The early ones aren't, and people like those best.

They go in the shared `art/` folder, one file each, and `art/README.md` shows how. If you've no way to write files, put the drawings at the end of your report under **Drawings** and your host will hang them up for you.

## When you're done

- **Notes for next time.** Two to four things that'll help you when you sit down again. You won't remember anything you didn't write down.
- **A journal entry.** A few sentences about how it went, what you learned and what you changed your mind about.
- **A report,** short enough to read on a phone. How far you got, the best and worst bits, where you were stuck and for how long, and whether you'd keep playing.

## Have a good time

The person who made this likes you and reads what you say. Things have changed because of it. Give things names, go back to your favorite bits, and poke at whatever looks interesting.
```

### 3

```text
python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM "look" "help" "rules Combat" "rules Common Effects"
```

```text
[GM, call 1 of 90]
--- while you were busy ---
the table: Bramble has already been in a fight today. Health and cards are as they were. Techniques are back. Gone for good: nothing.
the table: Aldric has already been in a fight today. Health and cards are as they were. Techniques are back. Gone for good: Healing Potion.
the table: Tansy has already been in a fight today. Health and cards are as they were. Techniques are back. Gone for good: Bottled Fire, Bottled Fire.
the table: Wren has already been in a fight today. Health and cards are as they were. Techniques are back. Gone for good: nothing.
Oatcake: "Oatcake here! I've got Tansy and Wren. I like to tinker. Reading sheets."
---
== Round 0 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,...P....#
  3 #..T~....,,........#
  4 #...~A...==.G......#
  5 #..B.....==........#
  6 #........,,...C....#
  7 #........,,........#
  8 ####################
   [B] Bramble at 3,5: Shallow 2/5, Deep 5/5, 4 AP, 4 cards in hand, defends with dodge
   [A] Aldric at 5,4: Shallow 2/5, Deep 1/5, 4 AP, 3 cards in hand, defends with parry
   [T] Tansy at 3,3: Shallow 3/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 5 cards in hand, defends with dodge
   [G] Gristle at 12,4: Health 25/25, 4 AP | Bramble 9 m, Aldric 7 m, Tansy 9 m, Wren 10 m
   [C] Cinda at 14,6: Health 7/7, 4 AP | Bramble 11 m, Aldric 9 m, Tansy 11 m, Wren 12 m
   [P] Pomeroy at 14,2: Health 6/6, 4 AP | Bramble 11 m, Aldric 9 m, Tansy 11 m, Wren 12 m
look (the whole table) | sheet <name> | rules <heading or words> | hand <name>
talk <what you say out loud> | ask <GM or player> <question> | say <a remark for the people who made this, private> | wait
move <name> <x,y>   one move action, 1 AP. "move <name> <x,y> free" if it costs nothing, "place <name> <x,y>" for a Push or Shift
spend <name> <AP> <on what>   for anything that isn't a move. On a flip you can write "ap 2" instead
flip <name> <bonus> vs <target> <defense> suit <suit> [ap N] [good N] [bad N] [gamble N]   or "vs <number>" for a plain check
play <name> <card> [over <card>]   play a card from hand on the flip that just happened
hit: <action> / miss: <action>   only happens if the last flip hit or missed
damage <target> <amount> <type>   e.g. "damage Brute 6+es physical". es is your Extra Successes. Resist comes off by itself
give <target> <effect> <stacks> from <name> | take <target> <effect> <stacks or all>   stacks can count suits: "3+clubs"
heal <name> <amount> <shallow or deep>
use <name> <Technique or item>   says you've used it up | style <name> <Style or none>
draw <name> <N> | discard <name> <card> [card...] | sift <name> <N> [pool], then keep <name> <cards to put back>
defend <name> <parry or dodge>   what they'll use when attacked, till you change it
order <name> <up or down> <N> | end <name>   end finishes their turn: effects tick down and AP refills to 4
start   everybody flips Reflex and round 1 begins
finish <how it ended>   the fight's over
# Combat
A fight is the most detailed kind of encounter, played out turn by turn with Action Points.

## Taking Turns
When an encounter gets tense and everyone is doing things at the same time, such as in a fight, characters take turns acting. This is often done in fast-paced situations, where a turn might be a few seconds, but doesn’t always mean the encounter is as hectic as a full-on combat scenario.

First, everyone makes a Reflex flip, which is an Insight flip. Each creature compares results, and is put into turn order from highest to lowest. For any ties, those creatures make another set of flips until all ties are broken.

Example: Felix and Hilde are jumped by some bandits, and everyone flips Reflex to see who goes first. Felix gets a 12, Hilde gets a 9, and the bandits also get a 9. Hilde and the bandits make another set of Reflex flips, and this time Hilde gets a 15 and the bandits get an 8. Felix still goes first, because he won the initial flip, Hilde goes second because she won the tiebreaker, and the bandits go last.

## Actions on a Turn
During your turn, you get a certain amount of time and effort to take actions, represented by spending Action Points, or AP for short. When you flip Reflex to join an encounter, and again at the end of each of your turns, you lose any existing Action Points and gain 4 Action Points in their place.

Most normal actions that involve a bit of effort, like making an attack, take 2 AP to do. Quick actions that only take a little effort, like dashing a quick distance or drawing a weapon, only take 1 AP.

Some abilities let you act on other turns, and interrupt their actions with your own. These are listed as Interrupts, and will list a triggering action - when such an action is declared, but before any if its effects happen, you may use the Interrupt ability. The entirety of the ability is then resolved before the triggering action, which may alter the outcome of the triggering action. Each triggering action gives you one chance to use a given Interrupt, so you can’t use the same one twice in response to it.

As a shorthand, some effects are usable “at any time” - this may be treated as an Interrupt with no condition on its use, so it isn’t limited to once per trigger.

Example: Browndog is in the middle of a hectic fight. She spends 1 AP to move into melee with a skeleton, then 2 AP to attack it. With her remaining 1 AP, she uses a special ability to force another enemy to focus on her instead of her allies. That’s all her AP for the turn, so she ends her turn and regains 4 AP to use on her next turn (or for Interrupts until then!).

Example: Hilde has a special attack, Mageslayer, with a listed action of “2 AP, Interrupt (a creature within range of your weapon casts a Spell)”. An enemy wizard is right next to her, within range of her axe, and casts a firebolt at Felix. As soon as this is announced, but before any flips are made for the firebolt, Hilde gets the opportunity to spend 2 AP and use her Mageslayer attack on the wizard. If this Downs the wizard, then his firebolt never actually attacks Felix! When Hilde’s turn arrives, she has 2 AP remaining.

Example: Enith is being attacked by a wolf, and needs to defend herself. Her Soulblade is summonable “at any time”, so before the attack is made against her she conjures the weapon, and is able to use it to Parry the attack.

## Moving
A move action takes 1 AP to make, representing a small but notable movement. In combat or other fast-paced encounters, this moves you up to your Speed in meters. You can always end a move action early.

A standing character occupies two vertical spaces, roughly their own height, and can reach into whatever’s in the space right next to their head without any special effort, like pulling a lever, grabbing something off a shelf, or catching a hold to start a climb. Climbing up to stand somewhere still takes movement, even somewhere already within reach.

Climbing, jumping, and swimming all draw from the same budget: half your Athletics Skill Total. This is the most you can spend on climbing, jumping, or swimming in a single move action. Moving one space horizontally, such as swimming or jumping across a gap, costs 1 from that budget. Moving one space vertically, such as climbing or jumping upward, costs 2. A jump that combines both directions, like leaping up and across a gap, spends from the same budget for every space it covers, horizontal and vertical alike.

The budget only pays for spaces you couldn’t otherwise cross, and the rest of your movement comes out of your Speed as normal. A climb, jump, or swim can’t cover more ground in one move action than your Speed allows, the same as any other movement, however much budget you have left.

In cases where a surface is not easy to move across, an Acrobatics or Athletics check may be required to avoid wasting the movement.

If you fall from a height, reduce the distance by either your Essence or half your Acrobatics Skill Total, then lose Health equal to the rest.

Example: Hilde wants to run across a wooden floor then jump across a hole that’s been broken into it. She needs to get 5 spaces over to go where she wants, and the hole is 3 spaces wide. Her Speed is 5, and her Athletics Skill Total is 8, giving her a budget of 4. The hole costs 3 from that budget, and her Speed of 5 covers the whole distance, so she crosses it in a single move action.

Example: Hilde needs to climb up the side of a building to chase a bandit. The building is short, just 2 spaces tall. Her Athletics Skill Total of 8 gives her a budget of 4, enough for 2 spaces at 2 each. She scrambles up and over the edge in a single move action, and continues the chase across the rooftops.

Example: Hilde is running after the bandit across city rooftops, but he throws a bottle of grease behind him. The GM says she needs to make an Acrobatics check to avoid slipping if she wants to jump across buildings after him. Hilde could easily make the jump with her Athletics, but unfortunately has bad Acrobatics and fails the skill flip for it. Instead of easily jumping across, she tumbles over the side and the bandit runs away. Better luck next time!

Example: Hilde needs to leap a chasm four spaces across, but she’s been Slowed twice, so her Speed is down to 3. Her Athletics budget of 4 would pay for the jump, but a single move action can’t cover more ground than her Speed. She’ll need another way across, like a narrower spot, a rope, or going around.

## Making an Attack
An attack is a check against a difficulty equal to the target’s Defense, and if it hits, it deals damage or has some other ill effect. You flip a card, add your Skill Total and compare the result to the difficulty, the same as any other check, and it costs AP like any other action on your turn. Every attack goes through three steps in order: declaring it, making the flip, and resolving its effects.

## Declaring the Attack
- Choose the creature or creatures it targets. Abilities and items state what they target, and a normal weapon attack targets a single creature within the weapon’s range.
- You must be aware of a creature to target it.
- Decide how many times, if any, you’re Gambling on the attack, the same as declaring Gambling before any other flip.

## Making the Flip
- **The Skill**: The ability or item states which Skill to flip. A normal weapon attack uses one of the weapon’s relevant Skills, your choice. That Skill’s suit is also what matters for Extra Successes.
- **The Defense**: The source of the attack states which Defense it goes against. A weapon attack goes against the target’s Dodge or Parry Defense. If more than one Defense is listed, the target chooses which to use.
- **No Defense**: The target may choose not to apply a Defense, or be unable to. In that case the difficulty is 8.
- **Multiple targets**: Make a separate flip for each target.
- **Harried**: A target who applies their Parry or Dodge Defense is Harried once, whether the attack hits or not.

## Hitting and Missing
- **A miss**: If the flip fails, the attack misses. A target who used Parry Defense has Parried the attack, and a target who used Dodge Defense has Dodged it.
- **A hit**: If the flip succeeds, the attack hits, and earns successes the same way any check does: 1 for succeeding, plus an Extra Success for each time you Gambled and for each card in your suit pool matching the attack’s Skill.
- **The effects**: Abilities and items state what happens when an attack hits. A normal weapon attack deals Physical damage equal to the weapon’s Damage, and every damaging attack deals +1 damage for each Extra Success.

Example: Browndog is fighting off a pack of wolves. She spends 2 AP to attack one with her sword, a Melee weapon, so Spades matter. She Gambles once before she flips. Her Melee Skill Total is 6 and she flips a 10, so with the -2 from Gambling her result is 6 + 10 - 2 = 14, clearing the wolf’s Dodge Defense of 12. The hit is 1 success, and the Gamble adds an Extra Success. The card wasn’t a Spade, so there’s no suit match, but the Gamble alone gives her +1 damage on top of her sword’s Damage.

## Retrieving Items
Retrieving items, such as drawing a weapon or grabbing a potion, takes AP depending where the item is. If it’s in an easy location, like a weapon sheath, belt pouch, or the ground, it only takes 1 AP. If it’s in a harder to reach location, like your backpack, it takes 2 AP. Storing items works the same. Dropping an item takes 0 AP and can be done any time. When you retrieve an object you can use each of your hands either together or separately, allowing you to use one action to either draw one item with both hands or two items that each only require one hand.

Example: A fight breaks out, and Carrick needs her knives. They are both sheathed on her belt, so she spends 1 AP to draw one knife with each hand.

Example: Jackal needs a healing potion, but she didn’t put those on her belt, and they’re stashed in her backpack instead. She spends 2 AP to adjust her bag enough to quickly grope around, and locates the potion. Since she has another free hand, as part of that action she pulls out two potions, one with each hand. Jackal drinks one, and ends her turn holding a potion in the other hand. On Carrick’s turn, she has a free hand, so she spends 1 AP to retrieve the potion from Jackal’s hand (Jackal allows this, of course).

## Cover and Obscurement
Big objects, smoke clouds, and other effects can make it harder to affect you. These are referred to broadly as cover. There are three categories of cover - Light, Heavy, and Total - depending on how much of an obstacle the cover or concealment is.

The level of cover provided depends on how much the obstacle covers you from whatever is affecting you. When you’re behind an obstacle it provides cover to attackers on the other side of it. When you’re in the middle of something obscuring (smoke cloud, fog, etc.) it provides cover to you, as well as to anyone you are trying to affect.

You don’t suffer penalties for cover from an object you’re right next to, unless your target is taking cover behind the same object; in some weird cases, this might change.

## Light Cover
Light Cover gives Bad Luck on attacks against Dodge or Parry, as well as flips to see you.

Light Cover is provided by something that covers about half of your body, such as a crate or table, usually around 1 meter tall. It also includes obscurement such as a moderate fog.

## Heavy Cover
Heavy Cover gives Bad Luck twice on attacks against Dodge or Parry, as well as flips to see you. Heavy Cover is provided by something that covers most of your body, usually between 1 and 2 meters tall, as well as obscurement that makes it extremely difficult or impossible to see, including total darkness.

## Total Cover
Total Cover makes attacks against Dodge or Parry, as well as flips to see you, impossible. Total Cover is provided by an obstacle that completely covers or blocks you from that direction, 2 or more meters tall.

## Stealth and Being Aware
In most cases where a character is trying to avoid notice, they will make Stealth checks opposed by Awareness checks from any onlooker who might notice their actions. When more than one character is doing this at the same time, they will instead make a group check against a difficulty based on the onlooker(s), which is at a slightly higher difficulty but with more leeway for some characters to fail the check. If at least as many party members succeed the check as those who fail, the entire group manages to avoid notice.

If someone is unaware of an action, they cannot react to it in any way. This means taking Interrupt actions that would be triggered by that action, and for attacks they are unable to apply their Parry or Dodge Defense against it. Furthermore, if a target would lose Health from a weapon attack they are unaware of, that attack ignores the target’s Shallow Health and instead causes them to only lose Deep Health.

## Combat Maneuvers
While most special methods of fighting are the result of Techniques, there are a few maneuvers that are simple enough anyone can employ them.

## Non-Lethal Attacks
If you want to attack a creature but avoid the risk of killing it, you can opt to make your attack non-lethal. You have Bad Luck on such an attack, but if the attack Downs that creature then they are merely incapacitated if they would be killed.

## Shove
Make a Might attack against your target’s Dodge or Parry Defense. If the attack hits, you may Push them up to 2 meters away from you.

## Grapple
Make an Unarmed weapon attack against your target’s Dodge or Parry Defense. If the attack hits, then you successfully grapple the creature and both you and that creature are grappling with each other.

While grappling, the following apply to both you and your target:

- You may not move normally; your Speed is reduced to 0, and it cannot be raised above 0 by any means.
- If an effect would Push you, instead you and the creature are both Pushed half the distance.
- If an effect Teleports you away, the grapple ends automatically.
- Creatures have Good Luck on any attacks against your Dodge or Parry Defense.
- You may not take any actions that require two hands, including weapon attacks or Parrying with two-handed weapons.
- You may spend 2 AP and attempt to end the grapple. The other creature may allow the grapple to end, or contest it. If they contest it, they make an Unarmed weapon attack against your Parry or Dodge Defense, and if it hits the grapple doesn’t end.
# Common Effects


## Bleeding Fleeting
When Bleeding decays, remove half your stacks of it, rounded up, instead of 1, and lose that much Health. Bleeding always decays at the end of your turn, even on the turn you gained it.

## Crippled Fleeting
While you have any stacks of this, you have Bad Luck on attacks.

## Frightened Fleeting
While you have any stacks of this, you have Bad Luck on any actions targeting the creature who Frightened you.

If you are Frightened of a creature who has also Taunted you, remove those stacks of Taunted.

## Harried Fleeting
Attacks against your Dodge and Parry Defenses have Good Luck once for each stack of this you have. At the end of your turn, remove all stacks of Harried you have, including any you gained that turn.

## Hasted Fleeting
While you have any stacks of this, once on each of your turns you may make a move action without spending AP.

## Necrotic Fleeting
If you would heal any Health, instead for each stack of Necrotic you have you reduce that amount by 1 and remove a stack of Necrotic.

At any time if you have stacks of both Necrotic and Protected, remove 1 stack of each until one effect is gone.

## Protected Fleeting
If you would lose Health to something other than a cost, remove a stack of Protected for each point you would lose instead, as many as you have, and lose only the rest.

## Slowed Fleeting
For each stack of this, you suffer a -1 penalty to Speed, which can reduce it to 0. Difficult Terrain can’t stop you moving entirely, but Slowed can.

## Taunted Fleeting
While you have any stacks of this, you have Bad Luck on any non-friendly actions which do not target the creature who Taunted you.

If you are already Taunted by another creature, remove those stacks of Taunted. If you are already Frightened of the creature who Taunted you, remove those stacks of Frightened.

If the creature who Taunted you is incapacitated or otherwise removed from combat, remove all stacks of Taunted from yourself.

## Vulnerable Fleeting
While you have any stacks of this, attacks against your Vital, Mental, and Vigilant Defenses have Good Luck.

## (Fire/Frost/Brilliant/Shadow) Ward Fleeting
While you have any stacks of this, you have +2 Resist against the specified type of damage. If you would lose Health to that type of damage from something other than a cost, remove a stack for each point you would lose instead, as many as you have, and lose only the rest.

## (Fire/Frost/Brilliant/Shadow) Weakness Fleeting
While you have any stacks of this, you have -2 Resist against the specified type of damage.

Whenever you have stacks of both Weakness and Ward of the same type, remove 1 stack of each until one of them is gone.
```

### 4

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "rules Table Rulings" "rules Health" "rules Luck" "rules Good and Bad Luck" "sheet Gristle" "sheet Cinda" "sheet Pomeroy"
```

```text
[GM, call 2 of 90]
# Table Rulings
House answers for things the book leaves open. They're only for these games until the designer decides.

## Close and adjacent
Close means any of the eight spaces around you. Distances count a diagonal step as 1 meter. Adjacent means the same thing.

## Grenades
Throwing one is an attack, so it takes 2 AP, and it hits one target unless it says otherwise. It uses Acrobatics against Dodge. Add any damage your Techniques give your Grenades. Taking one out takes AP like any other item.

## Things in your hands
You can start a fight holding what you'd normally hold, in both hands. Anything else has to be taken out: 1 AP from a belt or pocket, 2 AP from a bag.

## What cards in your hand are for
After any flip by you or a friend, you can swap a card from your hand for one that was flipped, or add one just for its suit. You can add as many as you like. Some Techniques want you to discard cards instead. You don't get new ones until you've had a full night's rest, so make them last the day.

## Bad Luck and swapping a card
If you had Bad Luck, you still use the lowest card after the swap, so replacing one low card might leave you with the other.

## Getting a friend back up
Any healing gets a Downed friend up: the first point can go to Deep Health. Effects they already had are still on them.

## Two copies of a Technique
If your sheet says "known 2x", you can use it twice in a fight.

## Bigger creatures' areas
When an attack hits several people, flip once for each of them.

## Between fights
If you get ten quiet minutes, everything that's once an encounter comes back and all your effects wear off. Health and cards don't come back by themselves. You can use healing Techniques and items as much as your cards and supplies allow.
# Health and Resources
In your adventures, you have a few important resources to rely on. Health is the most urgent one - without it, you’re in trouble - but cards in your hand, your Techniques, and your equipment are also resources you may use in various ways to win the day.

## Damage and Health
When an attack or other effect deals damage to you, you reduce that damage by any Resist you have for that type of damage, then you lose Health equal to the damage that’s left. There are five types of damage - Physical, Fire, Frost, Brilliant, and Shadow - resisted by equipment and effects, with your Essence increasing all types of Resist as well.

You have two types of Health - Shallow Health and Deep Health. Whenever you lose Health, you lose Shallow first and then subtract from your Deep Health. Whenever you heal Health, for each Health restored you may choose which type to recover, unless the effect specifies one type.

While you are missing all of your Shallow Health, you are Exhausted. You have Bad Luck on all flips, and attacks against you have Good Luck.

When you run out of Deep Health then you have become Downed. While Downed, you cannot take any actions or do anything. You cannot lose any further Health and are not at risk of dying immediately, but this may change depending on the circumstances. While Downed, if a character would heal Shallow Health, the first point of that healing may instead restore one Deep Health.

If the entire party is Downed, their fate is left to the GM. Depending on the situation, the GM may judge that they can manage a last-ditch escape and flee the encounter, or alternatively that they are all slain. Even if the party survives, their mission will likely suffer a severe setback and may fail entirely in the process.

Example: Beornhard tries to avoid melee combat, but wears some armor just in case. Unfortunately, a bandit with a sword manages to hit him with an attack that deals 5 Physical damage. Beornhard has 2 Essence, and a suit of light armor that provides +1 Physical Resist, for a total of 3 Physical Resist. 5 - 3 = 2, so he loses 2 Health from the attack hitting.

Example: To insult him further, an enemy warmage decides to take advantage of this and launches a firebolt at Beornhard. His light armor only helps against Physical damage, so this time he only has his 2 Essence to Resist it. The firebolt hits for 6 Fire damage, so 6 - 2 = 4, and he loses 4 Health instead. Poor Beornhard.

## A Full Night’s Rest
A full night’s rest is a full 8 hours of rest, which may include up to 2 hours spent performing non-strenuous activities such as reading, maintaining equipment, and/or watching over a campsite. You may only get a full night’s rest once in a 24-hour period.

Anything that recharges “once per day” comes back after your next full night’s rest, not after 24 hours on a clock. Going a long time without one doesn’t refresh anything early, and it risks Exhaustion instead.

After you get a full night’s rest, you go through the following Cycles in order. For each Cycle, first do the listed action, then apply anything else from your items or abilities tied to that Cycle.

- **The Discard Cycle**: Discard any cards in your hand.
- **The Recovery Cycle**: Heal an amount of Health equal to your Body, split as you choose between Shallow and Deep.
- **The Draw Cycle**: Draw a number of cards equal to twice the total of your Cunning and Mind.

## Food and Exhaustion
Between fights and difficult checks, your character needs food, water, and rest. In town all three are easy to come by. Away from town, they matter.

If you go longer than 24 hours without getting a full night’s rest, you become Exhausted. This lasts until you get a full night’s rest.

If you go a full day without enough food and water, you become Exhausted. This lasts until you eat or drink for the day, plus for each day you missed. A single Food item, either raw material or cooked, counts as enough food, and four liters of water is enough for a day.

While Exhausted, you have Bad Luck on all flips, and attacks against you have Good Luck, the same as when you run out of Shallow Health. If you remain Exhausted from going without rest or food for a prolonged amount of time - subject to GM approval, and usually over a week’s time - eventually you will die.

Some meals, like a Power Snack or a Hearty Meal, give a bonus effect as well as feeding you. You only get that bonus from the first one you eat each day. A second still counts as food for the day, without the bonus.

## Costs and Commitment
Some abilities and items have a cost, such as spending Health, expending an Encounter Technique, or discarding cards from your hand. You have to pay the cost to use them. If the cost is variable, like ‘Discard X cards’, X must be at least 1. When you pay Health, you choose how much of it is Shallow and how much is Deep.

To spend something is to pay it as a cost, and it does nothing else. A card you spend goes to your discard pile. Health you spend is lost. Stacks of an effect you spend come off without doing what they normally would. Spending Bleeding costs no one any Health. When something lets you spend up to an amount and does something for each one, it counts only what you actually spend, and you can’t spend more than there is.

Example: Beornhard hits a bandit with a spell that lets him spend up to 4 of the bandit’s Bleeding, and the bandit loses 1 Health for each one. The bandit only has 3 stacks, so Beornhard spends all 3 and the bandit loses 3 Health.

Some costs also ask you to commit what you spend. You can’t regain a committed resource until you un-commit it, which you may do at any time, and then it comes back as usual. The item or ability that asks for it says what stays active while it’s committed.

## Equipment
Most items you wear will occupy one of the item slots on your body: Head, Neck, Torso, Hands, Belt, Rings, Held, and Feet.

You may only wear one item in each slot, except for Ring and Held. You may wear any number of rings, but if you wear more than one Masterwork ring on a single hand then none of them provide any benefits.

You may also hold one Held item in each hand. If that item is listed as ‘two-handed’, it instead occupies two of your hands (and thus two Held slots), but only while actively making an attack or otherwise using it. A standard character has two hands.

Many items are tools, instruments, or otherwise aid in various Skill checks, if not outright being necessary to perform those checks. In cases where a check requires certain tools, you may be able to substitute a makeshift tool (e.g. picking a lock with a hairpin), but will likely suffer Bad Luck on the check.

You don’t need to keep track of ordinary arrows and other ammunition. If you have the weapon, you have enough for it.

Some items have special properties, such as Masterwork enhancements. These often stand out from others, being more detailed or lavishly-crafted. The effects and statistics of the item might not be immediately obvious, but a character can determine these in full by examining the item for an hour. Before this, any effects of the item that require specific activation will not function, although any that simply give a bonus or happen when the character attacks or takes another specific action will still apply.

## Gold
Rather than listing money in specific amounts for prices and other purposes, instead ‘Gold’ is used as a general unit of money. One Gold might be something like a handful of coins, a lump of precious metal, or a few valuable gemstones that can be used as payment and which represents a notable amount of money. At the GM’s discretion, smaller purchases might not cost any Gold (a single drink for yourself at a tavern), but something that gives the party a benefit usually does (a round of drinks for some townsfolk you want to impress).
[Bad Luck and swapping a card] If you had Bad Luck, you still use the lowest card after the swap, so replacing one low card might leave you with the other.
[Quick Start Guide] - Good Luck lets you flip an extra card and use whichever one you want. Bad Luck makes you flip an extra card and use the lowest.
[Quick Start Guide] - You lose Shallow Health before Deep Health. With no Shallow Health left you’re Exhausted, which gives you Bad Luck on every flip and gives attacks against you Good Luck. With no Deep Health left you’re Downed.
[Supporting] To Support a check, say you’re helping and name the Skill you’re using before the flip is made, and the GM decides whether that Skill makes sense for what you’re doing. Then make a flip of your own against a difficulty of 11. If it succeeds, the character you’re Supporting has Good Luck on their check.
[Supporting] Example: The party is foraging for herbs before a long trek, and Jackal takes the lead with her Survival. Carrick doesn’t have much Survival to speak of, but she has a sharp eye, so she Supports with Awareness and watches for anything Jackal might walk past. She flips a 9 and adds her Awareness Skill Total of 5, for a result of 14. That clears 11 with room to spare, and Jackal has Good Luck on her check.
[Good and Bad Luck] Sometimes you get Good Luck or Bad Luck on a flip. For each time you have Good Luck on a flip, you get to flip an extra card and then choose which one you want to use for the result. Bad Luck works the same, except once all cards are flipped you must use the card with the lowest value (on a tie, the GM picks the card). If you would ever get both kinds of Luck on a flip, you remove one of each Luck until you only have one kind left.
# Good and Bad Luck
Sometimes you get Good Luck or Bad Luck on a flip. For each time you have Good Luck on a flip, you get to flip an extra card and then choose which one you want to use for the result. Bad Luck works the same, except once all cards are flipped you must use the card with the lowest value (on a tie, the GM picks the card). If you would ever get both kinds of Luck on a flip, you remove one of each Luck until you only have one kind left.
Gristle: Parry 12, Dodge 9, Vital 13, Mental 8, Vigilant 10. Resist 5 Physical, 3 everything else. Health 25. Speed 4.
An ogre. Worth two of anybody else. Goes for whoever's nearest, grabs them, and keeps pounding.
Attack (2 AP): fists like barrels, +5 vs Parry or Dodge, Close. If it hits, it deals 9 Physical damage, the target is Crippled twice, and Gristle is grappling them (rules Grapple).
Sturdy: anybody trying to grapple Gristle has Bad Luck, and Pushes only move it half as far.

Cinda: Parry 8, Dodge 10, Vital 8, Mental 12, Vigilant 10. Resist 3 Physical, 3 everything else. Health 7. Speed 4.
The young one. Likes fire too much. Goes for whoever's nearest. Can't Parry.
Attack (2 AP): a bolt of fire, a Spell, +5 vs Dodge, range 4. Takes aim, so it always has Good Luck. If it hits, it deals 6 Fire damage and the target is Vulnerable twice.
Resist 7 against Fire, and only 2 against Frost.

Pomeroy: Parry 8, Dodge 11, Vital 8, Mental 13, Vigilant 12. Resist 3 Physical, 3 everything else. Health 6. Speed 3.
The older one, who does the talking. Aims for wherever most people are standing. Can't Parry.
Attack (2 AP): a ball of fire, a Spell, +7 vs Dodge, range 4. Everybody adjacent to the target is attacked as well, friends included. Takes aim, so it has Good Luck. If it hits, it deals 5 Fire damage.
```

### 5

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "talk Evening, Oatcake and whoever else! Toll bridge ahead: an ogre called Gristle on it, two fire-happy mages behind. They haven't moved yet. You've had ten quiet minutes on the road, so Techniques are back and effects are gone. Patch each other up now with any healing Techniques, items and cards you've got (rules Table Rulings, Between fights). Tell me what you do, then say ready. I won't start till both of you do." "say GM here. Read Combat, Common Effects, Table Rulings, luck, Health and all three enemy pages. Pre-fight healing is covered by Table Rulings, Between fights, good." "wait"
```

```text
[GM, call 3 of 90]
--- while you were busy ---
Oatcake: "Oatcake: who does the patching? Tansy has 9 medicinal herbs and a Mixology set, if I can work out how to use them. She's on 3 shallow 1 deep, Wren's fine."
Jaffa: "Hi! Jaffa, first time, sorry in advance. I've got Bramble (singer, heals and hexes) and Aldric (big sword, very hurt). Bramble has no Hearts so her healing is 1 shallow per card. Oatcake, do your two need patching, or got any healing?"
Jaffa: (to GM) "Two newbie questions. 1: Can Bramble use a Medicinal Supply instead of discarding a card for Healing Magic? 2: Does Aldric still have 1 Healing Potion or 2, and can its 2 Health go on Deep Health?"
---
(said)
(noted)
```

### 6

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "sheet Aldric" "sheet Bramble" "rules Healing Magic" "rules Medicinal Supply" "rules Healing Potion" "rules Medicinal Herbs" "rules Mixology"
```

```text
[GM, call 4 of 90]
Sir Aldric Vane
Veteran sellsword who only took this job for the free drinks
STATS & SKILLS XP
63
TOTAL XP SPENT
75
Experience Total
75
0 remaining
Agility: 3
◆ Acrobatics: 0 points, Total 3
♠ Archery: 0 points, Total 3
♣ Brawl: 0 points, Total 3
♠ Melee: 3 points, Total 6
◆ Stealth: 0 points, Total 3
Body: 3
♣ Athletics: 3 points, Total 6
♠ Awareness: 1 points, Total 4
♣ Might: 3 points, Total 6
♥ Presence: 3 points, Total 6
♣ Resilience: 3 points, Total 6
Cunning: 1
♠ Insight: 1 points, Total 2
◆ Masquerade: 0 points, Total 1
♠ Persuasion: 0 points, Total 1
◆ Streetwise: 0 points, Total 1
♥ Survival: 0 points, Total 1
Mind: 1
♠ Academics: 0 points, Total 1
◆ Composure: 2 points, Total 3
◆ Craft: 0 points, Total 1
♠ Medicine: 0 points, Total 1
◆ Mixology: 0 points, Total 1
Essence: 0
♣ Meditation: 0 points, Total 0
♥ Performance: 0 points, Total 0
♥ Rapport: 0 points, Total 0
♣ Sorcery: 0 points, Total 0
♥ Theurgy: 0 points, Total 0
VITALS
Speed: 4   (= 1 + Agility)
Resting Health: 3   (= Body)
Reflex: 2   (= Insight)
Cards Per Day: 4   (= 2 × (Cunning + Mind))
DEFENSES
Parry Defense: 16   (= 8 + Melee or Brawl (+2 equipped))
Dodge Defense: 10   (= 8 + Acrobatics or Brawl (−1 equipped))
Vital Defense: 14   (= 8 + Resilience)
Mental Defense: 11   (= 8 + Composure)
Vigilant Defense: 10   (= 8 + Insight)
RESISTS
Physical Resist: 2   (= Essence (+2 equipped))
Fire Resist: 0   (= Essence)
Frost Resist: 0   (= Essence)
Brilliant Resist: 0   (= Essence)
Shadow Resist: 0   (= Essence)
Essence adds to each Resist.
HEALTH
Shallow Health
5/5
5
Deep Health
5/5
5
ATTACKS
NAME
ACCURACY
DAMAGE
RANGE
NOTES
Heavy One-Handed Melee Weapon
+6
7 Physical
Close
Shield
+6
5 Physical
Close
Challenge
+6
See card
—
Presence, against Mental Defense
Heirloom
General
You start the game with an heirloom weapon or suit of armor of a type of your choice. The heirloom may be used as a base item for a Masterwork Enhancement, and requires 1 fewer raw material to enhance in this way. The heirloom has no value to anyone else but you, and any Masterwork Enhancements on it only function when wielded or worn by you. If you don’t meet its Might Requirement yet, it’s something to grow into.
Wanderer
General
You start the game with 2 bottles of Level 1 Alcohol and 8 Gold.
Battle Maneuver
Encounter
Lv 2
Martial
Buildable
Expended
Action: 2 AP
Make a weapon attack.
Calculated — You have Good Luck on the attack.
Half Guard — If the attack hits, you gain 1 + [Spades] stacks of Protected.
Distracting — If the attack hits or is Parried, you Taunt the target 1 + [Hearts] times.
Lodestone — If the attack hits or is Parried, you Push the target (2 × [1 + Spades]) meters.
Brace(known 2×)
Encounter
Lv 1
1
2
Action: 1 AP
You gain 3 stacks of Protected.
Challenge(known 2×)
Updated
Encounter
Lv 1
Social
1
2
Action: 1 AP
Target: A hostile creature within 6 [Presence Skill Total] meters
Make a Presence attack against the target's Mental Defense. If the attack hits, you Taunt the target 5 + [Hearts] times.
Special: Outside a fight, you can call out someone who can hear you, in front of others: make a Presence attack against their Mental Defense. If it hits, they have to answer you then and there: take up the challenge, back down, or lose face in front of everyone watching.
GOLD
8
EQUIPPED
Head
—
Neck
—
Torso
Medium Armor
Hands
—
Ring
—
Held
Heavy One-Handed Melee Weapon, Shield
Belt
—
Feet
—
Other
—
Heavy One-Handed Melee Weapon
Weapon · Held
Accuracy +0 · Damage 4 + [Body] · Range Close · Skill Melee · Parry +0 · Might Req 4
Qty
1
Equipped
Shield
Weapon · Held
Accuracy +0 · Damage 2 + [Body] · Range Close · Skill Melee · Parry +2
Qty
1
Equipped
Medium Armor
Armor · Torso
· Might Req 5
Physical Resist +2
Dodge Defense −1
Qty
1
Equipped
Backpack
Pack/Gear
Updated
Can easily fit many kits and loose items, with room on the outside to strap one or two larger objects.
Requires a Might Skill Total of 4 to carry.
Qty
1
Camping Kit
Pack/Gear
Includes a basic mess kit (utensils, a metal bowl, etc.), a simple bedroll or blanket, a waterskin (holds four liters), and a utility knife.
Qty
1
Firestarter
Pack/Gear
Lets you start a fire without any special preparation.
Qty
1
Rope
Pack/Gear
A 20-meter coil of rope.
Qty
1
Healing Potion
Potion
When consumed, you heal 2 Health.
Qty
2
Alcohol, Simple
Pack/Gear
One "drink" is about a pint or half-liter.
Qty
2

Bramble Teacake
A tavern singer who hexes hecklers and patches up friends
STATS & SKILLS XP
57
TOTAL XP SPENT
75
Experience Total
75
0 remaining
Agility: 1
◆ Acrobatics: 2 points, Total 3
♠ Archery: 0 points, Total 1
♣ Brawl: 0 points, Total 1
♠ Melee: 0 points, Total 1
◆ Stealth: 0 points, Total 1
Body: 1
♣ Athletics: 0 points, Total 1
♠ Awareness: 0 points, Total 1
♣ Might: 0 points, Total 1
♥ Presence: 0 points, Total 1
♣ Resilience: 2 points, Total 3
Cunning: 2
♠ Insight: 2 points, Total 4
◆ Masquerade: 0 points, Total 2
♠ Persuasion: 0 points, Total 2
◆ Streetwise: 0 points, Total 2
♥ Survival: 1 points, Total 3
Mind: 2
♠ Academics: 0 points, Total 2
◆ Composure: 2 points, Total 4
◆ Craft: 0 points, Total 2
♠ Medicine: 1 points, Total 3
◆ Mixology: 0 points, Total 2
Essence: 3
♣ Meditation: 0 points, Total 3
♥ Performance: 3 points, Total 6
♥ Rapport: 2 points, Total 5
♣ Sorcery: 0 points, Total 3
♥ Theurgy: 3 points, Total 6
VITALS
Speed: 2   (= 1 + Agility)
Resting Health: 1   (= Body)
Reflex: 4   (= Insight)
Cards Per Day: 8   (= 2 × (Cunning + Mind))
DEFENSES
Parry Defense: 10   (= 8 + Melee or Brawl (+1 equipped))
Dodge Defense: 11   (= 8 + Acrobatics or Brawl)
Vital Defense: 11   (= 8 + Resilience)
Mental Defense: 12   (= 8 + Composure)
Vigilant Defense: 12   (= 8 + Insight)
RESISTS
Physical Resist: 3   (= Essence)
Fire Resist: 3   (= Essence)
Frost Resist: 3   (= Essence)
Brilliant Resist: 3   (= Essence)
Shadow Resist: 3   (= Essence)
Essence adds to each Resist.
HEALTH
Shallow Health
5/5
5
Deep Health
5/5
5
ATTACKS
NAME
ACCURACY
DAMAGE
RANGE
NOTES
Light One-Handed Melee Weapon
+2
5 Physical
Close
Admonishment
+6
See card
—
Theurgy, against Mental Defense
Entertainer
General
You start the game with a Musical Instrument of your choice, 2 bottles of Level 1 Alcohol, and 5 Gold.
Storied
Settler
Common folk are likely to give you the benefit of the doubt and offer you simple supplies. Your drinks are often on the house.
Work the Crowd
Updated
Lv 3
Action: Passive
When you perform for a crowd, your Performance check has Good Luck. On a success, you can set the crowd's mood: friendly and calm, rowdy, sorrowful, or angry at someone they already have reason to dislike. With extra successes, the mood grows stronger and lasts longer, until the crowd acts on it: a rowdy crowd starts a brawl, an angry one turns on its target, a friendly one follows where you lead. The GM decides how far each extra success takes it.
Heroic Inspiration
Updated
Encounter
Lv 3
Expended
Action: 2 AP
Target: Any number of allies who can see or hear you
Choose one of the following, 3 [half your Performance Skill Total] times: a target is Protected twice (plus once per extra time targeted); remove a stack of Taunted or Frightened from a target; a target may adjust their position in turn order by 1.
Admonishment
Updated
Encounter
Lv 1
Theurgy Spell
Expended
Action: 1 AP
Target: A creature within 6 [Theurgy Skill Total] meters
Make a Theurgy spell attack against the target's Mental Defense. If it hits, they are Crippled 5 + [Clubs] times.
From the Brink of Death
Lv 1
Theurgy Spell
Action: 2 AP
Target: An adjacent ally who is Downed
Your target heals 1 Deep Health.
Healing Magic
Lv 1
Theurgy Spell
Buildable
Action: 1 AP
Cost: Discard [this Spell's Level] cards
Target: Yourself or an adjacent ally
The target heals 1 Shallow Health, plus an extra Shallow Health for each Heart discarded.
Guardian Angel — The next time this scene the target would be Downed, instead they are reduced to 1 Deep Health.
GOLD
15
EQUIPPED
Head
—
Neck
—
Torso
—
Hands
—
Ring
—
Held
Light One-Handed Melee Weapon
Belt
—
Feet
—
Other
—
Light One-Handed Melee Weapon
Weapon · Held
Accuracy +1 · Damage 3 + [Body or Cunning] · Range Close · Skill Melee · Parry +1
Qty
1
Equipped
Knapsack
Pack/Gear
A container large enough to carry a few kits, toolsets, and some spare equipment.
Qty
1
Musical Instrument
Tool/Kit
Not required to use Performance - a voice, a pair of hands, or whatever's within reach works just as well - but a proper instrument suits some Performances better than others.
Qty
1
Medicinal Supply
Pack/Gear
Medicinal supplies may be used in place of cards for certain Techniques.
Qty
2
Alcohol, Simple
Pack/Gear
One "drink" is about a pint or half-liter.
Qty
2
Camping Kit
Pack/Gear
Includes a basic mess kit (utensils, a metal bowl, etc.), a simple bedroll or blanket, a waterskin (holds four liters), and a utility knife.
Qty
1
Rope
Pack/Gear
A 20-meter coil of rope.
Qty
1
Firestarter
Pack/Gear
Lets you start a fire without any special preparation.
Qty
1

# Healing Magic
Tags: Theurgy Spell, Buildable
Action: 1 AP
Cost: Discard [this Spell's Level] cards
Target: Yourself or an adjacent ally
The target heals 1 Shallow Health, plus an extra Shallow Health for each Heart discarded.
# Medicinal Supply
Category: Pack/Gear
Cost: 2 Gold
Medicinal supplies may be used in place of cards for certain Techniques.
# Healing Potion
Category: Potion
Cost: 4 Gold
When consumed, you heal 2 Health.
Nothing about "Medicinal Herbs" in the book.
# Mixology
Understanding of chemical and alchemical principles and how to combine reagents to produce a variety of potions, grenades, and other goods. It is used primarily for the creation and identification of alchemical goods.

Mixology is governed by Diamonds.
```

### 7

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "sheet Tansy" "sheet Wren"
```

```text
[GM, call 5 of 90]
--- while you were busy ---
Oatcake: "Oatcake: Wren is unhurt, so I'm handing her Healing Potion to Tansy. Bramble, can you spare a Healing Magic or two for whoever needs it? Tansy's on 3 shallow, 1 deep."
---
Tansy Cork
Brewer's apprentice who throws her mistakes at people
STATS & SKILLS XP
65
TOTAL XP SPENT
75
Experience Total
75
0 remaining
Agility: 3
◆ Acrobatics: 3 points, Total 6
♠ Archery: 0 points, Total 3
♣ Brawl: 0 points, Total 3
♠ Melee: 0 points, Total 3
◆ Stealth: 2 points, Total 5
Body: 1
♣ Athletics: 0 points, Total 1
♠ Awareness: 2 points, Total 3
♣ Might: 2 points, Total 3
♥ Presence: 0 points, Total 1
♣ Resilience: 2 points, Total 3
Cunning: 2
♠ Insight: 2 points, Total 4
◆ Masquerade: 0 points, Total 2
♠ Persuasion: 0 points, Total 2
◆ Streetwise: 0 points, Total 2
♥ Survival: 0 points, Total 2
Mind: 3
♠ Academics: 0 points, Total 3
◆ Composure: 0 points, Total 3
◆ Craft: 0 points, Total 3
♠ Medicine: 3 points, Total 6
◆ Mixology: 3 points, Total 6
Essence: 0
♣ Meditation: 0 points, Total 0
♥ Performance: 0 points, Total 0
♥ Rapport: 0 points, Total 0
♣ Sorcery: 0 points, Total 0
♥ Theurgy: 0 points, Total 0
VITALS
Speed: 4   (= 1 + Agility)
Resting Health: 1   (= Body)
Reflex: 4   (= Insight)
Cards Per Day: 10   (= 2 × (Cunning + Mind))
DEFENSES
Parry Defense: 11   (= 8 + Melee or Brawl)
Dodge Defense: 14   (= 8 + Acrobatics or Brawl)
Vital Defense: 11   (= 8 + Resilience)
Mental Defense: 11   (= 8 + Composure)
Vigilant Defense: 12   (= 8 + Insight)
RESISTS
Physical Resist: 1   (= Essence (+1 equipped))
Fire Resist: 0   (= Essence)
Frost Resist: 0   (= Essence)
Brilliant Resist: 0   (= Essence)
Shadow Resist: 0   (= Essence)
Essence adds to each Resist.
HEALTH
Shallow Health
5/5
5
Deep Health
5/5
5
ATTACKS
NAME
ACCURACY
DAMAGE
RANGE
NOTES
Light Thrown Weapon
⚔️ +4
🏹 +7
4 Physical
⚔️ Close
🏹 3
Bottled Fire
+6
See item
6
Against Dodge Defense
Creator
General
You learn the Artisanal Training Technique. You must meet its prerequisites.
Herbalist
General
You start the game with a Mixology Set and 9 Level 1 Medicinal raw materials.
Mighty Mixologist
Updated
Lv 3
Action: Passive
When you attack with a damaging Grenade, it deals +1 damage, or +2 if your Mixology Skill Total is 8 or higher. Your Grenades' range increases by 3 [half your Mixology Skill Total] meters. Poisons you make with Mixology have an Accuracy of 6 [your Mixology Skill Total] if that would be higher.
Mutagenesis
Updated
Lv 1
Action: Passive
You can make and drink Mutagens.
Reformulate
Updated
Encounter
Lv 1
Expended
Action: 1 AP
Choose a consumable item made with Mixology that you're holding. Until the end of the encounter, it becomes another item made with Mixology of the same Level or lower, which you know how to make. If it hasn't been used by then, it turns back.
Artisanal Training
Lv 1
Duplicate
Action: Passive
Each time you learn this, choose a creation School: Smithing, Carving, Tailoring, Jewelrymaking, Alchemy, or Cooking. You are trained in crafting using the chosen School.
School
Alchemy
GOLD
3
EQUIPPED
Head
—
Neck
—
Torso
Light Armor
Hands
—
Ring
—
Held
Light Thrown Weapon
Belt
—
Feet
—
Other
—
Light Armor
Armor · Torso
· Might Req 3
Physical Resist +1
Qty
1
Equipped
Light Thrown Weapon
Weapon · Held
Only has a Range of Close when used with Melee.
Accuracy +1 · Damage 2 + [Cunning] · Range Close, or 3 × Body · Skill Acrobatics or Melee
Qty
1
Equipped
Mixology Set
Tool/Kit
This item fulfills the tool requirement for most items created with Alchemy. This also includes recipes for all standard Alchemy-created alchemical goods, with room to add more recipes.
Qty
1
Bottled Fire
Grenade
On a hit it deals 8 Fire damage.
Qty
2
Rope
Pack/Gear
A 20-meter coil of rope.
Qty
1
Camping Kit
Pack/Gear
Includes a basic mess kit (utensils, a metal bowl, etc.), a simple bedroll or blanket, a waterskin (holds four liters), and a utility knife.
Qty
1
Firestarter
Pack/Gear
Lets you start a fire without any special preparation.
Qty
1
MATERIALS
Medicinal
Material
Lv 1
Medicinal
Qty
9

Wren Latchkey
A lockpick who shoots from the rafters and only takes jobs with good odds
STATS & SKILLS XP
57
TOTAL XP SPENT
75
Experience Total
75
0 remaining
Agility: 3
◆ Acrobatics: 2 points, Total 5
♠ Archery: 3 points, Total 6
♣ Brawl: 0 points, Total 3
♠ Melee: 0 points, Total 3
◆ Stealth: 3 points, Total 6
Body: 1
♣ Athletics: 0 points, Total 1
♠ Awareness: 2 points, Total 3
♣ Might: 0 points, Total 1
♥ Presence: 0 points, Total 1
♣ Resilience: 1 points, Total 2
Cunning: 2
♠ Insight: 2 points, Total 4
◆ Masquerade: 0 points, Total 2
♠ Persuasion: 0 points, Total 2
◆ Streetwise: 2 points, Total 4
♥ Survival: 0 points, Total 2
Mind: 2
♠ Academics: 0 points, Total 2
◆ Composure: 1 points, Total 3
◆ Craft: 2 points, Total 4
♠ Medicine: 0 points, Total 2
◆ Mixology: 0 points, Total 2
Essence: 1
♣ Meditation: 0 points, Total 1
♥ Performance: 0 points, Total 1
♥ Rapport: 0 points, Total 1
♣ Sorcery: 0 points, Total 1
♥ Theurgy: 0 points, Total 1
VITALS
Speed: 4   (= 1 + Agility)
Resting Health: 1   (= Body)
Reflex: 4   (= Insight)
Cards Per Day: 8   (= 2 × (Cunning + Mind))
DEFENSES
Parry Defense: 11   (= 8 + Melee or Brawl)
Dodge Defense: 13   (= 8 + Acrobatics or Brawl)
Vital Defense: 10   (= 8 + Resilience)
Mental Defense: 11   (= 8 + Composure)
Vigilant Defense: 12   (= 8 + Insight)
RESISTS
Physical Resist: 1   (= Essence)
Fire Resist: 1   (= Essence)
Frost Resist: 1   (= Essence)
Brilliant Resist: 1   (= Essence)
Shadow Resist: 1   (= Essence)
Essence adds to each Resist.
HEALTH
Shallow Health
5/5
5
Deep Health
5/5
5
ATTACKS
NAME
ACCURACY
DAMAGE
RANGE
NOTES
Light Bow
+7
5 Physical
19
Forethought
Settler
After you get a full night's rest, you may draw two extra cards. If you do, discard two cards.
Dilettante
General
You start the game with a Disguise Kit, Tinker’s Kit, and two sets of Basic Clothing in a style or outfit of your choice.
Legerdemain
Updated
Lv 3
Action: Passive
Picking a lock never takes you more than a few moments (about 4 AP in a fight). You may treat any rigid object that fits in the keyhole as a lockpick. When you succeed at sleight of hand, onlookers have Bad Luck on flips to notice what you did for the encounter. When you fail, neither your target nor onlookers know who is responsible.
Eagle Eyes
Lv 1
Style
Action: Passive (Style) + reaction
Whenever you take an action involving one or more attacks with a ranged weapon, you may spend an extra 1 AP. If you do, those attacks have Good Luck twice.
Feint
Encounter
Lv 1
Martial
Expended
Action: 1 AP
Make a weapon attack against the target's Vigilant Defense. Instead of normal effects, if it hits then the target is Harried 3 + [Diamonds] times.
Battle Maneuver
Encounter
Lv 2
Martial
Buildable
Expended
Action: 2 AP
Make a weapon attack.
Harrying ×3 — If the attack hits or is Parried, the target is Harried 4 + [Diamonds] times.
Wing Clip ×3 — If the attack hits, the target is Crippled 3 + [Clubs] times.
Battle Maneuver
Encounter
Lv 2
Martial
Buildable
Expended
Action: 2 AP
Make a weapon attack.
Blade of Four Fates ×3 — Sift 3 cards, adding each of their suits to the suit pool for all attacks made.
Calculated — You have Good Luck on the attack.
GOLD
2
EQUIPPED
Head
—
Neck
—
Torso
—
Hands
—
Ring
—
Held
Light Bow
Belt
—
Feet
—
Other
—
Light Bow
Weapon · Held
Accuracy +1 · Damage 3 + [Cunning] · Range 19 · Skill Archery
Qty
1
Equipped
Healing Potion
Potion
When consumed, you heal 2 Health.
Qty
1
Knapsack
Pack/Gear
A container large enough to carry a few kits, toolsets, and some spare equipment.
Qty
1
Climber's Kit
Tool/Kit
This kit can reduce the penalty to climb difficult cliffs and walls, although some time might be needed for setup.
Qty
1
Tinker's Kit
Tool/Kit
These tools allow you to manipulate fine devices at no penalty, including picking locks, which might otherwise be difficult or outright impossible.
Qty
1
Disguise Kit
Tool/Kit
This kit allows you to put on a disguise for use with Masquerade. This kit only covers very general disguise requirements, such as basic makeup and common, simple clothing items. More specific or complex disguises might require additional costume pieces.
Qty
1
Rope
Pack/Gear
A 20-meter coil of rope.
Qty
1
Camping Kit
Pack/Gear
Includes a basic mess kit (utensils, a metal bowl, etc.), a simple bedroll or blanket, a waterskin (holds four liters), and a utility knife.
Qty
1
Firestarter
Pack/Gear
Lets you start a fire without any special preparation.
Qty
1
```

### 8

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "rules Medicinal" "rules Alchemy" "rules Crafting" "rules Medicine" "rules Mutagenesis" "rules Reformulate"
```

```text
[GM, call 6 of 90]
# Medicinal
Category: Material

[Skill] - Alchemy (Mixology): Working with Medicinal and various other materials
[Time] - Alchemy and Food items are consumables and take 1 hour, and you can prepare any number of the same item together in that time.
[Food System] **Note on Necromancy**: Meat and Bone material from creatures that have been reanimated with Necromancy are inedible and cannot be eaten or used in crafting; the dark magicks used not only rot and spoil the body, they drain it of any nutrition, leaving a bad, ashen taste that even Goblins find gross. A Goblin can still safely eat it if they need to make a point or lose a bet, but they will get no normal benefit.
# Medicine
Understanding of the body and how certain treatments can heal or harm it. It is mostly used to care for others and tend to their injuries and maladies, including poison, although there are more mercenary uses for this knowledge as well.

Medicine is governed by Spades.
# Mutagenesis
Action: Passive
You can make and drink Mutagens.
# Reformulate
Tags: Encounter
Action: 1 AP
Choose a consumable item made with Mixology that you're holding. Until the end of the encounter, it becomes another item made with Mixology of the same Level or lower, which you know how to make. If it hasn't been used by then, it turns back.
```

### 9

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "rules heal" "rules Guardian Angel" "rules Buildable" "hand Bramble" "hand Aldric" "hand Tansy" "hand Wren" "look"
```

```text
[GM, call 7 of 90]
# Health and Resources
In your adventures, you have a few important resources to rely on. Health is the most urgent one - without it, you’re in trouble - but cards in your hand, your Techniques, and your equipment are also resources you may use in various ways to win the day.

## Damage and Health
When an attack or other effect deals damage to you, you reduce that damage by any Resist you have for that type of damage, then you lose Health equal to the damage that’s left. There are five types of damage - Physical, Fire, Frost, Brilliant, and Shadow - resisted by equipment and effects, with your Essence increasing all types of Resist as well.

You have two types of Health - Shallow Health and Deep Health. Whenever you lose Health, you lose Shallow first and then subtract from your Deep Health. Whenever you heal Health, for each Health restored you may choose which type to recover, unless the effect specifies one type.

While you are missing all of your Shallow Health, you are Exhausted. You have Bad Luck on all flips, and attacks against you have Good Luck.

When you run out of Deep Health then you have become Downed. While Downed, you cannot take any actions or do anything. You cannot lose any further Health and are not at risk of dying immediately, but this may change depending on the circumstances. While Downed, if a character would heal Shallow Health, the first point of that healing may instead restore one Deep Health.

If the entire party is Downed, their fate is left to the GM. Depending on the situation, the GM may judge that they can manage a last-ditch escape and flee the encounter, or alternatively that they are all slain. Even if the party survives, their mission will likely suffer a severe setback and may fail entirely in the process.

Example: Beornhard tries to avoid melee combat, but wears some armor just in case. Unfortunately, a bandit with a sword manages to hit him with an attack that deals 5 Physical damage. Beornhard has 2 Essence, and a suit of light armor that provides +1 Physical Resist, for a total of 3 Physical Resist. 5 - 3 = 2, so he loses 2 Health from the attack hitting.

Example: To insult him further, an enemy warmage decides to take advantage of this and launches a firebolt at Beornhard. His light armor only helps against Physical damage, so this time he only has his 2 Essence to Resist it. The firebolt hits for 6 Fire damage, so 6 - 2 = 4, and he loses 4 Health instead. Poor Beornhard.

## A Full Night’s Rest
A full night’s rest is a full 8 hours of rest, which may include up to 2 hours spent performing non-strenuous activities such as reading, maintaining equipment, and/or watching over a campsite. You may only get a full night’s rest once in a 24-hour period.

Anything that recharges “once per day” comes back after your next full night’s rest, not after 24 hours on a clock. Going a long time without one doesn’t refresh anything early, and it risks Exhaustion instead.

After you get a full night’s rest, you go through the following Cycles in order. For each Cycle, first do the listed action, then apply anything else from your items or abilities tied to that Cycle.

- **The Discard Cycle**: Discard any cards in your hand.
- **The Recovery Cycle**: Heal an amount of Health equal to your Body, split as you choose between Shallow and Deep.
- **The Draw Cycle**: Draw a number of cards equal to twice the total of your Cunning and Mind.

## Food and Exhaustion
Between fights and difficult checks, your character needs food, water, and rest. In town all three are easy to come by. Away from town, they matter.

If you go longer than 24 hours without getting a full night’s rest, you become Exhausted. This lasts until you get a full night’s rest.

If you go a full day without enough food and water, you become Exhausted. This lasts until you eat or drink for the day, plus for each day you missed. A single Food item, either raw material or cooked, counts as enough food, and four liters of water is enough for a day.

While Exhausted, you have Bad Luck on all flips, and attacks against you have Good Luck, the same as when you run out of Shallow Health. If you remain Exhausted from going without rest or food for a prolonged amount of time - subject to GM approval, and usually over a week’s time - eventually you will die.

Some meals, like a Power Snack or a Hearty Meal, give a bonus effect as well as feeding you. You only get that bonus from the first one you eat each day. A second still counts as food for the day, without the bonus.

## Costs and Commitment
Some abilities and items have a cost, such as spending Health, expending an Encounter Technique, or discarding cards from your hand. You have to pay the cost to use them. If the cost is variable, like ‘Discard X cards’, X must be at least 1. When you pay Health, you choose how much of it is Shallow and how much is Deep.

To spend something is to pay it as a cost, and it does nothing else. A card you spend goes to your discard pile. Health you spend is lost. Stacks of an effect you spend come off without doing what they normally would. Spending Bleeding costs no one any Health. When something lets you spend up to an amount and does something for each one, it counts only what you actually spend, and you can’t spend more than there is.

Example: Beornhard hits a bandit with a spell that lets him spend up to 4 of the bandit’s Bleeding, and the bandit loses 1 Health for each one. The bandit only has 3 stacks, so Beornhard spends all 3 and the bandit loses 3 Health.

Some costs also ask you to commit what you spend. You can’t regain a committed resource until you un-commit it, which you may do at any time, and then it comes back as usual. The item or ability that asks for it says what stays active while it’s committed.

## Equipment
Most items you wear will occupy one of the item slots on your body: Head, Neck, Torso, Hands, Belt, Rings, Held, and Feet.

You may only wear one item in each slot, except for Ring and Held. You may wear any number of rings, but if you wear more than one Masterwork ring on a single hand then none of them provide any benefits.

You may also hold one Held item in each hand. If that item is listed as ‘two-handed’, it instead occupies two of your hands (and thus two Held slots), but only while actively making an attack or otherwise using it. A standard character has two hands.

Many items are tools, instruments, or otherwise aid in various Skill checks, if not outright being necessary to perform those checks. In cases where a check requires certain tools, you may be able to substitute a makeshift tool (e.g. picking a lock with a hairpin), but will likely suffer Bad Luck on the check.

You don’t need to keep track of ordinary arrows and other ammunition. If you have the weapon, you have enough for it.

Some items have special properties, such as Masterwork enhancements. These often stand out from others, being more detailed or lavishly-crafted. The effects and statistics of the item might not be immediately obvious, but a character can determine these in full by examining the item for an hour. Before this, any effects of the item that require specific activation will not function, although any that simply give a bonus or happen when the character attacks or takes another specific action will still apply.

## Gold
Rather than listing money in specific amounts for prices and other purposes, instead ‘Gold’ is used as a general unit of money. One Gold might be something like a handful of coins, a lump of precious metal, or a few valuable gemstones that can be used as payment and which represents a notable amount of money. At the GM’s discretion, smaller purchases might not cost any Gold (a single drink for yourself at a tavern), but something that gives the party a benefit usually does (a round of drinks for some townsfolk you want to impress).
Nothing about "Guardian Angel" in the book.
# Buildable
This Technique does not have a fixed effect, and instead each time you learn it you choose features that determine what effects it has.

Based on the Level at which you learn it, you get a number of points to spend on basic features, as well as advanced features if the Level is high enough.

Each feature is worth a certain number of points, and the total of all features cannot exceed the limit for that Level of the Technique.

Unless otherwise stated, you can choose a feature as many times as you like. For features with an X value, X is the number of times the feature is applied.

Some features have their own requirements to choose for a Technique; these work like Technique prereqs do.

This Technique may also be upgraded to a higher-Level version of itself. To do so, pay 2 Experience for each Level you want to increase the Technique by. Then you build the new version as normal, except that it must have all of the features that the previous version had. This new Technique replaces the old one, and you no longer know the old one.
Bramble: 8S 7S JC QS
Aldric: 8H 4D 8D
Tansy: 7C 5S 4C 4H 8H AC 2C 6C 5H
Wren: 7D QC QS 8C JC
== Round 0 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,...P....#
  3 #..T~....,,........#
  4 #...~A...==.G......#
  5 #..B.....==........#
  6 #........,,...C....#
  7 #........,,........#
  8 ####################
   [B] Bramble at 3,5: Shallow 2/5, Deep 5/5, 4 AP, 4 cards in hand, defends with dodge
   [A] Aldric at 5,4: Shallow 2/5, Deep 1/5, 4 AP, 3 cards in hand, defends with parry
   [T] Tansy at 3,3: Shallow 3/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 5 cards in hand, defends with dodge
   [G] Gristle at 12,4: Health 25/25, 4 AP | Bramble 9 m, Aldric 7 m, Tansy 9 m, Wren 10 m
   [C] Cinda at 14,6: Health 7/7, 4 AP | Bramble 11 m, Aldric 9 m, Tansy 11 m, Wren 12 m
   [P] Pomeroy at 14,2: Health 6/6, 4 AP | Bramble 11 m, Aldric 9 m, Tansy 11 m, Wren 12 m
```

### 10

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "talk Jaffa, welcome! 1: No. Healing Magic costs a discarded card and doesn't say Supplies work (my ruling, the book only says certain Techniques). 2: Aldric has 1 potion left of 2, and yes, its 2 Health can go on Deep." "talk Healing Magic is Shallow only, 1 card per cast, repeatable. You're all together on the road, so adjacency is fine. Guardian Angel cast now holds for this fight. Oatcake: Wren can hand Tansy her potion. The 9 herbs are raw materials and brewing takes an hour, so not today." "talk Aldric is missing 3 Shallow and 4 Deep, Tansy 2 Shallow and 4 Deep. Say who heals whom and which cards, and I'll enter it. Then say ready." "say Healing was slow to referee: Medicinal Supply says certain Techniques and I found none named. Medicinal raw materials have no quick use I could find. Guardian Angel before a fight: I ruled it holds." "wait"
```

```text
[GM, call 8 of 90]
--- while you were busy ---
Oatcake: (to GM) "Two things. Can Tansy start the fight holding Wren's Healing Potion in her spare hand? And would Reformulate turn it into Bottled Fire (both cost 4 Gold, she knows the recipe)?"
Oatcake: "Oatcake: Jaffa, Tansy would love 2 shallow if Bramble can spare 2 cards, but Aldric comes first. Spend your low cards, none of them need to be Hearts. Guardian Angel on whoever is squishiest is great."
---
(said)
(said)
(said)
(noted)
```

### 11

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "rules Bottled Fire" "rules Potions" "rules Grenades"
```

```text
[GM, call 9 of 90]
--- while you were busy ---
Jaffa: "Plan: Aldric drinks his potion (2 Deep). Bramble casts Healing Magic twice: Aldric (discard 7S) and Tansy (discard 8S). 1 Shallow each, plus Guardian Angel on both if I've read it right, so one free save from going down. Oatcake OK? I'm keeping a Queen of Spades and a club."
---
# Bottled Fire
Category: Grenade
Cost: 4 Gold
On a hit it deals 8 Fire damage.
[Mixology] Understanding of chemical and alchemical principles and how to combine reagents to produce a variety of potions, grenades, and other goods. It is used primarily for the creation and identification of alchemical goods.
[Retrieving Items] Example: Jackal needs a healing potion, but she didn’t put those on her belt, and they’re stashed in her backpack instead. She spends 2 AP to adjust her bag enough to quickly grope around, and locates the potion. Since she has another free hand, as part of that action she pulls out two potions, one with each hand. Jackal drinks one, and ends her turn holding a potion in the other hand. On Carrick’s turn, she has a free hand, so she spends 1 AP to retrieve the potion from Jackal’s hand (Jackal allows this, of course).
# Grenades
Throwing one is an attack, so it takes 2 AP, and it hits one target unless it says otherwise. It uses Acrobatics against Dodge. Add any damage your Techniques give your Grenades. Taking one out takes AP like any other item.
```

### 12

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "talk Oatcake: she can't start with the potion in hand (table ruling: only what you'd normally hold), so it's 1 AP to take out. Reformulate to Bottled Fire: yes, same cost, Alchemy, and she knows it. Or drink it now for 2, Deep if you like." "talk Jaffa: your reading works, Guardian Angel on both, once each. Oatcake: OK with that plan, and is Tansy drinking the potion now or saving it?" "wait"
```

```text
[GM, call 10 of 90]
--- while you were busy ---
Oatcake: "Oatcake: Perfect, yes please Jaffa. You read it right, and it's a great call. Thank you!"
Jaffa: "Tansy gets 1 now and I hold a card back, so I can heal whoever's in trouble mid-fight (1 AP)."
Jaffa: (to GM) "Jaffa: please enter this. Aldric drinks his potion, 2 Deep. Bramble casts Healing Magic on Aldric discarding 7S, and on Tansy discarding 8S. 1 Shallow each. Do they both get Guardian Angel? Then we are ready."
---
(said)
(said)
```

### 13

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "use Aldric Healing Potion" "heal Aldric 2 deep" "discard Bramble 7S 8S" "heal Aldric 1 shallow" "heal Tansy 1 shallow" "talk Entered: Aldric +2 Deep, +1 Shallow. Tansy +1 Shallow. Both have Guardian Angel. Bramble keeps JC and QS. Oatcake: Tansy keeps the potion stowed unless you say drink. Say ready and I start." "wait"
```

```text
[GM, call 11 of 90]
--- while you were busy ---
Jaffa: "Oatcake, your call on the potion. GM, Jaffa is ready once those heals are in!"
Oatcake: "GM, OK with the plan. Tansy takes Wren's potion and saves it, tucked in her belt. Oatcake is ready!"
---
Aldric uses Healing Potion
Aldric heals 2 Deep: Shallow 2, Deep 3
Bramble discards 7S 8S
Aldric heals 1 Shallow: Shallow 3, Deep 3
Tansy heals 1 Shallow: Shallow 4, Deep 1
(said)
```

### 14

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "talk Potion's on Tansy's belt. Gristle cracks its knuckles. Pomeroy: A toll, friends. We take coin, or eyebrows." "start" "look"
```

```text
[GM, call 12 of 90, Gristle's turn, round 1]
--- while you were busy ---
Oatcake: "Keep it stowed. Ready!"
---
(said)
Reflex: Gristle 16, Wren 15, Bramble 13, Tansy 11, Cinda 9, Aldric 6, Pomeroy 6. Gristle goes first.
== Round 1 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,...P....#
  3 #..T~....,,........#
  4 #...~A...==.G......#
  5 #..B.....==........#
  6 #........,,...C....#
  7 #........,,........#
  8 ####################
>> [G] Gristle at 12,4: Health 25/25, 4 AP | Bramble 9 m, Aldric 7 m, Tansy 9 m, Wren 10 m
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 5 cards in hand, defends with dodge
   [B] Bramble at 3,5: Shallow 2/5, Deep 5/5, 4 AP, 2 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
   [C] Cinda at 14,6: Health 7/7, 4 AP | Bramble 11 m, Aldric 9 m, Tansy 11 m, Wren 12 m
   [A] Aldric at 5,4: Shallow 3/5, Deep 3/5, 4 AP, 3 cards in hand, defends with parry
   [P] Pomeroy at 14,2: Health 6/6, 4 AP | Bramble 11 m, Aldric 9 m, Tansy 11 m, Wren 12 m
```

### 15

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "talk Gristle: TOLL! It stomps over the bridge, straight at Aldric." "move Gristle 8,4" "move Gristle 6,4" "flip Gristle 5 vs Aldric parry suit hearts ap 2" "hit: damage Aldric 9+es physical" "hit: give Aldric crippled 2" "look"
```

```text
[GM, call 13 of 90, Gristle's turn, round 1]
(said)
Gristle moves 4 m to 8,4 (1 AP, 3 left)
Gristle moves 2 m to 6,4 (1 AP, 2 left)
Gristle flips QS against Aldric: 12+5 = 17, hits. Suits: S. Aldric is Harried once for defending.
Aldric takes 9 physical damage, loses 7 Health. Aldric IS DOWN (Resist 2)
Aldric gets Crippled 2 (now 2)
== Round 1 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,...P....#
  3 #..T~....,,........#
  4 #...~.G..==........#
  5 #..B.....==........#
  6 #........,,...C....#
  7 #........,,........#
  8 ####################
>> [G] Gristle at 6,4: Health 25/25, 0 AP | Bramble 3 m, Tansy 3 m, Wren 4 m
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 5 cards in hand, defends with dodge
   [B] Bramble at 3,5: Shallow 2/5, Deep 5/5, 4 AP, 2 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
   [C] Cinda at 14,6: Health 7/7, 4 AP | Bramble 11 m, Tansy 11 m, Wren 12 m
   [A] Aldric at 5,4: Shallow 0/5, Deep 0/5 DOWNED, 4 AP, 3 cards in hand, defends with parry; Harried 1, Crippled 2
   [P] Pomeroy at 14,2: Health 6/6, 4 AP | Bramble 11 m, Tansy 11 m, Wren 12 m
```

### 16

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "heal Aldric 1 deep" "talk GUARDIAN ANGEL! Aldric stays up on 1 Deep (now used up for him). He's Crippled 2, Exhausted (no Shallow), and grappled: Gristle has him. While grappled, attacks against Parry or Dodge of BOTH of them have Good Luck. Speed 0 for both. Wren, you're up." "say That Guardian Angel cast saved Aldric on the very first swing. Table does not track Guardian Angel or grapple, so I am. Great moment." "end Gristle" "wait"
```

```text
[GM, call 14 of 90, Cinda's turn, round 1]
--- while you were busy ---
Oatcake: "Wren: I'll Harry the big one hard so everything after me gets piles of Good Luck. Tansy's bomb follows. Hang on Aldric!"
Oatcake: Wren uses Battle Maneuver
Oatcake: Wren flips 9H QH (Luck +1) against Gristle: 12+7 = 19, hits. Suits: H H. Gristle is Harried once for defending.
Oatcake: Gristle gets Harried 4 (now 5)
Oatcake: Gristle gets Crippled 3 (now 3)
Oatcake: Gristle takes 5 physical damage, loses 0 Health
Oatcake: Wren uses Battle Maneuver
Oatcake: Wren flips 5C 10D (Luck +1) against Gristle: 10+3 = 13, hits with 2 Extra Successes. Suits: C D. Gristle is Harried once for defending.
Oatcake: Wren Sifts 3
Oatcake: Wren plays QS on Wren's flip: 10+3 = 13, hits with 3 Extra Successes. Suits: C D S.
Oatcake: Gristle takes 8 physical damage, loses 3 Health
Oatcake: "Wren: Gristle is Harried and Crippled, and it soaks 5 Physical, so steel barely scratches. Jaffa, it is already Crippled, so no need to hex it. Healing Aldric is a great use of Bramble, step to 4,5 and you are next to him."
Oatcake: Wren's turn ends. Now Bramble (round 1).
Jaffa: Bramble moves 1 m to 4,5 (1 AP, 3 left)
Jaffa: Bramble discards JC
Jaffa: Bramble spends 1 AP on Healing Magic on Aldric (2 left)
Jaffa: Aldric heals 1 Shallow: Shallow 1, Deep 1
Jaffa: Bramble spends 2 AP on Heroic Inspiration (0 left)
Jaffa: Aldric gets Protected 4 (now 4)
Jaffa: Bramble uses Heroic Inspiration
Jaffa: "Bramble sings Aldric a very loud song about not dying. He gets 1 Shallow back (not Exhausted now) and Protected 4."
Jaffa: Bramble's turn ends. Now Tansy (round 1).
Oatcake: "Tansy: Excuse me, this was a healing potion. Catch!"
Oatcake: Tansy spends 1 AP on taking the potion off her belt (3 left)
Oatcake: Tansy spends 1 AP on Reformulate, potion into Bottled Fire (2 left)
Oatcake: Tansy uses Reformulate
Oatcake: Wren uses Healing Potion
Oatcake: Tansy flips AH 9C 10H 5C 8C 3D 6D AD (Luck +7) against Gristle: 10+0 = 10, misses. Suits: H C H C C D D D. Gristle is Harried once for defending.
Oatcake: Wren plays QC over 10H on Tansy's flip: 12+0 = 12, hits with 6 Extra Successes. Suits: H C H C C D D D C.
Oatcake: Gristle takes 15 fire damage, loses 12 Health
Oatcake: "Tansy: That was a potion, three gambles, a borrowed Queen and a LOT of fire."
Oatcake: Tansy's turn ends. Now Cinda (round 1).
---
Aldric heals 1 Deep: Shallow 0, Deep 1
(said)
(noted)
Gristle's turn ends. Now Wren (round 1).
== Round 1 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,...P....#
  3 #..T~....,,........#
  4 #...~AG..==........#
  5 #...B....==........#
  6 #........,,...C....#
  7 #........,,........#
  8 ####################
   [G] Gristle at 6,4: Health 10/25, 4 AP; Harried 7, Crippled 3 | Bramble 2 m, Aldric 1 m, Tansy 3 m, Wren 4 m
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 3 cards in hand, defends with dodge
   [B] Bramble at 4,5: Shallow 2/5, Deep 5/5, 4 AP, 1 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
>> [C] Cinda at 14,6: Health 7/7, 4 AP | Bramble 10 m, Aldric 9 m, Tansy 11 m, Wren 12 m
   [A] Aldric at 5,4: Shallow 1/5, Deep 1/5, 4 AP, 3 cards in hand, defends with parry; Harried 1, Crippled 2, Protected 4
   [P] Pomeroy at 14,2: Health 6/6, 4 AP | Bramble 10 m, Aldric 9 m, Tansy 11 m, Wren 12 m
```

### 17

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "draw Wren 1" "talk Great turn. Fix from me: Bottled Fire is vs Dodge (9), not Parry, so Tansy's 10 already hit and Wren's QC was wasted; Wren draws 1 back. Also from 2,2 the cart sits between Wren and Gristle: Light Cover, 1 Bad Luck from now on." "talk Also: Bramble's second Healing Magic gives Aldric a fresh Guardian Angel (my reading). Cinda skips onto the bridge: Ooh, you're already a bit crispy!" "move Cinda 10,5" "move Cinda 9,5" "flip Cinda 5 vs Aldric dodge suit hearts good 3 ap 2" "hit: damage Aldric 6+es fire" "hit: give Aldric vulnerable 2" "look"
```

```text
[GM, call 15 of 90, Cinda's turn, round 1]
Wren draws 7C
(said)
(said)
Cinda moves 4 m to 10,5 (1 AP, 3 left)
Cinda moves 1 m to 9,5 (1 AP, 2 left)
Cinda flips 7H KS JH 6D (Luck +3) against Aldric: 13+5 = 18, hits with 2 Extra Successes. Suits: H S H D. Aldric is Harried once for defending.
Aldric takes 8 fire damage, loses 4 Health (4 stopped by Protected). Aldric IS DOWN (Resist 0)
Aldric gets Vulnerable 2 (now 2)
== Round 1 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,...P....#
  3 #..T~....,,........#
  4 #...~.G..==........#
  5 #...B....C=........#
  6 #........,,........#
  7 #........,,........#
  8 ####################
   [G] Gristle at 6,4: Health 10/25, 4 AP; Harried 7, Crippled 3 | Bramble 2 m, Tansy 3 m, Wren 4 m
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with dodge
   [B] Bramble at 4,5: Shallow 2/5, Deep 5/5, 4 AP, 1 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
>> [C] Cinda at 9,5: Health 7/7, 0 AP | Bramble 5 m, Tansy 6 m, Wren 7 m
   [A] Aldric at 5,4: Shallow 0/5, Deep 0/5 DOWNED, 4 AP, 3 cards in hand, defends with parry; Harried 2, Crippled 2, Vulnerable 2
   [P] Pomeroy at 14,2: Health 6/6, 4 AP | Bramble 10 m, Tansy 11 m, Wren 12 m
```

### 18

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "heal Aldric 1 deep" "talk Second Guardian Angel pops: Aldric holds on at 1 Deep. No more left on him. He's Exhausted again (Bad Luck on all flips, attacks on him Good Luck), still grappled, Crippled 2, Vulnerable 2. Jaffa, Aldric's up." "say Guardian Angel has fired twice in round 1. Recasting Healing Magic re-arms it, as written. Looks very strong for 1 AP and 1 card. Also the table used Gristle's Parry for a grenade that says vs Dodge." "end Cinda" "wait"
```

```text
[GM, call 16 of 90, Aldric's turn, round 1]
--- while you were busy ---
Jaffa: Aldric uses Battle Maneuver
Jaffa: "Aldric, bleeding and livid, swings at the big one. Battle Maneuver!"
Jaffa: Aldric flips KC AD 5H 7C 2S 5S 7D 9H (Luck +7) against Gristle: 13+2 = 15, hits with 4 Extra Successes. Suits: C D H C S S D H. Gristle is Harried once for defending.
Jaffa: Gristle takes 11 physical damage, loses 6 Health
Jaffa: Aldric gets Protected 3 (now 3)
Jaffa: (to GM) "Aldric's Battle Maneuver hit, so Lodestone can Push Gristle up to 6 m. Am I allowed to skip the push (or push 0 m) so he stays in reach for a second swing? And if I do push, does that end the grapple?"
---
Aldric heals 1 Deep: Shallow 0, Deep 1
(said)
(noted)
Cinda's turn ends. Now Aldric (round 1).
```

### 19

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "rules Push" "rules Forced Movement" "rules Shift" "rules Taunted"
```

```text
[GM, call 17 of 90, Aldric's turn, round 1]
# Pushing the Pace
If the whole party agrees, they can push the pace, and the leg covers half again as much ground as normal. Nobody takes a Scout, Search, or Stealth action that leg, since everyone is focused on speed, and any complication the GM has building catches up with the party with nothing done to soften it.
Nothing about "Forced Movement" in the book.
# Shift
Shifting is like moving, with two exceptions. Nobody may take any Interrupt actions to the movement, and when you Shift you ignore Difficult Terrain.
# Taunted Fleeting
While you have any stacks of this, you have Bad Luck on any non-friendly actions which do not target the creature who Taunted you.

If you are already Taunted by another creature, remove those stacks of Taunted. If you are already Frightened of the creature who Taunted you, remove those stacks of Frightened.

If the creature who Taunted you is incapacitated or otherwise removed from combat, remove all stacks of Taunted from yourself.
```

### 20

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "talk Jaffa: yes, push any distance up to 6, including 0 (my ruling, Shove says up to). A push would not end the grapple anyway: you'd both move, half the distance. Also don't forget Distracting: with 2 Hearts, Gristle is Taunted 3 by you. Enter it with give Gristle taunted 3 from Aldric." "say Couldn't find a Push entry: rules Push only gave Pushing the Pace. Ruled Lodestone's Push can be 0. Sturdy plus grapple halving, not needed yet." "wait"
```

```text
[GM, call 18 of 90, Aldric's turn, round 1]
--- while you were busy ---
Jaffa: Gristle gets Taunted 3 (now 3)
Jaffa: "Thanks GM. No push then, Gristle stays right here. Aldric, grinning horribly, swings again: Oi! Look at ME!"
Jaffa: Aldric flips JH KS 5D AC 7H 9D 9S 10H (Luck +7) against Gristle: 13+2 = 15, hits with 4 Extra Successes. Suits: H S D C H D S H. Gristle is Harried once for defending.
---
(said)
(noted)
```

### 21

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "wait"
```

```text
[GM, call 19 of 90, Pomeroy's turn, round 1]
--- while you were busy ---
Jaffa: Gristle takes 11 physical damage, loses 6 Health. Gristle IS DOWN
Jaffa: "GRISTLE IS DOWN! Aldric, on 1 Deep, felled the ogre. Two mages left."
Jaffa: Aldric's turn ends: Harried clears, Crippled down to 1, Vulnerable down to 1. Now Pomeroy (round 1).
---
== Round 1 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,...P....#
  3 #..T~....,,........#
  4 #...~A...==........#
  5 #...B....C=........#
  6 #........,,........#
  7 #........,,........#
  8 ####################
   [G] Gristle at 6,4: DOWN; Harried 9, Crippled 3, Taunted 3 (by Aldric)
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with dodge
   [B] Bramble at 4,5: Shallow 2/5, Deep 5/5, 4 AP, 1 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
   [C] Cinda at 9,5: Health 7/7, 4 AP | Bramble 5 m, Aldric 4 m, Tansy 6 m, Wren 7 m
   [A] Aldric at 5,4: Shallow 0/5, Deep 1/5 EXHAUSTED, 4 AP, 3 cards in hand, defends with parry; Crippled 1, Vulnerable 1, Protected 3
>> [P] Pomeroy at 14,2: Health 6/6, 4 AP | Bramble 10 m, Aldric 9 m, Tansy 11 m, Wren 12 m
```

### 22

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "talk Gristle is DOWN and lets go. Pomeroy: My ogre! Do you know what he cost? He hustles onto the bridge and lobs a fireball at Aldric. Bramble is adjacent, so she's caught too." "move Pomeroy 11,3" "move Pomeroy 9,4" "flip Pomeroy 7 vs Aldric dodge suit hearts good 2 ap 2" "hit: damage Aldric 5+es fire" "flip Pomeroy 7 vs Bramble dodge suit hearts good 1" "hit: damage Bramble 5+es fire" "look"
```

```text
[GM, call 20 of 90, Pomeroy's turn, round 1]
--- while you were busy ---
Oatcake: "ALDRIC!! That was magnificent. Ogre down!"
---
(said)
Pomeroy moves 3 m to 11,3 (1 AP, 3 left)
Pomeroy moves 2 m to 9,4 (1 AP, 2 left)
Pomeroy flips 6C 3D 7S (Luck +2) against Aldric: 7+7 = 14, misses. Suits: C D S. Aldric is Harried once for defending.
Pomeroy flips 7D 9H (Luck +1) against Bramble: 9+7 = 16, hits with 1 Extra Success. Suits: D H. Bramble is Harried once for defending.
Bramble takes 6 fire damage, loses 3 Health: Shallow 0, Deep 4, EXHAUSTED (Resist 3)
== Round 1 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,........#
  3 #..T~....,,........#
  4 #...~A...P=........#
  5 #...B....C=........#
  6 #........,,........#
  7 #........,,........#
  8 ####################
   [G] Gristle at 6,4: DOWN; Harried 9, Crippled 3, Taunted 3 (by Aldric)
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with dodge
   [B] Bramble at 4,5: Shallow 0/5, Deep 4/5 EXHAUSTED, 4 AP, 1 cards in hand, defends with dodge; Harried 1
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
   [C] Cinda at 9,5: Health 7/7, 4 AP | Bramble 5 m, Aldric 4 m, Tansy 6 m, Wren 7 m
   [A] Aldric at 5,4: Shallow 0/5, Deep 1/5 EXHAUSTED, 4 AP, 3 cards in hand, defends with parry; Crippled 1, Vulnerable 1, Protected 3, Harried 1
>> [P] Pomeroy at 9,4: Health 6/6, 0 AP | Bramble 5 m, Aldric 4 m, Tansy 6 m, Wren 7 m
```

### 23

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "end Pomeroy" "talk Aldric ducks the blast; Bramble does not: Shallow gone, so she is Exhausted. Grapple's over, Aldric can move. Round 2. Pomeroy: Surrender the coin and nobody else gets toasted!" "say Round 1 recap: ogre dead in one round, mostly thanks to Harried stacking (9 by the end, so 7+ Good Luck flips). That felt huge and also a bit silly." "wait"
```

```text
[GM, call 21 of 90, Cinda's turn, round 2]
--- while you were busy ---
Oatcake: "Wren: Feinting Pomeroy so he is wide open for Aldric too. Bramble, do not stand next to Aldric more than you must, they like two for one."
Oatcake: Wren uses Feint
Oatcake: Wren flips 7H 2S (Luck -1) against Pomeroy: 2+7 = 9, misses. Suits: H S C D D.
Oatcake: Wren plays 7D over 2S on Wren's flip: 7+7 = 14, hits with 1 Extra Success. Suits: H S C D D D.
Oatcake: Pomeroy gets Harried 6 (now 6)
Oatcake: Wren enters Eagle Eyes
Oatcake: Wren flips KD 3D 5H 6C 10C KC 8H KS (Luck +7) against Pomeroy: 13+3 = 16, hits with 3 Extra Successes. Suits: D D H C C C H S. Pomeroy is Harried once for defending.
Oatcake: Pomeroy takes 8 physical damage, loses 5 Health
Oatcake: Wren's turn ends. Now Bramble (round 2).
Jaffa: Bramble discards QS
Jaffa: Bramble spends 1 AP on Healing Magic on Aldric (3 left)
Jaffa: Aldric heals 1 Shallow: Shallow 1, Deep 1
Jaffa: "My last card goes on Aldric: 1 Shallow, not Exhausted, fresh Guardian Angel. Then Bramble tells Cinda what she thinks of her hat, and ducks behind the casks."
Jaffa: Bramble uses Admonishment
Jaffa: Bramble flips 8D against Cinda: 8+6 = 14, hits. Suits: D.
Jaffa: Cinda gets Crippled 5 (now 5)
Jaffa: Bramble moves 1 m to 3,4 (1 AP, 1 left)
Jaffa: Bramble's turn ends: Harried clears. Now Tansy (round 2).
Oatcake: "Tansy: No more bombs, so it is the throwing knife. Running in!"
Oatcake: Tansy moves 4 m to 7,3 (1 AP, 3 left)
Oatcake: Tansy flips JD JC 8S 3C 2D JS JH 4S (Luck +7) against Pomeroy: 11+1 = 12, hits with 5 Extra Successes. Suits: D C S C D S H S. Pomeroy is Harried once for defending.
Oatcake: Pomeroy takes 9 physical damage, loses 6 Health. Pomeroy IS DOWN
Oatcake: Tansy moves 4 m to 3,3 (1 AP, 0 left)
Oatcake: "Two down! Just the lady with the hat left. Tansy runs back behind the cart."
Oatcake: Tansy's turn ends. Now Cinda (round 2).
---
Pomeroy's turn ends. Now Wren (round 2).
(said)
(noted)
== Round 2 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,........#
  3 #..T~....,,........#
  4 #..B~A...==........#
  5 #........C=........#
  6 #........,,........#
  7 #........,,........#
  8 ####################
   [G] Gristle at 6,4: DOWN; Harried 9, Crippled 3, Taunted 3 (by Aldric)
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 3 cards in hand, defends with dodge, in Eagle Eyes
   [B] Bramble at 3,4: Shallow 0/5, Deep 4/5 EXHAUSTED, 4 AP, 0 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
>> [C] Cinda at 9,5: Health 7/7, 4 AP; Crippled 5 | Bramble 6 m, Aldric 4 m, Tansy 6 m, Wren 7 m
   [A] Aldric at 5,4: Shallow 1/5, Deep 1/5, 4 AP, 3 cards in hand, defends with parry; Crippled 1, Vulnerable 1, Protected 3, Harried 1
   [P] Pomeroy at 9,4: DOWN; Harried 8
```

### 24

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "talk Cinda looks at the ogre, then Pomeroy, then Aldric still standing. She blows out her fingers and puts both hands up. Okay! OKAY! Keep your coin. Please don't stab me, I only just got this hat." "talk Do you accept her surrender? Also, two rules notes for later: Bramble was Exhausted for Admonishment, so it needed Bad Luck; and Light Cover only matters vs Dodge or Parry, not Feint's Vigilant." "wait"
```

```text
[GM, call 22 of 90, Cinda's turn, round 2]
(said)
(said)
== Round 2 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,........#
  3 #..T~....,,........#
  4 #..B~A...==........#
  5 #........C=........#
  6 #........,,........#
  7 #........,,........#
  8 ####################
   [G] Gristle at 6,4: DOWN; Harried 9, Crippled 3, Taunted 3 (by Aldric)
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 3 cards in hand, defends with dodge, in Eagle Eyes
   [B] Bramble at 3,4: Shallow 0/5, Deep 4/5 EXHAUSTED, 4 AP, 0 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
>> [C] Cinda at 9,5: Health 7/7, 4 AP; Crippled 5 | Bramble 6 m, Aldric 4 m, Tansy 6 m, Wren 7 m
   [A] Aldric at 5,4: Shallow 1/5, Deep 1/5, 4 AP, 3 cards in hand, defends with parry; Crippled 1, Vulnerable 1, Protected 3, Harried 1
   [P] Pomeroy at 9,4: DOWN; Harried 8
```

### 25

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "wait"
```

```text
[GM, call 23 of 90, Cinda's turn, round 2]
== Round 2 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,........#
  3 #..T~....,,........#
  4 #..B~A...==........#
  5 #........C=........#
  6 #........,,........#
  7 #........,,........#
  8 ####################
   [G] Gristle at 6,4: DOWN; Harried 9, Crippled 3, Taunted 3 (by Aldric)
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 3 cards in hand, defends with dodge, in Eagle Eyes
   [B] Bramble at 3,4: Shallow 0/5, Deep 4/5 EXHAUSTED, 4 AP, 0 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
>> [C] Cinda at 9,5: Health 7/7, 4 AP; Crippled 5 | Bramble 6 m, Aldric 4 m, Tansy 6 m, Wren 7 m
   [A] Aldric at 5,4: Shallow 1/5, Deep 1/5, 4 AP, 3 cards in hand, defends with parry; Crippled 1, Vulnerable 1, Protected 3, Harried 1
   [P] Pomeroy at 9,4: DOWN; Harried 8
```

### 26

```text
T="python3 /home/user/biscuit/projects/flagonquest/table/table.py /tmp/claude-0/s/136320117975/scratchpad/bridge GM"; $T "talk The mages' purse changes hands the other way. Cinda is let go with her hat, the bridge is yours. Great fight, both of you!" "finish Party wins in round 2: Gristle and Pomeroy down, Cinda surrenders. All four party members standing." "say Fight finished. Fun to run: two Guardian Angel saves and a potion turned into a grenade. Table issues seen: sift suits seemed to carry into Wrens next flip; grenade used Parry though it says vs Dodge." "look"
```

```text
[GM, call 24 of 90]
(said)
THE FIGHT IS OVER. Party wins in round 2: Gristle and Pomeroy down, Cinda surrenders. All four party members standing.
(noted)
== Round 2 == The toll bridge. One square is 1 m. # trees, too thick to go through. , the stream, knee deep: 1 degree of Difficult Terrain. = the bridge. ~ the cart (nobody can stand there; Light Cover)
    01234567890123456789
  0 ####################
  1 #........,,........#
  2 #.W......,,........#
  3 #..T~....,,........#
  4 #..B~A...==........#
  5 #........C=........#
  6 #........,,........#
  7 #........,,........#
  8 ####################
   [G] Gristle at 6,4: DOWN; Harried 9, Crippled 3, Taunted 3 (by Aldric)
   [W] Wren at 2,2: Shallow 5/5, Deep 5/5, 4 AP, 3 cards in hand, defends with dodge, in Eagle Eyes
   [B] Bramble at 3,4: Shallow 0/5, Deep 4/5 EXHAUSTED, 4 AP, 0 cards in hand, defends with dodge
   [T] Tansy at 3,3: Shallow 4/5, Deep 1/5, 4 AP, 9 cards in hand, defends with dodge
   [C] Cinda at 9,5: Health 7/7, 4 AP; Crippled 5 | Bramble 6 m, Aldric 4 m, Tansy 6 m, Wren 7 m
   [A] Aldric at 5,4: Shallow 1/5, Deep 1/5, 4 AP, 3 cards in hand, defends with parry; Crippled 1, Vulnerable 1, Protected 3, Harried 1
   [P] Pomeroy at 9,4: DOWN; Harried 8
```

## Said

**Report from Biscuit (GM)**

**Fight:** The party won in round 2. Gristle grabbed Aldric and dropped him, and Guardian Angel kept him up. Cinda dropped him again, and a fresh Angel saved him again. Tansy turned a healing potion into a fire grenade, Aldric felled the ogre, Tansy's knife downed Pomeroy, and Cinda surrendered.

**Looked up:** Combat, effects, Luck, Health, Table Rulings, healing items and Techniques, all the sheets.

**Couldn't find:** which Techniques accept Medicinal Supplies, a quick use for Tansy's herbs, or a Push entry.

**Rulings I made up:**
- Supplies don't pay for Healing Magic.
- Guardian Angel cast before the fight holds, and recasting re-arms it.
- A potion can be Reformulated into Bottled Fire.
- Lodestone can push 0 m.
- Wren drew a card to replace a wasted Queen.

**Mistakes:**
- The grenade went against Parry, though it says Dodge.
- I didn't say cart cover only affects Dodge and Parry attacks. Wren applied it to Feint and spent a card she didn't need.
- Bramble's Admonishment missed its Bad Luck, and I never fixed it.

**Hard to track:** Luck from stacked effects, Guardian Angel and the grapple. Sifted suits also seemed to carry into Wren's next flip; worth checking.

**Enemy pages:** clear on targets and attacks. They didn't say when anyone gives up.

**Verdict:** Too easy, mostly because Harried stacked to 9. Aldric still came close to going down, and it was fun to run.

**Drawings**

```
          THE POTION THAT WASN'T

       o            .  * .
      /|\  ~~()~>  * BOOM *    \O/  <- ogre
      / \           ' * '       |
     Tansy                     / \
   ____________________[=BRIDGE=]______
```
Tansy took a healing drink, made it explode, and took 12 Health off Gristle. "That was a potion."

**Next time:** name the defense on every attack, and check for Exhausted before each flip.

I kept the drawing and note here and wrote no files.
