# -*- coding: utf-8 -*-
# DG T12 B2 (20 dic): hepatocarcinoma, riesgo, cribado y diagnóstico. 7 activas + «reserva»
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC": "tomografía computarizada", "RM": "resonancia magnética", "CHC": "carcinoma hepatocelular o hepatocarcinoma", "VHB": "virus de la hepatitis B", "VHC": "virus de la hepatitis C", "AFP": "alfafetoproteína (normal < 10 ng/ml)", "MASLD": "hígado graso metabólico", "LI-RADS": "puntuación de 1 a 5 del riesgo de que un nódulo hepático sea un hepatocarcinoma", "VIH": "virus de la inmunodeficiencia humana", "Child": "nota de la función del hígado: A buena, C mala"})
D = "MIR::Digestivo::(Top 10) T12 Abscesos y tumores hepaticos::B2 Hepatocarcinoma, cribado y diagnostico"
T = "DG_T12 B2"; R = T + " reserva"
c2(D, T + " fallada", "HEPATOCARCINOMA, factores de riesgo: ¿qué 2 enfermedades lo causan SIN CIRROSIS, qué hepatopatía da MÁS riesgo y qué 2 dan POCO? ¿Cuál es la causa en OCCIDENTE y cuál en ÁFRICA Y ASIA, y por qué?",
   "SIN CIRROSIS: VHB e HÍGADO GRASO METABÓLICO. MÁS RIESGO: HEMOCROMATOSIS (45 %). POCO RIESGO: HEPATITIS AUTOINMUNE y WILSON. OCCIDENTE: VHC. ÁFRICA SUBSAHARIANA Y ASIA: VHB.",
   ["Por qué allí: el VHB pasa de MADRE A HIJO y así se cronifica el 90 % (en el adulto, el 10 %)", "Tu fallo: el VHB es el que más lo da SIN cirrosis; la que más riesgo tiene de todas es la HEMOCROMATOSIS, casi siempre ya con cirrosis", "El 90 % de los CHC nace sobre una cirrosis de cualquier causa", "Otros: AFLATOXINA B1 (hongo Aspergillus, daña el p53), CLORURO DE VINILO, coinfección por VIH, obesidad y diabetes; el café protege"],
   recuerda="hemocromatosis = exceso de hierro; Wilson = exceso de cobre.")
c2(D, T + " fallada repe", "FLUJOGRAMA · Aparece un NÓDULO en un hígado CIRRÓTICO: ¿qué haces si mide < 1 CM y si mide > 1 CM? ¿Cuándo es CHC SIN BIOPSIA, cuándo se BIOPSIA y cuál es el PASO SIGUIENTE al diagnóstico? (MIR 17, 78; 22, 137)",
   "< 1 CM: repetir la ECOGRAFÍA en 3-4 MESES. > 1 CM: TC o RM con contraste. SIN BIOPSIA: CIRROSIS + BRILLA en arterial y se LAVA en venosa. BIOPSIA: TC y RM dudosas, o hígado SIN CIRROSIS siempre. PASO SIGUIENTE: ESTUDIO DE EXTENSIÓN (TC de tórax).",
   ["Si la 1.ª prueba es dudosa: se hace la otra (TC o RM)", "Nódulo < 1 cm estable 12 meses: vuelve al cribado normal; si crece: algoritmo", "MIR 2017 #78: en el cirrótico el diagnóstico puede hacerse SOLO con técnicas de imagen dinámicas; una AFP alta NO basta", "MIR 2022 #137: cirrótico con nódulo de 1,5 cm típico y AFP normal → estudio de extensión, no biopsia"],
   img=["DG_T12_fig3_algoritmo_diagnostico_CHC.png"], mnemo="6-1-B: ecografía cada 6 meses, desde 1 cm TC o RM, Biopsia si hay duda o no hay cirrosis.")
case(D, T + " caso fallada", "Caso (MIR 2024 #130, reescrita) · En comparación con la hepatitis C o el alcohol, ¿qué caracteriza al HEPATOCARCINOMA del paciente con HÍGADO GRASO METABÓLICO (MASLD)?",
   ["A) Aparece en personas más jóvenes", "B) Su incidencia anual acumulada es mayor que la de la hepatitis C", "C) Aparece con más frecuencia en fases previas a la cirrosis", "D) Es el que más se beneficia de la detección precoz"],
   "C) Sale en FASES PREVIAS A LA CIRROSIS (hasta el 50 % de los casos).",
   ["A) se descarta: suele ser gente MAYOR, con obesidad y diabetes", "B) se descarta (tu respuesta): por paciente y año, el riesgo con la hepatitis C es MAYOR; lo que aumenta es el número de personas con hígado graso", "D) se descarta: al no tener cirrosis no entran en el cribado y se diagnostican más TARDE"],
   pista="Hepatocarcinoma sin cirrosis = VHB o hígado graso.")
case(D, T + " caso fallada repaso_imagen", "Caso · Mujer de 66 años con cirrosis por VHC. En el cribado aparece un nódulo de 2,8 cm en el lóbulo derecho. TC en la imagen: fase arterial (A) y fase venosa (B). AFP 9 ng/ml (normal < 10). ¿Interpretación correcta?",
   ["A) Hepatocarcinoma: capta en la arterial y se lava en la venosa. No necesita biopsia", "B) Hemangioma: capta en la arterial y se rellena en la venosa. No necesita seguimiento", "C) Indeterminado: la AFP normal obliga a biopsiar", "D) Metástasis: es hipodensa en las dos fases"],
   "A) HEPATOCARCINOMA: brilla en arterial, se lava en venosa y hay CIRROSIS.",
   ["Cómo leer la imagen: en A la mancha es más CLARA que el hígado; en B, en el mismo sitio, es más OSCURA", "Por qué: el tumor vive de la ARTERIA, se llena y se vacía primero", "B) se descarta (tu respuesta): el hemangioma en la fase venosa se ve BLANCO (se rellena); aquí se ve OSCURO", "C) se descarta: la AFP no sirve para diagnosticar", "D) se descarta: en A no está oscura, está clara"],
   fimg=["DG_T12_fig2_CHC_TC_arterial_venosa.png"], img=["DG_T12_fig2_CHC_anotada.png", "DG_T12_esquema_lavado_CHC.png"], pista="Al final: OSCURO = hepatocarcinoma; BLANCO = hemangioma.")
case(D, T + " caso fallada", "Caso · Varón de 59 años con cirrosis por alcohol, Child-Pugh A. En la ecografía de cribado se ve un nódulo nuevo de 7 MM. Hace 6 meses no estaba. ¿Qué haces?",
   ["A) RM con contraste de inmediato, porque es una lesión nueva", "B) Biopsia con aguja fina guiada por ecografía", "C) Repetir la ecografía en 3-4 meses", "D) Seguir con la ecografía habitual, en 6 meses"],
   "C) REPETIR LA ECOGRAFÍA EN 3-4 MESES, porque mide < 1 CM.",
   ["Paso a paso: cirrótico con nódulo → ¿cuánto mide? 7 mm → por debajo de 1 cm, control más cercano", "A) se descarta (tu respuesta): por debajo de 1 cm la RM no caracteriza bien la lesión; se pide desde 1 cm", "B) se descarta: demasiado pequeño para pincharlo con fiabilidad", "D) se descarta: 6 meses es mucho; se ADELANTA a 3-4"])
case(D, T + " caso fallada", "Caso · Varón de 61 años con obesidad y diabetes. Hígado graso, pero SIN CIRROSIS (elastografía y biopsia previas). Lesión hepática de 4 cm que capta en la fase arterial y se lava en la venosa, en TC y en RM. ¿Siguiente paso para el diagnóstico?",
   ["A) Ninguno: la imagen es típica y ya es diagnóstica", "B) Medir la AFP y, si está alta, confirmarlo", "C) Repetir la imagen en 3 meses", "D) Biopsia de la lesión"],
   "D) BIOPSIA: sin cirrosis, la imagen típica NO basta.",
   ["Por qué: la imagen es fiable en el cirrótico porque casi todo lo que brilla y se lava es CHC; sin cirrosis, otros tumores pueden imitarla", "A) se descarta (tu respuesta): valdría si tuviera CIRROSIS", "B) se descarta: la AFP no diagnostica", "C) se descarta: 4 cm no se vigilan"],
   pista="Busca primero la palabra CIRROSIS en el enunciado: si no está, biopsia.")
case(D, T + " caso fallada", "Caso · ¿En cuál de estos pacientes NO está indicado el CRIBADO del hepatocarcinoma con ecografía cada 6 meses?",
   ["A) Varón de 74 años, cirrosis Child-Pugh C, no candidato a trasplante por una cardiopatía grave", "B) Mujer de 48 años, cirrosis Child-Pugh A por hepatitis C ya curada", "C) Varón de 41 años de Senegal con hepatitis B crónica y sin cirrosis", "D) Varón de 57 años, cirrosis Child-Pugh C, en lista de trasplante"],
   "A) CHILD C NO CANDIDATO A TRASPLANTE.",
   ["Por qué: aunque le encuentres el tumor, no podrías tratarlo", "B) sí se criba (tu respuesta): curar el virus no quita la CIRROSIS, y la cirrosis es el riesgo", "C) sí se criba: hepatitis B + origen AFRICANO (o asiático, o antecedentes familiares), aun sin cirrosis", "D) sí se criba: está en lista y encontrar el tumor cambia el plan"],
   pista="Cribar solo si puedes tratar lo que encuentres.")
# ---- RESERVA
c2(D, R, "CRIBADO del hepatocarcinoma: prueba, frecuencia y a quién. ¿Para qué NO sirve la AFP y para qué 2 cosas SÍ?",
   "PRUEBA: ECOGRAFÍA cada 6 MESES, nada más. A QUIÉN: todo CIRRÓTICO, menos el Child C NO trasplantable, y VHB crónica AFRICANA, ASIÁTICA o con FAMILIARES. AFP NO: ni cribado ni diagnóstico. AFP SÍ: SEGUIMIENTO (recidiva) y PRONÓSTICO.",
   ["Solo el 10 % de los CHC precoces elevan la AFP, y sube en otros tumores y en procesos benignos"], img=["DG_T12_recuerda_cribado.png"])
c2(D, R, "Detección rápida · La HUELLA del hepatocarcinoma en TC o RM: qué hace en fase ARTERIAL, qué en fase VENOSA y POR QUÉ. ¿En qué se diferencia del HEMANGIOMA? (MIR 12, 1)",
   "ARTERIAL: BRILLA. VENOSA: se APAGA (LAVADO precoz). POR QUÉ: vive de la ARTERIA, se llena y se vacía primero; el hígado normal vive de la PORTA. HEMANGIOMA: se llena poco a poco por el borde y al final sigue BLANCO.",
   [], img=["DG_T12_esquema_lavado_CHC.png"])
c2(D, R, "HEPATOCARCINOMA, epidemiología y clínica: lugar entre los tumores del hígado, sexo, edad según la causa, por qué está aumentando (MIR 11, 38) y qué síntomas da.",
   "LUGAR: PRIMARIO más frecuente (90 %); en global, ganan las METÁSTASIS. SEXO: VARÓN 2:1. EDAD: 60-70 años con VHC y alcohol, 40-50 con VHB. AUMENTA: por infectados antiguos de VHC, inmigración e HÍGADO GRASO. SÍNTOMAS: hoy casi siempre NINGUNO.",
   ["Con síntomas suele ser tarde: dolor, masa, ASCITIS HEMORRÁGICA", "2.º cáncer más letal, detrás del adenocarcinoma de páncreas", "Bajará por la vacuna del VHB y el cribado"])
c2(D, R, "LI-RADS en un nódulo hepático: ¿qué significan 1, 3 y 5? ¿Qué pruebas son las mejores para tumores de < 2 CM?",
   "LI-RADS 1: BENIGNO. LI-RADS 3: INDETERMINADO. LI-RADS 5: CHC casi seguro. TUMORES < 2 CM: RM y TC; la ecografía solo sirve para cribar.",
   [], img=["DG_T12_recuerda_RM_TC.png"])
case(D, R + " caso sorpresa", "Caso (MIR 2022 #137, reescrita) · Varón de 55 años con cirrosis alcohólica, abstinente, sin hipertensión portal. Bilirrubina 0,78 mg/dl (normal 0,3-1,2) y AFP 7 ng/ml (normal < 10). Lesión de 1,5 cm que en la RM capta en arterial y se lava en venosa. ¿Actitud más correcta?",
   ["A) Biopsiar, porque mide menos de 2 cm y la AFP es normal", "B) Repetir la ecografía en 3 meses", "C) Incluirlo ya en lista de trasplante", "D) Solicitar un estudio de extensión"],
   "D) ESTUDIO DE EXTENSIÓN (TC de tórax).",
   ["Cirrosis + huella típica = CHC ya diagnosticado; antes de tratar se buscan metástasis", "A) se descarta: con cirrosis e imagen típica no hace falta biopsia", "B) se descarta: eso es para < 1 cm", "C) se descarta: primero se estadifica"])
case(D, R + " caso sorpresa dudosa", "Caso (MIR 2017 #78, reescrita) · Sobre el diagnóstico del HEPATOCARCINOMA, señala la correcta:",
   ["A) El estudio histológico es obligatorio siempre", "B) En el cirrótico puede hacerse solo con técnicas de imagen dinámicas", "C) En el cirrótico basta la sospecha clínica con una AFP alta", "D) La arteriografía es la única técnica que demuestra bien la captación arterial"],
   "B) En el CIRRÓTICO, TC o RM dinámicas bastan.",
   ["A) se descarta: solo si la imagen es dudosa o no hay cirrosis", "C) se descarta (tu duda): la AFP no diagnostica; sube en otros tumores y en procesos benignos", "D) se descarta: lo demuestran la TC y la RM"])
save('/home/claude/mir-estudio/bloques/2026-12-20/cards_DG_T12_B2.json')
import re,os
a=[c for c in cards if 'reserva' not in c[2]];print(len(cards),'total',len(a),'activas')
im=set(re.findall(r'src="([^"]+)"',' '.join(c[0]+c[1] for c in cards)));print('faltan',[i for i in im if not os.path.exists('/home/claude/mir-estudio/media/'+i)])
