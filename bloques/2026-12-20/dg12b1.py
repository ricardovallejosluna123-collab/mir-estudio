# -*- coding: utf-8 -*-
# DG T12 B1 (20 dic): absceso, benignos, metástasis. 7 activas + resto etiqueta «reserva»
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC": "tomografía computarizada", "RM": "resonancia magnética", "CHC": "carcinoma hepatocelular o hepatocarcinoma", "CID": "coagulación intravascular diseminada (se gastan plaquetas y factores en coágulos pequeños y luego se sangra)", "PTT": "púrpura trombótica trombocitopénica", "INR": "medida del tiempo de coagulación (normal 0,8-1,2)"})
D = "MIR::Digestivo::(Top 10) T12 Abscesos y tumores hepaticos::B1 Absceso, tumores benignos y metastasis"
T = "DG_T12 B1"; R = T + " reserva"
# ---- ACTIVAS (7)
c2(D, T + " fallada", "ABSCESO HEPÁTICO bacteriano: ¿de DÓNDE viene casi siempre, qué GERMEN manda, qué CLÍNICA da y cómo se TRATA? (MIR 22, 16)",
   "ORIGEN: la VÍA BILIAR. GERMEN: E. COLI (enterobacterias). CLÍNICA: FIEBRE EN AGUJAS + ESCALOFRÍOS y tiritona. TRATAMIENTO: DRENAJE + ANTIBIÓTICO de amplio espectro.",
   ["Tu fallo: definiste qué es (bolsa de pus), pero el ORIGEN que preguntan es la vía biliar; también puede venir por la sangre", "Después de E. coli: enterococos; los anaerobios (B. fragilis) son poco frecuentes", "La fiebre puede ser lo ÚNICO; a veces dolor en hipocondrio derecho, hígado grande o ictericia", "Por qué se drena: el antibiótico entra mal en una bolsa de pus", "Diagnóstico: ecografía o TC (zona oscura con anillo que capta)", "Es el absceso más frecuente en una víscera del abdomen"],
   img=["DG_T12_absceso_hepatico_IF.png"], pista="Lesión hepática + fiebre con escalofríos = absceso.")
c2(D, T + " fallada", "ADENOMA HEPÁTICO: sus 2 COMPLICACIONES, cuándo se opera a una MUJER, cuándo a un VARÓN y en qué 3 cosas se diferencia de la HIPERPLASIA NODULAR FOCAL. (MIR 14, 89)",
   "COMPLICACIONES: SANGRADO MASIVO y paso a CHC (10 %). MUJER: suspender anticonceptivos y operar si cumple UNA: SÍNTOMAS, > 5 CM o quiere EMBARAZO. VARÓN: SIEMPRE, mida lo que mida.",
   ["Tu fallo: en la mujer basta UNA condición; no hace falta juntar síntomas y tamaño", "La hiperplasia nodular focal NO sangra, NO maligniza y NO se relaciona con los anticonceptivos", "En la imagen: adenoma = CÁPSULA; hiperplasia = CICATRIZ CENTRAL"],
   img=["DG_T12_flujo_tumores_benignos.png"], mnemo="S-5-E para operar a la mujer: Síntomas, más de 5 cm, Embarazo.")
c2(D, T + " fallada", "METÁSTASIS HEPÁTICAS: ¿cuál es el ORIGEN más frecuente y por qué? ¿Qué 3 TUMORES tienen metástasis hepáticas que se pueden OPERAR?",
   "ORIGEN: COLORRECTAL (40 %), porque la sangre del colon llega por la VENA PORTA. SE OPERAN: COLORRECTAL, CÉLULAS GERMINALES y MELANOMA COROIDEO (el del ojo).",
   ["Tu fallo: mama, pulmón y melanoma son los siguientes en frecuencia, pero su tratamiento es paliativo", "Son el tumor MALIGNO más frecuente del hígado en Occidente; el CHC es el PRIMARIO más frecuente", "En la TC: más oscuras que el hígado, a menudo varias", "Si no se encuentra el primario: BIOPSIA de la metástasis (la inmunohistoquímica dice el origen)"],
   img=["DG_T12_fig1_metastasis.png"], mnemo="Se operan «CO-GE-CO»: COlorrectal, GErminal, COroideo.")
case(D, T + " caso repaso_imagen", "Caso (MIR 2022 #16, reescrita) · Varón de 47 años, sano. Desde hace una semana tiene fiebre de hasta 39 ºC con escalofríos y sudoración, dolor en el epigastrio y malestar. TC de abdomen con contraste en la imagen. ¿Diagnóstico más probable?",
   ["A) Hemangioma hepático", "B) Absceso hepático", "C) Hepatocarcinoma", "D) Hiperplasia nodular focal con necrosis en su interior"],
   "B) ABSCESO HEPÁTICO.",
   ["Cómo leer la imagen: zona OSCURA redonda en la parte posterior del lóbulo derecho = pus, que no capta contraste; el resto del hígado es gris uniforme", "A) se descarta: no da fiebre y capta contraste por el borde", "C) se descarta: no hay cirrosis y la tiritona apunta a infección", "D) se descarta: no da fiebre, capta mucho y tiene cicatriz central"],
   fimg=["MIR2022_img16.png"], img=["MIR2022_img16_anotada.png"], pista="Lesión oscura + fiebre con escalofríos = absceso.")
case(D, T + " caso fallada", "Caso · Varón de 45 años sin hepatopatía. En una ecografía pedida por un cólico renal se ve una lesión hepática HIPERECOICA de 6 cm. La RM muestra captación en islas por el borde, que se rellena hacia el centro. No tiene síntomas hepáticos y su analítica es normal. ¿Qué haces?",
   ["A) Resección quirúrgica, porque mide más de 5 cm", "B) Biopsia con aguja para confirmar", "C) Ecografía cada 6 meses para vigilar si maligniza", "D) Ningún tratamiento ni seguimiento"],
   "D) NADA: es un HEMANGIOMA sin síntomas, mida lo que mida.",
   ["Paso a paso: hiperecoica + capta por el borde y se rellena = hemangioma → ¿síntomas del hígado? NO (el cólico es del riñón) → nada", "Tu fallo (marcaste A): más de 5 cm = PUEDE dar síntomas, no que los tenga. Decide el SÍNTOMA, no los centímetros", "A) se descarta: los 5 cm para operar son del ADENOMA en la mujer", "B) se descarta: imagen típica, y pincharlo puede sangrar", "C) se descarta: no maligniza; la ecografía cada 6 meses es el cribado del CHC en el cirrótico"],
   img=["DG_T12_esquema_TC_lesiones_hepaticas.png"], pista="Hemangioma sin síntomas = ni tratar ni seguir.")
case(D, T + " caso fallada", "Caso (patrón del MIR 2015 #35) · Varón de 38 años con una masa hepática vascular de 16 cm conocida desde hace años. Sangrado de encías y hematomas. Plaquetas 38.000/mm³ (normal 150.000-400.000), INR 2,1 (normal 0,8-1,2), fibrinógeno 70 mg/dl (normal 200-400) y dímero D muy alto. Sin cirrosis y con bazo normal. ¿Qué explica el cuadro?",
   ["A) Hiperesplenismo por hipertensión portal", "B) Púrpura trombótica trombocitopénica (PTT)", "C) Coagulopatía de consumo dentro de un hemangioma gigante", "D) Rotura de un adenoma hepático"],
   "C) SÍNDROME DE KASABACH-MERRITT: hemangioma GIGANTE + plaquetas bajas + CID + sangrado.",
   ["Por qué: la sangre se para dentro del hemangioma, se coagula y GASTA plaquetas y factores", "Paso a paso: masa vascular enorme = hemangioma gigante → plaquetas y fibrinógeno bajos, INR y dímero D altos = consumo → las dos cosas juntas = Kasabach-Merritt", "A) se descarta (tu respuesta): exige un bazo GRANDE; aquí es normal y no hay cirrosis", "B) se descarta: en la PTT el INR y el fibrinógeno son NORMALES", "D) se descarta: daría dolor brusco y shock, no años de evolución"],
   pista="Plaquetas bajas + FIBRINÓGENO BAJO = consumo. Fibrinógeno normal: piensa en PTT o en el bazo.")
case(D, T + " caso fallada", "Caso · Varón de 31 años, culturista, que usa anabolizantes desde hace 4. Sin síntomas. En la RM tiene una lesión hepática de 3 cm compatible con un ADENOMA. Hígado sin cirrosis. ¿Mejor tratamiento?",
   ["A) Suspender los anabolizantes y vigilar, porque mide menos de 5 cm", "B) Ningún cambio, porque no tiene síntomas", "C) Embolización arterial y control en 6 meses", "D) Suspender los anabolizantes y resecar la lesión"],
   "D) SUSPENDER Y RESECAR: en el VARÓN el adenoma se opera SIEMPRE.",
   ["Paso a paso: anabolizantes + lesión compatible = adenoma → mira el SEXO antes que el tamaño → varón = cirugía, porque maligniza más", "A) se descarta (tu respuesta): vigilar por < 5 cm vale para la MUJER sin síntomas que no quiere embarazo", "B) se descarta: la hormona lo haría crecer", "C) se descarta: la embolización frena un sangrado, no es el tratamiento definitivo"],
   pista="¿Quién usa los 5 cm? Solo el adenoma de la MUJER.")
# ---- RESERVA
c2(D, R, "Detección rápida · 5 LESIONES DEL HÍGADO en la TC con contraste: dato llave del ABSCESO, HEMANGIOMA, ADENOMA, HIPERPLASIA NODULAR FOCAL y METÁSTASIS.",
   "ABSCESO: centro NEGRO con ANILLO + FIEBRE. HEMANGIOMA: ISLAS por el borde que se RELLENAN. ADENOMA: CÁPSULA y SANGRE + hormonas. HIPERPLASIA NODULAR FOCAL: CICATRIZ CENTRAL. METÁSTASIS: VARIAS y oscuras + cáncer de colon.",
   [], img=["DG_T12_esquema_TC_lesiones_hepaticas.png"])
c2(D, R, "HEMANGIOMA HEPÁTICO: qué es, por qué CRECE, cómo se ve en la ECOGRAFÍA, si se BIOPSIA y cómo se TRATA.",
   "QUÉ ES: el benigno MÁS FRECUENTE; malformación de vasos CONGÉNITA. CRECE: los vasos se DILATAN, no se multiplican. ECOGRAFÍA: HIPERECOICO (blanco). BIOPSIA: NO si es típico. TRATAMIENTO: sin síntomas, NADA; con síntomas o complicaciones, valorar cirugía.",
   ["Gigante si mide > 5 cm: ahí puede dar síntomas", "No maligniza: por eso no hace falta seguirlo", "Si hay dudas: RM o TC"], img=["DG_T12_tabla1_tumores_benignos.png"])
c2(D, R, "ADENOMA HEPÁTICO: ¿en QUIÉN aparece, qué CLÍNICA da y por qué NO se biopsia?",
   "QUIÉN: MUJER de 30-40 años con ANTICONCEPTIVOS > 2 años, hígado SIN cirrosis. También ANABOLIZANTES y GLUCOGENOSIS. CLÍNICA: > 50 % con dolor o molestia abdominal alta. BIOPSIA: NO, por riesgo de HEMORRAGIA.",
   ["Se confirma al analizar la pieza operada", "Imagen: lesión con CÁPSULA"], recuerda="glucogenosis = enfermedades por acúmulo de glucógeno.")
c2(D, R, "HIPERPLASIA NODULAR FOCAL: en quién, qué es, signo de IMAGEN y TRATAMIENTO. (MIR 14, 89)",
   "QUIÉN: MUJER de 20-40 años, SIN relación con anticonceptivos. QUÉ ES: hepatocitos NORMALES mal ordenados. IMAGEN: CICATRIZ CENTRAL en estrella. TRATAMIENTO: CONSERVADOR.",
   ["No sangra ni maligniza", "Solo se va más allá si hay dudas de diagnóstico"], img=["DG_T12_tabla1_tumores_benignos.png"], trampa="Te ponen una mujer que TOMA anticonceptivos para que digas adenoma: si hay cicatriz central, es hiperplasia y no se opera.")
c2(D, R, "ABSCESO HEPÁTICO AMEBIANO: germen, dónde se localiza, qué sale al PINCHAR y cómo se trata. ¿En qué se diferencia del bacteriano?",
   "GERMEN: ENTAMOEBA HISTOLYTICA (zona tropical). LOCALIZACIÓN: ÚNICO, en el LÓBULO DERECHO. AL PINCHAR: «PASTA DE ANCHOAS», cultivo estéril. TRATAMIENTO: METRONIDAZOL + PAROMOMICINA, normalmente SIN DRENAR.",
   ["El bacteriano viene de la vía biliar y SÍ se drena", "La paromomicina elimina los quistes de la luz del intestino"])
c2(D, R, "Comparación · HEMANGIOMA, ADENOMA e HIPERPLASIA NODULAR FOCAL: ¿cuál puede ROMPERSE, cuál se ve HIPERECOICO, y qué tienen los 3 en común en la angiografía?",
   "SE ROMPE: el ADENOMA (el hemangioma, raro; la hiperplasia, no). HIPERECOICO: el HEMANGIOMA. EN COMÚN: los 3 son HIPERVASCULARES.",
   ["Los 3 son más frecuentes en MUJERES, sobre todo el adenoma"], img=["DG_T12_tabla1_tumores_benignos.png"])
save('/home/claude/mir-estudio/bloques/2026-12-20/cards_DG_T12_B1.json')
import re,os
a=[c for c in cards if 'reserva' not in c[2]];print(len(cards),'total',len(a),'activas')
im=set(re.findall(r'src="([^"]+)"',' '.join(c[0]+c[1] for c in cards)));print('faltan',[i for i in im if not os.path.exists('/home/claude/mir-estudio/media/'+i)])
