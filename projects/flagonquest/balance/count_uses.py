"""What each Technique did, attack by attack, from the fight logs in fights/.

    python3 count_uses.py

Expected Health, worked out from the odds before the flip and not from how the cards fell. Card swaps from hand aren't counted.
"""
import json,re,collections,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fights')
from math import comb
# rank odds for a flip: need = lowest rank that hits; net luck N; expected Health a hit takes (damage dmg + suit extras - resist), suits 1 in 4 a card
def phit(need,N):
    need=max(1,need); p=max(0,min(13,14-need))/13; k=1+abs(N)
    return 1-(1-p)**k if N>=0 else p**k
def eh(need,N,dmg,res,es=True,g=0):
    k=1+abs(N); m=0
    for j in range(k+1): m+=comb(k,j)*.25**j*.75**(k-j)*max(0,dmg+(g+j if es else 0)-res)
    return phit(need,N)*m
PC={'Sable':(10,6,'physical',True),'Browndog':(9,8,'fire',True),'Beornhard':(9,10,'fire',False)}
FOE={'Hatch':(9,'physical'),'Mudge':(9,'physical'),'Fen':(7,'physical'),'Reed':(7,'physical'),'Vesper':(7,'shadow'),'Gravel':(10,'physical'),'Ram':(9,'physical'),'Cinder':(6,'fire'),'Tully':(8,'physical')}
tot=collections.defaultdict(list)
for t in ('ford-A','ford-B','quarry-A','quarry-B'):
    s=json.load(open(f'{D}/{t}/state.json')); C=s['creatures']; L=[(l['who'],l['text']) for l in s['log']]
    A=[json.loads(x) for x in open(f'{D}/{t}/audit.jsonl')]; A=[a for a in A if a['kind']=='luck' ]; ai=0
    rs=0; prev=None
    for i,(w,x) in enumerate(L):
        m=re.match(r'\w+ spends (\d) AP on Raise Spirits',x)
        if m: rs=1; continue
        m=re.match(r'(\w+) flips (.*?)(?: \(Luck ([+-]\d+)\))? against (\w+): (\d+)([+-]\d+) = \d+, (hits|misses)',x)
        if not m: continue
        n,cards,N,tg,b,bon,hm=m[1],m[2],int(m[3] or 0),m[4],m[5],int(m[6]),m[7]
        while ai<len(A) and (A[ai]['by'],A[ai]['target'])!=(n,tg): ai+=1
        a=A[ai] if ai<len(A) else None; ai+=1
        if a is None: print('noaudit',t,x); continue
        need=C[tg][a['defense']]-bon
        if n in PC:
            acc,d,ty,es=PC[n]; res=C[tg]['resist'][ty]; g=max(0,(acc-bon)//2) if es else 0
            e=eh(need,N,d,res,es,g)
            if rs: 
                e0=eh(need,N-2,d,res,es,g); tot['raise'].append((t,n,tg,N,round(phit(need,N-2),2),round(phit(need,N),2),round(e-e0,2))); rs=0
            rep=(n=='Sable' and prev==(n,tg,'x') )
            tot['att '+n+' '+t].append((round(e,2),hm))
            if n=='Sable' and t.endswith('A'):
                # second flip in a row by Sable at the same target in the same turn is the Repeat
                k=[j for j in range(i-1,max(0,i-9),-1) if re.match(r"\w+'s turn ends",L[j][1]) or re.match(r'Sable flips .* against ',L[j][1])]
                if k and re.match(rf'Sable flips .* against {tg}',L[k[0]][1]): 
                    got=0
                    for j in range(i+1,min(i+5,len(L))):
                        if re.match(r'Sable flips',L[j][1]): break
                        q=re.match(rf'{tg} takes .*loses (\d+) Health',L[j][1])
                        if q: got=int(q[1]); break
                    tot['repeat'].append((t,tg,N,round(phit(need,N),2),round(e,2),'took',got))
        elif n in FOE and tg in PC or tg=='Ashleigh':
            d,ty=FOE.get(n,(0,'physical'))
            if not d: continue
            res=C[tg]['resist'][ty]
            for why in ('taunted by somebody else','crippled'):
                if why in a['bad_from_chips']:
                    e=eh(need,N,d,res); e1=eh(need,N+1,d,res)
                    tot[why].append((t,n,tg,N,a['claimed'],a['good_from_chips'],round(phit(need,N+1),2),round(phit(need,N),2),'saved',round(e1-e,2),hm))
for k,v in tot.items():
    print('\n##',k,len(v))
    if k.startswith('att'): print('expected each',round(sum(x[0] for x in v)/len(v),2),'hits',sum(x[1]=='hits' for x in v)); continue
    for x in v: print(x)
    i={'raise':6,'repeat':4}.get(k); i=9 if i is None else i
    print('sum',round(sum(x[i] for x in v),2),'mean',round(sum(x[i] for x in v)/len(v),2))
print('\n## should a Taunted enemy obey? expected Health off Browndog (no Protected) / off Ashleigh with the Bad Luck')
for n,(d,ty),acc,aim,(bd,ad) in [('Fen/Reed',(7,'physical'),9,1,(19,14)),('Vesper',(7,'shadow'),8,1,(15,13)),('Tully',(8,'physical'),7,1,(19,14)),('Gravel',(10,'physical'),8,0,(19,14)),('Hatch/Mudge',(9,'physical'),8,0,(19,14))]:
    rb=6 if ty=='physical' else 3; ra=6 if ty=='physical' else 5
    print(n,round(eh(bd-acc,aim,d,rb),2),round(eh(ad-acc,aim-1,d,ra),2),'with Ashleigh Exhausted',round(eh(ad-acc,aim,d,ra),2))
