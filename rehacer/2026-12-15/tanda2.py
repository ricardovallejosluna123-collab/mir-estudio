# -*- coding: utf-8 -*-
# Tandas 2-4 (74 de 99): tarjetas con >= 8 fallos de Neumo, Cardio y Nefro, rehechas sobre la MISMA nota (guid)
import sys, json; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
L = json.load(open('/home/claude/mir-estudio/rehacer/2026-12-15/falladas_99.json', encoding='utf-8'))
META = []
lib2.AUTO.update({"TCAR": "tomografía de alta resolución", "LBA": "lavado broncoalveolar", "SDRA": "síndrome de distrés respiratorio agudo", "EPID": "enfermedad pulmonar intersticial difusa",
 "DLCO": "capacidad de difusión del monóxido de carbono", "FVC": "capacidad vital forzada", "FEV1": "volumen espirado en el primer segundo", "IgE": "inmunoglobulina E", "ABPA": "aspergilosis broncopulmonar alérgica",
 "TA": "tensión arterial", "IAM": "infarto agudo de miocardio", "TC": "tomografía computarizada", "HTA": "hipertensión arterial", "FA": "fibrilación auricular", "FC": "frecuencia cardiaca", "DM": "diabetes mellitus",
 "IC": "insuficiencia cardiaca", "IECA": "inhibidor de la enzima convertidora de angiotensina", "ARA-II": "antagonista del receptor de angiotensina II", "iSGLT2": "inhibidor del cotransportador sodio-glucosa 2",
 "SHU": "síndrome hemolítico urémico", "PTT": "púrpura trombótica trombocitopénica", "MAT": "microangiopatía trombótica", "GEFS": "glomeruloesclerosis focal y segmentaria", "IF": "inmunofluorescencia", "VHB": "virus de la hepatitis B",
 "EPOC": "enfermedad pulmonar obstructiva crónica", "LAM": "linfangioleiomiomatosis", "RT": "radioterapia", "PaO₂": "presión arterial de oxígeno", "PaCO₂": "presión arterial de CO₂", "VIH": "virus de la inmunodeficiencia humana",
 "SCASEST": "síndrome coronario agudo sin elevación del ST", "hs-Tn": "troponina ultrasensible", "AV": "auriculoventricular", "ATR": "acidosis tubular renal", "BUN": "nitrógeno ureico en sangre", "IR": "insuficiencia renal"})

def r(j, *a, nueva=False, extra='', **k):
    """rehace la nota j de la lista; nueva=True → tarjeta añadida al dividir"""
    x = L[j]; tags = [t for t in x['tags'] if t not in ('leech', 'marked')] + ['rehecha_15dic'] + ([extra] if extra else [])
    (case if 'opts' in k else c2)('MIR::' + x['deck'], ' '.join(tags), *a, **{q: v for q, v in k.items() if q != 'opts'}) if 'opts' not in k else case('MIR::' + x['deck'], ' '.join(tags), a[0], k['opts'], a[1], a[2], **{q: v for q, v in k.items() if q != 'opts'})
    META.append('' if nueva else x['guid'])

lib2.AUTO.update({"SCACEST": "síndrome coronario agudo con elevación del ST", "FEVI": "fracción de eyección del ventrículo izquierdo", "ECG": "electrocardiograma", "TV": "taquicardia ventricular", "FV": "fibrilación ventricular", "DAI": "desfibrilador automático implantable",
 "EV": "extrasístoles ventriculares", "DPN": "disnea paroxística nocturna", "VATS": "cirugía torácica videoasistida", "EBUS": "ecobroncoscopia con punción", "PET": "tomografía por emisión de positrones", "QT-RT": "quimiorradioterapia", "EGFR": "receptor del factor de crecimiento epidérmico",
 "PD-L1": "ligando 1 de muerte celular programada", "SBRT": "radioterapia estereotáxica", "FPI": "fibrosis pulmonar idiopática", "NIU": "neumonía intersticial usual", "LDH": "lactato deshidrogenasa", "PEEP": "presión positiva al final de la espiración", "ECMO": "oxigenación con membrana extracorpórea",
 "NIIA": "nefritis intersticial inmunoalérgica", "GNRP": "glomerulonefritis rápidamente progresiva", "ANCA": "anticuerpos anticitoplasma de neutrófilo", "MBG": "membrana basal glomerular", "CPK": "creatina fosfoquinasa", "ISRS": "inhibidores selectivos de la recaptación de serotonina",
 "IRSN": "inhibidores de la recaptación de serotonina y noradrenalina", "ISRN": "inhibidor selectivo de la recaptación de noradrenalina", "IMAO": "inhibidores de la monoaminooxidasa", "BZD": "benzodiacepinas", "SCA": "síndrome coronario agudo", "LDL": "colesterol de baja densidad", "QTc": "intervalo QT corregido",
 "SRAA": "sistema renina-angiotensina-aldosterona", "ADH": "hormona antidiurética", "VMNI": "ventilación mecánica no invasiva", "AAS": "ácido acetilsalicílico", "WPW": "Wolff-Parkinson-White", "BRD": "bloqueo de rama derecha", "VD": "ventrículo derecho", "AINE": "antiinflamatorios no esteroideos", "BCNA": "", "CV": "capacidad vital", "CPT": "capacidad pulmonar total", "SPEE": "síndrome de la piel escaldada estafilocócica"})
lib2.AUTO.pop("BCNA")
r(25, "SCACEST ESTABLE que va a angioplastia primaria: ¿qué betabloqueante i.v. se da, cuándo, para qué y en quién NO?",
  "FÁRMACO: METOPROLOL. CUÁNDO: ANTES de la angioplastia. PARA QUÉ: reducir el TAMAÑO DEL INFARTO. NO DAR: insuficiencia cardiaca (Killip III-IV), HIPOTENSIÓN, BRADICARDIA o bloqueo AV.",
  ["Evidencia: METOCARD-CNIC (infarto anterior, Killip ≤ II): infarto menor y FEVI mayor", "EARLY-BAMI: neutro en tamaño, pero menos arritmias malignas"], mnemo="METOprolol = lo METO antes de abrir la arteria.", siglas=[("i.v.", "intravenoso")])
r(26, "ECG con DESCENSO DIFUSO del ST y ASCENSO en aVR (± V1) en un paciente coronario. ¿Qué tipo de isquemia es y qué lesión sospechas?",
  "ISQUEMIA: por aumento de la DEMANDA. LESIÓN: TRONCO CORONARIO IZQUIERDO o TRES VASOS.", [], mnemo="«Todo baja y aVR sube» = falta sangre en TODO el corazón = tronco o tres vasos.")
r(27, "Criterios de FRAMINGHAM MAYORES de insuficiencia cardiaca: ¿cuáles son los 4 del lado IZQUIERDO (pulmón)?",
  "CREPITANTES, DISNEA PAROXÍSTICA NOCTURNA, EDAMA AGUDO DE PULMÓN y TERCER RUIDO (R3).".replace('EDAMA', 'EDEMA'),
  ["Otro criterio mayor: CARDIOMEGALIA"], mnemo="Izquierdo = PULMÓN: crepita, despierta, encharca y galopa.")
r(27, "Criterios de FRAMINGHAM MAYORES de insuficiencia cardiaca: ¿cuáles son los 3 del lado DERECHO (cuello y venas)?",
  "INGURGITACIÓN YUGULAR, REFLUJO HEPATOYUGULAR y PRESIÓN VENOSA > 16 cmH₂O.", [], mnemo="Derecho = VENAS: se ven, se llenan al apretar el hígado y se miden.", nueva=True)
r(28, "Paciente con palpitaciones, FEVI baja sin otra cardiopatía y un Holter con 14 % de extrasístoles ventriculares. ¿Qué complicación tiene y cómo se trata?",
  "COMPLICACIÓN: TAQUIMIOCARDIOPATÍA, REVERSIBLE. TRATAMIENTO: ABLACIÓN del foco (o antiarrítmico si no es posible).",
  ["Alta densidad: > 10 % DE LOS LATIDOS, unas 10.000 EV al día"], mnemo="«10-10»: > 10 % o 10.000 al día → corazón CANSADO, no enfermo.", trampa="No poner DAI: al quitar las extrasístoles, el corazón se recupera.")
r(29, "Taquicardia ventricular MONOMORFA: ¿qué haces si está INESTABLE, ESTABLE con infarto agudo y ESTABLE sin infarto?",
  "INESTABLE: CARDIOVERSIÓN ELÉCTRICA sincronizada (sin pulso: desfibrilar y RCP). ESTABLE CON INFARTO: AMIODARONA o LIDOCAÍNA. ESTABLE SIN INFARTO: PROCAINAMIDA (2.ª opción, amiodarona).",
  ["Procainamida: bloquea Na⁺ y K⁺, frena el circuito de la cicatriz", "Lidocaína: bloquea el Na⁺ en el tejido isquémico", "Evitar recurrencias: amiodarona, ablación, DAI"], mnemo="Infarto → AmiodaronA o LidocaínA. Cicatriz → Procainamida.", siglas=[("RCP", "reanimación cardiopulmonar")])
r(30, "Cáncer de pulmón no microcítico estadio II operado, con quimioterapia adyuvante, SIN mutaciones guía y PD-L1 del 30 %. ¿Qué se añade y cuánto tiempo?",
  "INMUNOTERAPIA ADYUVANTE 1 AÑO: PEMBROLIZUMAB, con cualquier PD-L1.",
  ["Atezolizumab: PD-L1 ≥ 1 % (agencia de EE. UU.) o ≥ 50 % (agencia europea)", "Si tuviera EGFR o ALK: su inhibidor específico, no inmunoterapia"], mnemo="PEMBRO vale para TODOS.")
r(31, "Hay 4 cuadros llamados «enfisema» que NO destruyen el alvéolo, solo hiperinsuflan. ¿Cuáles son?",
  "1) LOBAR CONGÉNITO (lóbulo superior izquierdo) 2) COMPENSADOR (pulmón contralateral) 3) UNILATERAL o de McLEOD-SWYER-JAMES 4) VALVULAR (oclusión bronquial)",
  ["Enfisema verdadero = DESTRUCCIÓN de la pared alveolar"], mnemo="C-C-M-V: Congénito, Compensador, McLeod, Valvular.")
r(32, "EPOC que agudiza pese a TRIPLE TERAPIA, con BRONQUITIS CRÓNICA y 400 eosinófilos/µl. ¿Qué biológico añades? ¿Y si NO tuviera bronquitis crónica?",
  "CON bronquitis crónica: DUPILUMAB (anti-IL-4 e IL-13). SIN bronquitis crónica: MEPOLIZUMAB (anti-IL-5).",
  ["Requisito: eosinófilos ≥ 300/µl", "Triple terapia = LABA + LAMA + corticoide inhalado"], mnemo="DUpilumab = DOs citocinas y DOs requisitos.")
r(33, "Enfermedades intersticiales: ¿qué patrón dan en la espirometría, cómo está la DLCO y cuál es la EXCEPCIÓN?",
  "PATRÓN: RESTRICTIVO (FVC y CPT bajas, FEV1/FVC normal o alto). DLCO: BAJA en todas. EXCEPCIÓN: HEMORRAGIA ALVEOLAR, DLCO normal o ALTA.",
  ["Por qué (ampliación): la sangre del alvéolo capta el monóxido de carbono"])
r(34, "Lavado broncoalveolar en la FIBROSIS PULMONAR IDIOPÁTICA: ¿qué células aumentan y qué significa que aparezcan LINFOCITOS?",
  "AUMENTAN: NEUTRÓFILOS y EOSINÓFILOS, con macrófagos activados. LINFOCITOS: raros; indican MEJOR PRONÓSTICO (MIR).", [], mnemo="Linfocitos = Luz: mejor pronóstico.")
r(35, "Neumonitis intersticial NO ESPECÍFICA: ¿qué se ve en la TCAR y en qué se diferencia de la fibrosis pulmonar idiopática?",
  "TCAR: VIDRIO DESLUSTRADO + FIBROSIS, con bronquiolectasias. DIFERENCIA: PANAL ESCASO; en la fibrosis idiopática el panal manda.", ["Es una mezcla entre NIU y la descamativa"])
r(36, "Mujer de 30 años con fiebre, dolor de tobillos, nódulos rojos dolorosos en las piernas y adenopatías hiliares bilaterales. ¿Síndrome, enfermedad, pronóstico y tratamiento?",
  "SÍNDROME: LÖFGREN. ENFERMEDAD: SARCOIDOSIS aguda. PRONÓSTICO: BUENO, se resuelve solo. TRATAMIENTO: solo AINE.", [], mnemo="FAENA: Fiebre, Artritis, Eritema Nodoso, Adenopatías.")
r(37, "HISTIOCITOSIS X: ¿qué célula buscas en el lavado y en qué %, qué 2 marcadores tiene y qué se ve al microscopio electrónico?",
  "CÉLULA: LANGERHANS > 5 %. MARCADORES: CD1 y S-100. MICROSCOPIO ELECTRÓNICO: GRÁNULOS DE BIRBECK.",
  ["Diagnóstico: TCAR + biopsia transbronquial; pulmón abierto si hay duda"], mnemo="«LangerhanS 100 %»: S-100, CD1 y raquetas de Birbeck.")
r(38, "EOSINOFILURIA: ¿cuáles son sus 3 causas para el MIR y cuál la distingue el COMPLEMENTO?",
  "1) ATEROEMBOLIA de colesterol: complemento BAJO 2) CHURG-STRAUSS 3) NEFRITIS INMUNOALÉRGICA (NIIA): complemento NORMAL",
  ["Así lo preguntó el MIR 2017 #136: eosinofiluria + complemento normal"], mnemo="ACN: Ateroembolia, Churg-Strauss, NIIA.", det="Eosinofiluria + complemento normal = NIIA.")
r(39, "FUROSEMIDA en la insuficiencia cardiaca: ¿qué mejora y qué NO mejora?",
  "MEJORA: SÍNTOMAS congestivos y HOSPITALIZACIONES. NO MEJORA: la SUPERVIVENCIA.",
  ["Bloquea el cotransportador Na⁺-K⁺-2Cl⁻ del asa de Henle → baja la precarga", "Riesgos: HIPOPOTASEMIA; en exceso, hipotensión y bajo gasto"], mnemo="Furosemida: vives MEJOR, no MÁS.")
r(40, "Reserva coronaria: CFR, IMR y MFR. ¿Cuáles necesitan CATETERISMO y cuál se hace por IMAGEN?",
  "CATETERISMO (invasivas): CFR e IMR. IMAGEN (no invasiva): MFR, con PET-TC, resonancia o eco con contraste.",
  ["MFR = aumento de la perfusión con vasodilatación máxima"], mnemo="C = Coronario = Catéter. MFR = Miocardio por imagen.", siglas=[("CFR", "reserva de flujo coronario"), ("IMR", "índice de resistencia microvascular"), ("MFR", "reserva miocárdica de flujo")])
r(41, "BETABLOQUEANTES en cardiopatía isquémica: ¿en qué 6 situaciones se EVITAN? ¿La fibrilación auricular es una de ellas?",
  "SE EVITAN: ANGINA VASOESPÁSTICA, insuficiencia cardiaca AGUDA, SHOCK, HIPOTENSIÓN, BRADICARDIA y BLOQUEO AV. FIBRILACIÓN AURICULAR: NO los contraindica, se usan para frenarla.",
  ["Se usan: angina crónica (1.ª elección), tras un SCA (obligatorio si FEVI ≤ 40 %), metoprolol en SCACEST estable, extrasístoles ventriculares"], mnemo="Espasmo, o corazón que ya va LENTO o FLOJO → no.")
r(42, "Tras un infarto con colesterol NORMAL, ¿por qué se da estatina, qué LDL buscas y qué añades si no llegas?",
  "POR QUÉ: ESTABILIZA LA PLACA y es ANTIINFLAMATORIA. OBJETIVO: LDL < 55 MG/DL. SI NO LLEGA: EZETIMIBA → ÁCIDO BEMPEDOICO y/o inhibidor de PCSK9.", [])
r(43, "ERGOMETRÍA: ¿qué 3 cifras la hacen CONCLUYENTE?",
  "1) 85 % de la frecuencia cardiaca máxima teórica 2) > 8 METS 3) DOBLE PRODUCTO > 20.000 (frecuencia máxima × tensión máxima)", [], mnemo="85 - 8 - 20.", siglas=[("METS", "unidades de consumo de oxígeno")])
r(44, "Insuficiencia cardiaca: ¿qué 3 estímulos activan el SISTEMA RENINA-ANGIOTENSINA y cuál es la cadena hasta la angiotensina II?",
  "ESTÍMULOS: SIMPÁTICO, MENOS PERFUSIÓN RENAL y SODIO BAJO. CADENA: RENINA (riñón) → angiotensina I → ECA (pulmón) → ANGIOTENSINA II.", [], siglas=[("ECA", "enzima convertidora de angiotensina")])
r(44, "Insuficiencia cardiaca: ¿qué hacen la ANGIOTENSINA II, la ALDOSTERONA y la ADH?",
  "ANGIOTENSINA II: VASOCONSTRICCIÓN, hipertrofia, sed y más simpático. ALDOSTERONA: retiene SODIO y produce FIBROSIS. ADH: retiene AGUA.",
  ["La ADH también sube por osmolaridad alta (MIR 18)", "La aldosterona se elimina peor: su metabolismo hepático está alterado"], mnemo="AldoSterona = Sal; ADH = H₂O.", nueva=True)
r(45, "Varón con disnea intensa, crepitantes hasta los vértices, saturación 82 % (normal ≥ 95), 32 respiraciones/min (normal 12-20) y TA 150/90. ¿Primera actuación?",
  "D) SENTADO + OXÍGENO o VMNI + FUROSEMIDA i.v. + NITROGLICERINA i.v.: es un EDEMA AGUDO DE PULMÓN.",
  ["VMNI si hay hipoxemia y más de 25 respiraciones/min", "Nitroglicerina solo si la tensión sistólica es > 110", "A) se descarta: tumbarlo empeora; morfina solo si hay ansiedad o dolor severos", "B) se descarta: es una urgencia, no vale la vía oral", "C) se descarta: primero se prueba la VMNI"], opts=["A) Morfina i.v. y tumbarlo", "B) Furosemida oral y alta", "C) Intubar de entrada", "D) Sentado, oxígeno o VMNI, furosemida i.v. y nitroglicerina i.v."])
r(46, "ANTIAGREGANTE en enfermedad arterial: ¿en qué territorio se da AUNQUE NO haya síntomas? ¿Y en miembros inferiores, mesentérica y aneurisma de aorta?",
  "AUNQUE SEA ASINTOMÁTICO: CARÓTIDA o vertebral > 50 %. MIEMBROS INFERIORES y MESENTÉRICA: solo si hay SÍNTOMAS. ANEURISMA DE AORTA: no si es asintomático; valorar si hay ateromatosis severa.",
  ["AAS: inhibe la COX-1 de la plaqueta, irreversible", "Clopidogrel: bloquea el receptor P2Y12 del ADP"], mnemo="La CARÓTIDA es la excepción: protege el cerebro.")
r(47, "Sospecha de DISECCIÓN AÓRTICA, escala ADD-RS: ¿qué 3 grupos evalúa y un ejemplo de cada uno?",
  "RIESGO: Marfan, válvula bicúspide, familiares, aneurisma conocido, manipulación aórtica reciente. DOLOR: torácico compatible. EXPLORACIÓN: ASIMETRÍA DE PULSOS, focalidad neurológica, soplo de insuficiencia aórtica, inestabilidad.",
  ["Valoración inicial: ECG (descartar SCA) y ecocardiograma transtorácico"], mnemo="R-D-E: Riesgo, Dolor, Exploración.")
r(48, "ARTERIOPATÍA PERIFÉRICA: ¿de qué se muere el paciente y de qué 2 factores depende que pierda la pierna?",
  "MUERTE: CARDIOPATÍA ISQUÉMICA, la causa más frecuente. PIERNA: TABACO y DIABETES.",
  ["20 % sufre un evento cardiovascular en los 2 primeros años", "20 % de amputación en diabéticos"], mnemo="La pierna avisa, el CORAZÓN mata.")
r(49, "Taquicardia con ondas P DISTINTAS a las sinusales, pero TODAS IGUALES entre sí, que la ADENOSINA no corta. ¿Cuál es, cómo se trata y en qué se diferencia de la sinusal?",
  "ES: AURICULAR MONOFOCAL. TRATAMIENTO: BETABLOQUEANTE o VERAPAMILO/DILTIAZEM; si recurre, ABLACIÓN. SINUSAL: P normales, inicio y fin GRADUALES; se trata la CAUSA.",
  ["Adenosina: no la corta porque el foco no usa el nodo AV, pero deja ver las P", "Causas de la sinusal: fiebre, dolor, ansiedad, anemia, hipovolemia, hipertiroidismo, embolia pulmonar (FC > 100)"], recuerda="MULTIfocal = 3 o más formas distintas de P, típica de la EPOC descompensada.")
r(50, "Niño con síncope al hacer EJERCICIO, corazón normal y ECG basal NORMAL. En la ergometría aparece TV BIDIRECCIONAL. ¿Diagnóstico?",
  "TAQUICARDIA VENTRICULAR POLIMÓRFICA CATECOLAMINÉRGICA.",
  ["TV bidireccional: QRS de dos formas que se alternan latido a latido", "La desencadena el ejercicio o la emoción", "Se diagnostica con esa arritmia en la prueba de esfuerzo o con una mutación patogénica"], det="Ejercicio + ECG basal normal + TV bidireccional.")
r(51, "Niño con SORDERA neurosensorial congénita y QTc de 520 ms (normal < 440-460). ¿Qué síndrome es, cómo se hereda y cómo se trata?",
  "SÍNDROME: JERVELL y LANGE-NIELSEN. HERENCIA: RECESIVA (KCNQ1). TRATAMIENTO: BETABLOQUEANTE; DAI si hay síncope pese al fármaco.",
  ["Evitar fármacos que alargan el QT", "Romano-Ward: QT largo SIN sordera"], mnemo="Jervell = Jarra ROTA del oído: sordo, y recesivo.")
r(52, "ECG con ONDA ÉPSILON, T negativas en V1-V3 y QRS > 110 ms en V1-V3. ¿Qué enfermedad es y qué refleja la onda épsilon?",
  "ENFERMEDAD: MIOCARDIOPATÍA ARRITMOGÉNICA del ventrículo derecho. ONDA ÉPSILON: despolarización TARDÍA del VD fibroadiposo.",
  ["También imagen de BRD (rSR' en V1)", "En la imagen: la épsilon es la muesca tras el QRS, señalada con flechas"], img=["t6_fig17_MCAVD.png"], mnemo="Épsilon = la última «e» del latido: el VD llega tarde.")
r(53, "ECG con PR CORTO y ONDA DELTA en un paciente ASINTOMÁTICO. ¿Qué es, cuándo se llama síndrome de WPW y qué fármacos son peligrosos si entra en fibrilación auricular?",
  "ES: PATRÓN DE PREEXCITACIÓN. SÍNDROME DE WPW: si además tiene TAQUICARDIAS. PELIGROSOS: los que frenan el nodo AV: VERAPAMILO, DIGOXINA, BETABLOQUEANTES, ADENOSINA.",
  ["PR < 120 ms: el impulso se salta el nodo AV por una vía accesoria", "Por qué peligran: empujan el impulso por la vía accesoria → FV"], det="PR corto + onda delta = preexcitación.")
r(54, "ECG con QRS anchos cuya amplitud CRECE Y DECRECE en «husos» alrededor de la línea de base. ¿Qué arritmia es, qué intervalo está alterado y en qué puede acabar?",
  "ARRITMIA: TORSADES DE POINTES, TV polimórfica. INTERVALO: QT LARGO. PUEDE ACABAR: en FIBRILACIÓN VENTRICULAR, o ceder sola.",
  ["Empieza tras una secuencia corto-largo-corto", "En la imagen: mira los husos en V2-V3"], img=["t6_fig15_torsades.png"])
r(55, "Nódulo pulmonar: ¿cuándo vas DIRECTO a VATS y cuándo haces antes PUNCIÓN TRANSTORÁCICA guiada por TC?",
  "DIRECTO A VATS: nódulo solitario de ALTO RIESGO (≤ 3 cm, espiculado). PUNCIÓN ANTES: nódulo PERIFÉRICO al que no llega la broncoscopia, para diagnosticar el cáncer.",
  ["VATS también si no se logró tejido con métodos menos invasivos, incluso con PET-TC negativo"], mnemo="Pequeño y con espinas → quirófano. Lejos del bronquio → aguja.")
r(56, "Cáncer de pulmón con mutación KRAS G12C: ¿qué 2 fármacos tiene y en qué línea?",
  "FÁRMACOS: SOTORASIB y ADAGRASIB. LÍNEA: SEGUNDA, NO primera.", ["c-myc puede aparecer tanto en el microcítico como en el no microcítico"], mnemo="«-RASIB» = contra RAS.")
r(57, "Fumador con masa pulmonar e HIPERCALCEMIA con fósforo BAJO. ¿Qué tipo de cáncer de pulmón es y qué sustancia secreta?",
  "TIPO: EPIDERMOIDE. SUSTANCIA: PTHrP, parecida a la PTH.", [], mnemo="ePidermoide = PTH y Pancoast.", siglas=[("PTHrP", "proteína relacionada con la hormona paratiroidea")])
r(58, "Cáncer de pulmón y MEDIASTINO: ¿qué 3 condiciones permiten ir DIRECTO A CIRUGÍA sin muestrearlo? ¿Qué haces primero si falla alguna?",
  "DIRECTO A CIRUGÍA: SIN ADENOPATÍAS (cN0) + PERIFÉRICO + ≤ 3 CM. SI FALLA UNA: EBUS; si es negativo con alta sospecha, MEDIASTINOSCOPIA.",
  ["Si es estadio IV o inoperable: NO se reestadifica"], mnemo="Las tres o nada: limpio, lejos y pequeño.")
r(58, "Cáncer de pulmón: ¿qué técnica usas para ganglios de la VENTANA AORTOPULMONAR y cuál para el mediastino POSTERIOR o INFERIOR?",
  "VENTANA AORTOPULMONAR o paraaórticos (tumor del lóbulo superior izquierdo): MEDIASTINOTOMÍA. POSTERIOR o INFERIOR: EBUS + ECOENDOSCOPIA ESOFÁGICA.", ["VATS solo si todo lo demás es negativo"], nueva=True)
r(59, "Adenocarcinoma PERIFÉRICO de 4 CM, sin adenopatías en TC ni PET. ¿Operas directamente o muestreas antes el mediastino?",
  "MUESTREAR con EBUS (o mediastinoscopia): mide más de 3 CM.", ["La regla para operar directo: periférico + ≤ 3 cm + sin adenopatías; aquí falla el tamaño"], trampa="Que TC y PET sean normales NO basta si mide > 3 cm.")
r(60, "Epidermoide de pulmón IIIB IRRESECABLE que NO progresa tras quimiorradioterapia, EGFR normal y PD-L1 del 40 %. ¿Qué das de consolidación y cuánto tiempo?",
  "DURVALUMAB 1 AÑO.", ["Requisitos: EGFR nativo, PD-L1 ≥ 1 % (agencia europea) y empezar en los 42 días tras la quimiorradioterapia"], mnemo="DURvalumab = para que DURE la respuesta.")
r(61, "Cáncer de pulmón estadio I-II: ¿cuál es la cirugía estándar, cuándo basta la SEGMENTECTOMÍA y qué haces si es INOPERABLE?",
  "ESTÁNDAR: LOBECTOMÍA. SEGMENTECTOMÍA: periférico y ≤ 2 CM (estadio IA). INOPERABLE: SBRT.", ["Mejor mínimamente invasiva: VATS o robótica", "Bilobectomía o neumonectomía según la localización"])
r(62, "DLCO en la EPOC: ¿qué mide, de qué es el mejor parámetro y qué significa si está baja?",
  "MIDE: cuánto gas atraviesa la MEMBRANA alvéolo-capilar. MEJOR PARÁMETRO: GRAVEDAD DEL ENFISEMA. BAJA: PEOR PRONÓSTICO; en la pre-EPOC, más riesgo de desarrollarla.", [])
r(63, "ANTICOLINÉRGICOS inhalados (tiotropio, ipratropio): ¿qué efectos secundarios dan y cuál puede nebulizarse?",
  "EFECTOS: BOCA SECA, MIDRIASIS (riesgo de GLAUCOMA) y TOS. NEBULIZADO: solo el IPRATROPIO.", ["Ampliación: estreñimiento y retención urinaria"], mnemo="Los anticolinérgicos SECAN y DILATAN.")
r(64, "ROFLUMILAST en la EPOC: ¿qué inhibe, es broncodilatador y qué 3 requisitos tiene que cumplir el paciente?",
  "INHIBE: PDE-4, antiinflamatorio. BRONCODILATADOR: NO, aunque mejora el FEV1. REQUISITOS: AGUDIZADOR + FEV1 < 50 % + BRONQUITIS CRÓNICA.", [], siglas=[("PDE-4", "fosfodiesterasa 4")])
r(65, "Derrame pleural, criterios de LIGHT: ¿cuáles son los 3 números y cuántos hacen falta para decir EXUDADO?",
  "BASTA UNO (MIR 22, 206). PROTEÍNAS líquido/suero: > 0,5. LDH líquido/suero: > 0,6. LDH del líquido: > 2/3 del límite superior de la sérica.",
  ["Algunos bajan el tercero a 0,45 para ganar sensibilidad"], mnemo="Los números suben: 0,5 → 0,6 → 0,67.")
r(66, "Insuficiencia cardiaca con FUROSEMIDA y derrame: proteínas líquido/suero 0,55, LDH 0,4 y GRADIENTE DE ALBÚMINA 1,5. ¿Exudado o trasudado?",
  "TRASUDADO: el diurético sube las proteínas y da un FALSO EXUDADO.", ["Gradiente de albúmina (suero − líquido) > 1,2 = trasudado", "La LDH baja también lo apoya"], pista="IC + diurético + «exudado» por poco → mira el gradiente de albúmina.")
r(67, "Radiografía con infiltrados PERIFÉRICOS, «NEGATIVO de las alas de mariposa». ¿Qué enfermedad es?",
  "NEUMONÍA EOSINÓFILA CRÓNICA.", ["Alas de mariposa = centrales, como en el edema agudo de pulmón; aquí la sombra se va a la periferia"], mnemo="Negativo = al revés: blanco por FUERA.")
r(68, "SDRA, criterios de Berlín: ¿qué PaO₂/FiO₂ es LEVE, MODERADO y GRAVE, y qué PEEP se exige?",
  "LEVE: 201-300. MODERADO: 101-200. GRAVE: ≤ 100. PEEP: ≥ 5 cmH₂O.", ["Con SatO₂/FiO₂: leve 235-315, moderado 148-235, grave ≤ 148"], mnemo="100 - 200 - 300: cuanto más bajo, peor.")
r(69, "Sepsis, intubado con PEEP 8, PaO₂/FiO₂ 120, opacidades bilaterales y presión capilar enclavada de 8 mmHg (normal < 18). ¿Diagnóstico y gravedad? ¿Por qué no es cardiogénico?",
  "DIAGNÓSTICO: SDRA MODERADO (101-200 con PEEP ≥ 5). NO ES CARDIOGÉNICO: la presión capilar enclavada es NORMAL.", [])
r(70, "SDRA: ¿qué añades si la PaO₂/FiO₂ baja de 200, de 150 y de 80?",
  "MENOS DE 200: subir la PEEP + reclutamiento alveolar. MENOS DE 150: PRONO > 16 h al día + RELAJANTES neuromusculares. MENOS DE 80: ECMO.", ["De inicio, en todos: ventilación PROTECTORA + sedación"], mnemo="200 PEEP - 150 PRONO - 80 ECMO.")
r(71, "Síndrome de LÖFGREN: ¿qué 4 datos lo forman, cómo evoluciona y necesita biopsia?",
  "DATOS: FIEBRE + ARTRALGIAS + ERITEMA NODOSO + ADENOPATÍAS HILIARES bilaterales. EVOLUCIÓN: BUENA, suele resolverse sola. BIOPSIA: suele bastar la clínica y la radiografía (ampliación).",
  ["Forma aguda de la SARCOIDOSIS; 30-40 % de los casos en España", "Solo antiinflamatorios para las artralgias"], mnemo="FAENA.")
r(72, "SARCOIDOSIS: ¿cuál es el hallazgo más característico en la radiografía y qué parámetro funcional es el MÁS SENSIBLE?",
  "RADIOGRAFÍA: ADENOPATÍAS HILIARES bilaterales y simétricas. MÁS SENSIBLE: CAPACIDAD VITAL.", ["Radiografía anormal en el 90 %; a veces ganglios en CÁSCARA DE HUEVO", "Función: patrón RESTRICTIVO con DLCO baja; en fases avanzadas puede ser obstructivo"])
r(73, "Radiografía en «TORMENTA DE ARENA» con patrón MILIAR por depósitos de calcio en los alvéolos. ¿Qué enfermedad es y cómo se hereda?",
  "ENFERMEDAD: MICROLITIASIS ALVEOLAR. HERENCIA: AUTOSÓMICA RECESIVA.", ["Calcosferitos: microlitos de fósforo y CALCIO", "La «tormenta de arena» es ampliación, no viene en el manual"])
r(74, "AUTORREGULACIÓN renal: si la tensión cae un 50 %, ¿cuánto cambia el filtrado y qué 2 mecanismos lo mantienen?",
  "CAMBIO: MENOS DEL 10 %. MECANISMOS: RETROALIMENTACIÓN TÚBULO-GLOMERULAR (mácula densa) y MIOGÉNICO (la arteriola se contrae si sube la presión).", ["La dieta rica en proteínas y glucosa AUMENTA el filtrado"])
r(74, "Riñón: ¿qué sustancias CONTRAEN y cuáles DILATAN sus arteriolas?",
  "CONTRAE: ANGIOTENSINA II, sobre todo la EFERENTE. DILATAN: PROSTAGLANDINAS, ÓXIDO NÍTRICO, bradicinina y péptidos natriuréticos.", [], nueva=True)
r(75, "Acidosis metabólica con anión GAP ALTO: ¿qué 4 causas buscas y qué dato llave tiene cada una?",
  "CETOACIDOSIS: glucosa y CETONAS altas. TÓXICOS (metanol, etilenglicol): OSMOL GAP alto. INSUFICIENCIA RENAL: CREATININA alta. ACIDOSIS LÁCTICA: SHOCK o hipoxia.",
  ["GAP = Na − (Cl + bicarbonato); normal 8-12"], mnemo="Azúcar, veneno, riñón y lactato.")
r(76, "Vasculitis y ANCA: ¿cuál va con c-ANCA, cuál con p-ANCA y qué tipo de glomerulonefritis rápidamente progresiva los tiene?",
  "c-ANCA (proteinasa 3): WEGENER, sensible y específico en el 90 %. p-ANCA (mieloperoxidasa): POLIANGEÍTIS MICROSCÓPICA. GNRP: solo la TIPO III (pauciinmune).",
  ["Churg-Strauss: p-ANCA, a veces c-ANCA", "Fármacos (angeítis por hipersensibilidad): p-ANCA", "Tipos I y II: sin ANCA", "ANCA positivo = mejor pronóstico relativo"], mnemo="C de Cavidades (Wegener); P de Poliangeítis.")
r(77, "Niño con oliguria y hematuria 2 semanas tras una faringitis, con C3 BAJO. ¿Qué glomerulonefritis es, qué se ve al microscopio electrónico y cuándo biopsias?",
  "ES: POSTINFECCIOSA. MICROSCOPIO ELECTRÓNICO: JOROBAS (humps). BIOPSIA: si el C3 NO se normaliza en 8 SEMANAS → pensar en MEMBRANOPROLIFERATIVA.", ["También tras un impétigo"])
r(78, "Varón joven con hematuria recurrente: ¿cuál es la glomerulonefritis MÁS FRECUENTE en España y con qué 2 enfermedades se asocia?",
  "ES: NEFROPATÍA IgA (BERGER). SE ASOCIA: CIRROSIS ALCOHÓLICA y púrpura de SCHÖNLEIN-HENOCH.", ["Casi siempre es primaria", "Puede verse como la forma solo renal de esa púrpura"])
r(79, "Glomerulonefritis RÁPIDAMENTE PROGRESIVA: ¿cómo distingues los tipos I, II y III por la inmunofluorescencia y el complemento? ¿Tratamiento?",
  "TIPO I (anti-MBG, Goodpasture): LINEAL, complemento normal. TIPO II: GRANULAR, C3 y C4 BAJOS. TIPO III: NEGATIVA, ANCA +, complemento normal. TRATAMIENTO: CORTICOIDES + CICLOFOSFAMIDA y/o rituximab; tipo I, añadir PLASMAFÉRESIS.",
  ["Síndrome nefrítico + fracaso renal en días o semanas; SEMILUNAS en > 50 %; adultos, más varones", "Mal pronóstico: 50 % terminal en 6 meses; peor tipo I y fibrosis, mejor ANCA +"], mnemo="Lineal, granular, nada = I, II, III.")
r(79, "Nefropatía IgA (BERGER): ¿cuándo aparece la hematuria respecto a la infección, cómo está el complemento, qué muestra la biopsia y cómo se trata?",
  "HEMATURIA: el MISMO DÍA o casi, también con ejercicio. COMPLEMENTO: NORMAL. BIOPSIA: proliferación mesangial con IgA. TRATAMIENTO: vigilar + IECA/ARA-II; corticoides solo si es agresiva o progresa.",
  ["Entre brotes, microhematuria", "50 % acaba en insuficiencia renal lenta; peor con hipertensión"], trampa="Postinfecciosa: hematuria a las 2 semanas y C3 bajo.", nueva=True)
r(80, "LISIS TUMORAL: ¿cuándo aparece, qué sube, qué pasa con el calcio y cómo se trata?",
  "CUÁNDO: neoplasia hematológica, 48 H tras la 1.ª quimioterapia. SUBEN: ÁCIDO ÚRICO, FÓSFORO y POTASIO. CALCIO: BAJO. TRATAMIENTO: HIDRATACIÓN + ALOPURINOL; grave, RASBURICASA.", [], mnemo="Las células revientan: sale todo (K, P, úrico) y el calcio cae.")
r(80, "Orina con SANGRE +++ en la tira pero SIN HEMATÍES al microscopio tras ejercicio intenso. ¿Qué es, qué enzima sube, cómo están K y Ca, y tratamiento?",
  "ES: RABDOMIÓLISIS (mioglobinuria). ENZIMA: CPK. K Y Ca: potasio ALTO, calcio BAJO. TRATAMIENTO: HIDRATACIÓN INTENSIVA en las 3 primeras horas.", ["Otros contextos: pérdida de conciencia, alcohol"], nueva=True)
r(80, "Fracaso renal tras quitar un TORNIQUETE o una embolectomía, con mioglobinuria, HIPOTENSIÓN y calcio ALTO. ¿Qué síndrome es y cómo se trata?",
  "SÍNDROME: ISQUEMIA-REPERFUSIÓN. TRATAMIENTO: soporte, SUEROTERAPIA y corregir electrolitos.", ["Potasio alto + acidosis", "También en el síndrome compartimental"], pista="Lisis y rabdomiólisis: calcio BAJO. Reperfusión: calcio ALTO.", nueva=True)
r(81, "Membrana basal en «CAPA DE HOJALDRE» y CÉLULAS ESPUMOSAS en el intersticio. ¿Qué enfermedad renal es?",
  "SÍNDROME DE ALPORT.", ["Se ve al microscopio ELECTRÓNICO"], mnemo="Alport = hojaldre del aeroPORTo.")
r(82, "Joven FUMADOR con HEMOPTISIS y fracaso renal; biopsia con IgG LINEAL. ¿Qué enfermedad es, contra qué van los anticuerpos y qué haces sin esperar la biopsia?",
  "ENFERMEDAD: GOODPASTURE. ANTICUERPOS: contra el COLÁGENO IV de la membrana basal. SIN ESPERAR: TRATAR YA: PLASMAFÉRESIS + CORTICOIDES + CICLOFOSFAMIDA.",
  ["Es un síndrome renopulmonar (glomérulo + pulmón) y hay riesgo vital", "En el cuadro: las otras causas de síndrome renopulmonar"], img=["NF_T3_cuadro_renopulmonar_Goodpasture.png"], mnemo="«En la LEGION se toca el TROMBón a pleno PULMÓN» (otras causas).")
r(83, "Transporte de gases: ¿qué efecto hace que la hemoglobina suelte OXÍGENO en los tejidos y cuál que suelte CO₂ en el pulmón?",
  "TEJIDOS: BOHR; el CO₂ y los H⁺ bajan la afinidad por el O₂. PULMÓN: HALDANE; al unirse el O₂, baja la afinidad por el CO₂.", [], img=["NM_T1_recuerda_Bohr_Haldane.png"], mnemo="Bohr en el Bíceps; Haldane en el Hálito.")
r(84, "MELANOMA: ¿cuál de las 4 formas es la MÁS FRECUENTE, cuál la PEOR, cuál la de MEJOR pronóstico y cuál sale en PALMAS y PLANTAS?",
  "MÁS FRECUENTE: EXTENSIÓN SUPERFICIAL. PEOR: NODULAR. MEJOR PRONÓSTICO: LENTIGO MALIGNO. PALMAS, PLANTAS y UÑAS: LENTIGINOSO ACRAL.",
  ["Extensión superficial: tronco y piernas, sol intermitente, jóvenes; radial 4-5 años", "Nodular: vertical DESDE EL INICIO; el único más frecuente en varones", "Lentigo maligno: cara, ancianos, sol crónico; radial unos 10 años", "Acral: razas oriental y negra, sin relación con el sol, diagnóstico tardío"], img=["T8_tabla2_formas_melanoma.png"])
r(85, "Raspas una placa de PSORIASIS con una cucharilla: ¿qué 3 signos aparecen, en orden, y cómo se llama la maniobra?",
  "1) SIGNO DE LA BUJÍA: escama como cera 2) MEMBRANA DE DUNCAN-BUCKLEY: lámina fina 3) ROCÍO HEMORRÁGICO DE AUSPITZ: puntitos de sangre",
  ["Maniobra: raspado metódico de BROCQ"], mnemo="Vela → lámina → sangre.")
r(86, "VENLAFAXINA, DULOXETINA y REBOXETINA: ¿de qué grupo es cada una y qué efecto añaden a los ISRS?",
  "VENLAFAXINA, DULOXETINA y desvenlafaxina: IRSN; suben la TENSIÓN y la SUDORACIÓN. REBOXETINA: ISRN; ESTIMULANTE, más insomnio y ansiedad.",
  ["IRSN: también secreción gástrica y broncoconstricción, leves", "Desvenlafaxina: metabolito de la venlafaxina, menos metabolismo hepático"], mnemo="Más NORadrenalina = más acelerado.")
r(87, "FOLICULITIS, FORÚNCULO y ÁNTRAX: ¿cuánto folículo infecta cada uno y cuál deja cicatriz?",
  "FOLICULITIS: solo la parte SUPERFICIAL; SIN cicatriz. FORÚNCULO: TODO el folículo; CON cicatriz. ÁNTRAX: VARIOS forúnculos juntos, pus «en ESPUMADERA».",
  ["Los tres: S. aureus", "Foliculitis: pústulas centrofoliculares", "Forúnculo: nódulo con absceso en el centro; puede dejar alopecia"], img=["T6_fig4_foliculitis.png", "T6_fig5_forunculo.png"], trampa="Ántrax NO es carbunco (Bacillus anthracis).")
r(88, "ANTIDEPRESIVOS: ¿qué grupo da crisis por TIRAMINA, cuál QRS ANCHO, cuál DISFUNCIÓN SEXUAL y cuál fármaco PRIAPISMO?",
  "TIRAMINA: IMAO. QRS ANCHO: TRICÍCLICOS (bicarbonato). DISFUNCIÓN SEXUAL: ISRS. PRIAPISMO: TRAZODONA.",
  ["IMAO: depresión atípica; lavado 2-5 semanas", "ISRS: primera elección, seguros en intoxicación", "Bupropion: en España, solo para el tabaco", "Esketamina nasal: depresión resistente; vortioxetina: multimodal"], img=[])
r(88, "ANTIDEPRESIVOS: ¿cuánto tardan en hacer efecto, cuánto se mantienen y cuáles prefieres en el ANCIANO?",
  "EFECTO: 4-6 SEMANAS. MANTENER: 6-12 MESES. ANCIANO: DESIPRAMINA, MIANSERINA, NORTRIPTILINA.", ["No crean tolerancia ni dependencia"], mnemo="«DESI MIrA al NORTe».", nueva=True)
r(89, "Antipsicóticos, efectos extrapiramidales: ¿cuál aparece en la 1.ª SEMANA, cuáles a los 3-4 MESES y cuál tras AÑOS?",
  "1.ª SEMANA: DISTONÍA aguda. 3-4 MESES: PARKINSONISMO y ACATISIA. AÑOS: DISCINESIA TARDÍA.",
  ["Distonía: crisis oculógiras, tortícolis, espasmo laríngeo; jóvenes varones", "Discinesia: movimientos de boca y lengua; mujeres, ancianos; 15 % graves", "Causa común: BLOQUEO DE DOPAMINA; la acetilcolina «gana» (MIR)"], mnemo="Días → meses → años.")
r(89, "Antipsicóticos: tratamiento de la DISTONÍA, el PARKINSONISMO, la ACATISIA y la DISCINESIA TARDÍA.",
  "DISTONÍA: BIPERIDENO. PARKINSONISMO: BIPERIDENO o AMANTADINA. ACATISIA: BETABLOQUEANTE o BENZODIACEPINA. DISCINESIA TARDÍA: mala respuesta; CLOZAPINA o deplecionantes de dopamina.", [], trampa="La ACATISIA no mejora con anticolinérgicos; es lo más preguntado.", nueva=True)
r(90, "Antidepresivos TRICÍCLICOS: ¿cuáles dan SUEÑO y cuáles ACTIVAN?",
  "SEDANTES: AMITRIPTILINA (MIR), CLOMIPRAMINA, DOXEPINA. ACTIVADORES: IMIPRAMINA, DESIPRAMINA, NORTRIPTILINA.",
  ["Inhiben la recaptación de serotonina y noradrenalina (MIR) y bloquean otros receptores: eficaces, pero con muchos efectos", "Se miden niveles de imipramina, desipramina y nortriptilina"], mnemo="Sedantes: «A CLaro DOrmir». Activadores: «IMagina DESpierto al NORte».")
r(91, "Paciente con SERTRALINA al que se añade LINEZOLID y a las horas tiene agitación, temblor, HIPERTERMIA y confusión. ¿Qué es y por qué no es un síndrome neuroléptico maligno?",
  "ES: SÍNDROME SEROTONINÉRGICO; el linezolid actúa como IMAO (MIR). NO ES NEUROLÉPTICO MALIGNO: ese lo causan los ANTIPSICÓTICOS.",
  ["ISRS + IMAO: lavado de 5 semanas", "ISRS + litio: más neurotoxicidad", "Con un ISRS solo es muy raro"], pista="Linezolid + ISRS = síndrome serotoninérgico.")
r(92, "ESQUIZOFRENIA, síntomas POSITIVOS y NEGATIVOS: ejemplos, cuál responde a antipsicóticos y cuál tiene peor pronóstico.",
  "POSITIVOS («de más»): DELIRIOS, ALUCINACIONES, desorganización; RESPONDEN bien. NEGATIVOS («de menos»): las A: APATÍA, ABULIA, ALOGIA, ANHEDONIA, APLANAMIENTO; PEOR pronóstico y respuesta.",
  ["Positivos: exceso de dopamina en la vía MESOLÍMBICA", "Negativos: ningún antipsicótico es del todo eficaz (MIR); también atención disminuida, autismo, aislamiento"])
r(93, "Carcinoma BASOCELULAR vs EPIDERMOIDE: ¿cuál es el nódulo PERLADO con telangiectasias y cuál METASTATIZA?",
  "NÓDULO PERLADO: BASOCELULAR; crece lento, metástasis anecdóticas, pronóstico EXCELENTE. METASTATIZA: EPIDERMOIDE; placa friable o ulcerada que sangra, crece más rápido, vía linfática y hematógena.",
  [], img=["T8_tabla1_CBC_vs_CEC.png"], mnemo="Baso → estrato basal. Espino → estrato espinoso.")
r(94, "Niño con COSTRAS MELICÉRICAS alrededor de la boca: ¿diagnóstico, germen y tratamiento? ¿Y si fueran AMPOLLAS flácidas en pliegues con buen estado general?",
  "COSTRAS: IMPÉTIGO COMÚN, S. pyogenes, MUPIROCINA. AMPOLLAS: IMPÉTIGO AMPOLLOSO, S. AUREUS.", [], trampa="Mal estado general + eritrodermia + Nikolsky + mucosas sanas = SPEE.")
r(95, "¿De qué grupo son TRAZODONA, MIANSERINA, MIRTAZAPINA y BUPROPION? ¿Y qué efecto tienen las tres primeras sobre el sueño?",
  "GRUPO: antidepresivos ATÍPICOS (también nefazodona). SUEÑO: trazodona y mirtazapina SEDAN; la mianserina se prefiere en ANCIANOS.",
  ["Todos los antidepresivos: absorción oral, metabolismo HEPÁTICO, eliminación RENAL, muy liposolubles (pasan al cerebro y a la placenta)", "Enfoque MIR: los ISRS son los más preguntados"])
r(96, "Sobredosis de AMITRIPTILINA con QRS ANCHO, hipotensión y arritmias ventriculares. ¿Qué fármaco das y por qué funciona?",
  "BICARBONATO SÓDICO i.v.: revierte el BLOQUEO DE LOS CANALES DE SODIO del corazón.",
  ["Además: lavado gástrico, vía aérea y monitor prolongado (los metabolitos duran 2-3 días)", "Clínica: anticolinérgica + depresión cerebral + corazón: hipertermia, convulsiones, coma", "Mortalidad cercana al 20 %"], trampa="Ni flumazenilo ni naloxona.")
r(97, "PARKINSONISMO por haloperidol: ¿cómo actúan el BIPERIDENO y la AMANTADINA?",
  "BIPERIDENO: bloquea la ACETILCOLINA que «sobra» al faltar dopamina. AMANTADINA: aumenta la DOPAMINA disponible; si no tolera el anticolinérgico.",
  ["Clínica a los 3-4 meses: temblor, rigidez y lentitud", "Efectos del anticolinérgico: boca seca, retención urinaria, estreñimiento, visión borrosa, confusión", "Trihexifenidilo: otro anticolinérgico"], trampa="El anticolinérgico sirve en distonía y parkinsonismo, NO en la acatisia.")

lib2.AUTO.update({"VA": "vía aérea", "VO": "vía ósea"})
r(98, "Mujer de 62 años; la familia dice que no oye bien. Otoscopia NORMAL. Mira la imagen (audiometría tonal, timpanometría, reflejo estapedial y verbal). ¿Diagnóstico?",
  "C) OTOSCLEROSIS BILATERAL.",
  ["Tonal: VO casi normal y VA en 50-60 dB (normal ≤ 20) en los dos oídos → hay gap → TRANSMISIÓN bilateral", "Caída de la VO en 2000 Hz = MUESCA DE CARHART", "Timpanometría: pico en 0 → oído medio con aire, sin líquido", "Reflejo estapedial: líneas planas = AUSENTE → estribo fijado", "Verbal: curva desplazada que llega al 100 % → transmisión",
   "A) se descarta: la serosa altera la otoscopia y da curva plana", "B) se descarta: la presbiacusia es percepción (vías juntas, caen los agudos)", "D) se descarta: en la mixta la VO también estaría caída"],
  opts=["A) Otitis serosa bilateral", "B) Presbiacusia", "C) Otosclerosis bilateral", "D) Hipoacusia mixta de causa neurológica"],
  fimg=["OR_T1_MIR2019_img31.png"], img=["OR_T1_MIR2019_img31_anotada.png"], pista="Transmisión + tímpano normal + reflejo ausente + mujer = otosclerosis.", recuerda="Otosclerosis: hueso nuevo que fija el estribo en la ventana oval; el sonido no pasa.")

rows = [(g,) + c for g, c in zip(META, cards)]
import csv
out = '/home/claude/mir-estudio/rehacer/2026-12-15/anki_REHECHAS_tanda2_15dic.txt'
def wr(name, rs, guid):
    with open(name, 'w', encoding='utf-8', newline='') as o:
        o.write('#separator:tab\n#html:true\n#notetype:Basic\n' + ('#guid column:1\n#deck column:5\n#tags column:4\n' if guid else '#deck column:4\n#tags column:3\n'))
        w = csv.writer(o, delimiter='\t', lineterminator='\n')
        for g, f, b, t, d in rs: w.writerow(([g] if guid else []) + [f, b, t, d])
wr(out, [(g, f, b, t, d) for g, f, b, t, d in rows if g], True)
wr(out.replace('.txt', '_nuevas.txt'), [x for x in rows if not x[0]], False)
print(sum(1 for x in rows if x[0]), 'sustituyen ·', sum(1 for x in rows if not x[0]), 'nuevas')
