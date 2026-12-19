# -*- coding: utf-8 -*-
# DG T15 B2 (18 dic): otras colecistitis, complicaciones, íleo biliar, porcelana, pólipos, cuadro resumen
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"UCI": "unidad de cuidados intensivos", "DM": "diabetes mellitus", "TC": "tomografía computarizada", "Rx": "radiografía", "CEP": "colangitis esclerosante primaria", "PCR": "proteína C reactiva (inflamación)", "TA": "tensión arterial", "RM": "resonancia magnética", "PET-TC": "tomografía por emisión de positrones"})
D = "MIR::Digestivo::(Top 07) T15 Enfermedades de la vesicula biliar::B2 Complicaciones, ileo biliar, porcelana y polipos"
T = "DG_T15 B2"
c2(D, T, "Detección rápida · COLECISTITIS ALITIÁSICA: ¿en qué pacientes aparece (5), qué se ve en la ecografía, cómo es su pronóstico y cómo se trata?",
   "PACIENTE MUY GRAVE: POLITRAUMA, QUEMADO, POSTOPERATORIO, PUERPERIO, NUTRICIÓN PARENTERAL. ECOGRAFÍA: vesícula GRANDE, TENSA, SIN CÁLCULOS. PRONÓSTICO: PEOR que la litiásica. TRATAMIENTO: COLECISTECTOMÍA PRECOZ, a menudo urgente por gangrena.",
   ["Es el 5-10 % de las colecistitis", "También: diabetes, vasculitis, citomegalovirus, Salmonella", "Por qué: sin comer la vesícula no se vacía y le llega poca sangre"], pista="UCI + fiebre sin foco + vesícula grande sin piedras.")
c2(D, T + " fallada", "Detección rápida · COLECISTITIS ENFISEMATOSA: ¿en qué paciente, qué GERMEN, qué se ve en la IMAGEN y cuál es el TRATAMIENTO?",
   "PACIENTE: DIABÉTICO. GERMEN: CLOSTRIDIUM PERFRINGENS. IMAGEN: GAS (negro) DENTRO o en la PARED de la vesícula. TRATAMIENTO: ANTIBIÓTICO + CIRUGÍA URGENTE.",
   ["Con o sin cálculo: la pared se queda sin sangre y se gangrena", "Mortalidad ALTA", "Cómo leer la imagen: izquierda (Rx), bola OSCURA en la zona de la vesícula; derecha (TC), nivel negro arriba y borde NEGRO"],
   img=["DG_T15_fig3_colecistitis_enfisematosa.png"], trampa="NO es enterolitotomía: el problema está en la vesícula, no en el intestino.")
c2(D, T, "EMPIEMA, GANGRENA y PERFORACIÓN de la vesícula: dato llave de cada uno. ¿A qué 3 SITIOS puede ir la perforación y qué produce?",
   "EMPIEMA: PUS dentro (gramnegativos). GANGRENA: vesícula VERDE-NEGRUZCA. PERFORACIÓN: ALIVIO brusco y luego EMPEORA. SITIOS: PERITONEO LIBRE → PERITONITIS difusa; LOCAL → ABSCESO; ÓRGANO VECINO → FÍSTULA (puede acabar en íleo biliar).",
   ["Los tres: colecistectomía URGENTE + antibiótico", "Favorecen la gangrena: distensión, torsión y DM", "El alivio se debe a que baja la presión al romperse"], img=["DG_T15_fig4_colecistitis_gangrenosa.png"])
c2(D, T + " fallada", "Detección rápida · ÍLEO BILIAR: perfil, cómo llega la piedra al intestino, dónde se atasca y los 3 signos en la radiografía. (MIR 22, 139)",
   "PERFIL: MUJER ANCIANA con OBSTRUCCIÓN intestinal y SIN cirugías previas. CAMINO: colecistitis repetidas → FÍSTULA al duodeno. SE ATASCA: VÁLVULA ILEOCECAL. RADIOGRAFÍA: AEROBILIA + ASAS DILATADAS con niveles hidroaéreos + CÁLCULO (25 %).",
   ["Aerobilia = aire en los CONDUCTOS biliares, que entró por la fístula"], img=["DG_T15_esquema_ileo_biliar.png"],
   mnemo="Tríada de Rigler: obstrucción + aerobilia + cálculo fuera de sitio (dato clásico, no está en el manual).")
c2(D, T, "ÍLEO BILIAR: ¿qué operación va PRIMERO, qué se deja para un SEGUNDO TIEMPO y por qué? ¿Qué significa enterolitotomía? (MIR 20, 22)",
   "PRIMERO: ENTEROLITOTOMÍA precoz. SEGUNDO TIEMPO: COLECISTECTOMÍA + cierre de la FÍSTULA. POR QUÉ: hacerlo todo junto da MÁS COMPLICACIONES; lo urgente es la obstrucción.",
   ["Entero = intestino; lito = piedra; tomía = abrir"], trampa="No se elige: colecistectomía de entrada, resecar el íleon ni esperar con sonda.")
c2(D, T, "VESÍCULA EN PORCELANA: qué es, qué se ve en la imagen y por qué se opera. ¿Qué hallazgos NO son indicación si no hay síntomas? (MIR 25, 116)",
   "QUÉ ES: CALCIO en la PARED por inflamación crónica. IMAGEN: borde BLANCO. SE OPERA por riesgo de CÁNCER, aunque no tenga síntomas. NO INDICAN cirugía: microlitiasis, cálculos GRANDES ni de BILIRRUBINA.",
   ["Cómo leer la imagen: la flecha señala un óvalo de borde blanco bajo las costillas derechas"], img=["DG_T15_Rx_vesicula_porcelana.png"])
c2(D, T + " fallada", "VESÍCULA: ¿de qué COLOR es y DÓNDE está? Di el diagnóstico: BLANCO en el borde · NEGRO en la vesícula · NEGRO en los conductos + obstrucción · BLANCO dentro CON sombra · BLANCO dentro SIN sombra.",
   "BLANCO EN EL BORDE: calcio → PORCELANA. NEGRO EN LA VESÍCULA: gas → ENFISEMATOSA. NEGRO EN LOS CONDUCTOS: aerobilia → ÍLEO BILIAR. BLANCO CON SOMBRA: CÁLCULO. BLANCO SIN SOMBRA: PÓLIPO.",
   ["En la TC, el calcio tiene el mismo blanco que el hueso", "El negro FUERA de la vesícula suele ser aire normal del tubo digestivo", "La clínica confirma: porcelana = sin síntomas; enfisematosa = gravísimo"], img=["DG_T15_comparacion_porcelana_vs_enfisematosa.png"])
c2(D, T + " fallada", "PÓLIPOS de la vesícula: ¿cómo se ven en la ecografía, CUÁNDO se operan y cuáles son los 4 FACTORES de riesgo? (MIR 24, 14)",
   "ECOGRAFÍA: blanco SIN SOMBRA, capta contraste. SE OPERAN: > 10 MM siempre, o 6-9 MM + AL MENOS 1 FACTOR. FACTORES: SÉSIL, CEP, etnia ASIÁTICA, > 60 AÑOS. EL RESTO: ecografías de control.",
   ["La mayoría son de colesterol, milimétricos y benignos"], mnemo="SEA 60: Sésil, Esclerosante (CEP), Asiático, 60 años.", recuerda="sésil = sin tallo, pegado a la pared.")
for i, (a, r) in enumerate([
 ("CÓLICO BILIAR, COLECISTITIS AGUDA y COLECISTITIS ALITIÁSICA", "CÓLICO: < 5 h, SIN FIEBRE; colecistectomía PROGRAMADA. COLECISTITIS: FIEBRE + MURPHY, pared > 3 MM; antibiótico + colecistectomía EN EL INGRESO. ALITIÁSICA: paciente MUY GRAVE, SIN CÁLCULOS; colecistectomía PRECOZ."),
 ("ENFISEMATOSA, EMPIEMA y GANGRENA O PERFORACIÓN", "ENFISEMATOSA: DIABÉTICO + GAS; antibiótico + cirugía URGENTE. EMPIEMA: PUS, fiebre alta; antibiótico + cirugía URGENTE. GANGRENA O PERFORACIÓN: ALIVIO y luego EMPEORA; colecistectomía URGENTE."),
 ("ÍLEO BILIAR, PORCELANA y PÓLIPO", "ÍLEO BILIAR: OBSTRUCCIÓN + AEROBILIA; ENTEROLITOTOMÍA. PORCELANA: pared CALCIFICADA; colecistectomía por riesgo de CÁNCER. PÓLIPO: SIN SOMBRA; operar si > 10 MM o 6-9 MM + 1 factor.")], 1):
    c2(D, T + " cuadro", f"Cuadro resumen de la vesícula ({i}/3) · {a}: ¿dato llave y tratamiento de cada una?", r, [], img=[f"DG_T15_cuadro_parte{i}.png"])
case(D, T + " caso fallada", "Caso (MIR 2025 #116, reescrita) · Mujer de 72 años sin síntomas digestivos, afebril. En una TC pedida por otro motivo se ve la vesícula de la imagen. Analítica normal. ¿Actitud más adecuada?",
   ["A) Ninguna, porque está asintomática", "B) Colecistectomía laparoscópica programada, por el riesgo de cáncer", "C) Antibiótico y colecistectomía emergente, por gas en la pared", "D) Colecistostomía percutánea"],
   "B) COLECISTECTOMÍA PROGRAMADA: vesícula en PORCELANA.",
   ["Cómo leer la imagen: el borde de la vesícula es BLANCO, como el hueso = CALCIO", "A) se descarta: la porcelana se opera sin síntomas", "C) se descarta (tu duda: pensaste en enfisematosa): el borde sería NEGRO y estaría gravísima; la mancha negra de al lado es aire normal del tubo digestivo", "D) se descarta: drena una colecistitis en quien no se puede operar"],
   fimg=["DG_T15_TC_vesicula_porcelana.png"], img=["DG_T15_comparacion_porcelana_vs_enfisematosa.png"])
case(D, T + " caso fallada", "Caso (MIR 2024 #14, reescrita) · Varón de 54 años con enfermedad de Crohn, sin cólicos biliares. Ecografía de control en la imagen (izquierda, sin contraste; derecha, con contraste intravenoso). ¿Actitud correcta?",
   ["A) Es un cálculo sin síntomas: no precisa tratamiento ni seguimiento", "B) No operar, pero repetir la ecografía cada 6 meses", "C) Colecistectomía, para prevenir un cáncer de vesícula", "D) RM y PET-TC antes de poder decidir"],
   "C) COLECISTECTOMÍA: PÓLIPO de 14,5 MM (> 10).",
   ["Paso a paso: bola blanca SIN SOMBRA → no es piedra; CAPTA CONTRASTE → pólipo; mide 14,5 mm → se opera", "A) se descarta: un cálculo deja sombra y no capta contraste", "B) se descarta (la que marcaste): es para pólipos pequeños sin factores", "D) se descarta: la ecografía ya permite decidir"],
   fimg=["DG_T15_MIR2024_img14_eco.png"], img=["DG_T15_MIR2024_img14_eco_anotada.png"], pista="Busca siempre los MILÍMETROS escritos en la imagen.")
case(D, T + " caso fallada", "Caso (MIR 2022 #139, reescrita) · Mujer de 69 años, sin cirugías previas, con vómitos, dolor en retortijones, distensión y estreñimiento. Ruidos metálicos. Radiografía: niveles hidroaéreos y aire en la vía biliar. ¿Diagnóstico más probable?",
   ["A) Colecistitis enfisematosa", "B) Obstrucción por bridas", "C) Colitis isquémica", "D) Íleo biliar"],
   "D) ÍLEO BILIAR: OBSTRUCCIÓN + AEROBILIA.",
   ["Paso a paso: vómitos + niveles = intestino OBSTRUIDO → aire en la vía biliar = FÍSTULA → por ahí pasó una PIEDRA", "A) se descarta (la que marcaste): el gas estaría en la VESÍCULA, con fiebre y dolor en hipocondrio derecho, sin obstrucción", "B) se descarta: sin cirugías previas, y no explica la aerobilia", "C) se descarta: daría dolor y sangre en las heces"])
case(D, T + " caso", "Caso (MIR 2020 #22, reescrita) · Mujer de 85 años con náuseas, vómitos y distensión. Nunca operada; varias colecistitis previas. Leucocitosis leve y PCR alta. TC y radiografía en la imagen. Tras rehidratarla, ¿qué actuación es la más recomendable?",
   ["A) Enterolitotomía quirúrgica, sin tocar la vesícula en esta operación", "B) Colecistectomía laparoscópica urgente", "C) Sonda nasogástrica y esperar a que expulse el cálculo", "D) Resección del íleon terminal"],
   "A) ENTEROLITOTOMÍA: íleo biliar.",
   ["Cómo leer la imagen: TC, ANILLO BLANCO dentro de un asa = la piedra; asas dilatadas con líquido. Radiografía: asas enormes llenas de aire", "B) se descarta: la vesícula se deja para un 2.º tiempo", "C) se descarta: es una obstrucción mecánica, hay que sacar la piedra", "D) se descarta: basta con abrir y extraer"],
   fimg=["DG_T15_MIR2020_img22_TC_Rx.png"], img=["DG_T15_MIR2020_img22_TC_Rx_anotada.png"])
case(D, T + " caso fallada", "Caso · Varón de 70 años con diabetes mal controlada. Dolor en hipocondrio derecho de 2 días, 39 ºC, TA 95/55 mmHg. Radiografía: gas redondeado en la zona de la vesícula, sin dilatación de asas. ¿Germen más característico y tratamiento?",
   ["A) E. coli; antibiótico y colecistectomía a las 8 semanas", "B) Clostridium perfringens; antibiótico y cirugía de urgencia", "C) Enterococcus; antibiótico y observación", "D) Clostridium perfringens; enterolitotomía"],
   "B) CLOSTRIDIUM PERFRINGENS; CIRUGÍA DE URGENCIA: colecistitis ENFISEMATOSA.",
   ["Paso a paso: diabético + fiebre + gas en la vesícula → enfisematosa → el problema está en la VESÍCULA → se quita ya", "D) se descarta (la que marcaste): la enterolitotomía saca una piedra del INTESTINO; aquí no hay asas dilatadas", "A y C) se descartan: con hipotensión y gas, esperar es mortal"])
case(D, T + " caso fallada", "Caso · Mujer de 66 años asintomática. La ecografía muestra en la vesícula una lesión blanca de 7 mm, sésil, que no deja sombra ni se mueve al cambiar de postura. ¿Qué le recomiendas?",
   ["A) Alta sin seguimiento, porque mide menos de 10 mm", "B) Ecografías de control, porque mide menos de 10 mm", "C) Colecistectomía laparoscópica", "D) No hacer nada: es un cálculo asintomático"],
   "C) COLECISTECTOMÍA: pólipo de 6-9 MM + factores (SÉSIL y > 60 AÑOS).",
   ["Paso a paso: sin sombra y fija = PÓLIPO → 7 mm, zona de 6-9 → busca SEA 60: sésil SÍ, > 60 años SÍ → con 1 basta", "B) se descarta (la que marcaste): solo si no hubiera NINGÚN factor", "A) se descarta: un pólipo no se da de alta sin más", "D) se descarta: un cálculo deja sombra y suele moverse"])
save('/home/claude/mir-estudio/bloques/2026-12-18/cards_DG_T15_B2.json'); print(len(cards))
