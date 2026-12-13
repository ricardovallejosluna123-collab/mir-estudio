# -*- coding: utf-8 -*-
# DG T52 B2 expansión/mama/linfedema (corregido sáb 12, 23:27): teóricas 3, 5 ✅; 1, 2, 4, 6 incompletas; casos 7/7.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"RT":"radioterapia","QT":"quimioterapia","RM":"resonancia magnética","DIEP":"colgajo de perforantes de la epigástrica inferior profunda",
 "CAP":"complejo areola-pezón","BIA-ALCL":"linfoma anaplásico de células grandes asociado a implantes mamarios","TVP":"trombosis venosa profunda",
 "TUG":"colgajo de gracilis transverso (muslo)","PAP":"colgajo de perforante de la femoral profunda (muslo)","SGAP":"colgajo de perforante glútea superior","LAP":"colgajo de perforante lumbar"})
D = "MIR::Digestivo::(Top 02) T52 Cirugia plastica::B2 Expansion mama y linfedema"
T = "DG_T52 B2"
c2(D, T, "Expansión tisular: qué es, cuándo se empieza a llenar, cómo funciona, qué tejidos NO se expanden y causa más frecuente de fallo.",
   "Prótesis (EXPANSOR) bajo el tejido para tener MÁS PIEL antes de un injerto o colgajo · se llena con SUERO a partir de las 2 SEMANAS (guía: dolor y dureza) · NO: tejidos IRRADIADOS o con CICATRICES · FALLO más frecuente: BOLSILLO DEMASIADO PEQUEÑO (MIR 26, 77) → extrusión por la cicatriz o isquemia/erosión.",
   ["Mecanismo: sale el líquido intersticial, se rompen fibras elásticas → más colágeno y más piel, bien vascularizada y con sensibilidad",
    "Histología: epidermis y dermis adelgazan, grasa se atrofia, más vasos", "Llenado rápido o mal cálculo: posibles, pero menos frecuentes",
    "El 12 dic faltaron las 2 semanas y los tejidos que no se expanden"])
c2(D, T, "Reconstrucción mamaria tras mastectomía: ¿implantes o autóloga? ¿cuándo cada una? Tipos de implantes.",
   "IMPLANTES → pacientes SIN radioterapia · AUTÓLOGA (lipofilling, colgajos) → de ELECCIÓN si hay RADIOTERAPIA · Implantes: EXPANSOR temporal (se rellena de suero y se cambia en 2.º tiempo) o PRÓTESIS definitiva (silicona).",
   ["Momento: INMEDIATA (misma cirugía) o DIFERIDA"], img=["DG_T52_esquema_mama_linfedema.png"], mnemo="Radiada = DIEP; sin radiar = prótesis.")
c2(D, T, "Reconstrucción mamaria AUTÓLOGA: colgajo LOCAL más usado y colgajo LIBRE de elección (de qué está hecho y a qué vasos se conecta). Alternativas.",
   "LOCAL: DORSAL ANCHO PEDICULADO (túnel subcutáneo; suele necesitar prótesis) · LIBRE: DIEP = PIEL + GRASA del ABDOMEN (perforantes) anastomosado a los VASOS MAMARIOS INTERNOS → GOLD STANDARD tras RADIOTERAPIA · Sin abdomen suficiente: TUG/PAP (muslo), SGAP (glúteo), LAP (lumbar).",
   ["El 12 dic dijiste que el de elección era el dorsal ancho: es el LOCAL más usado; el de elección tras RT es el DIEP (libre)", "Faltaron su composición y los vasos mamarios internos"],
   img=["DG_T52_recuerda_radioterapia_DIEP.png"])
c2(D, T, "Recuerda (manual AMIR): ¿qué responder en una pregunta MIR de reconstrucción mamaria en una paciente que ha recibido radioterapia? ¿Por qué?",
   "Un COLGAJO, habitualmente el DIEP.",
   ["La RT quita elasticidad y capacidad de expansión a los tejidos y aumenta las complicaciones de los implantes"],
   img=["DG_T52_recuerda_radioterapia_DIEP.png"], pista="Mama + radioterapia → DIEP.")
c2(D, T, "Cirugía oncoplástica: qué es y cuándo NO se usa.",
   "Reconstrucción PARCIAL INMEDIATA con técnicas de cirugía plástica tras TUMORECTOMÍA (cirugía conservadora) · NUNCA en MASTECTOMÍAS.")
c2(D, T, "Implantes mamarios: las 4 complicaciones específicas y cuál es la MÁS FRECUENTE (clínica y tratamiento).",
   "CONTRACTURA CAPSULAR (la MÁS FRECUENTE) · EXTRUSIÓN · ROTURA · BIA-ALCL · Contractura: mama DURA, DOLOR, DEFORMIDAD, implante DESPLAZADO (arriba/axila) → CAPSULECTOMÍA (± cambio de implante).",
   ["Porqué: todo cuerpo extraño forma una cápsula fibrosa (normal); si se engruesa y retrae → contractura",
    "EXTRUSIÓN: necrosis de la cobertura, prótesis expuesta → retirar · ROTURA: ecografía o RM → retirar",
    "Además: hematoma, seroma, infección", "El 12 dic escribiste «contractura muscular»: es CAPSULAR"])
c2(D, T, "BIA-ALCL (linfoma asociado a implantes mamarios): tipo de linfoma, implante asociado, presentación, marcadores y tratamiento.",
   "Linfoma NO HODGKIN · implantes TEXTURIZADOS · SEROMA TARDÍO (> 1 AÑO tras la prótesis) · líquido CD30+ y ALK− · CAPSULECTOMÍA + RETIRAR la prótesis ± QT.",
   ["Causa desconocida (hipótesis: inflamación crónica por colonización bacteriana)", "El 12 dic faltó el seroma tardío",
    "Diferencia: mama dura y deformada = contractura · mama hinchada con líquido años después = BIA-ALCL"],
   det="Prótesis texturizada + seroma > 1 año + CD30+ ALK− = BIA-ALCL")
c2(D, T, "Linfedema: qué es (vs edema), causa más frecuente, zonas que puede afectar y signo de Stemmer.",
   "Acúmulo de LINFA (RICA EN PROTEÍNAS) en el subcutáneo (el edema es solo agua extravasada) · IATROGÉNICA: LINFADENECTOMÍA (vaciamiento axilar en cáncer de mama), la RT lo aumenta · CUALQUIER zona con drenaje alterado (p. ej. PIERNAS tras linfadenectomía PÉLVICA) · STEMMER +: NO se puede PELLIZCAR la piel del DORSO de la base del 2.º DEDO del pie → muy ESPECÍFICO.",
   ["Concepto repetido MIR 2025-2026"], img=["DG_T52_MIR26_16_linfedema_mmii.png"])
c2(D, T, "Tratamiento del linfedema: medidas físicas, opciones quirúrgicas (con su indicación) y por qué NO diuréticos.",
   "FÍSICAS (base): vendaje COMPRESIVO / PRESOTERAPIA, ELEVACIÓN, presión neumática, EJERCICIO, FISIOTERAPIA DESCONGESTIVA (drenaje linfático manual) · CIRUGÍA: LIPOSUCCIÓN (fibrosis crónica), DERIVACIONES LINFÁTICO-VENOSAS (si quedan linfáticos), TRASPLANTE DE GANGLIOS (si no quedan) · NO DIURÉTICOS: sacan agua pero las PROTEÍNAS se CONCENTRAN → MÁS FIBROSIS.",
   ["Los linfáticos que quedan se miran con linfogammagrafía o verde de indocianina", "El 12 dic faltaron las derivaciones, el trasplante de ganglios y el porqué de los diuréticos"],
   pista="Linfedema → NUNCA diuréticos (MIR 25, 106).")
c2(D, T, "Lipedema: qué es, a quién afecta, clínica, diagnóstico y tratamiento más eficaz (vs linfedema).",
   "Acúmulo patológico de GRASA, sobre todo en PIERNAS, casi siempre MUJERES · DOLOR, sensibilidad, HEMATOMAS fáciles, limita la movilidad · genético y hormonal · diagnóstico CLÍNICO · NO mejora con PÉRDIDA DE PESO ni con DRENAJE LINFÁTICO · compresión + ejercicio → lo más eficaz: LIPOSUCCIÓN.",
   ["Histología: macrófagos M2, adipocitos hipertróficos dependientes de estradiol, fibrosis", "Se confunde con obesidad, celulitis o linfedema",
    "El 12 dic no respondiste esta parte"], img=["DG_T52_esquema_mama_linfedema.png"])
c2(D, T, "Dato del Libro Gordo (MIR 2022 #61): ¿qué nervios inervan el complejo areola-pezón?",
   "RAMAS CUTÁNEAS LATERALES de los NERVIOS INTERCOSTALES.",
   ["Los intercostales también lo irrigan (su variante arterial)", "Distractores: intercostobraquial, plexo cervical, torácico largo"])
case(D, T + " caso", "Caso (MIR 2026 #16, reescrita) · Mujer de 63 años con cáncer de endometrio estadio I tratada con histerectomía radical, linfadenectomía pélvica y paraaórtica, y radioterapia. Aumento progresivo de volumen de ambas piernas (ver imagen), sin fiebre ni dolor agudo. Stemmer positivo. ¿Actitud correcta?",
     ["A) Linfangitis: amoxicilina-clavulánico 10 días","B) Lipedema: actividad física de bajo impacto","C) Linfedema: presoterapia a medida y drenaje linfático manual","D) Sospecha de TVP: eco-doppler"],
     "C) LINFEDEMA: linfadenectomía pélvica + RT + Stemmer positivo → medidas físicas (presoterapia + drenaje linfático manual).",
     ["Cómo leer la imagen: aumento de volumen de AMBAS piernas, difuso, hasta los pies (dorso del pie y dedos hinchados), sin rojez ni lesiones; no hay asimetría de una sola pierna (iría contra TVP).",
      "❌ A: la linfangitis estaría roja, caliente, con fiebre.", "❌ B: el lipedema respeta los pies y no tiene relación con la cirugía ganglionar.",
      "❌ D: la TVP es aguda, dolorosa y casi siempre de una sola pierna.", "El linfedema no es solo del brazo: cualquier zona con drenaje alterado."],
     fimg=["DG_T52_MIR26_16_linfedema_mmii.png"], pista="Linfadenectomía + RT + Stemmer → linfedema.")
case(D, T + " caso", "Caso (MIR 2022 #62, reescrita) · Mujer de 57 años con mamoplastia de aumento con prótesis hace 4 años. Desde hace 2 años la mama izquierda está más dura, con molestias al esforzar el brazo; asimetría, mayor consistencia, deformidad e implante desplazado hacia la axila. Sin líquido ni masas. ¿Diagnóstico más probable?",
     ["A) Seroma crónico con colonización bacteriana","B) BIA-ALCL","C) Contractura capsular","D) Carcinoma ductal infiltrante"],
     "C) CONTRACTURA CAPSULAR: la complicación más frecuente de los implantes; mama DURA, deformada, dolorosa, implante desplazado.",
     ["❌ B: el BIA-ALCL da SEROMA tardío (mama hinchada con líquido), no dureza.", "❌ A: no hay líquido.", "❌ D: no hay masa; el cuadro es simétrico a la prótesis."],
     pista="Prótesis + mama dura y deformada = contractura capsular.")
save('cards_DG_T52_B2.json'); print(len(cards))
