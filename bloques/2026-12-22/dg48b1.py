# -*- coding: utf-8 -*-
# DG T48 B1 (corregido 23 dic 02:20): casos 5/8 (fallos 7, 11, 14), teóricas 6/6. 7 activas + 6 reserva.
import sys; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC":"tomografía computarizada","TEP":"tromboembolismo pulmonar","ITU":"infección del tracto urinario","lpm":"latidos por minuto","OMS":"Organización Mundial de la Salud"})
D="MIR::Digestivo::(Top 11) T48 Complicaciones de la cirugia";T="DG_T48 B1";RS=" reserva suspender_claude"
case(D,T+" caso fallo repe","Pregunta (MIR 2025 #129, reescrita) · ¿Qué medida para prevenir la infección de la herida quirúrgica es INCORRECTA?",
 ["A) Mantener la temperatura por encima de 35,5 °C","B) Mantener la glucemia por debajo de 180 mg/dl","C) Rasurar el vello con cuchilla justo antes de entrar en quirófano","D) Terminar el antibiótico en la hora previa a la incisión"],"C) RASURAR CON CUCHILLA: hace microheridas por donde entran las bacterias.",
 ["Lo mejor es NO quitar el vello. Si hace falta: cortadora eléctrica","D) fue tu respuesta; se descarta: «terminarlo en la hora previa» es CORRECTO. El antibiótico va 30-60 min ANTES, para que ya esté en la piel al cortar","A) y B) se descartan: son 2 de los 6 bundles"],
 img=["DG_T48_bundles.png"],pista="Lees «cuchilla» → ahí está la falsa.")
case(D,T+" caso fallo","Caso (propia) · Hombre de 58 años, fumador, operado AYER de una colecistectomía abierta. 37,9 °C, dolor al respirar hondo y menos ruidos en la base derecha. Satura 94 % (normal ≥ 95) y está tranquilo. Herida limpia. ¿Qué haces?",
 ["A) Antibiótico de amplio espectro por neumonía nosocomial","B) TC abdominal urgente","C) Abrir la herida","D) Mejorar la analgesia y fisioterapia respiratoria"],"D) ANALGESIA + FISIOTERAPIA RESPIRATORIA: es una ATELECTASIA.",
 ["Paso a paso: ¿qué DÍA es? El 1.º → atelectasia. Le duele → no respira hondo → la base se queda sin aire","A) fue tu respuesta; se descarta: la neumonía nosocomial aparece a los 2-3 días, con esputo purulento y peor estado","B) se descarta: la fuga es desde el día 4-5","C) se descarta: la herida está limpia, y se infecta desde el día 3-4","Si la atelectasia se infecta, pasa a llamarse neumonía"],
 pista="Fiebre posoperatoria: antes de nada, mira el DÍA.")
case(D,T+" caso fallo","Caso (propia) · Hombre de 78 años, DESNUTRIDO, con PREDNISONA. Cirugía urgente por cáncer de SIGMA perforado con PERITONITIS fecal. En quirófano necesita NORADRENALINA. Tras quitar el sigma, ¿qué es lo más prudente?",
 ["A) Anastomosis inmediata, para no dejarle una bolsa","B) Anastomosis y antibiótico oral","C) Anastomosis protegida con un drenaje y nutrición parenteral","D) Cerrar el recto y hacer un estoma terminal (colostomía)"],"D) ESTOMA TERMINAL (operación de Hartmann).",
 ["Paso a paso: cuenta los factores de fuga → colon IZQUIERDO + desnutrido + corticoides + peritonitis + aminas = 5 → si coses, se abre","C) fue tu respuesta; se descarta: un drenaje saca el líquido, pero NO evita que la costura se abra. La nutrición tarda días en ayudar","A) y B) se descartan: misma costura, mismo riesgo","Con pocos factores, lo primero SIEMPRE es la anastomosis"],
 img=["DG_T48_recuerda_estoma.png","DG_T48_tabla3_dehiscencia.png"],pista="Colon izquierdo + peritonitis + aminas → ESTOMA. No cosas.")
c2(D,T+" repe","Herida quirúrgica: ¿qué 3 preguntas te haces para clasificarla (I a IV) y en cuáles das antibiótico profiláctico?",
 "1) ¿PUS o HECES? → SUCIA (IV). 2) ¿Víscera INFLAMADA o abierta SIN control? → CONTAMINADA (III). 3) ¿Abierta CON control? → LIMPIA-CONTAMINADA (II). Todo no → LIMPIA (I).",
 ["Antibiótico: II, III y IV. En la I, solo si pones una PRÓTESIS (malla, mama)","MIR 2024 #134: diverticulitis sin pus → III","MIR 2022 #140: enterotomía en una OBSTRUCCIÓN → III, aunque se abra con cuidado (el intestino dilatado está inflamado)"],
 img=["DG_T48_clasifica_herida.png","DG_T48_tabla2_profilaxis.png"],pista="Víscera inflamada sin pus = CONTAMINADA.")
c2(D,T+" repe","Los 6 «bundles» de la OMS para prevenir la infección de la herida quirúrgica: ¿cuáles son, con sus cifras?",
 "NORMOTERMIA (> 35,5 °C) · NORMOGLUCEMIA (< 180) · ANTIBIÓTICO 30-60 min antes · CLORHEXIDINA ALCOHÓLICA 2 % · NO RASURAR · HIGIENE.",
 ["MIR 2024 #140: el mejor antiséptico es la clorhexidina ALCOHÓLICA, mejor que la povidona y que la acuosa","MIR 2020 #130: el antibiótico, en los 30 minutos PREVIOS","MIR 2025 #129: la cuchilla es la falsa"],img=["DG_T48_bundles.png"])
c2(D,T+" detecc","⚡ Detección rápida · Fiebre después de operar: ¿causa típica del día 1, días 2-3, desde el día 3-4 y desde el día 4-5?",
 "Día 1: ATELECTASIA · 2-3: ITU, NEUMONÍA, FLEBITIS, TEP · 3-4: HERIDA · 4-5: FUGA de la anastomosis.",
 ["El TEP es el gran simulador: fiebre o disnea sin otra causa"],mnemo="«Aire, Agua, Herida, Hueco».",img=["DG_T48_tabla1_fiebre_postoperatoria.png"])
case(D,T+" caso duda","Caso (propia) · Hombre de 72 años, 6.º día tras una sigmoidectomía con anastomosis. 38,7 °C, 118 lpm (normal 60-100), 92/58 mmHg, dolor difuso y defensa. TC: líquido y gas junto a la anastomosis. ¿Tratamiento?",
 ["A) Antibiótico intravenoso y dieta absoluta, sin cirugía","B) Colonoscopia para colocar un stent","C) Cirugía urgente para controlar el foco","D) Nutrición parenteral y nueva TC en 72 horas"],"C) CIRUGÍA URGENTE: es una FUGA con sepsis.",
 ["Solo antibiótico si se cumplen las 2: fuga PEQUEÑA y SIN taquicardia ni hipotensión. Aquí fallan","B) se descarta: no controla el foco","D) se descarta: retrasa lo urgente"],pista="Fuga + 118 lpm + tensión baja → quirófano.")
c2(D,T+RS,"Antibiótico en cirugía CARDIACA y en el recambio de una PRÓTESIS articular: ¿qué tienen de especial? (MIR 2025 #171)",
 "CARDIACA: se mantiene 24 h, MÁXIMO 48. PRÓTESIS: se añaden antibióticos LOCALES.",["Trampa: «al menos 48 h» o «72 h» es FALSO","En la cardiaca, glucemia más estricta: < 140 mg/dl (en las demás, < 180)"])
c2(D,T+RS,"Infección de la herida quirúrgica: tratamiento según llegue a la GRASA, al MÚSCULO o al ÓRGANO",
 "Superficial: ABRIR y drenar. Profunda: drenar + ANTIBIÓTICO intravenoso. Órgano: CIRUGÍA.",["Superficial: antibiótico solo si alcanza la grasa. Es la más frecuente","Órgano o espacio: la más grave; causa n.º 1, la FUGA","Excepción: fuga pequeña y paciente estable"],img=["DG_T48_fig1_infeccion_herida.png"],pista="Herida que fluctúa el día 5 → lo que cura es ABRIRLA.")
c2(D,T+RS,"Fuga de la anastomosis: ¿dónde es más frecuente, por qué y cuáles son los factores de riesgo?",
 "COLON IZQUIERDO, SIGMA y RECTO (hasta 12 %): dependen de la MESENTÉRICA INFERIOR, con poca sangre.",["Intestino delgado: 2 %","Paciente: malnutrición, tabaco, alcohol, diabetes, corticoides, radioterapia y quimioterapia","Cirugía: peritonitis, aminas, experiencia del cirujano"],img=["DG_T48_tabla3_dehiscencia.png"])
c2(D,T+RS,"QUELOIDE y cicatriz HIPERTRÓFICA: diferencia y tratamiento",
 "QUELOIDE: REBASA la herida y RECIDIVA si se opera → corticoide local. HIPERTRÓFICA: no la rebasa → se puede EXTIRPAR.",["Queloide: exceso de colágeno","Hipertrófica: heridas sometidas a tracción"],mnemo="El queloide es la HIDRA de Hércules: le cortas la cabeza y vuelve a crecer.")
c2(D,T+RS,"Preparación del colon con laxantes: ¿qué pasa si se hace SOLA y qué hay que añadir?",
 "SOLA aumenta la FUGA. Si se hace, siempre con ANTIBIÓTICO ORAL.",["El antibiótico oral es ADEMÁS del intravenoso de antes de cortar"])
c2(D,T+RS,"Atelectasia posoperatoria: ¿por qué aparece, cómo se trata y cómo se previene?",
 "Le DUELE respirar hondo → la base se queda sin aire. FISIOTERAPIA respiratoria y ANALGESIA.",["Es la complicación más PRECOZ y frecuente","El TEP se previene con deambulación precoz"])
save('/home/claude/mir-estudio/bloques/2026-12-22/cards_DG_T48_B1.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
