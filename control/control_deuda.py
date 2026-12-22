"""CONTROL ANTI-DEUDA. Cruza cada bloque del Plan ya pasado con los mazos reales de Anki. Uso: python3 control/control_deuda.py <collection.anki2> <plan.html> [AAAA-MM-DD hoy]
Se pasa al EMPEZAR y al CERRAR cada día. Si sale algo en ROJO que no esté en «Tarjetas que te debo», no se estudia nada nuevo de Top más bajo hasta apuntarlo."""
import sqlite3,re,json,sys,collections,datetime
c=sqlite3.connect(sys.argv[1]);c.create_collation('unicase',lambda a,b:(a.lower()>b.lower())-(a.lower()<b.lower()))
hoy=sys.argv[3] if len(sys.argv)>3 else datetime.date.today().isoformat()
h=open(sys.argv[2],encoding='utf8').read();W,_=json.JSONDecoder().raw_decode(h[h.index('var WEEKS = ')+12:])
D={i:n.replace('\x1f','::') for i,n in c.execute('select id,name from decks')};N=collections.Counter();B=collections.defaultdict(set)
A={'01':'DG','03':'CD','06':'NM','08':'GC','13':'NF','14':'PQ','16':'OR','17':'DM'}
for d,o in c.execute('select did,odid from cards'):
    p=D[o or d].split('::')
    if p[0]!='MIR' or len(p)<3: continue
    for t in re.findall(r'\bT(\d+)\b',p[2]): N[A.get(p[1][:2]),int(t)]+=1
def asig(t):
    m=re.search(r'Estudio (\w\w)\b',t['tx'])
    return m.group(1) if m else {'car':'CD','neu':'NM','nf':'NF','gc':'GC','psq':'PQ','dg':'DG','or':'OR'}.get(t['t'])
est={}
for w in W:
  for d in w['days']:
    if d['k']>=hoy: continue
    for t in d['tasks']:
      if t['t'] in('ank','bq','rep') or 'lase' in t['tx'][:6] or 'irecto' in t['tx']: continue
      for n in re.findall(r'\bT(\d+)',re.sub(r'\(Top[^)]*\)','',t['tx'])): est.setdefault((asig(t),int(n)),d['k'])
bad=[(a,n,k,N[a,n]) for (a,n),k in sorted(est.items(),key=lambda x:x[1]) if N[a,n]==0]
print(len(est),'temas estudiados según el Plan ·',len(bad),'SIN NINGUNA tarjeta')
for a,n,k,x in bad: print('  🔴',a,'T%d'%n,'· estudiado el',k)
