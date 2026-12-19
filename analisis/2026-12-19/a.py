import sqlite3,datetime,collections,statistics as st
c=sqlite3.connect('collection.anki2'); c.create_collation('unicase',lambda a,b:(a.lower()>b.lower())-(a.lower()<b.lower()))
print(c.execute('pragma quick_check').fetchone())
decks={r[0]:r[1].replace('\x1f','::') for r in c.execute('select id,name from decks')}
def subj(d):
    n=decks.get(d,'?').split('::'); return n[1] if n[0]=='MIR' and len(n)>1 else None
crt=c.execute('select crt from col').fetchone()[0]
roll=c.execute("select val from config where key='rollover'").fetchone(); print('rollover',roll)
R=int(roll[0]) if roll else 4
now=datetime.datetime.now()
def day(ms): return (datetime.datetime.fromtimestamp(ms/1000)-datetime.timedelta(hours=R)).date()
td=(now-datetime.timedelta(hours=R)).date()
tdn=(td-datetime.date.fromtimestamp(crt)).days
print('now',now,'today',td,tdn, 'crt',datetime.datetime.fromtimestamp(crt))
F=collections.defaultdict(collections.Counter);New=collections.Counter();L=collections.Counter();B=collections.Counter()
for did,odid,q,due,odue,ivl in c.execute('select did,odid,queue,due,odue,ivl from cards'):
    s=subj(odid or did)
    if not s: continue
    if odid: B[decks[did]]+=1
    d=odue if odid and odue else due
    if q==2: F[max(d-tdn,0)][s]+=1
    elif q==0: New[s]+=1
    elif q in(1,3): L[s]+=1
    elif q==-1:B['susp']+=1
    elif q<-1:B['buried']+=1
print('nuevas',sum(New.values()),dict(New)); print('aprend',dict(L)); print(dict(B))
for k in range(0,22): print((td+datetime.timedelta(k)).strftime('%a %d'),sum(F[k].values()),dict(F[k]))
D=collections.defaultdict(collections.Counter);T=collections.defaultdict(list);U=collections.defaultdict(set)
S=collections.defaultdict(collections.Counter)
for rid,cid,e,ty,tm,ll,did,odid in c.execute('select r.id,r.cid,r.ease,r.type,r.time,r.lastIvl,c.did,c.odid from revlog r join cards c on c.id=r.cid where r.id>?',((int(now.timestamp())-15*86400)*1000,)):
    s=subj(odid or did)
    if not s or e==0: continue
    d=day(rid);k=D[d];k['n']+=1;k['t']+=tm/60000;U[d].add(cid)
    k['new']+=ty==0 and ll==0; k['otra']+=e==1
    if ty==1:k['rep']+=1;k['ok']+=e>1; S[s]['rep']+=1;S[s]['ok']+=e>1
    S[s]['n']+=1;S[s]['t']+=tm/1000
for d in sorted(D):
    k=D[d];print(d,'resp',k['n'],'tarj',len(U[d]),'min',round(k['t']),'rep',k['rep'],'ret',round(100*k['ok']/max(k['rep'],1)),'otra',k['otra'])
for s,k in S.items():print(s,k['n'],'s/t',round(k['t']/k['n'],1),'ret',round(100*k['ok']/max(1,k['rep'])),'min/d',round(k['t']/60/15))
print('ult',datetime.datetime.fromtimestamp(c.execute('select max(id) from revlog').fetchone()[0]/1000))
