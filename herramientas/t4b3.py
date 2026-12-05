# -*- coding: utf-8 -*-
# OR T4 B3 (3 dic): orofaringe VPH+, cáncer de cavidad oral y repaso final del tema. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
D = "MIR::Otorrinolaringologia::(Top 02) T4 Faringe::B3 Cavidad oral y repaso"
T = "OR_T4 B3"
P16 = ("p16", "proteína que la célula fabrica de más cuando la infecta el VPH; se ve por inmunohistoquímica")
T2 = ("T1 / T2", "tamaño del tumor (TNM); en la boca, T2 incluye la invasión en profundidad ≥ 5 mm")

c2(D, T, "Tumor de OROFARINGE VPH+: pronóstico, qué cambia en el tratamiento, marcador para detectarlo y cómo se confirma.",
   "MEJOR PRONÓSTICO que el VPH− → se propone DESESCALAR el tratamiento (menos agresivo). Marcador habitual: p16 por INMUNOHISTOQUÍMICA (marcador «sustituto»). Si es p16+: CONFIRMAR con detección de ADN del VPH.",
   [], recuerda="VPH serotipo 16: orofaringe (amígdala), en NO fumadores ni bebedores (MIR 15, 142).", siglas=[P16])
c2(D, T, "Límites de la CAVIDAD ORAL y qué zonas vecinas ya son orofaringe.",
   "Desde los LABIOS hasta: ARRIBA la unión PALADAR DURO-BLANDO; a los LADOS los PILARES AMIGDALINOS ANTERIORES; ABAJO la «V» LINGUAL. Por detrás (amígdala, paladar blando, base de la lengua) = OROFARINGE.", [])
c2(D, T, "Cáncer de CAVIDAD ORAL: localización más frecuente, paciente, tipo histológico y factores de riesgo (¿cómo actúan tabaco y alcohol? ¿lesiones premalignas? ¿propios del labio?).",
   "LENGUA (borde lateral) (MIR) y SUELO DE LA BOCA; varón (2:1), 6.ª década; CARCINOMA EPIDERMOIDE 90 % (MIR 24, 56 · MIR 23, 59). TABACO + ALCOHOL actúan de forma SINÉRGICA (MIR 11, 141).",
   ["Premalignas: LEUCOPLASIA (placa blanca) y ERITROPLASIA (placa roja, la más peligrosa).",
    "Otros: carencias vitamínicas, mala higiene dental, NUEZ DE BETEL, VPH. Solo en el LABIO: SOL y FUMAR EN PIPA."],
   img=["OR_T4_fig12_cancer_lengua.png"], mnemo="«Lengua lateral, Epidermoide, Bisturí + cuello desde T2».", siglas=[T2])
c2(D, T, "Cáncer de CAVIDAD ORAL: cuándo sospecharlo, exploración, diagnóstico definitivo y estadificación.",
   "Fumador y bebedor con odinofagia, disfagia, alteración del gusto, HALITOSIS, cuerpo extraño, sangrado, trismus, dificultad para articular o ganglios. Exploración ORL con endoscopia y PALPACIÓN BIMANUAL. Diagnóstico definitivo: BIOPSIA. Extensión: TC y RM cervicofaciales.", [])
c2(D, T, "Cáncer de CAVIDAD ORAL: tratamiento del tumor y del cuello (¿desde qué T se vacía un cuello N0, por qué, y alternativa si tiene muchas comorbilidades?). Papel de la RT.",
   "CIRUGÍA (resección + reconstrucción). Cuello N+ → VACIAMIENTO. N0 → vaciamiento desde T2 (invasión ≥ 5 mm) por un 20 % de GANGLIOS OCULTOS. N0 con muchas comorbilidades → GANGLIO CENTINELA (si es negativo se evita el vaciamiento).",
   ["RT: ALTERNATIVA en tumores pequeños y COMPLEMENTO tras la cirugía en los grandes."],
   trampa="La alternativa al vaciamiento en el paciente frágil es el GANGLIO CENTINELA, no la RT; y los ganglios ocultos son el 20 % (no 30 %).",
   siglas=[T2])
c2(D, T, "Cáncer de CAVIDAD ORAL: factor pronóstico más importante, supervivencia y por qué el seguimiento es largo.",
   "Lo que MÁS pesa: METÁSTASIS GANGLIONARES (15-70 % según estadio), más que el tamaño. Supervivencia global a 5 años: 50 %; T1N0M0 se cura en el 90 % (cae mucho desde T2). Seguimiento LARGO por RECIDIVAS y SEGUNDOS TUMORES por tabaco y alcohol (laringe, esófago, pulmón).",
   [])
c2(D, T, "REPASO del tema 4: localización típica, causa clave, tratamiento principal y supervivencia de los cánceres de CAVUM, OROFARINGE, HIPOFARINGE y CAVIDAD ORAL.",
   "CAVUM: VEB (no tabaco), indiferenciado → RADIOTERAPIA (QT + RT si avanzado); 25-60 %. OROFARINGE: amígdala, tabaco/alcohol y VPH 16 → cirugía + CUELLO SIEMPRE + RT; 45 %. HIPOFARINGE: seno piriforme, Plummer-Vinson → cirugía + cuello + QT/RT; 20-30 % (el peor). CAVIDAD ORAL: lengua lateral → CIRUGÍA + cuello desde T2; 50 % (T1N0: 90 %).",
   [], img=["OR_T4_tabla3_tumores_faringe.png"])
case(D, T + " caso", "Caso (MIR 2024 #56, reescrita) · Sobre el cáncer de lengua, ¿qué es CIERTO?",
     ["A) Su tipo más frecuente es el basocelular y se trata sobre todo con RT", "B) Sus principales factores de riesgo son el sol y el VPH", "C) Casi nunca da metástasis linfáticas", "D) Su tipo más frecuente es el epidermoide y la cirugía suele incluir disección ganglionar cervical"],
     "D) Carcinoma EPIDERMOIDE; cirugía + VACIAMIENTO cervical (± RT).",
     ["A: el basocelular es de piel, y el tratamiento es quirúrgico. B: los grandes factores son TABACO + ALCOHOL (sinérgicos); el sol es solo del LABIO. C: tiene GRAN extensión linfática, que empeora el pronóstico."])
case(D, T + " caso", "Caso (MIR 2023 #59, reescrita) · De los tumores malignos de la lengua, ¿cuál es el más frecuente y adónde metastatiza habitualmente?",
     ["A) Sarcoma → ganglios cervicales", "B) Carcinoma epidermoide → ganglios cervicales", "C) Sarcoma → hueso a distancia", "D) Carcinoma epidermoide → hígado"],
     "B) Carcinoma EPIDERMOIDE, que metastatiza en los GANGLIOS CERVICALES.",
     ["La afectación ganglionar es el factor pronóstico decisivo en cabeza y cuello; las metástasis a distancia son raras al diagnóstico (< 10 %)."])
case(D, T + " caso", "Caso (MIR 2021 #58, reescrita) · Úlcera vegetante en la ENCÍA de los molares inferiores, de 5 meses, que ahora asocia HIPOESTESIA del MENTÓN. ¿Qué hay que descartar?",
     ["A) Neuropatía paraneoplásica", "B) Sarcoidosis con parálisis facial en báscula", "C) Herpes en inmunodeprimido", "D) Carcinoma que infiltra el canal mandibular"],
     "D) CARCINOMA (epidermoide) que INFILTRA el CANAL MANDIBULAR.",
     ["Paso a paso: lesión única de MESES en la encía = tumor hasta que se demuestre lo contrario; el mentón acorchado indica invasión del NERVIO DENTARIO INFERIOR → su rama final, el MENTONIANO (sensitivo, del trigémino).",
      "A: puede ser paraneoplásico, pero la localización junto a la lesión indica infiltración local. B: no hay alteración de la mímica facial. C: no hay datos de infección y la evolución es de meses."])
case(D, T + " caso", "Caso (MIR 2019 #114, reescrita; «pregunta muy repetida») · Varón de 45 años con ADENOPATÍA cervical derecha alta (nivel II), DURA y ADHERIDA, OBSTRUCCIÓN NASAL derecha, RINORREA SANGUINOLENTA y OÍDO derecho TAPONADO. ¿Primera sospecha?",
     ["A) Granulomatosis con poliangeítis", "B) Carcinoma de nasofaringe (cavum)", "C) Linfoma de Hodgkin", "D) Tuberculosis"],
     "B) Carcinoma de NASOFARINGE (cavum).",
     ["Adulto con obstrucción nasal UNILATERAL + oído taponado (otitis serosa) del MISMO lado = descartar SIEMPRE tumor de cavum; el ganglio duro y la epistaxis apuntan a malignidad."],
     recuerda="Clínica del cavum por orden: ganglio cervical → otitis serosa unilateral → obstrucción nasal con epistaxis → pares craneales (B2).")
case(D, T + " caso", "Caso (propia) · Varón de 58 años, fumador y bebedor: úlcera de 2,5 cm en el BORDE LATERAL de la lengua; carcinoma epidermoide con invasión en profundidad de 7 mm. TC y RM: cuello N0. Sin otras enfermedades. ¿Tratamiento?",
     ["A) RT sola", "B) Resección + vaciamiento cervical", "C) Resección y vigilar el cuello (es N0)", "D) QT de inducción y luego RT"],
     "B) RESECCIÓN + VACIAMIENTO CERVICAL.",
     ["Invasión ≥ 5 mm = T2 → aunque sea N0 se vacía el cuello por el 20 % de ganglios ocultos. Ganglio centinela solo si tuviera muchas comorbilidades.",
      "A: la RT sola es alternativa solo en tumores pequeños. C: dejaría sin tratar el 20 % de ganglios ocultos. D: el cáncer de boca es quirúrgico."],
     siglas=[T2])

save('cards_t4b3.json')
print(len(cards))
