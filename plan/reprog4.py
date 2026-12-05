import json
s=open('plan.html').read()
i=s.find('var WEEKS = ')+len('var WEEKS = ')
W,end=json.JSONDecoder().raw_decode(s[i:])
D={d['k']:d for w in W for d in w['days']}
def bl(n): return "%d bloque%s"%(n,"" if n==1 else "s")
def T(day,tid,t,time,tx,sub,bn=None,opt=0):
    x={"id":f"{day}-{tid}","t":t,"time":time,"tx":tx,"sub":sub,"opt":opt}
    if bn: x["bn"]=bn; x["bl"]=bl(bn)
    return x
def add(day,task):
    L=D[day]['tasks']
    idx=max([j for j,t in enumerate(L) if t['t']=='ank']+[-1])+1
    L.insert(idx,task)
EXP=" «Express» = bloque corto: solo lo preguntable (apartados con exclamación y Libro Gordo), sin tanta teoría."
PROV=" Reparto de bloques provisional: se afina al leer el tema."
# ---- GC
for k,d in D.items():
    d['tasks']=[t for t in d['tasks'] if not (t['t']=='gc' and (t['id'].endswith('-gc') or t['id'].endswith('-gcanki')))]
QG="Libro Gordo GC + Estudio GC: "
add('2026-11-18',T('2026-11-18','gc','gc','18:30',QG+"T10 · Estados hipertensivos del embarazo (Top 05)","Adelanto de Ginecología. 8 preguntas en 11 años. B1: preeclampsia. B2: eclampsia, HELLP y tratamiento. Usa lo que diga la clase de la mañana."+PROV,2))
add('2026-11-19',T('2026-11-19','gc','gc','16:00',QG+"T2 · Diagnóstico prenatal (Top 08) + T5 · Hemorragias 1.er trimestre (B1) + express T3 y T6","T2 (5): B1 ecografía y cribado estructural; B2 aneuploidías y pruebas invasivas. T5 (8, Top 04): B1 aborto e incompetencia cervical. Express: T3 CIR (3) y T6 hemorragias del 3.er trimestre (3). T1 y T4 (0): saltar."+EXP+PROV,4))
add('2026-11-20',T('2026-11-20','gc','gc','16:00',QG+"T5 (B2 y B3) + T12 · Parto pretérmino (B1) + express T8 y T9","T5: B2 gestación ectópica; B3 enfermedad trofoblástica. T12 (5, Top 09): B1 amenaza de parto pretérmino. Express: T8 patología médica en la gestación (2) y T9 diabetes gestacional (4). T7 (0): saltar."+EXP+PROV,4))
add('2026-11-21',T('2026-11-21','gc','gc','Tarde',QG+"T12 (B2) + T19 · Amenorreas (B1 y B2)","T12 B2: rotura prematura de membranas y corioamnionitis. T19 (10, Top 03): B1 amenorrea primaria; B2 amenorreas secundarias."+PROV,3))
add('2026-11-23',T('2026-11-23','gc','gc','18:30',QG+"T23 · Endometriosis (Top 10) + express T16 y T17","Tras tu Anki del lunes. T23 (5): 1 bloque. Express: T16 posparto y puerperio (3) y T17 fármacos y embarazo (1)."+EXP+PROV,2))
add('2026-11-24',T('2026-11-24','gc','gc','16:00',QG+"T19 (B3) + T28 · Cérvix (B1) + express T11, T13 y T14","T19 B3: diferenciación sexual. T28 (6, Top 07): B1 patología benigna y premalignos. Express: T11 mecanismos del parto (4), T13 postérmino (1) y T14 gestación gemelar (1)."+EXP+PROV,3))
add('2026-11-25',T('2026-11-25','gc','gc','16:00',QG+"T28 (B2) + T29 · Patología uterina (B1 y B2) + express T20 y T21","T28 B2: carcinoma invasor de cuello. T29 (11, Top 02): B1 miomas; B2 pólipo e hiperplasia. Express: T20 SOP (4) y T21 control de la fertilidad (4)."+EXP+PROV,4))
add('2026-11-26',T('2026-11-26','gc','gc','16:00',QG+"T29 (B3) + T30 · Cáncer de ovario (B1 y B2) + express T22, T24 y T25","T29 B3: carcinoma de endometrio. T30 (7, Top 06): B1 clasificación y clínica; B2 diagnóstico, tratamiento y benigna. Express: T22 esterilidad (4), T24 metrorragias (1) y T25 infecciones genitales (3)."+EXP+PROV,4))
add('2026-11-27',T('2026-11-27','gc','gc','16:00',QG+"T32 · Climaterio (Top 11) + T31 · Patología mamaria (B1 y B2) + express T26 y T27","T32 (5): 1 bloque. T31 (22, Top 01, el más importante): B1 benignos e inflamatorios; B2 cáncer de mama: epidemiología y factores. Express: T26 prolapso (1) y T27 vulvares y vaginales (2). T33 (0): saltar."+EXP+PROV,4))
add('2026-11-28',T('2026-11-28','gc','gc','Tarde',QG+"T31 · Patología mamaria (B3 y B4)","B3: cribado y diagnóstico del cáncer de mama. B4: estadificación y tratamiento. Después, repaso y test POST."+PROV,2))
# reordenar sábado 28: anki, gc, repaso, test
L=D['2026-11-28']['tasks']
g=[t for t in L if t['id'].endswith('-gc')][0]; L.remove(g)
j=[k for k,t in enumerate(L) if 'repaso' in t['tx']][0]; L.insert(j,g)
for t in D['2026-11-22']['tasks']:
    if t['id'].endswith('-tarde'):
        t['tx']="Ginecología · Anki directo (T1, T4, T7, T15, T18 y T33: 0 preguntas) con Claude"; t['sub']="Los temas sin preguntas en 11 años: Claude prepara un mazo corto y tú lo importas (≈10 min)."; t['t']='gc'; t['opt']=0
# ---- DG
for k,d in D.items():
    d['tasks']=[t for t in d['tasks'] if not (t['t']=='dg' and (t['id'].endswith('-dg') or t['id']=='2027-01-12-dg'))]
QD="Libro Gordo DG + Estudio DG: "
add('2026-12-10',T('2026-12-10','dg','dg','16:00',QD+"T15 · Vesícula (Top 07) + T16 · Vía biliar (Top 08) + express T1 y T2","T15 (9): B1 colelitiasis y colecistitis aguda; B2 otras colecistitis, complicaciones y pólipos. T16 (8): B1 coledocolitiasis; B2 colangitis y tumores de la vía biliar. Express: T1 anatomía y fisiología hepática (1) y T2 técnicas diagnósticas (3). T3 (0): saltar."+EXP+PROV,5))
add('2026-12-11',T('2026-12-11','dg','dg','16:00',QD+"T5 · Hepatitis viral crónica (Top 15) + 3 express","T5 (5): VHB, VHC y VHD. Express: T4, T6 y T7 (1 cada uno); T46 trasplante hepático (4) y T51 cirugía mínimamente invasiva (1); T9 MASLD (3) y T10 otras causas de cirrosis (2)."+EXP+PROV,4))
add('2026-12-12',T('2026-12-12','dg','dg','Tarde',QD+"T11 · Cirrosis y complicaciones (Top 06)","10 preguntas, 12 páginas. B1 cirrosis e hipertensión portal; B2 ascitis, PBE y síndrome hepatorrenal; B3 encefalopatía y otras complicaciones. T8 (0): saltar."+PROV,3))
add('2026-12-15',T('2026-12-15','dg','dg','16:00',QD+"T12 · Abscesos y tumores hepáticos (Top 10) + T14 · Hepatopatías metabólicas (Top 16) + express T13, T17 y T18","Con la transcripción de la clase del 14. T12 (7): B1 abscesos y tumores benignos; B2 tumores malignos. T14 (5): 1 bloque. Express: T13 fármacos e hígado (2), T17 anatomía gástrica (2) y T18 hemorragia digestiva (3)."+EXP+PROV,4))
add('2026-12-17',T('2026-12-17','dg','dg','16:00',QD+"T19 · Úlcera péptica (Top 12) + T28 · EII (B1 y B2)","T19 (6): 1 bloque. T28 (13, Top 04): B1 enfermedad de Crohn; B2 colitis ulcerosa. T20 y T21 (0): saltar."+PROV,3))
add('2026-12-18',T('2026-12-18','dg','dg','16:00',QD+"T28 (B3) + express T22 y T23 + express T24, T25 y T26","T28 B3: manifestaciones extraintestinales y tratamiento. Express: T22 gastritis crónica (2) y T23 gastroparesia (2); T24 tumores gástricos (4), T25 anatomía del intestino (3) y T26 malabsorción (3)."+EXP+PROV,3))
add('2026-12-19',T('2026-12-19','dg','dg','Tarde',QD+"T49 · Pared abdominal (Top 09) + T48 · Complicaciones de la cirugía (Top 11) + T52 · Cirugía plástica (B1 y B2)","T49 (8): B1 hernias e inguino-crural; B2 diástasis, hematoma y desmoide. T48 (7): 1 bloque. T52 (19, Top 02): B1 reconstructiva y expansión tisular; B2 reconstrucción mamaria y linfedema."+PROV,5))
add('2027-01-07',T('2027-01-07','dg','dg','16:00',QD+"T30 · Tumores de intestino delgado y grueso (Top 01) + express T27 y T29","T30 (22, el más importante de Digestivo): B1 pólipos; B2 cáncer colorrectal hereditario; B3 cáncer colorrectal; B4 estadificación, tratamiento e intestino delgado. Express: T27 diarrea (4) y T29 intestino irritable (2)."+EXP+PROV,5))
add('2027-01-08',T('2027-01-08','dg','dg','16:00',QD+"T34 · Tumores pancreáticos (Top 03) + T33 · Pancreatitis crónica (Top 17) + express T32 y T35","T34 (15): B1 adenocarcinoma y periampulares; B2 quísticos y endocrinos. T33 (5): 1 bloque. Express: T32 pancreatitis aguda (4) y T35 anatomía del esófago (1). T31 (0): saltar."+EXP+PROV,4))
add('2027-01-09',T('2027-01-09','dg','dg','Tarde',QD+"T36 · Esofagitis (Top 05) + express T37 y T38 + express T39, T40 y T41","T36 (12): B1 reflujo; B2 cáusticos y eosinofílica. Express: T37 disfagia y trastornos motores (4) y T38 cáncer de esófago (2); T39 otras enfermedades esofágicas (4), T40 abdomen agudo (1) y T41 apendicitis (3)."+EXP+PROV,4))
add('2027-01-11',T('2027-01-11','dg','dg','Tarde',QD+"T43 · Obstrucción intestinal (Top 13) + express T42, T44 y T45","T43 (6): B1 obstrucción de intestino delgado; B2 íleo y colon. Express: T42 diverticular (4), T44 vólvulos (3) y T45 vascular intestinal (4). T47 (0): saltar."+EXP+PROV,3))
add('2027-01-12',T('2027-01-12','dg','dg','16:00',QD+"T52 · Cirugía plástica (B3 y B4) + T50 · Patología anal y perianal (Top 14)","T52 B3 y B4: quemaduras. T50 (6): B1 hemorroides, fisura, absceso y fístula; B2 cáncer de ano, incontinencia y dolor anal."+PROV,4))
# domingos
for k in ('2026-12-20','2027-01-03'):
    for t in D[k]['tasks']:
        if t['id'].endswith('-tarde'): t['tx']='Ligero o libre'; t['sub']=''; t['t']='libre'; t['opt']=1
for t in D['2026-12-13']['tasks']:
    if t['id'].endswith('-tarde'):
        t['tx']="Digestivo · Anki directo (T3, T8, T20, T21, T31 y T47: 0 preguntas) con Claude"; t['sub']="Los temas sin preguntas en 11 años: Claude prepara un mazo corto y tú lo importas (≈10 min)."; t['t']='dg'; t['opt']=0
out=s[:i]+json.dumps(W,ensure_ascii=False)+s[i+end:]
out=out.replace("Estudio del 10 al 23 de dic y del 7 al 11 de ene, con repaso y test POST el 15.","Estudio del 10 al 19 de dic y del 7 al 12 de ene, con repaso y test POST el 15. Las vacaciones AMIR quedan libres.")
open('plan.html','w').write(out)
for pre in ('2026-11','2026-12','2027-01'):
  for k in sorted(D):
    if k.startswith(pre) and any(t['t'] in('gc','dg') and t.get('bn') for t in D[k]['tasks']):
        print(k,'GC' if any(t['t']=='gc' and t.get('bn') for t in D[k]['tasks']) else 'DG',sum(t.get('bn',0) for t in D[k]['tasks'] if t['t'] in('gc','dg')),'total',sum(t.get('bn',0) for t in D[k]['tasks']))
print('GC',sum(t.get('bn',0) for d in D.values() for t in d['tasks'] if t['t']=='gc'),'DG',sum(t.get('bn',0) for d in D.values() for t in d['tasks'] if t['t']=='dg'))
