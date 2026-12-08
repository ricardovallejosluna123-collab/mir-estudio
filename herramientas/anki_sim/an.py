import sqlite3,re,json,collections,time,datetime as dt
c=sqlite3.connect('col.anki2'); c.create_collation('unicase',lambda a,b:(a.lower()>b.lower())-(a.lower()<b.lower()))
decks={r[0]:r[1] for r in c.execute('select id,name from decks')}
def top(did,n=2): return '::'.join(decks.get(did,'?').split('\x1f')[:n])
crt=c.execute('select crt from col').fetchone()[0]
tz=dt.timezone(dt.timedelta(hours=-5))
now=dt.datetime(2026,12,8,2,50,tzinfo=tz)
# day number anki: (now - crt - rollover)
conf=json.loads(c.execute("select val from config where key='rollover'").fetchone()[0]) if c.execute("select count() from config where key='rollover'").fetchone()[0] else 4
print('rollover',conf)
today=int(((now.timestamp()-conf*3600)-crt)//86400)
print('today',today)
Q=collections.defaultdict(collections.Counter)
for did,q,t,due,ivl,lap in c.execute('select did,queue,type,due,ivl,lapses from cards'):
    s=top(did)
    if q==0: Q[s]['nuevas']+=1
    elif q in (-1,): Q[s]['suspendidas']+=1
    elif q in (-2,-3): Q[s]['enterradas']+=1
    elif q==2:
        Q[s]['repaso']+=1
        if due<=today: Q[s]['vencidas']+=1
    elif q in (1,3): Q[s]['aprendiendo']+=1
    if lap>=4 and q!=-1: Q[s]['sanguij']+=1
tot=collections.Counter()
for s in sorted(Q):
    print(s,dict(Q[s])); tot.update(Q[s])
print('TOTAL',dict(tot))
print('-----')
mir=[d for d,n in decks.items() if n.startswith('MIR')]
# due distribution MIR
dd=collections.Counter()
for did,q,due in c.execute('select did,queue,due from cards where queue=2'):
    if decks[did].startswith('MIR'): dd[due-today]+=1
print('vencimiento rel hoy (MIR):',sorted((k,v) for k,v in dd.items() if k<=7))
# revlog
def dayof(ms): return dt.datetime.fromtimestamp(ms/1000-conf*3600,tz).date()
R=collections.defaultdict(lambda: collections.Counter())
card_did={cid:did for cid,did in c.execute('select id,did from cards')}
ret=collections.defaultdict(lambda: [0,0]); retY=collections.defaultdict(lambda:[0,0]); retM=collections.defaultdict(lambda:[0,0])
for rid,cid,ease,ivl,lastivl,tm,typ in c.execute('select id,cid,ease,ivl,lastIvl,time,type from revlog where id>?',(int((now.timestamp()-15*86400)*1000),)):
    d=dayof(rid); did=card_did.get(cid); nm=decks.get(did,'?')
    if not nm.startswith('MIR'): R[d]['otros']+=1; continue
    R[d]['n']+=1; R[d]['seg']+=tm/1000
    if typ==0: R[d]['nuevas']+=1
    if typ==1:
        s=nm.split('\x1f')[1] if '\x1f' in nm else nm
        if d>=dt.date(2026,12,1):
            ret[s][0]+=1; ret[s][1]+= ease>1
            (retY if lastivl<21 else retM)[s][0]+=1; (retY if lastivl<21 else retM)[s][1]+=ease>1
for d in sorted(R): print(d, R[d]['n'],'rev', round(R[d]['seg']/60),'min', R[d]['nuevas'],'nuevas', R[d]['otros'],'otros')
print('retención 1-8 dic (repasos):')
for s in ret: print('  ',s, ret[s][0], '%.1f%%'%(100*ret[s][1]/ret[s][0]), 'jóvenes %.1f%% (%d)'%(100*retY[s][1]/max(1,retY[s][0]),retY[s][0]), 'maduras %.1f%% (%d)'%(100*retM[s][1]/max(1,retM[s][0]),retM[s][0]))
A=[sum(v[0] for v in ret.values()), sum(v[1] for v in ret.values())]; print('  TOTAL',A[0],'%.1f%%'%(100*A[1]/A[0]))
