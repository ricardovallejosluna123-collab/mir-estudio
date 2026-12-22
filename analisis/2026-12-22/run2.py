import s5,random,datetime as dt
from s5 import *
import s5 as S
de={k:2 for k in ('2026-12-22','2026-12-23','2026-12-25','2026-12-26','2026-12-27','2026-12-28','2026-12-29','2026-12-31','2027-01-02','2027-01-03','2027-01-04','2027-01-05','2027-01-06')}
P=S.NEW-(266 if S.NEW>1100 else 0)
print('nuevas en cola tras reserva',P)
def sim_(name,newf,hmax=None,dr=.8,days=170,cpb=7):
    random.seed(1);C=[b[:4] for b in base];pool=P;clear=None;M={};bk=0
    for k in range(1,days):
        t=T0+k;d=(D0+dt.timedelta(k)).isoformat()
        duel=[b for b in C if b[3]<=t];duel.sort(key=lambda b:-R(t-b[2],b[0]));resp=0;cap=1e9 if hmax is None else hmax*200;done=0
        for b in duel:
            if resp>=cap:break
            done+=1
            r=R(t-b[2],b[0]);ok=random.random()<r*CAL;g=1 if not ok else (2 if random.random()<.43 else 3)
            b[0]=nextS(b[0],b[1],r,g);b[1]=nextD(b[1],g);resp+=1
            if g==1:b[0]=max(.1,short(b[0],3));b[1]=nextD(b[1],3);resp+=1.25
            b[2]=t;b[3]=t+max(1,round(ivl(b[0],dr)*random.uniform(.9,1.1)))
        bk=len(duel)-done;n=min(newf(d,pool),pool)
        if hmax is not None: n=min(n,max(0,int((cap-resp)/2.45)))
        pool-=n
        for _ in range(int(n)):
            g=1 if random.random()<.45 else 3
            s=W[g-1];x=D0_(g);s=short(s,3);resp+=2+(g==1);C.append([s,x,t,t+max(1,ivl(s,dr))])
        if clear is None and pool<=15 and bk<30 and k>3: clear=d
        pool+=BN.get(d,0)*cpb+de.get(d,0)*cpb
        m=M.setdefault('dic' if d<'2027-01-01' else d[:7],[0,0,0,0]);m[0]+=1;m[1]+=resp*18/3600;m[2]=pool;m[3]=bk
    print('##',name,'tope h',hmax,'| fin:',clear,'|',' '.join(f"{a[-3:]}:{v[1]/v[0]:.1f}h q{v[2]:.0f} v{v[3]}" for a,v in M.items()))
def st3(a,b,c):
    def g(d,p):
        if d=='2026-12-25':return 0
        return a if d<'2026-12-26' else b if d<'2027-01-07' else c
    return g
O={'20/40/50':(20,40,50),'30/50/60':(30,50,60),'40/50/60':(40,50,60),'40/60/75':(40,60,75),'20 fijas':(20,20,20),'30 fijas':(30,30,30),'40 fijas':(40,40,40),'50 fijas':(50,50,50)}
for n,o in O.items(): sim_(n,st3(*o))
for h in (3,4,5):
    for n in ('20/40/50','40/50/60','30 fijas'): sim_(n,st3(*O[n]),h)
