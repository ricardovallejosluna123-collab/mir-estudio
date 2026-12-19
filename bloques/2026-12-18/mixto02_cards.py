# -*- coding: utf-8 -*-
# Mini simulacro 2: 6 casos fallados sin tarjeta de decisión equivalente
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"ECG": "electrocardiograma", "TA": "tensión arterial", "TC": "tomografía computarizada", "UCI": "unidad de cuidados intensivos", "LDH": "lactato deshidrogenasa", "TCAR": "tomografía de alta resolución", "FPI": "fibrosis pulmonar idiopática", "BSGC": "biopsia selectiva del ganglio centinela", "RE": "receptor de estrógenos", "QT": "quimioterapia", "RT": "radioterapia"})
T = "banco::mixto02 caso fallada"
case("MIR::03 Cardiologia::(Top 01) T4 Cardiopatia isquemica", T, "Caso · Varón de 63 años con dolor torácico de 2 horas. ECG: ST elevado en II, III, aVF y V4R. TA 85/50 mmHg, ingurgitación yugular y pulmones limpios. ¿Qué haces mientras se prepara la angioplastia?",
   ["A) Nitroglicerina intravenosa y furosemida", "B) Sobrecarga de volumen con suero salino y evitar los nitratos", "C) Morfina y furosemida intravenosas", "D) Betabloqueante intravenoso para frenar la frecuencia"],
   "B) VOLUMEN, sin nitratos: infarto del VENTRÍCULO DERECHO.",
   ["Paso a paso: inferior + V4R + TA baja + yugulares llenas con pulmones LIMPIOS → falla el derecho → necesita PRECARGA", "D) se descarta (la que marcaste): baja aún más la TA y empeora el shock", "A y C) se descartan: nitratos, morfina y diuréticos vacían el ventrículo derecho"], pista="V4R + pulmones limpios = suero.")
case("MIR::03 Cardiologia::(Top 03) T10 Enfermedades de la aorta y patologia arterial", T, "Caso · Varón de 59 años, hipertenso, con dolor torácico brusco y desgarrador hacia la espalda. TA 170/95 en el brazo derecho y 130/80 en el izquierdo. Angio-TC: flap en la aorta ASCENDENTE que llega a la descendente. ¿Tratamiento definitivo?",
   ["A) Betabloqueante intravenoso y control en la UCI como único tratamiento", "B) Endoprótesis en la aorta descendente", "C) Fibrinolisis", "D) Cirugía urgente"],
   "D) CIRUGÍA URGENTE: disección TIPO A.",
   ["Paso a paso: ¿toca la ASCENDENTE? Sí → tipo A, aunque siga hasta la descendente → se opera", "B) se descarta (la que marcaste): la endoprótesis es para la tipo B COMPLICADA", "A) se descarta: es el puente; definitivo solo en la tipo B no complicada", "C) se descarta: contraindicada"], pista="A = Ascendente = Abrir (operar).")
case("MIR::06 Neumologia::(Top 03) T3 Enfermedades de la pleura::07_Neumotorax::B_Tratamiento_y_prevencion", T, "Caso · Varón de 50 años con neumonía y derrame pleural. Líquido turbio no purulento, pH 7,05 (complicado < 7,20), glucosa 30 mg/dl (complicado < 60) y LDH 1.500 U/l. ¿Qué haces?",
   ["A) Solo antibiótico y control radiológico", "B) Pleurodesis con talco", "C) Colocar un tubo de drenaje torácico", "D) Toracocentesis evacuadora y repetir en 1 semana"],
   "C) TUBO DE DRENAJE + antibiótico: derrame paraneumónico COMPLICADO.",
   ["Paso a paso: pH < 7,20 → complicado → TUBO, aunque no haya pus", "D) se descarta (la que marcaste): una punción aislada se vuelve a llenar y se tabica", "A) se descarta: solo si el pH es > 7,20", "B) se descarta: es para derrames malignos que recidivan"], pista="pH pleural < 7,20 = tubo.")
case("MIR::06 Neumologia::(Top 08) T9 Enfermedades intersticiales 1 NII::04_FPI_diagnostico_histologico_y_tratamiento", T, "Caso · Varón de 70 años, exfumador, con disnea progresiva y crepitantes en velcro en ambas bases. TCAR: neumonía intersticial usual con panalización subpleural basal, sin otra causa. ¿Tratamiento?",
   ["A) Antifibrótico (nintedanib o pirfenidona)", "B) Prednisona a dosis altas", "C) Prednisona + azatioprina + N-acetilcisteína", "D) Ciclofosfamida"],
   "A) ANTIFIBRÓTICO: es una FIBROSIS PULMONAR IDIOPÁTICA.",
   ["Es cicatriz, no inflamación: los corticoides no sirven", "C) se descarta (la que marcaste): esa triple terapia AUMENTÓ LA MORTALIDAD", "B y D) se descartan: los inmunosupresores no frenan la cicatriz", "Los antifibróticos no curan: frenan la caída; valorar trasplante"], pista="Panal de abeja basal = antifibrótico, nunca corticoide.")
case("MIR::08 Ginecologia::(Top 01) T31 Patologia mamaria::Repaso de esquemas", T, "Caso · Mujer de 66 años operada con tumorectomía y BSGC: carcinoma ductal infiltrante de 1,4 cm, grado 1, ganglio centinela negativo, RE 95 %, HER2 negativo, Ki67 8 % (bajo). ¿Tratamiento adyuvante?",
   ["A) QT con antraciclinas y taxanos, RT e inhibidor de la aromatasa", "B) Solo RT", "C) Trastuzumab y RT", "D) RT e inhibidor de la aromatasa, sin QT"],
   "D) RT + INHIBIDOR DE LA AROMATASA, SIN QT: LUMINAL A pequeño y sin ganglios.",
   ["Pregunta 1, ¿receptores +? SÍ → hormonoterapia (posmenopáusica: inhibidor de la aromatasa)", "Pregunta 2, ¿HER2 +? NO → sin trastuzumab: descarta C", "Pregunta 3, ¿ganglio +, > 2 cm, grado 3 o Ki67 alto? NO → SIN QT: descarta A (la que marcaste)", "Cirugía conservadora → RT siempre; B se queda corta, falta la hormonoterapia"], pista="Es el reverso del MIR 2018 #102, que SÍ lleva QT: luminal B, 2,2 cm y ganglio positivo.")
case("MIR::17 Dermatologia::(Top 07) T4 Dermatosis ampollares::03_Penfigoide_ampolloso", T, "Caso · Varón de 82 años con prurito intenso y ampollas grandes y TENSAS sobre piel eritematosa en el abdomen y los muslos, sin lesiones en las mucosas. Nikolsky negativo. ¿Diagnóstico más probable?",
   ["A) Pénfigo vulgar", "B) Dermatitis herpetiforme", "C) Necrólisis epidérmica tóxica", "D) Penfigoide ampolloso"],
   "D) PENFIGOIDE AMPOLLOSO: ANCIANO + PRURITO + ampollas TENSAS + Nikolsky NEGATIVO.",
   ["Ampolla SUBepidérmica (techo grueso = tensa), anti-BP180 y BP230", "A) se descarta (la que marcaste): ampollas FLÁCIDAS, Nikolsky +, MUCOSAS y edad media", "B) se descarta: vesículas pequeñas en codos y rodillas, celiaquía", "C) se descarta: fármaco, piel que se despega y mucosas"], pista="TENSA = penfigoide; FLÁCIDA que se rompe = pénfigo.")
save('/home/claude/mir-estudio/bloques/2026-12-18/cards_mixto02.json'); print(len(cards))
