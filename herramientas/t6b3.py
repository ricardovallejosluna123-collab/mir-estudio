# -*- coding: utf-8 -*-
# OR T6 B3 (4 dic): reconstrucción facial + repaso de Otorrino con reglas del manual. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"dB": "decibelios (intensidad)", "Hz": "hercios (frecuencia: grave o agudo)"})
D = "MIR::Otorrinolaringologia::(Top 03) T6 Patologia maxilofacial::B3 Reconstruccion y repaso de Otorrino"
T = "OR_T6 B3"

c2(D, T, "Reconstrucción facial: INJERTO vs COLGAJO. ¿Qué lleva cada uno, de dónde se nutre y para qué defecto se usa?",
   "INJERTO: UN solo tejido (piel, grasa o hueso), SIN vasos propios → vive de la sangre del LECHO → defectos SIMPLES. COLGAJO: VARIOS tejidos (fascia, músculo, piel, hueso) con su PROPIO EJE VASCULAR → defectos GRANDES o complejos.",
   ["Injerto de HUESO: máximo 5 cm (más grande no sobrevive solo con la sangre del lecho). Ejemplo: hueso de CADERA atornillado en un defecto de mandíbula."],
   mnemo="«El injerto come del vecino; el colgajo trae su propia comida (sus vasos)».")
c2(D, T, "Colgajo LOCAL vs colgajo LIBRE: ¿qué pasa con sus vasos? Ejemplo del manual de cada uno.",
   "LOCAL: se saca de AL LADO y se gira o avanza SIN CORTAR sus vasos. Ej.: piel de la FRENTE con la arteria SUPRATROCLEAR para la PUNTA o el ALA de la nariz. LIBRE: se saca de LEJOS, se CORTAN sus vasos y se COSEN (anastomosan) a vasos del cuello. Ej.: PERONÉ con piel (osteocutáneo) para MEDIA MANDÍBULA; arteria peronea → arteria TIROIDEA SUPERIOR.",
   [], mnemo="«El local no corta la manguera; el libre la corta y la vuelve a conectar».")
c2(D, T, "Reconstrucción en cirugía maxilofacial: ¿en qué momento se hace y qué herramientas ayudan hoy?",
   "Se QUITA y se RECONSTRUYE en la MISMA operación (menos tiempo y secuelas), con tejido lo más parecido posible. Ayudan la PLANIFICACIÓN VIRTUAL y las GUÍAS impresas en 3D (muy precisas porque el hueso es duro y predecible).", [])
c2(D, T, "Audiometría: ¿qué símbolos son vía AÉREA y cuáles vía ÓSEA? ¿Cuál es el oído derecho y cuál el izquierdo?",
   "AÉREA: O = DERECHO, X = IZQUIERDO. ÓSEA: < = DERECHO, > = IZQUIERDO.",
   ["Normal: umbral de 0-20 dB; cuanto más ABAJO la línea, más sordo."],
   img=["OR_mnemo_audiometria.png"],
   mnemo="«En el aire hay OXígeno» (O y X = aérea); la O parece una D (Derecho); la ósea es una carita con orejas: < oreja derecha, > oreja izquierda.")
c2(D, T, "Audiometría: cómo distinguir hipoacusia de TRANSMISIÓN, NEUROSENSORIAL y MIXTA.",
   "TRANSMISIÓN: ósea NORMAL, aérea BAJA (hay gap). NEUROSENSORIAL: las DOS bajan JUNTAS (sin gap). MIXTA: las DOS bajan, pero la AÉREA MÁS (gap + ósea alterada).",
   ["Gap = diferencia entre la vía aérea y la ósea (> 10-15 dB): indica un componente de transmisión (oído externo o medio)."],
   recuerda="La vía ósea mide el oído INTERNO; la aérea mide TODO el camino. Si la ósea está mal = hay daño neurosensorial.")
c2(D, T, "Fármacos OTOTÓXICOS: los 7 de la regla del manual.",
   "QUINIDINA, diuréticos de ASA, ERITROMICINA, AMINOGLUCÓSIDOS, PLATINOS (cisplatino, carboplatino), VANCOMICINA y SALICILATOS.",
   ["Dan hipoacusia NEUROSENSORIAL BILATERAL, sobre todo de AGUDOS. Al juntar dos ototóxicos (p. ej. cisplatino + aminoglucósido) el riesgo se suma."],
   img=["OR_T1_mnemo_ototoxicos.png"],
   mnemo="«QUIen OSA ERIrme A MI con PLATINO del VANCO SALmantino».")
c2(D, T, "Escotomas audiométricos: ¿en qué frecuencia sale el de la OTOSCLEROSIS y el del TRAUMA ACÚSTICO?",
   "OTOSCLEROSIS: 2.000 Hz (escotoma de Carhart, en la vía ósea). TRAUMA ACÚSTICO: 4.000 Hz.",
   [], img=["OR_T1_mnemo_escotomas_2000_4000.png"],
   mnemo="«Oto2clerosis = 2.000; Trauma 4cústico = 4.000».")
# --- Casos
case(D, T + " caso", "Caso (propia, figura del manual de OR T1) · Mira la audiometría. ¿Qué oído es y qué tipo de hipoacusia tiene?",
     ["A) Oído derecho, transmisión", "B) Oído DERECHO, NEUROSENSORIAL", "C) Oído izquierdo, neurosensorial", "D) Oído izquierdo, mixta"],
     "B) Oído DERECHO, hipoacusia NEUROSENSORIAL.",
     ["Cómo leerla: símbolos O (aérea derecha) y < (ósea derecha) → oído DERECHO. Las dos líneas bajan JUNTAS, sin gap → neurosensorial."],
     fimg=["OR_audiometria_A.png"])
case(D, T + " caso", "Caso (propia, figura del manual de OR T1) · Mira la audiometría. ¿Qué oído es y qué tipo de hipoacusia tiene?",
     ["A) Oído derecho, mixta", "B) Oído izquierdo, transmisión pura", "C) Oído IZQUIERDO, MIXTA", "D) Oído izquierdo, neurosensorial pura"],
     "C) Oído IZQUIERDO, hipoacusia MIXTA.",
     ["Cómo leerla: símbolos X (aérea izquierda) y > (ósea izquierda) → oído IZQUIERDO. La ósea YA está baja (daño neurosensorial) y la aérea está AÚN MÁS abajo (gap = componente de transmisión) → MIXTA.",
      "B: en la transmisión pura la ósea sería normal. D: en la neurosensorial pura no habría gap."],
     fimg=["OR_audiometria_B.png"])
case(D, T + " caso", "Caso (propia) · Paciente al que se le quita media mandíbula por un carcinoma. Para reconstruirla le sacan el PERONÉ con su PIEL y su ARTERIA, y conectan esa arteria a la TIROIDEA SUPERIOR. ¿Qué técnica es?",
     ["A) Injerto óseo libre", "B) Colgajo local pediculado", "C) COLGAJO LIBRE OSTEOCUTÁNEO", "D) Prótesis de titanio sin tejido vivo"],
     "C) COLGAJO LIBRE OSTEOCUTÁNEO.",
     ["Paso a paso: lleva VARIOS tejidos (hueso + piel) y SU arteria → es COLGAJO, no injerto. Viene de LEJOS (pierna) y su arteria se CORTA y se COSE a una del cuello → LIBRE. Hueso + piel = osteocutáneo.",
      "A: el injerto no lleva vasos y el de hueso no pasa de 5 cm (media mandíbula es mucho más). B: el local se saca de al lado sin cortar los vasos. D: aquí se usa tejido vivo."])
case(D, T + " caso", "Caso (propia) · Paciente con CISPLATINO que empieza a oír mal por los dos oídos, sobre todo los agudos. ¿Qué fármaco, si se le añade, aumentaría MÁS el riesgo de esta sordera?",
     ["A) Paracetamol", "B) GENTAMICINA", "C) Omeprazol", "D) Amoxicilina"],
     "B) GENTAMICINA (aminoglucósido).",
     ["Paso a paso: el cisplatino es un PLATINO (ototóxico) → sordera neurosensorial bilateral de agudos. Los AMINOGLUCÓSIDOS (gentamicina) también son ototóxicos («A MI» de la regla) → el riesgo se suma.",
      "A, C y D no están en la regla de ototóxicos. Ojo: los SALICILATOS (aspirina) sí lo son, el paracetamol no."])
save('cards_t6b3.json')
print(len(cards))
