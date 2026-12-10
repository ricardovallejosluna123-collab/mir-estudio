# -*- coding: utf-8 -*-
# NM T5 Asma B4 (corregido 9 dic, 8/10): crisis asmática.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.NM)
lib2.AUTO.update({"SABA": "β2-agonista de acción corta", "SAMA": "antimuscarínico de acción corta (ipratropio)", "CI": "corticoide inhalado",
    "LABA": "β2-agonista de acción larga", "FC": "frecuencia cardiaca", "FR": "frecuencia respiratoria", "PEF": "pico de flujo espiratorio",
    "PaCO2": "presión arterial de CO2", "PaO2": "presión arterial de oxígeno", "SatO2": "saturación de oxígeno", "UCI": "unidad de cuidados intensivos",
    "VMNI": "ventilación mecánica no invasiva", "IOT": "intubación orotraqueal", "IV": "intravenoso", "TEP": "tromboembolia pulmonar"})
D = "MIR::Neumologia::(Top 05) T5 Asma::B4 Crisis asmatica"
T = "NM_T5 B4"
c2(D, T, "Crisis asmática: clasificación de la gravedad (leve, moderada, grave) según habla, disnea, FC, FR, sibilancias, PaCO2, SatO2 y PEF.",
   "LEVE: párrafos, FC < 100, PaCO2 < 45, SatO2 > 95 %, PEF ≥ 80 % · MODERADA: frases, FC 100-120, sibilancias DISPERSAS, PaCO2 < 45, SatO2 91-95 %, PEF 60-80 % · GRAVE: palabras, FC > 120, FR > 30, PaCO2 > 45, PaO2 < 60, SatO2 < 90 %, PEF < 60 %.",
   ["Disnea: al caminar / al hablar / en reposo", "Pulso paradójico: < 10 / 10-25 / > 25 mmHg", "Musculatura accesoria: no / sí / fatiga y movimiento paradójico",
    "La PaO2 < 60 NO distingue grave de extrema gravedad: deciden los demás datos (profesora)",
    "En los casos MIR dan sobre todo exploración (habla, auscultación, FC, FR) y PaCO2; el PEF es el parámetro ideal pero casi no lo preguntan"],
   img=["NM_T5_tabla4_gravedad_crisis.png"], mnemo="«Párrafos → Frases → Palabras → Silencio».")
c2(D, T, "Crisis asmática de EXTREMA gravedad: signos que obligan a trasladar a la UCI (MIR 2023 #128) y por qué «lo que baja» es lo peor.",
   "Disnea muy intensa, CIANOSIS, BRADICARDIA, BRADIPNEA, HIPOTENSIÓN, MOVIMIENTO PARADÓJICO toracoabdominal, SILENCIO AUSCULTATORIO, BAJO NIVEL DE CONCIENCIA (+ PaCO2 > 45).",
   ["Un asmático en crisis DEBE estar taquicárdico y taquipneico: si la FC o la FR BAJAN, se está AGOTANDO, no mejorando",
    "Profesora: PaCO2 > 45 aunque el resto sea «grave» → manejo de extrema gravedad (UCI e intubación)",
    "Recuerda del manual: crisis grave = silencio auscultatorio, inestabilidad hemodinámica, fatiga muscular e hipercapnia"],
   img=["NM_T5_recuerda_diagnostico_crisis.png"], trampa="«La FR baja de 32 a 14 y está somnoliento» NO es mejoría: es agotamiento → UCI.")
c2(D, T, "Crisis asmática LEVE: tratamiento («los 3 intentos con SABA») y con qué se va de alta si mejora (MIR 2026 #108).",
   "SABA con CÁMARA (2-4 o 4 puffs) cada 20-30 min, hasta 3 veces en la 1.ª hora, y reevaluar. Si mejora → alta con PREDNISONA oral 5-7 días + CI + LABA + PLAN DE ACCIÓN escrito y revisión.",
   ["Si no mejora tras los 3 intentos → se trata como MODERADA", "Así lo preguntó el MIR 2026 #108: habla conservada, FC 96, FR 18, sin musculatura accesoria, SatO2 96 % → crisis LEVE"])
c2(D, T, "Crisis asmática MODERADA o GRAVE: el acrónimo VOCAV (ventilar por boca) y sus 2 diferencias con la agudización de la EPOC.",
   "V: SABA + SAMA nebulizados · O: oxígeno a flujo controlado · C: corticoide IV y PRECOZ (1.ª diferencia; en la EPOC, oral) · A: antibiótico solo si hay criterios · V: VMNI CONTRAINDICADA → IOT y ventilación INVASIVA (2.ª diferencia).",
   ["Corticoide sistémico precoz, sin esperar a la analítica, también en niños (MIR 2024 #121; MIR 2012 #60): metilprednisolona IV",
    "Indicaciones de ventilación en el asma: HIPERCAPNIA (PaCO2 > 45), fatiga muscular, inestabilidad hemodinámica, bajo nivel de conciencia (MIR 2014 #133)",
    "Respuesta mala al tratamiento intensivo → SULFATO DE MAGNESIO IV",
    "Profesora: en CASA el rescate es el combo formoterol + CI; en URGENCIAS, SABA"],
   img=["NM_T5_fig6_manejo_crisis.png"])
c2(D, T, "Crisis asmática: qué NO hacer (pruebas antes de tratar, sedantes, mucolíticos, VMNI) y el mejor parámetro para evaluar la respuesta.",
   "NO retrasar el broncodilatador por la Rx o la gasometría · PROHIBIDOS los SEDANTES · mucolíticos CONTRAINDICADOS (broncoespasmo) · VMNI contraindicada · Mejor parámetro de respuesta: el PEF.",
   ["Rx y gasometría no siempre son necesarias", "Antibiótico: individualizar", "Descartar antes anafilaxia, insuficiencia cardiaca, vía aérea superior, cuerpo extraño o TEP"])
case(D, T + " caso", "Caso (MIR 2024 #121, reescrita) · Mujer asmática que tras un día de tormenta tiene disnea y oye pitos. Con su β2-agonista y su CI no mejora: necesita broncodilatadores cada hora durante varias horas y ahora tiene mucho trabajo respiratorio. ¿Qué es lo más adecuado? (Fallaste el 9 dic)",
     ["A) SABA nebulizado urgente y, si no hay respuesta temprana, añadir corticoides sistémicos", "B) Antes de tratar, hacer Rx de tórax, gasometría y analítica para confirmar el diagnóstico",
      "C) Retirar los CI porque aumentan el riesgo de neumonía", "D) Anticolinérgicos nebulizados como primera elección, porque no respondió a los β2"],
     "A) Tratar YA: SABA nebulizado + corticoide sistémico si no responde pronto.",
     ["Paso a paso: crisis que no cede y con más trabajo respiratorio = moderada/grave → lo primero es el broncodilatador, no las pruebas.",
      "❌ B (la que marcaste): NUNCA se retrasa el broncodilatador esperando Rx, gasometría o analítica; el diagnóstico (asmática + pitos + disnea) ya es clínico.",
      "❌ C: los CI son la base del tratamiento; el riesgo de neumonía no los contraindica.",
      "❌ D: el SABA es el broncodilatador de elección (más rápido y eficaz); el SAMA se AÑADE, no lo sustituye."],
     pista="Crisis en urgencias → tratar primero, pruebas después.")
case(D, T + " caso", "Caso (propia) · Mujer de 30 años en crisis asmática; recibió SABA, ipratropio y corticoide IV. A las 2 h está somnolienta, FR 12, FC 52, casi sin murmullo vesicular. pH 7,22, PaCO2 62 mmHg (normal 35-45), PaO2 55 mmHg. ¿Actitud?",
     ["A) Está mejorando: mantener y observar", "B) VMNI con BiPAP", "C) Avisar a la UCI e IOT con ventilación invasiva", "D) Bicarbonato IV"],
     "C) EXTREMA GRAVEDAD → UCI + IOT (ventilación INVASIVA).",
     ["Bradipnea + bradicardia + silencio + somnolencia + hipercapnia con acidosis = agotamiento.",
      "❌ A: lo que baja es agotamiento, no mejoría.", "❌ B: VMNI contraindicada en el asma (MIR 2014 #133).", "❌ D: es acidosis RESPIRATORIA: se corrige ventilando."])
case(D, T + " caso", "Caso (propia) · Sobre el manejo de la crisis asmática, señala la FALSA: (Dudaste entre A y D el 9 dic)",
     ["A) No debe retrasarse el broncodilatador a la espera de la Rx o la gasometría", "B) Los sedantes y los mucolíticos están contraindicados",
      "C) Puede usarse sulfato de magnesio IV si la respuesta al tratamiento intensivo es mala", "D) Si necesita ventilación mecánica, se prefiere la no invasiva para evitar la intubación"],
     "D) FALSA: en el asma la VMNI está CONTRAINDICADA → IOT y ventilación invasiva (MIR 2014 #133).",
     ["A es VERDADERA: tratar primero (MIR 2024 #121).", "Diferencia con la EPOC: en la EPOC la VMNI SÍ es de elección en la hipercapnia; en el asma, NO."])
save('cards_NM_T5_B4.json'); print(len(cards))
