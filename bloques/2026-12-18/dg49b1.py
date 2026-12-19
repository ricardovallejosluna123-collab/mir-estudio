# -*- coding: utf-8 -*-
# DG T49 B1 (18 dic): hernias, tipos y urgencia
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC": "tomografía computarizada", "TA": "tensión arterial", "EPOC": "enfermedad pulmonar obstructiva crónica"})
D = "MIR::Digestivo::(Top 09) T49 Patologia quirurgica de la pared abdominal::B1 Hernias, tipos y urgencia"
T = "DG_T49 B1"
c2(D, T + " fallada", "HERNIAS: ¿cómo se diagnostican, cuál es el tratamiento de casi todas y POR QUÉ se pone MALLA? ¿Cuál es la excepción? (MIR 24, 136)",
   "DIAGNÓSTICO: CLÍNICO (imagen solo si hay dudas). TRATAMIENTO: CIRUGÍA CON MALLA. POR QUÉ: provoca cicatriz, REFUERZA y evita la RECIDIVA (1,5 % con malla, 12 % sin ella). EXCEPCIÓN: UMBILICAL < 1 CM.",
   ["Hernia = orificio + saco", "Favorecen: obesidad, tos crónica, estreñimiento, próstata, edad, tabaco"])
c2(D, T + " fallada", "¿DÓNDE sale cada hernia? EPIGÁSTRICA, UMBILICAL, SPIEGEL, INGUINAL, CRURAL, OBTURATRIZ, PETIT y GRYNFELT.",
   "EPIGÁSTRICA: línea media, POR ENCIMA del ombligo. SPIEGEL: LÍNEA SEMILUNAR (borde lateral del recto). INGUINAL: por ENCIMA del ligamento inguinal. CRURAL: por DEBAJO. OBTURATRIZ: profunda. PETIT Y GRYNFELT: por DETRÁS (lumbar).",
   [], img=["DG_T49_mapa_hernias.png"])
c2(D, T + " fallada", "FRECUENCIA de las hernias: ¿cuál es la 1.ª, la 2.ª y la 2.ª de las primarias? ¿Cuál es la más frecuente EN LA MUJER y cuál la que más se COMPLICA? (MIR 19, 75)",
   "1.ª: INGUINAL (90 %). 2.ª: EVENTRACIÓN. 2.ª DE LAS PRIMARIAS: UMBILICAL. EN LA MUJER: también la INGUINAL. MÁS SE COMPLICA: la CRURAL.",
   ["Primaria = sale sin cirugía previa", "Las crurales son ≈ 3 % de las hernias de la ingle"],
   trampa="«Más típica de la mujer que del hombre» (crural) NO es «la más frecuente en la mujer» (inguinal).", pista="¿Frecuencia? Inguinal. ¿Complicación? Crural.")
c2(D, T + " fallada", "¿Qué contiene la hernia de LITTRÉ y qué contiene la de RICHTER? ¿Por qué engaña la de Richter?",
   "LITTRÉ: un DIVERTÍCULO DE MECKEL. RICHTER: solo el BORDE ANTIMESENTÉRICO del intestino (un pellizco de la pared). ENGAÑA: la luz sigue abierta y puede ESTRANGULARSE SIN OBSTRUCCIÓN.",
   [], mnemo="Littré = «little» Meckel. Richter = pellizco del borde.", recuerda="divertículo de Meckel = bolsita congénita del íleon; borde antimesentérico = el contrario al que lleva los vasos.")
c2(D, T + " fallada", "HERNIA NO COMPLICADA, INCARCERADA y ESTRANGULADA: ¿cómo se distingue cada una y qué haces? ¿A partir de cuántas horas se estrangula? (MIR 26, 98; 13, 48; 12, 43)",
   "NO COMPLICADA: blanda, ENTRA → cirugía PROGRAMADA. INCARCERADA: NO ENTRA, dura y dolorosa, con sangre → ANALGESIA + INTENTAR REDUCIR; si no entra, URGENTE. ESTRANGULADA: NO ENTRA y SIN SANGRE (≈ 6 HORAS) → cirugía URGENTE siempre.",
   ["Señales de estrangulación: más dolor, PIEL ROJA, FIEBRE, peritonismo, analítica muy alterada", "La CRURAL incarcerada no se intenta reducir"], img=["DG_T49_flujo_urgencia_hernia.png"], trampa="Una estrangulada nunca se reduce: meterías intestino muerto.")
c2(D, T + " fallada", "Hernia INCOERCIBLE o con «PÉRDIDA DE DERECHO A DOMICILIO»: ¿qué significa y es una hernia complicada?",
   "ENTRA, PERO VUELVE A SALIR: el contenido ya no cabe en el abdomen. NO es complicada.",
   ["Suele ser una hernia de muchos años, grande y blanda", "Los dos términos son sinónimos", "Puede complicarse después, como cualquiera"])
c2(D, T, "EVISCERACIÓN y EVENTRACIÓN: ¿cuándo aparece cada una, cómo se presenta y cómo de urgente es? (MIR 24, 15)",
   "EVISCERACIÓN: 3-5 DÍAS; apósito con «AGUA DE LAVAR CARNE», se ve el intestino; cirugía URGENTE. EVENTRACIÓN: MESES O AÑOS; bulto en la CICATRIZ con piel cerrada; cirugía PROGRAMADA.",
   ["Evisceración: la piel aún no ha cicatrizado; cubrir con gasas húmedas y a quirófano", "Eventración: puede complicarse y dar obstrucción"], img=["DG_T49_tabla1_evisceracion_eventracion.png"], mnemo="eVISceración = se VE la VÍScera.")
c2(D, T, "Detección rápida · HERNIA OBTURATRIZ: ¿en quién aparece, qué dolor es típico y por qué se diagnostica tarde?",
   "MUJER ANCIANA y delgada. DOLOR: CARA INTERNA DEL MUSLO hasta la RODILLA (nervio obturador). TARDE: es profunda y NO SE PALPA; debuta como OBSTRUCCIÓN.", [],
   pista="Anciana + obstrucción sin cirugías + dolor hasta la rodilla.")
case(D, T + " caso", "Caso (MIR 2024 #15, reescrita) · Mujer de 63 años, obesa, fumadora, con EPOC. Operada del páncreas por el abdomen hace 2 años. Dolor, distensión, vómitos y estreñimiento. Leucocitosis. TC en la imagen. ¿Diagnóstico más probable?",
   ["A) Neoplasia de colon", "B) Eventración abdominal", "C) Perforación de víscera hueca", "D) Isquemia mesentérica"],
   "B) EVENTRACIÓN que obstruye el intestino.",
   ["Cómo leer la imagen: asas de intestino FUERA de la pared, bajo la piel, saliendo por un AGUJERO en la línea media", "A) se descarta: el colon no está dilatado ni se ve masa", "C) se descarta: no hay aire libre", "D) se descarta: el dolor sería desproporcionado a la exploración"],
   fimg=["DG_T49_MIR2024_img15_TC.png"], img=["DG_T49_MIR2024_img15_TC_anotada.png"], pista="Obstrucción + cirugía previa: busca el agujero en la pared.")
case(D, T + " caso fallada", "Caso (MIR 2024 #136, reescrita) · Hombre de 50 años con un bulto inguinal que apareció hace un mes tras un esfuerzo. Sale con Valsalva y se reduce con facilidad. ¿Tratamiento adecuado?",
   ["A) Reparar el defecto con una prótesis (malla) para evitar tensión", "B) Extirpar la tumoración y analizarla", "C) Cerrar el orificio solo con puntos, porque es joven", "D) Pedir una TC y, si se confirma, usar una faja"],
   "A) REPARACIÓN CON MALLA.",
   ["Paso a paso: sale con la fuerza y entra = hernia REDUCTIBLE → diagnóstico CLÍNICO → cirugía programada con malla", "D) se descarta (tu duda): la TC sobra y la faja NO cura", "C) se descarta: sin malla recidiva más, también en jóvenes", "B) se descarta: un tumor no entra y sale"])
case(D, T + " caso", "Caso · Varón de 60 años con hernia inguinal conocida. Desde hace 2 horas está dura, dolorosa y no entra. Afebril, TA 135/80 mmHg, piel normal, abdomen blando, analítica normal. ¿Qué haces primero?",
   ["A) Analgesia e intentar reducirla; si entra, cirugía programada", "B) Cirugía urgente con resección intestinal", "C) Alta con faja y revisión en un mes", "D) Ecografía y esperar 12 horas de evolución"],
   "A) INTENTAR REDUCIRLA: está INCARCERADA, sin datos de estrangulación.",
   ["B) se descarta: no hay piel roja, fiebre ni analítica alterada", "C) se descarta: sigue atrapada", "D) se descarta: a partir de ≈ 6 horas se estrangula"])
save('/home/claude/mir-estudio/bloques/2026-12-18/cards_DG_T49_B1.json'); print(len(cards))
