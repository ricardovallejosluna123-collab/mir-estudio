"""Plan para acabar el atraso antes del 28 feb con 7 activas por bloque. Supuestos con sus datos: CAL .93 (retención real 63-78 %), 13 s por respuesta, 4 tarjetas activas de mini L-V, directo a Anki HM 14 ene (+30) y UR 9 feb (+15), días malos (1 de cada 8, solo 250 respuestas)."""
from proyeccion import *
EX={'2027-01-14':30,'2027-02-09':15}
def sim(newf,tope=None,malos=0,act=7,CAL=.93,mover=1,hoy=50,seeds=9,fin=70,det=False):
    F=[];P=collections.defaultdict(list);B=collections.defaultdict(list);U=collections.defaultdict(list)
    for sd in range(seeds):
        random.seed(sd);rb=random.Random(99+sd);C=[b[:4] for b in base];pool=NEW-hoy;clear=None
        if mover:
            g=[k for k,b in enumerate(base) if b[3]==1606 and b[4]>=7];g.sort(key=lambda k:base[k][4])
            for n,k in enumerate(g):C[k][3]=1609+min(3,n//35)
        def intro(n,t):
            r=0
            for _ in range(n):
                g=1 if random.random()<.45 else 3;st=short(W[g-1],3);r+=2+(g==1);C.append([st,f.D0(g),t,t+max(1,ivl(st,.8))])
            return r
        intro(hoy,T0)
        for k in range(1,fin+1):
            t=T0+k;D=D1+dt.timedelta(k);d=D.isoformat();malo=k>2 and rb.random()<malos
            lim=250 if malo else (tope(D) if tope else 1e9)
            duel=[b for b in C if b[3]<=t];duel.sort(key=lambda b:-R(max(0,t-b[2]),b[0]));resp=0;done=0
            for b in duel:
                if resp>=lim:break
                done+=1;r=R(max(0,t-b[2]),b[0]);g=1 if random.random()>=r*CAL else (2 if random.random()<.43 else 3)
                b[0]=nextS(b[0],b[1],r,g);b[1]=nextD(b[1],g);resp+=1
                if g==1:b[0]=max(.1,short(b[0],3));b[1]=nextD(b[1],3);resp+=1.25
                b[2]=t;b[3]=t+max(1,round(ivl(b[0],.8)*random.uniform(.9,1.1)))
            bk=len(duel)-done;n=min(newf(D),pool)
            if bk>0:n=0
            if lim<1e9:n=min(n,max(0,int((lim-resp)/2.45)))
            n=int(n);pool-=n;resp+=intro(n,t);U[d].append(done+n)
            P[d].append(resp);B[d].append((pool,bk))
            if clear is None and pool<=15 and bk<30:clear=d
            pool+=(BN.get(d,0)+DE.get(d,0))*act+EX.get(d,0)+(4 if D.weekday()<5 and k>2 else 0)
        F.append(clear or 'NO')
    F.sort();av=lambda X,a,b:sum(sum(v)/len(v) for k,v in X.items() if a<=k<=b)/sum(a<=k<=b for k in X)
    return F,P,B,U,av
def info(n,*a,**k):
    F,P,B,U,av=sim(*a,**k)
    s=f'{n:44} {F[0][5:]}..{F[-1][5:]} med {F[len(F)//2][5:]}'
    for x,y in(('2027-01-02','2027-01-15'),('2027-01-16','2027-01-31'),('2027-02-01','2027-02-14'),('2027-02-15','2027-02-28')):
        s+=f' | {av(U,x,y):.0f}t {av(P,x,y):.0f}r'
    e=B.get('2027-02-28');s+=f" | 28feb pool {sum(x[0] for x in e)/len(e):.0f} venc {sum(x[1] for x in e)/len(e):.0f}"
    print(s);return F,P,B,U
def cte(x,man=0):return lambda D:man if D==dt.date(2027,1,2) else x
if __name__=='__main__':
    for x in(40,45,50,55,60):info(f'{x} fijas, todo hecho',cte(x))
    for x in(45,50,55,60):info(f'{x} fijas, malos 1/8',cte(x),malos=.125)
    for T in(850,900,950,1000,1050):
        for x in(45,50,55,60):info(f'{x} fijas, tope {T}, malos 1/8',cte(x),tope=lambda D,T=T:T,malos=.125)
