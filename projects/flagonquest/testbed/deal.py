#!/usr/bin/env python3
"""Deal one of the dozen fights, and fill in everybody's instructions for it.

    python3 deal.py <fight, like plank, or a path to a .json with --out> <new table folder> <flagonquest repo> [seed, 1] [--double] [--party <folder of sheets>] [--notebook <folder>] [--out <folder for the prompts>] [--hold <AP>]

--double tries out the designer's idea that ignoring a Taunt or a Fright is Bad Luck twice.
--hold lets everybody hold an attack, for that much AP on top of the attack's own cost.

The instructions come from ../prompts/test-gm.md and test-player.md and go in played/<fight>/prompts/.
"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.dirname(H); DOUBLE = '--double' in sys.argv; args = [a for a in sys.argv[1:] if a != '--double']; HOLD = args.pop(args.index('--hold') + 1) if '--hold' in args else None; args = [a for a in args if a != '--hold']
opt = {k: os.path.abspath(args.pop(args.index(k) + 1)) for k in ('--party', '--notebook', '--out') if k in args}; args = [a for a in args if a not in opt]; fight, table, repo = args[:3]; seed = args[3] if len(args) > 3 else '1'
SEATS = {'Figroll': ('Browndog', "What you like is being the one everybody has to deal with, so the others can get on with it. You've got opinions about where your friends stand, and you say so."), 'Jaffa': ('Ashleigh', "What you like is making somebody else's turn brilliant, and nobody getting left behind. You ask people what they need before you decide, and you speak up when a plan leaves somebody on their own."),
         'Snap': ('Sable', "What you like is a big hit and finishing somebody off. You're impatient. You hate missing a turn, and you'd sooner argue for your plan than go along with a dull one."), 'Oatcake': ('Beornhard', "What you like is a clever spell at the right moment, and you hate wasting one. If you aren't sure how something works, you ask the GM before you cast it.")}
r = subprocess.run([sys.executable, f'{F}/table/new_table.py', table, fight if fight.endswith('.json') else f'{H}/encounters/{fight}.json', repo, *(f'{p}={c}' for p, (c, _) in SEATS.items()), '--party', opt.get('--party', f'{F}/balance/party/A'), '--seed', seed, '--cues', '--brief', '--planning', '--calls', '50'], capture_output=True, text=True)
if r.returncode: raise SystemExit(r.stderr)
if DOUBLE:
    s = json.load(open(f'{table}/state.json')); s['double'] = True; json.dump(s, open(f'{table}/state.json', 'w'))
    open(f'{table}/rules/rulings.md', 'a').write("\n## Taunted and Frightened, tonight\n\nTrying something out: attacking somebody other than whoever Taunted you is Bad Luck twice, not once. So is attacking somebody you're Frightened of. Go by this and not by the book.\n")
BOOK = f"""**Hold an Attack ({HOLD} AP).** On your turn, choose an attack that costs 2 AP or less and targets one creature, and name a trigger you could see or hear. Until your next turn starts, you may make that attack as an Interrupt when the trigger happens, paying its normal cost.

- It happens before the trigger, like any Interrupt. If the trigger is somebody moving, it happens once they've got to where you said, before they do anything else.
- You can hold one attack at a time. You can't move as part of it, and you have to be able to reach and see them when it happens.
- You can let the trigger pass and keep holding. If it never happens, the {HOLD} AP is gone. So is the attack if you go Down.
- Techniques count, and they're only used up if you make the attack. Things that add to an attack, like Raise Spirits, work as usual.
- Anybody can do it, and anybody can see that you're holding, but not what for."""
if HOLD:
    s = json.load(open(f'{table}/state.json')); s['hold'] = int(HOLD); json.dump(s, open(f'{table}/state.json', 'w')); open(f'{table}/rules/rulings.md', 'a').write(f'\n### Hold an Attack\n\n{BOOK}\n')
RULE = "**Tonight's house rule:** ignoring a Taunt is Bad Luck twice, not once. That's for attacking, or doing anything else unfriendly to, anybody except whoever Taunted you. Attacking somebody you're Frightened of is Bad Luck twice as well.\n\n"
print(r.stdout.strip()); out = opt.get('--out', f'{H}/played/{fight}/prompts'); os.makedirs(out, exist_ok=True)
gm = open(f'{F}/prompts/test-gm.md').read().replace('GOAL (one or two sentences: what we want to find out, without saying what we expect).', "The person who makes the game wants to see how a fight like this goes when real people play it.").replace('TABLE', table)
if DOUBLE: gm = gm.replace("1 if they're Taunted and aren't attacking whoever Taunted them, 1 if they're Frightened of the target", "2 if they're Taunted and aren't attacking whoever Taunted them, 2 if they're Frightened of the target").replace('## How to run it\n\n', '## How to run it\n\n' + RULE); assert RULE in gm and '2 if they' in gm
if HOLD:
    gm = gm.replace('## How to run it\n\n', f"""## How to run it

**A new rule tonight.** The person who makes the game is trying it out, and doesn't know if it's any good.

{BOOK}

How it works at this table:

- When a player's holding an attack, your brief says what for. Before an enemy's flip or `end`, the table stops you once a turn and asks whether they've set it off. If they have, or they're about to: `spring Sable`, then `wait`. The player makes the attack, and you carry on from where you were, if your enemy's still up. If they haven't: `unsprung Sable <why>`, and carry on.
- Play fair about it. Your enemies can see somebody taking aim, and not what they're waiting for. If that would make one of them think twice, it does, and `say` so.
- Your enemies can hold attacks too, in place of their attack that turn, if it's what somebody like them would do: `hold Crane his cough at Sable when Sable comes out from behind the tomb`.

"""); assert BOOK in gm
open(f'{out}/gm.md', 'w').write(gm)
for p, (c, likes) in SEATS.items():
    t = open(f'{F}/prompts/test-player.md').read().replace('NOTEBOOK', f"{opt.get('--notebook', F + '/taunts/notebook')}/{c}.md").replace('CHARACTERS (whose they are, and what Level).', "You haven't made these characters: they're Level 3, and they belong to the person who makes the game.")
    t = t.replace('GOAL (one or two sentences: what we want to find out, without saying what we expect).', "They'd like to see how a fight like this goes when real people play it.").replace('MOTIVE', likes).replace('TABLE NAME', f'{table} {p}')
    if DOUBLE: t = t.replace("1 if you're Frightened of them", "2 if you're Frightened of them").replace('## Playing\n\n', '## Playing\n\n' + RULE); assert RULE in t and '2 if you' in t
    if HOLD:
        t = t.replace('## Playing\n\n', f"""## A new rule tonight

The person who makes the game is trying it out, and doesn't know if it's any good. Use it when it looks like the best thing to do, and leave it alone when it doesn't.

{BOOK}

How it works at this table:

- `hold {c} <the attack> when <what sets it off>`, on your turn. It pays the {HOLD} AP. Like `hold {c} my attack at Hatch when Hatch comes round the cart`
- Then `end` and `wait` as usual. If it's set off, `wait` comes back early and says so: flip it with `ap 2`, do the damage, and `wait`. That 2 AP is out of your next turn. Or `pass {c} <why>`
- If an enemy's holding one and you set it off, `spring <enemy>` and `wait`
- **Every turn, say in your private remark whether you'd thought about holding one, and why you did or didn't.** A few words will do

## Playing

"""); assert BOOK in t
    open(f'{out}/{p.lower()}.md', 'w').write(t)
left = [w for f in os.listdir(out) for w in re.findall(r'\b(?:GOAL|MOTIVE|TABLE|NOTEBOOK|CHARACTERS)\b', open(f'{out}/{f}').read())]; assert not left, left
