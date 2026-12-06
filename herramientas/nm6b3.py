# -*- coding: utf-8 -*-
# NM T6 TEP B3 (5 dic): estratificación del riesgo y tratamiento del TEP estable. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.NM)
lib2.AUTO.update({"TEP": "tromboembolismo pulmonar", "VD": "ventrículo derecho", "TAS": "presión arterial sistólica",
                  "PESI": "Pulmonary Embolism Severity Index (escala de gravedad del TEP)", "sPESI": "PESI simplificada",
                  "HNF": "heparina no fraccionada", "HBPM": "heparina de bajo peso molecular",
                  "ACOD": "anticoagulantes orales de acción directa (dabigatrán, rivaroxabán, apixabán, edoxabán)",
                  "AVK": "antivitamina K (acenocumarol, warfarina)", "INR": "índice normalizado del tiempo de protrombina",
                  "aPTT": "tiempo de tromboplastina parcial activado", "SAF": "síndrome antifosfolípido", "UCI": "unidad de cuidados intensivos",
                  "BNP": "péptido natriurético (sobrecarga cardiaca)", "i.v.": "intravenosa", "TCE": "traumatismo craneoencefálico",
                  "HSA": "hemorragia subaracnoidea"})
D = "MIR::Neumologia::(Top 05) T6 Tromboembolismo pulmonar::B3 Estratificacion y tratamiento del TEP estable"
T = "NM_T6 B3"
VN = "Valores: TAS < 90 mmHg = hipotensión/shock · lactato normal < 2 mmol/l · aPTT terapéutico 1,5-2,5 veces el control · INR terapéutico 2-3."

c2(D, T, "TEP: ¿qué DOS decisiones hay que tomar y en qué se basa cada una?",
   "1) CON QUÉ se trata → un único criterio: ESTABLE o INESTABLE (inestable = reperfundir con fibrinólisis o trombectomía; estable = anticoagular, o filtro de vena cava si no se puede). 2) DÓNDE se trata (UCI, intermedios, planta o casa) → según la ESTRATIFICACIÓN DEL RIESGO de muerte a corto plazo.",
   ["Tu respuesta: la primera decisión perfecta; te faltó la SEGUNDA (dónde → estratificación del riesgo).",
    "En el inestable lo que mata es el FALLO DEL VD por la hipertensión pulmonar aguda (MIR 11, 12)."],
   img=["NM_T6_fig8_manejo_segun_riesgo.png"])
c2(D, T, "TEP de ALTO RIESGO: ¿qué 4 situaciones lo definen? ¿Qué es el shock normotensivo?",
   "Inestabilidad hemodinámica: 1) PARADA cardiorrespiratoria. 2) SHOCK: TAS < 90 + hipoperfusión (confusión, piel fría y sudorosa, oliguria, lactato alto) (MIR 24, 202). 3) HIPOTENSIÓN PERSISTENTE: TAS < 90 (o caída > 40 mmHg) > 15 min sin otra causa. 4) SHOCK NORMOTENSIVO: PA aparentemente normal pero DISFUNCIÓN DEL VD + HIPOPERFUSIÓN (lactato > 2, oliguria < 750 ml/24 h, creatinina +0,3 en 24 h o índice cardiaco < 2,2).",
   ["Antes se llamaba «masivo». Va a UCI y se REPERFUNDE.", VN])
c2(D, T, "TEP de riesgo INTERMEDIO vs BAJO riesgo: diferencia y dónde se vigila cada uno.",
   "Los dos son ESTABLES. INTERMEDIO: DISFUNCIÓN DEL VD (eco/TC) o TROPONINA/BNP elevados o PESI alta → HOSPITAL MONITORIZADO (intermedios); fibrinólisis de RESCATE solo si se inestabiliza (MIR 18, 18). BAJO: sin disfunción del VD, sin marcadores y PESI baja (I-II o sPESI 0) → PLANTA o incluso MANEJO AMBULATORIO.",
   ["Tu respuesta: la diferencia perfecta; te faltó DÓNDE se vigila cada uno.",
    "Reevaluar continuamente: si empeora, se reclasifica.",
    "Clase: con PESI muy bajo se puede tratar fuera del hospital."],
   img=["NM_T6_fig4_eco_VD_dilatado.png"],
   det="TEP estable + VD dilatado o troponina alta = riesgo intermedio → anticoagular y vigilar en el hospital (no fibrinolizar).")
c2(D, T, "TEP: ¿qué factor predice MAL pronóstico (alto riesgo) y cuál NO sirve para el pronóstico?",
   "Mal pronóstico: DISFUNCIÓN DEL VD con TAS < 90 MANTENIDA (MIR 24, 202). NO sirve: el DÍMERO D (muy sensible, poco específico: sirve para descartar, no para estratificar).",
   [], trampa="Distractores: dímero D alto, «trombo extenso» con VD y PA normales, «crecimiento del ventrículo izquierdo».")
c2(D, T, "TEP ESTABLE: ¿se fibrinoliza? ¿Hace falta confirmar el diagnóstico antes de tratar?",
   "NO se fibrinoliza al estable: aumenta el sangrado sin mejorar el pronóstico. La HBPM puede iniciarse ANTES de la prueba si la sospecha es alta; la FIBRINÓLISIS exige SIEMPRE el diagnóstico CONFIRMADO.",
   ["Clase: «paciente totalmente estable, ¿para qué vamos a fibrinolizar?»."])
c2(D, T, "Heparinas en el TEP: ¿cuándo se prefiere la HNF y cuándo la HBPM, y POR QUÉ?",
   "HNF: ALTO RIESGO DE SANGRADO (se revierte rápido con SULFATO DE PROTAMINA) · INSUFICIENCIA RENAL AVANZADA (la HBPM se elimina por el riñón y se ACUMULA) · OBESIDAD MÓRBIDA (la HBPM subcutánea se absorbe de forma IMPREDECIBLE). HBPM: EMBARAZO (se sigue con HBPM porque los ACO están contraindicados en el 1.er trimestre y antes del parto).",
   ["Fuera de eso son igual de eficaces y seguras. HNF i.v. con control de aPTT (1,5-2,5); HBPM subcutánea sin controles; 5-7 días.",
    "Tu respuesta: las 4 situaciones bien; faltó el PORQUÉ de cada una."],
   mnemo="«Sangra, Riñón, Obeso → HNF; Embarazada → HBPM».")
c2(D, T, "TEP: anticoagulante oral de elección a largo plazo y cuándo se usan los AVK.",
   "De elección: ACOD (menos sangrados, más sencillos, igual de eficaces; clase: sobre todo rivaroxabán y apixabán). AVK (acenocumarol, warfarina, INR 2-3, MIR): sobre todo en el SAF (especialmente triple positivo) y en la INSUFICIENCIA RENAL GRAVE.",
   ["Tu respuesta: te faltó CUÁNDO se usan los AVK (SAF e insuficiencia renal grave)."])
c2(D, T, "TEP: ¿cómo se INICIA cada anticoagulante oral (AVK, rivaroxabán/apixabán, dabigatrán/edoxabán)?",
   "AVK → SOLAPADOS con heparina ≥ 5 días y hasta INR 2-3. RIVAROXABÁN y APIXABÁN → SIN heparina previa (con dosis de carga). DABIGATRÁN y EDOXABÁN → HBPM ≥ 5 días y DESPUÉS el ACOD, SIN SOLAPAR (secuencial).",
   ["💡 Los AVK tardan 3-5 días en anticoagular y las primeras 24 h son algo PROTROMBÓTICOS → por eso se solapan.",
    "Tu respuesta: los AVK bien; faltaron los ACOD (cuáles van solos y cuáles tras la heparina)."],
   mnemo="«Riva y Apixa Arrancan solos; Dabi y Edoxa Esperan a la heparina».")
c2(D, T, "Contraindicaciones ABSOLUTAS de la anticoagulación, qué NO es contraindicación y qué hacer si no se puede anticoagular.",
   "ABSOLUTAS: SANGRADO ACTIVO · HTA SEVERA · HEMORRAGIA INTRACRANEAL · ANEURISMA INTRACRANEAL · CIRUGÍA intracraneal, retiniana o medular RECIENTE. NO lo son: HEMOPTISIS (parte del TEP) ni DERRAME PLEURAL SEROHEMÁTICO del infarto pulmonar (MIR). Si no se puede anticoagular → FILTRO DE VENA CAVA INFERIOR (MIR 23, 129).",
   ["Clase: paciente con hematoma hepático sangrando que hace un TEP → filtro."],
   img=["NM_T6_fig9_algoritmo_terapeutico.png"],
   pista="TEP + hemorragia intracraneal/TCE con HSA → filtro de vena cava.")

# ---------- Casos ----------
case(D, T + " caso", "Caso (MIR 2024 #202, reescrita) · Tras diagnosticar un TEP en urgencias se estratifica el riesgo. ¿Cuál indica riesgo ALTO de evolución adversa?",
     ["A) Embolismo extenso en la angioTC con VD normal y normotensión", "B) Signos de crecimiento del ventrículo izquierdo en la TC",
      "C) Dímero D elevado", "D) Disfunción del VD en el ecocardiograma con PA sistólica < 90 mmHg mantenida"],
     "D) Disfunción del VD + TAS < 90 mantenida.",
     ["Es el shock obstructivo: alto riesgo e indicación de fibrinólisis.", "A: extensión sin repercusión no es alto riesgo. B: lo que importa es el VD, no el VI. C: el dímero D no tiene valor pronóstico."])
case(D, T + " caso", "Caso (clase) · TU FALLO · Mujer de 52 años con disnea y dolor pleurítico de 24 h tras un viaje largo. FC 98 lpm, PA 128/76 mmHg, SatO2 95 %. Probabilidad clínica intermedia; dímero D positivo. ¿Cuál es la actitud MENOS adecuada?",
     ["A) Administrar una primera dosis de HBPM y solicitar una angioTC", "B) Si se confirma el TEP, proceder a la fibrinólisis",
      "C) Si se confirma y su PESI es de bajo riesgo, valorar el manejo extrahospitalario", "D) Si se confirma, es candidata a anticoagulación oral con ACOD o dicumarínicos"],
     "B) Fibrinolizar: es la MENOS adecuada.",
     ["Paso a paso: 1) Está ESTABLE (PA normal, sin hipoperfusión). 2) En el estable NUNCA se fibrinoliza (más sangrado, sin beneficio). 3) Las otras tres son correctas.",
      "Tu duda C/D: C es correcta (PESI bajo → se puede tratar en casa, lo dijo la clase); D también (ACOD o AVK a largo plazo). A también: con dímero D positivo se pide angioTC y se puede dar HBPM mientras.",
      "Truco: en «¿cuál es MENOS adecuada?», busca la que choca con la estabilidad: fibrinólisis en un estable."],
     pista="TEP estable → nunca fibrinólisis.")
case(D, T + " caso", "Caso (propia, basada en el dato MIR 2018 #18) · TU FALLO · Varón de 67 años con TEP bilateral confirmado. PA 118/72 mmHg, FC 104 lpm, SatO2 92 %, lactato 1,4 mmol/l, diuresis normal. Troponina elevada; eco con VD dilatado e hipocinético. ¿Actitud más adecuada?",
     ["A) Fibrinólisis sistémica inmediata, porque tiene disfunción del VD", "B) Alta precoz con un ACOD y control en consulta",
      "C) Anticoagulación y monitorización hospitalaria; fibrinólisis de rescate solo si se inestabiliza", "D) Filtro de vena cava inferior y anticoagulación diferida"],
     "C) Anticoagular + vigilar en el hospital; fibrinólisis solo de rescate.",
     ["Paso a paso: 1) ¿Estable? SÍ: PA normal, lactato < 2, diuresis normal → NO es alto riesgo (ni shock normotensivo, porque no hay hipoperfusión). 2) Pero tiene VD dilatado + troponina → RIESGO INTERMEDIO. 3) Intermedio = ANTICOAGULAR + MONITORIZAR en el hospital; fibrinólisis solo si se inestabiliza (MIR 18, 18).",
      "Tu respuesta fue A: la disfunción del VD SOLA no indica fibrinólisis; hace falta INESTABILIDAD (o hipoperfusión). Fibrinolizar aquí da más sangrado sin beneficio.",
      "B: con VD dilatado y troponina no es bajo riesgo → no va a casa. D: puede anticoagularse → no necesita filtro.", VN],
     img=["NM_T6_fig8_manejo_segun_riesgo.png"], pista="VD mal + PA bien = riesgo intermedio → anticoagular y vigilar.")
case(D, T + " caso", "Caso (propia) · Mujer de 74 años con insuficiencia renal crónica avanzada (filtrado glomerular 18 ml/min) y TEP estable. ¿Anticoagulación inicial más adecuada?",
     ["A) HNF i.v. controlada con el aPTT", "B) HBPM a dosis plenas sin controles", "C) Apixabán desde el primer día, sin heparina", "D) Rivaroxabán con dosis de carga"],
     "A) HNF i.v. con control de aPTT.",
     ["La HBPM se elimina por el riñón y se acumula; los ACOD tampoco son de elección con insuficiencia renal avanzada (ahí los AVK a largo plazo). Filtrado glomerular normal > 90 ml/min."])
case(D, T + " caso", "Caso (MIR 2023 #129, reescrita) · NO LO SABÍAS · Mujer de 70 años ingresada por TCE grave con HSA. Al segundo día, disnea y dolor torácico; la angioTC confirma un TEP. Está estable. ¿Tratamiento de elección?",
     ["A) HBPM", "B) Rivaroxabán", "C) Acenocumarol", "D) Filtro de vena cava inferior"],
     "D) FILTRO DE VENA CAVA INFERIOR.",
     ["Paso a paso: 1) Tiene una HEMORRAGIA INTRACRANEAL (la HSA del TCE). 2) Eso es una CONTRAINDICACIÓN ABSOLUTA para anticoagular, la misma que tú escribiste en la teórica 6. 3) TEP estable que no se puede anticoagular → FILTRO.",
      "Tu respuesta fue A: la HBPM es un anticoagulante → aumentaría la hemorragia cerebral. B y C: igual, son anticoagulantes."],
     img=["NM_T6_fig9_algoritmo_terapeutico.png"], pista="TEP + no se puede anticoagular → filtro de vena cava.")
case(D, T + " caso", "Caso (propia) · Varón de 48 años con TEP de bajo riesgo y función renal normal. Se elige dabigatrán. ¿Cómo se inicia?",
     ["A) Dabigatrán desde el primer día, sin heparina, con dosis de carga", "B) HBPM al menos 5 días y después dabigatrán, sin solaparlos",
      "C) HBPM y dabigatrán juntos hasta que el INR esté entre 2 y 3", "D) Fibrinólisis y después dabigatrán"],
     "B) HBPM ≥ 5 días y DESPUÉS dabigatrán (secuencial).",
     ["A es lo que se hace con rivaroxabán/apixabán. C es lo que se hace con los AVK (los ACOD no se controlan con INR). D: estable → no fibrinólisis."])
save('cards_nm6b3.json')
print(len(cards))
