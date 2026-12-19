from f import *
import sys
crt=c.execute('select crt from col').fetchone()[0]
T0=1592
base=[];NEW=0
for did,odid,q,due,odue,iv,data in c.execute('select did,odid,queue,due,odue,ivl,data from cards'):
    s=subj(odid or did)
    if not s: continue
    if q==0:NEW+=1
    if q in(2,1,3):
        j=json.loads(data);lr=(j['lrt']-21600-18000)//86400-((crt-21600-18000)//86400) if 'lrt' in j else T0-iv
        base.append([j.get('s',1),j.get('d',6),lr,due if q==2 else T0+1,s])
print('activas',len(base),'nuevas',NEW,'check hoy',sum(b[3]<=T0 for b in base))
CAL=.94
def run(name,new,dr,cap,days=44,resched=True,done_today=0,drf=None,newf=None,show=(1,2,3,4,5,7,10,14,21,28,35,43)):
    random.seed(1)
    C=[b[:] for b in base]
    def DR(b): return drf(b) if drf else dr
    if resched and (dr!=.85 or drf):
        for b in C:
            if DR(b)!=.85:b[3]=b[2]+ivl(b[0],DR(b))
    out=[];pool=NEW
    for k in range(0,days):
        t=T0+k
        duel=[b for b in C if b[3]<=t]
        duel.sort(key=lambda b:-R(t-b[2],b[0]))
        capk=done_today if k==0 else cap
        do=duel[:capk];resp=0
        backlog=len(duel)
        for b in do:
            r=R(t-b[2],b[0]);ok=random.random()<r*CAL
            g=1 if not ok else (2 if random.random()<.43 else 3)
            b[0]=nextS(b[0],b[1],r,g);b[1]=nextD(b[1],g);resp+=1
            if g==1:
                b[0]=max(.1,short(b[0],3));b[1]=nextD(b[1],3);resp+=1.25
            b[2]=t;iv=ivl(b[0],DR(b));b[3]=t+max(1,round(iv*random.uniform(.9,1.1)))
        nn=0 if k==0 else (newf(k,backlog) if newf else new)
        nn=min(nn,pool);pool-=nn
        for _ in range(nn):
            g=1 if random.random()<.45 else 3
            s=W[g-1];d=D0(g);s=short(s,3);resp+=2+(g==1)
            C.append([s,d,t,t+max(1,ivl(s,dr)),'new'])
        know=sum(R(t-b[2],b[0])*CAL for b in C)
        out.append((backlog,len(do),nn,resp,resp*18/3600,backlog-len(do),know,know/len(C),pool))
    print('\n##',name)
    for k in show:
        o=out[k];print('  %s venc %4d haces %3d +%2d nuevas | resp %4d %.1fh | queda %4d | sabe %d (%.1f%%) nuevas sin ver %d'%((datetime.date(2026,12,19)+datetime.timedelta(k)).strftime('%d%b'),*o[:4],o[4],o[5],o[6],100*o[7],o[8]))
    a=out[1:15];b=out[15:44]
    print('  media 20dic-2ene: %d tarj/d %.1f h | ene: %d tarj/d %.1f h'%(sum(o[1]+o[2] for o in a)/len(a),sum(o[4] for o in a)/len(a),sum(o[1]+o[2] for o in b)/len(b),sum(o[4] for o in b)/len(b)))
    return out
if __name__=='__main__':
    run('A plan actual: 75 nuevas, .85, sin tope',75,.85,9999)
    run('A2 0 nuevas, .85, sin tope',0,.85,9999)
    run('B 75 nuevas .85 tope 400',75,.85,400)
    run('C 0 nuevas hasta sin atraso, luego 25; .85 tope 400',0,.85,400,newf=lambda k,b:25 if b<=400 else 0)
    run('D 0 nuevas hasta sin atraso luego 25; .80 tope 400',0,.80,400,newf=lambda k,b:25 if b<=400 else 0)
    run('D3 igual tope 350',0,.80,350,newf=lambda k,b:25 if b<=350 else 0)
    run('E 20 fijas; .80 tope 400',20,.80,400)
    run('F 30 fijas; .80 tope 400',30,.80,400)
