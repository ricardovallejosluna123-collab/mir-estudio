"""Plan B: 4 días fuertes a la semana y 3 cortos; y cuántas nuevas en los colchones. 13 s por respuesta."""
import sys;sys.path.insert(0,'/home/claude/mir-estudio/analisis/2027-01-01')
from plan_febrero import *
def nv(b,col=None):
    def g(D):
        if D==dt.date(2027,1,2):return 0
        if col and BN.get(D.isoformat(),9)==0:return col
        return 50 if D<dt.date(2027,1,7) else b
    return g
def Tb(H,l,F=(0,2,4,6),col=5.25):
    def g(D):
        k=D.isoformat()
        if BN.get(k,9)==0 and D>dt.date(2027,1,2):x=col
        elif D.weekday() in F:x=H+(.5 if BN.get(k,0)<3 else 0)
        else:x=l
        return x*3600/13
    return g
def rep(n,nf,tp,malos,act=7):
    o=[]
    for c in(.965,1.0):
        F,P,B,U,av=sim(nf,tope=tp,malos=malos,CAL=c,act=act,fin=110,seeds=30)
        G=sorted(x if x!='NO' else '>abr' for x in F)
        q=[B[d] for d in('2027-02-28','2027-03-31')];mx=max(sum(x[1] for x in v)/len(v) for k,v in B.items() if '2027-01-04'<k<'2027-03-01')
        o.append(f"med {G[15][5:] if G[15][0]=='2' else G[15]} p80 {G[24][5:] if G[24][0]=='2' else G[24]} {100*sum(x<='2027-02-28' for x in G)/30:.0f}% pool28 {sum(x[0] for x in q[0])/30:.0f} venc28 {sum(x[1] for x in q[0])/30:.0f} maxvenc {mx:.0f}")
    print(f'{n:42}',' || '.join(o))
if __name__=='__main__':
    print('colchones',[k for k,v in BN.items() if v==0 and '2027-01-02'<k<'2027-04-01'])
    A=lambda D:(3.75+(0 if BN.get(D.isoformat(),0)>=3 else .5 if BN.get(D.isoformat(),0) else 1.5))*3600/13
    for c in(None,80,100,120):rep(f'Plan A, colchon {c or 60}',nv(60,c),A,.125)
    for l in(1,1.5,2,2.5):
        for H in(3.75,4.5):
            rep(f'B 4 dias {H} h + 3 dias {l} h',nv(60,90),Tb(H,l),0)
    for l,H in((1.5,3.75),(2,3.75),(1.5,4.5),(2,4.5)):rep(f'B {H}/{l}, 5 activas',nv(60,90),Tb(H,l),0,act=5)
    for l,H in((1.5,3.75),(2,3.75),(2,4)):rep(f'B {H}/{l}, 6 activas',nv(60,90),Tb(H,l),0,act=6)
    print('--- 12 mar libre de verdad (0 Anki), colchones 100 nuevas')
    def sin12(tp):return lambda D:0 if D==dt.date(2027,3,12) else tp(D)
    for H,l in((3.75,1),(3.75,1.5),(3.75,2),(3.75,2.5),(4.5,2)):
        rep(f'B {H}/{l}',nv(60,100),sin12(Tb(H,l)),0)
        F,P,B,U,av=sim(nv(60,100),tope=sin12(Tb(H,l)),malos=0,CAL=.98,fin=80,seeds=20)
        print('    hitos',[(d[5:],round(sum(x[0] for x in B[d])/20)) for d in('2027-01-31','2027-02-14','2027-02-28','2027-03-14')],'repasos que pasan al dia siguiente, max',max(round(sum(x[1] for x in B[d])/20) for d in B if d>'2027-01-04'))
