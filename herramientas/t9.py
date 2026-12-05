# -*- coding: utf-8 -*-
# CD T9 HTA (deuda, 4 dic): B1 clasificación y medida, B2 etiología y renovascular, B3 repercusiones y evaluación, B4 tratamiento y crisis. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
lib2.AUTO.update({"PA": "presión arterial", "PAS": "presión arterial sistólica", "PAD": "presión arterial diastólica",
                  "MAPA": "monitorización ambulatoria de la PA (24 h)", "AMPA": "automedida de la PA en casa",
                  "SRAA": "sistema renina-angiotensina-aldosterona", "ARA-II": "antagonistas del receptor de angiotensina II",
                  "CV": "cardiovascular", "AOS": "apnea obstructiva del sueño", "IRC": "insuficiencia renal crónica",
                  "AINE": "antiinflamatorios no esteroideos", "FGe": "filtrado glomerular estimado", "DM": "diabetes mellitus",
                  "FA": "fibrilación auricular", "HBP": "hiperplasia benigna de próstata", "MMII": "miembros inferiores", "AV": "auriculoventricular"})
B = "MIR::Cardiologia::(Top 07) T9 Hipertension arterial::"
D1, D2, D3, D4 = B + "B1 Clasificacion, medida y MAPA", B + "B2 Etiologia y renovascular", B + "B3 Repercusiones y evaluacion", B + "B4 Tratamiento, crisis y resistente"
T1, T2, T3, T4 = "CD_T9 B1", "CD_T9 B2", "CD_T9 B3", "CD_T9 B4"

# ---------- B1
c2(D1, T1, "HTA: principal mecanismo fisiopatológico y el secundario.",
   "1.º DISFUNCIÓN ENDOTELIAL (menos óxido nítrico y prostaciclina, más endotelina-1) (MIR 19, 68). 2.º activación excesiva del SRAA.",
   ["Cambios estructurales: HIPERTROFIA de la capa MEDIA de las arterias de resistencia y RIGIDEZ de las grandes arterias."],
   trampa="NO es el sistema simpático el principal responsable.")
c2(D1, T1, "Clasificación de la PA en consulta (3 categorías) y cuándo se dan fármacos en cada una.",
   "NO ELEVADA: < 120/70 → nada. ELEVADA: 120-139 / 70-89 → estilo de vida; fármacos solo si ≥ 130/80 + riesgo CV ALTO (> 10 %) y no se controla en 3 meses. HTA: ≥ 140/90 → estilo de vida + FÁRMACOS DESDE EL PRINCIPIO.",
   [], img=["CD_T9_tabla1_clasificacion_PA.png"])
c2(D1, T1, "Cifras de HTA según dónde se mida: consulta, AMPA (casa) y MAPA (día, noche y 24 h).",
   "CONSULTA: ≥ 140/90. AMPA: ≥ 135/85. MAPA: DÍA ≥ 135/85, NOCHE ≥ 120/75, 24 h ≥ 130/80.",
   [], mnemo="Casa y día = 135/85; noche = 120/75; consulta = 140/90.")
c2(D1, T1, "Tipos de HTA por edad: sistólica aislada vs diastólica aislada. ¿Qué cifra predice mejor el riesgo en el anciano?",
   "SISTÓLICA AISLADA: la forma típica del ANCIANO (rigidez arterial). DIASTÓLICA AISLADA: JÓVENES OBESOS, bajo riesgo. En el anciano predice mejor la PAS.",
   [], trampa="En jóvenes NO es típica la sistólica aislada (MIR 19, 68).")
c2(D1, T1, "Cribado de HTA (semFYC): cada cuánto en adultos y cuándo ANUAL.",
   "Adultos: cada 3-5 AÑOS. ANUAL si > 40 AÑOS o con factor de riesgo (sobrepeso, PA elevada, personas negras) (MIR 22, 193).", [])
c2(D1, T1, "PA ≥ 160/100 o ≥ 180/110 en consulta: ¿qué se hace?",
   "≥ 160/100: confirmar con otra medida en < 1 MES. ≥ 180/110: descartar EMERGENCIA hipertensiva; si no lo es, confirmar en < 1 SEMANA.",
   ["En general la HTA se confirma con MAPA/AMPA (mejor) o una 2.ª consulta."])
c2(D1, T1, "Medida correcta de la PA en consulta: postura, cuántas tomas y qué hacer en la PRIMERA visita.",
   "Sentado 5 min, pies en el suelo, brazo a la altura del corazón. 3 tomas separadas 1-2 min; el valor es la MEDIA de las 2 ÚLTIMAS. 1.ª visita: medir en LOS DOS BRAZOS (diferencia > 10 mmHg → estenosis arterial o coartación) y descartar HIPOTENSIÓN ORTOSTÁTICA.",
   ["Ortostática: baja PAS ≥ 20 o PAD ≥ 10 a los 1-3 min de ponerse de pie."])
c2(D1, T1, "HTA de BATA BLANCA vs HTA ENMASCARADA: definición, frecuencia y en quién.",
   "BATA BLANCA: alta en CONSULTA, normal en CASA; 30-40 %, MUJERES y ANCIANOS. ENMASCARADA: normal en consulta, ALTA en CASA (es HTA real) (MIR 21, 134); 15 %, HOMBRES, JÓVENES y deportistas.",
   ["La bata blanca no es HTA, pero tiene más riesgo CV que la población general."],
   mnemo="«Enmascarada = se esconde en la consulta».")
c2(D1, T1, "MAPA: patrones circadianos (dipper, no dipper, riser, dipper extremo) y cuál es el normal.",
   "DIPPER (NORMAL): la PA baja > 10 % por la noche. NO DIPPER: baja < 10 %. RISER: SUBE por la noche. DIPPER EXTREMO: baja > 20 % (enfermedad arterial periférica). Todos menos el dipper = PEOR pronóstico.",
   ["MAPA sirve sobre todo para descartar bata blanca, resistencia aparente o síntomas de hipotensión."], det="Medias normales + bajada nocturna > 10 % = normotensión y patrón dipper (MIR 20, 24).")

# ---------- B2
c2(D2, T2, "HTA: porcentaje de esencial vs secundaria y causa más frecuente de HTA SECUNDARIA.",
   "ESENCIAL: 65-90 %. SECUNDARIA: 10-35 %. Causa secundaria MÁS FRECUENTE: HIPERALDOSTERONISMO PRIMARIO.",
   ["Por eso se considera pedir a todos los hipertensos el cociente ALDOSTERONA/RENINA (el potasio puede ser normal)."],
   img=["CD_T9_recuerda_causa_HTA.png"])
c2(D2, T2, "¿Cuándo sospechar HTA SECUNDARIA? (4 situaciones)",
   "1) JOVEN < 40 años (si es obeso, descartar primero APNEA del sueño) 2) Síntomas o signos de una causa 3) HTA RESISTENTE (hasta 50 % son secundarias) 4) HTA MALIGNA precoz.", [])
c2(D2, T2, "Fármacos y drogas que suben la PA.",
   "AINE (MIR 16, 174), ANTICONCEPTIVOS con ESTRÓGENO, CICLOSPORINA, CORTICOIDES, ERITROPOYETINA, ALCOHOL, COCAÍNA y anfetaminas.",
   ["Los anticonceptivos de SOLO PROGESTÁGENO no suben la PA de forma crónica."],
   mnemo="«ACCEA»: AINE, Anticonceptivos, Ciclosporina, Corticoides, EPO, Alcohol (+ cocaína).")
c2(D2, T2, "Causas ENDOCRINAS de HTA y otras causas no renales.",
   "ENDOCRINAS: hiperaldosteronismo primario, Cushing, feocromocitoma, acromegalia, hiper/hipotiroidismo, hiperparatiroidismo, carcinoide. OTRAS: COARTACIÓN DE AORTA, APNEA del sueño, hipertensión intracraneal.", [])
c2(D2, T2, "HTA RENOVASCULAR: 2 causas y en quién aparece cada una. ¿Cuál re-estenosa más?",
   "DISPLASIA FIBROMUSCULAR: MUJER JOVEN (~ 32 años). ATEROSCLEROSIS: VARÓN mayor (~ 50 años) con factores de riesgo; re-estenosa MÁS (35 %) tras angioplastia.",
   [], img=["CD_T9_tabla2_renovascular.png"])
c2(D2, T2, "HTA RENOVASCULAR: mecanismo, alteración analítica y pistas clínicas.",
   "Riñón mal perfundido → activa el SRAA → HTA + ALCALOSIS METABÓLICA HIPOPOTASÉMICA (hiperaldosteronismo hiperreninémico). PISTAS: comienzo BRUSCO, < 30 años mujer o > 60 varón, mala respuesta, aterosclerosis en otros sitios, SOPLO abdominal, ASIMETRÍA renal, FRACASO RENAL o bajada brusca (> 50 mmHg) con IECA/ARA-II.",
   [], img=["CD_T9_recuerda_renovascular.png"],
   det="Hipertenso bien controlado que empeora de golpe = piensa en renovascular.")
c2(D2, T2, "HTA RENOVASCULAR: pruebas en orden y tratamiento.",
   "1) ECO-DOPPLER renal (cribado) 2) ANGIO-RM 3) ARTERIOGRAFÍA (definitiva). Tratamiento: IECA/ARA-II (salvo bilateral o monorreno) + ANGIOPLASTIA: con BALÓN simple en la displasia; con STENT en la aterosclerosis (solo en los de más riesgo).",
   ["Si la angioplastia falla → cirugía (bypass aortorrenal, autotrasplante…)."],
   trampa="IECA/ARA-II CONTRAINDICADOS en estenosis BILATERAL o unilateral en RIÑÓN ÚNICO (pierden la vasoconstricción de la eferente → cae el filtrado).")

# ---------- B3
c2(D3, T3, "MIOCARDIOPATÍA HIPERTENSIVA: qué le pasa al VI al principio y al final.",
   "Al principio: HIPERTROFIA CONCÉNTRICA → disfunción DIASTÓLICA → IC con FEVI PRESERVADA. Al final: DILATACIÓN (hipertrofia excéntrica) → IC con FEVI DEPRIMIDA.",
   ["También favorece isquemia (más demanda + aterosclerosis) y FA (dilata la aurícula).", "Los antihipertensivos revierten la hipertrofia."])
c2(D3, T3, "HTA y riñón: nombre de la lesión y qué lugar ocupa como causa de IRC.",
   "NEFROANGIOESCLEROSIS. 2.ª causa de IRC (1.ª en > 65 años). La HTA es el principal factor de PROGRESIÓN de la IRC.", [])
c2(D3, T3, "Cefalea hipertensiva típica y qué es la ENCEFALOPATÍA HIPERTENSIVA.",
   "Cefalea OCCIPITAL al DESPERTAR (PAD > 110). ENCEFALOPATÍA: déficit neurológico TRANSITORIO con HTA severa: baja el nivel de conciencia, EDEMA DE PAPILA, hipertensión intracraneal, convulsiones.",
   ["Signos focales → piensa en ICTUS, no en encefalopatía."])
c2(D3, T3, "HTA MALIGNA: definición, paciente típico, anatomía patológica y clínica.",
   "EMERGENCIA hipertensiva con daño MICROVASCULAR en varios órganos; VARÓN ~ 40 años. AP: NECROSIS FIBRINOIDE y arterioloesclerosis hiperplásica «en CAPAS DE CEBOLLA».",
   ["Clínica: EDEMA DE PAPILA/hemorragias retinianas, fallo renal rápido, encefalopatía, IC, ANEMIA HEMOLÍTICA microangiopática, hiperaldosteronismo hiperreninémico."],
   img=["CD_T9_recuerda_HTA_maligna.png"])
c2(D3, T3, "Analítica básica a TODO hipertenso antes de tratar.",
   "ECG + Hb, CREATININA y filtrado, Na y K, GLUCOSA y HbA1c, PERFIL LIPÍDICO, TSH + orina con cociente ALBÚMINA/CREATININA. Considerar cociente ALDOSTERONA/RENINA.",
   ["Riesgo CV: SCORE2 (40-69 años), SCORE2-OP (≥ 70), SCORE2-Diabetes."], siglas=[("HbA1c", "hemoglobina glicosilada"), ("TSH", "hormona estimulante del tiroides")])
c2(D3, T3, "Exploración física del hipertenso: qué buscar (5 cosas clave).",
   "IMC y CINTURA; PULSOS (retraso RADIAL-FEMORAL = coartación); SOPLOS carotídeo y ABDOMINAL (estenosis renal); riñones palpables (poliquistosis); signos ENDOCRINOS (Cushing, tiroides, manchas café con leche → feocromocitoma).",
   ["Fondo de ojo: en diabéticos y si PA ≥ 180/110.", "Polisomnografía: si sospecha de AOS, HTA resistente o patrón no dipper/riser."],
   siglas=[("IMC", "índice de masa corporal")])

# ---------- B4
c2(D4, T4, "Objetivo de PA en el tratamiento y cuándo es más laxo.",
   "En TODOS: < 130/80 (óptimo 120-129 / 70-79). Más laxo (PAS < 140) si ≥ 85 AÑOS, FRÁGIL, esperanza de vida < 3 años o HIPOTENSIÓN ORTOSTÁTICA.", [])
c2(D4, T4, "Medidas higiénico-dietéticas: cuál baja MÁS la PA y cifras de sal, ejercicio y alcohol.",
   "La que más baja: PERDER PESO (~ 5 mmHg por cada 5 kg). SODIO < 2 g/día (5 g de sal). POTASIO > 3,5 g. EJERCICIO ≥ 150 min/semana moderado. ALCOHOL: mejor nada (máx. 100 g/semana). Dieta mediterránea o DASH.",
   [], img=["CD_T9_tabla3_medidas_estilo_vida.png"],
   trampa="Dejar de FUMAR no baja la PA (pero se recomienda igual).")
c2(D4, T4, "Fármacos de 1.ª LÍNEA en HTA y el ESQUEMA de tratamiento.",
   "1.ª línea: IECA/ARA-II, CALCIOANTAGONISTAS DIHIDROPIRIDÍNICOS y TIAZIDAS. Escalón 1: 2 fármacos en 1 PASTILLA (IECA/ARA-II + calcioantagonista o tiazida). Escalón 2: los 3. Escalón 3: confirmar HTA resistente y añadir ESPIRONOLACTONA.",
   ["Empezar con UN solo fármaco: frágiles, ≥ 85 años o PA elevada (no HTA).", "Betabloqueante desde el inicio solo si tiene otra indicación (IC, cardiopatía isquémica, FA)."],
   img=["CD_T9_fig1_algoritmo_tto.png"])
c2(D4, T4, "IECA y ARA-II: indicaciones preferentes y contraindicaciones.",
   "INDICADOS: IC con FEVI deprimida, post-IAM, HTA renovascular, ENFERMEDAD RENAL crónica, DIABETES. CONTRAINDICADOS: EMBARAZO (y mujer fértil sin anticoncepción), HIPERPOTASEMIA, estenosis renal BILATERAL o en monorreno, fracaso renal agudo.",
   ["ARA-II: si el IECA da TOS o angioedema."], img=["CD_T9_tabla4_farmacos_indicaciones.png"],
   siglas=[("IAM", "infarto agudo de miocardio")])
c2(D4, T4, "TIAZIDAS y BETABLOQUEANTES: cuándo se prefieren y cuándo se evitan.",
   "TIAZIDAS: preferidas en ANCIANOS, HTA sistólica aislada e IC; evitar en GOTA (MIR 13, 221), embarazo, hipopotasemia, hipercalcemia, DM, dislipemia. BETABLOQUEANTES: IC con FEVI deprimida, cardiopatía isquémica, taquiarritmias, hipertiroidismo, embarazo; evitar en ASMA/broncoespasmo, bloqueo AV, claudicación, deportistas, DM.",
   [], img=["CD_T9_tabla4_farmacos_indicaciones.png"])
c2(D4, T4, "CALCIOANTAGONISTAS y ALFABLOQUEANTES: cuándo se prefieren y cuándo se evitan.",
   "DIHIDROPIRIDÍNICOS (amlodipino): preferidos en ANCIANOS, HTA sistólica y angina con contraindicación de betabloqueante; evitar con EDEMAS en piernas y taquiarritmias. NO DIHIDROPIRIDÍNICOS (verapamilo, diltiazem): evitar con FEVI DEPRIMIDA, bloqueo AV y estreñimiento. ALFABLOQUEANTES: 2.ª línea, útiles en HBP; evitar en hipotensión ortostática.", [])
c2(D4, T4, "URGENCIA vs EMERGENCIA hipertensiva: diferencia, plazo, vía y fármacos.",
   "Ambas con PA ≥ 180/110. URGENCIA: SIN daño agudo de órganos → bajar en < 24 h, ORAL (captopril, furosemida, amlodipino). EMERGENCIA: CON daño agudo (encefalopatía, IAM, edema de pulmón, disección, eclampsia…) → bajar en < 1 HORA, INGRESO, IV (NITROPRUSIATO, nitroglicerina, LABETALOL, urapidil, furosemida).",
   [], img=["CD_T9_regla_urgencia_emergencia.png"],
   mnemo="«UR-GEN-CIA en 1 D-Í-A; E-MER-GEN-CIA en 1 H-O-R-A».", siglas=[("IV", "intravenosa")])
c2(D4, T4, "HTA RESISTENTE: definición, causa más frecuente de pseudo-resistencia y pasos a seguir.",
   "PA ≥ 140/90 pese a 3 FÁRMACOS a dosis correctas incluyendo un DIURÉTICO. Pseudo-resistencia: MALA ADHERENCIA (lo más frecuente) y BATA BLANCA. PASOS: 1) MAPA/AMPA para confirmarla (MIR 17, 62) 2) descartar HTA SECUNDARIA (MIR 18, 2) 3) añadir 4.º fármaco: ESPIRONOLACTONA.",
   ["Alternativa a más fármacos: DENERVACIÓN RENAL por cateterismo."],
   trampa="Lo PRIMERO no es añadir un 4.º fármaco: primero confirmar con MAPA que no es bata blanca.")
c2(D4, T4, "HTA en el ANCIANO: qué tipo predomina, objetivos y si la edad limita tratar.",
   "Predomina la SISTÓLICA AISLADA (rigidez arterial), más bata blanca y resistente. Mismos objetivos y fármacos que en jóvenes; solo más laxos si ≥ 85 años, frágil o < 3 años de vida. La edad sola NO es motivo para no tratar.", [])

# ---------- Casos
case(D2, T2 + " caso", "Caso (MIR 2024 #17, reescrita) · Varón de 63 años, fumador, con PA 180/110. Empieza enalapril 10 mg. A la semana PA bien controlada pero creatinina 3 mg/dl (FGe 22). Soplo abdominal. ¿Qué es más probable?",
     ["A) Estenosis UNILATERAL de la arteria renal; el enalapril quita la vasoconstricción de la eferente", "B) Nefritis intersticial por enalapril", "C) Estenosis BILATERAL de las arterias renales; el enalapril quita la vasoconstricción de la eferente", "D) Insuficiencia renal aguda por la crisis hipertensiva"],
     "C) Estenosis renal BILATERAL.",
     ["Fracaso renal con IECA + bajada espectacular de PA con poca dosis + soplo abdominal = estenosis BILATERAL. En la unilateral el otro riñón compensa y el filtrado no cae así."])
case(D1, T1 + " caso", "Caso (MIR 2021 #134, reescrita) · Mujer de 53 años, obesa, con PA < 140/90 en las consultas, pero con registros en casa (aparato homologado, bien usado) > 140/90 durante semanas. ¿Qué tiene?",
     ["A) HTA secundaria", "B) HTA ENMASCARADA", "C) HTA clínica aislada", "D) HTA refractaria"],
     "B) HTA ENMASCARADA.",
     ["Normal en consulta y alta en casa = enmascarada (lo contrario de la bata blanca). Las medidas bien hechas en casa son más fiables que las de consulta."])
case(D1, T1 + " caso", "Caso (MIR 2020 #24, reescrita) · Varón de 55 años con PA normal-alta en consulta. MAPA: 24 h 121/73, día 124/75, noche 111/65; la PAS nocturna baja un 10,4 % y la PAD un 13,9 %. ¿Qué corresponde?",
     ["A) NORMOTENSIÓN y patrón DIPPER", "B) Normotensión y patrón no dipper", "C) Hipertensión y patrón dipper", "D) Hipertensión y patrón no dipper"],
     "A) NORMOTENSIÓN y patrón DIPPER.",
     ["Día < 135/85, noche < 120/75 y 24 h < 130/80 → normal. Baja > 10 % por la noche → dipper (el normal)."])
case(D1, T1 + " caso", "Caso (MIR 2022 #193, reescrita) · Según el PAPPS, ¿cada cuánto se debe hacer el cribado de HTA en mayores de 40 años?",
     ["A) ANUALMENTE", "B) Cada 2 años", "C) Cada 3 años", "D) Cada 4 años"],
     "A) ANUALMENTE.",
     ["En adultos en general cada 3-5 años; ANUAL a partir de los 40 años o con factores de riesgo."],
     siglas=[("PAPPS", "Programa de Actividades Preventivas y Promoción de la Salud")])
case(D1, T1 + " caso", "Caso (MIR 2023 #30, reescrita) · El flujo sanguíneo TURBULENTO aumenta en proporción directa a todos estos factores EXCEPTO uno:",
     ["A) VISCOSIDAD de la sangre", "B) Velocidad del flujo", "C) Diámetro del vaso", "D) Densidad de la sangre"],
     "A) VISCOSIDAD.",
     ["Número de Reynolds = velocidad × diámetro × densidad / VISCOSIDAD. La viscosidad está en el DENOMINADOR: más viscosidad (p. ej., más hematocrito) = MENOS turbulencia."])
case(D4, T4 + " caso", "Caso (MIR 2017 #62, reescrita) · Varón de 47 años con HTA desde hace 1 año, tratado con amlodipino 10 mg + losartán/hidroclorotiazida 100/25, dieta sin sal y buena adherencia. PA 168/92. ¿Siguiente paso?",
     ["A) Añadir un 4.º fármaco", "B) Subir la dosis de alguno", "C) Hacer una MAPA", "D) Estudiar HTA secundaria"],
     "C) Hacer una MAPA.",
     ["3 fármacos con diurético sin control = posible HTA RESISTENTE. Primero CONFIRMARLA con MAPA (descartar bata blanca); después, causas secundarias y 4.º fármaco."])
case(D4, T4 + " caso", "Caso (MIR 2018 #2, reescrita) · Varón de 40 años con enalapril + amlodipino + hidroclorotiazida a dosis plenas, PA > 150/100 en consulta. La MAPA muestra PA sistólica y diastólica SIEMPRE por encima de lo normal de día y de noche. Cumple bien, hace ejercicio y come con poca sal. ¿Actitud?",
     ["A) Mantener y repetir MAPA en 6 meses", "B) Añadir antialdosterónico, quitar la tiazida y revisar en 6 meses", "C) Añadir olmesartán y repetir MAPA", "D) ESTUDIAR HTA SECUNDARIA y añadir un 4.º FÁRMACO"],
     "D) Estudiar HTA secundaria y añadir un 4.º fármaco.",
     ["Aquí la MAPA YA confirma la HTA resistente verdadera. Siguiente: buscar causa secundaria (hasta 50 %) y añadir 4.º fármaco (espironolactona). C: no se juntan IECA y ARA-II. B: no se quita el diurético."])
case(D1, T1 + " caso", "Caso (MIR 2019 #68, reescrita) · Sobre la fisiopatología de la HTA, ¿qué es correcto?",
     ["A) El sistema simpático es el principal responsable", "B) Hay HIPERTROFIA de la MEDIA de las arterias de resistencia y RIGIDEZ de las grandes arterias", "C) En jóvenes la forma más frecuente es la HTA sistólica aislada", "D) La disfunción endotelial no parece ser el desencadenante"],
     "B) Hipertrofia de la media y rigidez arterial.",
     ["A y D: el principal es la DISFUNCIÓN ENDOTELIAL, luego el SRAA. C: la sistólica aislada es del ANCIANO."])

save('cards_t9.json')
print(len(cards))
