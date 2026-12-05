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
Q="Libro Gordo DG + Estudio DG: "
PROV=" Reparto de bloques provisional: se afina al leer el tema."
# quitar tareas DG viejas (menos repaso hepatobiliar)
for k,d in D.items():
    d['tasks']=[t for t in d['tasks'] if not (t['t']=='dg' and t['id'].endswith('-amir') and k!='2026-12-16')]
def add(day,task):
    L=D[day]['tasks']
    idx=max([j for j,t in enumerate(L) if t['t']=='ank']+[-1])+1
    # tras SM si existe
    L.insert(idx,task)
add('2026-12-10',T('2026-12-10','dg','dg','16:00',Q+"T15 · Vesícula biliar (Top 07) + T16 · Vía biliar (B1)","T15 (9 preguntas): B1 colelitiasis y colecistitis aguda; B2 otras colecistitis, complicaciones y pólipos. T16 (8 preguntas, Top 08): B1 coledocolitiasis. T1, T2 (3) y T3: directo a Anki."+PROV,3))
add('2026-12-11',T('2026-12-11','dg','dg','16:00',Q+"T16 · Vía biliar (B2) + T5 · Hepatitis viral crónica (Top 15)","T16 B2: colangitis y tumores de la vía biliar. T5 (5 preguntas): VHB, VHC y VHD en 1 bloque. T4, T6, T7 (1 pregunta cada uno) y T46 (4): directo a Anki."+PROV,2))
add('2026-12-12',T('2026-12-12','dg','dg','Tarde',Q+"T11 · Cirrosis hepática y complicaciones (Top 06)","10 preguntas, 12 páginas. B1 cirrosis e hipertensión portal; B2 ascitis, PBE y síndrome hepatorrenal; B3 encefalopatía y otras complicaciones. T9 (3) y T10 (2): directo a Anki. T8 (0): saltar."+PROV,3))
add('2026-12-15',T('2026-12-15','dg','dg','16:00',Q+"T12 · Abscesos y tumores hepáticos (Top 10) + T14 · Hepatopatías metabólicas (Top 16)","Con la transcripción de la clase del 14. T12 (7): B1 abscesos y tumores benignos; B2 tumores malignos. T14 (5): 1 bloque (hemocromatosis, Wilson, alfa-1). T13 (2): directo a Anki."+PROV,3))
add('2026-12-17',T('2026-12-17','dg','dg','16:00',Q+"T19 · Úlcera péptica (Top 12) + T28 · EII (B1)","T19 (6): 1 bloque. T28 (13 preguntas, Top 04): B1 enfermedad de Crohn. T17 (2) y T18 (3): directo a Anki."+PROV,2))
add('2026-12-18',T('2026-12-18','dg','dg','16:00',Q+"T28 · Enfermedad inflamatoria intestinal (B2 y B3)","B2 colitis ulcerosa; B3 manifestaciones extraintestinales y tratamiento. T20 y T21 (0 preguntas): saltar."+PROV,2))
add('2026-12-19',T('2026-12-19','dg','dg','Tarde',Q+"T49 · Pared abdominal (Top 09) + T48 · Complicaciones de la cirugía (Top 11)","Adelanto de la semana del 11 de enero para no acumular. T49 (8): B1 hernias e inguino-crural; B2 diástasis, hematoma de rectos y desmoide. T48 (7): 1 bloque. T22 a T26 (hasta 4 preguntas): directo a Anki."+PROV,3))
add('2026-12-21',T('2026-12-21','dg','dg','Tarde',Q+"T52 · Cirugía plástica (B1 y B2)","T52 (19 preguntas, Top 02, el segundo tema más importante). B1 cirugía reconstructiva y expansión tisular; B2 reconstrucción mamaria y linfedema. Vacaciones AMIR: si no puedes, pasa a Recuperación."+PROV,2))
add('2026-12-22',T('2026-12-22','dg','dg','Tarde',Q+"T52 · Cirugía plástica (B3 y B4)","Quemaduras, en dos bloques (la parte más larga del tema)."+PROV,2))
add('2026-12-23',T('2026-12-23','dg','dg','Tarde',Q+"T50 · Patología anal y perianal (Top 14)","T50 (6): B1 hemorroides, fisura, absceso y fístula; B2 cáncer de ano, incontinencia y dolor anal."+PROV,2))
add('2027-01-07',T('2027-01-07','dg','dg','16:00',Q+"T30 · Tumores de intestino delgado y grueso (Top 01)","22 preguntas, el tema más importante de Digestivo. B1 pólipos colorrectales; B2 cáncer colorrectal hereditario; B3 cáncer colorrectal; B4 estadificación, tratamiento y tumores de intestino delgado. T27 (4) y T29 (2): directo a Anki."+PROV,4))
add('2027-01-08',T('2027-01-08','dg','dg','16:00',Q+"T34 · Tumores pancreáticos (Top 03) + T33 · Pancreatitis crónica (Top 17)","T34 (15): B1 adenocarcinoma y tumores periampulares; B2 tumores quísticos y endocrinos. T33 (5): 1 bloque. T31 (0) saltar; T32 (4): directo a Anki."+PROV,3))
add('2027-01-09',T('2027-01-09','dg','dg','Tarde',Q+"T36 · Enfermedades inflamatorias del esófago (Top 05)","12 preguntas. B1 reflujo gastroesofágico; B2 esofagitis por cáusticos y eosinofílica. T35 (1), T37 (4), T38 (2), T39 (4), T40 (1): directo a Anki."+PROV,2))
# semana 10
anki=lambda k:{"id":f"{k}-anki","t":"ank","time":"10:00","tx":"Anki · 400 repasos","sub":"Repasos acumulados; nuevas según lo que quede","opt":0}
def day(k,wd,d,tasks): return {"k":k,"wd":wd,"d":d,"m":"ene","badge":"","pausa":0,"tasks":tasks}
w10={"n":10,"rng":"11 ene – 17 ene","days":[
 day('2027-01-11','Lun',11,[T('2027-01-11','vts','rep','Según calendario',"VTS 07 + corrección de la SM 07","Según el calendario AMIR.",None),anki('2027-01-11'),T('2027-01-11','dg','dg','Tarde',Q+"T43 · Obstrucción intestinal (Top 13)","T43 (6): B1 obstrucción de intestino delgado; B2 íleo y obstrucción de colon. T41, T42, T44, T45 y T47 (hasta 4 preguntas): directo a Anki."+PROV,2)]),
 day('2027-01-12','Mar',12,[anki('2027-01-12'),T('2027-01-12','dg','dg','16:00',"Estudio DG: repaso de cirugía (T48 al T52)","Ya estudiados el 19 y del 21 al 23 de diciembre. Repaso con tus tarjetas y el Libro Gordo.",None)]),
 day('2027-01-13','Mié',13,[anki('2027-01-13'),T('2027-01-13','dg','dg','16:00',"Estudio DG: repaso (hígado y vías biliares)","Prioriza T11, T12, T15, T16 y T5.",None)]),
 day('2027-01-14','Jue',14,[anki('2027-01-14'),T('2027-01-14','dg','dg','16:00',"Estudio DG: repaso (tumores y EII)","Prioriza T30, T34, T28 y T36.",None)]),
 day('2027-01-15','Vie',15,[anki('2027-01-15'),T('2027-01-15','dg','dg','16:00',"Estudio DG: repaso",  "Repaso final de Digestivo.",None),T('2027-01-15','test','rep','Tarde',"Test DG: POST Estudio","Según el calendario AMIR.",None),T('2027-01-15','control','rep','Tarde',"Control semanal de Anki con Claude","Vencidas, tiempo de sesión.",None)]),
 day('2027-01-16','Sáb',16,[T('2027-01-16','sm','rep','08:00',"SM 08 (online)","De 14:00 a 18:30 en España, de 8:00 a 12:30 en Lima. Empieza HM: el estudio se organiza cuando pases su guía.",None),anki('2027-01-16')]),
 day('2027-01-17','Dom',17,[anki('2027-01-17'),T('2027-01-17','tarde','libre','Tarde',"Ligero o libre","",None,1),T('2027-01-17','analisis','rep','Tarde',"Análisis semanal de Anki con Claude","Vencidas, retención real, tarjetas más falladas.",None)]),
]}
W.append(w10)
for d in w10['days']: D[d['k']]=d
# Anki directo DG en domingos
for k,tx,sub in [('2026-12-13',"Digestivo · Anki directo I (hígado y vías biliares bajos: T1 a T4, T6 a T10, T13, T46)","Temas con pocas preguntas: Claude prepara los mazos y tú los importas (≈15 min)."),
                 ('2026-12-20',"Digestivo · Anki directo II (estómago e intestino bajos: T17, T18, T20 a T27, T29)","Temas con pocas preguntas: Claude prepara los mazos y tú los importas (≈15 min)."),
                 ('2027-01-03',"Digestivo · Anki directo III (páncreas, esófago y cirugía bajos: T31, T32, T35, T37 a T42, T44, T45, T47, T51)","Temas con pocas preguntas: Claude prepara los mazos y tú los importas (≈15 min).")]:
    for t in D[k]['tasks']:
        if t['id'].endswith('-tarde'): t['tx']=tx; t['sub']=sub; t['t']='dg'; t['opt']=0
out=s[:i]+json.dumps(W,ensure_ascii=False)+s[i+end:]
out=out.replace("<small>9 – 19 dic</small><b>Digestivo (DG)</b><p>Clases el miércoles 9 y el lunes 14, de 10:00 a 15:30 en Lima. Estudio del 10 al 19. El 7 y el 8 son festivo.</p>","<small>9 dic – 15 ene</small><b>Digestivo (DG)</b><p>Clases el miércoles 9 y el lunes 14, de 10:00 a 15:30 en Lima. Estudio del 10 al 23 de dic y del 7 al 11 de ene, con repaso y test POST el 15. El 7 y el 8 de dic son festivo.</p>")
out=out.replace("<small>desde el 7 ene</small><b>Digestivo, parte 2</b><p>T27 a T40 hasta el sábado 9, con la SM 07 online.</p>","<small>7 – 15 ene</small><b>Digestivo, parte 2</b><p>Tumores de intestino, páncreas y esófago hasta el sábado 9 (SM 07 online), obstrucción intestinal el 11 y repaso hasta el test POST del 15.</p>")
open('plan.html','w').write(out)
tot=0
for k in sorted(D):
    if k>='2026-12-09':
        n=sum(t.get('bn',0) for t in D[k]['tasks'])
        if n: print(k,n)
        tot+=sum(t.get('bn',0) for t in D[k]['tasks'] if t['t']=='dg')
print('DG bloques',tot)
