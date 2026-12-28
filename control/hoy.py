import sqlite3,sys,datetime as dt,collections as C
c=sqlite3.connect(sys.argv[1]);c.create_collation('unicase',lambda a,b:(a.lower()>b.lower())-(a.lower()<b.lower()))
print('integridad',c.execute('pragma integrity_check').fetchone())
crt=c.execute('select crt from col').fetchone()[0]
tz=dt.timezone(dt.timedelta(hours=-5)); now=dt.datetime.now(tz)
def day(t): 
    d0=dt.datetime.fromtimestamp(crt,tz)-dt.timedelta(hours=4); d=dt.datetime.fromtimestamp(t,tz)-dt.timedelta(hours=4)
    return (d.date()-d0.date()).days
T=day(now.timestamp()); print('hoy',T)
D={i:n.replace('\x1f','::') for i,n in c.execute('select id,name from decks')}
q=C.defaultdict(C.Counter)
for cid,d,o,qu,due,odue in c.execute('select id,did,odid,queue,due,odue from cards'):
    n=D[o or d]
    if not n.startswith('MIR'): continue
    a=n.split('::')[1] if '::' in n else n
    dd=odue if o else due
    if qu==2 or(qu==3): 
        k=dd-T; q['hoy' if k<=0 else '+%d'%k][a]+=1
    elif qu==1: q['aprendiendo'][a]+=1
    elif qu==0: q['nuevas'][a]+=1
for k in ['hoy','aprendiendo','+1','+2','+3','nuevas']: print(k,sum(q[k].values()),dict(q[k].most_common()))
start=(dt.datetime.now(tz).replace(hour=4,minute=0,second=0,microsecond=0)).timestamp()*1000
R=[r for r in c.execute('select r.id,r.cid,r.ease,r.type,r.time,c.did,c.odid,r.lastIvl from revlog r join cards c on c.id=r.cid where r.id>=?',(start,)) if D[r[6] or r[5]].startswith('MIR')]
print('respuestas hoy',len(R),'min',sum(r[4] for r in R)/60000,'otra vez',sum(r[2]==1 for r in R),'tarjetas',len({r[1] for r in R}))
if R: print(dt.datetime.fromtimestamp(R[0][0]/1000,tz),dt.datetime.fromtimestamp(R[-1][0]/1000,tz))
first={}
for r in c.execute('select cid,min(id) from revlog group by cid'): first[r[0]]=r[1]
print('nuevas hoy',sum(first[x]>=start for x in {r[1] for r in R}))
print('ls',dt.datetime.fromtimestamp(c.execute('select ls from col').fetchone()[0]/1000,tz),'mod',dt.datetime.fromtimestamp(c.execute('select mod from col').fetchone()[0]/1000,tz))
