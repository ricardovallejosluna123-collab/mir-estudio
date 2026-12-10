# -*- coding: utf-8 -*-
# NM T5 Asma B2 (corregido 9 dic, 9/10): clínica, exploración, pruebas y algoritmo diagnóstico.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.NM)
lib2.AUTO.update({"FEV1": "volumen espirado en el primer segundo", "CVF": "capacidad vital forzada", "PBD": "prueba broncodilatadora",
    "PEF": "pico de flujo espiratorio (peak flow)", "FeNO": "fracción exhalada de óxido nítrico", "ppb": "partes por billón",
    "PaCO2": "presión arterial de CO2", "PaO2": "presión arterial de oxígeno", "ABPA": "aspergilosis broncopulmonar alérgica",
    "iNOS": "óxido nítrico sintasa inducible", "VR": "volumen residual", "IgE": "inmunoglobulina E", "UCI": "unidad de cuidados intensivos"})
D = "MIR::Neumologia::(Top 05) T5 Asma::B2 Clinica y diagnostico"
T = "NM_T5 B2"
c2(D, T, "Asma: clínica típica y forma de presentación que el MIR recuerda.",
   "Tos, disnea, SIBILANCIAS espiratorias y opresión torácica, VARIABLES, de predominio NOCTURNO o de madrugada.",
   ["A veces lo ÚNICO es una TOS CRÓNICA poco productiva (MIR)", "Episódica, ligada a desencadenantes o al esfuerzo",
    "Bronquiolo asmático: mucosa inflamada, tapones de moco y broncoconstricción"], img=["NM_T5_fig2_bronquiolo_asmatico.png"])
c2(D, T, "Exploración en la crisis asmática: hallazgos de una crisis leve frente a una grave y qué signo indica PEOR evolución (MIR 2017 #146).",
   "SILENCIO AUSCULTATORIO = extrema gravedad (casi no entra aire). La AUSENCIA de taquipnea también es dato de gravedad (agotamiento).",
   ["Leve: sibilancias en las dos fases, de tono GRAVE, y espiración alargada", "Grave: sibilancias AGUDAS que pueden DESAPARECER → silencio auscultatorio; tiraje y musculatura accesoria; fatiga muscular",
    "Taquipnea, sibilancias y espiración alargada están en TODAS las crisis: no miden la gravedad",
    "Así lo preguntó el MIR 2019 #147: crisis grave → silencio auscultatorio + espiración alargada + percusión TIMPÁNICA (hiperinsuflación)"],
   trampa="Elegir «sibilancias» o «taquipnea» como lo que indica peor evolución.")
c2(D, T, "Prueba broncodilatadora en el asma: cuándo es positiva, qué demuestra y si una negativa descarta el asma.",
   "POSITIVA si tras el broncodilatador el FEV1 o la CVF suben ≥ 12 % Y ≥ 200 ml → demuestra REVERSIBILIDAD y CONFIRMA el asma (MIR). Una PBD NEGATIVA NO lo descarta.",
   ["Espirometría típica: patrón OBSTRUCTIVO (↓ FEV1 y FEV1/CVF < 0,70); a veces ↑ VR",
    "También es reversibilidad la mejoría del FEV1 tras 2 semanas de corticoide ORAL o 2-8 semanas de corticoide INHALADO",
    "Asma = obstrucción REVERSIBLE; EPOC = obstrucción FIJA"])
c2(D, T, "Pico de flujo (PEF) y prueba de provocación bronquial: punto de corte de cada una y cuándo se hace la provocación.",
   "PEF: variabilidad > 20 % = DIAGNÓSTICA. Provocación con METACOLINA: POSITIVA si el FEV1 CAE > 20 %; se hace cuando la espirometría es NORMAL.",
   ["PEF: medidor PORTÁTIL, mediciones mañana y tarde en casa",
    "En la crisis, el PEF es MEJOR indicador de gravedad que los signos clínicos y sirve para seguir la respuesta (la profesora: el mejor parámetro para evaluar la respuesta al tratamiento de la crisis es el PEF)",
    "Provocación: metacolina (MIR 2016 #119), ejercicio o histamina; busca HIPERREACTIVIDAD"],
   img=["NM_T5_fig3_peak_flow.png"], mnemo="«20 y 20»: variabilidad del PEF > 20 % · caída del FEV1 > 20 % con metacolina.")
c2(D, T, "FeNO en el asma: qué mide, punto de corte y en quién es más fiable.",
   "Mide el ÓXIDO NÍTRICO exhalado (↑ por la iNOS de la inflamación). Punto de corte: ≥ 40 ppb.",
   ["Se correlaciona con la inflamación traqueobronquial", "Alta sensibilidad y especificidad en NO fumadores que NO usan corticoide inhalado",
    "En el algoritmo: obstrucción con PBD negativa → FeNO ≥ 40 = asma", "No confundir con el criterio de inflamación T2 (FeNO > 20 ppb)"])
c2(D, T, "Gasometría arterial en la crisis asmática: qué se ve en la fase inicial, qué indica una PaCO2 normal o alta y cómo evoluciona. (Fallaste el caso MIR 2022 #207 el 9 dic)",
   "INICIO: HIPERVENTILACIÓN → PaO2 NORMAL, PaCO2 BAJA (< 35) y pH ALTO (alcalosis respiratoria). PaCO2 NORMAL o ALTA = GRAVEDAD (agotamiento).",
   ["Es la prueba que MEJOR indica la oxigenación en una crisis (MIR)",
    "Evolución: alcalosis respiratoria → normocapnia (alarma) → hipercapnia con ACIDOSIS RESPIRATORIA → ACIDOSIS MIXTA (+ láctica) (MIR)",
    "El manual dice que suele haber hipoxemia, pero en la fase INICIAL el MIR 2022 #207 da PaO2 NORMAL",
    "Normales: pH 7,35-7,45 · PaCO2 35-45 · PaO2 80-100 mmHg"],
   mnemo="«CO2 bajo = está luchando · CO2 normal o alto = está perdiendo».",
   trampa="Marcar «PaCO2 alta y acidosis» en una crisis que empieza: eso es el FINAL (agotamiento), no el inicio.")
c2(D, T, "Asma: utilidad de la radiografía de tórax, la eosinofilia y las pruebas de atopia (prick test, IgE).",
   "Rx: NORMAL entre crisis (MIR); en la crisis, hiperinsuflación y descartar neumotórax o neumomediastino. Prick e IgE: identifican DESENCADENANTES, NO diagnostican.",
   ["Eosinofilia: frecuente, pero si falta NO excluye el asma", "Eosinofilia MUY alta → pensar en ABPA o neumonía eosinófila crónica"])
c2(D, T, "Algoritmo diagnóstico del asma (GEMA 5.5) entero: según la espirometría y la PBD, qué prueba sigue y qué resultado da asma.",
   "OBSTRUCCIÓN → PBD + = asma; PBD − → FeNO: ≥ 40 = asma, < 40 → corticoide oral (si se NORMALIZA = asma, si no → reevaluar). NORMAL → PBD + = asma; PBD − → METACOLINA: + = asma, − = DESCARTA.",
   ["Se confirma demostrando HIPERREACTIVIDAD, REVERSIBILIDAD o VARIABILIDAD (MIR 2015 #58)",
    "Si todo es negativo con alta sospecha: FeNO y variabilidad del PEF",
    "Profesora: el algoritmo diagnóstico es muy importante"],
   img=["NM_T5_fig4_algoritmo_diagnostico.png"], mnemo="«Obstruido → busca que se ABRA (PBD, corticoide) · Normal → busca que se CIERRE (metacolina)».",
   pista="Clínica típica + espirometría normal + PBD negativa → provocación con metacolina.")
case(D, T + " caso", "Caso (MIR 2022 #207, reescrita) · Varón de 30 años con asma que llega a urgencias una hora después de empezar una crisis, consciente y hablando frases completas. ¿Qué gasometría arterial esperas en esta fase inicial? (normal: pH 7,35-7,45; PaCO2 35-45 mmHg; PaO2 80-100 mmHg)",
     ["A) pH y PaCO2 normales con PaO2 baja", "B) PaO2 normal, PaCO2 baja y pH alto", "C) PaCO2 alta, PaO2 baja y pH bajo", "D) pH, PaCO2 y PaO2 normales"],
     "B) PaO2 NORMAL, PaCO2 BAJA y pH ALTO (alcalosis respiratoria por hiperventilación).",
     ["Paso a paso: crisis que EMPIEZA y habla con frases completas = no agotado → hiperventila → baja el CO2 → sube el pH. El intercambio de gases aún se conserva → PaO2 normal.",
      "❌ C (la que marcaste): hipercapnia + hipoxemia + acidosis = paciente AGOTADO, fase FINAL de una crisis grave. Nada en el enunciado lo sugiere (habla frases completas).",
      "❌ A: una PaCO2 «normal» en plena crisis ya sería signo de alarma; y en la fase inicial la PaO2 se conserva.",
      "❌ D: en la crisis hay hiperventilación; una gasometría totalmente normal no encaja."])
case(D, T + " caso", "Caso (propia) · Mujer de 24 años con tos seca nocturna y sibilancias ocasionales desde hace meses, peor en primavera. En consulta está asintomática: espirometría con FEV1/CVF 0,82 (normal ≥ 0,70) y prueba broncodilatadora negativa. ¿Cuál es el siguiente paso?",
     ["A) Se descarta el asma porque la espirometría es normal", "B) Prueba de provocación bronquial con metacolina", "C) Prick test: si es positivo, confirma el asma", "D) Radiografía de tórax, que es diagnóstica en intercrisis"],
     "B) PROVOCACIÓN con METACOLINA (busca hiperreactividad; positiva si el FEV1 cae > 20 %).",
     ["❌ A: una espirometría normal no descarta (el asma es VARIABLE).", "❌ C: el prick test identifica desencadenantes, no diagnostica.", "❌ D: la Rx es NORMAL entre crisis."])
save('cards_NM_T5_B2.json'); print(len(cards))
