# -*- coding: utf-8 -*-
# Tanda 1 (25 de 99): tarjetas con >= 8 fallos de Neumo, Cardio y Nefro, rehechas sobre la MISMA nota (guid)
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

r(0, "Cáncer de pulmón: ganglio enfermo en el HILIO del mismo lado, en el MEDIASTINO del mismo lado o en el OTRO LADO / SUPRACLAVICULAR. ¿N1, N2 o N3?",
  "N1: HILIO o peribronquial, MISMO lado. N2: MEDIASTINO del MISMO lado o SUBCARINAL. N3: OTRO LADO, ESCALENOS o SUPRACLAVICULARES.",
  ["N2 → estadio III: tratamiento combinado", "N3 → suele ser irresecable"],
  mnemo="Cada número se aleja un paso: 1 = dentro del pulmón · 2 = centro del tórax · 3 = cruza al otro lado o sube al cuello.")
r(1, "Fumador con debilidad de piernas que MEJORA al repetir el esfuerzo, arreflexia y boca seca. ¿Qué síndrome es, qué tumor buscas y en qué se diferencia de la miastenia?",
  "SÍNDROME: EATON-LAMBERT. TUMOR: cáncer de pulmón MICROCÍTICO. MIASTENIA: al revés, EMPEORA con el uso y afecta a OJOS y CARA.",
  ["Mecanismo (ampliación): anticuerpos contra los canales de CALCIO PRESINÁPTICOS → se libera poca acetilcolina", "Es un síndrome paraneoplásico: lo causa el tumor a distancia"],
  mnemo="Eaton-Lambert se CALIENTA y mejora; la miastenia se CANSA y empeora.")
r(2, "Varón de 58 años con disnea de esfuerzo y tos seca. FVC 60 % (normal ≥ 80), FEV1/FVC 0,85 (normal ≥ 0,70), DLCO 40 % (normal ≥ 80). SpO₂ 96 % en reposo y 88 % al caminar. ¿Qué patrón es y qué tipo de enfermedad sospechas?",
  "PATRÓN: RESTRICTIVO con DLCO BAJA. SOSPECHA: enfermedad INTERSTICIAL (EPID) en fase inicial.",
  ["FVC baja + cociente normal o alto = restrictivo", "DLCO baja = falla el paso del oxígeno por la membrana alveolo-capilar", "Saturación normal en reposo que cae al caminar = alteración de la DIFUSIÓN"],
  pista="Restrictivo + DLCO BAJA = intersticial. Restrictivo + DLCO NORMAL = pared torácica, músculo u obesidad.")
r(3, "Cáncer de pulmón MICROCÍTICO: ¿qué pregunta decide si es enfermedad LIMITADA o DISEMINADA? ¿Qué porcentaje es cada una?",
  "PREGUNTA CLAVE: ¿CABE EN UN SOLO CAMPO DE RADIOTERAPIA, en un hemitórax? LIMITADA (30 %): SÍ cabe; equivale a estadios I-IIIB. DISEMINADA (70 %): NO cabe; equivale a estadio IV.",
  [], mnemo="«Lo que cabe en un campo» = limitada. La mayoría (70 %) ya NO cabe al diagnóstico.")
r(3, "Cáncer de pulmón MICROCÍTICO: ¿es LIMITADO o DISEMINADO si hay derrame pleural, N3 supraclavicular ipsilateral, hemitórax contralateral o nódulos no abarcables?",
  "DISEMINADO: DERRAME PLEURAL o PERICÁRDICO, hemitórax CONTRALATERAL, METÁSTASIS a distancia, nódulos, T4 o N3 NO abarcables. LIMITADO: cualquier T abarcable, N0-N2 y algunos N3, como el SUPRACLAVICULAR IPSILATERAL en tumor del lóbulo superior.",
  ["Excepción: un M1a limitado al hemitórax del tumor puede considerarse limitado"], nueva=True)
r(4, "Dolor torácico con ST elevado en II, III y aVF y ASIMETRÍA DE PULSOS. ¿Qué debes descartar antes de tratarlo como infarto y por qué?",
  "DESCARTAR: DISECCIÓN AÓRTICA TIPO A, con ecografía o angio-TC. POR QUÉ: fibrinólisis y anticoagulación aumentan el sangrado → HEMOPERICARDIO y TAPONAMIENTO.",
  ["La disección tapa el origen de la CORONARIA DERECHA → infarto inferior «falso»", "La tipo A (aorta ascendente) es CIRUGÍA URGENTE", "La disección es contraindicación ABSOLUTA de fibrinólisis"],
  det="ST elevado inferior + pulsos o TA distintos entre brazos = disección.")
r(5, "Paciente SANO con insuficiencia respiratoria rápida, radiografía en ALAS DE MARIPOSA y clínica de SDRA SIN causa. ¿Qué neumonitis idiopática es, con qué otro nombre se conoce y qué lesión tiene?",
  "ES: NEUMONITIS INTERSTICIAL AGUDA. OTRO NOMBRE: pulmón de HAMMAN-RICH = SDRA IDIOPÁTICO. LESIÓN: DAÑO ALVEOLAR DIFUSO.",
  [], mnemo="«Hamman-RICH: se pone malo RÁPIDO y sin motivo».", recuerda="el SIGNO de Hamman es otra cosa: crujido en el neumomediastino.")
r(6, "Asmático corticodependiente con febrícula, TAPONES MARRONÁCEOS en el esputo y BRONQUIECTASIAS CENTRALES en la TC. ¿Diagnóstico, qué IgE lo apoya y tratamiento?",
  "DIAGNÓSTICO: ASPERGILOSIS BRONCOPULMONAR ALÉRGICA (ABPA). IgE: ESPECÍFICA frente a A. fumigatus + TOTAL ≥ 500. TRATAMIENTO: CORTICOIDES SISTÉMICOS; omalizumab si es asmático.",
  ["Criterios ISHAM: asma + las dos IgE + al menos 2 datos de apoyo"], det="Asma + tapones marrones + bronquiectasias CENTRALES = ABPA.",
  siglas=[("ISHAM", "International Society for Human and Animal Mycology")])
r(7, "Nefropatía diabética: ¿sobre qué arteriola actúa el IECA y sobre cuál el iSGLT2? ¿Qué consiguen los dos?",
  "IECA: ABRE la EFERENTE (la de salida). iSGLT2: CIERRA la AFERENTE (la de entrada). LOS DOS: BAJAN LA PRESIÓN del glomérulo.",
  ["iSGLT2: llega más sodio a la mácula densa → contrae la aferente", "En la diabetes pasa lo contrario: aferente abierta + eferente cerrada = HIPERFILTRACIÓN", "Lee el flujograma en 3 pasos: hemodinámico → inflamatorio → círculo vicioso y tratamientos"],
  img=["NF_T3_flujograma_patogenia_nefropatia_diabetica.png"], mnemo="IECA → Eferente. El iSGLT2 cierra el grifo de ENTRADA.", siglas=[("Mácula densa", "sensor de sodio del túbulo distal, junto al glomérulo")])
r(8, "Radiografía de tórax: ATELECTASIA junto a una CONDENSACIÓN o masa, por un bronquio obstruido. ¿Cómo se llama el signo y qué debes sospechar?",
  "SIGNO DE GOLDEN. SOSPECHA: CÁNCER DE PULMÓN que obstruye un bronquio principal o lobar.",
  ["Siguiente paso: TC torácica", "Ampliación: en el lóbulo superior derecho dibuja una «S» invertida"], mnemo="GOLDEN = el «anillo de oro» (el tumor) aprieta el bronquio y el pulmón se desinfla.")
r(9, "Neumonía intersticial DESCAMATIVA: ¿qué se ve en la TCAR, qué en el lavado broncoalveolar (LBA) y cómo se confirma?",
  "TCAR: VIDRIO DESLUSTRADO; panal muy infrecuente. LBA: MACRÓFAGOS HIPERPIGMENTADOS. CONFIRMACIÓN: BIOPSIA.",
  ["Los macrófagos están pigmentados por el TABACO: es una enfermedad de fumadores", "En la TCAR puede haber zonas reticulares"], mnemo="Descamativa = DEl fumador: macrófagos «sucios» de humo.")
r(10, "SARCOIDOSIS: infiltrados reticulonodulares en campos superiores SIN adenopatías hiliares. ¿Qué estadio es? ¿Y si además tuviera adenopatías?",
  "SIN adenopatías: ESTADIO III. CON adenopatías: ESTADIO II.",
  ["Estadio I: solo adenopatías", "Estadio IV: fibrosis"], mnemo="I = ganglios · II = LOS DOS · III = solo pulmón · IV = fibrosis.")
r(11, "Síndrome de HEERFORDT-WALDENSTRÖM: ¿de qué enfermedad es una forma aguda y qué 4 datos lo forman?",
  "ENFERMEDAD: SARCOIDOSIS. DATOS: FIEBRE + UVEÍTIS + PAROTIDITIS + PARÁLISIS FACIAL.", ["También se llama fiebre uveoparotídea"], mnemo="Heerfordt = CABEZA: ojo, parótida y cara.", extra='fusionada_suspender')
r(12, "SHU frente a PTT: ¿cuál daña más el RIÑÓN, cuál el CEREBRO, cuál da FIEBRE y cuál tiene las plaquetas más bajas?",
  "SHU: RIÑÓN (a menudo diálisis); plaquetas 80-100.000. PTT: CEREBRO y FIEBRE; plaquetas < 40.000.",
  ["Edad: SHU típico, NIÑO; PTT, ADULTO"], img=["NF_T8_cuadro_SHU_vs_PTT.png"], mnemo="SHU = riñón; PTT = cerebro y fiebre.")
r(12, "SHU típico frente a PTT: causa y tratamiento de cada uno.",
  "SHU TÍPICO: toxina SHIGA de E. coli, activa el COMPLEMENTO → SOPORTE, SIN ANTIBIÓTICOS. PTT: déficit de ADAMTS13 (< 10 %) → PLASMAFÉRESIS YA, sin esperar el resultado.",
  ["Los dos son microangiopatías trombóticas: anemia con esquistocitos + trombopenia"], img=["NF_T8_cuadro_SHU_vs_PTT.png"], mnemo="SHU = 3 S: Shiga, Soporte, Sin antibióticos.", nueva=True)
r(13, "ATENOLOL: ¿qué receptor bloquea, para qué se usa y en qué 2 situaciones hay que tener cuidado?",
  "RECEPTOR: β1 → baja la FC, la contractilidad y la renina. USOS: ANGINA, frenar la FA y las taquicardias supraventriculares, HTA (poco de primera elección). CUIDADO: EMBARAZO (evitar) e INSUFICIENCIA RENAL (ajustar dosis).",
  ["Se ajusta en el riñón porque se elimina por ORINA", "Ampliación: evitar también en asma grave y bloqueo AV"], mnemo="AteNOlol: NO en embarazo; ojo con los riñoNes.")
r(14, "SCASEST: ¿qué datos lo hacen de MUY ALTO riesgo?",
  "INESTABILIDAD HEMODINÁMICA, INSUFICIENCIA CARDIACA AGUDA, ARRITMIAS MALIGNAS o ANGINA REFRACTARIA.",
  [], mnemo="Muy alto = se está muriendo AHORA: tensión, pulmón, ritmo o dolor que no cede.")
r(14, "SCASEST: ¿qué datos lo hacen de ALTO riesgo (sin ser muy alto)?",
  "ECG: cambios del ST o T negativas PROFUNDAS. TROPONINA: hs-Tn PATOLÓGICA. PACIENTE: DM, IR, disfunción ventricular o GRACE > 140.",
  [], mnemo="Alto = 3 papeles: el ECG, la analítica y la historia.", nueva=True)
r(14, "SCASEST: ¿cuándo se mide la TROPONINA ultrasensible, cuándo es patológica y qué haces si hay dudas?",
  "CUÁNDO: 0 H y 1-2 H. PATOLÓGICA: 1.ª MUY ALTA o 2.ª claramente MAYOR. DUDAS: 3.ª medición a las 3 H + ECOCARDIOGRAMA.", [], nueva=True)
r(15, "Aneurisma SIFILÍTICO: ¿en qué fase aparece, en qué parte de la aorta, qué 3 lesiones cardiovasculares da y cómo se trata?",
  "FASE: sífilis TERCIARIA, años después. LOCALIZACIÓN: aorta torácica ASCENDENTE. LESIONES: INSUFICIENCIA AÓRTICA, ESTENOSIS de los OSTIUM CORONARIOS y ANEURISMA. TRATAMIENTO: PENICILINA + cirugía según tamaño y clínica.",
  ["Por qué: inflama los VASA VASORUM → necrosis de la capa media → la raíz se dilata", "Aortitis REUMÁTICA: enfermedades reumáticas; también afecta sobre todo a la ASCENDENTE"], mnemo="La sífilis SUBE: aorta ASCENDENTE.")
r(16, "Joven con masa INDOLORA de crecimiento lento en la unión CONDROCOSTAL, lítica con reborde ESCLEROSO. ¿Diagnóstico y conducta?",
  "DIAGNÓSTICO: CONDROMA, benigno. CONDUCTA: BIOPSIA EXCISIONAL con MÁRGENES AMPLIOS (se quita entero).",
  ["Por qué no una biopsia pequeña: se confunde con el CONDROSARCOMA y puede recidivar o degenerar", "Es el tumor benigno más frecuente del esternón"], trampa="«Es benigno, se vigila» → falso: se extirpa.")
r(17, "Varón de 24 años, alto y delgado, NO fumador, con dolor torácico y disnea súbitos. Radiografía: neumotórax. TC: BULLAS SUBPLEURALES APICALES. ¿Qué tipo de enfisema es?",
  "D) PARASEPTAL: daña la PERIFERIA del acino, pegada a la pleura → bullas que se rompen → NEUMOTÓRAX.",
  ["A) se descarta: es del FUMADOR mayor, campos superiores", "B) se descarta: BASES, déficit de α1-antitripsina", "C) se descarta: es del recién nacido"], opts=["A) Centroacinar", "B) Panacinar", "C) Enfisema lobar congénito", "D) Paraseptal"],
  pista="Joven alto + neumotórax = paraSEPTAL (junto a la pleura).")
r(18, "EPOC: ¿en cuál hay PaCO₂ ALTA y POLIGLOBULIA, en la bronquitis crónica o en el enfisema? ¿Qué PaO₂ tiene cada uno?",
  "BRONQUITIS CRÓNICA: PaCO₂ ALTA, POLIGLOBULIA SÍ, PaO₂ 45-60. ENFISEMA: PaCO₂ NORMAL, poliglobulia NO, PaO₂ 60-75.",
  ["Valores normales: PaO₂ 80-100 mmHg, PaCO₂ 35-45 mmHg", "Poliglobulia = exceso de glóbulos rojos por la falta crónica de oxígeno"], mnemo="Bronquitis = AZUL (retiene CO₂, sangre espesa). Enfisema = ROSADO (sopla y compensa).")
r(19, "EPOC con PaO₂ de 55-60 mmHg: ¿qué 3 complicaciones justifican el oxígeno domiciliario? ¿Por qué mejora la supervivencia?",
  "1) POLIGLOBULIA (hematocrito > 55 %) 2) HIPERTENSIÓN PULMONAR 3) COR PULMONALE",
  ["Por qué (ampliación): corrige la hipoxemia, que contrae los vasos del pulmón y provoca las tres"], mnemo="PHC: Poliglobulia, Hipertensión pulmonar, Cor pulmonale.")
r(20, "Varón de 40 años con fiebre, UVEÍTIS, aumento bilateral de las PARÓTIDAS y PARÁLISIS FACIAL brusca. ¿Qué síndrome es y de qué enfermedad es una forma aguda?",
  "SÍNDROME: HEERFORDT-WALDENSTRÖM (fiebre uveoparotídea). ENFERMEDAD: SARCOIDOSIS.",
  ["Los 4 datos: fiebre + uveítis + parotiditis + parálisis facial"], mnemo="Heerfordt = CABEZA: ojo, parótida y cara.", recuerda="la otra forma aguda de la sarcoidosis es LÖFGREN: eritema nodoso, adenopatías hiliares, fiebre y artritis.")
r(21, "SIROLIMUS en la linfangioleiomiomatosis (LAM): ¿qué bloquea, cuándo se indica y qué efectos adversos tiene?",
  "BLOQUEA: mTOR, hiperactivo en la LAM → frena la proliferación del MÚSCULO LISO. INDICACIÓN: LAM PROGRESIVA; estabiliza el FEV1 y mejora la calidad de vida. EFECTOS: INFECCIONES, ESTOMATITIS, HIPERLIPEMIA.",
  ["Oral y continuado", "mTOR está hiperactivo por mutaciones TSC (esclerosis tuberosa)", "Antes: progesterona y ooforectomía, por la causa hormonal"], pista="LAM → sirolimus.")
r(22, "Acidosis metabólica con anión GAP ALTO, glucemia y cetonas normales. ¿Qué calculas, con qué fórmula y qué sospechas si sale > 15?",
  "CALCULAS: OSMOL GAP = osmolaridad MEDIDA − CALCULADA. FÓRMULA: 2 × Na + glucosa/18 + BUN/2,8 (o urea/6). MAYOR DE 15: tóxico, METANOL o ETILENGLICOL (también etanol).",
  ["Normal: < 15", "Ejemplo (MIR 18): pH 6,94, bicarbonato 5, pCO₂ 17, GAP 35; medida 325 − calculada 295 = 30 → metanol", "No basta reponer bicarbonato: se trata el tóxico"], pista="GAP alto + osmol gap > 15 + cetonas y glucemia normales = metanol o etilenglicol.")
r(23, "Glomerulonefritis de CAMBIOS MÍNIMOS: síndrome, quién, biopsia, tratamiento y pronóstico.",
  "SÍNDROME: NEFRÓTICO PURO, sin hipertensión ni hematuria. QUIÉN: NIÑOS (1.ª causa). BIOPSIA: óptico NORMAL; electrónico, BORRAMIENTO DE PEDICELOS; IF negativa. TRATAMIENTO: CORTICOIDES, 4 semanas diarios + 4 a días alternos. PRONÓSTICO: EXCELENTE, recidiva mucho.",
  ["Complemento: NORMAL"], det="Niño + nefrótico puro + responde a corticoides.")
r(23, "GLOMERULOESCLEROSIS FOCAL Y SEGMENTARIA (GEFS): síndrome, quién, biopsia, tratamiento, pronóstico y las 4 «H».",
  "SÍNDROME: NEFRÓTICO IMPURO (hipertensión, hematuria, insuficiencia renal). QUIÉN: ADULTOS, más varones. BIOPSIA: esclerosis SEGMENTARIA y FOCAL; IF: IgM y C3 inespecíficos. TRATAMIENTO: IECA/ARA-II + CORTICOIDES prolongados (6 meses); si no responde, CICLOSPORINA. PRONÓSTICO: el PEOR; recidiva en el trasplante (30 %).",
  ["Complemento: NORMAL", "1.ª causa de CORTICORRESISTENCIA; la que más aparece DE NOVO en el trasplante"], mnemo="4 H: Hiperfiltración, Heroína, HIV (VIH), Hereditaria.", nueva=True)
r(23, "Glomerulonefritis MEMBRANOSA: síndrome, quién, biopsia con su anticuerpo, tratamiento y complicación típica.",
  "SÍNDROME: NEFRÓTICO, a veces con hematuria. QUIÉN: ADULTOS (1.ª causa de nefrótico). BIOPSIA: pared capilar engrosada, ESPÍCULAS con plata; IF: IgG y C3 granular SUBEPITELIAL. ANTICUERPO: ANTI-PLA2R. TRATAMIENTO: IECA/ARA-II; si persiste, anticalcineurínico o ciclofosfamida + corticoides. COMPLICACIÓN: TROMBOSIS DE LA VENA RENAL.",
  ["Complemento: NORMAL", "Corticoides SOLOS, NO", "Descartar NEOPLASIA y VHB", "Pronóstico variable; la que más reaparece en trasplantes, por frecuencia"],
  det="Espículas / plata / anti-PLA2R.", mnemo="«La MEMBRANOSA se TROMBOSA».",
  pista="El profesor: «hace falta saber qué síndrome da cada una y cuáles bajan el complemento»; estas tres NO lo bajan.", nueva=True)
r(24, "Síndrome de FANCONI: ¿qué túbulo falla, qué 5 sustancias se pierden por la orina y qué fármaco típico lo causa?",
  "TÚBULO: PROXIMAL. SE PIERDEN: AMINOÁCIDOS, GLUCOSA, FOSFATO, ÁCIDO ÚRICO y BICARBONATO (ATR tipo II). FÁRMACO: TENOFOVIR.",
  ["Otras causas: aminoglucósidos, mieloma (cadenas ligeras)", "Tenofovir: el difumarato es el que daña; el alafenamida, menos"], mnemo="Fanconi = todo lo bueno se escapa por el PROXIMAL.", pista="Tenofovir → Fanconi.")

rows = [(g,) + c for g, c in zip(META, cards)]
import csv
out = '/home/claude/mir-estudio/rehacer/2026-12-15/anki_REHECHAS_tanda1_15dic.txt'
def wr(name, rs, guid):
    with open(name, 'w', encoding='utf-8', newline='') as o:
        o.write('#separator:tab\n#html:true\n#notetype:Basic\n' + ('#guid column:1\n#deck column:5\n#tags column:4\n' if guid else '#deck column:4\n#tags column:3\n'))
        w = csv.writer(o, delimiter='\t', lineterminator='\n')
        for g, f, b, t, d in rs: w.writerow(([g] if guid else []) + [f, b, t, d])
wr(out, [(g, f, b, t, d) for g, f, b, t, d in rows if g], True)
wr(out.replace('.txt', '_nuevas.txt'), [x for x in rows if not x[0]], False)
print(sum(1 for x in rows if x[0]), 'sustituyen ·', sum(1 for x in rows if not x[0]), 'nuevas')
