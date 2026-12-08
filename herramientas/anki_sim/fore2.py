import json,re,datetime as dt,collections,random
from sim import run, T0
from fore import BPD
W=json.loads(re.search(r'var WEEKS = (\[.*?\]);\n',open('/home/claude/plan/live_v85.html').read(),re.S).group(1))
VAC=set(dt.date.fromisoformat(d['k']) for w in W for d in w['days'] if d['k']>='2026-12-08' and re.search('Vacaciones|Pausa',d.get('badge') or ''))
def scen(cpb,N1,Nvac=None,N2=None,B0=1363,debts=36,label='',seed=1):
    random.seed(seed); st={'pend':B0,'cl':None,'h':{}}
    dd=[T0+dt.timedelta(days=i) for i in range(14)]
    def plan(d):
        if d in dd: st['pend']+=debts*cpb/14
        st['pend']+=BPD.get(d-dt.timedelta(days=1),0)*cpb
        lim = (Nvac if (Nvac and d in VAC) else N1) if st['cl'] is None else (N2 or N1)
        n=min(int(st['pend']),lim); st['pend']-=n
        if st['cl'] is None and st['pend']<cpb*4 and d>T0+dt.timedelta(days=14): st['cl']=d
        return n
    o=run(2.3,plan); M=collections.defaultdict(list)
    for d,(n,r,f,t) in o.items():
        if T0<=d<=dt.date(2027,5,31): M[d.strftime('%Y-%m')].append((n,r,t))
    print(label,'| atraso a cero:',st['cl'])
    for m,v in sorted(M.items()):
        print('   %s nuevas %3d repasos %3d  tiempo %s'%(m,sum(x[0] for x in v)/len(v),sum(x[1] for x in v)/len(v),'%dh%02d'%divmod(round(sum(x[2] for x in v)/len(v)*15/60),60)), ' máx',  '%dh%02d'%divmod(round(max(x[2] for x in v)*15/60),60))
print(sorted(VAC)[0],sorted(VAC)[-1],len(VAC))
for cpb in (15,17,20):
    scen(cpb,70,120,label='70/día + 120 en vacaciones, %d tarjetas/bloque, luego las del día'%cpb)
scen(15,60,120,label='60/día + 120 vacaciones, 15/bloque')
