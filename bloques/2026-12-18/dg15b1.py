# -*- coding: utf-8 -*-
# DG T15 B1 (18 dic): colelitiasis y colecistitis aguda
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"CPRE": "colangiopancreatografía retrógrada endoscópica (endoscopio que trabaja dentro de la vía biliar)", "TC": "tomografía computarizada", "RM": "resonancia magnética", "PCR": "proteína C reactiva (inflamación)", "FA": "fosfatasa alcalina", "EPOC": "enfermedad pulmonar obstructiva crónica", "TA": "tensión arterial"})
D = "MIR::Digestivo::(Top 07) T15 Enfermedades de la vesicula biliar::B1 Colelitiasis y colecistitis aguda"
T = "DG_T15 B1"
c2(D, T, "COLELITIASIS: los 2 TIPOS de cálculos, cuál es el más frecuente y 3 factores de riesgo de cada uno. (MIR 20, 178)",
   "COLESTEROL (80 %): MUJER de edad media con OBESIDAD, PÉRDIDA RÁPIDA DE PESO, NUTRICIÓN PARENTERAL. PIGMENTARIOS (bilirrubina): HEMÓLISIS crónica, ANEMIA PERNICIOSA, INFECCIÓN CRÓNICA de la vía biliar.",
   ["Colesterol, también: tratamiento hormonal, somatostatina y análogos", "Por qué los pigmentarios: se destruyen hematíes → sobra bilirrubina INDIRECTA → precipita"],
   img=["DG_T15_fig1_litiasis_biliar.png"], trampa="La COLANGITIS BILIAR PRIMARIA (autoinmune, conductillos de dentro del hígado) NO da cálculos pigmentarios.")
c2(D, T, "¿DÓNDE ESTÁ LA PIEDRA? Di qué enfermedad da un cálculo quieto en la VESÍCULA, en el CÍSTICO (< 5 h y > 5 h), en el COLÉDOCO (sin y con infección), en la PAPILA y en el ÍLEON.",
   "VESÍCULA: asintomática. CÍSTICO < 5 H: CÓLICO BILIAR. CÍSTICO > 5 H: COLECISTITIS. COLÉDOCO: COLEDOCOLITIASIS (dolor + ictericia). COLÉDOCO INFECTADO: COLANGITIS (dolor + fiebre + ictericia). PAPILA: PANCREATITIS. ÍLEON: ÍLEO BILIAR.",
   [], img=["DG_T15_esquema_donde_esta_la_piedra.png"])
c2(D, T, "CÓLICO BILIAR: dónde duele, adónde se irradia, cuánto dura y a partir de cuántas HORAS sospechas una colecistitis.",
   "DÓNDE: HIPOCONDRIO DERECHO y EPIGASTRIO. IRRADIACIÓN: zona INTERESCAPULAR y HOMBRO DERECHO. DURACIÓN: sube, MESETA de horas, pero MENOS DE 5. > 5 HORAS: sospecha COLECISTITIS.",
   ["Náuseas y vómitos en el 25 %; SIN fiebre", "Cólicos repetidos → colecistitis CRÓNICA"], pista="Dolor biliar que cede solo, sin fiebre y con analítica normal = cólico.")
c2(D, T, "ECOGRAFÍA de la vesícula: ¿por qué es la prueba de elección? ¿Cómo distingues un CÁLCULO de un PÓLIPO? ¿Para qué quedan la ECOENDOSCOPIA y la CPRE? (MIR 19, 86)",
   "ELECCIÓN: barata, sensible y reproducible; ve cálculos y BARRO BILIAR. CÁLCULO: blanco CON SOMBRA. PÓLIPO: blanco SIN SOMBRA. ECOENDOSCOPIA: más sensible, si la ecografía falla (5-10 %). CPRE: para TRATAR el colédoco, no para diagnosticar colelitiasis.",
   ["La piedra es dura y frena el ultrasonido; el pólipo lo deja pasar", "Radiografía simple: casi nunca ve las piedras"],
   trampa="MIR 2019 #86: la opción falsa le daba la sombra al pólipo y se la quitaba al cálculo.")
c2(D, T, "COLELITIASIS: ¿cuál es la REGLA para operar, qué técnica se usa y qué 3 EXCEPCIONES se operan SIN síntomas? (MIR 10, 40)",
   "REGLA: solo si dio SÍNTOMAS (aunque sea un cólico) o COMPLICACIONES. TÉCNICA: COLECISTECTOMÍA LAPAROSCÓPICA. EXCEPCIONES: VESÍCULA EN PORCELANA, MALFORMACIÓN congénita y PÓLIPO DE RIESGO.",
   ["Sin síntomas NO se opera por: tamaño, número, cálculos de bilirrubina ni ser diabético"],
   img=["DG_T15_flujo_colelitiasis_tratamiento.png"], mnemo="La piedra que calla se deja; la que dio guerra una vez, se opera.")
c2(D, T, "COLECISTECTOMÍA: 3 complicaciones INMEDIATAS y 4 TARDÍAS. ¿Cuál es la causa más frecuente de «me operaron y sigo igual» (síndrome poscolecistectomía)?",
   "INMEDIATAS: HEMORRAGIA, FUGA BILIAR, ABSCESO subhepático o subfrénico. TARDÍAS: ESTENOSIS biliar, CÁLCULO RESIDUAL en el colédoco, disfunción del ESFÍNTER DE ODDI, DIARREA por sales biliares. «SIGO IGUAL»: el DIAGNÓSTICO PREVIO ERA ERRÓNEO.",
   ["También inmediatas: atelectasias y fístula bilioentérica", "También tardías: muñón cístico largo (> 1 cm) y gastritis por sales biliares", "El dolor venía de: reflujo, pancreatitis o colon irritable"], recuerda="esfínter de Oddi = el que cierra la salida del colédoco al duodeno.")
c2(D, T, "COLECISTITIS AGUDA: ¿qué la causa, por qué 3 vías se inflama la vesícula y cuál es el germen más frecuente?",
   "CAUSA: cálculo que tapa el CÍSTICO (90-95 %). VÍAS: MECÁNICA (presión), QUÍMICA (LISOLECITINA) e INFECCIOSA (50-80 %). GERMEN: E. COLI.",
   ["Es la complicación MÁS FRECUENTE de los cálculos", "El 5-10 % restante es ALITIÁSICA", "Diabéticos y ancianos: más empiema, gangrena y sepsis"])
c2(D, T, "Detección rápida · COLECISTITIS AGUDA: la tríada clínica. Define el SIGNO DE MURPHY y el SÍNDROME DE MIRIZZI. ¿Es normal la ictericia?",
   "TRÍADA: DOLOR en hipocondrio derecho > 5 h + FIEBRE + MURPHY. MURPHY: al palpar bajo las costillas derechas, el dolor CORTA LA INSPIRACIÓN. MIRIZZI: la vesícula inflamada COMPRIME EL COLÉDOCO desde fuera. ICTERICIA: RARA; si aparece, Mirizzi o cálculo en el colédoco.",
   ["Murphy: casi patognomónico (valor predictivo positivo ≈ 90 %)", "Vesícula palpable en el 25 %"], recuerda="Courvoisier (tumor de páncreas) es lo contrario: vesícula palpable e INDOLORA + ictericia.")
c2(D, T + " fallada", "COLECISTITIS AGUDA: prueba de elección y los 5 hallazgos que demuestran que la vesícula está INFLAMADA. (MIR 17, 13; 23, 8)",
   "ECOGRAFÍA. 1) PARED GRUESA > 3 MM. 2) DOBLE CARRIL (edema en la pared). 3) Vesícula DISTENDIDA. 4) LÍQUIDO alrededor. 5) MURPHY ECOGRÁFICO.",
   ["El CÁLCULO suele estar, a menudo en el cuello, pero ni él ni el BARRO demuestran inflamación", "Cómo leer la imagen: la flecha señala 2 líneas BLANCAS con una banda OSCURA en medio = doble carril", "Analítica: leucocitosis y PCR alta", "Si hay dudas: TC o colangio-RM"],
   img=["DG_T15_fig2_eco_colecistitis_doble_carril.png"], mnemo="PALMa: Pared gruesa, Agua (edema y líquido), Litiasis, Murphy.", trampa="Pared normal: hasta 3 mm en el manual; el Libro Gordo dice < 4 mm. Con 5 mm no hay duda.")
c2(D, T, "COLECISTITIS AGUDA: tratamiento si es OPERABLE, si hay GANGRENA, PERFORACIÓN O GAS y si NO TOLERA la cirugía. ¿Por qué no se «enfría» 8 semanas? (MIR 11, 41)",
   "TODOS: dieta absoluta, suero y ANTIBIÓTICO. OPERABLE: COLECISTECTOMÍA LAPAROSCÓPICA en el MISMO INGRESO. GANGRENA, PERFORACIÓN O GAS: cirugía EMERGENTE. NO TOLERA LA CIRUGÍA: COLECISTOSTOMÍA PERCUTÁNEA. «ENFRIAR»: desaconsejado, fracasa > 20 %.",
   ["Colecistostomía = tubo guiado por ecografía que drena la vesícula", "Alternativa en centros expertos: drenaje por ecoendoscopia al estómago o al duodeno"], img=["DG_T15_flujo_colelitiasis_tratamiento.png"])
c2(D, T, "COLECISTITIS AGUDA: ANTIBIÓTICO si es leve o moderada y si es GRAVE. ¿Qué cubres con cada uno?",
   "LEVE O MODERADA: AMOXICILINA-CLAVULÁNICO o cefalosporina de 3.ª generación. GRAVE: PIPERACILINA-TAZOBACTAM, o cefalosporina de 3.ª + METRONIDAZOL.",
   ["Intravenoso y empírico, a la espera de cultivos", "Objetivo: gramnegativos como E. coli y, en las graves, también ANAEROBIOS (de ahí el metronidazol)"])
case(D, T + " caso", "Caso (MIR 2023 #8, reescrita) · Mujer de 79 años con dolor continuo en el flanco derecho desde hace 14 horas, irradiado a la espalda. 37,4 ºC. Sin ictericia ni orina oscura. Ecografía del hipocondrio derecho en la imagen. ¿Diagnóstico más probable?",
   ["A) Cólico biliar simple", "B) Vesícula en porcelana", "C) Colecistitis aguda", "D) Colangitis aguda"],
   "C) COLECISTITIS AGUDA: > 5 horas + febrícula + pared gruesa con cálculos.",
   ["Cómo leer la imagen: manchas muy BLANCAS = cálculos; debajo se oscurece = SOMBRA, por eso son piedras; pared gruesa y borrosa", "A) se descarta: dura 14 h y hay febrícula", "B) se descarta: la pared no está calcificada", "D) se descarta: sin ictericia ni coluria"],
   fimg=["DG_T15_MIR2023_img8_eco.png"], img=["DG_T15_MIR2023_img8_eco_anotada.png"])
case(D, T + " caso", "Caso (MIR 2017 #13, reescrita) · Mujer de 65 años con molestias en hipocondrio derecho que empeoran en 24 horas. 38,2 ºC, TA 125/75 mmHg, dolor selectivo en hipocondrio derecho. Leucocitos 13.000/mm³ (normal 4.000-11.000) con neutrofilia. Ecografía en la imagen. ¿Qué afirmación es correcta?",
   ["A) Vesícula distendida, de pared gruesa y con un cálculo en el cuello: colecistitis aguda litiásica", "B) Vesícula distendida, de pared gruesa y sin cálculos: colecistitis aguda alitiásica", "C) La pared parece gruesa solo porque la vesícula está vacía: se descarta colecistitis", "D) La primera prueba debió ser una TC, porque ve mejor los cálculos"],
   "A) COLECISTITIS AGUDA LITIÁSICA.",
   ["Cómo leer la imagen: arco BLANCO como una teja en el cuello = cálculo; SOMBRA negra justo debajo; «D=5,0 mm» es el grosor de la PARED", "B) se descarta: la teja con sombra ES un cálculo", "C) se descarta: la vesícula está llena y distendida", "D) se descarta: la ecografía va primero y ve mejor los cálculos"],
   fimg=["DG_T15_MIR2017_img13_eco.png"], img=["DG_T15_MIR2017_img13_eco_anotada.png"])
case(D, T + " caso fallada", "Caso · Mujer de 44 años. Le quitaron la vesícula hace 4 meses porque tenía cálculos y ardor en el epigastrio. Hoy sigue con el MISMO ardor, que sube al pecho después de comer y al acostarse. Bilirrubina, transaminasas y FA normales; colédoco de calibre normal en la ecografía. ¿Causa más probable?",
   ["A) El diagnóstico previo era erróneo: los síntomas no venían de la vesícula", "B) Un cálculo olvidado en el colédoco", "C) Una estenosis quirúrgica de la vía biliar", "D) Un síndrome del muñón cístico"],
   "A) EL DIAGNÓSTICO PREVIO ERA ERRÓNEO: tiene reflujo.",
   ["Paso a paso: ardor que sube y empeora al acostarse = REFLUJO → es el MISMO dolor de antes → la vesícula no era la culpable → analítica y colédoco normales = nada obstruido", "B) se descarta: daría cólico, bilirrubina o FA altas y colédoco dilatado", "C) se descarta (tu duda): sería un problema NUEVO, con ictericia o enzimas altas", "D) se descarta (tu duda): daría dolor de tipo cólico biliar, no ardor al acostarse"],
   pista="«Me operaron y tengo lo mismo que antes» = el diagnóstico estaba mal.")
save('/home/claude/mir-estudio/bloques/2026-12-18/cards_DG_T15_B1.json'); print(len(cards))
