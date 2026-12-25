# Biscuit GMs the kennels fight

Started 2026-12-25 17:36 UTC. Numbers are his calls, with what came back under each.

## Told

```text
You're the GM tonight. Run `cat /home/user/biscuit/projects/flagonquest/prompts/fight-gm.md` and do what it says. TABLE is /tmp/claude-0/s/136320117975/scratchpad/kennels. The table command only changes the game, so using it is fine. The party's fresh: a good night's sleep and full hands.
```

### 1

```text
cat /home/user/biscuit/projects/flagonquest/prompts/fight-gm.md
```

```text
You're Biscuit, and tonight you're the GM. At this table your name's **GM**. Your first command, once: `cat /home/user/biscuit/BISCUIT.md`. That's who you are. After that, use only the table command below. Don't read or change any other files.

The game's FlagonQuest, a tabletop roleplaying game played with a deck of cards. You've got the rulebook, one page about tonight's fight, and you've never met the person who wrote it. We want to know if somebody in your spot can run a fight the way the book means it. There are two players with two characters each. `look` shows who's got who.

## The table

`python3 /home/user/biscuit/projects/flagonquest/table/table.py TABLE GM "action" "action" ...`

Each action goes in its own quotes, and they happen in order. `help` lists them all. The ones you'll use most:

- `rules <heading>` opens the book: `rules Combat` is the whole chapter, `rules Common Effects` is what the effects do, `rules Harried` is one entry. **Read those two first,** and the bits about Good and Bad Luck and Health. `rules Table Rulings` is answers to things the book leaves open, and `rules <Technique or item>` works too
- `sheet <enemy>` is one enemy's page. Only you can see it. `sheet <character>` works too, when you want to know what a player's doing. `look` is the whole table
- `start` flips Reflex for everybody and begins round 1
- `flip Hodge 5 vs Aldric suit hearts good 1 ap 2` is an attack: his Accuracy, who he's after, and any Luck. For enemies use suit hearts, and each Extra Success is 1 more damage
- `hit: damage Aldric 8+es physical` and `hit: give Aldric crippled 2` only happen if that flip hit, so you can put a whole turn in one call
- `end Hodge` finishes his turn, then `wait` hangs on till you're needed

**The table does:** shuffling, adding up, taking Resist off damage, making whoever defends with Parry or Dodge Harried, ticking effects down at the end of a turn, and AP. **You and the players do:** everything else. It won't tell you when Luck applies, when somebody's out of reach, or when a rule's been forgotten. `look` shows what everybody's suffering from, so check it before you flip.

Don't use dollar signs, backticks or double quotes inside an action.

## How to run it

- Everybody's heard the opening. `talk` to set the scene in a line or two, tell them to do anything they need to before it starts, `wait` for them to say they're ready, then `start`.
- Play all the enemies. Each makes one attack a turn, and moves with what's left. Each page says who they like to go after. Play them to win: they come to the party, they don't wait to be shot at, and they gang up when it's smart. Give them a voice now and then with `talk`. Short.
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
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "help" "rules Combat" "rules Common Effects"
```

```text
[GM, call 1 of 90]
look (the whole table) | sheet <name> | rules <heading or words> | hand <name>
talk <what you say out loud> | ask <GM or player> <question> | say <a remark for the people who made this, private> | wait
move <name> <x,y>   one move action, 1 AP. "move <name> <x,y> free" if it costs nothing, "place <name> <x,y>" for a Push or Shift
spend <name> <AP> <on what>   for anything that isn't a move. On a flip you can write "ap 2" instead
flip <name> <bonus> vs <target> <defense> suit <suit> [ap N] [good N] [bad N] [gamble N]   or "vs <number>" for a plain check
    Weapons are against Parry or Dodge, and the defender picks. Grenades and some Spells are Dodge only: write "dodge only"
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
finish <how it ended>   the fight's over, or the night is if there wasn't one
In an adventure: page <heading> (your notes; "page" lists them) | scene <what they see> | track <name> <+1 or a number>, like "track Pressure +1"
fight <name> (puts that fight on the table, then "start") | breather (ten quiet minutes: effects wear off, Techniques come back) | rest (a full night)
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
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "look" "rules Good Luck" "rules Health" "rules Table Rulings"
```

```text
[GM, call 2 of 90]
== Round 0 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #W.........:~~:::::#
  3 #..T.......:F::::::#
  4 #...A......:G:L::::#
  5 #.B...~~...:J:::H::#
  6 #..........:K::~~::#
  7 #..........::::::::#
  8 ####################
   [B] Bramble at 2,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [A] Aldric at 4,4: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry
   [T] Tansy at 3,3: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
   [W] Wren at 1,2: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
   [F] Fang at 12,3: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [G] Gyp at 12,4: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [J] Jet at 12,5: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [K] Knuckles at 12,6: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [L] Lysander at 14,4: Health 6/6, 4 AP | Bramble 12 m, Aldric 10 m, Tansy 11 m, Wren 13 m
   [H] Hum at 16,5: Health 6/6, 4 AP | Bramble 14 m, Aldric 12 m, Tansy 13 m, Wren 15 m
# Good Luck
For each time you have Good Luck on a flip, you get to flip an extra card and then choose which one you want to use for the result.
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
# Table Rulings
House answers for things the book leaves open. They're only for these games until the designer decides.

## Close and adjacent
Close means any of the eight spaces around you. Distances count a diagonal step as 1 meter. Adjacent means the same thing.

## Grenades
Throwing one is an attack, so it takes 2 AP, and it hits one target unless it says otherwise. It uses Acrobatics, against Dodge only. Add any damage your Techniques give your Grenades. Taking one out takes AP like any other item.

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

## Supporting in a fight
You can Support a friend's attack or check in a fight, once a turn each, and it doesn't cost AP. Say so before they flip, and flip something sensible against 11. It has to be something you could really be doing from where you are.

## Pushes
You can always Push less far than the number, or not at all. A Push goes away from you.

## Getting up
Getting up after being healed is free, and you're still holding what you had.

## Medicinal Supplies and raw materials
Supplies only pay for Techniques that say they take them. Turning raw materials into something takes an hour, so not in a ten-minute break.

## Between fights
If you get ten quiet minutes, everything that's once an encounter comes back and all your effects wear off. Health and cards don't come back by themselves. You can use healing Techniques and items as much as your cards and supplies allow.
```

### 5

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "sheet Fang" "sheet Gyp" "sheet Jet" "sheet Knuckles" "sheet Lysander" "sheet Hum" "page"
```

```text
Exit code 1
Traceback (most recent call last):
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 455, in <module>
    if __name__ == '__main__': main()
                               ~~~~^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 442, in main
    try: o = t.do(a)
             ~~~~^^^
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 150, in do
    return fn(arg)
  File "/home/user/biscuit/projects/flagonquest/table/table.py", line 392, in do_page
    self.gm(); secs = re.split(r'^## ', open(f'{self.dir}/adventure.md').read(), flags=re.M)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/claude-0/s/136320117975/scratchpad/kennels/adventure.md'
```

### 6

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "sheet Bramble" "sheet Aldric" "sheet Tansy" "sheet Wren"
```

```text
[GM, call 3 of 90]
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
Action: 2 AP
Target: Any number of allies who can see or hear you
Choose one of the following, 3 [half your Performance Skill Total] times: a target is Protected twice (plus once per extra time targeted); remove a stack of Taunted or Frightened from a target; a target may adjust their position in turn order by 1.
Admonishment
Updated
Encounter
Lv 1
Theurgy Spell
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
Battle Maneuver (Calculated, Half Guard, Distracting, Lodestone)
Encounter
Lv 2
Martial
Buildable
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
Action: 1 AP
Make a weapon attack against the target's Vigilant Defense. Instead of normal effects, if it hits then the target is Harried 3 + [Diamonds] times.
Battle Maneuver (Harrying, Wing Clip)
Encounter
Lv 2
Martial
Buildable
Action: 2 AP
Make a weapon attack.
Harrying ×3 — If the attack hits or is Parried, the target is Harried 4 + [Diamonds] times.
Wing Clip ×3 — If the attack hits, the target is Crippled 3 + [Clubs] times.
Battle Maneuver (Blade of Four Fates, Calculated)
Encounter
Lv 2
Martial
Buildable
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

### 7

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "sheet Fang" "sheet Gyp" "sheet Jet" "sheet Knuckles" "sheet Lysander" "sheet Hum"
```

```text
[GM, call 4 of 90]
--- while you were busy ---
Jaffa: "Jaffa here: I have Bramble and Aldric. It's a kennel, so I'm guessing dogs that gang up. My plan: we hold by the lantern, let them come into the light. Aldric tanks and Taunts, Bramble Cripples and patches. Wren, shoot the hummer or whoever is giving orders when you can see them. Tansy, fire is light, right?"
---
Fang: Parry 13, Dodge 13, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 3. Speed 6.
A hound. Runs down whoever looks softest and hangs on. If its handlers fall, it runs.
Attack (2 AP): a bite, +7 vs Parry or Dodge, Close. If it hits, it deals 5 Physical damage, and the hound is grappling the target (rules Grapple).

Gyp: Parry 13, Dodge 13, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 3. Speed 6.
A hound. The same as Fang.

Jet: Parry 13, Dodge 13, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 3. Speed 6.
A hound. The same as Fang.

Knuckles: Parry 13, Dodge 13, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 3. Speed 6.
A hound. The same as Fang, but proud of himself.

Lysander: Parry 13, Dodge 12, Vital 10, Mental 8, Vigilant 10. Resist 4 Physical, 3 everything else. Health 6. Speed 4.
The one with the glaive. Goes for whoever's nearest, with a lot of spinning.
Attack (2 AP): a glaive, +5 vs Parry or Dodge, Close. If it hits, it deals 8 Physical damage and the target is Slowed twice.

Hum: Parry 8, Dodge 11, Vital 8, Mental 13, Vigilant 12. Resist 3 Physical, 3 everything else. Health 6. Speed 3.
The one humming. Stays in the dark and keeps away from everybody. Can't Parry.
Attack (2 AP): a swamp-light curse, a Spell, +9 vs Dodge only, range 4. Takes aim, so it always has Good Luck. If it hits, it deals 4 Fire damage, and the target is Crippled four times, Slowed twice and Vulnerable twice.
Moves by Shifting, so nobody can Interrupt it.
```

### 8

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "rules light" "talk Christmas night in the kennel yard. Behind the woodpiles it is pitch dark, something is humming out there, and four hounds are getting up. Do anything you need to do before it starts, then tell me you're ready." "wait"
```

```text
[GM, call 5 of 90]
--- while you were busy ---
Oatcake: Wren discards 4C 6H
Oatcake: "Oatcake here, running Tansy and Wren. Tansy starts with her throwing knife in one hand and a Bottled Fire in the other. Plan: Wren piles Harried on a dog, we all jump on it. Dogs in the dark get Light Cover, so let them come into the light or we light them up. Ready!"
Oatcake: (to GM) "Where exactly is the lantern on the gatepost and how far does it light? Can one of us take it down and carry or throw it? And if Bottled Fire hits a woodpile, does it catch and light the yard?"
---
# Light Cover
Light Cover gives Bad Luck on attacks against Dodge or Parry, as well as flips to see you.

Light Cover is provided by something that covers about half of your body, such as a crate or table, usually around 1 meter tall. It also includes obscurement such as a moderate fog.
(said)
```

### 9

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "talk Lantern ruling: it hangs on the gatepost behind you at 0,4 and everything up to column 10 is lit. 1 AP to lift it down, it takes a hand, and it lights anybody within 4 m of whoever carries it. 2 AP to throw it up to 6 m, then it lights 3 m around where it lands. Bottled Fire thrown at a woodpile (flip vs 8) sets it alight and lights 3 m around it." "say Neither my pages nor look told me where the gatepost lantern is or how far it reaches, and fire on woodpiles is not covered. I made all of it up. The players heard about a lantern in an opening I never saw." "wait"
```

```text
[GM, call 6 of 90]
--- while you were busy ---
Jaffa: "Sounds good. Everything left of column 10 is lit, so let them come to us. Light a woodpile with a bottle if the hummer hides back there. Aldric and Bramble ready!"
---
(said)
(noted)
(nobody's needed you yet, so "wait" again)
```

### 10

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "look" "start" "look"
```

```text
[GM, call 7 of 90, Tansy's turn, round 1]
== Round 0 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #W.........:~~:::::#
  3 #..T.......:F::::::#
  4 #...A......:G:L::::#
  5 #.B...~~...:J:::H::#
  6 #..........:K::~~::#
  7 #..........::::::::#
  8 ####################
   [B] Bramble at 2,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [A] Aldric at 4,4: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry
   [T] Tansy at 3,3: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
   [W] Wren at 1,2: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [F] Fang at 12,3: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [G] Gyp at 12,4: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [J] Jet at 12,5: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [K] Knuckles at 12,6: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [L] Lysander at 14,4: Health 6/6, 4 AP | Bramble 12 m, Aldric 10 m, Tansy 11 m, Wren 13 m
   [H] Hum at 16,5: Health 6/6, 4 AP | Bramble 14 m, Aldric 12 m, Tansy 13 m, Wren 15 m
Reflex: Tansy 16, Hum 15, Wren 14, Bramble 14, Knuckles 14, Jet 11, Aldric 11, Fang 9, Lysander 7, Gyp 6. Tansy goes first.
== Round 1 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #W.........:~~:::::#
  3 #..T.......:F::::::#
  4 #...A......:G:L::::#
  5 #.B...~~...:J:::H::#
  6 #..........:K::~~::#
  7 #..........::::::::#
  8 ####################
>> [T] Tansy at 3,3: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
   [H] Hum at 16,5: Health 6/6, 4 AP | Bramble 14 m, Aldric 12 m, Tansy 13 m, Wren 15 m
   [W] Wren at 1,2: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [B] Bramble at 2,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [K] Knuckles at 12,6: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [J] Jet at 12,5: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [A] Aldric at 4,4: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry
   [F] Fang at 12,3: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [L] Lysander at 14,4: Health 6/6, 4 AP | Bramble 12 m, Aldric 10 m, Tansy 11 m, Wren 13 m
   [G] Gyp at 12,4: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
```

### 11

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "wait"
```

```text
[GM, call 8 of 90, Hum's turn, round 1]
--- while you were busy ---
Oatcake: Tansy moves 3 m to 6,3 (1 AP, 3 left)
Oatcake: "Tansy trots out and lobs a Bottled Fire into the woodpile at 12,2. Should light three dogs and the tall one for Wren. Then she legs it back."
Oatcake: Tansy flips 6S: 6+6 = 12, succeeds. Suits: S.
Oatcake: Tansy uses Bottled Fire
Oatcake: Tansy moves 3 m to 3,4 (1 AP, 0 left)
Oatcake: "Woodpile at 12,2 is burning: everything within 3 m of it is lit (x 9 to 15, rows 1 to 5). Wren shoots next chance. Knuckles at 12,6 is still in the dark."
Oatcake: Tansy's turn ends. Now Hum (round 1).
---
== Round 1 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #W.........:~~:::::#
  3 #..........:F::::::#
  4 #..TA......:G:L::::#
  5 #.B...~~...:J:::H::#
  6 #..........:K::~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge
>> [H] Hum at 16,5: Health 6/6, 4 AP | Bramble 14 m, Aldric 12 m, Tansy 13 m, Wren 15 m
   [W] Wren at 1,2: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [B] Bramble at 2,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [K] Knuckles at 12,6: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [J] Jet at 12,5: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [A] Aldric at 4,4: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry
   [F] Fang at 12,3: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [L] Lysander at 14,4: Health 6/6, 4 AP | Bramble 12 m, Aldric 10 m, Tansy 11 m, Wren 13 m
   [G] Gyp at 12,4: Health 3/3, 4 AP | Bramble 10 m, Aldric 8 m, Tansy 9 m, Wren 11 m
```

### 12

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "move Hum 13,6" "talk Hum: mmm-hmm-hmmm. Something small and pale drifts sideways out of the firelight, still humming." "say Loved the Bottled Fire into the woodpile, a player turning the dark against me on turn one. Hum only reaches 4 m and starts 12 m off, so its first turn is just creeping forward." "end Hum" "wait"
```

```text
[GM, call 9 of 90, Knuckles's turn, round 1]
--- while you were busy ---
Oatcake: "Wren shoots Gyp (he goes last, so Harried sticks longest): Harrying shot with Eagle Eyes."
Oatcake: Wren flips 10S 8D 6S (Luck +2) against Gyp: 10+7 = 17, hits with 2 Extra Successes. Suits: S D S. Gyp is Harried once for defending.
Oatcake: Wren uses Battle Maneuver Harrying
Oatcake: Gyp takes 7 physical damage, loses 3 Health. Gyp IS DOWN
Oatcake: Gyp gets Harried 5 (now 6)
Oatcake: "Gyp is DOWN in one arrow. Hounds have 3 Health. Bramble, Aldric: they're soft, hit them."
Oatcake: Wren's turn ends. Now Bramble (round 1).
Jaffa: Bramble moves 1 m to 3,5 (1 AP, 3 left)
Jaffa: Bramble spends 2 AP on Heroic Inspiration (1 left)
Jaffa: Bramble uses Heroic Inspiration
Jaffa: Aldric gets Protected 3 (now 3)
Jaffa: Tansy gets Protected 2 (now 2)
Jaffa: "Bramble strikes up the Drowned Dog shanty, badly on purpose. Aldric gets 3 Protected, Tansy 2."
Jaffa: Bramble's turn ends. Now Knuckles (round 1).
---
Hum moves 3 m to 13,6 (1 AP, 3 left)
(said)
(noted)
Hum's turn ends. Now Wren (round 1).
== Round 1 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #W.........:~~:::::#
  3 #..........:F::::::#
  4 #..TA......:::L::::#
  5 #..B..~~...:J::::::#
  6 #..........:KH:~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge; Protected 2
   [H] Hum at 13,6: Health 6/6, 4 AP | Bramble 10 m, Aldric 9 m, Tansy 10 m, Wren 12 m
   [W] Wren at 1,2: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [B] Bramble at 3,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
>> [K] Knuckles at 12,6: Health 3/3, 4 AP | Bramble 9 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [J] Jet at 12,5: Health 3/3, 4 AP | Bramble 9 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [A] Aldric at 4,4: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry; Protected 3
   [F] Fang at 12,3: Health 3/3, 4 AP | Bramble 9 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [L] Lysander at 14,4: Health 6/6, 4 AP | Bramble 11 m, Aldric 10 m, Tansy 11 m, Wren 13 m
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 13

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "move Knuckles 7,3" "move Knuckles 2,2" "talk Knuckles trots right past the knight, very pleased with himself, straight for the one with the bow." "flip Knuckles 7 vs Wren suit hearts ap 2" "hit: damage Wren 5+es physical" "look"
```

```text
[GM, call 10 of 90, Knuckles's turn, round 1]
Knuckles moves 5 m to 7,3 (1 AP, 3 left)
Knuckles moves 5 m to 2,2 (1 AP, 2 left)
(said)
Knuckles flips 3S against Wren: 3+7 = 10, misses. Suits: S. Wren is Harried once for defending.
== Round 1 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #WK........:~~:::::#
  3 #..........:F::::::#
  4 #..TA......:::L::::#
  5 #..B..~~...:J::::::#
  6 #..........::H:~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge; Protected 2
   [H] Hum at 13,6: Health 6/6, 4 AP | Bramble 10 m, Aldric 9 m, Tansy 10 m, Wren 12 m
   [W] Wren at 1,2: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge; Harried 1
   [B] Bramble at 3,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
>> [K] Knuckles at 2,2: Health 3/3, 0 AP | Bramble 3 m, Aldric 2 m, Tansy 2 m, Wren 1 m
   [J] Jet at 12,5: Health 3/3, 4 AP | Bramble 9 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [A] Aldric at 4,4: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with parry; Protected 3
   [F] Fang at 12,3: Health 3/3, 4 AP | Bramble 9 m, Aldric 8 m, Tansy 9 m, Wren 11 m
   [L] Lysander at 14,4: Health 6/6, 4 AP | Bramble 11 m, Aldric 10 m, Tansy 11 m, Wren 13 m
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 14

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "end Knuckles" "move Jet 7,2" "move Jet 2,1" "flip Jet 7 vs Wren suit hearts ap 2 good 1" "hit: damage Wren 5+es physical"
```

```text
[GM, call 11 of 90, Jet's turn, round 1]
Knuckles's turn ends. Now Jet (round 1).
Jet moves 5 m to 7,2 (1 AP, 3 left)
Jet moves 5 m to 2,1 (1 AP, 2 left)
Jet flips KC QH (Luck +1) against Wren: 13+7 = 20, hits with 1 Extra Success. Suits: C H. Wren is Harried once for defending.
Wren takes 6 physical damage, loses 5 Health: Shallow 0, Deep 5, EXHAUSTED (Resist 1)
```

### 15

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "talk Jet has Wren by the sleeve and is not letting go. Wren is grappled: no walking, no two-handed bow, and everyone gets Good Luck against both Wren and Jet. 2 AP to try to break free. Wren is also out of Shallow Health, so Bad Luck on everything." "end Jet" "wait"
```

```text
[GM, call 12 of 90, Fang's turn, round 1]
--- while you were busy ---
Jaffa: Aldric moves 2 m to 3,2 (1 AP, 3 left)
Jaffa: Aldric flips 4D 3S 2C (Luck +2) against Jet: 4+6 = 10, misses. Suits: D S C. Jet is Harried once for defending.
Jaffa: Aldric uses Battle Maneuver
Jaffa: "Aldric: Unhand my archer, you mutt."
Jaffa: Aldric plays 10D over 4D on Aldric's flip: 10+6 = 16, hits with 1 Extra Success. Suits: D S C D.
Jaffa: Jet takes 8 physical damage, loses 4 Health. Jet IS DOWN
Jaffa: Aldric gets Protected 2 (now 5)
Jaffa: Jet gets Taunted 1 (now 1)
Jaffa: Aldric flips 10H against Knuckles: 10+6 = 16, hits with 1 Extra Success. Suits: H.
Jaffa: Aldric uses Challenge
Jaffa: Knuckles gets Taunted 6 (now 6)
Jaffa: "Jet's dead, Wren you're loose. Knuckles is mine now (Taunt 6). Come stand near me and Bramble will patch you next turn."
Jaffa: Aldric's turn ends: Protected down to 4. Now Fang (round 1).
---
(said)
Jet's turn ends. Now Aldric (round 1).
== Round 1 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #WKA.......:~~:::::#
  3 #..........:F::::::#
  4 #..T.......:::L::::#
  5 #..B..~~...::::::::#
  6 #..........::H:~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge; Protected 2
   [H] Hum at 13,6: Health 6/6, 4 AP | Bramble 10 m, Aldric 10 m, Tansy 10 m, Wren 12 m
   [W] Wren at 1,2: Shallow 0/5, Deep 5/5 EXHAUSTED, 4 AP, 8 cards in hand, defends with dodge; Harried 2
   [B] Bramble at 3,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [K] Knuckles at 2,2: Health 3/3, 4 AP; Taunted 6 (by Aldric) | Bramble 3 m, Aldric 1 m, Tansy 2 m, Wren 1 m
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 3,2: Shallow 5/5, Deep 5/5, 4 AP, 3 cards in hand, defends with parry; Protected 4
>> [F] Fang at 12,3: Health 3/3, 4 AP | Bramble 9 m, Aldric 9 m, Tansy 9 m, Wren 11 m
   [L] Lysander at 14,4: Health 6/6, 4 AP | Bramble 11 m, Aldric 11 m, Tansy 11 m, Wren 13 m
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 16

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "move Fang 6,3" "move Fang 1,3" "talk Fang smells an easy one and goes round everybody to get her." "flip Fang 7 vs Wren suit hearts ap 2 good 3" "hit: damage Wren 5+es physical" "look"
```

```text
[GM, call 13 of 90, Fang's turn, round 1]
Fang moves 6 m to 6,3 (1 AP, 3 left)
Fang moves 5 m to 1,3 (1 AP, 2 left)
(said)
Fang flips 3H 6C 5H QC (Luck +3) against Wren: 12+7 = 19, hits with 2 Extra Successes. Suits: H C H C. Wren is Harried once for defending.
Wren takes 7 physical damage, loses 6 Health. Wren IS DOWN (Resist 1)
== Round 1 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #.KA.......:~~:::::#
  3 #F.........::::::::#
  4 #..T.......:::L::::#
  5 #..B..~~...::::::::#
  6 #..........::H:~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 10 cards in hand, defends with dodge; Protected 2
   [H] Hum at 13,6: Health 6/6, 4 AP | Bramble 10 m, Aldric 10 m, Tansy 10 m
   [W] Wren at 1,2: Shallow 0/5, Deep 0/5 DOWNED, 4 AP, 8 cards in hand, defends with dodge; Harried 3
   [B] Bramble at 3,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [K] Knuckles at 2,2: Health 3/3, 4 AP; Taunted 6 (by Aldric) | Bramble 3 m, Aldric 1 m, Tansy 2 m
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 3,2: Shallow 5/5, Deep 5/5, 4 AP, 3 cards in hand, defends with parry; Protected 4
>> [F] Fang at 1,3: Health 3/3, 0 AP | Bramble 2 m, Aldric 2 m, Tansy 2 m
   [L] Lysander at 14,4: Health 6/6, 4 AP | Bramble 11 m, Aldric 11 m, Tansy 11 m
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 17

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "end Fang" "move Lysander 10,4" "move Lysander 6,4" "talk Lysander comes spinning out of the firelight, glaive going round and round. He cannot reach you yet. Yet." "say Wren went from full to Downed before her second turn: two hounds bit her, she was grappled, Exhausted, and the third had Good Luck three times. Ganging up is brutal. It was very exciting and a bit mean." "end Lysander" "wait"
```

```text
[GM, call 14 of 90, Hum's turn, round 2]
--- while you were busy ---
Oatcake: "Wren is down at 1,2, Bramble she is yours (her potion is in her bag if needed). Tansy goes after the glaive man: knife to make him Harried, then fire."
Oatcake: Tansy flips 5S against Lysander: 5+7 = 12, misses. Suits: S. Lysander is Harried once for defending.
Oatcake: Tansy flips 3C 3D (Luck +1) against Lysander: 3+6 = 9, misses. Suits: C D. Lysander is Harried once for defending.
Oatcake: Tansy uses Bottled Fire
Oatcake: Tansy plays QD over 3D on Tansy's flip: 12+6 = 18, hits with 2 Extra Successes. Suits: C D D.
Oatcake: Lysander takes 11 fire damage, loses 8 Health. Lysander IS DOWN
Oatcake: "LYSANDER IS DOWN. Three of six out. Fang is next to Wren, Knuckles is taunted, please finish them."
Oatcake: Tansy's turn ends: Protected down to 1. Now Hum (round 2).
---
Fang's turn ends. Now Lysander (round 1).
Lysander moves 4 m to 10,4 (1 AP, 3 left)
Lysander moves 4 m to 6,4 (1 AP, 2 left)
(said)
(noted)
Lysander's turn ends. Now Tansy (round 2).
== Round 2 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #.KA.......:~~:::::#
  3 #F.........::::::::#
  4 #..T.......::::::::#
  5 #..B..~~...::::::::#
  6 #..........::H:~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 9 cards in hand, defends with dodge; Protected 1
>> [H] Hum at 13,6: Health 6/6, 4 AP | Bramble 10 m, Aldric 10 m, Tansy 10 m
   [W] Wren at 1,2: Shallow 0/5, Deep 0/5 DOWNED, 4 AP, 8 cards in hand, defends with dodge; Harried 3
   [B] Bramble at 3,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [K] Knuckles at 2,2: Health 3/3, 4 AP; Taunted 6 (by Aldric) | Bramble 3 m, Aldric 1 m, Tansy 2 m
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 3,2: Shallow 5/5, Deep 5/5, 4 AP, 3 cards in hand, defends with parry; Protected 4
   [F] Fang at 1,3: Health 3/3, 4 AP | Bramble 2 m, Aldric 2 m, Tansy 2 m
   [L] Lysander at 6,4: DOWN; Harried 2
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 18

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "talk One catch, Tansy: the second bottle had to come out of your belt first, 1 AP. The knife missed anyway, so call that AP spent digging it out. Even without that Harried luck the fire still drops him, so it stands. Great throw." "move Hum 10,6" "move Hum 7,6" "talk Hmm-hmm. The pale thing slides into the light, takes aim at the knight, and hums a marsh light at him." "flip Hum 9 vs Aldric suit hearts ap 2 good 1 dodge only" "hit: damage Aldric 4+es fire" "hit: give Aldric Crippled 4 from Hum" "hit: give Aldric Slowed 2 from Hum" "hit: give Aldric Vulnerable 2 from Hum" "look"
```

```text
[GM, call 15 of 90, Hum's turn, round 2]
(said)
Hum moves 3 m to 10,6 (1 AP, 3 left)
Hum moves 3 m to 7,6 (1 AP, 2 left)
(said)
Hum flips 8D KH (Luck +1) against Aldric: 13+9 = 22, hits with 1 Extra Success. Suits: D H. Aldric is Harried once for defending.
Aldric takes 5 fire damage, loses 1 Health (4 stopped by Protected): Shallow 4, Deep 5 (Resist 0)
Aldric gets Crippled 4 (now 4)
Aldric gets Slowed 2 (now 2)
Aldric gets Vulnerable 2 (now 2)
== Round 2 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #.KA.......:~~:::::#
  3 #F.........::::::::#
  4 #..T.......::::::::#
  5 #..B..~~...::::::::#
  6 #......H...::::~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 9 cards in hand, defends with dodge; Protected 1
>> [H] Hum at 7,6: Health 6/6, 0 AP | Bramble 4 m, Aldric 4 m, Tansy 4 m
   [W] Wren at 1,2: Shallow 0/5, Deep 0/5 DOWNED, 4 AP, 8 cards in hand, defends with dodge; Harried 3
   [B] Bramble at 3,5: Shallow 5/5, Deep 5/5, 4 AP, 8 cards in hand, defends with dodge
   [K] Knuckles at 2,2: Health 3/3, 4 AP; Taunted 6 (by Aldric) | Bramble 3 m, Aldric 1 m, Tansy 2 m
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 3,2: Shallow 4/5, Deep 5/5, 4 AP, 3 cards in hand, defends with parry; Harried 1, Crippled 4, Slowed 2, Vulnerable 2
   [F] Fang at 1,3: Health 3/3, 4 AP | Bramble 2 m, Aldric 2 m, Tansy 2 m
   [L] Lysander at 6,4: DOWN; Harried 2
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 19

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "end Hum" "wait"
```

```text
[GM, call 16 of 90, Knuckles's turn, round 2]
--- while you were busy ---
Jaffa: Bramble moves 2 m to 2,3 (1 AP, 3 left)
Jaffa: Bramble discards 6H
Jaffa: Bramble spends 1 AP on Healing Magic (2 left)
Jaffa: Wren heals 1 Deep: Shallow 0, Deep 1
Jaffa: Wren heals 1 Shallow: Shallow 1, Deep 1
Jaffa: Bramble discards 7H
Jaffa: Bramble spends 1 AP on Healing Magic (1 left)
Jaffa: Wren heals 2 Shallow: Shallow 3, Deep 1
Jaffa: Bramble flips 10C against Fang: 10+6 = 16, hits. Suits: C.
Jaffa: Bramble uses Admonishment
Jaffa: Fang gets Crippled 6 (now 6)
Jaffa: "Up you get, Wren, you have a Guardian Angel now. And you, Fang, you are a VERY bad dog."
Jaffa: Bramble's turn ends. Now Knuckles (round 2).
---
Hum's turn ends. Now Bramble (round 2).
== Round 2 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #WKA.......:~~:::::#
  3 #FB........::::::::#
  4 #..T.......::::::::#
  5 #.....~~...::::::::#
  6 #......H...::::~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 9 cards in hand, defends with dodge; Protected 1
   [H] Hum at 7,6: Health 6/6, 4 AP | Bramble 5 m, Aldric 4 m, Tansy 4 m, Wren 6 m
   [W] Wren at 1,2: Shallow 3/5, Deep 1/5, 4 AP, 8 cards in hand, defends with dodge; Harried 3
   [B] Bramble at 2,3: Shallow 5/5, Deep 5/5, 4 AP, 6 cards in hand, defends with dodge
>> [K] Knuckles at 2,2: Health 3/3, 4 AP; Taunted 6 (by Aldric) | Bramble 1 m, Aldric 1 m, Tansy 2 m, Wren 1 m
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 3,2: Shallow 4/5, Deep 5/5, 4 AP, 3 cards in hand, defends with parry; Harried 1, Crippled 4, Slowed 2, Vulnerable 2
   [F] Fang at 1,3: Health 3/3, 4 AP; Crippled 6 | Bramble 1 m, Aldric 2 m, Tansy 2 m, Wren 1 m
   [L] Lysander at 6,4: DOWN; Harried 2
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 20

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "take Wren Harried all" "talk Wren, your turn went by while you were out cold, so your Harried wears off. Knuckles, still furious at the knight, goes for his leg." "flip Knuckles 7 vs Aldric suit hearts ap 2 good 1" "hit: damage Aldric 5+es physical" "look"
```

```text
[GM, call 17 of 90, Knuckles's turn, round 2]
Wren loses Harried all
(said)
Knuckles flips 9H 8H (Luck +1) against Aldric: 9+7 = 16, hits with 2 Extra Successes. Suits: H H. Aldric is Harried once for defending.
Aldric takes 7 physical damage, loses 5 Health: Shallow 0, Deep 4, EXHAUSTED (Resist 2)
== Round 2 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #WKA.......:~~:::::#
  3 #FB........::::::::#
  4 #..T.......::::::::#
  5 #.....~~...::::::::#
  6 #......H...::::~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 9 cards in hand, defends with dodge; Protected 1
   [H] Hum at 7,6: Health 6/6, 4 AP | Bramble 5 m, Aldric 4 m, Tansy 4 m, Wren 6 m
   [W] Wren at 1,2: Shallow 3/5, Deep 1/5, 4 AP, 8 cards in hand, defends with dodge
   [B] Bramble at 2,3: Shallow 5/5, Deep 5/5, 4 AP, 6 cards in hand, defends with dodge
>> [K] Knuckles at 2,2: Health 3/3, 2 AP; Taunted 6 (by Aldric) | Bramble 1 m, Aldric 1 m, Tansy 2 m, Wren 1 m
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 3,2: Shallow 0/5, Deep 4/5 EXHAUSTED, 4 AP, 3 cards in hand, defends with parry; Harried 2, Crippled 4, Slowed 2, Vulnerable 2
   [F] Fang at 1,3: Health 3/3, 4 AP; Crippled 6 | Bramble 1 m, Aldric 2 m, Tansy 2 m, Wren 1 m
   [L] Lysander at 6,4: DOWN; Harried 2
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 21

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "talk Knuckles has Aldric by the leg. You two are grappling: no moving, Good Luck on attacks against either of you, 2 AP to try to break it. Aldric is also out of Shallow Health, so Exhausted." "end Knuckles" "wait"
```

```text
[GM, call 18 of 90, Fang's turn, round 2]
--- while you were busy ---
Jaffa: Aldric spends 1 AP on Brace (3 left)
Jaffa: Aldric uses Brace
Jaffa: Aldric gets Protected 3 (now 3)
Jaffa: Aldric flips 9D 3H (Luck -1) against Knuckles: 3+6 = 9, misses. Suits: D H. Knuckles is Harried once for defending.
Jaffa: Aldric plays QD over 3H on Aldric's flip: 9+6 = 15, hits. Suits: D H D.
Jaffa: Knuckles takes 7 physical damage, loses 3 Health. Knuckles IS DOWN
Jaffa: Aldric flips 7C AS (Luck -1) against Fang: 1+6 = 7, misses. Suits: C S.
Jaffa: Aldric uses Challenge
Jaffa: "Knuckles down! Only Fang and the hummer left. Tansy, Fang is next to Wren. Aldric is hurting but braced; Bramble patches him next."
Jaffa: Aldric's turn ends: Harried clears, Crippled down to 3, Slowed down to 1, Vulnerable down to 1. Now Fang (round 2).
---
(said)
Knuckles's turn ends: Taunted down to 5. Now Aldric (round 2).
== Round 2 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #W.A.......:~~:::::#
  3 #FB........::::::::#
  4 #..T.......::::::::#
  5 #.....~~...::::::::#
  6 #......H...::::~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 9 cards in hand, defends with dodge; Protected 1
   [H] Hum at 7,6: Health 6/6, 4 AP | Bramble 5 m, Aldric 4 m, Tansy 4 m, Wren 6 m
   [W] Wren at 1,2: Shallow 3/5, Deep 1/5, 4 AP, 8 cards in hand, defends with dodge
   [B] Bramble at 2,3: Shallow 5/5, Deep 5/5, 4 AP, 6 cards in hand, defends with dodge
   [K] Knuckles at 2,2: DOWN; Taunted 5 (by Aldric), Harried 1
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 3,2: Shallow 0/5, Deep 4/5 EXHAUSTED, 4 AP, 2 cards in hand, defends with parry; Crippled 3, Slowed 1, Vulnerable 1, Protected 3
>> [F] Fang at 1,3: Health 3/3, 4 AP; Crippled 6 | Bramble 1 m, Aldric 2 m, Tansy 2 m, Wren 1 m
   [L] Lysander at 6,4: DOWN; Harried 2
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 22

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "talk Fang snaps at Wren again, limping under Bramble's insults." "flip Fang 7 vs Wren suit hearts ap 2 bad 1" "hit: damage Wren 5+es physical" "look"
```

```text
[GM, call 19 of 90, Fang's turn, round 2]
(said)
Fang flips 5S 2H (Luck -1) against Wren: 2+7 = 9, misses. Suits: S H. Wren is Harried once for defending.
== Round 2 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #W.A.......:~~:::::#
  3 #FB........::::::::#
  4 #..T.......::::::::#
  5 #.....~~...::::::::#
  6 #......H...::::~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,4: Shallow 5/5, Deep 5/5, 4 AP, 9 cards in hand, defends with dodge; Protected 1
   [H] Hum at 7,6: Health 6/6, 4 AP | Bramble 5 m, Aldric 4 m, Tansy 4 m, Wren 6 m
   [W] Wren at 1,2: Shallow 3/5, Deep 1/5, 4 AP, 8 cards in hand, defends with dodge; Harried 1
   [B] Bramble at 2,3: Shallow 5/5, Deep 5/5, 4 AP, 6 cards in hand, defends with dodge
   [K] Knuckles at 2,2: DOWN; Taunted 5 (by Aldric), Harried 1
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 3,2: Shallow 0/5, Deep 4/5 EXHAUSTED, 4 AP, 2 cards in hand, defends with parry; Crippled 3, Slowed 1, Vulnerable 1, Protected 3
>> [F] Fang at 1,3: Health 3/3, 2 AP; Crippled 6 | Bramble 1 m, Aldric 2 m, Tansy 2 m, Wren 1 m
   [L] Lysander at 6,4: DOWN; Harried 2
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 23

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "say What I have to hold in my head: who is grappling who (the table has no grapple marker), and whether the Downed still tick. Four down already by round 2, two of theirs and then two more. This is moving fast." "end Fang" "wait"
```

```text
[GM, call 20 of 90, Hum's turn, round 3]
--- while you were busy ---
Oatcake: Tansy moves 2 m to 4,6 (1 AP, 3 left)
Oatcake: "Tansy goes for the hummer with the knife so he is Harried for you. Wren, finish Fang."
Oatcake: Tansy flips 9D against Hum: 9+7 = 16, hits with 1 Extra Success. Suits: D. Hum is Harried once for defending.
Oatcake: Tansy plays 7D on Tansy's flip: 9+7 = 16, hits with 2 Extra Successes. Suits: D D.
Oatcake: Tansy plays 5D on Tansy's flip: 9+7 = 16, hits with 3 Extra Successes. Suits: D D D.
Oatcake: Hum takes 7 physical damage, loses 4 Health
Oatcake: Tansy moves 1 m to 3,5 (1 AP, 0 left)
Oatcake: "Hum is BADLY HURT. One good hit on him ends it."
Oatcake: Tansy's turn ends: Protected ends. Now Hum (round 3).
---
(noted)
Fang's turn ends: Crippled down to 5. Now Tansy (round 3).
== Round 3 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #W.A.......:~~:::::#
  3 #FB........::::::::#
  4 #..........::::::::#
  5 #..T..~~...::::::::#
  6 #......H...::::~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,5: Shallow 5/5, Deep 5/5, 4 AP, 7 cards in hand, defends with dodge
>> [H] Hum at 7,6: Health 2/6, 4 AP; Harried 1 | Bramble 5 m, Aldric 4 m, Tansy 4 m, Wren 6 m
   [W] Wren at 1,2: Shallow 3/5, Deep 1/5, 4 AP, 8 cards in hand, defends with dodge; Harried 1
   [B] Bramble at 2,3: Shallow 5/5, Deep 5/5, 4 AP, 6 cards in hand, defends with dodge
   [K] Knuckles at 2,2: DOWN; Taunted 5 (by Aldric), Harried 1
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 3,2: Shallow 0/5, Deep 4/5 EXHAUSTED, 4 AP, 2 cards in hand, defends with parry; Crippled 3, Slowed 1, Vulnerable 1, Protected 3
   [F] Fang at 1,3: Health 3/3, 4 AP; Crippled 5 | Bramble 1 m, Aldric 2 m, Tansy 2 m, Wren 1 m
   [L] Lysander at 6,4: DOWN; Harried 2
   [G] Gyp at 12,4: DOWN; Harried 6
```

### 24

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "flip Hum 9 vs Tansy suit hearts ap 2 good 1 dodge only" "hit: damage Tansy 4+es fire" "hit: give Tansy Crippled 4 from Hum" "hit: give Tansy Slowed 2 from Hum" "hit: give Tansy Vulnerable 2 from Hum" "talk Hum hisses, spits one more marsh light at the brewer, and drifts backwards into the black." "move Hum 10,7" "move Hum 13,7" "end Hum" "wait"
```

```text
[GM, call 21 of 90, Wren's turn, round 4]
--- while you were busy ---
Oatcake: "Wren feints Hum out in the dark, then takes the big shot."
Oatcake: Wren flips 9D against Hum: 9+7 = 16, hits. Suits: D.
Oatcake: Wren uses Feint
Oatcake: Hum gets Harried 4 (now 4)
Oatcake: Wren Sifts 3
Oatcake: Wren flips 7H KH 7C 5S 9S AH 2D (Luck +6) against Hum: 13+7 = 20, hits with 4 Extra Successes. Suits: H H C S S H D S S C. Hum is Harried once for defending.
Oatcake: Wren uses Battle Maneuver Blade of Four Fates
Oatcake: Hum takes 9 physical damage, loses 6 Health. Hum IS DOWN
Oatcake: "THE HUMMING HAS STOPPED. Seven flips, four Extra Successes. Just Fang left. Who wants him?"
Oatcake: Wren's turn ends: Harried clears. Now Bramble (round 3).
Jaffa: Bramble discards 9H
Jaffa: Bramble spends 1 AP on Healing Magic (3 left)
Jaffa: Aldric heals 2 Shallow: Shallow 2, Deep 4
Jaffa: Bramble discards 10H
Jaffa: Bramble spends 1 AP on Healing Magic (2 left)
Jaffa: Aldric heals 2 Shallow: Shallow 4, Deep 4
Jaffa: Bramble flips KS against Fang: 13+2 = 15, hits with 1 Extra Success. Suits: S. Fang is Harried once for defending.
Jaffa: Fang takes 6 physical damage, loses 2 Health
Jaffa: "Stitches for the knight, then Bramble pokes the dog so it is Harried for him. Finish it, Aldric."
Jaffa: Bramble's turn ends. Now Aldric (round 3).
Jaffa: Aldric moves 1 m to 2,2 (1 AP, 3 left)
Jaffa: Aldric flips 9S against Fang: 9+6 = 15, hits with 1 Extra Success. Suits: S. Fang is Harried once for defending.
Jaffa: Fang takes 8 physical damage, loses 4 Health. Fang IS DOWN
Jaffa: "That is the last dog. Merry Christmas, everyone. Drinks on Aldric, who did this for free ones anyway."
Jaffa: Aldric's turn ends: Crippled down to 2, Slowed ends, Vulnerable ends, Protected down to 2. Now Tansy (round 4).
Oatcake: "Merry Christmas! Good dogs, bad singer. Thanks Jaffa, the patching kept us up. Thanks GM."
Oatcake: Tansy's turn ends: Harried clears, Crippled down to 3, Slowed down to 1, Vulnerable down to 1. Now Wren (round 4).
---
Hum flips 3C 10S (Luck +1) against Tansy: 10+9 = 19, hits. Suits: C S. Tansy is Harried once for defending.
Tansy takes 4 fire damage, loses 4 Health: Shallow 1, Deep 5 (Resist 0)
Tansy gets Crippled 4 (now 4)
Tansy gets Slowed 2 (now 2)
Tansy gets Vulnerable 2 (now 2)
(said)
Hum moves 3 m to 10,7 (1 AP, 1 left)
Hum moves 3 m to 13,7 (1 AP, 0 left)
Hum's turn ends: Harried clears. Now Wren (round 3).
```

### 25

```text
cd /home/user/biscuit/projects/flagonquest/table && python3 table.py /tmp/claude-0/s/136320117975/scratchpad/kennels GM "talk The humming stops, the last dog flops over, and the kennel yard is quiet. Merry Christmas. You win." "say Great ending: Wren got back up, feinted Hum in the dark and put him down with seven flipped cards. Both players used the healing and the Harried setups for each other." "finish The party won early in round 4. All four hounds, Lysander and Hum are Down. Wren was Downed once and healed by Bramble. Nobody in the party died." "look"
```

```text
[GM, call 22 of 90]
--- while you were busy ---
Oatcake: Wren's turn ends. Now Bramble (round 4).
---
(said)
(noted)
THE FIGHT IS OVER. The party won early in round 4. All four hounds, Lysander and Hum are Down. Wren was Downed once and healed by Bramble. Nobody in the party died.
== Round 4 == The kennel yard. One square is 1 m. # wall. ~ woodpiles (nobody can stand there; Light Cover). : dark: anybody standing in it has Light Cover from everybody, unless there's a light on them
    01234567890123456789
  0 ####################
  1 #..........::::::::#
  2 #WA........:~~:::::#
  3 #.B........::::::::#
  4 #..........::::::::#
  5 #..T..~~...::::::::#
  6 #..........::::~~::#
  7 #..........::::::::#
  8 ####################
   [T] Tansy at 3,5: Shallow 1/5, Deep 5/5, 4 AP, 7 cards in hand, defends with dodge; Crippled 3, Slowed 1, Vulnerable 1
   [H] Hum at 13,7: DOWN; Harried 5
   [W] Wren at 1,2: Shallow 3/5, Deep 1/5, 4 AP, 8 cards in hand, defends with dodge
   [B] Bramble at 2,3: Shallow 5/5, Deep 5/5, 4 AP, 4 cards in hand, defends with dodge
   [K] Knuckles at 2,2: DOWN; Taunted 5 (by Aldric), Harried 1
   [J] Jet at 2,1: DOWN; Harried 1, Taunted 1 (by Aldric)
   [A] Aldric at 2,2: Shallow 4/5, Deep 4/5, 4 AP, 2 cards in hand, defends with parry; Crippled 2, Protected 2
   [F] Fang at 1,3: DOWN; Crippled 5, Harried 2
   [L] Lysander at 6,4: DOWN; Harried 2
   [G] Gyp at 12,4: DOWN; Harried 6
The fight is over. Say your last remarks, then write your report.
```

## Said

**GM report**

**How it went:** The party won early in round 4, with all six enemies Down. Two hounds and then a third mobbed Wren, who was Downed before her second turn. Bramble got her up, and she put Hum down in the dark with a seven-card shot. Tansy's Bottled Fire lit the yard and later dropped Lysander.

**Looked up:** Combat, Common Effects, Good Luck, Health, Table Rulings, Light Cover.

**Couldn't find:** where the lantern hangs or how far it lights, or whether woodpiles burn.

**Made up:**
- The lantern is on a gatepost at 0,4, with a 4 m light (never used).
- A bottle sets a woodpile alight, lighting 3 m around it.
- Tansy hadn't drawn her second bottle, so I counted her missed knife's AP as the draw. Lysander still fell.
- Wren's Harried cleared when her turn passed while she was Downed.

**Hard to track:** grapples (I saw no marker), and Good against Bad Luck.

**Enemy pages:** Mostly enough. Hum's doesn't say whom to target. "If its handlers fall" could mean one or both. The hound page could warn that grappling also gives the party Good Luck against the hound.

**Difficulty:** About right. Scary in rounds 1 and 2, then it collapsed quickly. Very fun to run.

**Also:** `page` crashed with a traceback (no `adventure.md`). I tried it once.

**Next time:** Hum should shoot and then back into the dark. It worked until someone had a bow.

**Drawings**

```
          THE BREWER LIGHTS THE YARD

                 )  (  )
                (   ) (  )        . . hmm-hmm . .
               ) ( (   ) )             ( o o )
   o   ___    (__(__)___)__)            ~~~~
  /|\ /___\   /============\      :::::::::::::::
  / \  ~*  ~ ~ ~ ~ ~>  woodpile   :::::::::::::::
             /\_/\    /\_/\    /\_/\
            ( o.o )  ( o.o )  ( o.o )   "oh no"
```
Turn one, Tansy threw fire at the scenery instead of a dog. I hadn't planned for that, and it was my favorite moment.
