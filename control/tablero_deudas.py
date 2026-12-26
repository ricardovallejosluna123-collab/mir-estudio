"""TABLERO DE DEUDAS (26 dic 2026, idea de Ricardo). Lee deudas/registro.json, comprueba cada deuda EN SU ANKI y escribe deudas/TABLERO.md.
Uso: python3 control/tablero_deudas.py <collection.anki2> [AAAA-MM-DD hoy]. Se pasa al EMPEZAR y al CERRAR el día.
Una deuda solo se cierra sola: cuando sus tarjetas aparecen en la colección. Nunca a mano."""
import sqlite3,re,json,sys,os,datetime
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));J=json.load(open(R+'/deudas/registro.json',encoding='utf8'))
hoy=sys.argv[2] if len(sys.argv)>2 else (datetime.datetime.utcnow()-datetime.timedelta(hours=5)).date().isoformat()
c=sqlite3.connect(sys.argv[1]);c.create_collation('unicase',lambda a,b:(a.lower()>b.lower())-(a.lower()<b.lower()))
A={'GC':'08','NM':'06','CD':'03','PQ':'14','DG':'01','NF':'13','OR':'16','DM':'17'}
D={i:n.replace('\x1f','::') for i,n in c.execute('select id,name from decks')}
T=[(D[o or d],q,r) for d,o,q,r in c.execute('select did,odid,queue,reps from cards')]
def cuenta(asig,temas,b):
    x=[(q,r) for n,q,r in T if n.startswith('MIR::'+A[asig]) and len(n.split('::'))>3 and any(re.search(r'\bT%d\b'%t,n.split('::')[2]) for t in temas) and (b=='express' or re.match(r'%s0?%s\b'%(b[0],b[1:]),n.split('::')[3]))]
    return len(x),sum(q!=-1 for q,r in x),sum(q!=-1 and r>0 for q,r in x)
def f(s): return '%d/%d'%(int(s[8:]),int(s[5:7])) if s else 'sin fecha'
filas=[];tot=hech=gen=venc=0;gt=gh=0
for r in J['tarjetas']:
    a=r['id'][:2];temas=r.get('temas') or [int(re.search(r'T(\d+)',r['tema']).group(1))]
    k=[cuenta(a,temas,b) for b in r['bloques']];n=len(r['bloques']);tot+=n
    ok=sum(x[0]>0 for x in k);hech+=ok
    if a=='GC': gt+=n;gh+=ok
    s=[sum(x[i] for x in k) for i in range(3)]
    if ok==n: e='✅ En Anki (%d; vistas %d de %d activas)'%tuple([s[0],s[2],s[1]])
    elif r.get('hechas'): e='📥 Hechas, falta importar';gen+=n
    elif r['fecha']<hoy: e='🔴 VENCIDA';venc+=n-ok
    elif r['fecha']==hoy: e='🟠 Toca hoy'
    else: e='⏳ Pendiente'
    filas.append((e,r,n))
o=['# 📌 Tablero de deudas','_Se genera solo con `control/tablero_deudas.py`. Comprobado en Anki. Fecha: %s_'%hoy,'',
 '**Tarjetas atrasadas: %d de %d bloques en Anki · %d hechos sin importar · %d vencidos** · Ginecología: %d de %d'%(hech,tot,gen,venc,gh,gt),'',
 '## 🟡 Mediano plazo (tiene fecha en el Plan)','| Tema | Bloques | Preguntas MIR | Estudiado | Fecha | Estado |','|---|---|---|---|---|---|']
for e,r,n in filas: o.append('| %s%s | %s | %s | %s | %s | %s |'%(r['tema'],' (Top %02d)'%r['top'] if r['top'] else '',', '.join(r['bloques']),r['preguntas'] or '–',f(r['estudiado']),f(r['fecha']),e))
nt=[r for _,r,_ in filas if r.get('nota')]
if nt: o+=['']+['- **%s**: %s'%(r['tema'],r['nota']) for r in nt]
for pl,t in (('medio','## 🟡 Otras de mediano plazo'),('largo','## 🔵 Largo plazo')):
    o+=['',t]
    for x in J['otras']:
        if x['plazo']==pl and x['estado']!='hecha':
            v=' 🔴 VENCIDA' if x['fecha'] and x['fecha']<hoy else ''
            o.append('- **%s** · %s · lo hace: %s%s%s'%(x['que'],f(x['fecha']) ,x['quien'],'. '+x['nota'] if x.get('nota') else '',v))
res=[q for (tg,q) in c.execute("select n.tags,c.queue from notes n join cards c on c.nid=n.id where n.tags like '% reserva %'")]
o+=['','En reserva ahora mismo: %d tarjetas.'%sum(q==-1 for q in res)]
open(R+'/deudas/TABLERO.md','w',encoding='utf8').write('\n'.join(o)+'\n');print('\n'.join(o))
