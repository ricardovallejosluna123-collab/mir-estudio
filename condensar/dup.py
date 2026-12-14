import sqlite3,re,html,collections,itertools,json,unicodedata
c=sqlite3.connect('collection.anki2')
decks={r[0]:r[1].replace('\x1f','::') for r in c.execute('select id,name from decks')}
def norm(t):
    t=html.unescape(re.sub('<[^>]+>',' ',t)).lower()
    t=unicodedata.normalize('NFD',t); t=''.join(ch for ch in t if unicodedata.category(ch)!='Mn')
    return re.findall(r'[a-z0-9]{3,}',t)
notes={}
for nid,flds,mod in c.execute('select id,flds,mod from notes'): notes[nid]=(flds,mod)
bysub=collections.defaultdict(dict)
for nid,did,odid,q,reps in c.execute('select nid,did,odid,queue,reps from cards'):
    n=decks.get(odid or did,'').split('::')
    if n[0]!='MIR' or len(n)<3 or q==-1: continue
    if n[1] in ('17 Dermatologia','16 Otorrinolaringologia'): continue
    f=notes[nid][0].split('\x1f'); 
    w=norm(' '.join(f[:2]))
    bysub[n[1]][nid]=(set(zip(w,w[1:])),n[2],f[0][:110],reps,notes[nid][1])
pairs=collections.Counter(); ex=collections.defaultdict(list)
for s,d in bysub.items():
    items=list(d.items())
    for (a,(sa,ta,fa,ra,ma)),(b,(sb,tb,fb,rb,mb)) in itertools.combinations(items,2):
        if not sa or not sb: continue
        j=len(sa&sb)/min(len(sa),len(sb))
        if j>=0.45:
            pairs[s]+=1
            ex[s].append((round(j,2),ta[:40],re.sub('<[^>]+>','',fa)[:90],re.sub('<[^>]+>','',fb)[:90]))
for s in pairs: print(s,'pares candidatos:',pairs[s],'de',len(bysub[s]),'notas')
for s in ex:
    for e in sorted(ex[s],reverse=True)[:3]: print('  ',e)
json.dump({s:sorted(v,reverse=True) for s,v in ex.items()},open('duplicados_candidatos.json','w'),ensure_ascii=False,indent=0)
