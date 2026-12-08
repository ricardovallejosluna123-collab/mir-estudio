import re,json,sys,copy
REL=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else []
sys.argv=['x','live_v80.html','/dev/null']
exec(open('reflow.py').read().split("# Colchones que se usan")[0])
R=json.load(open('/home/claude/w/recount.json'))
words={(A,r['t']):r['words'] for A,L in R.items() for r in L}
names={(A,r['t']):r['name'] for A,L in R.items() for r in L}
ORIG={d['k']:sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt')) for d in days}
def T(k,id_): return next(t for t in byk[k]['tasks'] if t['id']==id_)
NOTA="Revisión del 8 dic: recuento completo del Plan."
# --- 1. tareas de esta semana en formato contable
t21=T('2026-12-08','2026-12-08-t21'); t21['tx']="Libro Gordo GC + Estudio GC: T21 · Control de la fertilidad (Top 15) B1"; t21['bl']="1 bloque"
t21['sub']="El T21 tiene 2.522 palabras: son 2 bloques (B2 pasa a los próximos días). "+t21.get('sub','')
byk['2026-12-09']['tasks'].insert(0,{"id":"2026-12-09-t21b2","t":"gc","time":"Tarde","tx":"Libro Gordo GC + Estudio GC: T21 · Control de la fertilidad (Top 15) B2 (fin)","sub":"","bn":1,"bl":"1 bloque","opt":0})
a=T('2026-12-09','2026-12-09-asma-a'); a['tx']="Estudio NM: T5 · Asma (Top 05) B1-B4 (fin)"
e=T('2026-12-10','2026-12-10-espiro'); e['tx']="Estudio NM: express T1 · repaso exprés de espirometría"
q=next(t for t in byk['2026-12-13']['tasks'] if 'esquemas GC T31' in t['tx']); q['tx']="Estudio GC: express T31 · repaso de esquemas de patología mamaria"
# --- 2. Psiquiatría (vacaciones) contada con el manual (T10 algo comprimido: lo preguntable)
PQ={'2026-12-26':"Estudio PQ: T4 · Trastornos de ansiedad (Top 03) B1-B2",'2026-12-27':"Estudio PQ: T4 · Trastornos de ansiedad (Top 03) B3-B4 (fin)",
    '2026-12-28':"Estudio PQ: T11 · Trastornos mentales orgánicos (Top 04) B1 (fin)",'2026-12-29':"Estudio PQ: T9 · Trastornos de la conducta alimentaria (Top 05) B1 (fin)",
    '2027-01-02':"Estudio PQ: T10 · Trastornos por sustancias y adicciones (Top 06) B1-B3 (fin)",
    '2027-01-03':"Estudio PQ: express T13+T12+T14 · personalidad, sueño e infancia (parte 1/2) · express T13+T12+T14 · personalidad, sueño e infancia (parte 2/2)",
    '2027-01-04':"Estudio PQ: express T1+T5 · introducción y somatomorfos"}
for k,tx in PQ.items():
    t=next(t for t in byk[k]['tasks'] if t['t']=='psq' and t.get('bn'))
    t['tx']=tx
    t['bn']=next(n for n in range(1,9) if units_of(dict(t,bn=n)) is not None); t['bl']="%d bloque%s"%(t['bn'],'' if t['bn']==1 else 's')
# --- 3. bloques de clase fijos (degrabadas seguras) y repasos de DG con carga
def clase(k,tx,sub):
    d=byk[k]; i=next((n for n,x in enumerate(d['tasks']) if x['id'].endswith(('cierre1','-mini','deuda0'))),len(d['tasks']))
    d['tasks'].insert(i,{"id":k+"-clasedg","t":"rep","time":"Tarde","tx":tx,"sub":sub,"bn":1,"bl":"1 bloque","opt":0})
clase('2026-12-12',"Llega degrabada clase DG 1 → bloque de clase","Clase del miércoles 9; la degrabada llega ≈3 días después. Cuenta como 1 bloque.")
clase('2026-12-17',"Llega degrabada clase DG 2 → bloque de clase","Clase del lunes 14; la degrabada llega ≈3 días después. Cuenta como 1 bloque.")
for d in days:
    for t in d['tasks']:
        if d['k']>='2027-01-01' and (t['tx'].startswith('Llega degrabada') or t['tx'].startswith('Bloque de clase: masterclass MC')):
            t['bn']=1; t['bl']="1 bloque"
        if t['id'] in ('2027-01-11-rep','2027-01-12-rep'): t['bn']=1; t['bl']="1 bloque (repaso)"; t['t']='rep'
# --- 4. transformación de unidades
SPLIT=['express T6 · Infección de piel','express T15+T7','express T3+T13','express T10+T11']
TONORMAL={('hm','express T11'):('HM',11),('rm','express T13'):('RM',13),('dg','express T14'):('DG',14)}
MAN={'dg':'DG','hm':'HM','if':'IF','ur':'UR','mc':'MC','im':'IM','ed':'ED','nr':'NR','of':'OF','tm':'TM','pd':'PD','rm':'RM','et':'ET'}
def tid(key):
    m2=re.match(r'T(\d+)\b',key); return int(m2.group(1)) if m2 else None
def transform(U):
    out=[]; done=set()
    for u in U:
        if u['express']:
            lab=u['lab']
            if u['t']=='nr' and lab.startswith('express T14+T6'):
                v=dict(u); v.update(key="T14 · Miopatías (Top 13)",lab="T14 · Miopatías (Top 13)",b=1,fin=True,express=False); out.append(v)
                w=dict(u); w.update(key="express T6 · Enfermedades de la placa motora",lab="express T6 · Enfermedades de la placa motora"); out.append(w); continue
            hit=[k for k in TONORMAL if k[0]==u['t'] and lab.startswith(k[1]+' ') or (k[0]==u['t'] and lab==k[1])]
            if hit:
                A,n=TONORMAL[hit[0]]; nb=max(1,round(words[(A,n)]/1300)); nm=re.sub(r'^express T\d+\s*·?\s*','',lab) or names[(A,n)]
                nm=re.sub(r'\s*\(Top \d+\)','',nm); top=re.search(r'\(Top \d+\)',lab); key="T%d · %s%s"%(n,nm,(' '+top.group(0)) if top else '')
                for i in range(1,nb+1):
                    v=dict(u); v.update(key=key,lab=key,b=i,fin=(i==nb),express=False); out.append(v)
                continue
            if any(lab.startswith(p) for p in SPLIT) and '(parte' not in lab:
                for i in (1,2):
                    v=dict(u); v.update(lab=lab+' (parte %d/2)'%i,key=lab+' (parte %d/2)'%i); out.append(v)
                continue
            out.append(u); continue
        n=tid(u['key']); k=(u['t'],n)
        if u['t']=='dg' and n is not None and ('DG',n) in words:
            if k in done: continue
            done.add(k); nb=max(1,round(words[('DG',n)]/1300))
            key=max([x['key'] for x in U if x['t']=='dg' and not x['express'] and tid(x['key'])==n],key=len)
            for i in range(1,nb+1):
                v=dict(u); v.update(key=key,lab=key,b=i,fin=(i==nb)); out.append(v)
            continue
        out.append(u)
    return out
# --- 5. capacidad
COL=['2027-01-07','2027-02-05','2027-02-11','2027-02-18','2027-02-24','2027-02-27','2027-03-05','2027-03-10','2027-03-17','2027-03-19','2027-04-13','2027-04-14','2027-04-15','2027-04-26','2027-05-26','2027-05-27','2027-05-28']
PROT=set(COL)-set(REL)
def cap(d):
    k=d['k']; b=d.get('badge') or ''
    if k=='2026-12-10': return 5
    if k in PROT: return 0
    if 'Pausa' in b or 'Libre' in b or k=='2027-01-09': return 0
    if 'Semana Santa' in b: return ORIG[k]
    return cap_std(d)
SUB={'gc','neu','dg','psq','hm','if','ur','mc','im','ed','nr','of','tm','pd','rm','et'}
ks=[d['k'] for d in days if '2026-12-09'<=d['k']<='2027-05-25']
U=[]
for k in ks:
    d=byk[k]; keep=[]
    for t in d['tasks']:
        if t.get('t') in SUB and (t.get('bn') or 0)>0 and not t.get('opt'):
            u=units_of(t)
            if u is None: raise SystemExit('NO PARSE %s %s'%(k,t['tx']))
            U+=u
        else: keep.append(t)
    d['tasks']=keep
    if 'Colchón' in (d.get('badge') or '') and k not in PROT:
        d['tasks']=[t for t in d['tasks'] if not t['tx'].startswith('Colchón')]; d['badge']=(d.get('badge') or '').replace(' · Colchón','').replace('Colchón','')
U=transform(U); i=0
for k in ks:
    d=byk[k]; c=max(0,cap(d)-bn_day(d)); take=U[i:i+c]; i+=len(take)
    if not take: continue
    grp=[]
    for u in take:
        if grp and grp[-1][0]['t']==u['t'] and grp[-1][0]['pre']==u['pre']: grp[-1].append(u)
        else: grp.append([u])
    idx=next((n for n,t in enumerate(d['tasks']) if t['id'].endswith(('cierre1','-mini','deuda0'))),len(d['tasks']))
    for gi,g in enumerate(grp):
        subs=[]
        for u in g:
            x=re.sub(r'^((Repartido el 7 dic|Bloques recontados el 7 dic|Bloques contados el 7 dic|Reparto del 7 dic|Revisión del 8 dic|Movido el 8 dic)[^.]*\.\s*)+','',u['sub'])
            if x and x not in subs: subs.append(x)
        d['tasks'].insert(idx+gi,{"id":"%s-%s-v%d"%(k,g[0]['t'],gi),"t":g[0]['t'],"time":"Tarde","tx":(g[0]['pre']+': ' if g[0]['pre'] else '')+label(g),"sub":(NOTA+' '+' '.join(subs)).strip(),"bn":len(g),"bl":"%d bloque%s"%(len(g),'' if len(g)==1 else 's'),"opt":0})
print('unidades',len(U),'colocadas',i,'faltan',len(U)-i)
if i<len(U): sys.exit(1)
REST=('Pausa','Semana Santa','Libre','Fin de fase','Simulacro')
for d in days:
    if d['k']<'2026-12-08': continue
    b=sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt'))
    clase_only=all(('degrabada' in t['tx'] or 'Bloque de clase' in t['tx']) for t in d['tasks'] if t.get('bn'))
    if (b==0 or (d['k'] in PROT and clase_only)) and not any(r in (d.get('badge') or '') for r in REST) and d['k']!='2027-01-09':
        if not any(t['tx'].startswith(('Colchón','Repaso')) for t in d['tasks']):
            idx=next((n for n,t in enumerate(d['tasks']) if t['id'].endswith(('cierre1','-mini'))),len(d['tasks']))
            d['tasks'].insert(idx,{"id":d['k']+"-colchon","t":"libre","time":"Tarde","tx":"Colchón: recuperar lo atrasado (si no hay nada, descanso o adelantar lo siguiente)","sub":"Colchón (revisión del 8 dic).","opt":0})
        if 'Colchón' not in (d.get('badge') or ''): d['badge']=((d.get('badge') or '')+' · Colchón').strip(' ·')
open('live_v81.html','w').write(s[:m.start(1)]+json.dumps(W,ensure_ascii=False)+s[m.end(1):])
