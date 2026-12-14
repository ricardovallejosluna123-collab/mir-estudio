import sqlite3,datetime,json,collections,re,glob,html
c=sqlite3.connect('collection.anki2')
decks={r[0]:r[1] for r in c.execute('select id,name from decks')}
def path(did): return decks.get(did,'?').replace('\x1f','::').split('::')
def subj(did):
    n=path(did); return n[1] if n[0]=='MIR' and len(n)>1 else None
def day(ms): return (datetime.datetime.fromtimestamp(ms/1000)-datetime.timedelta(hours=4)).date()
W0=datetime.date(2026,12,7); P0=datetime.date(2026,11,30)
D=collections.defaultdict(collections.Counter); S=collections.defaultdict(collections.Counter); SP=collections.defaultdict(collections.Counter)
fails=collections.Counter(); failsubj={}
q='select r.id,r.cid,r.ease,r.type,r.time,r.lastIvl,c.did,c.odid from revlog r join cards c on c.id=r.cid where r.id>?'
for rid,cid,ease,typ,tm,last,did,odid in c.execute(q,(int(datetime.datetime(2026,11,30,4).timestamp()*1000),)):
    s=subj(odid or did)
    if not s: continue
    d=day(rid)
    if d<W0:
        if typ==1 and ease>0: SP[s]['rep']+=1; SP[s]['ok']+=ease>1; SP['TOTAL']['rep']+=1; SP['TOTAL']['ok']+=ease>1
        continue
    k=D[d.isoformat()]; k['n']+=1; k['t']+=min(tm,60000)/1000
    if typ==0: k['nuevas']+=1
    if ease==1: k['otra']+=1
    if typ==1 and ease>0:
        k['rep']+=1; k['ok']+=ease>1
        S[s]['rep']+=1; S[s]['ok']+=ease>1
        mad='mad' if last>=21 else 'jov'
        S[s][mad]+=1; S[s][mad+'ok']+=ease>1
    S[s]['n']+=1; S[s]['t']+=min(tm,60000)/1000
    if ease==1: fails[cid]+=1; failsubj[cid]=s
print('DÍA        tarj  min  s/t  nuevas  ret%  otra')
for d in sorted(D):
    k=D[d]; print(d,k['n'],round(k['t']/60),round(k['t']/k['n'],1),k['nuevas'],round(100*k['ok']/k['rep']),k['otra'])
T=collections.Counter()
for k in D.values(): T.update(k)
print('SEMANA',T['n'],round(T['t']/60),'min',round(T['t']/T['n'],1),'s/t nuevas',T['nuevas'],'ret',round(100*T['ok']/T['rep']),'% (sem. anterior',round(100*SP['TOTAL']['ok']/SP['TOTAL']['rep']),'%)')
print('\nASIG repasos ret% (maduras/jóvenes) s/t | sem.ant ret%')
for s,k in sorted(S.items(),key=lambda x:-x[1]['n']):
    r=lambda a,b: round(100*k[b]/k[a]) if k[a] else None
    print(s,k['rep'],r('rep','ok'),'(',r('mad','madok'),'/',r('jov','jovok'),')',round(k['t']/k['n'],1),'|',round(100*SP[s]['ok']/SP[s]['rep']) if SP[s]['rep'] else None)
# vencidas y nuevas pendientes
crt=c.execute('select crt from col').fetchone()[0]
today=(datetime.datetime.now()-datetime.timedelta(hours=4)).date()
tdn=(datetime.datetime.combine(today,datetime.time(4))-datetime.datetime.fromtimestamp(crt)).days
V=collections.Counter(); N=collections.Counter(); SUSP=collections.Counter()
for did,odid,q_,due,typ in c.execute('select did,odid,queue,due,type from cards'):
    s=subj(odid or did)
    if not s: continue
    if q_==2 and due<=tdn+1: V[s]+=1   # vencidas para mañana lunes
    if q_==0: N[s]+=1
    if q_==-1: SUSP[s]+=1
print('\nVencidas para el lunes 14 (incluye atrasadas):',dict(V),'TOTAL',sum(V.values()))
print('Nuevas sin ver:',dict(N),'TOTAL',sum(N.values()))
print('Suspendidas:',dict(SUSP))
print('\nMÁS FALLADAS (semana):')
out=[]
for cid,n in fails.most_common(15):
    nid,did,lapses=c.execute('select nid,did,lapses from cards where id=?',(cid,)).fetchone()
    f=c.execute('select flds,tags from notes where id=?',(nid,)).fetchone()
    t=re.sub('<[^>]+>',' ',html.unescape(f[0].split('\x1f')[0])); t=re.sub(r'\s+',' ',t).strip()[:150]
    dk='::'.join(path(did)[1:3])
    print(n,'fallos | lapses',lapses,'|',dk,'|',t)
    out.append((n,lapses,dk,t))
lee=c.execute("select count(*) from notes where tags like '% leech %'").fetchone()[0]; print('sanguijuelas (leech):',lee)
json.dump({'dias':{d:dict(D[d]) for d in D},'asig':{s:dict(S[s]) for s in S},'vencidas':V,'nuevas':N,'fallos':out},open('semana_7_13.json','w'),ensure_ascii=False,default=dict)
