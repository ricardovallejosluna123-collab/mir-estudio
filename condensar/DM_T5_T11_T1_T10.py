# -*- coding: utf-8 -*-
# DM T5 (Top 09) Paniculitis, T11 (Top 05) Eccemas, T1 (Top 08) Generalidades y T10 (Top 10) Alopecias · CONDENSADO 14 dic.
from conds import *
import lib2, siglas_dm, json
lib2.AUTO.update(siglas_dm.DM)
lib2.AUTO.update({"PAN": "panarteritis nodosa", "TBC": "tuberculosis", "ANCA": "anticuerpos anticitoplasma de neutrófilo",
  "IgE": "inmunoglobulina E", "BRAF": "proto-oncogén B-Raf (diana de algunos fármacos antitumorales)", "UVA": "radiación ultravioleta A",
  "VHS": "virus del herpes simple", "VVZ": "virus varicela-zóster", "IFD": "inmunofluorescencia directa", "NET": "necrólisis epidérmica tóxica",
  "SPEE": "síndrome de la piel escaldada estafilocócica", "TC": "tomografía computarizada"})
out = {}

def bloque(nombre):
    cards.clear()
    return nombre

# ───────────── T5 PANICULITIS ─────────────
bloque('T5')
D = "MIR::Dermatologia::(Top 09) T5 Paniculitis::Condensado"; T = "DM_T5 condensado_14dic"; TC = T + " caso"
k(D, T, "PANICULITIS: qué es, los 2 ejes de la biopsia y la clasificación (Tabla 2, MIR 10, 16).",
  "Inflamación de la grasa SUBCUTÁNEA · Se clasifica por la biopsia: 1) DÓNDE: SEPTAL o LOBULILLAR 2) ¿hay VASCULITIS? · SEPTAL SIN vasculitis: ERITEMA NODOSO (MIR), necrobiosis lipoídica, esclerodermia crónica · SEPTAL CON: PAN, tromboflebitis migratoria, esclerodermia aguda · LOBULILLAR CON: ERITEMA INDURADO DE BAZIN · LOBULILLAR SIN: el resto (necrosis grasa PANCREÁTICA, histiocítica citofágica…).",
  ["Fallo previo: la septal SIN vasculitis es el ERITEMA NODOSO (Bazin = lobulillar con; PAN = septal con; pancreática = lobulillar sin)"],
  img=["T5_tabla2_clasificacion_paniculitis.png"],
  mnemo="NODOSO: NO vasculitis, DOloroso, Septal · PAN: la «p» de vasos · Bazin (TBC): lobulillar con vasculitis.",
  conc=["Septo: tabique entre los lobulillos de grasa; lobulillo: el racimo de adipocitos"])

k(D, T, "ERITEMA NODOSO: pródromos, lesión, localización (y la cara, MIR), evolución, causas y tratamiento.",
  "Pródromos: FIEBRE, ARTRALGIAS o artritis de grandes articulaciones · Nódulos PROFUNDOS, ROJO BRILLANTE, DOLOROSOS y CALIENTES en la cara ANTERIOR de las PIERNAS, bilaterales y simétricos (puede afectar también la CARA, MIR) · NO se ulceran y curan SIN CICATRIZ; MUJERES JÓVENES; autolimitado en 1-2 meses, recidiva a menudo · Causas: IDIOPÁTICO (lo más frecuente), ESTREPTOCOCO, primoinfección TBC (niños), SARCOIDOSIS (Löfgren), Crohn, Behçet, ANTICONCEPTIVOS · REPOSO + AINE y tratar la causa.",
  ["LÖFGREN = sarcoidosis aguda: eritema nodoso + adenopatías HILIARES bilaterales + fiebre + artralgias",
   "Caso: mujer de 25 años con fiebre, artralgias, nódulos rojos dolorosos en ambas espinillas y adenopatías hiliares → Löfgren, reposo y AINE"],
  img=["T5_fig1_eritema_nodoso.png"],
  mnemo="Löfgren es una FAENA: Fiebre, Artralgias, Eritema Nodoso, Adenopatías hiliares.")

k(D, T, "ERITEMA INDURADO DE BAZIN (MIR) y VASCULITIS NODULAR vs ERITEMA NODOSO (Tabla 1): asociación, histología, clínica y tratamiento.",
  "BAZIN: asociado a TUBERCULOSIS (MANTOUX +) pero SIN bacilos en la lesión (inmunocomplejos) · LOBULILLAR CON VASCULITIS · Cara POSTERIOR de las piernas, CRÓNICO, se ULCERA y deja CICATRIZ, mujer 30-50 años · TUBERCULOSTÁTICOS · VASCULITIS NODULAR: igual que Bazin pero SIN tuberculosis (idiopática) · EN: anterior, agudo, mujer joven, sin cicatriz.",
  ["Fallo previo: mujer de 42 años con nódulos posteriores de meses, algunos ulcerados con cicatriz, Mantoux +, cultivo negativo, lobulillar con vasculitis → TUBERCULOSTÁTICOS (no AINE y reposo, que es el EN)"],
  img=["T5_tabla1_EN_vs_vasculitis_nodular.png"],
  det="Pantorrillas + nódulos que se ulceran y cicatrizan + Mantoux + = Bazin → tuberculostáticos.",
  conc=["Inmunocomplejos: uniones antígeno-anticuerpo que inflaman los vasos"])

kc(D, TC, "Caso (MIR 2018 #198, reescrita) · Hombre de 74 años con pérdida de 5 kg en un mes y astenia. Desde hace 3 semanas, lesiones rojizas en las piernas que a veces drenan un material OLEOSO, dolor abdominal y costal y dolor y rubor en tobillos y rodillas. La biopsia muestra «CÉLULAS FANTASMA» en el tejido subcutáneo. ¿Qué prueba pedirías para el diagnóstico definitivo?",
   ["A) Endoscopia: adenocarcinoma gástrico", "B) TC abdominal: cáncer de páncreas", "C) TC torácico: sarcoidosis (Löfgren)", "D) Cultivo de los nódulos: tuberculosis cutánea"],
   "B) TC ABDOMINAL: CÁNCER DE PÁNCREAS (necrosis grasa pancreática).",
   ["Células fantasma (adipocitos sin núcleo) + necrosis grasa = paniculitis PANCREÁTICA (MIR 18, 198): pancreatitis o cáncer de páncreas; dato analítico típico: LIPASA ALTA",
    "Mecanismo: la lipasa circulante «digiere» la grasa subcutánea (ampliación)",
    "Síndrome constitucional + dolor abdominal → tumor de páncreas",
    "❌ C) Löfgren → eritema nodoso, sin células fantasma ❌ D) TBC → Bazin ❌ A) estómago → acantosis nigricans maligna",
    "Fallo previo: alcohólico con dolor epigástrico y nódulos dolorosos en piernas → lipasa alta y células fantasma (no ANCA, ni Mantoux, ni granulomas)"],
   pista="Células fantasma = páncreas.")

k(D, T, "PANARTERITIS NODOSA cutánea y paniculitis HISTIOCÍTICA CITOFÁGICA: dato clave de cada una.",
  "PAN: vasculitis necrotizante de arterias de pequeño y mediano calibre; NÓDULOS rojo brillante que siguen el TRAYECTO de las ARTERIAS (piernas) y dejan ÚLCERAS; LIVEDO RETICULAR; livedo «EN ESTALLIDO» = PATOGNOMÓNICO; septal CON vasculitis · HISTIOCÍTICA CITOFÁGICA: lobulillar SIN vasculitis con células «EN BOLSA DE JUDÍAS».", [],
  conc=["Livedo reticular: dibujo violáceo en red por mala circulación"])
out['T5'] = (list(cards), '17 Dermatologia::(Top 09) T5 Paniculitis')
faltan5 = check('17 Dermatologia::(Top 09) T5 Paniculitis', 'cards_DM_T5.json')

# ───────────── T11 ECCEMAS (solo el bloque de eccema exógeno sin ver) ─────────────
bloque('T11')
D = "MIR::Dermatologia::(Top 05) T11 Eccemas::Condensado"; T = "DM_T11 condensado_14dic"; TC = T + " caso"
kc(D, TC, "Caso (MIR 2026 #9, reescrita) · Chico de 18 años, en agosto, tras una fiesta de MOJITOS en la piscina al sol, con lesiones LINEALES HIPERPIGMENTADAS en el dorso de los dedos (ver imagen), leve picor, sin dolor ni fármacos. Según tu diagnóstico, ¿qué afirmación es FALSA?",
   ["A) Le preguntarás si exprimió las limas", "B) Evoluciona bien, aunque la hiperpigmentación residual puede durar mucho",
    "C) Prevención: evitar el contacto y, si no se puede, fotoprotección", "D) El mecanismo es una hipersensibilidad tipo IV mediada por linfocitos T"],
   "D) es FALSA: la FITOFOTODERMATOSIS es FOTOTÓXICA, NO inmunológica.",
   ["Lima (o higuera) con PSORALENOS + SOL = daño directo: le pasa a CUALQUIERA expuesto, sin sensibilización previa",
    "Lesiones LINEALES o en GOTAS (por donde chorreó el zumo) que dejan hiperpigmentación",
    "Fitodermatosis = contacto con plantas (irritante) · fitofotodermatosis = planta + luz (fototóxica) · fotoalergia = inmune, con sensibilización (AINE tópicos)"],
   fimg=["T11_caso_fitofotodermatosis_manos.jpg"],
   pista="Mojitos + sol + rayas oscuras en los dedos = fitofotodermatosis (fototóxica).",
   conc=["Psoralenos: sustancias de algunas plantas que sensibilizan la piel a la luz UVA"])

k(D, T, "FOTOTOXICIDAD vs FOTOALERGIA por fármacos: mecanismo, quién la sufre y fármacos típicos (MIR 25, 46).",
  "FOTOTÓXICA: daño DIRECTO del fármaco + luz; NO necesita sensibilización; le pasa a cualquiera con dosis y sol suficientes; parece una QUEMADURA SOLAR (eritema y edema en zonas expuestas) · Fármacos: TIAZIDAS (hidroclorotiazida), TETRACICLINAS, AMIODARONA, VORICONAZOL, inhibidores de BRAF · FOTOALÉRGICA: INMUNE (tipo IV), necesita SENSIBILIZACIÓN previa, solo en algunos (p. ej. AINE tópicos).",
  ["Así lo preguntó el MIR 2025 #46: hombre de 79 años, eritema y edema intensos en los párpados tras una excursión en barco sin protección; toma hidroclorotiazida, amlodipino, atorvastatina y apixabán → HIDROCLOROTIAZIDA"],
  det="Sol + cara y párpados rojos e hinchados + toma una tiazida = fototoxicidad.")

k(D, T, "ECCEMA ALÉRGICO DE CONTACTO por NÍQUEL: dónde sale, mecanismo, prueba diagnóstica y por qué no el prick-test.",
  "Eccema en LÓBULOS DE LAS OREJAS, debajo del BOTÓN DEL PANTALÓN, muñeca del reloj; empeora con la BISUTERÍA · HIPERSENSIBILIDAD TIPO IV (linfocitos T, 24-72 h) · Se confirma con PRUEBAS EPICUTÁNEAS (parches 48 h en la espalda).",
  ["El PRICK-TEST estudia la alergia INMEDIATA (tipo I, IgE), no la de contacto",
   "Caso: mujer de 28 años con eccema en lóbulos y bajo el botón metálico → pruebas epicutáneas, níquel (no prick con látex, IgE total ni biopsia)"])
out['T11'] = (list(cards), '17 Dermatologia::(Top 05) T11 Eccemas')
faltan11 = check('17 Dermatologia::(Top 05) T11 Eccemas', 'cards_DM_T11.json')

# ───────────── T1 GENERALIDADES ─────────────
bloque('T1')
D = "MIR::Dermatologia::(Top 08) T1 Generalidades::Condensado"; T = "DM_T1 condensado_14dic"
k(D, T, "Lesiones MICROSCÓPICAS de la epidermis: qué es cada una y su enfermedad típica (espongiosis, exocitosis, disqueratosis, balonización, acantólisis, infiltrado liquenoide).",
  "ESPONGIOSIS (agua entre células) → ECCEMA · EXOCITOSIS (células inflamatorias que entran en la epidermis) → MICOSIS FUNGOIDE · DISQUERATOSIS (queratinización anómala precoz) → DARIER · BALONIZACIÓN (la célula se hincha como un globo y se rompe) → HERPES (VHS, VVZ) (MIR 21, 4) · ACANTÓLISIS (se sueltan los queratinocitos) → PÉNFIGOS · INFILTRADO LIQUENOIDE (banda de linfocitos en la dermis papilar) → LIQUEN PLANO (MIR).",
  ["Así lo preguntó el MIR 2021 #4 (primera imagen de anatomía patológica): úlceras perianales, IFD NEGATIVA, acantólisis con CÉLULAS GIGANTES MULTINUCLEADAS y queratinocitos balonizados → HERPES SIMPLE (no pénfigo vulgar: tendría IFD positiva)",
   "Así lo preguntó el MIR 2019 #39: un GRANULOMA es un agregado de HISTIOCITOS"],
  mnemo="Globo = herpes · esponja = eccema · «dis» = mala queratina = Darier.")

k(D, T, "Signos de NIKOLSKY, KOEBNER, PATERGIA y AUSPITZ: maniobra y en qué enfermedades sale cada uno.",
  "NIKOLSKY: FROTAR piel sana → se despega la epidermis (pénfigos, NET, SPEE) · KOEBNER: TRAUMATISMO → salen lesiones de la enfermedad en la línea del trauma (psoriasis, liquen plano) · PATERGIA: PINCHAR → pústula a las 24 h (pioderma gangrenoso, Sweet, Behçet) · AUSPITZ: RASPAR la placa → rocío hemorrágico (psoriasis).", [],
  mnemo="Frotas = Nikolsky · golpe = Koebner · pinchas = patergia · raspas = Auspitz.")
out['T1'] = (list(cards), '17 Dermatologia::(Top 08) T1 Generalidades')
faltan1 = check('17 Dermatologia::(Top 08) T1 Generalidades', 'cards_DM_T1.json')

# ───────────── T10 ALOPECIAS ─────────────
bloque('T10')
D = "MIR::Dermatologia::(Top 10) T10 Alopecias::Condensado"; T = "DM_T10 condensado_14dic"
k(D, T, "ALOPECIA AREATA (MIR): las 4 formas según lo que se pierde y cuál tiene peor pronóstico.",
  "EN PLACAS: placas aisladas (la MÁS FRECUENTE) · OFIÁSICA: BANDA en la línea de implantación TEMPOROOCCIPITAL («en serpiente») → PEOR PRONÓSTICO · TOTAL: TODO el cuero cabelludo (se conserva el vello del cuerpo) · UNIVERSAL: cuero cabelludo + TODO el cuerpo.", [],
  mnemo="Ofiásica = ofidio (serpiente) que rodea la nuca.")
out['T10'] = (list(cards), '17 Dermatologia::(Top 10) T10 Alopecias')
faltan10 = check('17 Dermatologia::(Top 10) T10 Alopecias', 'cards_DM_T10.json')
