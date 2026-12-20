import sim,json,datetime as dt;from sim import *
BN=json.load(open('bn.json'));D0=dt.date(2026,12,19)
deu={'2026-12-20':4,'2026-12-21':5,'2026-12-22':5,'2026-12-23':10}
def go(name,newf,dr,cpb=13,days=163,seed=1):
    random.seed(seed);C=[b[:4] for b in base];pool=NEW;clear=None;M={};det=[]
    for k in range(1,days):
        t=T0+k;d=(D0+dt.timedelta(k)).isoformat()
        duel=[b for b in C if b[3]<=t];resp=0
        for b in duel:
            r=R(t-b[2],b[0]);ok=random.random()<r*CAL
            g=1 if not ok else (2 if random.random()<.43 else 3)
            b[0]=nextS(b[0],b[1],r,g);b[1]=nextD(b[1],g);resp+=1
            if g==1:b[0]=max(.1,short(b[0],3));b[1]=nextD(b[1],3);resp+=1.25
            b[2]=t;iv=ivl(b[0],dr);b[3]=t+max(1,round(iv*random.uniform(.9,1.1)))
        want=newf(d,pool);n=min(want,pool);pool-=n
        for _ in range(int(n)):
            g=1 if random.random()<.45 else 3
            s=W[g-1];x=D0_(g);s=short(s,3);resp+=2+(g==1);C.append([s,x,t,t+max(1,ivl(s,dr))])
        if clear is None and pool<=15 and k>3: clear=d
        pool+=BN.get(d,0)*cpb+deu.get(d,0)*(12 if cpb==13 else cpb)
        m=M.setdefault('20dic-6ene' if d<'2027-01-07' else d[:7],[0,0,0,0]);m[0]+=1;m[1]+=len(duel)+n;m[2]+=resp*18/3600;m[3]=pool
    print('##',name,'DR',dr,'c/b',cpb,'| atraso a cero:',clear)
    print('   ',' | '.join(f"{a}: {v[1]/v[0]:.0f}/d {v[2]/v[0]:.1f}h quedan {v[3]:.0f}" for a,v in M.items()))
import f;D0_=f.D0
def base75(d,p): return 0 if d in('2026-12-20','2026-12-25') else 55 if d=='2027-01-01' else 75
def stp(a,b,c):
    def g(d,p):
        if d in('2026-12-20','2026-12-25'):return 0
        return a if d<='2026-12-26' else b if d<'2027-01-07' else c
    return g
def stp2(a,b,c,e,x): # c desde 7 ene, e desde x
    h=stp(a,b,c)
    return lambda d,p: e if d>=x else h(d,p)
if __name__=='__main__':
    for dr in(.85,.80): go('75 siempre',base75,dr)
    for dr in(.80,):
        go('20 siempre',stp(20,20,20),dr)
        go('20,20,50',stp(20,20,50),dr);go('20,40,60',stp(20,40,60),dr);go('20,40,75',stp(20,40,75),dr);go('20,20,75',stp(20,20,75),dr)
        go('20 siempre',stp(20,20,20),dr,7);go('20,30,40',stp(20,30,40),dr,7);go('20,40,50',stp(20,40,50),dr,7);go('20,20,50',stp(20,20,50),dr,7)
