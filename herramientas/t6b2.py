# -*- coding: utf-8 -*-
# OR T6 B2 (3 dic): orbitomalares, Le Fort, tumores y pseudotumores de los maxilares. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"LCR": "líquido cefalorraquídeo"})
D = "MIR::Otorrinolaringologia::(Top 03) T6 Patologia maxilofacial::B2 Orbitomalares, Le Fort y tumores"
T = "OR_T6 B2"
HIPO = ("hiposfagma", "hemorragia bajo la conjuntiva")

c2(D, T, "Hueso CIGOMÁTICO: sus 4 suturas, qué forma cada una y qué nervio pasa por la cigomático-maxilar.",
   "FRONTAL: pared LATERAL de la órbita. ESFENOIDES: pared POSTERIOR y lateral de la órbita. MAXILAR: REBORDE INFRAORBITARIO y pared anterior del seno maxilar (por aquí pasa el NERVIO INFRAORBITARIO, rama del trigémino). TEMPORAL: ARCO CIGOMÁTICO.",
   [], img=["OR_T6_fig2_cigomatico.png"])
c2(D, T, "Fractura ORBITOMALAR: tríada clínica, signo palpable, evolución del ojo y qué indica un enoftalmos INMEDIATO. ¿Complicación más frecuente?",
   "TRÍADA: HIPOESTESIA del nervio INFRAORBITARIO + HIPOSFAGMA + EQUIMOSIS PALPEBRAL; se palpa un ESCALÓN en el reborde infraorbitario. Al inicio EXOFTALMOS (inflamación) con diplopía que cede en 48-72 h; después ENOFTALMOS con diplopía tardía (al mirar arriba o abajo). ENOFTALMOS INMEDIATO = fractura GRANDE del SUELO → descartar daño del nervio ÓPTICO y atrapamiento del RECTO INFERIOR.",
   [], pista="Complicación MÁS FRECUENTE de la fractura orbitomalar: ENOFTALMOS (MIR 22, 60).", siglas=[HIPO])
c2(D, T, "Fractura ORBITOMALAR: ¿afecta a la oclusión? Prueba diagnóstica, 3 indicaciones de cirugía y cuándo es conservador. ¿Qué pasa si se hunde el arco cigomático?",
   "NO afecta a la OCLUSIÓN dental (diferencia con mandíbula y Le Fort). Prueba: TC. CIRUGÍA si: 1) DIPLOPÍA que sigue > 72 h 2) ASIMETRÍA facial 3) DIFICULTAD para ABRIR la boca. Conservador: deformidad leve sin otros síntomas o ancianos sin secuelas limitantes.",
   ["Arco cigomático hundido → deformidad/asimetría y, si choca con la apófisis CORONOIDES, dificultad para abrir o cerrar."])
c2(D, T, "Traumatismo FACIAL: orden de evaluación y qué significa la rinolicuorrea u otolicuorrea.",
   "1) VÍA AÉREA, VASOS importantes y COLUMNA CERVICAL. 2) Esqueleto facial: OJO (globo, movilidad, agudeza visual) y PARES CRANEALES. Salida de LCR por nariz u oído = FRACTURA DE LA BASE DEL CRÁNEO.", [])
c2(D, T, "Clasificación de LE FORT (tercio medio): trazo y clínica de la I, la II y la III. ¿Cuál da hematoma «en antifaz» y enoftalmos?",
   "LE FORT I: HORIZONTAL BAJA, justo encima de los dientes → «MAXILAR FLOTANTE»: limitación de la apertura + MALOCLUSIÓN. LE FORT II: OBLICUA en PIRÁMIDE, cruza maxilar y ÓRBITA → ENOFTALMOS (la complicación más frecuente), diplopía, alteraciones visuales, HEMATOMA BILATERAL «EN ANTIFAZ». LE FORT III: HORIZONTAL ALTA (cigomático + órbitas) → DISYUNCIÓN CRANEOFACIAL; rarísima y muy grave.",
   ["Diagnóstico definitivo: TC. Tratamiento: antiinflamatorios + antibiótico + reconstrucción quirúrgica (urgente si la inestabilidad amenaza la vida)."],
   img=["OR_T6_fig3_LeFort.png"],
   mnemo="De abajo arriba: I = se suelta la arcada dental · II = se suelta una pirámide (nariz + maxilar, con los ojos) · III = se suelta toda la cara.",
   recuerda="Hematoma de UN ojo = fractura de ÓRBITA; de LOS DOS («antifaz») = maxilar (Le Fort II-III) o base del cráneo.")
c2(D, T, "DISPLASIA FIBROSA de los maxilares: paciente, qué le pasa al hueso, clínica, prueba más rápida, prueba de extensión y tratamiento.",
   "MUJERES ADOLESCENTES. El hueso se sustituye por TEJIDO FIBROSO + HUESO INMADURO (en huesos en crecimiento; en ORL: cráneo y mandíbula). ASINTOMÁTICA hasta que al crecer da DEFORMIDAD y DOLOR (años de evolución). Más RÁPIDA: GAMMAGRAFÍA; EXTENSIÓN: TC. Tratamiento: FIJAR el hueso; los graves, varias cirugías (MIR 20, 11).",
   [], det="Adolescente con bulto óseo que deforma el pómulo o la mandíbula desde hace AÑOS = displasia fibrosa.")
c2(D, T, "Tumores y pseudotumores de los MAXILARES: frecuencia, síntomas, quiste vs pseudoquiste, y cuáles son los benignos y malignos principales.",
   "RAROS (< 3 % de cabeza y cuello) y casi todos BENIGNOS; dolor, deformidad, tumefacción o ÚLCERA en la encía (± mentón anestesiado si infiltran el nervio). QUISTE = cavidad CON epitelio; PSEUDOQUISTE = SIN epitelio; PSEUDOTUMORES: displasia fibrosa, granuloma central de células gigantes.",
   ["Benignos osteogénicos: osteoma, osteoma osteoide, fibroma osificante, osteoblastoma. Benignos odontogénicos: odontoma, AMELOBLASTOMA, tumor epitelial calcificante, MIXOMA.",
    "Malignos: OSTEOSARCOMA y METÁSTASIS (mama, pulmón…)."])
c2(D, T, "Tumores de los MAXILARES: qué se trata con RESECCIÓN SIMPLE/CURETAJE, qué necesita RESECCIÓN CON MÁRGENES, y qué se hace con el MIXOMA y el QUERATOQUISTE.",
   "SIMPLE/CURETAJE (no malignos, cápsula regular): TODOS los QUISTES (enucleación + legrado), pseudoquistes, pseudotumores, tumor ODONTOGÉNICO ADENOMATOIDE y OSTEOBLASTOMA. CON MÁRGENES (compleja): TODOS los osteogénicos y odontogénicos MENOS osteoblastoma y adenomatoide (osteosarcoma, mixoma, queratoquiste) (MIR 18, 124).",
   ["MIXOMA quístico y adenoide quístico: benignos pero AGRESIVOS → resección mandibular con 2 cm de MARGEN + reconstrucción con colgajo.",
    "QUERATOQUISTE odontogénico: RECIDIVA mucho → enucleación + solución de CARNOY (fijador que coagula proteínas).",
    "Compleja MARGINAL (no cambia la forma del hueso, sin reconstrucción) vs SEGMENTARIA (siempre con reconstrucción)."],
   mnemo="«Curetaje solo para los Quistes y los dos Amables: Adenomatoide y osteoBlastoma»; Mixoma y Queratoquiste = «quistes con mala leche».",
   trampa="El margen de 2 cm NO es de la resección simple: es del mixoma/adenoide quístico (excepción que necesita resección amplia).")
# --- Casos
case(D, T + " caso", "Caso (MIR 2022 #60, reescrita) · 20 años, accidente de bicicleta; TC: fractura del tercio medio facial en la región ÓRBITO-MALAR. Una de sus complicaciones más frecuentes es:",
     ["A) Anquilosis temporomandibular", "B) Maloclusión dental", "C) Pseudoartrosis nasoetmoidal", "D) ENOFTALMOS"],
     "D) ENOFTALMOS.",
     ["Paso a paso: la región orbitomalar incluye el SUELO y la pared lateral de la órbita → el contenido orbitario cae al seno → el ojo se HUNDE.",
      "A: la anquilosis viene de fracturas de CÓNDILO no tratadas (mandíbula). B: la orbitomalar NO afecta a la oclusión (es típica de mandíbula y Le Fort). C: no es una complicación típica."])
case(D, T + " caso", "Caso (propia) · Varón de 24 años, accidente de moto: hematoma BILATERAL «en antifaz», MALOCLUSIÓN, diplopía y ENOFTALMOS derecho; al traccionar los incisivos superiores se mueven el MAXILAR y la NARIZ juntos, no los pómulos. ¿Fractura?",
     ["A) Le Fort I", "B) Le Fort II", "C) Le Fort III", "D) Blow-out aislado"],
     "B) LE FORT II (piramidal).",
     ["Se mueve una PIRÁMIDE (maxilar + nariz) y hay clínica ORBITARIA (enoftalmos, diplopía, antifaz) → II. En la I solo se movería la arcada dental, sin ojos; en la III se movería toda la cara con los pómulos. El blow-out no da maloclusión."])
case(D, T + " caso", "Caso (MIR 2020 #11, reescrita) · Joven de 15 años con TUMORACIÓN ÓSEA MALAR izquierda DEFORMANTE con afectación orbitaria externa, de AÑOS de evolución. TC. ¿Diagnóstico más probable?",
     ["A) Granuloma eosinófilo", "B) Metástasis ósea", "C) DISPLASIA FIBROSA", "D) Hiperparatiroidismo"],
     "C) DISPLASIA FIBROSA.",
     ["En la TC: el hueso malar izquierdo está ENSANCHADO, con una mezcla de tejido fibroso y óseo inmaduro (aspecto «en vidrio esmerilado»), comparado con el lado derecho.",
      "Adolescente + años de evolución + deformidad = displasia fibrosa. Metástasis: edad y evolución no encajan. Granuloma eosinófilo: lesión lítica de evolución más corta."],
     fimg=["OR_T6_MIR2020_img11_displasia_fibrosa.png"])
case(D, T + " caso", "Caso (MIR 2018 #24, reescrita) · ¿En cuál de estas lesiones maxilares NO basta la enucleación o el curetaje y hay que hacer resección parcial o marginal?",
     ["A) Tumor odontogénico adenomatoide", "B) MIXOMA odontogénico", "C) Osteoblastoma", "D) Granuloma eosinófilo"],
     "B) MIXOMA odontogénico.",
     ["El mixoma es agresivo: se quita con margen de hueso más allá de los bordes radiológicos (el manual: 2 cm).",
      "A y D: se curan con curetaje. C: el osteoblastoma suele bastar con curetaje (algunos textos amplían)."])
case(D, T + " caso", "Caso (propia) · Mujer de 30 años, PUÑETAZO en el pómulo derecho: HIPOSFAGMA, equimosis palpebral, mejilla y labio superior ACORCHADOS y ESCALÓN en el reborde infraorbitario. Los dientes ENCAJAN BIEN. ¿Diagnóstico?",
     ["A) Fractura ORBITOMALAR (cigomática)", "B) Le Fort I", "C) Fractura de cóndilo", "D) Fractura de huesos propios nasales"],
     "A) Fractura ORBITOMALAR.",
     ["Paso a paso: golpe en el PÓMULO + TRÍADA (hipoestesia infraorbitaria + hiposfagma + equimosis palpebral) + ESCALÓN infraorbitario = orbitomalar.",
      "B y C: darían MALOCLUSIÓN y aquí los dientes encajan bien (la orbitomalar NO afecta a la oclusión). D: no explica el escalón ni la hipoestesia."],
     siglas=[HIPO])

save('cards_t6b2.json')
print(len(cards))
