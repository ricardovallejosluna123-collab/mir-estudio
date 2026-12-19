# -*- coding: utf-8 -*-
# DG T49 B2 (18 dic): región inguinal, crural, diástasis, hematoma, desmoide y cuadro resumen
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC": "tomografía computarizada", "OIP": "orificio inguinal profundo", "INR": "medida de la coagulación (normal ≈ 1)", "PAF": "poliposis adenomatosa familiar", "TAPP": "reparación laparoscópica transabdominal preperitoneal"})
TEP = [("TEP", "reparación laparoscópica totalmente extraperitoneal (aquí no es tromboembolismo)")]
D = "MIR::Digestivo::(Top 09) T49 Patologia quirurgica de la pared abdominal::B2 Region inguinal, crural y otras"
T = "DG_T49 B2"
c2(D, T, "HERNIA INGUINAL DIRECTA e INDIRECTA: posición respecto a los VASOS EPIGÁSTRICOS, por dónde sale cada una, cuál es la más frecuente y cuál la CONGÉNITA.",
   "INDIRECTA: LATERAL, por el ORIFICIO INGUINAL PROFUNDO; la MÁS FRECUENTE y la que más se estrangula de las inguinales. DIRECTA: MEDIAL, por el TRIÁNGULO DE HESSELBACH. CONGÉNITA: indirecta, por persistir el CONDUCTO PERITONEO-VAGINAL.",
   ["La indirecta sigue el cordón y puede bajar al escroto; en la directa la pared cede de frente", "Cómo leer el dibujo: amarillo = indirectas; azul = directas; rosa, bajo el ligamento = crurales"],
   img=["DG_T49_fig1_region_inguinocrural.png"], mnemo="MeDi-LaIn: Medial = Directa, Lateral = Indirecta.")
c2(D, T, "CONDUCTO INGUINAL: ¿qué pasa por él en el HOMBRE y en la MUJER y cuál es su pared posterior? CONDUCTO CRURAL: sus 3 límites principales y qué pasa por él.",
   "HOMBRE: CORDÓN ESPERMÁTICO. MUJER: LIGAMENTO REDONDO del útero. PARED POSTERIOR: FASCIA TRANSVERSALIS. CRURAL: arriba, LIGAMENTO INGUINAL; medial, LACUNAR (Gimbernat); abajo, PECTÍNEO (Cooper); pasan los VASOS FEMORALES.",
   ["También pasan por el inguinal los nervios iliohipogástrico e ilioinguinal", "Conducto inguinal: 4-5 cm, de arriba abajo y de fuera adentro"])
c2(D, T + " fallada", "Detección rápida · HERNIA CRURAL: ¿dónde sale, en quién es típica, por qué es peligrosa y qué haces si llega INCARCERADA? (MIR 25, 125; 15, 36; 10, 41)",
   "DÓNDE: por DEBAJO del ligamento inguinal. TÍPICA: MUJER. PELIGRO: la que MÁS SE COMPLICA. INCARCERADA: NO se intenta reducir → CIRUGÍA URGENTE.",
   ["Sale por un anillo estrecho y rígido"], img=["DG_T49_recuerda_hernias.png"], pista="Mujer mayor + bulto inguinocrural que no entra + obstrucción = CRURAL.", trampa="La más FRECUENTE, también en la mujer, es la INGUINAL.")
c2(D, T, "HERNIA INGUINAL: 3 técnicas SIN malla, 2 CON malla por delante y 3 por detrás. ¿Cuál es la MÁS USADA? (MIR 25, 117)",
   "SIN MALLA (antiguas): SHOULDICE, BASSINI, McVAY. CON MALLA POR DELANTE: LICHTENSTEIN (la MÁS USADA), RUTKOW-ROBBINS. CON MALLA POR DETRÁS: NYHUS (abierta), TEP y TAPP (laparoscópicas).",
   [], mnemo="«Sin malla, SBM»: Shouldice, Bassini, McVay.", siglas=TEP)
c2(D, T, "DIÁSTASIS DE RECTOS: qué es, causa, cómo se ve y tratamiento. ¿Por qué NO es una hernia? ¿Cuándo se opera? (MIR 26, 4)",
   "QUÉ ES: separación de los rectos > 2 CM. CAUSA: EMBARAZO. SE VE: abombamiento ALARGADO en la línea media («quilla»). TRATAMIENTO: EJERCICIO y REHABILITACIÓN. NO ES HERNIA: no hay agujero, NO se estrangula. CIRUGÍA: estética, o dolor de espalda que no mejora.",
   ["La relaxina ablanda la línea alba", "El ejercicio sirve aunque hayan pasado años"])
c2(D, T + " fallada", "Detección rápida · Masa en la pared abdominal: dato llave y tratamiento del HEMATOMA DE LA VAINA DE LOS RECTOS y del TUMOR DESMOIDE.",
   "HEMATOMA: ANTICOAGULADO + TOS o esfuerzo; masa DOLOROSA, más evidente al CONTRAER el abdomen → CORREGIR LA COAGULACIÓN, analgesia y faja. DESMOIDE: masa DURA, INDOLORA, LENTA, que NO CAMBIA con Valsalva → TC + BIOPSIA → EXTIRPACIÓN RADICAL.",
   ["Desmoide: benigno, pero invade y recidiva; NO metastatiza", "Desmoide irresecable: radioterapia"], recuerda="PAF + desmoide = síndrome de Gardner.")
for i, (a, r) in enumerate([
 ("INGUINAL INDIRECTA, DIRECTA y CRURAL", "INDIRECTA: LATERAL a los epigástricos; malla PROGRAMADA. DIRECTA: MEDIAL, Hesselbach; malla PROGRAMADA. CRURAL: MUJER, bajo el ligamento, la que más se COMPLICA; incarcerada, cirugía URGENTE sin reducir."),
 ("OBTURATRIZ, SPIEGEL, EVISCERACIÓN y EVENTRACIÓN", "OBTURATRIZ: ANCIANA + dolor hasta la RODILLA; cirugía. SPIEGEL: LÍNEA SEMILUNAR; cirugía con malla. EVISCERACIÓN: 3-5 DÍAS, «agua de lavar carne»; URGENTE. EVENTRACIÓN: meses o años, CICATRIZ; PROGRAMADA."),
 ("DIÁSTASIS, HEMATOMA DE LOS RECTOS y DESMOIDE", "DIÁSTASIS: EMBARAZO, > 2 cm, no es hernia; EJERCICIO. HEMATOMA: ANTICOAGULADO + tos; corregir la COAGULACIÓN. DESMOIDE: DURA e indolora, no cambia con Valsalva; BIOPSIA y extirpación radical.")], 1):
    c2(D, T + " cuadro", f"Cuadro resumen de la pared abdominal ({i}/3) · {a}: ¿dato llave y qué haces en cada una?", r, [], img=[f"DG_T49_cuadro_parte{i}.png"])
case(D, T + " caso fallada", "Caso (MIR 2025 #125, reescrita) · Mujer de 68 años que, tras un esfuerzo, nota un bulto inguinocrural derecho muy doloroso que no se reduce. Ahora tiene vómitos y distensión abdominal. ¿Diagnóstico más probable y qué haces?",
   ["A) Hernia inguinal directa; intentar reducirla", "B) Hernia inguinal indirecta; cirugía programada", "C) Hernia obturatriz; TC y observación", "D) Hernia crural incarcerada; cirugía urgente"],
   "D) CRURAL INCARCERADA; CIRUGÍA URGENTE.",
   ["Paso a paso: no se reduce = INCARCERADA → vómitos = OBSTRUYE → mujer mayor + hernia complicada = CRURAL → no se reduce, se opera", "B) se descarta (la que marcaste): con obstrucción nunca es «programada»", "A) se descarta: las directas se complican poco", "C) se descarta: la obturatriz no se palpa y no se puede observar una obstrucción"], pista="Si dudas del tipo de hernia, deja que la CONDUCTA elimine opciones.")
case(D, T + " caso", "Caso (MIR 2026 #4, reescrita) · Mujer de 36 años que tuvo un embarazo gemelar. Abultamiento en el abdomen, sin dolor, que aparece al incorporarse. No se palpa ningún orificio. Exploración en la imagen. ¿Diagnóstico y tratamiento inicial?",
   ["A) Diástasis de rectos; ejercicio y rehabilitación", "B) Hernia epigástrica; cirugía con malla", "C) Hernia de Spiegel; cirugía con malla", "D) Eventración con pérdida de derecho a domicilio; cirugía programada"],
   "A) DIÁSTASIS DE RECTOS; EJERCICIO.",
   ["Cómo leer la imagen: abombamiento ALARGADO en la línea media, en quilla; piel sin cicatriz", "B) se descarta: sería un bulto redondo en un punto, con orificio", "C) se descarta: saldría a un LADO, en la línea semilunar", "D) se descarta: no hay cirugía previa ni cicatriz"],
   fimg=["DG_T49_MIR2026_img4_abdomen.png"], img=["DG_T49_MIR2026_img4_abdomen_anotada.png"])
case(D, T + " caso", "Caso (MIR 2017 #73, reescrita) · Hombre de 35 años con un bulto inguinal derecho sin síntomas. La exploración sugiere una hernia inguinal. Todas son correctas EXCEPTO:",
   ["A) Hay que explorarlo tumbado y de pie", "B) Lo más probable es que sea una hernia indirecta", "C) Es obligatoria una ecografía para confirmar el diagnóstico", "D) Si se opera, se hará una reparación sin tensión con malla"],
   "C) La ECOGRAFÍA NO es obligatoria: el diagnóstico es CLÍNICO.",
   ["A) es cierta: así se ve si sale y si entra", "B) es cierta: la indirecta es la más frecuente", "D) es cierta: por ejemplo, Lichtenstein"])
save('/home/claude/mir-estudio/bloques/2026-12-18/cards_DG_T49_B2.json'); print(len(cards))
