# -*- coding: utf-8 -*-
# GC T26+T27 express (corregido 13 dic): 7/13; fallos 7 (B) y 11 (D); dudosa 12 (C, acertada); incompletas 1, 2, 5, 6.
import sys,glob; sys.path.insert(0,glob.glob('/root/.claude/skills/synced/*/bloque-mir/scripts')[0])
from lib2 import *
import lib2
lib2.AUTO.update({"POP-Q":"Pelvic Organ Prolapse Quantification (cuantificación del prolapso)","IUE":"incontinencia urinaria de esfuerzo","TVT":"cinta suburetral retropúbica","TOT":"cinta suburetral transobturadora",
 "EPOC":"enfermedad pulmonar obstructiva crónica","VPH":"virus del papiloma humano","ETS":"enfermedades de transmisión sexual","CIN":"neoplasia intraepitelial cervical","VIN":"neoplasia intraepitelial vulvar",
 "VaIN":"neoplasia intraepitelial vaginal","FIGO":"Federación Internacional de Ginecología y Obstetricia","DES":"dietilestilbestrol","TC":"tomografía computarizada","RM":"resonancia magnética"})
D6="MIR::Ginecologia::(Top 27) T26 Prolapso genital::Express"; T6="GC_T26 express"
D7="MIR::Ginecologia::(Top 22) T27 Enfermedades vulvares y vaginales::Express"; T7="GC_T27 express"
c2(D6,T6,"Prolapso genital: clasificación de Baden-Walker (4 grados) y cuál marca el MIR.",
 "Por dónde llega el CUELLO uterino · 1.er grado: NO llega a la vulva · 2.º: LLEGA AL INTROITO (MIR) · 3.er: SOBREPASA el introito · 4.º: PROCIDENCIA (sale entero).",
 ["Grado 0 = sin prolapso","Es la clasificación clínica clásica; hoy la de referencia es la POP-Q",
  "El 13 dic no dijiste cuál marca el MIR: el GRADO 2"], img=["GC_T26_fig1_BadenWalker_POPQ.png"])
c2(D6,T6,"Prolapso: clasificación POP-Q. ¿Cuál es el punto 0 y dónde queda el punto más distal en cada estadio (0-IV)?",
 "Punto 0 = el HIMEN · 0: sin prolapso · I: > 1 cm POR ENCIMA del himen · II: ± 1 cm del himen · III: > 1 cm POR DEBAJO del himen, sin eversión completa · IV: EVERSIÓN completa.",
 ["Mide en cm cada punto vaginal respecto al himen (negativo por encima, positivo por debajo)",
  "⚠ La figura del manual pone «< 1 cm bajo el himen» en el III: el texto dice lo correcto (> 1 cm)",
  "El 13 dic pusiste «0 = sin prolapso»: el 0 es el HIMEN (punto de referencia)"], img=["GC_T26_fig1_BadenWalker_POPQ.png"])
c2(D6,T6,"Prolapso genital: factores de riesgo, el principal MODIFICABLE y los 4 tipos con su causa más frecuente.",
 "Multiparidad (> 2 partos vaginales), macrosomía, trauma obstétrico, edad/menopausia, histerectomía, presión abdominal crónica (obesidad, estreñimiento, EPOC), tabaco, colagenopatías · Principal modificable: DESGARROS PERINEALES de 3.er-4.º grado · CISTOCELE (pared anterior) · RECTOCELE (posterior) · ENTEROCELE (Douglas; causa: HISTERECTOMÍA) · UTERINO (causa: PARTO vaginal).",
 ["Los desgarros de 3.er-4.º grado afectan al esfínter anal externo y/o la mucosa rectal; también son el principal factor modificable de IUE e incontinencia anal"],
 img=["GC_T26_recuerda_desgarros.png"])
c2(D6,T6,"Prolapso genital: síntoma típico y clínica del cistocele y del rectocele.",
 "SENSACIÓN DE BULTO («algo que cae») que EMPEORA a lo largo del día y con esfuerzos y MEJORA tumbada · CISTOCELE: chorro débil, vaciado incompleto, urgencia, infecciones urinarias, REDUCIR el bulto con la mano para orinar · RECTOCELE: estreñimiento, PRESIONAR la pared posterior o el periné para defecar.",
 ["Otros: dolor lumbar bajo, dispareunia, úlceras de la mucosa expuesta","Diagnóstico: anamnesis y exploración"])
c2(D6,T6,"Tratamiento del prolapso: 3 escalones, 4 indicaciones del pesario y técnica quirúrgica según la paciente.",
 "Solo si hay SÍNTOMAS · 1) CONSERVADOR (I-II): quitar factores de riesgo, KEGEL, estrógenos vaginales · 2) PESARIO: alto riesgo quirúrgico, rechazo de cirugía, EMBARAZO, prueba antes de operar · 3) CIRUGÍA (III-IV o fracaso).",
 ["Conservar útero: MANCHESTER (si elongación cervical), histeropexia sacroespinosa, sacrohisteropexia laparoscópica",
  "Sin conservar útero: HISTERECTOMÍA VAGINAL + COLPORRAFIAS (anterior/posterior)",
  "Prolapso de CÚPULA (histerectomizada): SACROCOLPOPEXIA LAPAROSCÓPICA (MIR 2021 #158)",
  "Anciana frágil sin vida sexual coital: COLPOCLEISIS (Le Fort)",
  "Con IUE: añadir cinta suburetral (TVT/TOT)"])
case(D6,T6+" caso","Caso (MIR 2021 #158, reescrita) · Mujer de 54 años, histerectomizada hace 8 años, con estreñimiento y un bulto en la pared vaginal posterior; para defecar introduce un dedo en la vagina. Rectocele de grado III y, en la RM, descenso de la cúpula vaginal. ¿Tratamiento quirúrgico más adecuado? (Fallaste el 13 dic)",
 ["A) Sacrocolpopexia (colporrectosacropexia) laparoscópica con malla","B) Refuerzo del tabique rectovaginal por vía transanal (Khubchandani)","C) Malla en el tabique rectovaginal por vía transperineal","D) Esfinteroplastia anal anterior"],
 "A) SACROCOLPOPEXIA laparoscópica con malla.",
 ["Paso a paso: 1) histerectomizada + 2) descenso de CÚPULA = prolapso de cúpula → su técnica de elección es la sacrocolpopexia; 3) la malla se extiende por el tabique rectovaginal → arregla también el RECTOCELE.",
  "❌ B (la que marcaste): la vía transanal solo refuerza el rectocele; deja la cúpula caída → «además descenso de la cúpula» la descarta.",
  "❌ C: la malla transperineal también trata solo el rectocele.",
  "❌ D: la esfinteroplastia es para la INCONTINENCIA anal por lesión del esfínter, no para un prolapso."],
 pista="Histerectomizada + cúpula caída = sacrocolpopexia.")
case(D6,T6+" caso","Caso (propia) · Mujer de 86 años, sin relaciones sexuales, con insuficiencia cardiaca y EPOC grave (riesgo anestésico alto), prolapso uterino completo (POP-Q IV) con úlceras; dos pesarios se expulsan. ¿Opción más adecuada?",
 ["A) Histerectomía vaginal con colporrafia anterior y posterior","B) Sacrohisteropexia laparoscópica con malla","C) Colpocleisis (Le Fort)","D) Técnica de Manchester"],
 "C) COLPOCLEISIS: cierra la vagina; cirugía corta y de bajo riesgo para la anciana frágil SIN vida sexual coital.",
 ["❌ A y B: cirugías más largas y agresivas para una paciente de alto riesgo.","❌ D: Manchester es para conservar el útero en mujeres más jóvenes con elongación cervical.",
  "El pesario sería la 1.ª opción en alto riesgo, pero aquí ha fracasado."])
c2(D7,T7,"Picor vulvar en la posmenopausia: liquen escleroatrófico frente a hiperplasia de células escamosas (aspecto y tratamiento).",
 "LIQUEN ESCLEROATRÓFICO (el más frecuente): placas BLANCAS que confluyen sobre piel ATRÓFICA, prurito intenso, RETRACCIÓN del introito → CORTICOIDES tópicos de forma CRÓNICA · HIPERPLASIA ESCAMOSA (liquen simple crónico): lesiones blancas RUGOSAS (hiperqueratosis) → HIDROCORTISONA tópica 3-6 semanas.",
 ["Liquen: diagnóstico clínico, biopsia si hay duda; puede ser la base de un cáncer de vulva",
  "En la imagen: vulva pálida, brillante y fina, con los labios menores «borrados»",
  "Hiperplasia: biopsia si hay zonas sospechosas"],
 img=["GC_T27_fig1_liquen_escleroatrofico.png","GC_T27_cuadro_picor_vulvar.png"],
 pista="Detección rápida: posmenopáusica + placas blancas atróficas + introito retraído = liquen escleroatrófico.")
c2(D7,T7,"VIN común frente a VIN diferenciado: edad, VPH, lesiones, riesgo y a qué tipo de cáncer de vulva da cada uno.",
 "VIN COMÚN: JOVEN, VPH 16/18, MULTIFOCAL, sobreelevada o pigmentada, zona SIN vello, asociada a CIN → cáncer TIPO I · VIN DIFERENCIADO: 60-70 años, SIN VPH, lesión ÚNICA blanca o roja, zona CON vello, sobre distrofias, MÁS riesgo → cáncer TIPO II.",
 ["Diagnóstico: biopsia · Tratamiento de ambos: exéresis local amplia o láser","El 50 % pica",
  "Cáncer tipo II = el MÁS FRECUENTE (anciana, peor pronóstico); tipo I = joven, mejor pronóstico, en aumento",
  "El 13 dic no relacionaste cada VIN con su tipo de cáncer"], img=["GC_T27_cuadro_picor_vulvar.png"])
c2(D7,T7,"Condilomas acuminados: VPH, clínica, diagnóstico y tratamiento (incluido el embarazo).",
 "VPH 6 y 11 · verrugas carnosas rosadas o blancas en zonas de roce (horquilla, labios, PERIANAL) · diagnóstico CLÍNICO + descartar otras ETS y estudiar el cérvix · 1.ª línea: INMUNOMODULADORES tópicos (SINECATEQUINAS 1.ª, IMIQUIMOD 2.ª) · EMBARAZO: solo ÁCIDO TRICLOROACÉTICO.",
 ["Contagio 50-70 % en un coito; incubación 3 semanas-8 meses",
  "Inmunomoduladores: menos recidivas, para lesiones activas · Citotóxicos (podofilina, tricloroacético) y ablativos (crioterapia, láser, cirugía): lesiones estables o resistentes",
  "Profesora: «verrugas que parece que de una salen varias»"], img=["GC_T27_tabla1_condilomas.png"])
case(D7,T7+" caso","Caso (MIR 2024 #4, reescrita) · Hombre de 25 años con pápulas perianales de aspecto aterciopelado, asintomáticas, que van aumentando en número desde hace 4 semanas (ver imagen). ¿Diagnóstico más probable?",
 ["A) Condiloma plano (lata)","B) Molusco contagioso","C) Condiloma acuminado","D) Liquen plano"],
 "C) CONDILOMA ACUMINADO (VPH 6 y 11).",
 ["Cómo leer la imagen: alrededor del ano, pápulas rosadas en racimo, de superficie irregular (en coliflor), que parecen salir unas de otras → condiloma acuminado.",
  "❌ A: el condiloma plano (sífilis secundaria) son placas PLANAS y húmedas, no verrugas en racimo.",
  "❌ B: el molusco es una pápula lisa con UMBILICACIÓN central.",
  "❌ D: el liquen plano da pápulas poligonales violáceas con estrías de Wickham."],
 fimg=["GC_T27_MIR2024_img4.png"])
case(D7,T7+" caso","Caso (propia, basada en MIR 2012 #152) · Mujer de 77 años con prurito vulvar de más de un año que no mejora con corticoides ni antifúngicos. Vulva pálida y atrófica y, en el labio mayor derecho, una lesión ULCERADA de 1,5 cm de bordes indurados. ¿Paso siguiente? (Fallaste el 13 dic)",
 ["A) Corticoide tópico de alta potencia 3 meses y revisar","B) Biopsias de la lesión","C) Cultivo vaginal y antifúngico oral","D) Vulvectomía radical con linfadenectomía inguinal bilateral sin más estudios"],
 "B) BIOPSIAS: todo prurito crónico en una anciana obliga a descartar un CÁNCER de vulva.",
 ["Paso a paso: 1) anciana + 2) prurito crónico que no responde + 3) lesión ulcerada e indurada sobre un probable liquen → sospecha de cáncer de vulva → el diagnóstico es SIEMPRE histológico (biopsias múltiples).",
  "❌ D (la que marcaste): no se opera sin diagnóstico; además, sin biopsia no conoces la invasión (si fuera IA bastaría una exéresis local) y sin estudio no sabes el estadio.",
  "❌ A: más corticoide retrasa el diagnóstico de un posible cáncer.",
  "❌ C: ya fracasaron los antifúngicos; una úlcera indurada no es una candidiasis."],
 pista="Anciana + prurito vulvar crónico + lesión que no cura = BIOPSIA.")
c2(D7,T7,"Cáncer de vulva: tipos, clínica, diagnóstico, diseminación y factor pronóstico principal.",
 "ESCAMOSO · Tipo I (joven, VIN común, VPH) / Tipo II (el MÁS FRECUENTE: anciana, VIN diferenciado, peor pronóstico) · Clínica: PRURITO (50 %), labios mayores · Diagnóstico: BIOPSIAS múltiples · Diseminación: CONTIGÜIDAD (la más frecuente) y LINFÁTICA (la más importante) · Pronóstico: AFECTACIÓN GANGLIONAR.",
 ["5.º cáncer ginecológico (mama, endometrio, ovario, cérvix, vulva)","Supervivencia global a 5 años: 50 %",
  "Profesora: «lesión pruriginosa que no termina de curar, se ulcera, a veces sobre un liquen»"],
 img=["GC_T27_fig2_cancer_vulva.png"])
c2(D7,T7,"Cáncer de vulva: estadios FIGO y tratamiento ganglionar (cuándo sin ganglios, cuándo bilateral, cuándo centinela).",
 "IA (≤ 2 cm y invasión ≤ 1 mm) → EXÉRESIS local amplia SIN estudio ganglionar · IB → exéresis + estudio ganglionar: BILATERAL si la lesión está a < 2 cm de la LÍNEA MEDIA, unilateral si más lejos · < 4 cm → GANGLIO CENTINELA (si mayor, linfadenectomía) · II-III → vulvectomía radical + linfadenectomía bilateral · Radioterapia adyuvante si > 1 ganglio +.",
 ["Estadios: I vulva · II tercio inferior de uretra/vagina/ano con ganglios − · III tercio medio-superior o ganglios inguinofemorales + · IV hueso, ganglios fijos/ulcerados o metástasis",
  "Línea media = clítoris, uretra, introito, periné y ano; ahí la linfa drena a las dos ingles",
  "El 13 dic dijiste «bilateral en estadios 2 y 3»: el criterio es la DISTANCIA a la línea media (< 2 cm)"],
 img=["GC_T27_tabla2_estadios_vulva.png","GC_T27_esquema_linea_media.png"])
case(D7,T7+" caso","Caso (propia) · Mujer de 70 años con carcinoma escamoso de vulva: lesión de 3 cm en el labio menor izquierdo, a 1 cm del clítoris, invasión del estroma de 4 mm, sin extensión a uretra, vagina ni ano; ganglios no palpables y TC sin adenopatías. ¿Tratamiento? (Acertaste dudando el 13 dic)",
 ["A) Exéresis local amplia sin estudio ganglionar","B) Exéresis local amplia y ganglio centinela inguinal solo izquierdo","C) Exéresis local amplia y ganglio centinela inguinal bilateral","D) Radioquimioterapia exclusiva"],
 "C) Exéresis + GANGLIO CENTINELA BILATERAL.",
 ["Paso a paso: 1) estadio: limitada a la vulva, 3 cm e invasión 4 mm → IB (no IA). 2) IB → necesita estudio ganglionar. 3) ¿Uni o bilateral? El CLÍTORIS está EN la línea media → lesión a 1 cm = < 2 cm → BILATERAL. 4) ¿Centinela o linfadenectomía? Mide < 4 cm → centinela.",
  "❌ A: sin estudio ganglionar solo el IA (≤ 2 cm y ≤ 1 mm).",
  "❌ B: unilateral solo si la lesión está a > 2 cm de la línea media.",
  "❌ D: la radioquimioterapia exclusiva es para estadios IV o pacientes no operables."],
 fimg=["GC_T27_esquema_linea_media.png"], pista="Cerca del clítoris o del periné (< 2 cm) = ganglios de las DOS ingles.")
c2(D7,T7,"Vulvodinia: definición, edad, clínica, diagnóstico y tratamiento.",
 "Dolor vulvar ≥ 3 MESES SIN causa identificable · 20-40 años (8-15 %), la más frecuente la VESTIBULODINIA · ardor, DISPAREUNIA, vulva NORMAL · diagnóstico de EXCLUSIÓN con el TEST DEL HISOPO (Q-tip) · higiene → LIDOCAÍNA tópica, AMITRIPTILINA, GABAPENTINA/PREGABALINA → suelo pélvico, toxina botulínica, terapia psicosexual.",
 ["La vulva normal a la vista la diferencia de distrofias e infecciones"])
c2(D7,T7,"Vagina: cáncer escamoso y su precursor, adenocarcinoma por DES y su precursor, y fístulas urogenitales (causa más frecuente en nuestro medio).",
 "Cáncer escamoso de vagina: raro, > 60 años, precursor VaIN (como el CIN), por VPH; citología → vaginoscopia y biopsia · DES → adenocarcinoma de CÉLULAS CLARAS; precursor: ADENOSIS (nada que ver con la VaIN) · FÍSTULAS: las más frecuentes son las VESICOVAGINALES tras CIRUGÍA GINECOLÓGICA (MIR 2017 #165) → orina por la vagina → reparación quirúrgica.",
 ["En países pobres la causa de las fístulas es el PARTO prolongado; el MIR pregunta por «nuestro medio» → cirugía",
  "DES: además malformaciones müllerianas (útero septo, hipoplásico), abortos tardíos, ectópicos"],
 img=["GC_T27_recuerda_DES.png"])
save('cards_GC_T26T27.json'); print(len(cards))
