# -*- coding: utf-8 -*-
# OR T1 (Top 01) Oído · CONDENSADO 14 dic: 107 sin ver (B3-B9) → tarjetas en formato actual.
# Fuentes: tarjetas viejas (ya con el Libro Gordo integrado), manual AMIR (marcas MIR citadas en ellas) y Libro Gordo (23 preguntas del T1).
from conds import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"OD": "oído derecho", "OI": "oído izquierdo", "VA": "vía aérea", "VO": "vía ósea", "RVE": "reflejos vestibuloespinales",
  "vHIT": "video head impulse test (explora el reflejo vestíbulo-ocular)", "ORL": "otorrinolaringología", "OMCC": "otitis media crónica colesteatomatosa",
  "HTIC": "hipertensión intracraneal", "ECM": "músculo esternocleidomastoideo", "RT": "radioterapia", "TCE": "traumatismo craneoencefálico",
  "LCR": "líquido cefalorraquídeo", "VHS-1": "virus del herpes simple tipo 1", "VHS": "virus del herpes simple", "OEA": "otoemisiones acústicas",
  "PEAee": "potenciales evocados auditivos de estado estable", "RN": "recién nacido", "AR": "autosómica recesiva", "NF2": "neurofibromatosis tipo 2",
  "NF": "neurofibromatosis", "TORCH": "toxoplasma, otros, rubéola, citomegalovirus, herpes", "Tc-99": "tecnecio 99 (gammagrafía)",
  "Ga-67": "galio 67 (gammagrafía)", "AINE": "antiinflamatorios no esteroideos", "DM": "diabetes mellitus", "GJB2": "gen de la conexina 26"})
D = "MIR::Otorrinolaringologia::(Top 01) T1 Oído::Condensado"
T = "OR_T1 condensado_14dic"
TC = T + " caso"

# ───────────── B3 · EXPLORACIÓN VESTIBULAR Y AUDIOLÓGICA (casos) ─────────────
kc(D, TC, "Caso (MIR 2024 #61, reescrita) · Varón de 40 años con vértigo de varias horas, sin hipoacusia, acúfenos ni taponamiento; nistagmo espontáneo. ¿Qué característica del nistagmo orienta a origen PERIFÉRICO?",
   ["A) Horizontal, unidireccional, que aumenta al mirar hacia el lado de la fase rápida", "B) Vertical, unidireccional, que no se suprime con la fijación",
    "C) Horizontorrotatorio que cambia de dirección al mirar hacia la fase lenta", "D) Horizontorrotatorio que no se suprime con la fijación"],
   "A) Horizontal, UNIDIRECCIONAL, que AUMENTA al mirar hacia la fase rápida (ley de Alexander).",
   ["❌ B) VERTICAL → central", "❌ C) CAMBIA de dirección → central", "❌ D) NO se suprime con la fijación → central",
    "Así lo preguntó el MIR 2022 #202: NO apoya un vértigo central de tronco la HIPOACUSIA con ACÚFENOS (son de oído = periférico); sí lo apoyan diplopía, inestabilidad más que giro y nistagmo vertical"],
   pista="«Vertical», «cambia de dirección» o «no se suprime al fijar» = central.")

kc(D, TC, "Caso (MIR 2025 #56, reescrita) · Varón de 40 años con PRIMER vértigo con giro de objetos, náuseas, vómitos y sudoración de VARIAS HORAS. Oye bien, sin acúfeno ni taponamiento; otoscopia normal. Nistagmo horizontorrotatorio a la DERECHA que aumenta al mirar a la derecha; Romberg cae a la IZQUIERDA; test de Skew negativo. ¿Diagnóstico?",
   ["A) Infarto cerebral", "B) Neuritis vestibular", "C) Enfermedad de Ménière", "D) Vértigo posicional paroxístico benigno"],
   "B) NEURITIS VESTIBULAR IZQUIERDA (periférico armónico).",
   ["Nistagmo «derecho» = fase RÁPIDA a la derecha → fase LENTA a la izquierda; Romberg a la izquierda → los RVE van al ENFERMO: fase lenta y RVE al MISMO lado = ARMÓNICO = periférico, lesión IZQUIERDA",
    "Error típico: leer el nombre del nistagmo como el lado enfermo; el nombre señala el SANO",
    "❌ D) VPPB → segundos, posicional y repetido · ❌ C) Ménière → hipoacusia y acúfeno · ❌ A) infarto → Skew +, nistagmo central",
    "«Giro de objetos» = vértigo rotatorio verdadero"],
   img=["OR_T1_fig11_RVE_nistagmo.png"],
   pista="Nistagmo hacia un lado + Romberg al otro = periférico armónico; lesión del lado del Romberg.",
   conc=["RVE: reflejos que mantienen el cuerpo recto (Romberg, Bárány, Unterberger, Babinski-Weil)", "Skew: desviación vertical de un ojo al taparlo (signo central)"])

k(D, T, "Pruebas vestibulares: PRUEBA CALÓRICA (temperaturas, conducto, nistagmo con agua FRÍA en el oído derecho) y vHIT (qué explora y cómo).",
  "CALÓRICA: agua a 30 °C y 44 °C; estimula el conducto semicircular HORIZONTAL; FRÍA en el OD → nistagmo hacia la IZQUIERDA (el frío «huye»; el caliente va al mismo lado); se comparan las 4 respuestas para ver hipofunción · vHIT: reflejo vestíbulo-ocular de los 6 conductos con gafas-cámara durante giros bruscos de cabeza.",
  ["Neuritis vestibular: calórica con arreflexia o hiporreflexia UNILATERAL"],
  mnemo="El FRÍO HUYE (lado contrario); el caliente va al mismo lado.")

# ───────────── B4 · OÍDO EXTERNO ─────────────
k(D, T, "Pabellón: OTOHEMATOMA, heridas, avulsión, perniosis, ERISIPELA y PERICONDRITIS (qué hacer en cada uno).",
  "OTOHEMATOMA (subpericondral): EVACUAR + antibiótico + compresión (repetido → «OREJA EN COLIFLOR») · HERIDAS: cubrir SIEMPRE el cartílago · AVULSIÓN: microcirugía · PERNIOSIS (frío): calentar poco a poco + antibiótico, SIN desbridar · ERISIPELA: ESTREPTOCOCO → PENICILINA · PERICONDRITIS: PSEUDOMONAS tras herida o PIERCING → ciprofloxacino (o ceftazidima) + compresión; drenar si hay absceso.",
  ["Erisipela: roja, caliente, bordes elevados, fiebre y adenopatías"],
  img=["OR_T1_fig12_desgarro_pabellon.jpg"], pista="Boxeador con oreja deformada = otohematomas repetidos.",
  mnemo="Pseudomonas = agua y diabéticos: nadador, maligna y piercing.")

k(D, T, "RAMSAY HUNT (zóster ótico), MIRINGITIS BULLOSA y otitis externa ECCEMATOSA: causa, pista clínica y tratamiento.",
  "RAMSAY HUNT: virus varicela-zóster; otalgia intensa + VESÍCULAS en pabellón y CAE (zona de Ramsay Hunt, inervada por el VII) + PARÁLISIS FACIAL (peor pronóstico que Bell) ± VIII (hipoacusia, vértigo) → ANTIVÍRICO + CORTICOIDE sistémico · MIRINGITIS BULLOSA: MYCOPLASMA (hemorrágica: gripe); otalgia + AMPOLLAS hemorrágicas en tímpano y CAE → gotas antibióticas + analgesia · ECCEMATOSA: picor y costras → corticoide tópico.",
  [], pista="Vesículas en el oído + parálisis facial = Ramsay Hunt.")

k(D, T, "OTOMICOSIS: gérmenes (cómo distinguirlos), clínica, factores de riesgo y tratamiento.",
  "CANDIDA (otorrea BLANCA) y ASPERGILLUS NIGER (NEGRA) · PRURITO intenso + otorrea «ALGODONOSA» ± otalgia · Riesgo: agua, ANTIBIÓTICOS tópicos prolongados, manipulación, otitis externa previa · LIMPIEZA + ANTIFÚNGICO TÓPICO (imidazoles, alcohol boricado, povidona); oral si resiste.",
  [], img=["OR_T1_fig13_otomicosis.jpg"], mnemo="Negro = Niger.",
  det="Picor intenso + «algodón» en el conducto tras gotas antibióticas = otomicosis.")

k(D, T, "Otitis externa CIRCUNSCRITA (forúnculo) vs DIFUSA (del nadador): germen, dónde, clínica y tratamiento (MIR 15, 141; 20, 74).",
  "CIRCUNSCRITA: S. AUREUS en el TERCIO EXTERNO del CAE → CLOXACILINA oral + pomada (drenar si fluctúa) · DIFUSA: 1.º PSEUDOMONAS, 2.º S. aureus → aspirado + CIPROFLOXACINO TÓPICO (elección, MIR 15, 141) ± corticoide · Ambas con TRAGO + (dolor al presionarlo).",
  ["Así lo preguntó el MIR 2020 #74: joven sano con otalgia que empeora con el trago, otorrea, taponamiento, picor e hipoacusia → otitis externa DIFUSA (no serosa, que no duele; no maligna; no OMA perforada, que no da trago +)",
   "Difusa: piscinas, erosiones, manipulación (cambian el pH)"],
  img=["OR_T1_fig14_otitis_externa_difusa.jpg"], pista="Trago positivo = oído externo.")

k(D, T, "OTITIS EXTERNA MALIGNA: paciente, germen, signo patognomónico, extensión, pruebas (Tc-99 / Ga-67) y tratamiento.",
  "DIABÉTICO anciano mal controlado o inmunodeprimido · PSEUDOMONAS AERUGINOSA · otitis que NO MEJORA con tratamiento · TEJIDO DE GRANULACIÓN en el CAE (patognomónico) · Osteomielitis de base de cráneo: PRIMERO el VII, luego IX-XII → meningitis · TC + gammagrafía: Tc-99 = diagnóstico PRECOZ; Ga-67 = CURACIÓN · INGRESO + control de la DM + CIPROFLOXACINO a dosis altas 6-8 SEMANAS (intravenoso al inicio) ± desbridamiento.",
  ["Mortalidad 50 %",
   "Así lo preguntó el MIR 2017 #105: diabético de 75 años con otitis que no cura, parálisis facial, granulación y osteomielitis del peñasco → la FALSA era «el germen más frecuente es Haemophilus» (es Pseudomonas)"],
  mnemo="Tecnecio = Temprano; Galio = Ganó (curación).",
  det="Diabético mayor + otitis que no cura + granulación en el CAE (± parálisis facial) = otitis externa maligna.")

k(D, T, "TAPÓN DE CERUMEN y CUERPO EXTRAÑO en el CAE: dónde se fabrica el cerumen, 3 formas de extracción con sus contraindicaciones y qué hacer primero con un INSECTO.",
  "Cerumen solo en el TERCIO EXTERNO · 1) IRRIGACIÓN: solo con TÍMPANO ÍNTEGRO (en mayores y diabéticos, agua ESTÉRIL) 2) ASPIRACIÓN con microscopio 3) CERUMINOLÍTICOS: NO si dermatitis, otitis externa o PERFORACIÓN · INSECTO: PRIMERO alcohol o anestésico, DESPUÉS extraer.",
  ["Los bastoncillos empujan el cerumen y pueden lesionar el tímpano",
   "Diabético + irrigación → agua estéril (riesgo de otitis externa maligna)"],
  img=["OR_T1_fig15_bastoncillos.jpg", "OR_T1_fig16_piedra_CAE.jpg"])

k(D, T, "MALFORMACIONES del oído externo y FÍSTULA AURICULOCERVICAL (origen, trayecto, relación con el hioides y tratamiento).",
  "Oído EXTERNO y MEDIO van JUNTOS (el interno aparte) · Menores: orejas en asa, fístulas o quistes PREAURICULARES (raíz del hélix) · Graves: MICROTIA y ANOTIA; solo afectan la audición si hay AGENESIA DEL CAE · AURICULOCERVICAL: 1.er arco + 1.ª hendidura; del CAE o pabellón al cuello ENTRE PARÓTIDA Y FACIAL, SIEMPRE POR ENCIMA DEL HIOIDES; da síntomas al infectarse (bulto bajo el ángulo mandibular + otorrea) → antibiótico y luego EXÉRESIS.", [],
  img=["OR_T1_fig17_malformacion_atresia.jpg"])

k(D, T, "OSTEOMA vs EXOSTOSIS del CAE y tumores MALIGNOS del oído externo (dónde, cuál en cada sitio, tratamiento).",
  "OSTEOMA: tumor benigno MÁS FRECUENTE del CAE, ÚNICO → TC y fresado · EXOSTOSIS: NO es tumor; MÚLTIPLES y BILATERALES en deportistas ACUÁTICOS (periostitis) → quitar si dan hipoacusia o retienen agua · MALIGNOS: más en el PABELLÓN → BASOCELULAR; en el CAE → ESPINOCELULAR (también melanoma) → exéresis precoz con márgenes.",
  [], img=["OR_T1_fig18_exostosis.jpg", "OR_T1_fig19_carcinoma_antehelix.jpg"],
  mnemo="Osteoma = One · eXostosis = eXtra + agua · Basocelular en el Borde; eSpinocelular en el conduCto.",
  det="Surfista con varias masas óseas en ambos CAE = exostosis.")

# ───────────── B5 · OÍDO MEDIO: OTITIS ─────────────
k(D, T, "HIPOACUSIA DE TRANSMISIÓN (oído medio): acumetría y audiometría; OTOTUBARITIS y TIMPANOESCLEROSIS.",
  "TRANSMISIÓN: Rinne − en el oído enfermo, Weber AL ENFERMO, Schwabach alargado; audiometría con VA peor que VO (gap) · OTOTUBARITIS: trompa obstruida tras un catarro → hipoacusia de transmisión + TAPONAMIENTO + AUTOFONÍA, tímpano RETRAÍDO → Valsalva + antiinflamatorios + descongestionantes · TIMPANOESCLEROSIS: secuela de otitis de repetición; PLACAS DE CALCIO en tímpano y cadena → transmisión importante.",
  ["Así lo preguntó el MIR 2026 #8 (audiometría con gap en el OD): Rinne − en el OD y Weber hacia el OD",
   "Percepción, al revés: Rinne + y Weber al SANO"],
  det="Taponamiento y autofonía tras un catarro = ototubaritis.")

k(D, T, "OTITIS SEROSA (secretora): causa principal, qué obstrucción buscar en NIÑO, ADOLESCENTE y ADULTO (MIR 22, 67) y clínica / otoscopia (MIR 12, 166).",
  "Causa principal: trompa ANORMALMENTE PERMEABLE (niños, fisura palatina) · Obstrucción: niño → VEGETACIONES; adolescente → ANGIOFIBROMA de cavum; ADULTO → CARCINOMA DE CAVUM (sobre todo UNILATERAL) · Causa más frecuente de SORDERA INFANTIL (2-6 años); SIN otalgia ni otorrea; peor en INVIERNO (MIR) · Aguda: NIVELES HIDROAÉREOS/burbujas (MIR 12, 166); crónica: «BLUE DRUM»; impedanciometría PLANA.",
  ["Así lo preguntó el MIR 2022 #67: varón de 40 años con hipoacusia izquierda progresiva y bulto cervical, sin catarro; líquido tras el tímpano, Rinne − y Weber al OI → otitis serosa → EXPLORAR LA NASOFARINGE",
   "Más en síndrome de Down y paladar hendido"],
  img=["OR_T1_fig20_blue_drum.jpg"], mnemo="Serosa = silenciosa.",
  det="Niño con hipoacusia sin dolor + tímpano azul o con burbujas = otitis serosa · Adulto con serosa UNILATERAL = mirar el cavum.")

k(D, T, "OTITIS SEROSA: evolución natural (MIR 26, 103), tratamiento, qué NO sirve y secuelas.",
  "El 75 % se CURA SOLA en 2-3 meses (MIR 26, 103) · Persistente o recurrente con vegetaciones grandes → ADENOIDECTOMÍA + DRENAJES TRANSTIMPÁNICOS (cuadrantes inferiores) · Antihistamínicos y AINE NO sirven · Secuelas: retraso del lenguaje, timpanoesclerosis, otitis ADHESIVA.",
  ["Así lo preguntó el MIR 2026 #103: CIERTO = en la mayoría evoluciona a la curación espontánea (falso: más en verano, cirugía de elección, antihistamínicos útiles)",
   "El manual cita corticoides, descongestionantes y antibióticos, pero el Libro Gordo insiste en la curación espontánea"],
  img=["OR_T1_fig21_drenaje.jpg"])

k(D, T, "OTITIS MEDIA AGUDA (OMA): gérmenes, fases (por qué mejora el dolor al supurar), tratamiento y OMA de repetición.",
  "Infección localizada más frecuente de la infancia (6 meses-3 años) · NIÑO: S. PNEUMONIAE (1.º, MIR) > H. influenzae > M. catarrhalis · PRECOZ: otalgia PULSÁTIL + fiebre, tímpano ABOMBADO y ROJO · SUPURATIVA: se PERFORA (posteroinferior) → otorrea y el dolor MEJORA (sale la presión) · AMOXICILINA oral (amoxicilina-clavulánico si grave o antibiótico el último mes; alérgicos: macrólido) · Recurrente: DRENAJES ± adenoidectomía (sin profilaxis antibiótica).",
  ["OMA NECROSANTE: muy agresiva tras sarampión, escarlatina, varicela o gripe (perforación amplia, destruye la cadena, laberintitis)"],
  det="Niño con fiebre + otalgia intensa + tímpano rojo abombado = OMA.")

k(D, T, "OTITIS MEDIA CRÓNICA SIMPLE: qué comparten las 2 OMC (MIR), cuándo da otorrea (MIR 25, 55), perforación, osículo más dañado, TC y tratamiento.",
  "Las 2 OMC: otorrea de repetición + hipoacusia de transmisión + SIN otalgia (MIR) · SIMPLE: otorrea al ENTRAR AGUA o con catarros; perforación CENTRAL (annulus intacto, bordes lisos); lo más dañado: apófisis larga del YUNQUE; TC SIN osteólisis · Antibiótico TÓPICO (CIPROFLOXACINO) en la otorrea + TIMPANOPLASTIA tras 3-6 meses seca.",
  ["Así lo preguntó el MIR 2025 #55: varón de 26 años con otorrea tras revolcarle una ola, drenajes en la infancia, sin dolor, perforación central de bordes lisos → reactivación de OMC simple: ciprofloxacino en gotas y derivar a ORL (no gentamicina: ototóxica con el tímpano perforado)"],
  img=["OR_T1_fig22_perforacion_central.jpg"],
  mnemo="Central = Calma (simple) · Marginal = Maligno (colesteatoma).",
  pista="Gotas con el tímpano perforado → ciprofloxacino, nunca aminoglucósidos.")

k(D, T, "COLESTEATOMA: qué es (MIR), 3 tipos (cuál con tímpano íntegro, MIR), clínica y otoscopia.",
  "EPITELIO QUERATINIZADO (piel) en el OÍDO MEDIO que DESTRUYE HUESO (MIR) · CONGÉNITO: niños, TÍMPANO ÍNTEGRO (MIR) · ADQUIRIDO PRIMARIO (el más frecuente): bolsa de retracción en la pars FLÁCCIDA · SECUNDARIO: piel del CAE por una perforación · OTORREA FÉTIDA crónica SIN dolor + transmisión ± VÉRTIGO (erosiona el conducto HORIZONTAL; signo de la fístula +) · Perforación MARGINAL (ático) con ESCAMAS BLANCAS.",
  ["Un PÓLIPO en el ático obliga a descartar colesteatoma", "La hipoacusia puede volverse mixta"],
  img=["OR_T1_fig23_colesteatoma.jpg"],
  det="Otorrea fétida + perforación en el ático + escamas blancas = colesteatoma · Niño con masa blanca tras un tímpano íntegro = congénito.")

k(D, T, "COLESTEATOMA: pruebas de imagen (TC y qué secuencia de RM, MIR 17, 114) y tratamiento (MIR).",
  "TC: partes blandas + EROSIÓN ÓSEA · RM con DIFUSIÓN: restricción = colesteatoma (diagnóstico diferencial y seguimiento tras cirugía) · SIEMPRE CIRUGÍA (MIR): timpanoplastia + MASTOIDECTOMÍA ± reconstrucción de la cadena.",
  ["Así lo preguntó el MIR 2017 #114: otorrea fétida de 4 años, perforación pequeña en el ático y defecto óseo en el techo de la caja en la TC → RM con DIFUSIÓN (no timpanotomía exploradora, cultivo ni gammagrafía con tecnecio, que es de la otitis externa maligna)"],
  img=["OR_T1_fig24_RM_difusion_colesteatoma.jpg"], pista="Colesteatoma dudoso → RM con difusión.")

# ───────────── B6 · COMPLICACIONES Y OTOSCLEROSIS ─────────────
k(D, T, "Complicaciones de las otitis medias: intratemporales e intracraneales (la más frecuente de cada grupo, MIR), si son más de OMA u OMC y PARÁLISIS FACIAL otógena.",
  "INTRATEMPORALES: MASTOIDITIS (la más frecuente en general, MIR), petrositis, parálisis facial, laberintitis · INTRACRANEALES: MENINGITIS (la más frecuente; S. PNEUMONIAE, MIR) → antibiótico intravenoso ± cirugía; absceso cerebral, tromboflebitis del seno lateral; más en la OMC · PARÁLISIS FACIAL: por OMA → BRUSCA → miringotomía ± drenaje + antibiótico; por COLESTEATOMA (la causa otógena más frecuente) → LENTA → CIRUGÍA INMEDIATA revisando el 2.º CODO.", [])

k(D, T, "MASTOIDITIS (MIR 23, 65): edad, clínica, signo de Jacques, alarma, prueba, tratamiento y cuándo MASTOIDECTOMÍA.",
  "MENORES DE 3 AÑOS · dolor + fiebre + surco retroauricular BORRADO con piel roja y edematosa + SIGNO DE JACQUES (pabellón despegado hacia delante, fuera y abajo) · TC DE PEÑASCO · INGRESO + CEFTRIAXONA intravenosa + MIRINGOTOMÍA · MASTOIDECTOMÍA si ABSCESO o NO MEJORA en 48 h.",
  ["Alarma: somnolencia, cefalea o focalidad (extensión intracraneal)",
   "Así lo preguntó el MIR 2023 #65: niño de 22 meses con OMA bilateral que mejoró y a los 12 días vuelve la fiebre con pabellón desplazado y piel retroauricular roja → MASTOIDITIS (no otitis externa, condritis ni celulitis)"],
  img=["OR_T1_fig25_mastoiditis.jpg"], mnemo="48 h sin mejorar o pus = quirófano.")

k(D, T, "ABSCESOS de la mastoiditis (Tabla 3): SUBPERIÓSTICO, de LUC, de BEZOLD y de MOURET (dónde y qué dan).",
  "SUBPERIÓSTICO (el MÁS FRECUENTE): entre periostio y cortical → tumefacción RETROAURICULAR fluctuante · LUC: PARED POSTERIOR del CAE ± pus (fístula de GELLÉ); parece una otitis externa · BEZOLD: punta de la mastoides, ENTRE ECM Y DIGÁSTRICO → bulto LATEROCERVICAL + TORTÍCOLIS · MOURET: DEBAJO del DIGÁSTRICO → espacio RETROFARÍNGEO → riesgo de MEDIASTINITIS (tortícolis, trismus, abombamiento faríngeo).",
  [], img=["OR_T1_tabla3_abscesos_mastoiditis.png"],
  mnemo="Bezold baja al cuello (ECM); Mouret se Mete hacia el Mediastino.")

k(D, T, "PETROSITIS (síndrome de GRADENIGO) y LABERINTITIS serosa vs purulenta (MIR): clínica y tratamiento.",
  "GRADENIGO (niños): OMA + DOLOR RETROORBITARIO (V) + DIPLOPÍA (VI), mismo lado → TC (± RM) + cefalosporina de 3.ª generación ± cirugía · LABERINTITIS (causa más frecuente: COLESTEATOMA que erosiona el conducto horizontal): SEROSA → hipoacusia REVERSIBLE + nistagmo IRRITATIVO hacia el ENFERMO · PURULENTA (MIR) → hipoacusia IRREVERSIBLE + nistagmo PARALÍTICO hacia el SANO → quitar el colesteatoma + laberintectomía + antibiótico.",
  ["Petrositis no es sinónimo de Gradenigo (puede no dar pares)"],
  mnemo="V de doloR, VI de Visión doble · el nistagmo huye del pus.")

kc(D, TC, "Caso (MIR 2025 #4, reescrita) · Niña de 7 años con otalgia y otorrea derechas de 3 semanas tratadas con antibiótico; tras mejorar recae la otorrea y aparece tumefacción retroauricular. RM con contraste (flecha en la imagen). ¿Qué sugiere?",
   ["A) Absceso subperióstico", "B) Trombosis venosa del seno lateral", "C) Absceso cerebral retromastoideo", "D) Cerebritis"],
   "B) TROMBOSIS (tromboflebitis) del SENO LATERAL (sigmoide) (MIR 25, 4).",
   ["Cómo leer la RM: los senos con sangre que circula se ven BLANCOS (mira el sano); el de la flecha tiene el centro OSCURO con borde que capta = trombo (en TC con contraste: signo del DELTA VACÍO)",
    "Clínica: MASTOIDITIS + HIPERTENSIÓN INTRACRANEAL (fiebre alta, cefalea, vómitos, papiledema) + signo de GRIESINGER (edema retroauricular por venas emisarias); elección RM o angio-RM; antibiótico de amplio espectro + cirugía",
    "❌ A) estaría FUERA del hueso, bajo la piel · ❌ C y D) serían lesiones del parénquima",
    "El trombo puede pasar a la yugular o al seno cavernoso y dar hidrocefalia otógena"],
   fimg=["OR_T1_MIR2025_img4.png"], pista="Mastoiditis + hipertensión intracraneal = trombosis del seno lateral.")

kc(D, TC, "Caso (MIR 2023 #1, reescrita) · Varón de 45 años con otorrea izquierda fluctuante desde la infancia, epitelio en el ático, inestabilidad con lateropulsión y DISMETRÍA IZQUIERDAS, febrícula y leucocitosis. TC de la imagen. ¿Diagnóstico?",
   ["A) Laberintitis purulenta", "B) Meningitis otógena", "C) Absceso cerebeloso", "D) Trombosis del seno sigmoide"],
   "C) ABSCESO CEREBELOSO otógeno.",
   ["Cómo leer la TC axial: el lado IZQUIERDO del paciente sale a la DERECHA de la imagen; ahí, en el cerebelo, una zona redondeada OSCURA (hipodensa) = pus; la mastoides sana tiene puntos negros de aire, la enferma no",
    "Colesteatoma + clínica cerebelosa (dismetría, apraxia) del MISMO lado + fiebre = absceso cerebeloso → TC o RM, DRENAJE + antibiótico intravenoso",
    "❌ A) laberintitis → vértigo e hipoacusia, no dismetría · ❌ B) meningitis → rigidez de nuca · ❌ D) trombosis → HTIC y Griesinger"],
   fimg=["OR_T1_MIR2023_img1.png"], pista="Colesteatoma + dismetría del mismo lado = absceso cerebeloso.")

k(D, T, "CUADRO RESUMEN de las otitis (Tabla 4): externa difusa vs maligna, OMA vs serosa, OMC simple vs colesteatoma (dato llave de cada una).",
  "DIFUSA: Pseudomonas/S. aureus, trago +, gotas antibióticas con corticoide · MALIGNA: Pseudomonas en DIABÉTICO, granulación + parálisis facial, ciprofloxacino intravenoso prolongado · OMA: neumococo, fiebre y tímpano abombado, amoxicilina · SEROSA: trompa, sin dolor, tímpano retraído, impedanciometría plana, se cura sola · OMC SIMPLE: perforación CENTRAL, otorrea al mojarse, tópico + timpanoplastia · COLESTEATOMA: perforación MARGINAL, otorrea FÉTIDA, osteólisis, CIRUGÍA.",
  [], img=["OR_T1_tabla4_diferencial_otitis.png"])

k(D, T, "OTOSCLEROSIS (1/2): herencia (MIR), epidemiología, dónde se forma el hueso (MIR), clínica y las 2 paracusias.",
  "AUTOSÓMICA DOMINANTE con expresividad variable (MIR) · MUJERES (2:1), raza blanca, EMPEORA con el EMBARAZO, BILATERAL 80 % · Hueso nuevo en la cápsula del laberinto (MIR), en la VENTANA OVAL → FIJA LA PLATINA DEL ESTRIBO → hipoacusia de TRANSMISIÓN progresiva + acúfenos · Paracusia de WILLIS (oye MEJOR con RUIDO) y de WEBER (peor al masticar).",
  ["IMITAN la otosclerosis (también fijan la platina; MIR): PAGET, OSTEÍTIS FIBROSA, OSTEOGÉNESIS IMPERFECTA y enfermedades ligadas al X"],
  img=["OR_T1_fig26_otosclerosis.png"],
  mnemo="Willis = «wow, con ruido oigo mejor» · imitadores «PO-OX».",
  det="Mujer joven + transmisión bilateral progresiva + tímpano normal + empeora en el embarazo = otosclerosis.")

kc(D, TC, "Caso (MIR 2019 #31, reescrita) · Mujer de 62 años que, según su familia, no oye bien. Otoscopia normal. Pruebas de la imagen: audiometría tonal, timpanometría, reflejo estapedial y audiometría verbal. ¿Diagnóstico más probable? (y explica el timpanograma y el reflejo)",
   ["A) Otitis serosa bilateral", "B) Presbiacusia", "C) Otosclerosis bilateral", "D) Hipoacusia mixta de causa neurológica"],
   "C) OTOSCLEROSIS BILATERAL.",
   ["Cómo leerlo: el pico del timpanograma está centrado en 0 (no hay líquido ni mala trompa); las líneas del reflejo estapedial son PLANAS = AUSENTE; en la tonal, gap con caída de la VO en 2000 Hz (MUESCA DE CARHART)",
    "Otras pistas: tímpano normal (a veces mancha rosada de SCHWARTZ), Rinne −, Weber al afectado, Schwabach alargado, GELLÉ NEGATIVO",
    "Tratamiento: ESTAPEDECTOMÍA (MIR) o estapedotomía; si rechaza cirugía: fluoruro sódico + audífono",
    "❌ A) serosa → timpanograma PLANO · ❌ B) presbiacusia → percepción (VA y VO caen juntas en agudos) · ❌ D) aquí la VO es normal: transmisión pura, verbal desplazada a la derecha"],
   fimg=["OR_T1_MIR2019_img31.png"], img=["OR_T1_MIR2019_img31_anotada.png"],
   pista="Timpanograma casi normal + reflejo ausente + muesca de Carhart en 2000 Hz = otosclerosis.")

# ───────────── B7 · TUMORES, TRAUMATISMOS, NERVIO FACIAL ─────────────
k(D, T, "Tumores del OÍDO MEDIO: GLOMUS yugulotimpánico (MIR 13, 140) — frecuencia, origen, timpánico vs yugular, otoscopia, pruebas y tratamiento — y el MALIGNO del adulto y del niño.",
  "GLOMUS (paraganglioma, quemodectoma): tumor MÁS FRECUENTE del oído medio; BENIGNO, MUJERES 5:1, células PARAGANGLIONARES de la cresta neural, SIN metástasis · TIMPÁNICO: transmisión + ACÚFENO PULSÁTIL unilateral + inestabilidad ± parálisis facial · YUGULAR: síndrome del FORAMEN YUGULAR (IX tragar, X disfonía, XI hombro) · Otoscopia: masa ROJA PULSÁTIL tras el tímpano · TC, RM y angiografía · EMBOLIZACIÓN y luego EXÉRESIS (RT en mayores o resección incompleta) · MALIGNO: adulto CARCINOMA EPIDERMOIDE (otorrea sanguinolenta y fétida, parálisis facial; petrosectomía + RT; mal pronóstico); niño RABDOMIOSARCOMA.",
  ["Caso: mujer de 45 años que oye su pulso en un oído con masa roja que late → glomus: TC/RM, embolización y cirugía (NO biopsiar en consulta: sangra)",
   "10 % con tumores en otras localizaciones; si toca el XII: media lengua atrófica"],
  img=["OR_T1_fig28_glomus.jpg"], mnemo="IX-X-XI: tragar, hablar, hombro.",
  det="Mujer + acúfeno pulsátil unilateral + masa roja que late tras el tímpano = glomus.")

k(D, T, "BAROTRAUMA (solo oído medio vs interno) y PERFORACIÓN TIMPÁNICA TRAUMÁTICA (MIR): causa, otoscopia y tratamiento.",
  "BAROTRAUMA (buceo, avión; la trompa no compensa): OÍDO MEDIO (taponamiento, otalgia, acúfeno; tímpano rojo, HEMOTÍMPANO azul o perforación) → ANTIINFLAMATORIOS + VASOCONSTRICTORES · OÍDO INTERNO (hipoacusia neurosensorial o cofosis + vértigo) → se AÑADEN CORTICOIDES + reposo · PERFORACIÓN TRAUMÁTICA (bofetada, explosión, buceo): EXPECTANTE (MIR), el 90 % CIERRA SOLA; no mojar (± antibiótico tópico); al MES sin cerrar → reavivar bordes; a los 3 MESES → MIRINGOPLASTIA.",
  ["Caso: buceador que oye bien, sin vértigo, con tímpano azul oscuro → antiinflamatorios + vasoconstrictores (sin corticoides, sin miringotomía)",
   "Perforación AGUDA = bordes irregulares con restos de sangre; CRÓNICA = bordes lisos"],
  img=["OR_T1_fig27_hemotimpano_barotrauma.jpg"],
  trampa="Si oye bien y no tiene vértigo, NO lleva corticoides: son para el oído interno.",
  conc=["Cofosis: sordera total"])

k(D, T, "FRACTURAS DE PEÑASCO: LONGITUDINAL vs TRANSVERSAL vs OBLICUA (frecuencia, oído, tímpano, facial, vértigo, licuorrea) y prueba.",
  "LONGITUDINAL (la MÁS FRECUENTE): oído MEDIO → TRANSMISIÓN (MIR); tímpano ROTO (otorragia) + ESCALÓN en el CAE; facial RARA; sin vértigo; OTOLICUORREA · TRANSVERSAL (rara): oído INTERNO → PERCEPCIÓN; tímpano ÍNTEGRO con HEMOTÍMPANO; facial FRECUENTE; VÉRTIGO con nistagmo al SANO; RINOLICUORREA · OBLICUA: parálisis facial casi SIEMPRE · Prueba: TC.",
  ["Fig. 31: A = trazo transversal que cruza el laberinto; B = longitudinal a lo largo del hueso",
   "Caso: caída con otorragia izquierda, escalón en el CAE, oye menos, sin vértigo → longitudinal: Rinne − y Weber al OI (es la más frecuente, el facial es raro y el LCR sale por el oído)"],
  img=["OR_T1_tabla5_fracturas_penasco.png", "OR_T1_fig29_fractura_longitudinal.png", "OR_T1_fig30_fractura_transversal.png", "OR_T1_fig31_fracturas_mastoides.png"],
  mnemo="La TRANSversal TRAspasa al oído interno: percepción, vértigo y facial con el tímpano entero.",
  det="TCE + otorragia + escalón en el CAE + sordera de transmisión = fractura longitudinal.")

k(D, T, "Fracturas de peñasco: tratamiento de la PARÁLISIS FACIAL (completa e inmediata vs diferida), de la hipoacusia, la cofosis bilateral y la fístula de LCR.",
  "La mayoría NO precisa tratamiento · Parálisis facial COMPLETA e INMEDIATA → REVISIÓN QUIRÚRGICA (el hueso cortó o pinzó el nervio) · DIFERIDA o INCOMPLETA → CONSERVADOR (alta recuperación espontánea) · Transmisión persistente → revisar la cadena · COFOSIS BILATERAL → IMPLANTE COCLEAR · Desgarro abierto → profilaxis antibiótica · FÍSTULA DE LCR → reposo, drenaje de LCR y cirugía si no basta.",
  ["Caso: TCE con parálisis facial completa desde el primer momento y fractura de peñasco → revisión quirúrgica (no corticoides y esperar, que es para la diferida)"])

k(D, T, "NERVIO FACIAL: recorrido intraóseo (MIR 15, 202), funciones (MIR), 2 raíces, porciones y RAMAS en orden (intrapetrosas, al salir y en la cara).",
  "Par con MAYOR RECORRIDO INTRAÓSEO (MIR 15, 202): del CAI al agujero ESTILOMASTOIDEO · MOTOR de la cara (MIR) + sensibilidad de la zona de RAMSAY HUNT + parasimpático salivar y lacrimal · Raíces: VII propio + intermediario de WRISBERG · Porciones laberíntica, timpánica y mastoidea; GANGLIO GENICULADO en el 1.er codo · Ramas: 1) PETROSO SUPERFICIAL MAYOR → LÁGRIMA 2) ESTAPEDIAL → reflejo estapedial (sin él: ALGIACUSIA) 3) CUERDA DEL TÍMPANO → GUSTO 2/3 anteriores + saliva submaxilar/sublingual · Al salir: rama de Ramsay Hunt; en la PARÓTIDA: temporofacial y cervicofacial → TEMPORAL, CIGOMÁTICA, BUCAL, MANDIBULAR, CERVICAL.",
  [], img=["OR_T1_fig32_recorrido_facial.png", "OR_T1_fig34_ramas_facial.png"],
  mnemo="De arriba abajo: LLORA, OYE, SABOREA · ramas en la cara: «Te Zampo Bocadillos Muy Calientes».",
  conc=["Algiacusia: los ruidos fuertes duelen (falta el reflejo estapedial)"])

# ───────────── B8 · PARÁLISIS FACIAL E HIPOACUSIA DE PERCEPCIÓN ─────────────
k(D, T, "Parálisis facial CENTRAL vs NUCLEAR vs PERIFÉRICA (MIR 14, 212; 25, 80): qué se paraliza, por qué se salva la frente y signos de la periférica.",
  "SUPRANUCLEAR (central): solo la MITAD INFERIOR (frente y párpados se mueven: esa parte del núcleo recibe órdenes de LAS DOS cortezas) · NUCLEAR: toda la hemicara, sin tocar gusto, lágrima ni saliva · PERIFÉRICA: toda la hemicara: arrugas borradas, comisura al lado SANO, NO CIERRA el ojo (lagoftalmos, MIR), SIGNO DE BELL (el ojo se va arriba al intentar cerrar), lagrimeo.",
  ["Así lo preguntó el MIR 2025 #80: orienta a CENTRAL la debilidad solo de la mitad inferior con frente y párpados normales (ageusia y menos lágrima son periféricas proximales; el dolor del pabellón, de Ramsay Hunt/Bell)",
   "Fig. 35: parálisis derecha → la boca se va a la izquierda"],
  img=["OR_T1_fig33_inervacion_central_periferica.png", "OR_T1_fig35_paralisis_Bell.jpg"],
  trampa="El facial NO da sensibilidad a la cara: eso es el trigémino (V).",
  det="Paraliza la boca pero arruga la frente y cierra el ojo = CENTRAL (ictus).")

k(D, T, "Diagnóstico TOPOGRÁFICO del facial: qué síntoma se suma según la altura de la lesión y para qué sirve el test de SCHIRMER.",
  "Distal al estilomastoideo: solo PARÁLISIS · proximal a la CUERDA: + AGEUSIA · proximal al ESTAPEDIAL: + ALGIACUSIA · proximal al GENICULADO: + MENOS LÁGRIMA (cuanto más arriba, más ramas se pierden) · Los tests dicen HASTA DÓNDE DESCOMPRIMIR; el más usado es el SCHIRMER (tira en el párpado inferior): diferencia > 30 % entre ojos = patológica.",
  ["Otros: impedanciometría (reflejo), gustometría, sialometría",
   "Así lo preguntó el MIR 2022 #104: en una Bell izquierda NO esperas HIPOESTESIA de la hemicara (es del V); sí hiperacusia, hipogeusia y menos lágrima (Bell suele estar en la 1.ª porción, por encima de las ramas)",
   "Caso: parálisis derecha + sin gusto + ruidos que duelen + Schirmer 50 % menos → proximal al GENICULADO"])

k(D, T, "PARÁLISIS DE BELL: frecuencia, lesión, porción, causa más aceptada, predisponentes, instauración, tratamiento, recuperación y pruebas.",
  "La MÁS FRECUENTE (60-70 %) · NEUROAPRAXIA de la porción INTRATEMPORAL (1.ª) · causa más aceptada: REACTIVACIÓN DEL VHS-1 (inflamación en un canal óseo → isquemia) · EMBARAZO, HTA, DIABETES · 24-48 h, puede empeorar 2 semanas · PROTECCIÓN OCULAR + CORTICOIDES + ANTIVIRAL (aciclovir/valaciclovir) · 70-80 % se recupera SOLO.",
  ["Electroneurografía = diagnóstico PRECOZ; electromiografía = TARDÍO",
   "Secuelas: rehabilitación, toxina, cirugía; descompresión muy discutida"],
  trampa="«Idiopática» es el nombre; la CAUSA más aceptada es el VHS-1.")

k(D, T, "Otras parálisis faciales periféricas: 2.ª causa (MIR), tumoral, infecciosas (MIR) y síndromes de MOEBIUS, HEERFORDT y MELKERSSON-ROSENTHAL.",
  "2.ª: TRAUMÁTICA (fracturas del temporal, heridas faciales (MIR), cirugía de oído, parótida o ángulo) · TUMORAL: instauración PROGRESIVA · INFECCIOSA (MIR): OMA, colesteatoma, otitis externa maligna, LYME, RAMSAY HUNT (MIR) · MOEBIUS: congénito, BILATERAL y central · HEERFORDT (fiebre uveoparotídea): SARCOIDOSIS; la facial es su signo neurológico más frecuente, puede ser bilateral · MELKERSSON-ROSENTHAL: parálisis DE REPETICIÓN + EDEMA HEMIFACIAL + LENGUA GEOGRÁFICA (otros: fisurada).",
  [], mnemo="Heerfordt = uveítis + parótida + facial (sarcoidosis).")

k(D, T, "Hipoacusia de PERCEPCIÓN: coclear vs retrococlear (acumetría y audiometrías) y CRIBADO auditivo del recién nacido (cómo, cuándo tratar, prótesis vs implante).",
  "PERCEPCIÓN: Rinne + y Weber al SANO; tonal con VA y VO caídas JUNTAS · COCLEAR (células ciliadas): verbal disminuida · RETROCOCLEAR (vía nerviosa, p. ej. neurinoma): verbal MUCHO PEOR que la tonal + adaptación patológica · CRIBADO a TODO RN con OEA o PEATC automáticos → si falla, ORL confirma (PEATC, PEAee, conductuales) · estimular ANTES DE LOS 6 MESES · PRÓTESIS si queda reserva (MIR 15, 143); IMPLANTE COCLEAR si es SEVERA y BILATERAL.", [])

k(D, T, "Hipoacusias GENÉTICAS (Usher, Refsum, Alport, Pendred; gen de las no sindrómicas) y FACTORES DE RIESGO de hipoacusia del recién nacido y del niño (Tabla 6).",
  "1/1.000 RN con sordera profunda; > 60 % genéticas (30 % sindrómicas, 70 % no sindrómicas: CONEXINA 26 = GJB2) · USHER: + RETINITIS PIGMENTARIA (AR) · REFSUM: + ceguera, ataxia, polineuritis (AR) · ALPORT: + GLOMERULONEFRITIS + ojo, ligada al X, peor en varones · PENDRED: + BOCIO eutiroideo (AR) · Riesgo en el RN: familia, hiperbilirrubinemia con EXANGUINOTRANSFUSIÓN, TORCH, malformaciones de cabeza y cuello, bajo peso, Apgar bajo, UCI, ototóxicos.",
  ["Hasta el 50 % NO tiene factor de riesgo → cribado universal",
   "Niño de 1 mes a 2 años: preocupación de los padres, síndromes con sordera progresiva, neurodegenerativas, TCE, OTITIS MEDIA ≥ 3 MESES, ototóxicos, paperas, sarampión, meningitis",
   "Valores: Apgar normal 7-10; peso al nacer 2.500-4.000 g"],
  img=["OR_T1_tabla6_riesgo_hipoacusia.png"],
  mnemo="Usher ve mal · Alport: oído, ojo y riñón · Pendred: le «pende» algo del cuello.")

k(D, T, "PRESBIACUSIA (MIR): tipo de hipoacusia, causa, audiometría, por qué «oye pero no entiende», tipos y tratamiento.",
  "PERCEPCIÓN BILATERAL y SIMÉTRICA (MIR) por degeneración de las CÉLULAS CILIADAS · VA y VO caen sobre todo en AGUDOS · la cóclea dañada DISTORSIONA (reclutamiento): nota el volumen pero no distingue palabras → verbal PEOR que la tonal · Fisiológica (50-60 años) o patológica (ruido, drogas, vascular) · PRÓTESIS + rehabilitación (labiolectura).", [],
  det="Anciano + bilateral simétrica + agudos + «oye pero no entiende» = presbiacusia.")

k(D, T, "SORDERA SÚBITA (MIR 25, 57): definición, clínica, acumetría, tratamiento y pronóstico.",
  "NEUROSENSORIAL ≥ 30 dB en 3 FRECUENCIAS SEGUIDAS instaurada en < 72 h · causa desconocida (¿vírica?, ¿microcirculación?); acúfenos, taponamiento ± vértigo · AUDIOMETRÍA TONAL URGENTE + CORTICOIDES sistémicos y/o INTRATIMPÁNICOS precoces · 30 % se recupera del todo, 40 % parcial, 30 % cofosis.",
  ["Así lo preguntó el MIR 2025 #57: mujer de 54 años con hipoacusia unilateral brusca de horas tras un catarro → sordera súbita: audiometría urgente y corticoides",
   "Así lo preguntó el MIR 2018 #125: sordera brusca del oído DERECHO → Rinne + en el OD y Weber al IZQUIERDO (sano)"])

k(D, T, "OTOTÓXICOS: aminoglucósidos vestibulotóxicos (MIR) vs cocleotóxicos, diuréticos de asa, quinina, salicilatos y platinos (cómo es cada sordera).",
  "VESTIBULOTÓXICOS: ESTREPTOMICINA y GENTAMICINA (MIR) · COCLEOTÓXICOS: dihidroestreptomicina, neomicina, amikacina, kanamicina (también nefrotóxicos; la insuficiencia renal potencia; puede progresar tras suspender) · DIURÉTICOS DE ASA: bilateral, a menudo REVERSIBLE · QUININA: reversible + acúfenos + retina · SALICILATOS: dosis-dependiente, revierte a las 72 h · CISPLATINO/CARBOPLATINO: IRREVERSIBLE, empieza en AGUDOS, muy alta en niños.",
  ["Mnemotecnia de todos: «QUIen OSA ERIrme A MI con PLATINO del VANCO SALmantino» = quinina, diuréticos de ASA, eritromicina, aminoglucósidos, platinos, vancomicina, salicilatos",
   "Dan hipoacusia NEUROSENSORIAL BILATERAL, sobre todo de AGUDOS; al juntar dos el riesgo se SUMA (caso del repaso: paciente con CISPLATINO al que se añade GENTAMICINA; el paracetamol, el omeprazol o la amoxicilina no son ototóxicos)"],
  img=["OR_T1_mnemo_ototoxicos.png"], mnemo="Gentamicina y Estreptomicina te tumban (equilibrio).",
  trampa="«OSA» = diuréticos de asa (furosemida), no la aspirina (va en «SALicilatos»).")

k(D, T, "SORDERA LABORAL (trauma acústico): intensidad que daña, frecuencia afectada, audiometría y pronóstico; diferencia con la otosclerosis.",
  "> 85-90 dB CONTINUOS o > 130 dB de golpe · caída NEUROSENSORIAL en 4.000 Hz, progresiva, BILATERAL y SIMÉTRICA, con acúfenos · reclutamiento + y adaptación patológica · NO mejora aunque cese el ruido: solo PREVENCIÓN · Otosclerosis: TRANSMISIÓN con muesca de CARHART en 2.000 Hz (vía ósea).", [],
  img=["OR_T1_mnemo_escotomas_2000_4000.png"], mnemo="Oto2clerosis = 2.000 Hz; Trauma 4cústico = 4.000 Hz.")

# ───────────── B9 · NEURINOMA Y VÉRTIGO PERIFÉRICO ─────────────
k(D, T, "NEURINOMA DEL ACÚSTICO (schwannoma vestibular): qué es, de dónde nace, cuándo es bilateral, clínica por fases y signo de HITSELBERGER.",
  "Tumor BENIGNO más frecuente del ÁNGULO PONTOCEREBELOSO; CÉLULAS DE SCHWANN de la porción VESTIBULAR del VIII · BILATERAL → NF2 · Intracanalicular: HIPOACUSIA DE PERCEPCIÓN UNILATERAL (90 %, primer motivo de consulta) + acúfeno + inestabilidad (vértigo raro) · Luego TRIGÉMINO (hormigueo, REFLEJO CORNEAL ↓) → FACIAL (HITSELBERGER: hipo/hiperestesia de la pared POSTEROSUPERIOR del CAE) → pares bajos → hipertensión intracraneal.", [],
  pista="Hipoacusia de percepción UNILATERAL → descartar neurinoma con RM.")

kc(D, TC, "Caso (MIR 2024 #7, reescrita) · Mujer de 57 años con hipoacusia neurosensorial DERECHA progresiva y acúfenos. ¿De qué exploración se trata (imagen) y cuál es el diagnóstico más probable?",
   ["A) RM sin contraste: meningioma", "B) TC con contraste: tumor epidermoide", "C) RM con contraste: tumor glial", "D) RM con contraste: schwannoma vestibular"],
   "D) RM CON CONTRASTE (gadolinio): SCHWANNOMA VESTIBULAR (neurinoma del acústico).",
   ["Imagen típica: masa redonda que CAPTA contraste en el ÁNGULO PONTOCEREBELOSO y se mete en el CAI («cucurucho de helado»)",
    "RM con gadolinio = prueba de ELECCIÓN (MIR 24, 7); cribado con PEATC (retraso de las ondas I-V)",
    "Es el 60-90 % de las lesiones del ángulo; suele empezar en AGUDOS con acúfeno agudo e inestabilidad",
    "Tratamiento: MICROCIRUGÍA (la única que lo quita entero), RADIOCIRUGÍA si es pequeño o el paciente no se opera, u OBSERVACIÓN con RM; ninguna es «de elección»"],
   fimg=["OR_T1_MIR2024_img7_RM_neurinoma.png"], img=["OR_T1_fig36_neurinoma_RM_TC.jpg"])

k(D, T, "VPPB: frecuencia, causas, mecanismo, canal más afectado, clínica, maniobra diagnóstica (MIR 22, 66), nistagmo y tratamiento (MIR 18, 127).",
  "Causa MÁS frecuente de vértigo periférico · casi siempre idiopático (también tras TCE o neuritis) · CANALITIASIS (otolitos libres, la más frecuente) o CUPULOLITIASIS (pegados a la cúpula) · conducto POSTERIOR · crisis de SEGUNDOS al girar o extender la cabeza; audición NORMAL · DIX-HALLPIKE: nistagmo HORIZONTAL-ROTATORIO hacia el oído AFECTO, con LATENCIA, AGOTABLE y FATIGABLE (MIR 22, 66) · Maniobras de EPLEY o SEMONT (MIR 18, 127).",
  ["Así lo preguntó el MIR 2022 #66: mujer de 60 años con crisis de segundos al girar la cabeza o darse la vuelta en la cama a la DERECHA, sin hipoacusia → VPPB → maniobra de EPLEY DERECHA",
   "Así lo preguntó el MIR 2018 #127: cupulolitiasis que persiste a las 2 semanas → maniobra de REPOSICIÓN de partículas (no sedantes, corticoides ni neurectomía); MIR 2017 #113: las maniobras de reposición son para el VPPB"],
  img=["OR_T1_fig37_sistema_vestibular.png"],
  conc=["Otolitos: cristales de carbonato cálcico del utrículo"])

k(D, T, "NEURITIS VESTIBULAR: frecuencia, causa, clínica, exploración y tratamiento (y qué retrasa la recuperación).",
  "2.ª causa de vértigo periférico · probable VIRAL (VHS; 50 % con catarro previo) · UNA SOLA CRISIS de vértigo intenso con cortejo vegetativo de 2-5 DÍAS, SIN clínica de oído · calórica: arreflexia/hiporreflexia UNILATERAL · sedantes SOLO 2-3 días + antieméticos + CORTICOIDES orales + REHABILITACIÓN vestibular.",
  ["Sedantes o cama prolongados RETRASAN la compensación; puede quedar inestabilidad unos días"],
  det="Primer vértigo de horas-días + oye bien + nistagmo periférico = neuritis vestibular.")

k(D, T, "Síndrome de MÉNIÈRE: mecanismo (MIR), tríada (MIR 23, 66), vértigo, hipoacusia (qué frecuencias primero), glicerol y diagnóstico.",
  "HIDROPS ENDOLINFÁTICO (MIR) · 25-50 años; unilateral 80 % · VÉRTIGO + ACÚFENO + HIPOACUSIA + PRESIÓN ótica · crisis de ≥ 20 MINUTOS (horas) con cortejo vegetativo; ASINTOMÁTICO entre crisis (MIR) · Hipoacusia neurosensorial FLUCTUANTE que empieza por los GRAVES (las demás de percepción empiezan por agudos) · reclutamiento +, GLICEROL + (oye mejor) · Diagnóstico CLÍNICO + RM para descartar imitadores (neurinoma, sífilis, malformaciones).",
  ["Así lo preguntó el MIR 2023 #66: mujer de 40 años con mareo de ~20 minutos con náuseas y vómitos, repetido, con acúfeno, hipoacusia y plenitud → MÉNIÈRE"],
  trampa="Lo que lo distingue es empezar por GRAVES; el reclutamiento también sale en otras cocleares.",
  det="Crisis repetidas de ≥ 20 min + acúfeno + plenitud + hipoacusia fluctuante = Ménière.")

k(D, T, "MÉNIÈRE: tratamiento en la crisis, entre crisis y quirúrgico (conservador vs laberintectomía); y la FÍSTULA PERILINFÁTICA.",
  "CRISIS: sedantes vestibulares + antieméticos (± corticoides) · INTERCRISIS: POCA SAL, control del estrés, BETAHISTINA, DIURÉTICOS (acetazolamida, hidroclorotiazida) · CIRUGÍA si no responde: conservadoras de audición (saco endolinfático, corticoide o GENTAMICINA intratimpánicos, sección del vestibular); LABERINTECTOMÍA solo si la audición ya está muy dañada · FÍSTULA PERILINFÁTICA: rotura de ventana OVAL o REDONDA (trauma) o colesteatoma → vértigo, hipoacusia, acúfenos, SIGNO DE LA FÍSTULA + → reposo + CIERRE QUIRÚRGICO.", [])

k(D, T, "DETECCIÓN RÁPIDA · Vértigo periférico (Tabla 7): VPPB vs Ménière vs neuritis vestibular (crisis, duración, oído, tratamiento).",
  "VPPB: crisis repetidas POSICIONALES de SEGUNDOS, oye bien, Dix-Hallpike + → maniobras · MÉNIÈRE: crisis repetidas de HORAS, hipoacusia fluctuante de GRAVES + acúfeno + presión → sedantes en la crisis; sal, betahistina y diuréticos entre crisis · NEURITIS: crisis ÚNICA de DÍAS, oye bien → sedantes, corticoides y rehabilitación.",
  [], img=["OR_T1_tabla7_vertigo_periferico.png"], mnemo="Segundos → horas → días = VPPB → Ménière → neuritis.")

faltan = check('16 Otorrinolaringologia::(Top 01) T1 Oído', 'cards_OR_T1.json')
