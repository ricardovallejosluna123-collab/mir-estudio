# -*- coding: utf-8 -*-
# OR T6 (Top 03) Patología maxilofacial · CONDENSADO 14 dic: 41 sin ver (B1-B3) → tarjetas en formato actual.
# Fuentes: tarjetas viejas (con el Libro Gordo integrado), marcas MIR citadas en ellas y Libro Gordo (10 preguntas del T6).
# El repaso de ototóxicos y escotomas del B3 se fusionó con las tarjetas nuevas de OR T1 (mismas imágenes).
from conds import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"ATM": "articulación temporomandibular", "AINE": "antiinflamatorios no esteroideos", "LCR": "líquido cefalorraquídeo"})
D = "MIR::Otorrinolaringologia::(Top 03) T6 Patologia maxilofacial::Condensado"
T = "OR_T6 condensado_14dic"
TC = T + " caso"

# ───────────── B1 · ATM Y FRACTURAS DE MANDÍBULA Y ÓRBITA ─────────────
k(D, T, "Patología de la ATM: a quién afecta, qué la predispone, síntomas (MIR), prueba de elección, tipos (las más frecuentes) y LUXACIÓN ANTERIOR DEL MENISCO (MIR 14, 211).",
  "20-40 % de la población; MUJERES 3:1 de 15-45 años · ESTRÉS, ANSIEDAD, BRUXISMO · DOLOR articular + OTALGIA REFLEJA, CHASQUIDO, limitación de apertura/cierre y MALOCLUSIÓN (MIR) · Ortopantomografía y RM (DE ELECCIÓN: la única que ve el DISCO) · INTRÍNSECAS (las MÁS frecuentes: disco mal colocado; leve = click sin dolor) y MUSCULARES (miofascial, bruxismo) · LUXACIÓN ANTERIOR DEL MENISCO: el disco hace tope → DOLOR intenso + no puede abrir (solo la rotación inicial).",
  ["Tratamiento CONSERVADOR eficaz en el 90 % (analgésicos, AINE, relajantes, FÉRULAS); cirugía solo si es refractaria"],
  img=["OR_T6_fig1_ATM.png"], pista="Otalgia con otoscopia NORMAL → mira ATM, dientes y faringe.")

k(D, T, "ANQUILOSIS de la ATM (MIR 25, 49): qué es, causa principal, clínica (¿hacia dónde se desvía el mentón?) y tratamiento.",
  "FUSIÓN ósea o fibrosa de la ATM · causa principal: TRAUMATISMO (típico: fractura de CÓNDILO no tratada en un NIÑO; hemartros → fibrosis) · LIMITACIÓN PROGRESIVA e INDOLORA de la apertura con el MENTÓN desviado HACIA EL LADO LESIONADO · CIRUGÍA + rehabilitación: leve → resecar el tejido anquilótico; grave → PRÓTESIS articular.",
  ["Así lo preguntó el MIR 2025 #49: niño con traumatismo facial no tratado hace 3 años, limitación progresiva de la apertura y mentón desviado → descartar ANQUILOSIS (no Le Fort I, displasia fibrosa ni osteocondroma)"],
  det="Niño con golpe facial hace años + apertura cada vez menor y SIN dolor + mentón desviado = anquilosis de la ATM.")

k(D, T, "Fracturas de MANDÍBULA: patrón de un golpe lateral y de un golpe en el mentón, signo estrella, pruebas, tratamiento habitual y las 4 situaciones de tratamiento CONSERVADOR.",
  "Golpe LATERAL: fractura DIRECTA del CUERPO del mismo lado + INDIRECTA del CÓNDILO CONTRARIO · golpe en el MENTÓN → uno o ambos CÓNDILOS · Signo estrella (en dentados): MALOCLUSIÓN · ORTOPANTOMOGRAFÍA suele bastar; la MEJOR es la TC · CIRUGÍA (reducción + PLACAS DE TITANIO) · CONSERVADOR (fijación intermaxilar): 1) EDÉNTULOS 2) NIÑOS 3) ESTABLES no desplazadas 4) la mayoría de CÓNDILOS SIN limitación de apertura.",
  ["Tráfico y agresiones; más en hombres",
   "En el niño, un cóndilo roto que pasa desapercibido puede alterar el crecimiento o acabar en ANQUILOSIS"],
  trampa="La 4.ª situación conservadora que se olvida: el cóndilo que no limita la apertura.")

kc(D, TC, "Caso (MIR 2024 #2, reescrita) · Accidente de bicicleta con golpe directo en la REGIÓN ANTERIOR de la mandíbula. TC en 3D vista desde la base del cráneo (imagen). ¿Qué confirma?",
   ["A) Fractura Le Fort I", "B) Fractura Le Fort II", "C) Fractura bicondílea inestable", "D) Fractura mandibular bilateral de las ramas horizontales, inestable"],
   "D) Fractura mandibular BILATERAL de las RAMAS HORIZONTALES, inestable.",
   ["Cómo leer la imagen: DOS líneas de fractura, una en cada rama horizontal, con el fragmento anterior (central) DESPLAZADO; los CÓNDILOS ni se ven → fuera C",
    "❌ A y B) Le Fort son del maxilar (I = maxilar flotante; II = cruza maxilar y órbita), no de la mandíbula"],
   fimg=["OR_T6_MIR2024_img2_TC_fractura_mandibula.png"])

k(D, T, "Fractura de CÓNDILO mandibular (MIR 23, 58): hacia dónde se desvía el mentón al abrir, en qué lado queda la mordida abierta, «silencio condilar» y por qué se desvía.",
  "MENTÓN HACIA EL LADO LESIONADO al abrir · MORDIDA ABIERTA en el lado SANO · SILENCIO CONDILAR: al palparlo, el cóndilo roto no se mueve · parestesias de dientes o labio del mismo lado · Por qué: cada cóndilo avanza tirado por su PTERIGOIDEO LATERAL; el sano avanza y el roto no → la mandíbula gira hacia el roto.",
  ["Así lo preguntó el MIR 2023 #58: niño de 5 años con herida en el mentón suturada y, 5 días después, limitación y desviación de la apertura → fractura de CÓNDILO",
   "Así lo preguntó el MIR 2021 #59: niño de 9 años con golpe en el mentón, dificultad para abrir y maloclusión → CÓNDILO (cayó en 2019, 2021 y 2023)"],
  mnemo="El mentón señala al cóndilo roto (igual en la anquilosis).",
  det="Niño + golpe en el MENTÓN + días después no abre bien o abre desviado = fractura de cóndilo.")

kc(D, TC, "Caso (MIR 2019 #112, reescrita) · Caída con golpe en el MENTÓN: MORDIDA ABIERTA LATERAL DERECHA y desviación de la mandíbula a la IZQUIERDA al abrir. ¿Sospecha?",
   ["A) Fractura Le Fort I", "B) Fractura del ángulo mandibular derecho", "C) Fractura del arco cigomático izquierdo", "D) Fractura del cóndilo mandibular izquierdo"],
   "D) Fractura del CÓNDILO IZQUIERDO.",
   ["El mentón señala al cóndilo roto (izquierda) y la mordida abierta queda en el lado SANO (derecha)",
    "❌ A y C) maloclusión + desviación al abrir = mandíbula, no tercio medio ni arco cigomático · ❌ B) el ángulo derecho no explica la desviación a la izquierda"])

k(D, T, "Fractura de órbita en ESTALLIDO («blow-out»): frecuencia, mecanismo, paredes que se rompen (MIR 16, 207) y los 5 datos clínicos (MIR 17, 112; 18, 199).",
  "La fractura orbitaria MÁS FRECUENTE · golpe ROMO en el borde (PELOTAZO) → sube la presión → revientan las paredes FINAS: SUELO (maxilar) y PARED MEDIAL (lámina papirácea) · Clínica: 1) HEMATOMA palpebral 2) CREPITACIÓN (aire de los senos) 3) HIPOESTESIA INFRAORBITARIA (mejilla y labio superior) si se rompe el suelo (MIR 17, 112) 4) ENOFTALMOS (el contenido cae al seno) 5) DIPLOPÍA por ATRAPAMIENTO muscular (MIR 18, 199): recto inferior → al MIRAR ARRIBA.",
  ["Así lo preguntó el MIR 2018 #99: ante un golpe directo en la órbita, CIERTO = puede estallar el SUELO con DIPLOPÍA y ENOFTALMOS (el óptico casi nunca se afecta; la Le Fort I no es de golpes orbitarios; el globo rara vez estalla)"])

k(D, T, "Fracturas de ÓRBITA: hematoma unilateral vs «en antifaz» (MIR 12, 167), pruebas, por qué llevan ANTIBIÓTICO, cuándo se operan; y la fractura del ARCO CIGOMÁTICO.",
  "Hematoma de UN ojo = ÓRBITA (MIR 12, 167); de LOS DOS «en ANTIFAZ» = maxilar (Le Fort II-III) o base del cráneo · TC + descartar perforación del globo + exploración neurológica · AINE + ANTIBIÓTICO (evita CELULITIS ORBITARIA: la órbita comunica con los senos) · CIRUGÍA si DIPLOPÍA o ENOFTALMOS · ARCO CIGOMÁTICO roto → TRISMUS (choca con la apófisis CORONOIDES); malar roto → mejilla hundida.", [])

# ───────────── B2 · ORBITOMALARES, LE FORT Y TUMORES ─────────────
k(D, T, "Fractura ORBITOMALAR (cigomática): frecuencia, 4 suturas del cigomático, tríada, signo palpable, evolución del ojo y complicación más frecuente (MIR 22, 60).",
  "2.ª fractura facial más frecuente (tras los huesos propios nasales) · se rompen las 4 SUTURAS (frontal → pared lateral de órbita; esfenoides → pared posterior; MAXILAR → reborde infraorbitario, por donde pasa el NERVIO INFRAORBITARIO; temporal → arco) = fractura «en TRÍPODE» · TRÍADA: HIPOESTESIA INFRAORBITARIA + HIPOSFAGMA + EQUIMOSIS PALPEBRAL; ESCALÓN palpable en el reborde · Al inicio exoftalmos (edema) y diplopía que cede en 48-72 h; después ENOFTALMOS = complicación MÁS FRECUENTE.",
  ["ENOFTALMOS INMEDIATO = suelo muy roto → descartar daño del ÓPTICO y atrapamiento del recto inferior",
   "Así lo preguntó el MIR 2022 #60: complicación más frecuente de una fractura órbito-malar → ENOFTALMOS (no anquilosis, que es del cóndilo; no maloclusión, que es de mandíbula y Le Fort)",
   "Caso: puñetazo en el pómulo con hiposfagma, equimosis, mejilla y labio acorchados, escalón infraorbitario y DIENTES QUE ENCAJAN → orbitomalar"],
  img=["OR_T6_fig2_cigomatico.png"], pista="La orbitomalar NO afecta a la oclusión.")

k(D, T, "Fractura ORBITOMALAR: prueba, 3 indicaciones de cirugía y cuándo conservador · Traumatismo facial: orden de evaluación, LCR por nariz u oído y qué par NO da ptosis (MIR 2017 #112).",
  "TC · CIRUGÍA si: 1) DIPLOPÍA > 72 h 2) ASIMETRÍA facial 3) DIFICULTAD para ABRIR la boca · conservador: deformidad leve o ancianos sin secuelas · TRAUMA FACIAL: 1.º VÍA AÉREA, VASOS y COLUMNA CERVICAL; 2.º esqueleto: OJO y PARES · LCR por nariz u oído = fractura de BASE DE CRÁNEO.",
  ["Así lo preguntó el MIR 2017 #112: FALSO que aparezca PTOSIS por lesión del VII (el VII cierra el ojo: su lesión da que NO se cierre); la ptosis es del III o del simpático (Horner); sí pueden aparecer Horner, anisocoria (III) e hipoestesia de la mejilla (infraorbitario)"])

k(D, T, "Clasificación de LE FORT: trazo y clínica de la I, la II y la III. ¿Cuál da hematoma «en antifaz» y enoftalmos?",
  "LE FORT I: HORIZONTAL BAJA sobre los dientes → «MAXILAR FLOTANTE»: maloclusión + limitación de apertura · LE FORT II: PIRAMIDAL, cruza maxilar y ÓRBITA → ENOFTALMOS (complicación más frecuente), diplopía, HEMATOMA BILATERAL «EN ANTIFAZ» · LE FORT III: HORIZONTAL ALTA (cigomáticos + órbitas) → DISYUNCIÓN CRANEOFACIAL; rara y muy grave · TC; antiinflamatorios + antibiótico + reconstrucción (urgente si amenaza la vida).",
  ["Caso: moto con antifaz, maloclusión, diplopía y enoftalmos; al traccionar los incisivos se mueven maxilar y NARIZ juntos, no los pómulos → LE FORT II"],
  img=["OR_T6_fig3_LeFort.png"],
  mnemo="I = se suelta la arcada · II = se suelta una pirámide (nariz + maxilar, con los ojos) · III = se suelta toda la cara.")

kc(D, TC, "Caso (MIR 2020 #11, reescrita) · Joven de 15 años con TUMORACIÓN ÓSEA MALAR izquierda DEFORMANTE con afectación orbitaria externa, de AÑOS de evolución. TC (imagen). ¿Diagnóstico más probable?",
   ["A) Granuloma eosinófilo", "B) Metástasis ósea", "C) Displasia fibrosa", "D) Hiperparatiroidismo"],
   "C) DISPLASIA FIBROSA.",
   ["Imagen: malar izquierdo ENSANCHADO con aspecto «en VIDRIO ESMERILADO» (tejido fibroso + hueso inmaduro), frente al lado sano",
    "Displasia fibrosa: MUJERES ADOLESCENTES; asintomática hasta que deforma y duele (años); prueba más RÁPIDA: GAMMAGRAFÍA; EXTENSIÓN: TC; tratamiento: fijar el hueso, los graves con varias cirugías",
    "❌ A) granuloma eosinófilo → lítico y de evolución corta · ❌ B) metástasis → no encaja con edad ni evolución · ❌ D) hiperparatiroidismo → lesiones múltiples con calcio alto"],
   fimg=["OR_T6_MIR2020_img11_displasia_fibrosa.png"],
   pista="Adolescente con bulto óseo que deforma el pómulo o la mandíbula desde hace años = displasia fibrosa.")

k(D, T, "Tumores de los MAXILARES: quiste vs pseudoquiste, benignos y malignos, qué se trata con CURETAJE y qué necesita RESECCIÓN CON MÁRGENES (MIR 18, 124); MIXOMA y QUERATOQUISTE.",
  "Raros · QUISTE = CON epitelio; PSEUDOQUISTE = sin epitelio; pseudotumores: displasia fibrosa, granuloma central de células gigantes · Benignos: osteogénicos (osteoma, osteoma osteoide, fibroma osificante, osteoblastoma) y odontogénicos (odontoma, AMELOBLASTOMA, MIXOMA…) · Malignos: OSTEOSARCOMA y METÁSTASIS · CURETAJE/resección simple: QUISTES, pseudoquistes, pseudotumores, ADENOMATOIDE y OSTEOBLASTOMA · CON MÁRGENES: el resto de osteogénicos y odontogénicos (osteosarcoma, MIXOMA, queratoquiste).",
  ["MIXOMA (y adenoide quístico): benignos pero AGRESIVOS → resección con 2 cm de margen + reconstrucción",
   "QUERATOQUISTE: recidiva mucho → enucleación + solución de CARNOY",
   "Así lo preguntó el MIR 2018 #24: no basta el curetaje en el MIXOMA ODONTOGÉNICO (sí basta en adenomatoide, osteoblastoma y granuloma eosinófilo)"],
  mnemo="Curetaje solo para los Quistes y los dos Amables: Adenomatoide y osteoBlastoma.")

# ───────────── B3 · RECONSTRUCCIÓN Y REPASO DE AUDIOMETRÍA ─────────────
k(D, T, "RECONSTRUCCIÓN facial: INJERTO vs COLGAJO, colgajo LOCAL vs LIBRE (ejemplos), cuándo se reconstruye y qué ayuda hoy.",
  "INJERTO: UN tejido SIN vasos propios, vive del LECHO → defectos simples (hueso máx. 5 cm) · COLGAJO: VARIOS tejidos con su PROPIO EJE VASCULAR → defectos grandes · LOCAL: de al lado, SIN cortar los vasos (frente con la arteria SUPRATROCLEAR para la nariz) · LIBRE: de lejos, se CORTAN y COSEN sus vasos (PERONÉ con piel = osteocutáneo para MEDIA MANDÍBULA; peronea → TIROIDEA SUPERIOR) · Se quita y reconstruye en la MISMA operación, con planificación virtual y guías 3D.",
  ["Caso: media mandíbula reconstruida con peroné + piel + su arteria conectada a la tiroidea superior → COLGAJO LIBRE OSTEOCUTÁNEO"],
  mnemo="El injerto come del vecino; el colgajo trae su comida · el local no corta la manguera; el libre la corta y la reconecta.")

k(D, T, "AUDIOMETRÍA: símbolos de la vía AÉREA y la ÓSEA de cada oído, valores normales y cómo distinguir hipoacusia de TRANSMISIÓN, NEUROSENSORIAL y MIXTA.",
  "AÉREA: O = DERECHO, X = IZQUIERDO · ÓSEA: < = DERECHO, > = IZQUIERDO · Normal: umbral 0-20 dB (más ABAJO = más sordo) · TRANSMISIÓN: ósea NORMAL y aérea baja (GAP) · NEUROSENSORIAL: las DOS bajan JUNTAS (sin gap) · MIXTA: las dos bajan y la aérea MÁS (gap + ósea alterada).",
  ["Gap = diferencia aérea-ósea > 10-15 dB: componente de transmisión (oído externo o medio)",
   "La vía ósea mide el oído INTERNO; la aérea, todo el camino"],
  img=["OR_mnemo_audiometria.png"],
  mnemo="En el aire hay OXígeno (O y X = aérea); la O parece una D (derecho).")

k(D, T, "Lee las DOS audiometrías de la imagen (figuras del manual de OR T1): ¿qué oído es cada una y qué tipo de hipoacusia tiene?",
  "A: símbolos O y < → oído DERECHO; aérea y ósea caen JUNTAS, sin gap → NEUROSENSORIAL · B: símbolos X y > → oído IZQUIERDO; la ósea ya está baja (daño neurosensorial) y la aérea AÚN MÁS (gap) → MIXTA.",
  ["En la transmisión pura la ósea sería NORMAL; en la neurosensorial pura no habría gap"],
  img=["OR_audiometria_A.png", "OR_audiometria_B.png"])

faltan = check('16 Otorrinolaringologia::(Top 03) T6 Patologia maxilofacial', 'cards_OR_T6.json')
