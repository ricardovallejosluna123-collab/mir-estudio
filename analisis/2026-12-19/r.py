from f import *
D=collections.defaultdict(collections.Counter);SS=collections.defaultdict(collections.Counter);H=collections.defaultdict(collections.Counter)
for rid,e,ty,tm,did,odid in c.execute('select r.id,r.ease,r.type,r.time,c.did,c.odid from revlog r join cards c on c.id=r.cid where r.id>1796360400000'):
    s=subj(odid or did)
    if not s or e==0: continue
    d=(datetime.datetime.fromtimestamp(rid/1000)-datetime.timedelta(hours=6)).date()
    for X in(D[str(d)],SS[s]):
        X['n']+=1;X['<2']+=tm<2000;X['seg']+=tm/1000;X['lent']+=tm>=2000;X['slen']+=tm/1000 if tm>=2000 else 0;X['e%d'%e]+=1
        if tm>=2000:X['L%d'%e]+=1
for X in(D,SS):
  for k in sorted(X):
    v=X[k];print(k,v['n'],'<2s %d%%'%(100*v['<2']/v['n']),'s/leída',round(v['slen']/max(1,v['lent']),1),{g:v['e%d'%g] for g in(1,2,3,4)},'leídas',{g:v['L%d'%g] for g in(1,2,3,4)})
# tarjetas por nº de vistas / lapses
Q=collections.Counter();tm=collections.Counter()
for did,odid,q,l in c.execute('select did,odid,queue,lapses from cards'):
    s=subj(odid or did)
    if s and q==2:Q['>=8' if l>=8 else '6-7' if l>=6 else '4-5' if l>=4 else '0-3']+=1
print(Q)
tops=collections.Counter()
for did,odid,q in c.execute('select did,odid,queue from cards'):
    s=subj(odid or did)
    if s and q==2: tops['::'.join(decks[odid or did].split('::')[1:3])]+=1
for k,v in sorted(tops.items()):print(k,v)
