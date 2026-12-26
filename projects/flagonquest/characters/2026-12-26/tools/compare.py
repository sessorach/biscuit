"""Their builds next to the designer's, and a check that each is legal. Paths at the top: the flagonquest clone, and the saves from play-tool in /tmp/fq."""
import json,glob,re,sys
R='/home/user/flagonquest/'
T={x['id']:x for x in json.load(open(R+'data/techniques.json'))}; I={x['id']:x for x in json.load(open(R+'data/items.json'))}; F={x['id']:x for x in json.load(open(R+'data/features.json'))}; B={x['id']:x for x in json.load(open(R+'data/backgrounds.json'))}
ST={'Agility':'Acrobatics Archery Brawl Melee Stealth','Body':'Athletics Awareness Might Presence Resilience','Cunning':'Insight Masquerade Persuasion Streetwise Survival','Mind':'Academics Craft Composure Medicine Mixology','Essence':'Meditation Performance Rapport Sorcery Theurgy'}
STAT={s:k for k,v in ST.items() for s in v.split()}
C=[]
for f in sorted(glob.glob('/tmp/fq/party-?/*/browser.json')):
  for o in json.load(open(f))['origins']:
    for k in o['localStorage']:
      if k['name'].startswith('flagonquest-char-'):
        d=json.loads(k['value']); C.append(('new',d['charName'],d))
for n in 'aldric bramble tansy wren_latchkey'.split(): d=json.load(open(R+f'design/enemy_sim/experiments/biscuits/builds/{n}.json')); C.append(('first',d['charName'],d))
for n in 'hilde browndog carrick jackal felix enith ashleigh sable beornhard hanforth'.split(): d=json.load(open(R+f'design/enemy_sim/builds/{n}.json')); C.append(('designer',d['charName'],d))
def tl(d):
  if 'build' in d: return [(b['id'],(d['configs'].get(b['uid']) or {}).get('level') or T[b['id']]['level_min'],b.get('granted'),(d['configs'].get(b['uid']) or {}).get('picks')) for b in d['build']]
  o=[]
  for t in d['techniques']:
    if t['id'] not in T: print('gone',t); continue
    l=int(re.sub(r'\D','',str(t.get('level'))) or 1); m=T[t['id']]; o.append((t['id'],l if m['level_min']!=m['level_max'] else m['level_min'],t.get('granted') or t.get('xp')==0,t.get('features')))
  return o
if __name__=='__main__':
 for g,n,d in C:
  s,k=d['statPoints'],d['skillPoints']; tot=lambda x:k[x]+s[STAT[x]]
  sx=sum(v*(v+1) for v in s.values()); kx=sum(v*(v+1)//2 for v in k.values()); t=tl(d); tx=sum(2*l for i,l,gr,_ in t if not gr)
  print(f"\n## {g} {n}: stat {sx} skill {kx} tech {tx} = {sx+kx+tx}; {s}; cards {2*(s['Cunning']+s['Mind'])} speed {1+s['Agility']} dodge {8+max(tot('Acrobatics'),tot('Brawl'))} mental {8+tot('Composure')} vital {8+tot('Resilience')} vig {8+tot('Insight')} might {tot('Might')}")
  print('  ',', '.join(f'{a} {v}' for a,v in sorted(k.items(),key=lambda z:-z[1]) if v), '| n skills',sum(v>0 for v in k.values()))
  print('  ',', '.join(f"{T[i]['name']} L{l}{'*' if gr else ''}{[F[x]['feature_name']+str(y) for x,y in p.items()] if isinstance(p,dict) else (p or '')}" for i,l,gr,p in t))
  for i,l,gr,_ in t:
    for pc in T[i].get('prereq_check') or []:
      if pc['type'] in('skill','stat'):
        th=pc['threshold']; need=th.get('base',0) if 'base' in th else l+th.get('level_offset',0)
        have=max((k.get(o,s.get(o,0)) for o in pc['options']),default=0)
        if have<need: print('   !! prereq',T[i]['name'],pc['options'],have,'<',need)
  inv=d.get('inventory',[]); 
  cost=0; out=[]
  for e in inv:
    it=I.get(e.get('itemId') or e.get('id')); q=e.get('qty',1)
    if not it: out.append(str(e)); continue
    c=int((re.match(r'\d+',it['cost'] or '0') or [0])[0]); cost+=c*q; mr=it['might_requirement'] or 0
    out.append(f"{it['name']}x{q}({c}){'E' if e.get('equipped') else ''}"+(f' !!MIGHT {mr}>{tot("Might")}' if mr>tot('Might') else ''))
  print('  ',[B[b]['name'] for b in d.get('selectedBackgrounds') or d.get('backgrounds') or [] if b in B] or d.get('backgrounds'),'gold left',d.get('gold'),'items cost',cost); print('  ',', '.join(out), [c for c in (d.get('customItems') or [])], [c for c in d.get('customMaterials') or []])
