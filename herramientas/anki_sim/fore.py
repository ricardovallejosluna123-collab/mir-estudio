import json,re,datetime as dt,collections,random
from sim import run, T0
W=json.loads(re.search(r'var WEEKS = (\[.*?\]);\n',open('/home/claude/plan/live_v85.html').read(),re.S).group(1))
BPD=collections.Counter()
for w in W:
  for d in w['days']:
    if d['k']>='2026-12-08':
      BPD[dt.date.fromisoformat(d['k'])]+=sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt'))
LAST=max(BPD)
def scen(B0,debt,cpb,N1,N2=None,G=2.3,label='',seed=1):
    random.seed(seed)
    st={'pend':B0,'cleared':None}
    debt_days=[T0+dt.timedelta(days=i) for i in range(14)]
    def plan(d):
        if d in debt_days: st['pend']+=debt/14
        # cards from yesterday's blocks
        st['pend']+=BPD.get(d-dt.timedelta(days=1),0)*cpb
        lim=N1 if (st['cleared'] is None) else (N2 if N2 else N1)
        n=min(int(st['pend']),lim); st['pend']-=n
        if st['cleared'] is None and st['pend']<cpb*4 and d>T0+dt.timedelta(days=14): st['cleared']=d
        st.setdefault('hist',{})[d]=st['pend']
        return n
    o=run(G,plan)
    M=collections.defaultdict(list)
    for d,(n,revs,fails,tot) in o.items():
        if T0<=d<=dt.date(2027,5,31): M[d.strftime('%Y-%m')].append((n,revs,tot))
    res={m:(round(sum(x[0] for x in v)/len(v)),round(sum(x[1] for x in v)/len(v)),round(sum(x[2] for x in v)/len(v)*15/60)) for m,v in M.items()}
    pk=max((o[d][3] for d in o if T0<=d<=dt.date(2027,5,31)))
    print(label,'| atraso a cero:',st['cleared'],'| pendientes 31 may:',round(st['hist'].get(dt.date(2027,5,31),0)))
    for m,(n,r,mi) in sorted(res.items()): print('   ',m,'nuevas/día',n,'repasos/día',r,'≈ min/día',mi)
    print('    pico min/día',round(pk*15/60))
    return res
if __name__=='__main__':
    total_blocks=sum(BPD.values()); print('bloques',total_blocks)
    scen(1363,650,20,35,label='A) actual: 35/día, 20 tarjetas/bloque')
    scen(1363,650,20,70,label='B) 70/día, 20 tarjetas/bloque')
    scen(1363,470,14,60,label='C) 60/día, 14/bloque')
    scen(1363,470,14,50,label='D) 50/día, 14/bloque')
    scen(1363,470,14,70,45,label='E) 70/día hasta atraso 0, luego 45; 14/bloque')
