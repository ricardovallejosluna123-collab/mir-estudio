import json,datetime as dt
A=json.load(open('alloc.json'))
D=dt.date;iso=lambda d:d.isoformat()
days=A['days']
ev={}
def add(s,kind,txt): ev.setdefault(s,[]).append([kind,txt])
for k,s in A['testpre'].items(): add(s,'test','Test '+k+' PRE')
for k,s in A['testpost'].items(): add(s,'testpost','Test '+k+' POST')
for k,t,s in A['classes']:
    add(s,'clase',t+' · 10:00 Lima')
    a=iso(D.fromisoformat(s)+dt.timedelta(3))
    nm=t.replace('Clase ','clase ').replace('Masterclass','masterclass')
    if k=='MC': add('2027-02-20','degr','📼 Bloque de clase: masterclass MC (la degrabada llega el jueves 18; se hace hoy sábado, que tiene 4 bloques)')
    elif k in ('IF','NR','ED','DG','CD','NM','GC'): add(a,'degr','📼 Llega degrabada '+nm+' → bloque de clase')
    else: add(a,'degr','📼 Si AMIR sube la degrabada de la '+nm+' → bloque de clase (asignatura fuera del Top 8: solo si la hay)')
# 2 dic: simulacros (de todo el MIR) cada 2 semanas, en domingo; corrección = lunes siguiente (VTS grabado)
OFI={'05':'2026-12-05','06':'2026-12-12'}; OFI.update({n:s for s,n in A['sm'].items()})
MYSM={'05':'2026-12-06','06':'2026-12-20','07':'2027-01-10','08':'2027-01-24','09':'2027-02-07','10':'2027-02-21','11':'2027-03-07','12':'2027-04-11','13':'2027-04-25','14':'2027-05-16','15':'2027-05-30'}
SMSUN=set(MYSM.values())
_posts=set(A['testpost'].values())
for n,su in MYSM.items():
    o=D.fromisoformat(OFI[n]); add(su,'sm','Simulacro SM %s (de todo el MIR; oficial: sáb %d/%d)'%(n,o.day,o.month))
    if n=='05': continue  # la corrección de la SM 05 ya está en el Plan el 9 dic
    c=D.fromisoformat(su)+dt.timedelta(1)
    SMSUN.add(iso(c))  # ese día tampoco hay banco mixto
    add(iso(c),'vts','Corrección del simulacro SM %s (VTS grabado + revisar falladas)'%n)
add('2027-05-01','fest','Festivo'); add('2027-05-29','fin','Fin de fase')
# Plan items before HM (from Plan de Estudio)

import re as _re
_h=open('../plan/plan_live.html').read()
_W=json.loads(_re.search(r'var WEEKS\s*=\s*(\[.*?\]);\s*\n',_h,_re.S).group(1))
_mon={'nov':11,'dic':12,'ene':1}
pre={}; planvac=set(); planpausa=set()
def _code(tx):
    for k,c in [('Otorr','OR'),('OR','OR'),('Cardio','CD'),('Neumo','NM'),('Gine','GC'),('GC','GC'),('Digest','DG'),('DG','DG'),('Psiq','PQ')]:
        if k in tx: return c
    return 'DG'
def _short(tx):
    m=_re.match(r'^Libro Gordo (\w+) \+ Estudio \w+: (.*)$',tx)
    if m: return m.group(1)+' · '+m.group(2)
    return tx
for w in _W:
  for dd in w['days']:
    m=_mon[str(dd['m']).strip()[:3].lower()]; y=2026 if m>=11 else 2027
    day=D(y,m,int(dd['d'])); s=iso(day)
    if not (D(2026,12,2)<=day<=D(2027,1,8)): continue
    badge=dd.get('badge') or ''
    if 'Pausa' in badge: planpausa.add(s); add(s,'fest','Pausa: solo Anki si te apetece')
    if 'Vacaciones' in badge: planvac.add(s)
    if 'Festivo' in badge: add(s,'fest','Festivo AMIR (día normal de estudio)')
    for t in dd['tasks']:
        tx=t.get('tx',''); bn=t.get('bn')
        if tx.startswith('✅') or tx.startswith('Anki ·') or tx.startswith('Anki:'): continue
        if tx.startswith('VTS 06'): continue  # pasa al 21 dic
        if isinstance(bn,(int,float)) and bn>0:
            pre.setdefault(s,[]).append([_code(tx),_short(tx),int(bn)])
        elif tx.startswith('VTS'): add(s,'vts',tx)
        elif 'SM 0' in tx: pass  # se colocan arriba (MYSM)
        elif tx.startswith('Clase grabada'): add(s,'deuda','Claude: '+tx)
        elif tx.startswith('Clase'): add(s,'clase',tx+' · 10:00-15:30 Lima')
        elif 'POST' in tx: add(s,'testpost',tx.replace('Test ','Test ').replace(': POST Estudio',' POST'))
        elif 'PRE' in tx: add(s,'test',tx.replace(': PRE Estudio',' PRE'))
        elif tx.startswith('VTS'): add(s,'vts',tx)
        elif 'Banco AMIR mixto' in tx: add(s,'banco','Banco MIR mixto · 25-30 preguntas')
        elif 'Anki directo' in tx: add(s,'anki','21:30 · '+tx.replace(' con Claude','')+' (Claude)')
        elif 'que te debo' in tx: add(s,'deuda','Claude: '+tx.replace('Tarjetas Anki que te debo: ','tarjetas pendientes · '))
        elif tx.startswith('Repaso') or 'repaso' in tx: add(s,'rep',tx)
        elif 'Colchón' in tx: add(s,'rep',tx)
        elif 'redistribuye' in tx: add(s,'anki','09:30 · Claude ajusta el reparto de nuevas')
# --- correcciones de fines de semana
def _set(s,i,label,n): pre[s][i][1]=label; pre[s][i][2]=n
_set('2026-12-06',1,'Neumología T6 · TEP (b) B3',1)
pre['2026-12-08'].append(['NM','Neumología T6 · TEP (b) B4 (fin) · pasa del domingo 6',1])
ev['2026-12-06']=[e for e in ev['2026-12-06'] if e[0]!='banco']
ev['2026-12-08']=[e for e in ev['2026-12-08'] if e[0]!='banco']
_set('2026-12-13',0,'DG · T28 · EII B4 (fin) + T36 · Enfermedades inflamatorias del esófago (Top 05) B1-B2',3)
pre['2026-12-15'].append(['DG','DG · T36 · Esófago B3 (fin) · pasa del domingo 13',1])
_set('2026-12-19',0,'DG · T43 · Obstrucción B3 (fin) + T50 · Patología anal y perianal (Top 14) B1-B3',4)
pre['2026-12-18'].append(['DG','DG · T43 · Obstrucción B2 · pasa del sábado 19',1])
# 2 dic: los simulacros pasan al domingo -> el sábado sube a 4 bloques y el domingo de simulacro queda en 2
pre['2026-12-05']=[['CD','Cardiología T3 · Fármacos B2-B4 (fin)',3],['NM','Neumología T6 · TEP (b) B3',1]]
pre['2026-12-06']=[['CD','Cardiología T7 · Bradicardias B1-B2 (fin de Cardiología)',2]]
pre['2026-12-12']=[['DG','DG · T28 · Enfermedad inflamatoria intestinal (Top 04) B1-B4 (fin)',4]]
pre['2026-12-13']=[['DG','DG · T36 · Enfermedades inflamatorias del esófago (Top 05) B1-B2',2]]
pre['2026-12-20']=[['DG','DG · express T5+T7 · express T14',2]]
pre['2026-12-22'].append(['DG','DG · express T33 · pasa del domingo 20',1])
# (correcciones de fin de semana de diciembre (regla: domingo 2-3, sábado 3-4) ---
def _mv(src,dst,old_label,new_src_label,new_dst_label,n):
    for it in pre[src]:
        if it[1]==old_label:
            it[1]=new_src_label; it[2]-=n
    pre[dst].append([pre[src][0][0] if False else _code(old_label),new_dst_label,n])

rep={'2027-01-09':'Repaso DG con el Libro Gordo: Top 01-06','2027-01-11':'Repaso DG con el Libro Gordo: Top 07-17 y express','2027-01-12':'Repaso DG: cirugía'}
for s,t in rep.items(): add(s,'rep',t)
add('2027-04-01','anki','Colchón · Anki al día: vencidas + tarjetas que más fallas')
for s,t in [('2027-04-08','Digestivo (Top 1)'),('2027-04-09','Cardiología (Top 3) + Neumología (Top 6)'),('2027-04-13','Infecciosas (Top 4) + Miscelánea (Top 2)'),('2027-04-14','Endocrino (Top 7)')]:
    add(s,'rep','Colchón · repaso de Top altos con Banco MIR + Libro Gordo: '+t)
add('2027-03-18','rep','Día de 3 bloques. Si Endocrino se atrasó, hoy se termina ED y Neurología empieza mañana')
add('2027-02-05','rep','Colchón. Si hoy no hay nada pendiente: adelantar Urología 1 día para dejar 9-12 feb a 4 bloques')
for s in ['2027-03-27','2027-03-28','2027-04-02']: add(s,'fest','Descanso')
add('2027-03-12','fest','LIBRE · asunto personal (sin bloques)')
# banco
banco=set(['2027-01-10','2027-01-13','2027-01-14','2027-01-17'])
d=D(2027,1,18)
posts=set(A['testpost'].values())
while d<=D(2027,5,27):
    if d.weekday() in (1,3,6):
        s=iso(d); x=d
        while iso(x) in posts or iso(x)=='2027-05-29': x+=dt.timedelta(1)
        banco.add(iso(x))
    d+=dt.timedelta(1)
for s in banco:
    if s in ('2027-03-27','2027-03-28','2027-04-01','2027-04-02','2027-03-18'): continue
    add(s,'banco','Banco MIR mixto · 25-30 preguntas')
for su in SMSUN:
    if su in ev: ev[su]=[e for e in ev[su] if e[0]!='banco']
out=[]
d=D(2026,12,2)
while d<=D(2027,5,30):
    s=iso(d); v=days.get(s,dict(cap=0,items=[],used=0))
    items=[]
    for p in pre.get(s,[]): items.append(dict(s=p[0],label=p[1],n=p[2],plan=1))
    for it in v['items']:
        t='+'.join('T%d'%x for x in it['t'])
        items.append(dict(s=it['s'],t=t,name=it['name'],top=it['top'],kind=it['kind'],a=it['a'],b=it['b'],n=it['n'],q=it['q']))
    an=[]
    for a in v.get('anki',[]): an.append(a['s']+' '+', '.join('T%d'%x for x in a['t']))
    vac= (D(2027,3,22)<=d<=D(2027,4,4)); avac= s in planvac
    used=v['used']+sum(p[2] for p in pre.get(s,[]))
    out.append(dict(d=s,wd=d.weekday(),cap=v['cap'],used=used,items=items,ev=ev.get(s,[]),anki=an,vac=vac,avac=avac))
    d+=dt.timedelta(1)
summ=A['summary']
json.dump(dict(days=out,summary=summ),open('data.json','w'),ensure_ascii=False)
print(len(out), sum(x['used'] for x in out if x['d']>='2027-01-08'))
