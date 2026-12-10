# -*- coding: utf-8 -*-
# GC express T14+T16 (corregido 10 dic): teóricas 6 incompletas; casos: fallos 7 y 9, dudosa 12 (acertada).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"STFF":"síndrome de transfusión feto-fetal","CIR":"crecimiento intrauterino restringido","HPP":"hemorragia posparto",
 "IV":"intravenoso","ITU":"infección del tracto urinario","VIH":"virus de la inmunodeficiencia humana","VHB":"virus de la hepatitis B",
 "PAAF":"punción-aspiración con aguja fina","BAG":"biopsia con aguja gruesa","HTA":"hipertensión arterial","FC":"frecuencia cardiaca"})
D14 = "MIR::Ginecologia::(Top 24) T14 Gestacion gemelar::Express"
D16 = "MIR::Ginecologia::(Top 19) T16 Posparto y puerperio::Express"
T14 = "GC_T14 express"; T16 = "GC_T16 express"
c2(D14, T14, "Gemelos MONOCIGOTOS: qué tipo sale según el momento de la división (< 72 h, 4-8 días, 8-13 días, > 13 días) y cuál es el más frecuente.",
   "< 72 h (mórula) → BICORIAL BIAMNIÓTICO (30 %) · 4-8 días (blastocisto precoz) → MONOCORIAL BIAMNIÓTICO (65 %, el MÁS FRECUENTE) · 8-13 días (blastocisto tardío) → MONOCORIAL MONOAMNIÓTICO (< 5 %) · > 13 días (disco embrionario) → SIAMESES (MIR).",
   ["Cuanto más tarde se dividen, más comparten y peor pronóstico", "Corion = placenta · amnios = bolsa (profesora)",
    "Dicigotos (60-80 % de todos los gemelos): SIEMPRE bicoriales biamnióticos",
    "Corionicidad = principal factor de riesgo; se determina con ecografía ANTES de la semana 14",
    "El 10 dic llamaste «monoamniótico» al de 4-8 días: es BIamniótico (1 placenta, 2 bolsas)"],
   img=["GC_T14_fig1_tipos_monocigoticos.png"], mnemo="Más tarde = más comparten: bi-bi → mono-bi → mono-mono → siameses.")
c2(D14, T14, "STFF (transfusión feto-fetal): en qué gestación y semanas, hallazgos del RECEPTOR y del DONANTE, y tratamiento de elección.",
   "Solo MONOCORIALES (10-15 %), semanas 16-26 · RECEPTOR: hipervolemia → POLIhidramnios, POLIuria, vejiga DISTENDIDA · DONANTE: hipovolemia → OLIGOanhidramnios, OLIGURIA, vejiga PEQUEÑA o no visible (± CIR) · Tto: COAGULACIÓN LÁSER de las anastomosis por FETOSCOPIA.",
   ["Causa: anastomosis vasculares en la placenta compartida", "El Doppler NO diagnostica: solo gradúa la gravedad",
    "Amniodrenaje: solo paliativo (> 26 semanas o si no se puede hacer fetoscopia)",
    "Ecografías cada 2 semanas en monocoriales (cada 4 en bicoriales), vigilando STFF desde la semana 16",
    "El 10 dic le pusiste al donante «poliuria y vejiga distendida»: eso es del RECEPTOR; el donante casi no orina"],
   img=["GC_T14_fig2_cordones_anastomosis.png"], pista="Vejigas opuestas (una enorme, otra invisible) en un monocorial = STFF.")
c2(D14, T14, "Gestación gemelar: vía del parto en monoamnióticos y en biamnióticos según la presentación (con el corte de semanas y peso).",
   "MONOAMNIÓTICOS → CESÁREA electiva (también triples o más) · BIAMNIÓTICOS: ambos cefálica → VAGINAL · 1.º cefálico + 2.º otra presentación → < 32 semanas o < 1.500 g: CESÁREA / ≥ 32 semanas o ≥ 1.500 g: VAGINAL · 1.º NO cefálico → CESÁREA.",
   ["Manda el 1.º gemelo: el 2.º suele cambiar de postura tras nacer el 1.º (profesora)",
    "Mono-mono: sin bolsa propia, el 2.º no aguanta la espera → sufrimiento fetal",
    "La corionicidad (mono o bicorial) NO decide la vía: decide la amnionicidad",
    "El 10 dic olvidaste el corte de 32 semanas / 1.500 g"],
   img=["GC_T14_regla_BIAble.png"], mnemo="«El parto vaginal es BIAble en gemelos BIAmnióticos» (+ 1.º en cefálica).")
c2(D14, T14, "Gestación gemelar: complicaciones que aumentan (y la principal causa de morbimortalidad neonatal).",
   "PREMATURIDAD (1.ª causa de morbimortalidad neonatal) · aborto · PREECLAMPSIA (puede ser < 20 semanas) · hiperémesis · RPM · polihidramnios · malformaciones ×3 (tubo neural, cardiopatías) · prolapso de cordón · ABRUPTIO tras nacer el 1.º (descompresión brusca) · CIR en monocoriales.",
   ["RPM = rotura prematura de membranas", "Factores de riesgo de gemelos: antecedentes y reproducción asistida"])
c2(D16, T16, "Hemorragia posparto precoz: definición, las 4T con su frecuencia y cuál es la más frecuente.",
   "Pérdida > 500-700 ml (vaginal) o > 1.000 ml (cesárea), < 24 h · TONO = ATONÍA (50 %, la MÁS FRECUENTE) · TEJIDO = restos (20 %) · TRAUMA = canal del parto (10 %) · TROMBINA = coagulopatía (1 %).",
   ["Atonía: útero BLANDO; factores: sobredistensión (gemelos, polihidramnios), parto prolongado o precipitado, multiparidad, miomas, anestesia general, vejiga llena",
    "Trauma más frecuente: desgarro CERVICAL (sangre roja con útero BIEN contraído) (MIR)",
    "Rotura uterina: rara; causa más frecuente, cicatriz de cesárea (MIR)",
    "Alumbramiento dirigido (3-5 UI de oxitocina) = única medida que disminuye la HPP (profesora)",
    "HPP tardía (24 h-6 semanas): restos placentarios → legrado + oxitocina",
    "El 10 dic no dijiste cuál era la más frecuente: ATONÍA"],
   img=["GC_T16_regla_4T.png"], mnemo="4T: Tono, Tejido, Trauma, Trombina.")
c2(D16, T16, "Hemorragia posparto: secuencia inicial (MIR 2018 #105) y escalada si no cede.",
   "Masaje uterino → sonda vesical → reponer volemia → uterotónicos → REVISAR EL CANAL DEL PARTO.",
   ["Uterotónicos: oxitocina, metilergometrina, carboprost, misoprostol (sublingual) + valorar 1 g de ácido tranexámico",
    "Si no cede: balón de Bakri → cirugía conservadora (B-Lynch, ligaduras) o embolización → histerectomía",
    "Así lo preguntó el MIR 2018 #105: las demás opciones cambiaban el último paso por ecografía, taponamiento o ligadura"],
   img=["GC_T16_recuerda_secuencia_HPP.png","GC_T16_fig1_manejo_HPP.png"])
c2(D16, T16, "Síndrome de Sheehan e inversión uterina: qué son, clínica y tratamiento.",
   "SHEEHAN: necrosis de la hipófisis por hemorragia posparto masiva → HIPOGALACTIA (1.er signo), amenorrea, insuficiencia suprarrenal, hipotiroidismo, pérdida de vello · INVERSIÓN UTERINA: tracción excesiva del cordón → masa vaginal blanda SIN globo uterino, dolor, hemorragia y shock vagal → REPOSICIÓN MANUAL.")
c2(D16, T16, "Mastitis puerperal: cuándo aparece, germen, clínica, tratamiento y qué se hace con la LACTANCIA.",
   "3.er-4.º día, por fisuras del pezón · S. AUREUS (del bebé) · mama unilateral roja, caliente, dolorosa + fiebre alta · Tto: CALOR local + VACIAR la mama + ANTIBIÓTICO ORAL (CLOXACILINA; o amoxicilina-clavulánico) · ABSCESO → DRENAR · La lactancia NO se retira.",
   ["Vaciar la mama ayuda a curarla y la leche no daña al bebé (MIR 2024 #70)",
    "No hace falta imagen ni biopsia en el 1.er episodio; solo si es refractaria o recurrente se descarta un tumor (MIR 2019 #28)",
    "Más en primíparas y casi solo en lactantes",
    "El 10 dic olvidaste qué se hace con la lactancia: SE MANTIENE"],
   img=["GC_T16_fig2_mastitis.png"], trampa="«Retirar la lactancia con cabergolina» → FALSO en la mastitis.")
c2(D16, T16, "Endometritis puerperal: factor de riesgo principal, clínica, diagnóstico diferencial y tratamiento.",
   "Factor principal: CESÁREA (otros: RPM > 12 h, parto prolongado o instrumentado, corioamnionitis) · 2.º-10.º día: fiebre en picos, LOQUIOS MALOLIENTES, útero subinvolucionado y doloroso · Descartar ITU (MIR) · Tto: antibiótico IV de amplio espectro: AMPICILINA + GENTAMICINA + CLINDAMICINA.",
   ["Infección puerperal: ≥ 38 °C en 2 tomas, excluyendo las primeras 24 h", "Leucocitos normales en el embarazo/puerperio hasta ~12.000 (profesora)"])
c2(D16, T16, "Inhibición de la lactancia: fármaco de elección, cómo actúa, efecto adverso y contraindicaciones. ¿Cuándo NO se da el pecho?",
   "CABERGOLINA (agonista dopaminérgico: la dopamina frena la prolactina); 2.ª: bromocriptina · Efecto adverso más frecuente: HIPOTENSIÓN · CONTRAINDICADA en PSICOSIS PUERPERAL y PREECLAMPSIA/HTA · No lactancia: VIH (en nuestro medio), VHB sin profilaxis del recién nacido, mastitis tuberculosa, drogas, litio, ciclosporina, ciclofosfamida, metotrexato, ergotamina.",
   ["La hipotensión es su EFECTO ADVERSO, no una contraindicación (lo mezclaste el 10 dic)",
    "Entuertos: contracciones al dar el pecho (reflejo de Ferguson), más en multíparas → analgésicos (MIR)",
    "Psicosis puerperal: más en primigrávidas y con antecedentes de trastorno bipolar (MIR)"])
case(D14, T14 + " caso", "Caso (MIR 2025 #60, reescrita) · Gestante de 22 semanas, monocorial biamniótica, con contracciones ocasionales. Feto 1: percentil 80, columna máxima de líquido 11 cm (normal 2-8), vejiga muy distendida. Feto 2: percentil 25, columna 0,5 cm, vejiga no visible. Cérvix 36 mm. ¿Diagnóstico más probable? (Fallaste el 10 dic)",
     ["A) CIR selectivo del feto 2","B) Síndrome de transfusión feto-fetal","C) Rotura prematura de membranas del feto 2","D) Agenesia renal del feto 2"],
     "B) STFF: monocorial + poli (receptor, vejiga enorme) / oligo (donante, vejiga invisible).",
     ["Paso a paso: 1) monocorial → puede haber STFF; 2) semana 22 (16-26); 3) secuencia POLI-OLIGO con VEJIGAS OPUESTAS = STFF.",
      "❌ A (la que marcaste): el CIR selectivo da un feto pequeño, pero NO polihidramnios con vejiga distendida en el otro. Además el feto 2 está en p25 (no < p10).",
      "❌ C: la rotura no explica el polihidramnios ni la vejiga enorme del feto 1, y la exploración es normal.",
      "❌ D: la agenesia renal explica la falta de vejiga del feto 2, pero no el polihidramnios del 1."],
     pista="Monocorial + vejiga enorme en uno y vacía en el otro = STFF.")
case(D14, T14 + " caso", "Caso (propia) · Gestante de 30 semanas, bicorial biamniótica, con amenaza de parto pretérmino que no cede. 1.er gemelo en cefálica (1.350 g) y 2.º en transversa (1.250 g). ¿Vía del parto? (Dudaste entre A y C el 10 dic)",
     ["A) Parto vaginal, porque el 1.º está en cefálica","B) Cesárea electiva","C) Parto vaginal y versión interna del 2.º gemelo","D) Esperar a la semana 32 con tocolíticos de forma indefinida"],
     "B) CESÁREA: 1.º cefálico + 2.º no cefálico con < 32 semanas y < 1.500 g.",
     ["Regla: biamniótico, 1.º cefálico y 2.º en otra presentación → mira semanas/peso: < 32 s o < 1.500 g = cesárea; ≥ 32 s o ≥ 1.500 g = vaginal.",
      "❌ A: «1.º en cefálica» solo basta si el 2.º también lo está o si ya hay ≥ 32 semanas / ≥ 1.500 g.",
      "❌ C: la versión interna no es la conducta del manual para un prematuro de < 1.500 g.",
      "❌ D: la tocolisis no se mantiene de forma indefinida; la APP que no cede acaba en parto."])
case(D16, T16 + " caso", "Caso (MIR 2019 #28, reescrita) · Puérpera de 29 años con fiebre, dolor, eritema, calor e hinchazón de la mama izquierda. Mamografía bilateral (imagen) y ecografía sin colecciones. ¿Actitud? (Dudaste entre B y C el 10 dic)",
     ["A) Mamografía de control a los 6 meses","B) Antibiótico y seguimiento clínico","C) Resonancia magnética y PAAF","D) BAG por sospecha de malignidad"],
     "B) ANTIBIÓTICO y seguimiento: es una MASTITIS puerperal sin absceso.",
     ["Puérpera + fiebre + mama inflamada = mastitis; la imagen no aporta nada (no hay masa ni absceso descrito).",
      "❌ C y D: RM, PAAF o biopsia solo si la mastitis es refractaria o recurrente (descartar tumor), no en el 1.er episodio.",
      "❌ A: no hay nada que vigilar con mamografía; la paciente necesita tratamiento ya.",
      "Si hubiera absceso en la ecografía: antibiótico + DRENAJE. La lactancia no se retira."],
     fimg=["GC_T16_MIR2019_img28_mamografia.png"])
save('cards_GC_T14T16.json'); print(len(cards))
