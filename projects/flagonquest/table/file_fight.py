#!/usr/bin/env python3
"""File a finished game: the readable story, everybody's reports, their drawings and the raw record.

    python3 file_fight.py <table folder> <out folder under fights/> <title> <folder of agent-*.jsonl> <agent id>=<GM or player> ...

Then run tools/render_chats.py for the chats and tools/art_index.py for the art page.
"""
import datetime, json, os, re, shutil, sys
T, OUT, TITLE, RAW, *WHO = sys.argv[1:]
ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../art'); day = datetime.date.today().isoformat()
os.makedirs(OUT, exist_ok=True)
for f in ('state.json', 'audit.jsonl', 'remarks.md', 'thoughts.jsonl', 'transcript.txt'):
    if os.path.exists(f'{T}/{f}'): shutil.copy(f'{T}/{f}', OUT)
s = json.load(open(f'{T}/state.json')); out = [f'# {TITLE}', '', '*Everything that happened at the table, in order.*', '']; rnd = None
for i, l in enumerate(s['log']):
    t = l['text']; out += [f"**{l['who']}:** *{t}*  " if t[0] in '"(' or i == 0 else f'{t}  ']
    m = re.search(r'\(round (\d+)\)\.$', t); r = '1' if t.startswith('Reflex:') else m and m[1]
    if r and (r != rnd or t.startswith('Reflex:')): rnd = r; out += ['', f'## Round {r}', '']
open(f'{OUT}/FIGHT.md', 'w').write('\n'.join(out) + '\n')
for w in WHO:
    a, n = w.split('='); best = ''
    for line in open(f'{RAW}/agent-{a}.jsonl'):
        m = json.loads(line).get('message') or {}
        for x in (m.get('content') or []) if m.get('role') == 'assistant' else ():
            v = (x.get('text') or (x.get('input') or {}).get('message') or '') if isinstance(x, dict) else ''
            if isinstance(v, str) and len(v) > 600: best = v
    name = 'The GM' if n == 'GM' else n; open(f'{OUT}/report-{n.lower()}.md', 'w').write(f"# {name}'s report\n\n{best.strip()}\n")
    pic = re.search(r'```\w*\n(.*?)```', best, re.S)
    if not pic: print(n, 'no drawing'); continue
    body = pic[1].rstrip().split('\n')
    while body and not body[0].strip(): body.pop(0)
    title = ' '.join(w.capitalize() for w in body.pop(0).split()) if body[0].strip().isupper() and re.fullmatch(r"[A-Z0-9 ,.'()!?-]+", body[0].strip()) else TITLE
    note = best[pic.end():].strip().split('\n\n')[0].strip('*')
    slug = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
    open(f'{ART}/{day}-flagonquest-{slug}.md', 'w').write(f"# {title}\n\n*{name}, FlagonQuest, {TITLE[0].lower() + TITLE[1:]}*\n\n```\n" + '\n'.join(body).strip('\n') + f'\n```\n\n{note}\n'); print(n, '|', title, '|', note[:60])
