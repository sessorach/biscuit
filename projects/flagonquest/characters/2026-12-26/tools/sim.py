"""sim.py <show|night|first|sample|sample2> <runs> [1 for enemies a Level up]: the parties in the flagonquest simulator. Needs compare.py next to it."""
import sys,json,os
sys.path[:0]=['/home/user/flagonquest/design/enemy_sim/experiments/biscuits',__import__('os').path.dirname(__file__)]
import compare as C, biscuit_check as b, statistics as st
os.makedirs('/tmp/fq/builds',exist_ok=True)
W={'Dot Marlowe':('Dot','1H Light Melee','Back-liner'),'El Ganso Dorado':('Ganso','Unarmed','Diver'),'Bodo Ladle':('Bodo','1H Heavy Melee','Diver'),'Tilly Stubbs':('Tilly','Light Thrown','Back-liner'),
'Mab Turnsod':('Mab','2H Heavy Melee','Diver'),'Inspector Ambrose Tuck':('Tuck','1H Light Melee','Skirmisher'),'Hob Deal':('Hob','1H Light Melee','Skirmisher'),'Verity Quill':('Verity','1H Light Melee','Diver')}
for g,n,d in C.C:
  if g!='new': continue
  s,w,p=W[n]; seen=set(); inv=[]
  for e in d['inventory']:
    if e.get('equipped'):
      if e['itemId'] not in seen: seen.add(e['itemId']); inv.append({'id':e['itemId'],'qty':1})
  te=[]
  for i,l,gr,pk in C.tl(d):
    x={'id':i,'name':C.T[i]['name'],'xp':0 if gr else 2*l,'level':l}
    if pk: x['features']=[{'name':C.F[k]['feature_name'],'count':v} for k,v in pk.items()]
    if not gr: te.append(x)
  o={k:d[k] for k in ('charName','charConcept','xpBudget','statPoints','skillPoints','charNotes','noteRows','customTechniques','backgroundType','sheetSectionOrder','enabledSupplements','gold')}
  o.update(backgrounds=d['selectedBackgrounds'],inventory=inv,customItems=[],customMaterials=[],customAttacks=[],techniques=te)
  f=f'/tmp/fq/builds/{s.lower()}.json'; json.dump(o,open(f,'w'),indent=1); b.ROWS[s]=(f,w,p)
import techniques as TQ
U={W[n][0]:[C.T[i]['name'] for i,l,g_,p in C.tl(d) if i in TQ.DEFERRED and not g_] for g,n,d in C.C if g=='new'}
_r=b.rows
def rows():
  x=_r()
  for k,v in U.items(): x[k]['Unmodeled']=', '.join(v)
  return x
b.rows=rows
P={'show':['Ganso','Dot','Bodo','Tilly'],'night':['Mab','Verity','Hob','Tuck'],'first':['Aldric','Bramble','Tansy','Wren Latchkey'],'sample':b.SAMPLE,'sample2':['Browndog','Carrick','Ashleigh','Beornhard']}
which,n=sys.argv[1],int(sys.argv[2]); up=int(sys.argv[3]) if len(sys.argv)>3 else 0
if up:
  _be=b.se.build_encounter; b.se.build_encounter=lambda x:_be([y.replace('@1','@2') for y in x])
r=b.play(P[which],n); al=[x for fs in r.values() for x in fs]
print(which,P[which],'enemies +%d'%up,'| wins',{k:round(100*st.mean(x[0] for x in v)) for k,v in r.items()},'all',round(100*st.mean(x[0] for x in al)),'rounds',round(st.mean(x[1] for x in al),2),[ (k,round(st.mean(x[3].get(k,0) for x in al),1)) for k,v in al[0][3].items() if isinstance(v,(int,float)) and k not in('rounds','seed')])
if which in('show','night') and not up: print({k:v for k,v in U.items() if k in P[which]})
