"""Fin del atraso de nuevas, colección del 1 ene 2027 19:49 (ya con los 99 pasados al 2). Base: analisis/2026-12-23/run.py. Plan v117, 7 activas por bloque."""
import sys,os,json,re,random,datetime as dt,collections
os.chdir('/tmp/col');import shutil;shutil.copy('n.anki2','collection.anki2')
sys.path.insert(0,'/home/claude/mir-estudio/analisis/2026-12-22')
from f import *
import f
D1=dt.date(2027,1,1);T0=1605
s=open('/home/claude/mir-estudio/plan/plan_v117_live.html',encoding='utf8').read();i=s.index('var WEEKS = ')+12
BN={};DE={}
for w in json.JSONDecoder().raw_decode(s[i:])[0]:
    for d in w['days']:
        BN[d['k']]=sum(t.get('bn') or 0 for t in d['tasks']);n=2*sum('debo' in t['tx'] for t in d['tasks'])
        if n and d['k']>='2027-01-01':DE[d['k']]=n
crt=c.execute('select crt from col').fetchone()[0];day=lambda x:(x-crt)//86400
last=dict(c.execute('select cid,max(id)/1000 from revlog where type<4 group by cid'))
base=[];NEW=0
for cid,did,odid,q,due,iv,data in c.execute('select id,did,odid,queue,due,ivl,data from cards'):
    if not decks.get(odid or did,'?').startswith('MIR'):continue
    if q==0:NEW+=1
    if q in(1,2,3):
        j=json.loads(data);lr=day(j.get('lrt') or last[cid]);base.append([j.get('s',1),j.get('d',6),lr,due if q==2 else T0+1,iv])
def go(name,hoy,man,mover,cap=None,extra=0,CAL=.94,act=7,days=150,seeds=7,tope=60):
    F=[];L=collections.defaultdict(list)
    for sd in range(seeds):
        random.seed(sd);C=[b[:4] for b in base];pool=NEW;clear=None
        if mover:
            g=[k for k,b in enumerate(base) if b[3]==1606 and b[4]>=7];g.sort(key=lambda k:base[k][4])
            for n,k in enumerate(g):C[k][3]=1609+n%4
        def intro(n,t):
            r=0
            for _ in range(n):
                g=1 if random.random()<.45 else 3;st=short(W[g-1],3);r+=2+(g==1);C.append([st,f.D0(g),t,t+max(1,ivl(st,.8))])
            return r
        intro(hoy,T0);pool-=hoy
        for k in range(1,days):
            t=T0+k;d=(D1+dt.timedelta(k)).isoformat()
            duel=[b for b in C if b[3]<=t];duel.sort(key=lambda b:-R(max(0,t-b[2]),b[0]));resp=0;lim=cap or 1e9;done=0
            if k<=14:L[d].append(len(duel))
            for b in duel:
                if resp>=lim:break
                done+=1;r=R(max(0,t-b[2]),b[0]);g=1 if random.random()>=r*CAL else (2 if random.random()<.43 else 3)
                b[0]=nextS(b[0],b[1],r,g);b[1]=nextD(b[1],g);resp+=1
                if g==1:b[0]=max(.1,short(b[0],3));b[1]=nextD(b[1],3);resp+=1.25
                b[2]=t;b[3]=t+max(1,round(ivl(b[0],.8)*random.uniform(.9,1.1)))
            bk=len(duel)-done
            n=man if k==1 else 50 if d<'2027-01-07' else tope
            n=int(min(n,pool))
            if cap:n=0 if bk else min(n,max(0,int((lim-resp)/2.45)))
            pool-=n;resp+=intro(n,t)
            if clear is None and pool<=15 and bk<30:clear=d
            pool+=(BN.get(d,0)+DE.get(d,0))*act+(extra if (D1+dt.timedelta(k)).weekday()<5 and d>='2027-01-04' else 0)
        F.append(clear or 'NO')
    F.sort();print(f'{name:52} {F[0]} .. {F[-1]}  med {F[seeds//2]}');return {k:round(sum(v)/len(v)) for k,v in L.items()}
if __name__=='__main__':
    print('activas',len(base),'nuevas',NEW,'deuda',DE,'bloques ene',sum(v for k,v in BN.items() if '2027-01-02'<=k<='2027-01-31'),'feb',sum(v for k,v in BN.items() if k[:7]=='2027-02'))
    S={'A hoy 50, mañana 0, mover 137':(50,0,1),'B hoy 0, mañana 50, mover 137':(0,50,1),'C hoy 0, mañana 0, mover':(0,0,1),'D hoy 50, mañana 50, sin mover':(50,50,0)}
    for n,a in S.items():print('   repasos por dia',go(n,*a))
    print('--- con extra de minis (4 tarjetas activas L-V)')
    for n,a in S.items():go(n,*a,extra=4)
    print('--- topes de respuestas al dia, escenario A')
    for r in(750,850,900,1000):
        go(f'A tope {r}',50,0,1,cap=r)
        go(f'A tope {r}, 5 activas/bloque',50,0,1,cap=r,act=5)
    print('--- retencion peor (CAL .85)')
    go('A sin tope',50,0,1,CAL=.85);go('A tope 900',50,0,1,CAL=.85,cap=900)
