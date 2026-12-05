import json
s=open('plan.html').read();i=s.find('var WEEKS = ')+12
W,e=json.JSONDecoder().raw_decode(s[i:])
D={d['k']:d for w in W for d in w['days']}
def bl(n): return "%d bloque%s"%(n,"" if n==1 else "s")
EXP=" «Express» = bloque corto: solo lo preguntable (apartados con exclamación y Libro Gordo), sin tanta teoría."
PROV=" Reparto de bloques provisional: se afina al leer el tema."
def rng(a,b,n):
    if a==1 and b==n: return ""
    if a==b: return f" (B{a})"
    if b==a+1: return f" (B{a} y B{b})"
    return f" (B{a} a B{b})"
# topic: (name, top, nq, [block descriptions])
GC={
'T31':('Patología mamaria',1,22,['benignos e inflamatorios','cáncer de mama: epidemiología y factores','cribado y diagnóstico','estadificación y tratamiento']),
'T29':('Patología uterina',2,11,['miomas','pólipo e hiperplasia','carcinoma de endometrio']),
'T19':('Amenorreas',3,10,['amenorrea primaria','amenorreas secundarias','diferenciación sexual']),
'T5':('Hemorragias del 1.er trimestre',4,8,['aborto e incompetencia cervical','gestación ectópica','enfermedad trofoblástica']),
'T10':('Estados hipertensivos del embarazo',5,8,['preeclampsia','eclampsia, HELLP y tratamiento']),
'T30':('Cáncer de ovario',6,7,['clasificación y clínica','diagnóstico, tratamiento y patología benigna']),
'T28':('Cérvix',7,6,['patología benigna y premalignos','carcinoma invasor de cuello']),
'T2':('Diagnóstico prenatal',8,5,['ecografía y cribado estructural','aneuploidías y pruebas invasivas']),
'T12':('Parto pretérmino',9,5,['amenaza de parto pretérmino','rotura prematura de membranas y corioamnionitis']),
'T23':('Endometriosis',10,5,['']),
'T32':('Climaterio',11,5,['']),
}
GX={'a':[('T20','SOP',4),('T21','control de la fertilidad',4)],
'b':[('T22','esterilidad',4),('T24','metrorragias',1),('T25','infecciones genitales',3)],
'c':[('T11','mecanismos del parto',4),('T13','postérmino',1),('T14','gestación gemelar',1)],
'd':[('T8','patología médica en la gestación',2),('T9','diabetes gestacional',4)],
'e':[('T3','CIR',3),('T6','hemorragias del 3.er trimestre',3)],
'f':[('T16','posparto y puerperio',3),('T17','fármacos y embarazo',1)],
'g':[('T26','prolapso',1),('T27','vulvares y vaginales',2)]}
DG={
'T30':('Tumores de intestino delgado y grueso',1,22,['pólipos','cáncer colorrectal hereditario','cáncer colorrectal','estadificación, tratamiento e intestino delgado']),
'T52':('Cirugía plástica',2,19,['cirugía reconstructiva y expansión tisular','reconstrucción mamaria y linfedema','quemaduras (parte 1)','quemaduras (parte 2)']),
'T34':('Tumores pancreáticos',3,15,['adenocarcinoma y periampulares','quísticos y endocrinos']),
'T28':('Enfermedad inflamatoria intestinal',4,13,['Crohn','colitis ulcerosa','manifestaciones extraintestinales y tratamiento']),
'T36':('Esofagitis',5,12,['reflujo','cáusticos y eosinofílica']),
'T11':('Cirrosis y complicaciones',6,10,['cirrosis e hipertensión portal','ascitis, PBE y síndrome hepatorrenal','encefalopatía y otras complicaciones']),
'T15':('Vesícula',7,9,['colelitiasis y colecistitis aguda','otras colecistitis, complicaciones y pólipos']),
'T16':('Vía biliar',8,8,['coledocolitiasis','colangitis y tumores de la vía biliar']),
'T49':('Pared abdominal',9,8,['hernias e inguino-crural','diástasis, hematoma y desmoide']),
'T12':('Abscesos y tumores hepáticos',10,7,['abscesos y tumores benignos','tumores malignos']),
'T48':('Complicaciones de la cirugía',11,7,['']),
'T19':('Úlcera péptica',12,6,['']),
'T43':('Obstrucción intestinal',13,6,['obstrucción de intestino delgado','íleo y colon']),
'T50':('Patología anal y perianal',14,6,['hemorroides, fisura, absceso y fístula','cáncer de ano, incontinencia y dolor anal']),
'T5':('Hepatitis viral crónica',15,5,['VHB, VHC y VHD']),
'T14':('Hepatopatías metabólicas',16,5,['']),
'T33':('Pancreatitis crónica',17,5,['']),
}
DX={'C':[('T46','trasplante hepático',4),('T51','cirugía mínimamente invasiva',1)],
'G':[('T24','tumores gástricos',4),('T25','anatomía del intestino',3),('T26','malabsorción',3)],
'H':[('T27','diarrea',4),('T29','intestino irritable',2)],
'I':[('T32','pancreatitis aguda',4),('T35','anatomía del esófago',1)],
'J':[('T37','disfagia y trastornos motores',4),('T38','cáncer de esófago',2)],
'K':[('T39','otras enfermedades esofágicas',4),('T40','abdomen agudo',1),('T41','apendicitis',3)],
'L':[('T42','diverticular',4),('T44','vólvulos',3),('T45','vascular intestinal',4)],
'A':[('T1','anatomía y fisiología hepática',1),('T2','técnicas diagnósticas',3)],
'B':[('T4','',1),('T6','',1),('T7','',1)],
'D':[('T9','MASLD',3),('T10','otras causas de cirrosis',2)],
'E':[('T13','fármacos e hígado',2),('T17','anatomía gástrica',2),('T18','hemorragia digestiva',3)],
'F':[('T22','gastritis crónica',2),('T23','gastroparesia',2)]}
def build(prefix,TOP,EXPD,days,extra):
    # days: list of (key, [segments]) ; segment = (code,[blocks]) or ('x',letter)
    for key,segs in days:
        tx=[];sub=[];n=0;ex=[];has_exp=False
        for sg in segs:
            if sg[0]=='x':
                grp=EXPD[sg[1]];n+=1;has_exp=True
                tx.append("express "+(", ".join(g[0] for g in grp[:-1])+" y "+grp[-1][0] if len(grp)>1 else grp[0][0]))
                ex.append("; ".join(f"{c} {d} ({q})" if d else f"{c} ({q})" for c,d,q in grp))
            else:
                c,bs=sg;nm,top,nq,desc=TOP[c];N=len(desc);n+=len(bs)
                tx.append(f"{c} · {nm} (Top {top:02d})"+rng(bs[0],bs[-1],N))
                if desc[0]=='': sub.append(f"{c} ({nq}): 1 bloque.")
                else: sub.append(f"{c} ({nq}): "+"; ".join(f"B{b} {desc[b-1]}" for b in bs)+".")
        t=[x for x in D[key]['tasks'] if x['id']==key+'-'+prefix][0]
        t['tx']=extra[0]+" + ".join(tx)
        t['sub']=(" ".join(sub)+(" Express: "+"; ".join(ex)+"." if ex else "")+(EXP if has_exp else "")+PROV).strip()
        t['bn']=n;t['bl']=bl(n)
        print(key,n,t['tx'][:110])
gcd=[('2026-11-18',[('T31',[1,2,3])]),
('2026-11-19',[('T31',[4]),('T29',[1,2,3])]),
('2026-11-20',[('T19',[1,2,3]),('T5',[1])]),
('2026-11-21',[('T5',[2,3]),('T10',[1])]),
('2026-11-23',[('T10',[2]),('T30',[1,2])]),
('2026-11-24',[('T28',[1,2]),('T2',[1])]),
('2026-11-25',[('T2',[2]),('T12',[1,2]),('T23',[1])]),
('2026-11-26',[('T32',[1]),('x','a'),('x','b')]),
('2026-11-27',[('x','c'),('x','d'),('x','e')]),
('2026-11-28',[('x','f'),('x','g')])]
build('gc',GC,GX,gcd,("Libro Gordo GC + Estudio GC: ",))
dgd=[('2026-12-10',[('T30',[1,2,3,4]),('T52',[1])]),
('2026-12-11',[('T52',[2,3,4]),('T34',[1,2])]),
('2026-12-12',[('T28',[1,2,3]),('T36',[1,2])]),
('2026-12-15',[('T11',[1,2,3]),('T15',[1,2])]),
('2026-12-16',[('T16',[1,2]),('T49',[1,2]),('T12',[1])]),
('2026-12-17',[('T12',[2]),('T48',[1]),('T19',[1]),('T43',[1,2])]),
('2026-12-18',[('T50',[1,2]),('T5',[1]),('T14',[1]),('T33',[1])]),
('2026-12-19',[('x','L'),('x','G'),('x','K'),('x','H'),('x','J')]),
('2027-01-07',[('x','E'),('x','D'),('x','C'),('x','I'),('x','A')]),
('2027-01-08',[('x','F'),('x','B')])]
# fix: express express text for T4,T6,T7 with no desc
build('dg',DG,DX,dgd,("Libro Gordo DG + Estudio DG: ",))
# notas especiales
def settxt(key,tid,**kw):
    t=[x for x in D[key]['tasks'] if x['id']==key+'-'+tid][0]
    for a,b in kw.items():
        if b is None: t.pop(a,None)
        else: t[a]=b
settxt('2026-11-18','gc',sub=[x for x in D['2026-11-18']['tasks'] if x['id']=='2026-11-18-gc'][0]['sub'].replace('Reparto','Tras la clase de la mañana; usa lo que diga. Reparto',1))
settxt('2026-11-23','gc',sub="Tras tu Anki del lunes. "+[x for x in D['2026-11-23']['tasks'] if x['id']=='2026-11-23-gc'][0]['sub'])
settxt('2026-12-15','dg',sub="Con la transcripción de la clase del 14. "+[x for x in D['2026-12-15']['tasks'] if x['id']=='2026-12-15-dg'][0]['sub'])
settxt('2026-12-16','amir',tx="Estudio DG: repaso rápido de T30, T52, T34 y T28",sub="Repaso corto de lo visto el 10, 11 y 12 de diciembre (los Top 01 a 04), con las preguntas del Libro Gordo.")
settxt('2026-12-16','dg',time="Tarde")
settxt('2027-01-09','dg',tx="Repaso DG con el Libro Gordo: Top 01 a 06",sub="T30, T52, T34, T28, T36 y T11. Solo repaso y preguntas; no hay temas nuevos.",bn=None,bl=None)
settxt('2027-01-11','dg',tx="Repaso DG con el Libro Gordo: Top 07 a 17 y los express",sub="T15, T16, T49, T12, T48, T19, T43, T50, T5, T14 y T33, más los express. Sin temas nuevos.",bn=None,bl=None)
settxt('2027-01-12','dg',sub="Repaso de lo que se sienta flojo (cirugía incluida) y colchón de lo que no se haya hecho.")
open('plan.html','w').write(s[:i]+json.dumps(W,ensure_ascii=False)+s[i+e:])
