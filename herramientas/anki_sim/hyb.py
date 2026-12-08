import fore2, datetime as dt, random, collections
from sim import run, T0
from fore import BPD
def hyb(cpb,lim_fn,label):
    random.seed(1); st={'pend':1363,'cl':None}
    dd=[T0+dt.timedelta(days=i) for i in range(14)]
    def plan(d):
        if d in dd: st['pend']+=36*cpb/14
        st['pend']+=BPD.get(d-dt.timedelta(days=1),0)*cpb
        lim=lim_fn(d) if st['cl'] is None else 999
        n=min(int(st['pend']),lim); st['pend']-=n
        if st['cl'] is None and st['pend']<cpb*4 and d>T0+dt.timedelta(days=14): st['cl']=d
        return n
    o=run(2.3,plan); M=collections.defaultdict(list)
    for d,(n,r,f,t) in o.items():
        if T0<=d<=dt.date(2027,5,31): M[d.strftime('%Y-%m')].append((n,r,t))
    print(label,'| atraso a cero:',st['cl'])
    for m,v in sorted(M.items()):
        print('   %s nuevas %3d repasos %3d  tiempo %s máx %s'%(m,sum(x[0] for x in v)/len(v),sum(x[1] for x in v)/len(v),'%dh%02d'%divmod(round(sum(x[2] for x in v)/len(v)*15/60),60),'%dh%02d'%divmod(round(max(x[2] for x in v)*15/60),60)))
V=fore2.VAC
hyb(15,lambda d: 120 if d in V else (70 if d<dt.date(2027,1,7) else 60),'70 dic, 120 vac, 60 desde 7 ene; 15/bloque')
hyb(15,lambda d: 120 if d in V else 70,'70 + 120 vac; 15/bloque')
