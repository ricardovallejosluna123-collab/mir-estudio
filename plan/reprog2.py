import json,re
s=open('plan.html').read()
i=s.find('var WEEKS = ')+len('var WEEKS = ')
W,end=json.JSONDecoder().raw_decode(s[i:])
D={d['k']:d for w in W for d in w['days']}
def bl(n): return "%d bloque%s"%(n,"" if n==1 else "s")
def T(day,tid,t,time,tx,sub,bn=None,opt=0):
    x={"id":f"{day}-{tid}","t":t,"time":time,"tx":tx,"sub":sub,"opt":opt}
    if bn: x["bn"]=bn; x["bl"]=bl(bn)
    return x
# etiquetas por asignatura
for d in D.values():
    for t in d['tasks']:
        if t['t']!='nf': continue
        x=t['tx']
        if 'Nefrolog' in x or ' NF' in x or x.startswith('Test NF'): continue
        if 'Ginecolog' in x or ' GC' in x: t['t']='gc'
        elif 'Otorrino' in x or ' OR' in x: t['t']='or'
        elif 'Digestivo' in x or ' DG' in x: t['t']='dg'
        elif 'transcripci' in x:
            t['t']='gc' if t['id'].startswith('2026-11') else 'dg'
# quitar tareas GC viejas
for k in ['2026-11-18','2026-11-19','2026-11-20','2026-11-21','2026-11-24','2026-11-25','2026-11-26','2026-11-27','2026-11-28']:
    D[k]['tasks']=[t for t in D[k]['tasks'] if not (t['t']=='gc' and t['id'].endswith(('-amir','-trans')))]
Q="Libro Gordo GC + Estudio GC: "
def ins(day,task,before_types=('car','neu')):
    L=D[day]['tasks']
    idx=len(L)
    for j,t in enumerate(L):
        if t['t'] in before_types and t['id'].endswith('-noche'): idx=j;break
    L.insert(idx,task)
D18=D['2026-11-18']
ins('2026-11-18',T('2026-11-18','gc','gc','18:30',Q+"T10 · Estados hipertensivos del embarazo (Top 05)","Adelanto de Ginecología. 8 preguntas en 11 años (la guía lo marca como tema importante). B1: preeclampsia. B2: eclampsia, HELLP y tratamiento. Usa lo que diga la clase de la mañana.",2))
ins('2026-11-19',T('2026-11-19','gc','gc','16:00',Q+"T2 · Diagnóstico prenatal (Top 08) + T5 · Hemorragias del 1.er trimestre (B1)","T2 (5 preguntas): B1 ecografía y cribado de anomalías estructurales; B2 cribado de aneuploidías y pruebas invasivas. T5 (8 preguntas, Top 04): B1 aborto e incompetencia cervical. T1 y T4 (0 preguntas): saltar. T3 CIR (3): directo a Anki.",3))
ins('2026-11-20',T('2026-11-20','gc','gc','16:00',Q+"T5 · Hemorragias del 1.er trimestre (B2 y B3) + T12 · Parto pretérmino (B1)","T5: B2 gestación ectópica; B3 enfermedad trofoblástica gestacional. T12 (5 preguntas, Top 09): B1 amenaza de parto pretérmino. T6 (3) y T7 (0): T7 saltar, T6 directo a Anki.",3))
ins('2026-11-21',T('2026-11-21','gc','gc','Tarde',Q+"T12 · Parto pretérmino (B2) + T19 · Amenorreas (B1 y B2)","T12 B2: rotura prematura de membranas y corioamnionitis. T19 (10 preguntas, Top 03): B1 amenorrea primaria; B2 amenorreas secundarias. T8 (2) y T9 (4): directo a Anki.",3))
ins('2026-11-24',T('2026-11-24','gc','gc','16:00',Q+"T19 (B3) + T23 · Endometriosis + T28 · Cérvix (B1)","T19 B3: trastornos de la diferenciación sexual. T23 (5 preguntas, Top 10): 1 bloque. T28 (6 preguntas, Top 07): B1 patología benigna y procesos premalignos (VPH, lesiones). T11 (4), T13, T14, T16, T17: directo a Anki.",3))
ins('2026-11-25',T('2026-11-25','gc','gc','16:00',Q+"T28 (B2) + T29 · Patología uterina (B1 y B2)","T28 B2: carcinoma invasor de cuello. T29 (11 preguntas, Top 02): B1 miomas; B2 pólipo endometrial e hiperplasia. T20 (4), T21 (4), T22 (4): directo a Anki.",3))
ins('2026-11-26',T('2026-11-26','gc','gc','16:00',Q+"T29 (B3) + T30 · Cáncer de ovario (B1 y B2)","T29 B3: carcinoma de endometrio. T30 (7 preguntas, Top 06): B1 clasificación y clínica; B2 diagnóstico, tratamiento y patología benigna. T24, T26, T27: directo a Anki.",3))
ins('2026-11-27',T('2026-11-27','gc','gc','16:00',Q+"T32 · Climaterio y menopausia + T31 · Patología mamaria (B1 y B2)","T32 (5 preguntas, Top 11): 1 bloque. T31 (22 preguntas, Top 01, el tema más importante): B1 trastornos benignos, inflamatorios, MFQ y tumores benignos; B2 cáncer de mama: epidemiología y factores de riesgo. T33 (0): saltar.",3))
ins('2026-11-28',T('2026-11-28','gc','gc','Tarde',Q+"T31 · Patología mamaria (B3 y B4)","B3: cribado y diagnóstico del cáncer de mama. B4: estadificación y tratamiento. Después, repaso y test POST.",2))
# Anki directo GC
d22=D['2026-11-22']['tasks']
for t in d22:
    if t['id'].endswith('-tarde'):
        t['tx']="Ginecología · Anki directo I (T9, T11, T20, T21, T22 y T3) con Claude"
        t['t']='gc'; t['opt']=0
        t['sub']="Temas medios (3-4 preguntas): Claude prepara los mazos y tú los importas (≈15 min). Si tu domingo viene cargado, pasa al colchón."
d29=D['2026-11-29']['tasks']
d29.insert(2,T('2026-11-29','gcanki','gc','Tarde',"Ginecología · Anki directo II (T6, T16, T25, T8, T27 y bajos) con Claude","Temas con pocas preguntas: Claude prepara los mazos y tú los importas (≈15 min).",None))
# CSS y etiquetas
s=s[:i]+json.dumps(W,ensure_ascii=False)+s[i+end:]
s=s.replace("--neu:#0b7f7a; --rep:#a86400; --libre:#6a7775;","--neu:#0b7f7a; --gc:#2f8f3a; --or:#b45309; --dg:#7c4a21; --rep:#a86400; --libre:#6a7775;")
s=s.replace("--neu:#5fd6cf; --rep:#f2b556; --libre:#a3b1ae;","--neu:#5fd6cf; --gc:#6fd884; --or:#f0a35c; --dg:#d4a373; --rep:#f2b556; --libre:#a3b1ae;")
s=s.replace(".task.neu{--c:var(--neu)}",".task.neu{--c:var(--neu)} .task.gc{--c:var(--gc)} .task.or{--c:var(--or)} .task.dg{--c:var(--dg)}")
s=s.replace("neu:'Neumología',rep:","neu:'Neumología',gc:'Ginecología',or:'Otorrino',dg:'Digestivo',rep:")
open('plan.html','w').write(s)
for k in sorted(D):
    if '2026-11-18'<=k<='2026-11-29': print(k,sum(t.get('bn',0) for t in D[k]['tasks']),' | '.join(t['t']+' '+t['time']+' '+t['tx'][:40] for t in D[k]['tasks']))
