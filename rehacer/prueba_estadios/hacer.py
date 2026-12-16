# -*- coding: utf-8 -*-
# Prueba del 26-29: estadios de cáncer de pulmón, 45 activas -> 15 (30 se suspenden, no se borran)
import sys, json, csv; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
H = '/home/claude/mir-estudio/rehacer/prueba_estadios/'
E = {x['nid']: x for x in json.load(open(H + 'estadios.json', encoding='utf-8'))}
lib2.AUTO.update({"QT": "quimioterapia", "RT": "radioterapia", "EGFR": "receptor del factor de crecimiento epidérmico", "ALK": "quinasa del linfoma anaplásico", "PD-L1": "ligando 1 de muerte celular programada", "SBRT": "radioterapia estereotáxica", "VATS": "cirugía torácica videoasistida", "EBUS": "ecobroncoscopia con punción"})
IMG = ["NM_T2_matriz_estadios_TxN.png"]; PASTE = IMG + ["paste-5fa65d180fccf9974bff7d40d801d04afb37c1a0.jpg", "paste-cb394558a1a7a2964e57e5a16a96d1fb5b677103.jpg"]; META = []
def r(nid, *a, **k):
    x = E[nid]; c2('MIR::' + x['deck'].replace('MIR::', ''), ' '.join([t for t in x['tags'] if t not in ('leech', 'marked', 'dividida')] + ['prueba_estadios']), *a, img=k.pop('img', IMG), **k); META.append(nid)
P = "Cáncer de pulmón NO microcítico: "
r(1792168441592, P + "¿qué T + N forman los estadios IA y IB, y cómo se trata cada uno?",
  "IA = T1 N0: CIRUGÍA SOLA, adyuvancia CONTRAINDICADA. IB = T2a N0: CIRUGÍA; adyuvancia solo en casos seleccionados.",
  ["Cirugía estándar: LOBECTOMÍA", "Segmentectomía: no inferior si es periférico y ≤ 2 cm (IA)", "Inoperable: SBRT", "IB con EGFR mutado: osimertinib 3 años tras la quimioterapia (vale para IB-IIIA)"], mnemo="Estadio I = pequeño y SIN ganglios.")
r(1792168441594, P + "¿qué T + N forman los estadios IIA y IIB, y cómo se tratan?",
  "IIA: T1 N1 y T2b N0. IIB: T1 N2a, T2 N1 y T3 N0. TRATAMIENTO: CIRUGÍA + ADYUVANCIA.",
  ["Adyuvancia clara (+): T1N1 y T2N1", "Adyuvancia según el caso (±): T2bN0, T3N0 y T1N2a", "Adyuvancia = quimioterapia con cisplatino + terapia dirigida o inmunoterapia; mejora la supervivencia"], trampa="T1 N2a es estadio II aunque tenga un ganglio mediastínico.")
r(1792168441595, P + "¿qué T + N forman el estadio IIIA y cómo se trata cada grupo?",
  "T4 N0-N1: RESECABLE, cirugía + adyuvancia; IRRESECABLE, QT + RT. T3 N1: CIRUGÍA + adyuvancia; sin mutación, QT + inmunoterapia ANTES. T2-T3 N2a y T1 N2b: QT ANTES ± cirugía.",
  ["En N2a, mejor QT + inmunoterapia que QT sola", "Es el estadio más heterogéneo: depende de si se puede resecar y de EGFR/ALK"], mnemo="IIIA = la A todavía Admite cirugía.")
r(1795383471071, P + "¿qué T + N forman el estadio IIIB y cómo se trata?",
  "N3 con T1-T2. N2b con T2, T3 o T4. N2a con T4. TRATAMIENTO: IRRESECABLE, QT + RT y consolidación.",
  ["QT: cambia a platino + PACLITAXEL o ETOPÓSIDO, porque la RT aumenta la toxicidad pulmonar de la gemcitabina", "Consolidación si no progresa: DURVALUMAB 1 año (EGFR normal y PD-L1 ≥ 1 % según la agencia europea)", "Si EGFR mutado: OSIMERTINIB"], mnemo="IIIB = la B ya es «Bisturí NO».")
r(1792168441597, P + "¿qué T + N forman el estadio IIIC y cómo se trata?",
  "SOLO T3 N3 y T4 N3. TRATAMIENTO: IRRESECABLE, QT + RT y consolidación (durvalumab u osimertinib).", [], mnemo="IIIC = N3 con tumor GRANDE (T3 o T4). N3 con T1-T2 se queda en IIIB.")
r(1792168441598, P + "¿qué convierte el tumor en estadio IV y cómo se trata?",
  "CUALQUIER M1 (M1a, M1b o M1c), sea cual sea la T y la N. TRATAMIENTO: TERAPIA SISTÉMICA.",
  ["Según mutación y PD-L1: inhibidor de tirosina quinasa, inmunoterapia ± QT", "NO se opera y NO se reestadifica el mediastino", "A veces se reseca una metástasis cerebral única"])
r(1795383471073, P + "REGLA DE LA SUMA. ¿Qué número vale cada T y cada N, y qué estadio da cada suma?",
  "T: su número. N: N0 = 0, N1 = 1, N2a = 2, N2b = 3, N3 = 4. SUMA 1: IA. SUMA 2: IIA. SUMA 3: IIB. SUMA 4: IIIA. SUMA 6: IIIB. SUMA 8: IIIC.",
  ["Excepción en la suma 2: T2a N0 = IB", "Las sumas 5 y 7 no son fijas: tienen su propia tarjeta"], det="T3 N1 = 3 + 1 = 4 → IIIA.")
r(1792168441622, P + "regla de la suma. ¿Qué estadio dan las sumas 5 y 7, que son las excepciones?",
  "SUMA 5, IIIA: T3 N2a y T4 N1. SUMA 5, IIIB: T2 N2b y T1 N3. SUMA 7, IIIC: T3 N3. SUMA 7, IIIB: T4 N2b.",
  [], mnemo="En el empate, los GANGLIOS pesan más que el tamaño. N3 con T3-T4 = siempre IIIC.")
r(1792168441623, P + "¿qué 3 «anclas» te dan el estadio sin mirar la tabla?",
  "1) M1 = IV SIEMPRE 2) N3 = NUNCA por debajo de IIIB; IIIC solo con T3-T4 3) SIN GANGLIOS y T1 o T2a = ESTADIO I", ["Después afina con la regla de la suma"])
r(1792168441624, P + "¿cómo cambia el TRATAMIENTO según los ganglios: N0-N1, N2a, N2b y N3?",
  "N0-N1: CIRUGÍA (T4 irresecable, QT + RT). N2a: T1, CIRUGÍA; T2-T3, QT ANTES ± cirugía; T4, QT + RT. N2b: T1, QT ANTES ± cirugía; T2-T4, QT + RT. N3: QT + RT SIEMPRE.",
  ["M1: terapia sistémica", "A la QT + RT se le añade ± inmunoterapia"], mnemo="Cuantos más ganglios, menos cirugía y más QT-RT; con metástasis, solo sistémico.")
r(1792168441600, P + "SIN GANGLIOS (N0 M0). ¿Qué estadio es T1, T2a, T2b, T3 y T4?",
  "T1: IA. T2a: IB. T2b: IIA. T3: IIB. T4: IIIA.", ["Tratamiento: cirugía en todos; en IA sin adyuvancia", "T1 incluye T1a, T1b y T1c: los tres son IA", "T4 irresecable: QT + RT"], mnemo="Sube un escalón cada vez: IA → IB → IIA → IIB → IIIA.", img=PASTE)
r(1792168441628, P + "con N1 (ganglio del HILIO del mismo lado, M0). ¿Qué estadio es T1, T2, T3 y T4?",
  "T1: IIA. T2: IIB. T3: IIIA. T4: IIIA.", ["Tratamiento: cirugía + adyuvancia; T4 irresecable, QT + RT", "T3 N1 sin mutación: mejor QT + inmunoterapia antes"], mnemo="Truco de la guía AMIR: los N1 solo bajan a «II» con T1 y T2.", img=PASTE)
r(1792168441611, P + "con N2a y con N2b (MEDIASTINO del mismo lado, M0). ¿Qué estadio es cada T?",
  "N2a (UNA estación): T1, IIB; T2 y T3, IIIA; T4, IIIB. N2b (VARIAS estaciones): T1, IIIA; T2, T3 y T4, IIIB.", ["Frontera de la cirugía: en IIB y IIIA todavía puede entrar; en IIIB, QT + RT"], mnemo="N2b es N2a con un escalón más de gravedad.", img=PASTE)
r(1792168441616, P + "con N3 (ganglio del OTRO LADO, escaleno o supraclavicular, M0). ¿Qué estadio es cada T y cómo se trata?",
  "T1 y T2: IIIB. T3 y T4: IIIC. TRATAMIENTO: siempre QT + RT ± inmunoterapia, SIN cirugía.", [], img=PASTE)
r(1792168441631, "Adenocarcinoma de pulmón PERIFÉRICO de 1,8 cm (T1b), sin ganglios, con función respiratoria normal. ¿Estadio y qué cirugía?",
  "ESTADIO: IA. CIRUGÍA SIN ADYUVANCIA; la SEGMENTECTOMÍA es no inferior, porque es periférico y ≤ 2 CM.", ["Estándar: lobectomía", "Mejor mínimamente invasiva: VATS o robótica"], img=[])
F = [(E[n]['guid'],) + c for n, c in zip(META, cards)]
S = [(x['guid'], x['f'], x['b'], ' '.join([t for t in x['tags'] if t not in ('leech', 'marked')] + ['prueba_estadios', 'fusionada_suspender']), x['deck']) for n, x in E.items() if n not in META and x['q'] != -1]
with open(H + 'anki_PRUEBA_estadios_pulmon.txt', 'w', encoding='utf-8', newline='') as o:
    o.write('#separator:tab\n#html:true\n#notetype:Basic\n#guid column:1\n#deck column:5\n#tags column:4\n')
    w = csv.writer(o, delimiter='\t', lineterminator='\n'); [w.writerow(x) for x in F + S]
print(len(F), 'quedan ·', len(S), 'se suspenden')
