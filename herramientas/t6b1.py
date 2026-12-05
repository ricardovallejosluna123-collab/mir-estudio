# -*- coding: utf-8 -*-
# OR T6 B1 (3 dic): ATM, anquilosis, fracturas de mandíbula y de órbita. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"ATM": "articulación temporomandibular", "AINE": "antiinflamatorios no esteroideos"})
D = "MIR::Otorrinolaringologia::(Top 03) T6 Patologia maxilofacial::B1 ATM y fracturas de mandibula y orbita"
T = "OR_T6 B1"

c2(D, T, "Patología de la ATM: a quién afecta, qué la predispone, síntomas típicos, prueba de imagen de elección (y por qué) y tratamiento.",
   "20-40 % de la población; MUJERES (3:1) de 15-45 años. Predisponen: ESTRÉS, ANSIEDAD, BRUXISMO. Síntoma principal: DOLOR articular; además OTALGIA REFLEJA, CHASQUIDO, LIMITACIÓN de apertura/cierre y MALOCLUSIÓN (MIR). Imagen: ortopantomografía y RM (DE ELECCIÓN: es la única que ve el DISCO).",
   ["Tratamiento CONSERVADOR eficaz en el 90 % (analgésicos, AINE, relajantes musculares, FÉRULAS); cirugía (artroscopia/abierta) solo si es refractaria."],
   img=["OR_T6_fig1_ATM.png"], pista="Otalgia con otoscopia NORMAL → mira ATM, dientes y faringe.")
c2(D, T, "ATM: tipos de patología (¿cuáles son las más frecuentes?) y qué es la LUXACIÓN ANTERIOR DEL MENISCO.",
   "INTRÍNSECAS (las MÁS frecuentes): disco mal colocado respecto al cóndilo. Leve: CLICK no doloroso. Grave: LUXACIÓN ANTERIOR DEL MENISCO (MIR 14, 211) → el disco se va hacia delante y hace de tope: DOLOR INTENSO + DIFICULTAD para ABRIR (solo permite la ROTACIÓN inicial). MUSCULARES (miofasciales): síndrome miofascial y bruxismo.", [])
c2(D, T, "ANQUILOSIS mandibular: qué es, causa principal, clínica (¿hacia dónde se desvía el mentón?) y tratamiento.",
   "FUSIÓN ósea o fibrosa de la ATM. Causa principal: TRAUMATISMOS (típico: fractura de cóndilo no tratada en un NIÑO). Clínica: LIMITACIÓN PROGRESIVA e INDOLORA de la apertura con el MENTÓN desviado HACIA EL LADO LESIONADO (MIR 25, 49). Tratamiento QUIRÚRGICO + rehabilitación: leve → resecar el tejido anquilótico; grave → PRÓTESIS articular.",
   [], det="Niño con golpe facial hace años + apertura cada vez menor y SIN dolor + mentón desviado = ANQUILOSIS de la ATM.")
c2(D, T, "Fracturas de MANDÍBULA: causas, patrón típico de un golpe lateral y signo estrella para sospecharlas.",
   "Tráfico y agresiones; más en hombres. Patrón: fractura DIRECTA del CUERPO del MISMO lado + fractura INDIRECTA del CÓNDILO del lado CONTRARIO. Golpe en el MENTÓN → uno o ambos cóndilos. Signo estrella (en dentados): MALOCLUSIÓN.", [])
c2(D, T, "Fractura de CÓNDILO mandibular: hacia dónde se desvía el mentón al abrir, en qué lado queda la mordida abierta, qué es el «silencio condilar» y por qué ocurre la desviación.",
   "Mentón HACIA EL LADO LESIONADO (MIR 23, 58). MORDIDA ABIERTA en el lado SANO. SILENCIO CONDILAR: al palparlo, el cóndilo roto NO se mueve. + parestesias de dientes o labio del mismo lado.",
   ["Por qué: al abrir, cada cóndilo avanza tirado por su PTERIGOIDEO LATERAL; el sano avanza y el roto no → la mandíbula gira hacia el lado roto."],
   mnemo="«El mentón señala al cóndilo roto» (igual en la anquilosis).",
   det="Niño + golpe en el MENTÓN (herida suturada) + días después no abre bien o abre desviado = FRACTURA DE CÓNDILO.")
c2(D, T, "Fracturas de MANDÍBULA: prueba que suele bastar, la mejor prueba, tratamiento habitual y las 4 situaciones de tratamiento conservador.",
   "Suele bastar la ORTOPANTOMOGRAFÍA; la MEJOR es la TC (diagnóstico y planificación, solo si hace falta). Tratamiento habitual: CIRUGÍA (reducción + osteosíntesis con PLACAS DE TITANIO). CONSERVADOR (fijación intermaxilar): 1) EDÉNTULOS 2) NIÑOS 3) fracturas ESTABLES no desplazadas 4) la mayoría de fracturas de CÓNDILO SIN limitación de la apertura.",
   [], trampa="La 4.ª situación conservadora que se olvida: la mayoría de fracturas de CÓNDILO que no limitan la apertura.",
   recuerda="En el niño, una fractura de cóndilo que pasa desapercibida puede alterar el crecimiento mandibular o acabar en ANQUILOSIS.")
c2(D, T, "Fractura de órbita en ESTALLIDO («blow-out»): frecuencia, mecanismo y qué paredes se rompen.",
   "La fractura orbitaria MÁS FRECUENTE. Golpe ROMO en el borde de la órbita (PELOTAZO) → sube la presión intraorbitaria → revientan las paredes más FINAS: SUELO (maxilar) y PARED MEDIAL (LÁMINA PAPIRÁCEA del etmoides) (MIR 16, 207). Comunica la órbita con los senos maxilar o etmoidal.", [])
c2(D, T, "Fractura «blow-out»: los 5 datos clínicos y el porqué de cada uno.",
   "1) HEMATOMA palpebral con edema 2) CREPITACIÓN (aire de los senos) 3) HIPOESTESIA INFRAORBITARIA (mejilla y labio superior ACORCHADOS) si se rompe el suelo (nervio infraorbitario; MIR 17, 112) 4) ENOFTALMOS (el contenido cae al seno) 5) DIPLOPÍA por ATRAPAMIENTO muscular (MIR 18, 199).",
   ["Si se atrapa el RECTO INFERIOR → diplopía al MIRAR HACIA ARRIBA. El nervio óptico casi nunca se afecta."])
c2(D, T, "Fracturas de órbita: hematoma uni- o bilateral, pruebas, tratamiento (¿por qué antibiótico?) y cuándo se operan. ¿Qué da la fractura del arco cigomático?",
   "Órbita → hematoma palpebral UNILATERAL (MIR 12, 167); maxilar superior (Le Fort) → BILATERAL «en ANTIFAZ». Pruebas: TC (y descartar perforación del globo) + exploración NEUROLÓGICA. Tratamiento: AINE + ANTIBIÓTICO (evita CELULITIS ORBITARIA por la comunicación con los senos). CIRUGÍA si DIPLOPÍA o ENOFTALMOS.",
   ["ARCO CIGOMÁTICO roto → TRISMUS (choca con la apófisis coronoides). MALAR roto → mejilla hundida."])
c2(D, T, "Fracturas ORBITOMALARES: posición en frecuencia y patrón típico.",
   "2.ª fractura facial más frecuente (tras los HUESOS PROPIOS NASALES). Se rompen las 4 SUTURAS del CIGOMÁTICO (frontal, temporal, maxilar, esfenoides) = fractura «TRIPOIDEA» o «en TRÍPODE».",
   [], img=["OR_T6_fig2_cigomatico.png"], recuerda="Su complicación más frecuente es el ENOFTALMOS (MIR 22, 60; se amplía en B2).")
# --- Casos
case(D, T + " caso", "Caso (MIR 2025 #49, reescrita) · Niño con traumatismo facial NO TRATADO hace 3 años; ahora LIMITACIÓN PROGRESIVA de la apertura oral y MENTÓN DESVIADO. ¿Qué hay que descartar?",
     ["A) Fractura antigua Le Fort I", "B) Displasia fibrosa (pedir TC)", "C) Osteocondroma del cóndilo", "D) Anquilosis temporomandibular"],
     "D) ANQUILOSIS temporomandibular.",
     ["Golpe antiguo → hemartros del cóndilo → tejido fibroso que fusiona la ATM; limitación lenta, sin dolor, mentón hacia el lado lesionado.",
      "A: Le Fort I es del tercio medio, sin clínica mandibular. B: la displasia fibrosa deforma el hueso, sin antecedente traumático. C: el osteocondroma da asimetría, no necesariamente limitación, y no hay trauma."])
case(D, T + " caso", "Caso (MIR 2024 #2, reescrita) · Caída de bicicleta con golpe en la REGIÓN ANTERIOR de la mandíbula. TC en 3D vista desde la base del cráneo. ¿Qué confirma?",
     ["A) Le Fort I", "B) Le Fort II", "C) Fractura bicondílea inestable", "D) Fractura bilateral de las RAMAS HORIZONTALES, inestable"],
     "D) Fractura mandibular BILATERAL de las RAMAS HORIZONTALES, inestable.",
     ["Cómo leer la imagen: se ven DOS líneas de fractura, una en cada rama horizontal, y el fragmento central (parte anterior de la mandíbula) DESPLAZADO. Los CÓNDILOS ni siquiera se ven → fuera C.",
      "Le Fort I separa el maxilar del resto de la cara («maxilar flotante»); Le Fort II cruza el maxilar y la órbita (alteraciones oculares). Ninguna es mandibular."],
     fimg=["OR_T6_MIR2024_img2_TC_fractura_mandibula.png"])
case(D, T + " caso", "Caso (MIR 2023 #58, reescrita) · Niño de 5 años, caída de bici con golpe facial sin pérdida de conciencia; en urgencias solo le suturan una HERIDA EN EL MENTÓN. A los 5 días: LIMITACIÓN y DESVIACIÓN de la apertura bucal. ¿Diagnóstico más probable?",
     ["A) Fractura tipo Le Fort", "B) Fractura combinada de mandíbula y maxilar", "C) Fractura de CÓNDILO mandibular", "D) Fractura de sínfisis y rama horizontal"],
     "C) Fractura de CÓNDILO mandibular.",
     ["Paso a paso: 1) golpe en el MENTÓN → la fuerza viaja hacia atrás y rompe los CÓNDILOS (fractura indirecta); 2) DESVIACIÓN al abrir = un cóndilo no avanza → cóndilo; 3) LIMITACIÓN de apertura = la ATM no funciona.",
      "A y B: el tercio medio (maxilar) no da desviación mandibular y el golpe fue en el mentón. D: la sínfisis/rama horizontal darían dolor y movilidad del fragmento en la zona del golpe, no desviación de la apertura."],
     pista="Niño + golpe en el mentón + apertura limitada o desviada = CÓNDILO (cayó en 2019, 2021 y 2023).")
case(D, T + " caso", "Caso (MIR 2019 #112, reescrita) · Caída con golpe en el MENTÓN: MORDIDA ABIERTA en el lado DERECHO y desviación de la mandíbula a la IZQUIERDA al abrir. ¿Sospecha?",
     ["A) Le Fort I", "B) Fractura del ángulo mandibular derecho", "C) Fractura del arco cigomático izquierdo", "D) Fractura del CÓNDILO mandibular IZQUIERDO"],
     "D) Fractura del CÓNDILO IZQUIERDO.",
     ["El mentón señala al cóndilo roto (izquierda) y la mordida abierta queda en el lado SANO (derecha).",
      "A y C: maloclusión + desviación al abrir = mandíbula, no tercio medio ni arco cigomático."])
case(D, T + " caso", "Caso (MIR 2018 #99, reescrita) · Ante un traumatismo DIRECTO sobre la órbita, ¿qué es CIERTO?",
     ["A) Es frecuente atrapar el nervio óptico, con diplopía", "B) Puede estallar el SUELO de la órbita con DIPLOPÍA y ENOFTALMOS", "C) Es frecuente la Le Fort I", "D) Riesgo muy elevado de estallido del globo"],
     "B) Estallido del SUELO orbitario con DIPLOPÍA y ENOFTALMOS.",
     ["Se rompen las paredes más finas (suelo y medial). Suelo → enoftalmos (el globo desciende), diplopía al MIRAR ARRIBA (recto inferior atrapado) e hipoestesia de la mejilla (infraorbitario).",
      "A: la diplopía es por atrapamiento MUSCULAR; el óptico casi nunca se afecta (si ocurre, puede dejar ciego). C: Le Fort I no se da en golpes orbitarios aislados. D: el globo rara vez se afecta."])
case(D, T + " caso", "Caso (MIR 2017 #112, reescrita) · En un traumatismo facial, es FALSO que pueda aparecer:",
     ["A) Síndrome de Horner", "B) PTOSIS palpebral por lesión del VII par", "C) Anisocoria por lesión del III par", "D) Hipoestesia de la mejilla por lesión del infraorbitario"],
     "B) Falso: el VII par (facial) mueve el ORBICULAR, que CIERRA el ojo; su lesión da que el ojo NO se cierre, no ptosis.",
     ["La PTOSIS viene del III par (elevador del párpado) o del SIMPÁTICO (músculo de Müller → Horner).",
      "A y C posibles: un trauma del vértice orbitario puede dañar el simpático y el III par (salen por la fisura orbitaria superior). D: fractura del suelo → nervio infraorbitario."],
     siglas=[("III / VII par", "nervio motor ocular común / nervio facial")])
c2(D, T + " sorpresa", "🎁 Sorpresa (MIR 2021 #59) · Niño de 9 años con golpe DIRECTO en el MENTÓN, DIFICULTAD para abrir la boca y MALOCLUSIÓN. ¿Qué descartar primero? A) Le Fort I · B) Fractura conminuta de ambas ramas horizontales · C) Fractura de CÓNDILO · D) Fractura en tallo verde de la sínfisis.",
   "C) Fractura de CÓNDILO mandibular.",
   ["Casi igual a la del MIR 2019. Aquí no dicen desviación (no siempre aparece), pero golpe en mentón + apertura difícil + maloclusión = cóndilo.",
    "Importa en niños porque puede alterar el CRECIMIENTO mandibular."])

save('cards_t6b1.json')
print(len(cards))
