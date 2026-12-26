#!/usr/bin/env python3
"""One page with all the test fights on it, maps and all. python3 page.py (run build.py first)"""
import html, json, os, re
from fights import FIGHTS
H = os.path.dirname(os.path.abspath(__file__)); esc = html.escape; PCS = {'Browndog': 'B', 'Ashleigh': 'A', 'Sable': 'S', 'Beornhard': 'E'}
sim = json.load(open(f'{H}/sim.json')); data = {f['id']: json.load(open(f"{H}/encounters/{f['id']}.json")) for f in FIGHTS}
ORDER = ['plank', 'foundry', 'volcano', 'barn', 'bear', 'retreat', 'temple', 'crypt', 'flame', 'rivals', 'golem', 'whale']  # which to run first
#         floor, wall, solid, soft ground
LOOK = {'plank': ('#a9b0b8', '#4a525c', '#6f7884', '#ddd2b8'), 'foundry': ('#c9a58c', '#5a3527', '#7a5a4b', '#c9a58c'), 'volcano': ('#a58d86', '#46302d', '#6d5650', '#f0b48a'), 'barn': ('#e3c98f', '#7a4a22', '#b98b45', '#e3c98f'),
        'bear': ('#eef4f8', '#9db4c4', '#8a6a4c', '#bfe0ef'), 'retreat': ('#a9ba86', '#4e6140', '#7b5b3d', '#8d7450'), 'temple': ('#d9cdb4', '#8c7a5a', '#a08e6c', '#c99b4a'), 'crypt': ('#b3aea6', '#57524c', '#8b857b', '#b3aea6'),
        'flame': ('#cbbd96', '#5d5233', '#8d8263', '#ffe36e'), 'rivals': ('#d3c4bd', '#75605a', '#f2e9df', '#d3c4bd'), 'golem': ('#cfd3c4', '#6a7060', '#969c8a', '#cfd3c4'), 'whale': ('#d99a94', '#8a3f45', '#f0dccb', '#5f8f68')}


def fill(k, c):
    floor, wall, solid, soft = LOOK[k]
    return {'#': wall, '~': solid, 'X': '#e2471f' if k == 'volcano' else '#ffb000' if k == 'flame' else '#1b1a1f', 'l': '#ffd84a' if k == 'foundry' else soft, 'o': '#5b8f3c', 'w': '#f6d9e8'}.get(c, soft)


def board(k):
    e = data[k]; rows = e['map']['rows']; w, h = len(rows[0]), len(rows); floor, wall, solid, soft = LOOK[k]
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Map of {esc(e["name"])}"><rect width="{w}" height="{h}" fill="{floor}"/>']
    for y, r in enumerate(rows):
        for m in re.finditer(r'#+|X+|,+|=+|v+|l+|o+', r):
            o.append(f'<rect x="{m.start()}" y="{y}" width="{len(m[0])}" height="1.02" fill="{fill(k, m[0][0])}"/>')
        o += [f'<rect x="{x + .1}" y="{y + .1}" width=".8" height=".8" rx=".18" fill="{solid}" stroke="#0003" stroke-width=".05"/>' for x, c in enumerate(r) if c == '~']
        o += [f'<g transform="translate({x + .5} {y + .5})"><circle r=".42" fill="#f6d9e8" stroke="#7a2350" stroke-width=".08"/><text y=".2" fill="#7a2350">w</text></g>' for x, c in enumerate(r) if c == 'w']
    o.append(f'<path d="{"".join(f"M{x} 0V{h}" for x in range(1, w))}{"".join(f"M0 {y}H{w}" for y in range(1, h))}" stroke="#0002" stroke-width=".025"/>')
    for n, (x, y) in [*e['party_at'].items(), *((n, f['pos']) for n, f in e['foes'].items())]:
        pc = n in PCS; o.append(f'<g transform="translate({x + .5} {y + .5})"><circle r=".46" fill="{"#fff" if pc else "#b3261e"}" stroke="{"#14262b" if pc else "#fff"}" stroke-width=".08"/><text y=".21" fill="{"#14262b" if pc else "#fff"}">{PCS.get(n) or e["foes"][n]["mark"]}</text></g>')
    return ''.join(o) + '</svg>'


def fight(i, k):
    f = next(x for x in FIGHTS if x['id'] == k); e = data[k]; s = sim[k]
    foes = ''.join(f'<li><i>{x["mark"]}</i><b>{esc(n)}</b> {x["manual"]}, {x["health"]} Health</li>' for n, x in e['foes'].items())
    key = ''.join(f'<span><u style="background:{fill(k, t[0])}"></u>{esc(t[2].upper() + t[3:].rstrip("."))}</span>' for t in re.split(r'(?<=\.) (?=[~=,Xvlow] )', f['key']))
    return f'''<section id="{k}"><div class="in"><div class="map">{board(k)}<p class="key">{key}</p><h3>Against</h3><ul>{foes}</ul></div><div><h2>{esc(f["name"])}</h2><p class="ask">{esc(f["asks"])}</p><p>{esc(f["why"])}</p>
<h3>What's different here</h3><p>{esc(f["rule"])}{' <b>Only the GM knows:</b> ' + esc(f["secret"]) if f.get("secret") else ''}</p><h3>What we'd watch</h3><p>{esc(f["watch"])}</p></div><p class="sim">On open ground the simulator's party wins {s["wins"]}%, with somebody Down in {s["someone_down"]}%, in about {s["rounds"]:.0f} rounds. From <i>{esc(f["of"])}</i> by {esc(f["by"])}, CC {f["lic"]}.</p></div></section>'''


CSS = '''
:root{color-scheme:light dark;--bg:light-dark(#fff,#15191c);--alt:light-dark(#f3efe6,#1d2327);--ink:light-dark(#1d2226,#ecebe6);--soft:light-dark(#555f64,#aab2b4);--line:light-dark(#0002,#fff3)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 "Alegreya Sans","Gill Sans",Candara,sans-serif;font-variant-numeric:lining-nums;overflow-x:clip}
.in{max-width:1240px;margin:auto}header,section{padding:clamp(28px,4vw,52px) max(5vw,16px)}header{background:#6b1f1a;color:#fff4e6}
header .in{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(20px,3vw,48px);align-items:center}
h1,h2,h3{font-weight:800;line-height:1.08;margin:0 0 .4em;text-wrap:balance}h1{font-size:clamp(34px,4.6vw,52px)}h2{font-size:clamp(27px,3vw,36px)}h3{font-size:18px;margin-top:18px}p{margin:0 0 .7em;max-width:66ch}
svg{display:block;width:100%;height:auto;border-radius:6px}svg text{font:800 .6px "Alegreya Sans",sans-serif;text-anchor:middle}
section .in{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:8px clamp(24px,3vw,48px);align-items:start}section:nth-of-type(even){background:var(--alt)}
.ask{font-size:21px;line-height:1.3;font-weight:700}.key,.sim{font-size:15px;color:var(--soft);margin-top:10px}.key{display:grid;gap:4px;max-width:none}.key span{display:flex;gap:8px}.key u{flex:none;width:18px;height:18px;margin-top:2px;border-radius:4px;border:1px solid #0005}.map ul{columns:2 240px}.map li{break-inside:avoid}.sim{grid-column:1/-1;max-width:none;border-top:1px solid var(--line);padding-top:10px}
ul{list-style:none;margin:0;padding:0}li{padding:4px 0}li i{display:inline-block;width:24px;height:24px;line-height:24px;border-radius:50%;background:#b3261e;color:#fff;font-style:normal;font-weight:800;text-align:center;font-size:15px;margin-inline-end:8px}
nav{display:flex;flex-wrap:wrap;gap:0 20px;margin-top:10px}nav a{color:inherit;min-height:44px;display:inline-flex;align-items:center}a:focus-visible{outline:3px solid #ffce3a;outline-offset:2px}
@media(max-width:899px){header .in,section .in{grid-template-columns:minmax(0,1fr)}}
'''
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>A dozen test fights</title>
<meta name="claude:search" content="Twelve tabletop battle maps for playtesting FlagonQuest at Level 3, each with its enemies, special rule and the question it asks, mostly about how Taunts hold up. An encounter book or combat test bed. You scroll through the maps or jump to one by name.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@400;700;800&display=swap"><style>{CSS}</style></head><body>
<header><div class="in"><div><h1>A dozen test fights</h1><p>Each one puts a Taunt somewhere it might not work. They're all for the same Level 3 party, and ready to deal.</p><p><b>I'd run the first three first.</b> Those are where a Taunted enemy has a real reason to do something else. The rest are in the order I'd get to them.</p><p>White is the party: Browndog (B), Ashleigh (A), Sable (S) and Beornhard (E). Red is everybody else.</p><nav>{''.join(f'<a href="#{k}">{esc(data[k]["name"])}</a>' for k in ORDER)}</nav></div>{board('volcano')}</div></header>
<main>{''.join(fight(i, k) for i, k in enumerate(ORDER))}</main></body></html>'''
open(f'{H}/index.html', 'w').write(page); print(len(page))
