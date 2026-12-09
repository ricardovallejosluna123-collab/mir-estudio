# -*- coding: utf-8 -*-
# NM T6 TEP B4 (corregido 9 dic): duración, inestable, filtro, prevención, otras embolias.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.NM)
lib2.AUTO.update({"TEP": "tromboembolismo pulmonar", "ETEV": "enfermedad tromboembólica venosa", "HNF": "heparina no fraccionada",
    "HBPM": "heparina de bajo peso molecular", "ACO": "anticoagulantes orales", "ACOD": "anticoagulantes orales de acción directa (rivaroxabán, apixabán, edoxabán, dabigatrán)",
    "AVK": "antivitamina K (acenocumarol, warfarina)", "INR": "índice normalizado de la protrombina", "SAF": "síndrome antifosfolípido",
    "VCI": "vena cava inferior", "rt-PA": "activador tisular del plasminógeno recombinante (alteplasa, reteplasa, tenecteplasa)",
    "VD": "ventrículo derecho", "UCI": "unidad de cuidados intensivos", "CID": "coagulación intravascular diseminada",
    "FiO2": "fracción inspirada de oxígeno", "PAS": "presión arterial sistólica", "HTP": "hipertensión pulmonar"})
D = "MIR::Neumologia::(Top 05) T6 Tromboembolismo pulmonar::B4 Duracion, TEP inestable y otras embolias"
T = "NM_T6 B4"
c2(D, T, "TEP: cuánto tiempo anticoagular según el factor desencadenante. (Fallaste el cáncer activo el 9 dic)",
   "Mínimo 3 MESES. Transitorio MAYOR → 3 meses y SUSPENDER. Persistente MAYOR (CÁNCER ACTIVO, SAF, recurrencias) → INDEFINIDA.",
   ["Transitorio menor (anticonceptivos, embarazo, viaje, inmovilización sin fractura) → 3-6 meses y valorar",
    "No provocado → extendida si bajo riesgo de sangrado · persistente no mayor (EII, autoinmunes no SAF) → extendida individualizada",
    "Extendida: tras 6 meses, ACOD a dosis REDUCIDA"],
   img=["NM_T6_tabla1_duracion_anticoag.png"], mnemo="«Mayor y pasajero = 3 meses; persiste = para siempre».",
   trampa="El cáncer activo NO es 3 meses: el factor sigue ahí → indefinida.")
c2(D, T, "TEP en CÁNCER ACTIVO y en SAF: duración y fármaco de elección.",
   "Los dos: anticoagulación INDEFINIDA. Cáncer: ACOD de elección (HBPM si alto riesgo de sangrado o interacciones). SAF: AVK (acenocumarol), NO ACOD.",
   [], pista="SAF → AVK indefinido.")
c2(D, T, "TEP INESTABLE (con shock): tratamiento de elección, cuándo empezarlo, fármacos y qué sigue después.",
   "FIBRINÓLISIS sistémica (rt-PA: alteplasa, reteplasa, tenecteplasa) tras el DIAGNÓSTICO DE CERTEZA (MIR 2013 #95), salvo riesgo de sangrado inasumible.",
   ["Después: HNF y luego ACO", "Por qué: el trombo tapona la salida del VD; la heparina no lo deshace, el fibrinolítico lo disuelve",
    "Alternativa más segura si hay riesgo de sangrado: reperfusión DIRIGIDA POR CATÉTER",
    "Vigilancia en UCI ≥ 24 h", "TEP ESTABLE: NO fibrinólisis"],
   img=["NM_T6_fig9_algoritmo_terapeutico.png"], pista="TEP + shock → fibrinólisis (MIR 2019 #155).")
c2(D, T, "TEP inestable con fibrinólisis CONTRAINDICADA o que FALLA: ¿qué se hace? (Dudaste el 9 dic)",
   "EMBOLECTOMÍA: QUIRÚRGICA (esternotomía) o PERCUTÁNEA (cateterismo).",
   ["Contraindicaciones absolutas típicas de la fibrinólisis: hemorragia o cirugía INTRACRANEAL reciente, ictus hemorrágico, sangrado activo",
    "La TROMBOENDARTERECTOMÍA es la cirugía programada de la HTP tromboembólica CRÓNICA, no la de urgencia"],
   img=["NM_T6_fig9_algoritmo_terapeutico.png"])
c2(D, T, "FILTRO de vena cava inferior: sus 3 indicaciones y qué hace (y qué no).",
   "1) CONTRAINDICACIÓN de anticoagular · 2) TEP RECURRENTE pese a anticoagulación correcta · 3) gran TROMBO FLOTANTE en la VCI (MIR 2023 #129).",
   ["Solo ATRAPA trombos nuevos: no trata el émbolo ya alojado", "Alternativa: LIGADURA de la cava (también en la tromboflebitis SÉPTICA PÉLVICA)"])
c2(D, T, "PREVENCIÓN de la ETEV: medidas, fármaco típico y duración tras cirugía.",
   "Caminar pronto + medidas FÍSICAS (compresión neumática, medias) o HEPARINA profiláctica (ENOXAPARINA 40 mg/día) o ACOD; filtro si no se puede anticoagular.",
   ["Mientras dure la inmovilización y hasta 4 SEMANAS tras la cirugía (sobre todo FRACTURA DE CADERA)", "Prevenir la TVP = prevenir el TEP (MIR)"])
c2(D, T, "EMBOLIA GRASA: contexto, cuándo aparece, tríada, prueba más sensible y específica y tratamiento. (Te faltó cuándo aparece el 9 dic)",
   "Fractura de HUESO LARGO (fémur) o PELVIS, a las 24-72 h: HIPOXEMIA + ALTERACIÓN NEUROLÓGICA + PETEQUIAS.",
   ["Puede haber fiebre, anemia y trombopenia", "Diagnóstico CLÍNICO; ANGIOTC = la más sensible y específica (y descarta TEP) (MIR 2025 #190)",
    "Neuroimagen si hay clínica neurológica", "Tratamiento de SOPORTE (corticoides controvertidos)"],
   det="Fémur roto + 1-3 días + confuso + petequias = EMBOLIA GRASA.")
c2(D, T, "EMBOLIA DE LÍQUIDO AMNIÓTICO: cuándo aparece, cuadro clínico, tratamiento y mortalidad. (Fallaste el caso el 9 dic)",
   "Durante el PARTO o en los 30 MIN siguientes: SHOCK + HIPOXEMIA + HEMORRAGIA por CID.",
   ["Rara (< 12/100.000 partos); reacción vasoespástica, inflamatoria o inmunitaria a restos amnióticos",
    "Tratamiento: soporte vital de madre y feto, TRANSFUSIÓN MASIVA, CESÁREA urgente si pérdida de bienestar fetal",
    "Mortalidad materna ≈ 20 %; secuelas neurológicas por hipoxia"],
   det="Parto + minutos después + shock + desaturación + sangrado por todas partes (fibrinógeno bajo) = LÍQUIDO AMNIÓTICO.")
c2(D, T, "EMBOLIA GASEOSA venosa vs arterial: clínica y POSICIÓN del paciente. (Te faltó «cabeza abajo» el 9 dic)",
   "VENOSA: DECÚBITO LATERAL IZQUIERDO + TRENDELENBURG (cabeza por DEBAJO del corazón). ARTERIAL: DECÚBITO SUPINO PLANO.",
   ["Venosa: disnea súbita, dolor torácico, shock (el aire va al pulmón)",
    "Arterial: diana el CEREBRO (confusión, focalidad), livedo, burbujas en arterias retinianas; puede ser PARADÓJICA por foramen oval",
    "Las dos: FiO2 ALTA; CÁMARA HIPERBÁRICA si daño de órganos (mejor en 4-6 h)", "Diagnóstico a menudo clínico y retrospectivo"],
   trampa="Supino plano es la ARTERIAL (no aumentar el edema cerebral); la venosa va de lado izquierdo y cabeza abajo.")
case(D, T + " caso", "Caso (propia) · Mujer de 64 años con adenocarcinoma de páncreas metastásico en quimioterapia, función renal normal y sin sangrado. TEP estable. Respecto a la anticoagulación, ¿qué es correcto?",
     ["A) Anticoagular 3 meses y suspender", "B) Indefinida, y un ACOD suele ser una opción preferente", "C) Indefinida, obligatoriamente con acenocumarol", "D) No anticoagular; colocar filtro de vena cava"],
     "B) INDEFINIDA, con ACOD preferente.",
     ["El cáncer activo es un factor PERSISTENTE MAYOR → la anticoagulación no se para.",
      "❌ A (la que marcaste): 3 meses es para el factor transitorio mayor (cirugía, fractura), que desaparece. El cáncer sigue ahí.",
      "❌ C: el AVK obligatorio es para el SAF, no para el cáncer. ❌ D: no hay contraindicación para anticoagular (no sangra), así que no toca filtro."])
case(D, T + " caso", "Caso (propia) · Varón de 70 años con TEP con shock (PAS 75 mmHg) operado hace 5 días de un hematoma subdural. ¿Mejor opción para reperfundir?",
     ["A) Fibrinólisis sistémica con alteplasa a dosis completa", "B) Embolectomía (quirúrgica o percutánea)", "C) Solo heparina no fraccionada en perfusión", "D) Tromboendarterectomía programada en un mes"],
     "B) EMBOLECTOMÍA.",
     ["Paso a paso: shock → hay que reperfundir. La cirugía INTRACRANEAL reciente es contraindicación ABSOLUTA de fibrinólisis → embolectomía.",
      "❌ A: riesgo de sangrado intracraneal inasumible. ❌ C: la heparina no deshace el trombo (y también sangra).",
      "❌ D: la tromboendarterectomía es para la HTP crónica, no para un shock hoy."])
case(D, T + " caso", "Caso (propia) · Gestante de 32 años que, a los 10 minutos del parto vaginal, presenta de forma brusca hipotensión grave, desaturación y sangrado profuso por la episiotomía y los puntos de punción, con fibrinógeno muy bajo. ¿Diagnóstico más probable?",
     ["A) TEP masivo por trombosis de vena ilíaca", "B) Embolia de líquido amniótico", "C) Embolia gaseosa venosa", "D) Embolia grasa"],
     "B) EMBOLIA DE LÍQUIDO AMNIÓTICO.",
     ["Datos llave: 10 MIN tras el PARTO + shock + hipoxemia + SANGRADO POR TODAS PARTES con fibrinógeno bajo (= CID).",
      "❌ A (la que marcaste): el TEP da shock e hipoxemia, pero NO una CID con sangrado difuso, y no es típico a los 10 minutos del parto.",
      "❌ C: necesita una entrada de aire (catéter, cirugía). ❌ D: necesita fractura de hueso largo y aparece a las 24-72 h."])
case(D, T + " caso", "Caso (MIR 2019 #155, reescrita) · Varón de 58 años, 3 semanas tras un esguince grave de tobillo: disnea de reposo, mareo, síncope; PAS 80 mmHg, intubado y con noradrenalina; eco con HTP; angioTC con trombos en ambas arterias pulmonares principales. ¿Qué mejora más rápido su hemodinámica?",
     ["A) Heparina sódica intravenosa", "B) Tromboendarterectomía pulmonar", "C) Fibrinólisis sistémica con alteplasa 100 mg", "D) Filtro en vena cava inferior"],
     "C) FIBRINÓLISIS SISTÉMICA.",
     ["TEP con shock → el fibrinolítico disuelve el trombo y es lo más rápido.",
      "❌ A: evita trombos nuevos, no deshace el actual. ❌ B: muy agresiva, de centros de referencia. ❌ D: no sirve para el émbolo que ya está."])
save('cards_NM_T6_B4.json')
print(len(cards))
