#!/usr/bin/env python3
"""Turn subagent chats into pages a person can read.

    python3 tools/render_chats.py <folder of agent-*.jsonl> <out folder> [--match biscuit]

Claude Code keeps every subagent's conversation as a .jsonl next to the session's own log
(~/.claude/projects/<project>/<session>/subagents). Those files are mostly plumbing: system
prompts, tool lists, account ids, copies of whatever the user typed in the meantime. This keeps
what Biscuit was told, what he did, what he saw and what he reported, and drops the rest.

Files are named by start time, so they sort in the order they were played. Long ones are split,
because GitHub won't show a page much over 500 KB.
"""
import glob, json, os, re, sys

LIMIT = 380_000
src, out = sys.argv[1:3]
match = sys.argv[sys.argv.index('--match') + 1].lower() if '--match' in sys.argv else ''
REMIND = re.compile(r'<system-reminder.*?</system-reminder[^>]*>', re.S)


def text_of(c):
    if isinstance(c, str): return c
    return '\n'.join(x.get('text', '') for x in c or [] if isinstance(x, dict) and x.get('type') == 'text')


def fence(s):
    n = max([3] + [len(m) + 1 for m in re.findall(r'`{3,}', s)])
    return f"{'`' * n}text\n{s.rstrip()}\n{'`' * n}\n"


def blocks(path):
    turn = 0
    for line in open(path):
        d = json.loads(line); m = d.get('message') or {}; c = m.get('content')
        if d.get('type') == 'user':
            if isinstance(c, str): c = [{'type': 'text', 'text': c}]
            for x in c or []:
                if x.get('type') == 'text':
                    t = REMIND.sub('', x['text']).strip()
                    if t: yield '## Told\n\n' + fence(t)
                elif x.get('type') == 'tool_result':
                    t = REMIND.sub('', text_of(x.get('content'))).strip()
                    if t: yield fence(t)
        elif d.get('type') == 'assistant':
            for x in c or []:
                if x.get('type') == 'text' and x['text'].strip(): yield '## Said\n\n' + x['text'].strip() + '\n'
                elif x.get('type') == 'tool_use':
                    i = x['input']
                    if x['name'] == 'SubagentHandback': yield '## Report\n\n' + str(i.get('message', '')).strip() + '\n'
                    else:
                        turn += 1
                        yield f'### {turn}\n\n' + fence(i.get('command') or i.get('file_path', '') + '\n' + i.get('content', '') or json.dumps(i))


os.makedirs(out, exist_ok=True)
index = []
for f in glob.glob(os.path.join(src, 'agent-*.jsonl')):
    meta = json.load(open(f[:-6] + '.meta.json')) if os.path.exists(f[:-6] + '.meta.json') else {}
    title = meta.get('description', 'chat')
    if match and match not in title.lower(): continue
    when = next((json.loads(l).get('timestamp') for l in open(f) if '"timestamp"' in l), '')
    slug = re.sub(r'[^a-z0-9]+', '-', title.lower().replace("'", '')).strip('-')
    index.append((when, slug, title, f))
index.sort()
rows = []
for when, slug, title, f in index:
    parts, size = [[]], 0
    for b in blocks(f):
        n = len(b.encode())
        if size + n > LIMIT and parts[-1]: parts.append([]); size = 0
        parts[-1].append(b); size += n
    names = [f"{when[:10]}-{when[11:16].replace(':', '')}-{slug}{f'-part-{i + 1}' if len(parts) > 1 else ''}.md" for i in range(len(parts))]
    for i, (name, p) in enumerate(zip(names, parts)):
        head = f"# {title}{f', part {i + 1} of {len(parts)}' if len(parts) > 1 else ''}\n\nStarted {when[:16].replace('T', ' ')} UTC. Numbers are his calls, with what came back under each.\n"
        nav = f"\n[Next part]({names[i + 1]})\n" if i + 1 < len(parts) else ''
        open(os.path.join(out, name), 'w').write(head + '\n' + '\n'.join(p) + nav)
    calls = sum(b.startswith('### ') for p in parts for b in p)
    link = f'[{title}]({names[0]})' + ''.join(f' [{i + 2}]({n})' for i, n in enumerate(names[1:]))
    rows.append(f"| {when[:16].replace('T', ' ')} | {link} | {calls} |")
open(os.path.join(out, 'README.md'), 'w').write('# Chats\n\nEvery conversation in order. A second number after a title is the next part of a long one.\n\n| Started (UTC) | Chat | Calls |\n|---|---|---|\n' + '\n'.join(rows) + '\n')
print(len(rows), 'chats')
