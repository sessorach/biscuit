#!/usr/bin/env python3
"""Add up a whole arc, Scene by Scene.  python3 count_arc.py <game folder>"""
import sys
import json,collections as C
s=json.load(open(sys.argv[1]+'/state.json')); L=s['log']; nm=lambda w:s['seats'][w].get('character',w).split()[-1]
tot=C.defaultdict(C.Counter); leads=C.Counter(); dur=[]
best=C.defaultdict(C.Counter); hand=C.defaultdict(C.Counter); goods=C.defaultdict(list)
for sc in range(1,17):
    c=C.Counter(); had=None; fl={}
    for e in (x for x in L if x['scene']==sc):
        k=e.get('kind')
        if k=='round': c['rounds']+=1
        if k=='dry': c['dry']+=1
        if k=='push': c['push']+=1
        if k=='glory': c['glory']+=1
        if k=='guard': c['guard']+=1
        if k=='lose': c['wounds']+=e['wounds']; c['out']+='OUT' in e['text']
        if k=='lead': ld=e['who']; had=e['had']; leads[nm(ld)]+=1; best[nm(ld)][e['skill']]+=1
        if k=='flip':
            who=e['who']
            fl[who]=e
            if not e.get('replaced') and who==ld: goods[sc].append(e['good']-e['bad'])
            if e.get('replaced'): c['swaps']+=1
        if k=='result':
            c[['F','S','X'][e['level']]]+=1; hand[min(had,9)][e['level']]+=1
            for w,x in fl.items():
                if w!=ld: c[['sf','ss','sx'][x['level']]]+=1
            fl={}
    print(sc,dict(c),'good',round(sum(goods[sc])/max(1,len(goods[sc])),1)); tot[(sc-1)//4+1].update(c); tot['all'].update(c)
for k,v in tot.items(): print(k,dict(v))
print(leads); print({k:dict(v) for k,v in best.items()}); print('by cards in hand when leading',{k:dict(hand[k]) for k in sorted(hand)})
xp=C.Counter(); calls=C.defaultdict(C.Counter); poss=C.Counter()
for e in L:
    if e.get('kind')=='call': calls[nm(e['who'])][e['aspect']]+=e['gained']
print({k:dict(v) for k,v in calls.items()})
print({n:(x.get('xp'),x.get('aspects'),x.get('skills')) for n,x in s['seats'].items()})
print('quests done',[e['text'][:110] for e in L if e.get('kind')=='questdone'])
print([ (e['scene'],e['text'][:90]) for e in L if e.get('kind') in('xp','handin')])
print('---')
a=C.defaultdict(C.Counter); byg=C.defaultdict(C.Counter); pol=C.defaultdict(list); flips=0; und=C.Counter(); first=C.Counter(); saved=C.Counter()
for sc in range(1,17):
    n=0; ld=had=None; g=0; lv0=None
    for e in (x for x in L if x['scene']==sc):
        k=e.get('kind')
        if k in('want','help'): n+=1
        if k=='undeclare': und[e['text'].split(' didn')[0]]+=1
        if k=='lead': had,ld=e['had'],e['who']; pol[sc].append(n); n=0; lv0=None
        if k=='flip' and e['who']==ld:
            if not e.get('replaced'): g=e['good']-e['bad']; lv0=e['level']
        if k=='result':
            a['finale' if sc==16 else 'rest']['3' if had==3 else '4+',e['level']]+=1; byg[min(g,6)][e['level']]+=1; first[lv0]+=1
print({k:dict(v) for k,v in a.items()}); print('by net good',{k:dict(byg[k]) for k in sorted(byg)}); print('spotlight before swaps',first)
print('want/help messages per Round',{k:round(sum(v)/len(v),1) for k,v in pol.items()}, 'undeclared',und)
print('scene wounds by who', C.Counter(nm(e['target']) for e in L if e.get('kind')=='lose' and e['wounds'] for _ in range(e['wounds'])))
print('supports by skill',C.Counter((nm(e['who']),e['skill']) for e in L if e.get('kind')=='support'))
print([ (e['scene'],e['text'][:140]) for e in L if e.get('kind')=='questdone' or 'DONE' in e['text']])
print('buys',[e['text'] for e in L if e.get('kind') in('buy','swap')])
