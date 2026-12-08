import re,json,collections,datetime as dt
h=open('live_v85.html').read(); m=re.search(r'var WEEKS = (\[.*?\]);\n',h,re.S); W=json.loads(m.group(1))
D={d['k']:d for w in W for d in w['days']}
LG=json.load(open('/home/claude/w/lg_por_tema.json'))
SUBJ={'gc':'Ginecología y Obstetricia','neu':'Neumología y Cirugía Torácica','dg':'Digestivo y Cirugía General','car':'Cardiología y Cirugía Cardiovascular','psq':'Psiquiatría','hm':'Hematología','if':'Infecciosas y Microbiología','ur':'Urología','mc':'Miscelánea y Ciencias Básicas','im':'Inmunología','ed':'Endocrinología','nr':'Neurología y Neurocirugía','of':'Oftalmología','tm':'Traumatología y Cirugía Ortopédica','pd':'Pediatría','rm':'Reumatología','et':'Estadística y Epidemiología'}
FUT=lambda k: k>='2026-12-08'
log=collections.Counter()
NOISE=[r'^Revisión del 8 dic', r'palabras por bloque\)', r'^Reparto del 7 dic', r'^Repartido el 7 dic', r'^Colchón del reparto', r'Preguntas MIR en el Libro Gordo', r'^Pasa del', r'^Pasan? de', r'^Antes «Banco', r'^Contado en el manual', r'^\d[\d.]* palabras', r'^Hoy no hay banco mixto', r'^\(?≈ ?1\.?$', r'^Revisado con el manual']
def clean(sub):
    parts=re.split(r'(?<=[.!?»)])\s+',sub or '')
    keep=[p for p in parts if p and not any(re.search(n,p) for n in NOISE)]
    return ' '.join(keep).strip()
def lgline(t,old):
    s=t['t']; tx=t['tx'].split(': ',1)[-1]
    nums=[]
    for x in re.findall(r'T(\d+)',tx):
        if x not in nums: nums.append(x)
    pairs=dict(re.findall(r'T(\d+): (\d+)',old or ''))
    d=LG.get(SUBJ.get(s,''),{})
    out=[]
    for n in nums:
        v=d.get(n, pairs.get(n))
        if v is None and d: v=0
        if v is not None: out.append('T%s %s'%(n,v))
    return ('Preguntas MIR en el Libro Gordo: '+' · '.join(out)+'.') if out else ''
# 1) limpiar notas y rehacer la línea del Libro Gordo en las tareas de estudio
for k,d in D.items():
    if not FUT(k): continue
    for t in d['tasks']:
        old=t.get('sub','')
        new=clean(old)
        if t.get('bn') and 'Estudio' in t['tx'] and t['t'] not in ('rep',):
            L=lgline(t,old); new=(L+' '+new).strip() if L else new
        if new!=old: t['sub']=new; log['notas limpiadas']+=1
# 2) Anki diario
P={k for k,d in D.items() if 'Pausa' in (d.get('badge') or '')}
V={k for k,d in D.items() if 'Vacaciones' in (d.get('badge') or '')}
SES='Por especialidad: 9:00-11:30 Top altos y 11:45-14:00 el resto.'
for k,d in D.items():
    if not FUT(k): continue
    for t in d['tasks']:
        if t['t']!='ank': continue
        feb=k>='2027-02-01'
        extra=' De febrero a mayo, 3.ª sesión de 20:00 a 21:00 si quedan.' if feb else ''
        if k in P:
            t['tx']='Anki · todas las vencidas (sin nuevas)'; t['sub']='Pausa: solo repasos, sin nuevas.'
        elif k=='2027-03-12':
            t['tx']='Anki · todas las vencidas (sin nuevas)'; t['sub']='Día libre: sin bloques ni nuevas.'
        elif k in V:
            t['tx']='Anki · todas las vencidas + 90 nuevas'; t['sub']='Vacaciones AMIR: 90 nuevas para comerse el atraso (plan del 8 dic). Sin tope de repasos. '+SES
        elif k>='2027-03-15':
            t['tx']='Anki · todas las vencidas + las nuevas del día anterior'; t['sub']='Previsión: el atraso llega a 0 hacia el 15 de marzo; desde entonces solo entran las tarjetas del día anterior (~35-45). Si el control del viernes dice que aún queda atraso, sigue en 55. '+SES+extra
        else:
            t['tx']='Anki · todas las vencidas + 55 nuevas'; t['sub']='Plan del 8 dic: sin tope de repasos y 55 nuevas repartidas por asignatura (el reparto lo ajusta Claude en el control del viernes). Si una semana el Anki pasa de 4 h al día, esa semana bajan a 40. '+SES+extra
        log['tareas de Anki']+=1
# 3) quitar tareas que ya no sirven
DROP=[r'^Dejar las nuevas en 35', r'^Subir nuevas a 120', r'^Revisar la carga de vencidas antes de la pausa', r'^Revisar vencidas de la pausa', r'^Repaso semanal: corregir con Claude lo del mini simulacro', r'^Ligero o libre', r'^Con la transcripción, avanzar', r'^Estudio GC: repaso', r'^Día de 3 bloques\. Si Endocrino', r'^Control a mitad de la pausa', r'^Digestivo · Anki directo', r'^Nefrología · Anki directo', r'^Psiquiatría · Anki directo \(T6']
for k,d in D.items():
    if not FUT(k): continue
    n=len(d['tasks']); d['tasks']=[t for t in d['tasks'] if not any(re.search(p,t['tx']) for p in DROP)]
    log['tareas quitadas']+=n-len(d['tasks'])
# 4) Anki directo: fuera los temas de 0 preguntas (nivel C)
for k,d in D.items():
    if not FUT(k): continue
    for t in list(d['tasks']):
        mm=re.match(r'(.+?) · Anki directo \((.+)\)',t['tx'])
        if not mm: continue
        s=SUBJ.get(t['t']) or {'Hematología':'Hematología','Urología':'Urología','Inmunología':'Inmunología','Endocrino':'Endocrinología','Neurología':'Neurología y Neurocirugía','Oftalmología':'Oftalmología','Pediatría':'Pediatría','Reumatología':'Reumatología','Estadística y Epidemiología':'Estadística y Epidemiología'}.get(mm.group(1))
        s=s if s in LG else {'Hematología':'Hematología','Urología':'Urología','Inmunología':'Inmunología','Endocrino':'Endocrinología','Neurología':'Neurología y Neurocirugía','Oftalmología':'Oftalmología','Pediatría':'Pediatría','Reumatología':'Reumatología','Estadística y Epidemiología':'Estadística y Epidemiología'}.get(mm.group(1))
        cnt=LG[s]; tops=re.findall(r'T(\d+)',mm.group(2))
        B=[(x,cnt.get(x,0)) for x in tops if cnt.get(x,0)>=1]; C=[x for x in tops if cnt.get(x,0)==0]
        if not B: d['tasks'].remove(t); log['directo quitados (todo nivel C)']+=1; continue
        B.sort(key=lambda x:-x[1])
        t['tx']='%s · Anki directo (%s)'%(mm.group(1),', '.join('T'+x for x,_ in B))
        tres=[('T'+x) for x,v in B if v>=3]
        t['sub']=('Solo temas con 1-3 preguntas: '+' · '.join('T%s %d'%(x,v) for x,v in B)+'. Cada uno: sus preguntas del Libro Gordo + el dato llave (≈5 tarjetas). '
                  +('Los de 0 preguntas ('+', '.join('T'+x for x in C)+') quedan fuera (nivel C). ' if C else '')
                  +('Ojo: '+', '.join(tres)+' tiene 3 preguntas: va completo (todas sus preguntas). ' if tres else '')
                  +'Claude prepara el mazo y lo importas (≈10 min).')
        log['directo depurados']+=1
# 5) controles y análisis
for k,d in D.items():
    if not FUT(k): continue
    for t in d['tasks']:
        if re.match(r'Control semanal',t['tx']):
            t['tx']='Control semanal con Claude'
            t['sub']='Plan contra mazos reales de Anki, tiempo diario, atraso de nuevas y reparto de las 55 nuevas por asignatura para la semana siguiente. Si el Anki pasó de 4 h al día, la semana siguiente las nuevas bajan a 40.'
        if re.match(r'Análisis semanal',t['tx']):
            t['tx']='Análisis semanal de Anki + Auditoría de Ankis con Claude'
            t['sub']='Retención real, tiempo, tarjetas y temas más fallados; reoptimizar FSRS. Auditoría de Ankis: las tarjetas que marcaste en la semana (★ o bandera roja) con tu nota en «Revisión de tarjetas»; Claude las rehace sobre la MISMA nota y, al importarlas, se quitan la ★ y la bandera. Tope ≈ 25 por domingo (un miércoles extra solo si una semana se juntan muchas más). + Qué temas fallas en los mini simulacros (un tema de nivel B que falla varias veces sube de nivel).'
# 6) deudas de tarjetas
def task(id_,t,tx,sub,time='Lo hace Claude'): return {'id':id_,'t':t,'time':time,'tx':tx,'sub':sub,'opt':0}
for k in ('2026-12-08','2026-12-09'):
    D[k]['tasks']=[t for t in D[k]['tasks'] if not t['tx'].startswith('Tarjetas Anki que te debo')]
S12='≈12 tarjetas por bloque (Top altos hasta 18, express ~10), con tus fallos y los datos del profesor. Las importas por la noche con el resto del día.'
D['2026-12-08']['tasks'].insert(2,task('2026-12-08-deudaA','rep','Tarjetas que te debo (1/3): NM TEP B1-B2 · CD T13 B1-B2 · GC T31 mama B1-B5 · GC T29 uterina B1-B3',S12))
D['2026-12-09']['tasks'].insert(2,task('2026-12-09-deudaB','rep','Tarjetas que te debo (2/3): GC T5 B1-B3 · T10 B1-B2 · T19 B1-B2 · T30 B1-B2 · T28 B1-B3',S12))
D['2026-12-10']['tasks'].insert(2,task('2026-12-10-deudaC','rep','Tarjetas que te debo (3/3): GC T2 B1-B2 · T12 B1-B3 · T23 · T32 B1-B2 · express T20, T22+T24, T25 y T11+T13',S12+' Con esto no queda ninguna deuda. Los «directo» de 0 preguntas de Gine, Derma y Psiquiatría quedan fuera (nivel C).'))
log['deudas reescritas']=3
# 7) Anki: cambios de límite en su sitio
D['2026-12-08']['tasks'].insert(1,task('2026-12-08-ankiplan','ank','Anki: aplicar el plan del 8 dic','Importar las 106 tarjetas pendientes · suspender las 69 de nivel C de Neumo (T16 hemoptisis, T18, T19) · mazo MIR: repasos sin tope (9999) y 55 nuevas.','Antes de los bloques'))
D['2026-12-19']['tasks'].append(task('2026-12-19-ankivac','ank','Anki: desde mañana, 90 nuevas (vacaciones AMIR)','Del 20 dic al 6 ene; en los días de pausa (24, 25, 30, 31 dic y 1 ene), sin nuevas.','Noche'))
D['2027-01-06']['tasks'].append(task('2027-01-06-ankivuelta','ank','Anki: desde mañana, vuelta a 55 nuevas','Fin de las vacaciones AMIR.','Noche'))
# 8) POST GC: repaso rápido antes
for t in D['2026-12-15']['tasks']:
    if t['tx'].startswith('Test GC: POST'): t['sub']+=' Antes, un vistazo de 20 min a las tablas clave de Gine.'
h=h[:m.start(1)]+json.dumps(W,ensure_ascii=False)+h[m.end(1):]
open('live_v86.html','w').write(h); print(dict(log))
# 9) notas de estudio: solo lo útil (pasada 2)
h=open('live_v86.html').read(); m=re.search(r'var WEEKS = (\[.*?\]);\n',h,re.S); W=json.loads(m.group(1))
KEEP={'2026-12-08-t21','2026-12-09-neu-v1','2026-12-10-neu-v0','2026-12-10-gc-v1'}
MOVE=[r'pasa al', r'sube del', r'^Día de SM', r'se usa como día normal', r'^Vacaciones AMIR: \d bloques', r'^Media jornada', r'^Día de simulacro', r'^Cuenta como 1 bloque', r'^\d\)$', r'^4\)\.?$']
n=0
for w in W:
  for d in w['days']:
    if d['k']<'2026-12-08': continue
    for t in d['tasks']:
      if not t.get('bn') or t['id'] in KEEP: continue
      if re.match(r'(Libro Gordo \w+ \+ )?Estudio \w+:',t['tx']):
        L=re.match(r'(Preguntas MIR en el Libro Gordo:[^.]*\.)',t.get('sub',''))
        s=(L.group(1) if L else '')
        if 'express' in t['tx']: s+=' Express: solo lo preguntable (Libro Gordo y marcas MIR del manual).'
        if t['sub']!=s.strip(): t['sub']=s.strip(); n+=1
      else:
        parts=re.split(r'(?<=[.!?»)])\s+',t.get('sub',''))
        s=' '.join(p for p in parts if p and not any(re.search(x,p) for x in MOVE))
        if s!=t.get('sub',''): t['sub']=s; n+=1
print('pasada 2:',n)
h=h[:m.start(1)]+json.dumps(W,ensure_ascii=False)+h[m.end(1):]
open('live_v86.html','w').write(h)
