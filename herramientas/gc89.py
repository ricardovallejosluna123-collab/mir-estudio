# -*- coding: utf-8 -*-
# GC T8+T9 express (7-8 dic): patología médica en la gestación + diabetes gestacional. Formato nuevo + descarte.
from lib2 import *
import lib2
lib2.AUTO.update({
    "SGB": "estreptococo del grupo B (Streptococcus agalactiae)", "RPM": "rotura prematura de membranas", "i.v.": "intravenoso",
    "VHC": "virus de la hepatitis C", "VIH": "virus de la inmunodeficiencia humana", "VHS": "virus del herpes simple",
    "FA": "fosfatasa alcalina", "AST": "aspartato aminotransferasa (transaminasa)", "ALT": "alanina aminotransferasa (transaminasa)",
    "GGT": "gamma-glutamil-transpeptidasa", "DG": "diabetes gestacional", "DPG": "diabetes pregestacional",
    "SOG": "sobrecarga oral de glucosa", "IMC": "índice de masa corporal", "HbA1c": "hemoglobina glicosilada",
    "MCG": "monitorización continua de glucosa", "TIR": "tiempo en rango", "DM2": "diabetes mellitus tipo 2",
    "HPL": "lactógeno placentario humano", "CIR": "crecimiento intrauterino restringido", "UCI": "unidad de cuidados intensivos"})
D8 = "MIR::Ginecologia::(Top 21) T8 Patologia medica en la gestacion::B1 express"
D9 = "MIR::Ginecologia::(Top 12) T9 Diabetes gestacional::B1 express"
T8, T9 = "GC_T8 B1", "GC_T9 B1"

c2(D8, T8, "Hiperemesis gravídica grave: ¿qué se da ANTES del suero glucosado y qué complicación evita?",
   "TIAMINA antes de la glucosa → evita la ENCEFALOPATÍA DE WERNICKE.",
   ["- Hiperemesis = vómitos que impiden comer, pérdida ≥ 5 % del peso, 1.er trimestre.",
    "- Tratamiento: ingreso + sueroterapia + tiamina + antieméticos + apoyo psicológico.",
    "- Por qué: la glucosa gasta la poca tiamina que queda y desencadena el Wernicke.",
    "- Clase: era la opción CIERTA de una pregunta en la que mucha gente falló."])

c2(D8, T8, "Complicación quirúrgica más frecuente del embarazo y actitud ante la duda diagnóstica.",
   "APENDICITIS → ante la duda, LAPAROSCOPIA.",
   ["- Difícil: el embarazo da leucocitosis fisiológica y el útero desplaza el ciego."])

c2(D8, T8, "Colestasis intrahepática gestacional: clínica, analítica, diagnóstico, tratamiento y cuándo finalizar.",
   "PRURITO palmoplantar NOCTURNO sin lesiones, buen estado general · ↑ ÁCIDOS BILIARES (diagnóstico) · URSODESOXICÓLICO · finalizar A TÉRMINO con calma.",
   ["- Causa: estrógenos altos ↓ excreción de bilis; 2.ª mitad del embarazo.",
    "- Analítica: ↑ FA, colesterol y bilirrubina; transaminasas normales o algo altas.",
    "- Pronóstico materno excelente; el fetal depende de los ácidos biliares (muerte fetal ≈ 5 %).",
    "- Recurre en cada embarazo; NO evoluciona a hígado graso.",
    "- Clase: inducción ≈ 37-38 sem; si ácidos biliares > 100, semana 36. Nunca extracción urgente."],
   det="Embarazada 3.er trimestre + prurito nocturno palmoplantar + buen estado + ↑ ácidos biliares = colestasis gestacional.",
   pista="Prurito en el embarazo con eco y serologías normales → ursodesoxicólico.")

c2(D8, T8, "Colestasis gestacional vs hígado graso agudo del embarazo: ¿cómo se distinguen y qué actitud tiene cada uno?",
   "COLESTASIS: buen estado, PRURITO, ↑ ácidos biliares → ursodesoxicólico y término. HÍGADO GRASO: > 35 sem, MAL estado, dolor abdominal, vómitos, confusión, COAGULOPATÍA → FINALIZAR YA (cesárea), a cualquier edad gestacional.",
   ["- Colestasis recurre; hígado graso no.",
    "- Hígado graso: mortalidad materna muy alta; rara vez prurito."],
   det="Embarazada > 35 sem grave + dolor abdominal + coagulopatía (↓ fibrinógeno) = hígado graso agudo.")

c2(D8, T8, "Cardiopatía y embarazo: ¿lugar como causa de muerte materna, en qué cardiopatías se contraindica el embarazo y qué vía de parto se prefiere?",
   "1.ª causa de mortalidad materna NO obstétrica · contraindicado: valvulopatía aórtica, coartación, HIPERTENSIÓN PULMONAR, MARFAN, EISENMENGER, Fallot, miocardiopatía periparto · parto VAGINAL.",
   ["- Vaginal porque tiene menos morbimortalidad que la cesárea; evitar dilatación y expulsivo largos."],
   img=["GC_T8_recuerda_cardiopatas.png"],
   recuerda="Eisenmenger (Cardio T13): un shunt izquierda→derecha antiguo sube la presión pulmonar hasta invertirse (derecha→izquierda) → cianosis.")

c2(D8, T8, "Bacteriuria asintomática en el embarazo: cribado, cuándo tratar y antibiótico más cómodo. ¿Y la pielonefritis?",
   "Urocultivo a TODAS en el 1.er trimestre · tratar SIEMPRE · FOSFOMICINA 3 g dosis única. Pielonefritis (suele ser derecha) → cefalosporina i.v. 2.ª-3.ª generación.",
   ["- El embarazo no la hace más frecuente pero sí más grave: hasta 35 % → pielonefritis (la progesterona dilata los uréteres).",
    "- Otras opciones: amoxicilina, cefalosporinas, nitrofurantoína."])

c2(D8, T8, "Profilaxis intraparto frente al SGB: ¿a quién se pone, con qué antibiótico y cuándo se hace el cultivo? (incompleta el 8 dic)",
   "Cultivo VAGINAL y RECTAL en la SEMANA 35-37 · PENICILINA o AMPICILINA i.v. intraparto si: hijo previo con sepsis por SGB o UROCULTIVO + para SGB (siempre) · cultivo + · cultivo no hecho + riesgo (RPM > 18 h, PRETÉRMINO, FIEBRE intraparto).",
   ["- Cultivo negativo → no profilaxis.",
    "- Alérgica: antibiograma → eritromicina o clindamicina.",
    "- Por qué en el parto: el bebé se contagia al pasar por el canal; antes no sirve, la vagina se recoloniza.",
    "- Tu respuesta: faltó el urocultivo + para SGB, el antibiótico, la semana del cultivo y pretérmino/fiebre."],
   img=["GC_T8_fig1_SGB.png"], pista="SGB + de parto → ingreso en dilatación + penicilina i.v.")

c2(D8, T8, "¿Qué infecciones maternas contraindican las pruebas invasivas intraparto (microtoma de sangre fetal, monitorización interna)?",
   "VHC, VIH y VHS.", [], img=["GC_T8_recuerda_VHC_VIH_VHS.png"], mnemo="«Las 3 V»: no pinchar al feto.")

case(D8, T8 + " caso", "Caso (MIR 2018 #83, reescrita; FALLADA el 8 dic) · Gestante de 32 semanas con picor generalizado de 10 días, peor por la noche, sin lesiones. Buen estado. AST 70 y ALT 80 UI/L (normal < 40), FA 160, GGT 120, bilirrubina 2,1 mg/dL (normal < 1,2); hemograma y coagulación normales. Eco abdominal normal; serologías y autoanticuerpos negativos. ¿Actitud?",
     ["A) Finalizar urgente por hígado graso agudo.", "B) Ácido ursodesoxicólico por colestasis intrahepática gestacional.", "C) Biopsia hepática.", "D) Colangiorresonancia para descartar colangitis esclerosante primaria."],
     "B) Ácido ursodesoxicólico (colestasis intrahepática gestacional).",
     ["- Paso 1: embarazada del 3.er trimestre + PRURITO nocturno sin lesiones + buen estado → colestasis gestacional.",
      "- Paso 2: la analítica de colestasis (FA, GGT, bilirrubina) con transaminasas algo altas encaja.",
      "- ❌ A: el hígado graso da mal estado, dolor y COAGULOPATÍA; aquí la coagulación es normal.",
      "- ❌ C: invasiva y no cambia nada; el diagnóstico es clínico + ácidos biliares.",
      "- ❌ D (la que marcaste): la GGT alta tira hacia la vía biliar, pero la eco es normal (sin dilatación) y los autoanticuerpos negativos; en el embarazo, lo frecuente es la colestasis gestacional."],
     pista="Prurito + 3.er trimestre + buen estado = colestasis → ursodesoxicólico.")

case(D8, T8 + " caso", "Caso (MIR 2020 #66, reescrita) · Primigesta de 39+5 semanas con RPM y contracciones regulares; exudado vaginorrectal de la semana 36 positivo para SGB. Cérvix a 5 cm. ¿Actitud?",
     ["A) Ingreso en dilatación + penicilina i.v.", "B) Alta y penicilina en el expulsivo.", "C) Ingreso sin antibiótico mientras no tenga fiebre.", "D) Eco y Doppler en consultas antes de decidir."],
     "A) Ingreso en la sala de dilatación + profilaxis con penicilina i.v.",
     ["- Está de parto (5 cm) y el cultivo es positivo → profilaxis ya.",
      "- ❌ B: está de parto, no se va a casa, y esperar al expulsivo no da tiempo de proteger al bebé.",
      "- ❌ C: la profilaxis no espera a la fiebre.", "- ❌ D: no hay nada que estudiar."])

# T9 Diabetes gestacional
c2(D9, T9, "¿Por qué aparece la diabetes gestacional y por qué el cribado se hace en la semana 24-28?",
   "El HPL sube desde la semana 22-24 y causa RESISTENCIA A LA INSULINA → cribado en la 24-28 (antes saldría falsamente normal).",
   ["- También contribuyen estrógenos, progesterona y cortisol (MIR 21, 71)."])

c2(D9, T9, "DG: ¿a quién se hace cribado precoz en el 1.er trimestre y qué se hace si sale negativo?",
   "Edad > 35 · IMC > 30 · DG previa o diabetes en familiar de 1.er grado · macrosomía o polihidramnios previos · prediabetes → si negativo, repetir en la 24-28.",
   [])

c2(D9, T9, "Estrategia en 2 pasos de la DG (España): cribado y confirmación con sus cortes.",
   "O'SULLIVAN: 50 g, sin ayuno, glucemia a la hora ≥ 140 = positivo (24-28 sem) → SOG 100 g: 105 · 190 · 165 · 145; ≥ 2 alterados = DG; 1 = intolerancia → repetir en 3 semanas.",
   ["- El O'Sullivan es solo CRIBADO, nunca diagnóstico.",
    "- Clase: un cribado positivo es positivo para siempre → en la 24-28 se va directo a la SOG 100.",
    "- Tercer trimestre sin cribado previo, o macrosomía/polihidramnios → SOG 100 directa."],
   img=["GC_T9_fig1_cribado_DG.png"], mnemo="«100 g → 105 y luego 190-165-145: sube a la hora y baja 25 y 20». «50 cribo, 75 un paso, 100 confirmo».")

c2(D9, T9, "Estrategia en 1 paso de la DG y criterios de diabetes franca (DPG) en la 1.ª visita.",
   "1 PASO: SOG 75 g → 92 · 180 · 153; 1 valor alterado = DG (el GEDE español no la recomienda, sobrediagnostica). DIABETES FRANCA: basal ≥ 126 (×2) · azar ≥ 200 + clínica · HbA1c ≥ 6,5 % · SOG 75 g 2 h ≥ 200.",
   [], pista="MIR 25, 155: la estrategia en 1 paso usa 75 g.")

c2(D9, T9, "Tratamiento escalonado de la DG y objetivos glucémicos. (incompleta el 8 dic)",
   "1) DIETA + EJERCICIO · 2) INSULINA (elección) si en 1-2 sem no hay objetivos (≥ 2 controles alterados a la misma hora) o sobrecrecimiento fetal · 3) METFORMINA si rechaza o no maneja la insulina. Objetivos: basal < 95 · 1 h < 140 · 2 h < 120.",
   ["- Pauta: basal nocturna si la basal está alta; rápida antes de comer si las posprandiales.",
    "- Insulina segura: prácticamente no atraviesa la placenta.",
    "- Resto de antidiabéticos orales contraindicados.",
    "- 4 glucemias capilares/día; HbA1c NO de rutina en la DG.",
    "- Tu respuesta: faltaron la metformina y los objetivos numéricos."])

c2(D9, T9, "Amenaza de parto pretérmino en una gestante diabética: ¿qué tocolítico está contraindicado y cuáles se usan?",
   "NO BETAMIMÉTICOS (ritodrina: suben la glucosa) → ATOSIBÁN o NIFEDIPINO.", [])

c2(D9, T9, "DG: ¿cuándo y cómo se finaliza el embarazo y qué control glucémico se hace en el parto?",
   "Bien controlada: sin pasar de la 39-40 · con insulina o macrosomía: inducción desde la 38+6 · vía VAGINAL (cesárea si peso estimado > 4.500 g) · en el parto: suero glucosado + insulina, objetivo 70-110 mg/dL.",
   [], img=["GC_T9_tabla1_manejo_DG.png"])

c2(D9, T9, "Complicaciones fetales de la diabetes gestacional y su mecanismo.",
   "MACROSOMÍA (distocia de hombros) · MIOCARDIOPATÍA HIPERTRÓFICA · HIPOGLUCEMIA NEONATAL · INMADUREZ PULMONAR.",
   ["- Mecanismo: la glucosa pasa al feto, la insulina no → hiperinsulinismo fetal (la insulina actúa como hormona de crecimiento); al nacer sigue con la insulina alta y sin la glucosa materna → hipoglucemia.",
    "- Madre: ITU, candidiasis, polihidramnios, HTA, prematuridad; a largo plazo DM2."],
   mnemo="Clase: «niños gorditos, corazones gorditos».")

c2(D9, T9, "Diabetes pregestacional: malformación MÁS FRECUENTE y MÁS ESPECÍFICAS. (fallada el 8 dic)",
   "Más frecuentes: CARDIOPATÍAS (congénitas) · más específicas: SÍNDROME DE REGRESIÓN CAUDAL y COLON IZQUIERDO HIPOPLÁSICO.",
   ["- Tu respuesta: pusiste miocardiopatía hipertrófica y macrosomía; son COMPLICACIONES de la hiperglucemia, no malformaciones (las malformaciones se forman en el 1.er trimestre).",
    "- Por eso el consejo preconcepcional: embarazarse con HbA1c < 6,5 % (ideal < 6 %).",
    "- Clase: la DPG da fetos pequeños (CIR, por vasculopatía placentaria); la DG, grandes."])

c2(D9, T9, "Diabetes pregestacional: controles durante el embarazo, TIR con sensor y cuándo finalizar.",
   "HbA1c cada 4-8 sem (< 6,5 % 1.er trimestre, < 6 % después) · fondo de ojo al inicio y a las 28 sem · TIR 63-140 mg/dL > 70 % del tiempo · finalizar 39-40 (desde 36+0 si mal control).",
   ["- Retinopatía proliferativa NO contraindica el parto vaginal (se acorta el expulsivo)."],
   img=["GC_T9_regla_70_25_4.png"], mnemo="«70-25-4»: > 70 % en rango, < 25 % por encima de 140, < 4 % por debajo de 63.",
   trampa="70-180 es el rango de la persona NO embarazada.")

c2(D9, T9, "DG tras el parto: ¿cuándo y cómo se reclasifica y cómo se interpreta?",
   "6-12 semanas posparto: SOG 75 g a las 2 h → ≥ 200 DM2 · 140-199 prediabetes (control anual) · < 140 normal (cada 3 años).", [])

case(D9, T9 + " caso", "Caso (MIR 2023 #72, reescrita; dudaste A/D el 8 dic) · Primigesta de 25 semanas, sin antecedentes. O'Sullivan (50 g, glucemia a la hora; normal < 140) = 172 mg/dL. ¿Cómo proceder?",
     ["A) Diagnosticar DG porque supera 165.", "B) SOG 100 g solo si tiene factores de riesgo.", "C) Derivar a urgencias por riesgo fetal.", "D) SOG 100 g para confirmar o descartar."],
     "D) Sobrecarga oral de glucosa de 100 g.",
     ["- El O'Sullivan es CRIBADO: positivo (≥ 140) → siempre SOG 100 g para confirmar.",
      "- ❌ A: 165 es el corte de las 2 h de la SOG 100, no del O'Sullivan; el cribado nunca diagnostica.",
      "- ❌ B: no depende de los factores de riesgo.", "- ❌ C: no es una urgencia."],
     pista="O'Sullivan + → SOG 100 g, siempre.")

case(D9, T9 + " caso", "Caso (propia; FALLADA el 8 dic) · Gestante de 34 años, IMC 34, primer hijo de 4.300 g. Semana 26, SOG 100 g: basal 98, 1 h 195, 2 h 160, 3 h 130 mg/dL (cortes 105/190/165/145). ¿Diagnóstico y actitud?",
     ["A) DG: dieta y ejercicio.", "B) DG: insulina basal nocturna.", "C) Intolerancia: repetir la SOG 100 en 3 semanas.", "D) Normal: no más estudios."],
     "C) Intolerancia a los hidratos de carbono → repetir la SOG 100 en 3 semanas.",
     ["- Paso 1: compara cada valor con su corte: basal 98 < 105 ✔ · 1 h 195 ≥ 190 ✘ · 2 h 160 < 165 ✔ · 3 h 130 < 145 ✔.",
      "- Paso 2: solo 1 alterado → no llega a DG (hacen falta ≥ 2) → intolerancia → repetir en 3 semanas.",
      "- ❌ A (la que marcaste) y B: el IMC y la macrosomía previa son factores de riesgo para hacer el cribado, NO cambian los criterios diagnósticos.",
      "- ❌ D: un valor alterado no es normal; hay que repetir."],
     pista="Cuenta los valores uno a uno: 1 alterado = intolerancia, ≥ 2 = DG.")

case(D9, T9 + " caso", "Caso (propia; acertada con duda el 8 dic) · DG de 3 semanas con dieta y ejercicio a las 30 semanas. Basales 101, 104, 99 y 106 mg/dL; posprandiales a la hora 118-132. Peso fetal en p60. ¿Qué hacer?",
     ["A) Mantener dieta y ejercicio.", "B) Añadir insulina basal nocturna.", "C) Añadir insulina rápida antes de cada comida.", "D) Añadir glibenclamida oral."],
     "B) Insulina basal nocturna.",
     ["- Las BASALES están por encima de 95 (≥ 2 controles a la misma hora) → falla la basal → insulina basal (nocturna).",
      "- ❌ A: ya pasaron las 1-2 semanas sin objetivos.",
      "- ❌ C: la rápida es para posprandiales altas; aquí están bien (< 140).",
      "- ❌ D: los antidiabéticos orales distintos de la metformina están contraindicados."])

case(D9, T9 + " caso", "Caso (MIR 2026 #188, reescrita; FALLADA el 8 dic) · Gestante con diabetes tipo 1 y sensor MCG. ¿Qué rango define el TIR en el embarazo y qué % del tiempo debe estar en él?",
     ["A) 70-180 mg/dL, > 70 %.", "B) 70-140 mg/dL, > 50 %.", "C) 60-130 mg/dL, > 90 %.", "D) 63-140 mg/dL, > 70 %."],
     "D) 63-140 mg/dL, más del 70 % del tiempo.",
     ["- En el embarazo el rango es más estricto: 63-140.",
      "- ❌ A (la que marcaste): 70-180 es el TIR de la persona NO embarazada (el distractor típico).",
      "- ❌ B y C: cifras inventadas."],
     fimg=[], img=["GC_T9_regla_70_25_4.png"], pista="Embarazo: TIR 63-140 → 70-25-4.")

# Sorpresas del Libro Gordo (no cupieron)
case(D9, T9 + " sorpresa", "Sorpresa (MIR 2025 #155, reescrita) · Para diagnosticar la diabetes gestacional con la estrategia en UN paso, ¿qué prueba se hace?",
     ["A) O'Sullivan con 50 g.", "B) Sobrecarga oral con 75 g de glucosa.", "C) Sobrecarga oral con 100 g de glucosa.", "D) HbA1c."],
     "B) Sobrecarga oral de 75 g (92 · 180 · 153; 1 valor alterado = DG).",
     ["- 50 g = cribado (2 pasos); 100 g = confirmación (2 pasos); 75 g = 1 paso.",
      "- ❌ D: la HbA1c no diagnostica la DG."])

case(D9, T9 + " sorpresa", "Sorpresa (MIR 2021 #71, reescrita) · En una gestante sin factores de riesgo, ¿cuándo se hace el cribado de diabetes gestacional?",
     ["A) En la primera visita.", "B) Semana 12-14.", "C) Semana 24-28.", "D) Semana 32-34."],
     "C) Semana 24-28.",
     ["- Es cuando el HPL ya ha generado resistencia a la insulina.",
      "- ❌ A y B: solo si hay factores de riesgo (cribado precoz). ❌ D: tarde."])

save('cards_GC_T8T9.json')
print(len(cards))
