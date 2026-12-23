"""Fin del atraso con datos reales del 23 dic (18:35): vencidas, nuevas activas, deuda (24 bloques) y bloques futuros del Plan v112. 7 activas por bloque."""
import sys,os,json,re,random,sqlite3,datetime as dt
os.chdir('/tmp/col');import shutil;shutil.copy('n.anki2','collection.anki2')
sys.path.insert(0,'/home/claude/mir-estudio/analisis/2026-12-22')
from f import *
import f
D0=dt.date(2026,12,23);T0=1596;CAL=.94
s=open('/home/claude/mir-estudio/plan/plan_v112_live.html',encoding='utf8').read();dec=json.JSONDecoder();BN={};DE={}
for m in re.finditer(r'\{"k": "(\d{4}-\d\d-\d\d)"',s):
    try:d,_=dec.raw_decode(s[m.start():])
    except Exception:continue
    if 'tasks' not in d or d['k'] in BN:continue
    BN[d['k']]=sum(t.get('bn') or 0 for t in d['tasks']);DE[d['k']]=2*sum('debo' in t['tx'] for t in d['tasks'])
DE={k:v for k,v in DE.items() if v and k>='2026-12-23'}
crt=c.execute('select crt from col').fetchone()[0];base=[];NEW=0;NS={}
for did,odid,q,due,iv,data in c.execute('select did,odid,queue,due,ivl,data from cards'):
    a=subj(odid or did)
    if not a:continue
    if q==0:NEW+=1;NS[a]=NS.get(a,0)+1
    if q in(1,2,3):
        j=json.loads(data);lr=(j['lrt']-21600-18000)//86400-((crt-21600-18000)//86400) if 'lrt' in j else T0-iv
        base.append([j.get('s',1),j.get('d',6),lr,due if q==2 else T0+1])
def go(name,newf,cap=None,seg=18,days=160,seeds=5,estricto=True):
    F=[];Q=[]
    for sd in range(seeds):
        random.seed(sd);C=[b[:] for b in base];pool=NEW+BN['2026-12-23']*7+DE.get('2026-12-23',0)*7;clear=None;M={};intro=0;v0=None
        for k in range(1,days):
            t=T0+k;d=(D0+dt.timedelta(k)).isoformat()
            duel=[b for b in C if b[3]<=t];duel.sort(key=lambda b:-R(max(0,t-b[2]),b[0]));resp=0;lim=cap(d) if cap else 1e9;done=0
            for b in duel:
                if resp>=lim:break
                done+=1;r=R(max(0,t-b[2]),b[0]);ok=random.random()<r*CAL;g=1 if not ok else (2 if random.random()<.43 else 3)
                b[0]=nextS(b[0],b[1],r,g);b[1]=nextD(b[1],g);resp+=1
                if g==1:b[0]=max(.1,short(b[0],3));b[1]=nextD(b[1],3);resp+=1.25
                b[2]=t;b[3]=t+max(1,round(ivl(b[0],.8)*random.uniform(.9,1.1)))
            bk=len(duel)-done
            if v0 is None and bk==0:v0=d
            n=min(newf(d),pool)
            if cap:n=0 if bk else min(n,max(0,int((lim-resp)/2.45)))
            pool-=n
            for _ in range(int(n)):
                g=1 if random.random()<.45 else 3;st=W[g-1];x=f.D0(g);st=short(st,3);resp+=2+(g==1);C.append([st,x,t,t+max(1,ivl(st,.8))])
            if clear is None and pool<=15 and bk<30:clear=d
            pool+=BN.get(d,0)*7+DE.get(d,0)*7
            m=M.setdefault('dic' if d<'2027-01-01' else d[:7],[0,0,0,0]);m[0]+=1;m[1]+=resp;m[2]=pool;m[3]=bk
        F.append((clear or '9999',v0 or '9999'));Q.append(M)
    fi=sorted(x[0] for x in F);v=sorted(x[1] for x in F);M=Q[0]
    print(f'## {name:26} fin {fi[0]}..{fi[-1]} (med {fi[seeds//2]}) | vencidas a 0: {v[seeds//2]} |',' '.join(f"{a[-3:]}: {x[1]/x[0]:.0f}r {x[1]/x[0]*seg/3600:.1f}h nuevas {x[2]:.0f} venc {x[3]}" for a,x in list(M.items())[:5]))
def st(a,b,c):
    def g(d):
        if d=='2026-12-25':return 0
        return a if d<'2026-12-26' else b if d<'2027-01-07' else c
    return g
if __name__=='__main__':
    print('activas',len(base),'vencidas/apr hoy',sum(b[3]<=T0+1 for b in base),'nuevas',NEW,NS)
    print('deuda',DE,sum(DE.values())); 
    for a,b in (('2026-12-24','2026-12-31'),('2027-01-01','2027-01-31'),('2027-02-01','2027-02-28'),('2027-03-01','2027-03-31')): print(a[:7],'bloques',sum(v for k,v in BN.items() if a<=k<=b))
    for n,o in {'30/50/60':(30,50,60),'20 fijas':(20,20,20),'20/40/50':(20,40,50),'30/50/75':(30,50,75),'30/60/75':(30,60,75)}.items(): go(n,st(*o))
    print('--- con tope de respuestas al día; nuevas solo con vencidas a 0')
    for r in (600,700,800,900,1000): go('30/50/60 tope %d'%r,st(30,50,60),lambda d,r=r:r)
