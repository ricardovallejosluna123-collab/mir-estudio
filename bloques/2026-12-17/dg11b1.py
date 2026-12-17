# -*- coding: utf-8 -*-
# DG T11 B1 (17 dic): cirrosis e hipertensión portal
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"HTP": "hipertensión portal", "GPVH": "gradiente de presión venosa hepática", "INR": "medida del tiempo de coagulación (normal ≈ 1)", "MELD": "escala de gravedad del hígado que ordena la lista de trasplante",
 "ADH": "hormona antidiurética", "VHC": "virus de la hepatitis C", "VHB": "virus de la hepatitis B", "VHD": "virus de la hepatitis D", "TIPS": "derivación portosistémica intrahepática transyugular (tubo que une la porta con la suprahepática)",
 "ALT": "alanina aminotransferasa, una transaminasa", "TC": "tomografía computarizada", "PSE": "presión suprahepática enclavada", "PSL": "presión suprahepática libre"})
D = "MIR::Digestivo::(Top 06) T11 Cirrosis y complicaciones::B1 Cirrosis e hipertension portal"
T = "DG_T11 B1"
c2(D, T, "CIRROSIS: los 2 hallazgos que la definen en la biopsia. ¿Es obligatoria la biopsia para diagnosticarla? ¿Cuándo se hace?",
   "LOS 2 HALLAZGOS: NÓDULOS DE REGENERACIÓN + FIBROSIS grado 4 (F4) que los rodea. BIOPSIA: NO es obligatoria; bastan clínica, analítica, ecografía y ELASTOGRAFÍA. SE HACE: si NO se conoce la causa.",
   ["Cómo leer la imagen: islas ROSAS = nódulos; bandas AZULES = fibrosis que une los espacios porta", "Por laparoscopia: superficie del hígado llena de bultos", "La biopsia sigue siendo el diagnóstico definitivo", "Puede ser REVERSIBLE si se quita pronto la causa"],
   img=["DG_T11_fig1_cirrosis_masson.png", "DG_T11_fig2_laparoscopia.png"], recuerda="elastografía = ecografía que mide la rigidez del hígado.")
c2(D, T, "CIRROSIS: causa más frecuente en España, las otras 2 principales (¿cuál sube y cuál baja?) y 3 fármacos que la producen. (MIR)",
   "1.ª EN ESPAÑA: ALCOHOL (50-60 %). BAJA: VHC, gracias a los antivirales. SUBE: HÍGADO GRASO. FÁRMACOS: METOTREXATO, AMIODARONA y alfametildopa.",
   ["Otras víricas: VHB y VHD", "Autoinmunes y biliares: hepatitis autoinmune, colangitis biliar", "Metabólicas: Wilson (cobre), hemocromatosis (hierro)", "Por congestión: Budd-Chiari e insuficiencia cardiaca"])
c2(D, T, "CIRROSIS: clínica de la COMPENSADA y los 2 grupos de signos de la DESCOMPENSADA. ¿De dónde salen las ARAÑAS VASCULARES? (MIR)",
   "COMPENSADA: ASINTOMÁTICA. EL HÍGADO NO TRABAJA: arañas vasculares, eritema palmar, ginecomastia, atrofia testicular, equimosis, desnutrición y fetor hepático. COMPLICACIONES: ascitis, hemorragia por varices, encefalopatía, infecciones, síndromes hepatorrenal y hepatopulmonar. ARAÑAS VASCULARES: están en la PIEL, por exceso de ESTRÓGENOS que el hígado no depura.",
   ["Pronóstico general: mortalidad > 50 % a los 5 años", "La alcohólica va bien si deja de beber antes de complicarse"],
   trampa="ARAÑAS (piel, estrógenos) no son VARICES (esófago, presión portal > 10 mmHg).")
c2(D, T, "LABORATORIO de la cirrosis: explica por qué cambian la ALBÚMINA, el INR, el COLESTEROL, las GAMMAGLOBULINAS, las PLAQUETAS, el SODIO, el POTASIO y la GLUCOSA.",
   "ALBÚMINA ↓, INR ↑ y COLESTEROL ↓: el hígado FABRICA POCO. GAMMAGLOBULINAS ↑ POLICLONAL: los antígenos del intestino se saltan el hígado. PLAQUETAS ↓: el BAZO GRANDE las retiene. SODIO ↓: exceso de ADH, se diluye. POTASIO ↓: exceso de aldosterona. GLUCOSA: alta al principio (resistencia a la insulina), BAJA en la fase final.",
   ["Bilirrubina directa ↑: elimina poco", "Excepción: en las cirrosis BILIARES el colesterol SUBE, porque no se elimina", "Anemia de varias causas: sangrado, falta de vitaminas y destrucción en el bazo", "Normales: albúmina 3,5-5 g/dl; plaquetas > 150.000/µl; sodio 135-145 mEq/l"],
   trampa="POLIclonal = cirrosis. MONOclonal = piensa en mieloma.")
c2(D, T, "CHILD-PUGH: las 5 variables (mnemotecnia AMIR) y el valor INTERMEDIO (2 puntos) de cada una. (MIR)",
   "BILIRRUBINA: 2-3 mg/dl. ALBÚMINA: 2,8-3,5 g/dl. TIEMPO DE PROTROMBINA (actividad): 40-70 %. ENCEFALOPATÍA: grados I-II. ASCITIS: leve.",
   ["Mejor que eso: 1 punto. Peor: 3 puntos"], img=["DG_T11_tabla2_Child_Pugh.png", "DG_T11_regla_BATEA.png"],
   mnemo="La cirrosis BATEA al hígado: Bilirrubina, Albúmina, Tiempo de protrombina, Encefalopatía, Ascitis.", trampa="CREATININA y PLAQUETAS NO están en el Child-Pugh. La creatinina está en el MELD.")
c2(D, T, "CHILD-PUGH: puntos de las clases A, B y C, supervivencia a 1 y 2 años, y desde qué clase se valora el TRASPLANTE. ¿Para qué sirve el MELD?",
   "A: 5-6 puntos (100 % al año, 85 % a los 2). B: 7-9 puntos (81 % y 57 %). C: 10-15 puntos (45 % y 35 %). TRASPLANTE: valorarlo desde CHILD B. MELD: ORDENA la lista de espera.",
   [], img=["DG_T11_tabla1_supervivencia_Child.png"])
c2(D, T, "VENA PORTA: ¿qué 2 venas la forman y DÓNDE? ¿Tiene válvulas? ¿Qué vena alimenta las varices esofágicas? (MIR 13, 201; 18, 36)",
   "SE FORMA: MESENTÉRICA SUPERIOR + ESPLÉNICA. DÓNDE: DETRÁS DEL CUELLO DEL PÁNCREAS. VÁLVULAS: NO tiene, por eso la sangre retrocede si sube la presión. VARICES ESOFÁGICAS: las alimenta la GÁSTRICA IZQUIERDA.",
   ["La mesentérica inferior suele desembocar en la esplénica", "En el hilio: DETRÁS de la arteria hepática y del colédoco, DELANTE de la cava", "Su bifurcación varía menos que la de los conductos biliares", "Así lo preguntó el MIR 2018 #36: la falsa era «posee válvulas»"],
   img=["DG_T11_fig3_circulacion_portal.png"])
c2(D, T, "GPVH (gradiente de presión venosa hepática): cómo se calcula y qué ocurre a partir de 6, de 10 y de 12 mmHg.",
   "CÁLCULO: presión ENCLAVADA − presión LIBRE. DESDE 6: hay HIPERTENSIÓN PORTAL. MÁS DE 10: clínicamente significativa, aparecen VARICES y ASCITIS. MÁS DE 12: las varices SANGRAN.",
   ["Normal: < 6 mmHg", "Es el factor pronóstico más importante de la cirrosis", "Ejemplo: 11 mmHg = puede haber varices y ascitis, pero aún no llega al umbral de sangrado"], mnemo="6 hay, 10 salen, 12 sangran.")
c2(D, T, "HIPERTENSIÓN PORTAL: los 2 mecanismos que suben la presión, las 2 causas más frecuentes y por dónde busca atajos la sangre.",
   "MECANISMOS: MÁS RESISTENCIA (fibrosis, endotelina-1) + MÁS FLUJO (arterias del intestino dilatadas por óxido nítrico). CAUSAS: 1.ª CIRROSIS, 2.ª TROMBOSIS PORTAL. ATAJOS: esófago (varices), recto, ombligo (cabeza de medusa) y bazo.",
   ["Clínica: bazo grande con plaquetas bajas, varices, ascitis y encefalopatía", "Gastropatía de la HTP: pérdidas pequeñas y crónicas → anemia ferropénica"])
c2(D, T, "HIPERTENSIÓN PORTAL presinusoidal, sinusoidal y postsinusoidal: 1-2 CAUSAS de cada una y cómo están la presión ENCLAVADA y la LIBRE.",
   "PREsinusoidal: TROMBOSIS PORTAL, ESQUISTOSOMIASIS; enclavada y libre NORMALES. SInusoidal: CIRROSIS; enclavada ALTA, libre normal. POSTsinusoidal: BUDD-CHIARI, CORAZÓN, obstrucción sinusoidal; las DOS ALTAS.",
   ["GPVH = enclavada − libre: ALTO solo en la sinusoidal", "En la PRE y en la POST el gradiente puede salir NORMAL", "Para separarlas, mira el HÍGADO: SANO = pre; CONGESTIONADO y con ascitis = post"],
   img=["DG_T11_tabla3_HTP.png", "DG_T11_regla_HTP_intrahepatica.png"], mnemo="PrESinusoidal = ESquistosoma · SInusoidal = SIrrosis · pOstsinusoidal = sOs (obstrucción sinusoidal).", trampa="Si piden la CAUSA, no respondas con la presión: sinusoidal → cirrosis.", siglas=[("PSE", "presión suprahepática enclavada"), ("PSL", "presión suprahepática libre"), ("N", "normal")])
c2(D, T + " deteccion_rapida", "Detección rápida en el enfermo hepático: ¿en qué piensas con cada dato? 1) Ascitis + yugulares ingurgitadas. 2) Varices + hígado sano + GPVH normal. 3) Plaquetas bajas + bazo grande + INR alto. 4) Transaminasas en miles.",
   "1) CORAZÓN: hígado congestivo o pericarditis constrictiva. 2) TROMBOSIS PORTAL o esquistosomiasis. 3) CIRROSIS con hipertensión portal. 4) Daño AGUDO: hepatitis vírica aguda, paracetamol o hígado de shock.",
   ["En la cirrosis NO suele haber ingurgitación yugular (MIR)", "En la cirrosis las transaminasas suben POCO"])
case(D, T + " caso", "Caso · Varón de 59 años con cirrosis alcohólica, sin encefalopatía y con ascitis leve. Bilirrubina 2,5 mg/dl (normal < 1,2), albúmina 3 g/dl (normal 3,5-5), actividad de protrombina 60 % (normal > 70), creatinina 1,1 mg/dl (normal 0,7-1,2). ¿Cuál es su clase de Child-Pugh y qué implica?",
   ["A) Child A; basta con seguimiento anual", "B) Child B; hay que valorar el trasplante hepático", "C) Child C; hay que valorar el trasplante hepático", "D) No se puede calcular sin las plaquetas"],
   "B) CHILD B (9 puntos): valorar el TRASPLANTE.",
   ["Paso a paso: bilirrubina 2 + albúmina 2 + protrombina 2 + encefalopatía 1 + ascitis leve 2 = 9", "A) se descarta: la A llega solo a 6 puntos", "C) se descarta: la C empieza en 10", "D) se descarta: ni las plaquetas ni la creatinina entran en el Child-Pugh"],
   img=["DG_T11_tabla2_Child_Pugh.png"])
case(D, T + " caso", "Caso · Varón de 62 años, irradiado en el tórax hace 15 años por un linfoma. Ascitis, hepatomegalia y edemas. Ingurgitación yugular que AUMENTA al inspirar. No bebe y las serologías víricas son negativas. ¿Origen más probable de su hepatopatía?",
   ["A) Cirrosis por virus de la hepatitis C no diagnosticada", "B) Trombosis de la vena porta", "C) Colangitis biliar primaria", "D) Pericarditis constrictiva con hígado congestivo"],
   "D) PERICARDITIS CONSTRICTIVA con hígado congestivo.",
   ["Paso a paso: ascitis + yugulares ingurgitadas = corazón → radioterapia torácica + signo de Kussmaul → constrictiva", "A) se descarta: serologías negativas y la cirrosis no ingurgita las yugulares", "B) se descarta: el tapón en la porta no congestiona yugulares ni hígado", "C) se descarta: daría picor y colestasis, sobre todo en mujeres"],
   pista="Ascitis + yugulares = mira el corazón.", recuerda="signo de Kussmaul = la vena yugular se llena MÁS al inspirar (lo normal es que se vacíe).")
case(D, T + " caso fallada", "Caso · Mujer de 41 años con esplenomegalia, plaquetas 70.000/µl (normal > 150.000) y varices esofágicas grandes. No tiene ascitis. Transaminasas, albúmina, INR y elastografía normales. GPVH 4 mmHg (normal < 6). ¿Qué diagnóstico explica todos los datos?",
   ["A) Trombosis crónica de la vena porta", "B) Cirrosis hepática compensada", "C) Síndrome de Budd-Chiari", "D) Insuficiencia cardiaca derecha"],
   "A) TROMBOSIS CRÓNICA DE LA VENA PORTA: hipertensión portal con el hígado SANO.",
   ["Paso a paso: varices + bazo grande = hay HTP → analítica y elastografía normales = hígado sano → el tapón está ANTES del hígado = porta", "B) se descarta: la elastografía y el GPVH saldrían altos", "C) se descarta (la que marcaste): se tapa la SALIDA (suprahepáticas) y el hígado se congestiona: hepatomegalia dolorosa, ascitis y elastografía alta", "D) se descarta: habría yugulares ingurgitadas, edemas e hígado congestivo"],
   img=["DG_T11_tabla3_HTP.png"], pista="Varices + hígado SANO = trombosis PORTAL. El GPVH solo no basta: en Budd-Chiari también puede ser normal.", siglas=[("PSE", "presión suprahepática enclavada"), ("PSL", "presión suprahepática libre"), ("N", "normal")])
case(D, T + " caso fallada", "Caso (MIR 2025 #17, reescrita) · Varón de 60 años con dolor abdominal, ictericia y aumento del perímetro abdominal de pocos días. No sangra y está estable. Se muestran su ecografía Doppler y su TC. ¿Cuál es el tratamiento inicial?",
   ["A) Trasplante hepático urgente", "B) Anticoagulación", "C) Derivación portosistémica intrahepática (TIPS)", "D) Angioplastia percutánea"],
   "B) ANTICOAGULACIÓN: es una TROMBOSIS PORTAL AGUDA.",
   ["Cómo leer la imagen: el recuadro del Doppler NO se llena de color y la curva es casi plana = porta sin flujo; en la TC, banda gris alrededor del hígado = ascitis", "Paso a paso: cuadro de pocos días + porta sin flujo = coágulo reciente → primero anticoagular", "A) se descarta: no hay datos de fallo hepático terminal", "C) se descarta (la que marcaste): es un rescate si fracasa la anticoagulación", "D) se descarta: también es intervencionista, solo si falla lo primero"],
   fimg=["DG_T11_MIR2025_17_trombosis_portal.png"], img=["DG_T11_MIR2025_17_trombosis_portal_anotada.png"], pista="Trombosis portal o Budd-Chiari = primero ANTICOAGULAR.")
case(D, T + " caso fallada", "Caso · Varón de 66 años con cirrosis por hígado graso y ascitis. ¿Cuál de estos resultados NO se explica por su cirrosis y obliga a buscar otra causa?",
   ["A) ALT 1.450 U/l (normal < 40)", "B) Sodio 129 mEq/l (normal 135-145)", "C) Plaquetas 82.000/µl (normal > 150.000)", "D) Gammaglobulinas elevadas de forma policlonal"],
   "A) ALT de 1.450: en la cirrosis las transaminasas suben POCO.",
   ["Por qué: quedan pocos hepatocitos y mueren despacio; para llegar a miles tienen que morir muchos DE GOLPE (hepatitis aguda, paracetamol, shock)", "B) es de la cirrosis: exceso de ADH, sodio diluido", "C) es de la cirrosis: bazo grande", "D) es de la cirrosis (tu duda): los antígenos del intestino se saltan el hígado y responden MUCHOS linfocitos distintos = POLIclonal"],
   pista="Transaminasas en MILES = daño AGUDO, aunque haya cirrosis.")
save('/home/claude/mir-estudio/bloques/2026-12-17/cards_DG_T11_B1.json'); print(len(cards))
