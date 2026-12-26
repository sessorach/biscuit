"""The simulator on the same two fights the Biscuits played, with each Technique taken out in turn.

    python3 compare_sim.py <flagonquest repo> [fights each, 1200] [--taunts-ignored]

--taunts-ignored: a Taunted enemy still attacks whoever it likes, and takes the Bad Luck, as the GM played it.
The simulator's own enemies always go for whoever Taunted them.
"""
import sys,json,math,statistics as st,collections
from multiprocessing import Pool
REPO=sys.argv[1]; sys.path[:0]=[REPO+'/design/enemy_sim',REPO+'/design/enemy_sim/tools']
import combat_sim as cs, sample_enemies as se, party, tunables as T
N=["Browndog (L3)","Ashleigh (L3, proposed)","Sable (L3, proposed)","Beornhard (L3)"]
R=party._rows(); R=dict(R); R[N[2]]=dict(R[N[2]],Unmodeled='')
T.ENEMY_HEALTH_MULT=1.5
if '--taunts-ignored' in sys.argv:
    import inspect
    PLAN=next(f for n,f in vars(cs).items() if inspect.isfunction(f) and f.__module__==cs.__name__ and "return 'attack', main, taunter or" in inspect.getsource(f))
    exec(inspect.getsource(PLAN).replace("return 'attack', main, taunter or","return 'attack', main,"),vars(cs))
FO={"ford":["Brute","Brute","Marsh Archer","Marsh Archer","Mind Lash Adept"],"quarry":["Gravel Ogre","Ram Brute","Cinder Adept","Crossbow Sniper"]}
TA=[{"id":"T058","copy":1},{"id":"T058","copy":2},{"id":"T067"}]
def mk(gate=0,ch=0,rs=0,gam=0,dbl=0,sup=0):
    b={"skills":{"Presence":5,"Composure":4}}
    if not ch: b["remove"]=TA
    if gate: b["add"]=[{"id":"T071","level":5}]
    a={"skills":{"Rapport":4}}
    if not rs: a["remove"]=[{"id":"T069"}]
    if gam: a["add"]=[{"id":"T198","level":5}]
    s={"skills":{"Acrobatics":4},"remove":[{"id":"T131"}]+([] if sup else [{"id":"T205"}])}
    if dbl: s["add"]=[{"id":"T177","level":5}]
    return {N[0]:b,N[1]:a,N[2]:s}
A=dict(gate=1,ch=1,rs=1,dbl=1)
V={'A as played':A,'B as played':dict(gam=1,sup=1),'A no Gatekeeper':dict(A,gate=0),'A no taunts at all':dict(A,gate=0,ch=0),'A no Raise Spirits':dict(A,rs=0),'A no Doubleshot':dict(A,dbl=0),'A Suppressing for Doubleshot':dict(A,dbl=0,sup=1),'B no Gambit':dict(sup=1),'B no Suppressing':dict(gam=1),
 'bare':{}, 'bare + Gatekeeper':dict(gate=1),'bare + Raise Spirits':dict(rs=1),'bare + Doubleshot':dict(dbl=1)}
def job(a):
    v,f,n=a; ed=mk(**V[v]); last=[]
    def m(tier,good_luck=0):
        last[:]=[party.make_pc(x,i+1,good_luck,rows=R,edits=ed.get(x)) for i,x in enumerate(N)]; return last
    cs.make_party=m; out=[];ev=collections.Counter()
    for k in range(n):
        tr=[];r=cs.run_fight(1,3,movement=True,trace=tr,seed=k,day_fight=1,enemies=se.build_encounter([x+"@3" for x in FO[f]]))
        w=r['winner']=='party'; out.append((w,sum(max(0,p['health']) for p in last) if w else 0,bool(r['pc_downed']),r['rounds']))
        for p in last: ev['raises']+=p.get('raises',0)
        for e in tr:
            if e.get('side')=='enemy' and e.get('action')=='attack': ev['foe>'+str(e['target'])]+=1
            if e.get('side')=='party' and 'Gambit' in str(e.get('via')): ev['gambit']+=1
    return v,f,out,{k:round(c/n,2) for k,c in ev.items()}
if __name__=='__main__':
    n=next((int(x) for x in sys.argv[2:] if x.isdigit()),1200); res={}
    with Pool(3) as p:
        for v,f,o,ev in p.imap_unordered(job,[(v,f,n) for v in V for f in FO]): res[v,f]=(o,ev)
    def pr(v,f):
        o,ev=res[v,f]; return f"win {100*st.mean(x[0] for x in o):.0f}% hp {st.mean(x[1] for x in o):.1f} down {100*st.mean(x[2] for x in o):.0f}% rounds {st.mean(x[3] for x in o):.1f} {ev}"
    for v in V:
        for f in FO: print(v,'|',f,'|',pr(v,f))
    P=[('Gatekeeper','A as played','A no Gatekeeper'),('all taunts','A as played','A no taunts at all'),('Raise Spirits','A as played','A no Raise Spirits'),('Doubleshot','A as played','A no Doubleshot'),('Doubleshot over Suppressing','A as played','A Suppressing for Doubleshot'),('Gambit','B as played','B no Gambit'),('Suppressing','B as played','B no Suppressing')]
    for l,a,b in P:
        for f in FO:
            d=[x[1]-y[1] for x,y in zip(res[a,f][0],res[b,f][0])]; dw=st.mean(x[2]-y[2] for x,y in zip(res[a,f][0],res[b,f][0]))
            print(f"{l} {f}: hp {st.mean(d):+.2f} +-{1.96*st.stdev(d)/math.sqrt(len(d)):.2f}, someone down {100*dw:+.0f}")
