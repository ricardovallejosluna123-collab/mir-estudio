# -*- coding: utf-8 -*-
# GC T21 B1 (corregido 9 dic): métodos, Pearl, barrera, quirúrgicos, AHC. Formato nuevo + descarte.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"AHC": "anticoncepción hormonal combinada (estrógeno + gestágeno)", "EE": "etinilestradiol", "LNG": "levonorgestrel",
    "DIU": "dispositivo intrauterino", "DIU-LNG": "DIU de levonorgestrel", "TEV": "tromboembolismo venoso", "IAM": "infarto agudo de miocardio",
    "ETS": "enfermedades de transmisión sexual", "TA": "tensión arterial", "SOP": "síndrome de ovario poliquístico",
    "OMS": "Organización Mundial de la Salud", "VPH": "virus del papiloma humano", "FSH": "hormona foliculoestimulante", "LH": "hormona luteinizante",
    "AFP": "alfafetoproteína (normal < 10 ng/mL)", "HTA": "hipertensión arterial"})
D = "MIR::Ginecologia::(Top 15) T21 Control de la fertilidad::B1 Métodos y anticoncepción combinada"
T = "GC_T21 B1"
c2(D, T, "Índice de PEARL: qué mide y orden de eficacia (real) de los métodos. (Te faltó la definición el 9 dic)",
   "Nº de EMBARAZOS por cada 100 MUJERES que usan el método durante 1 AÑO (más bajo = más eficaz).",
   ["Implante 0,05 > vasectomía 0,15 > DIU-LNG 0,2 > esterilización femenina 0,5 > DIU de cobre 0,8",
    "Inyectable 6 > AHC (píldora, parche, anillo) 9 > diafragma 12 > preservativo masculino 18 > sin método 85",
    "Real peor que ideal: la usuaria se OLVIDA (píldora)"],
   img=["GC_T21_fig1_indice_Pearl.png"], mnemo="«Lo que no se olvida, no falla»: implante, DIU y esterilización arriba.")
c2(D, T, "Métodos NATURALES: periodo fértil y en qué se basa cada uno (Ogino, temperatura basal, Billings, lactancia, coito interrumpido).",
   "Periodo fértil: de 6 DÍAS ANTES de la ovulación a 24 h DESPUÉS.",
   ["Ogino: calendario", "Temperatura basal: SUBE en la 2.ª fase por la PROGESTERONA (ya ovulaste)",
    "Billings: moco cervical FILANTE y transparente cerca de la ovulación",
    "Lactancia: PROLACTINA alta frena el eje; eficacia IMPREVISIBLE", "Coito interrumpido: poco seguro (semen preeyaculatorio)"])
c2(D, T, "Métodos BARRERA: de elección en quién, ventaja única y datos del diafragma.",
   "De elección en ADOLESCENTES con relaciones esporádicas y CARDIÓPATAS inestables; los ÚNICOS que protegen de ETS.",
   ["Preservativo masculino: de elección en el VARÓN JOVEN (MIR); el femenino es más caro y falla más",
    "Diafragma: SIEMPRE con espermicida; no retirar hasta 6 h tras el coito; NO en posparto inmediato ni malformaciones uterinas"],
   pista="Varón joven + relaciones esporádicas → PRESERVATIVO.")
c2(D, T, "Esterilización femenina: técnica de elección y por qué.",
   "SALPINGUECTOMÍA BILATERAL (laparoscopia).",
   ["Además podría reducir el CARCINOMA SEROSO DE ALTO GRADO de ovario: muchos NACEN EN LA TROMPA (fimbria)",
    "La ligadura tubárica también reduce el cáncer de ovario (sobre todo no serosos)"])
c2(D, T, "AHC: composición y mecanismo. ¿Qué componente hace el efecto anticonceptivo?",
   "EE (≤ 35 µg; hoy 20-30 µg) + GESTÁGENO, que hace casi TODO el efecto.",
   ["Gestágeno: frena FSH y LH → sin pico de LH NO hay OVULACIÓN; endometrio hostil",
    "Estrógenos naturales (valerato de estradiol, estetrol): más seguros → perimenopausia",
    "Dato del profesor: las dosis de cada preparado NO se preguntan"])
c2(D, T, "Generaciones de GESTÁGENOS: cuál tiene MENOS riesgo trombótico, cuál es el MÁS antiandrogénico (y su límite) y cuáles son antimineralocorticoides. (Fallaste el más antiandrogénico el 9 dic)",
   "Menos trombos: LEVONORGESTREL (2.ª generación). Más antiandrogénico: CIPROTERONA, solo en hiperandrogenismo SEVERO (riesgo trombótico alto). Antimineralocorticoides: DROSPIRENONA y PROGESTERONA NATURAL.",
   ["1.ª noretisterona · 2.ª LNG (androgénico, buen control del ciclo) · 3.ª DESOGESTREL (poco androgénico, más TEV) · 4.ª antiandrogénicos (más TEV)",
    "Potencia antiandrogénica: ciproterona > dienogest > drospirenona > clormadinona",
    "Dienogest → ENDOMETRIOSIS; drospirenona → ↓ edemas"],
   img=["GC_T21_tabla1_generaciones_gestagenos.png"], pista="¿Menor riesgo de TEV? → LNG (MIR 2025 #187).",
   trampa="Desogestrel es «poco androgénico» (3.ª), NO el más antiandrogénico: ese es la ciproterona.",
   mnemo="«La 2.ª es la segura».")
c2(D, T, "AHC: usos además de evitar el embarazo y los 3 CÁNCERES frente a los que protege. (Te faltaron los cánceres el 9 dic)",
   "Protege frente a cáncer de OVARIO, ENDOMETRIO y COLORRECTAL.",
   ["Ciclo: menos sangrado, reglas regulares", "Dolor: dismenorrea, dolor periovulatorio, síndrome premenstrual (MIR)",
    "Hiperandrogenismo: acné, hirsutismo, seborrea · endometriosis",
    "↓ quistes funcionales, miomas, patología mamaria benigna · ↓ sofocos · previene osteoporosis",
    "Por qué: sin ovulación no hay «heridas» en el ovario; el gestágeno frena la proliferación endometrial"],
   mnemo="«OEC»: Ovario, Endometrio, Colon.")
c2(D, T, "AHC: efectos secundarios GRAVES y qué riesgo NO está demostrado.",
   "TEV, IAM e ICTUS (dosis-dependiente); máximo el 1.er AÑO o al REINICIAR; menor con LNG o noretisterona.",
   ["HTA rara (primeros 6 meses)", "Cérvix: favorece la PROGRESIÓN si > 5 años; desaparece al dejarla (MIR)",
    "Mama: asociación controvertida, SIN evidencia (MIR 2010 #160)",
    "Recordatorio GC T28: la AHC es factor de PROGRESIÓN del VPH, no de adquisición"],
   img=["GC_T21_tabla2_efectos_AHC.png"])
c2(D, T, "AHC: efectos secundarios LEVES, incluida la lesión HEPÁTICA típica. (Fallaste la lesión hepática el 9 dic)",
   "Lesión hepática: ADENOMA HEPÁTICO e hiperplasia nodular focal (NO hepatocarcinoma).",
   ["Spotting/amenorrea · ↓ libido (< 20 µg EE) · mastalgia · cefalea · náuseas", "Acné (gestágenos androgénicos) · cloasma",
    "Colelitiasis y colestasis · hipertrigliceridemia → pancreatitis", "Aumento de peso: NO demostrado"],
   det="Mujer con AHC años + lesión hepática sólida + AFP normal = ADENOMA HEPÁTICO.")
c2(D, T, "Antes de recetar AHC: qué es lo ÚNICO obligatorio y qué NO se hace de rutina (MIR 2025 #187).",
   "Lo ÚNICO obligatorio: TOMAR LA TA (exploración pélvica solo si se pone un DIU).",
   ["NO de rutina: cribado de TROMBOFILIA (solo si antecedentes personales o familiares de TEV)",
    "NO de rutina: perfil LIPÍDICO (solo con factores de riesgo cardiovascular)",
    "NO citologías ANUALES: la citología sigue el cribado normal",
    "Siempre: preguntar por trombosis y aconsejar sobre ETS"], siglas=[("ETS", "enfermedades de transmisión sexual")])
case(D, T + " caso", "Caso (MIR 2025 #187, reescrita) · Mujer de 22 años, sana, que pide en Atención Primaria empezar la píldora anticonceptiva combinada. Señala la afirmación INCORRECTA.",
     ["A) La única exploración obligatoria antes de recetarla es la toma de la TA", "B) El riesgo de TEV es menor con levonorgestrel que con desogestrel o drospirenona",
      "C) Antes de empezar hay que hacer cribado de trombofilia y de dislipemia, y citologías anuales mientras la tome",
      "D) El estudio de trombofilia solo está indicado si tiene antecedentes personales o familiares de TEV"],
     "C) Es la FALSA: no se hace cribado rutinario de trombofilia ni de dislipemia, ni citologías anuales.",
     ["Paso a paso: piden la INCORRECTA. A, B y D son ciertas, así que la que sobra es C.",
      "❌ D (la que marcaste) es VERDADERA: la trombofilia solo se estudia con antecedentes personales o familiares de TEV.",
      "❌ A es verdadera: lo único obligatorio es la TA. ❌ B es verdadera: LNG (2.ª) tiene menos TEV que 3.ª-4.ª.",
      "Truco: en las preguntas de «INCORRECTA», comprueba una a una y marca la que NO es cierta."])
case(D, T + " caso", "Caso (propia) · Mujer de 33 años que toma AHC desde hace 10 años; molestias en el hipocondrio derecho. Ecografía: lesión hepática sólida de 4 cm, AFP normal (normal < 10 ng/mL). ¿Qué lesión se relaciona con los AHC?",
     ["A) Hepatocarcinoma", "B) Adenoma hepático", "C) Colangiocarcinoma", "D) Metástasis de cáncer de mama"],
     "B) ADENOMA HEPÁTICO.",
     ["Mujer joven + anticonceptivos durante años + lesión sólida + AFP NORMAL = adenoma hepático (los estrógenos lo favorecen).",
      "❌ A (la que marcaste): los AHC NO se relacionan con el hepatocarcinoma, y la AFP normal va en contra.",
      "❌ C: el colangiocarcinoma no se asocia a anticonceptivos. ❌ D: el cáncer de mama no está demostrado con la AHC."])
case(D, T + " caso", "Caso (propia) · Varón de 19 años, sano, con relaciones sexuales esporádicas con distintas parejas, pide consejo anticonceptivo. ¿Qué método le recomiendas?",
     ["A) Coito interrumpido", "B) Espermicidas solos", "C) Preservativo masculino", "D) Que su pareja use el método del calendario (Ogino)"],
     "C) PRESERVATIVO MASCULINO.",
     ["Varón joven + relaciones esporádicas + varias parejas → necesita eficacia y protección frente a ETS: solo el preservativo da las dos.",
      "❌ D (dudaste): el método de Ogino falla mucho, depende de ciclos regulares de cada pareja y no protege de ETS.",
      "❌ A: poco seguro (semen preeyaculatorio). ❌ B: los espermicidas solos son poco eficaces."])
save('cards_GC_T21_B1.json')
print(len(cards))
