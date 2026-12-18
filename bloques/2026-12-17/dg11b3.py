# -*- coding: utf-8 -*-
# DG T11 B3 (17 dic): ascitis
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"HTP": "hipertensión portal", "TBC": "tuberculosis", "PMN": "polimorfonucleares (neutrófilos)", "ADH": "hormona antidiurética", "AINE": "antiinflamatorios no esteroideos (ibuprofeno y similares)",
 "TIPS": "derivación portosistémica intrahepática transyugular (tubo que une la porta con la suprahepática)", "TA": "tensión arterial"})
D = "MIR::Digestivo::(Top 06) T11 Cirrosis y complicaciones::B3 Ascitis"
T = "DG_T11 B3"
c2(D, T, "ASCITIS: las 3 causas más frecuentes. En un cirrótico, ¿qué pronóstico marca y qué hay que valorar ya? (MIR)",
   "CAUSAS: 1.ª CIRROSIS (casi 90 %), 2.ª TUMORES, 3.ª TUBERCULOSIS peritoneal. PRONÓSTICO: MALO. VALORAR: TRASPLANTE hepático.",
   ["Es la complicación MÁS FRECUENTE de la cirrosis"])
c2(D, T, "¿Por qué se forma la ASCITIS en la cirrosis y por qué el riñón retiene sodio y agua? Explica la cadena.",
   "1) HIPERTENSIÓN PORTAL → se DILATAN las arterias del intestino (óxido nítrico, prostaglandinas). 2) Sube la presión en los capilares → se ESCAPA líquido. 3) Queda menos sangre útil en las arterias → el riñón CREE que falta volumen → RENINA-ALDOSTERONA, ADH y SIMPÁTICO → retiene SODIO y AGUA.",
   ["La ALBÚMINA BAJA ayuda: menos fuerza para retener líquido en los vasos", "Por eso se trata con un ANTIALDOSTERÓNICO: espironolactona"], img=["DG_T11_fig7_patogenia_ascitis.png"],
   siglas=[("PG", "prostaglandinas"), ("NO", "óxido nítrico"), ("PNA", "péptido natriurético auricular"), ("SRAA", "sistema renina-angiotensina-aldosterona"), ("Na", "sodio")])
c2(D, T, "ASCITIS en la exploración: volumen mínimo para la matidez cambiante, dónde está la matidez, signo de la oleada y prueba más sensible. (MIR)",
   "MATIDEZ CAMBIANTE: hacen falta > 1.500 ML. DÓNDE: FLANCOS MATES y centro timpánico. OLEADA: si está A TENSIÓN. MÁS SENSIBLE: ECOGRAFÍA, desde 15 ML.",
   ["La ascitis sola NO duele"], trampa="CENTRO mate y flancos timpánicos NO es ascitis: piensa en un TUMOR GINECOLÓGICO.")
c2(D, T, "ASPECTO del líquido ascítico: ¿en qué piensas si es TURBIO, HEMÁTICO, LECHOSO, MARRÓN o GELATINOSO? (MIR 16, 12; 14, 169)",
   "TURBIO: INFECCIÓN. HEMÁTICO: punción traumática (SE COAGULA) o HEPATOCARCINOMA (no se coagula). LECHOSO: triglicéridos > 200, LINFOMA o conducto torácico. MARRÓN: PERFORACIÓN BILIAR (bilirrubina más del doble que en sangre). GELATINOSO: PSEUDOMIXOMA o cáncer de OVARIO.",
   ["Amarillo claro: normal", "Hemático sin coagular: mal pronóstico", "Citología: ¿es maligna? Amilasa: ascitis pancreática"])
c2(D, T, "GRADIENTE DE ALBÚMINA: cómo se calcula, qué significa ALTO y BAJO y las causas de cada uno. (MIR 17, 80)",
   "CÁLCULO: albúmina en SANGRE − albúmina en LÍQUIDO. ALTO (> 1,1 g/dl): HIPERTENSIÓN PORTAL; cirrosis, hepatitis fulminante, trombosis portal, Budd-Chiari, CORAZÓN, metástasis hepáticas. BAJO (< 1,1 g/dl): PERITONEO enfermo; CARCINOMATOSIS, TUBERCULOSIS, páncreas.",
   ["También bajo: síndrome nefrótico, hipotiroidismo, mesotelioma", "Por qué: la hipertensión filtra agua casi sin albúmina (diferencia grande); el peritoneo enfermo rezuma albúmina (diferencia pequeña)", "1,1 g/dl = 11 g/l", "Así lo preguntó el MIR 2017 #80: gradiente < 1,1 → carcinomatosis peritoneal"],
   img=["DG_T11_tabla5_gradiente_albumina.png"], trampa="Las METÁSTASIS HEPÁTICAS dan gradiente ALTO; la CARCINOMATOSIS PERITONEAL, BAJO. Y la cirrosis causa la hipertensión portal, no al revés.")
c2(D, T + " deteccion_rapida", "Líquido ascítico, detección rápida: ¿qué piensas? 1) Gradiente > 1,1 y proteínas < 2,5 g/dl. 2) Gradiente > 1,1 y proteínas > 2,5 g/dl. 3) Gradiente < 1,1 y linfocitos. 4) PMN > 250/mm³.",
   "1) CIRROSIS. 2) CORAZÓN o BUDD-CHIARI. 3) TUBERCULOSIS o CARCINOMATOSIS. 4) PERITONITIS BACTERIANA.",
   [], mnemo="Primero la RESTA de albúmina; si sale alta, mira las PROTEÍNAS.")
c2(D, T, "ASCITIS NO COMPLICADA: escalera de tratamiento, con las dosis. ¿Cuándo se restringe el agua? ¿Hay que ingresar? (MIR 17, 77)",
   "1) DIETA SIN SAL: basta sola en el 10-20 %. 2) ESPIRONOLACTONA 100 mg/día ± furosemida 40 mg/día. 3) SUBIR hasta 400 y 160 mg/día. 4) AGUA: solo se restringe con SODIO < 120. 5) INGRESO: no hace falta.",
   ["Espironolactona: bloquea la ALDOSTERONA en el túbulo colector; elimina sodio y retiene potasio", "Vigilar creatinina, sodio y potasio", "Si no responde: mira el SODIO EN ORINA, ¿cumple la dieta?"],
   img=["DG_T11_fig8_algoritmo_ascitis.png"], mnemo="SAL → ESPIRO → FURO → PARACENTESIS → TIPS → TRASPLANTE.", trampa="FUROSEMIDA SOLA, nunca (MIR).")
c2(D, T, "ASCITIS: pérdida de peso diaria buscada CON y SIN edemas. ¿Qué haces si está A TENSIÓN y qué repones? (MIR 14, 235)",
   "CON EDEMAS: 1 KG/DÍA. SIN EDEMAS: 0,5 KG/DÍA. A TENSIÓN: PARACENTESIS EVACUADORA y después diuréticos. REPONER: ALBÚMINA si sacas mucho (> 3-5 litros), para proteger el RIÑÓN.",
   ["A tensión = dificulta la respiración", "Por qué más con edemas: el edema sirve de reserva y rellena la sangre"])
c2(D, T, "ASCITIS REFRACTARIA: qué es, tratamiento de ELECCIÓN, 2 puentes y fármacos CONTRAINDICADOS. (MIR 11, 40)",
   "QUÉ ES: no responde a 400/160 mg o, más a menudo, NO TOLERA los diuréticos. ELECCIÓN: TRASPLANTE. PUENTES: TIPS o PARACENTESIS REPETIDAS cada 7-14 días. CONTRAINDICADOS: BETABLOQUEANTES y AINE.",
   ["No los tolera: sodio bajo, potasio alterado, fallo renal o encefalopatía", "AINE: prohibidos en CUALQUIER cirrótico con ascitis; quitan las prostaglandinas que mantienen abierto el riñón"],
   trampa="El carvedilol protege de las varices, pero se RETIRA en la ascitis refractaria.", pista="Cirrótico estable que toma IBUPROFENO y empeora = quitar el AINE.")
case(D, T + " caso", "Caso (MIR 2017 #77, reescrita) · Varón de 61 años con cirrosis alcohólica y varices grandes que nunca han sangrado. Primer episodio de ascitis moderada, sin fiebre, dolor ni encefalopatía. Última ecografía hace 2 años. ¿Qué afirmación es INCORRECTA?",
   ["A) Debe hacerse una paracentesis diagnóstica aunque esté estable", "B) Hay que repetir la ecografía para buscar hepatocarcinoma o trombosis portal", "C) Es obligatorio ingresarlo para poder iniciar los diuréticos", "D) Está indicado un betabloqueante no selectivo"],
   "C) INCORRECTA: la ascitis no complicada se trata SIN INGRESAR.",
   ["A) verdadera: paracentesis en TODO primer episodio de ascitis", "B) verdadera: un hepatocarcinoma o una trombosis portal pueden haberlo descompensado", "D) verdadera: varices sin sangrar = profilaxis PRIMARIA; la ascitis no es refractaria"])
case(D, T + " caso", "Caso · Varón de 68 años con ascitis, edemas e ingurgitación yugular. Albúmina en sangre 3,6 g/dl y en el líquido 1,9 g/dl. Proteínas del líquido 3,4 g/dl. Leucocitos 180/mm³ (PMN 20 %). ¿Cuál es la causa más probable?",
   ["A) Insuficiencia cardiaca", "B) Cirrosis hepática", "C) Tuberculosis peritoneal", "D) Carcinomatosis peritoneal"],
   "A) INSUFICIENCIA CARDIACA.",
   ["Paso a paso: 3,6 − 1,9 = 1,7 (> 1,1) = hipertensión portal → proteínas 3,4 (> 2,5) = corazón o Budd-Chiari → yugulares = CORAZÓN", "B) se descarta: las proteínas serían < 2,5 y no habría yugulares ingurgitadas", "C y D) se descartan: el gradiente sería < 1,1"])
case(D, T + " caso", "Caso · Mujer de 33 años, de una zona con mucha tuberculosis, con febrícula, pérdida de peso y ascitis desde hace 2 meses. Albúmina en sangre 3,4 g/dl y en el líquido 2,8 g/dl. Leucocitos 1.100/mm³, 85 % linfocitos. Sin datos de hepatopatía. ¿Qué sospechas primero?",
   ["A) Cirrosis con peritonitis bacteriana espontánea", "B) Síndrome de Budd-Chiari", "C) Trombosis portal", "D) Tuberculosis peritoneal"],
   "D) TUBERCULOSIS PERITONEAL.",
   ["Paso a paso: 3,4 − 2,8 = 0,6 (< 1,1) = peritoneo enfermo → LINFOCITOS + febrícula = tuberculosis", "A) se descarta: daría PMN, no linfocitos, y gradiente alto", "B y C) se descartan: el gradiente sería > 1,1"])
case(D, T + " caso fallada", "Caso · Mujer de 59 años con cirrosis y ascitis leve que sigue tras 2 semanas de dieta sin sal bien hecha. Sodio 136 mEq/l (normal 135-145), potasio 3,9 mEq/l (normal 3,5-5), creatinina 0,8 mg/dl (normal 0,6-1,1). ¿Siguiente paso?",
   ["A) Furosemida en monoterapia", "B) Espironolactona, sola o con furosemida", "C) Restringir el agua a 500 ml al día", "D) TIPS"],
   "B) ESPIRONOLACTONA, sola o con furosemida.",
   ["Paso a paso: solo ha probado la DIETA, el primer escalón → sodio, potasio y creatinina normales = puede tomar diuréticos → espironolactona", "A) se descarta: furosemida sola no; la aldosterona alta recupera el sodio más abajo", "C) se descarta: solo con sodio < 120", "D) se descarta (tu duda): el TIPS es para la REFRACTARIA, y aún no ha tomado ni un diurético"], pista="Mira qué escalón ha probado ya. No te saltes ninguno.")
case(D, T + " caso", "Caso · Varón de 64 años con ascitis refractaria que precisa paracentesis cada 10 días. Toma carvedilol y omeprazol. TA 88/50 mmHg. ¿Qué cambio de tratamiento está indicado?",
   ["A) Suspender el carvedilol y valorar el trasplante hepático", "B) Doblar el carvedilol para bajar más la presión portal", "C) Añadir ibuprofeno para reducir las prostaglandinas", "D) Sustituir las paracentesis por furosemida en monoterapia"],
   "A) SUSPENDER EL CARVEDILOL y valorar el TRASPLANTE.",
   ["Por qué: con la ascitis refractaria y la tensión baja, el betabloqueante le quita riego al riñón", "B) se descarta: bajaría aún más la tensión", "C) se descarta: los AINE cierran el riñón del cirrótico", "D) se descarta: refractaria = los diuréticos ya fracasaron"])
save('/home/claude/mir-estudio/bloques/2026-12-17/cards_DG_T11_B3.json'); print(len(cards))
