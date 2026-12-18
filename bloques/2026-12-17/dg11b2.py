# -*- coding: utf-8 -*-
# DG T11 B2 (17 dic): hemorragia por varices
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"HTP": "hipertensión portal", "GPVH": "gradiente de presión venosa hepática (normal < 6 mmHg)", "HDA": "hemorragia digestiva alta", "Hb": "hemoglobina (normal 12-16 g/dl)", "IBP": "inhibidor de la bomba de protones (omeprazol y similares)",
 "TIPS": "derivación portosistémica intrahepática transyugular (tubo que une la porta con la suprahepática)", "kPa": "kilopascales, la rigidez del hígado en la elastografía", "TA": "tensión arterial"})
D = "MIR::Digestivo::(Top 06) T11 Cirrosis y complicaciones::B2 Hemorragia por varices"
T = "DG_T11 B2"
c2(D, T, "VARICES ESOFÁGICAS: los 4 datos que aumentan el riesgo de SANGRADO. ¿Cómo se distinguen las pequeñas de las grandes en la endoscopia?",
   "LOS 4 DATOS: varices GRANDES + PUNTOS ROJOS + CHILD avanzado + GPVH > 12. PEQUEÑAS: se aplanan al insuflar aire. GRANDES: no se aplanan del todo.",
   ["Cómo leer la imagen: ARRIBA, mucosa azulada sin puntos rojos = bajo riesgo; ABAJO, grandes, ulceradas y con puntos rojos = alto riesgo", "La mitad de los cirróticos ya las tiene al diagnóstico", "Cada episodio de sangrado mata al 20 %", "Es la causa más frecuente de HDA en el cirrótico, pero un 25 % sangra por ÚLCERA"],
   img=["DG_T11_fig4_varices.png"])
c2(D, T, "BETABLOQUEANTES NO SELECTIVOS en la hipertensión portal: cómo bajan la presión, cuál es el de ELECCIÓN y qué ventaja tiene sobre el propranolol.",
   "CÓMO ACTÚAN: bloquean β2 en las arterias del INTESTINO → llega menos sangre a la porta. DE ELECCIÓN: CARVEDILOL. VENTAJA: bloquea también α1 y baja la resistencia DENTRO del hígado.",
   ["Propranolol y nadolol: solo si no tolera el carvedilol"], trampa="NO se dan durante el sangrado agudo: son para PREVENIR. Contraindicados en la ascitis refractaria.", mnemo="cArvedilol = Alfa + beta.")
c2(D, T, "PROFILAXIS PRIMARIA de la hemorragia por varices: a quién, con qué y cómo sabes SIN medir el GPVH que la hipertensión portal es significativa. (MIR)",
   "A QUIÉN: hipertensión portal SIGNIFICATIVA, se vean o no varices. CON QUÉ: CARVEDILOL solo. ES SIGNIFICATIVA: varices de cualquier tamaño, colaterales en la imagen o elastografía > 25 kPa sin obesidad. NO LO ES: elastografía < 15 kPa Y plaquetas > 150.000.",
   ["También previene el primer episodio de ASCITIS", "Zona intermedia (15-25 kPa): puede hacer falta gastroscopia", "Varices GÁSTRICAS que nunca han sangrado: también betabloqueante"])
c2(D, T, "PROFILAXIS de la hemorragia por varices: compara la PRIMARIA y la SECUNDARIA. ¿A quién no se le hace la secundaria? ¿Y si no tolera el betabloqueante? (MIR)",
   "PRIMARIA (nunca sangró): 1 COSA, CARVEDILOL. SECUNDARIA (ya sangró): 2 COSAS, CARVEDILOL + LIGADURA CON BANDAS. SIN SECUNDARIA: solo si ya lleva un TIPS. NO TOLERA EL BETABLOQUEANTE: solo ligadura. VARICES MUY PEQUEÑAS PARA LIGAR: solo betabloqueante.",
   [], mnemo="PRIMARIA = 1 cosa · SECUNDARIA = 2 cosas · FALLA = TIPS.", pista="Busca en el enunciado si YA SANGRÓ.")
c2(D, T, "HEMORRAGIA AGUDA POR VARICES, orden de actuación: ¿qué haces primero, qué 2 fármacos pones SIN esperar a la endoscopia, cuántos días y cuándo es la endoscopia? (MIR 25, 122)",
   "1) ESTABILIZAR: vía aérea y volumen con cautela. 2) A LA VEZ, 5 DÍAS LOS DOS: SOMATOSTATINA o TERLIPRESINA + CEFTRIAXONA (o norfloxacino). 3) EN MENOS DE 12 HORAS: endoscopia con LIGADURA CON BANDAS.",
   ["Vasoactivo: cierra las arterias del intestino → menos flujo a la porta", "Antibiótico: REDUCE LA MORTALIDAD (MIR)", "Enemas o laxantes para prevenir la encefalopatía (en discusión)", "Escleroterapia: solo si no se puede ligar; mortalidad 1-5 % (MIR 16, 70)", "Así lo preguntó el MIR 2025 #122: estabilizar + vasoactivo + endoscopia con ligadura"],
   img=["DG_T11_fig5_algoritmo_HDA.png"], trampa="Ni esperar a la endoscopia para el vasoactivo, ni TIPS de entrada.")
c2(D, T, "HEMORRAGIA POR VARICES, estabilización: ¿con qué hemoglobina se transfunde, por qué hay que tener CAUTELA con el volumen y se dan IBP?",
   "TRANSFUNDIR: Hb < 7 g/dl; < 9-10 si sangra mucho, es ANCIANO o tiene CARDIOPATÍA. CAUTELA: demasiado volumen SUBE la presión portal y sangra más. IBP: EVITARLOS, dan más infecciones; solo si al final es una ÚLCERA.",
   ["El hemograma tarda 48-72 h en reflejar la pérdida: guíate por el PULSO y la TENSIÓN", "El comentario del Libro Gordo (2025 #122) sí nombra el IBP al inicio; el manual, no"])
c2(D, T, "HEMORRAGIA POR VARICES que NO se controla: ¿qué haces si es MENOR y qué si es MASIVA? ¿Qué 2 puentes hay hasta el TIPS?",
   "MENOR: doblar el vasoactivo y/o SEGUNDA LIGADURA. MASIVA o FALLAN 2 LIGADURAS: TIPS. PUENTES: balón de SENGSTAKEN (máximo 24 H, puede necrosar o perforar) o PRÓTESIS ESOFÁGICA (mejor tolerada).",
   [], img=["DG_T11_fig5_algoritmo_HDA.png"], trampa="Balón 72 horas = falso. Máximo 24.")
c2(D, T, "TIPS: ¿qué une, por qué baja la presión portal y cuáles son sus 3 complicaciones?",
   "UNE: la vena PORTA con la SUPRAHEPÁTICA, dentro del hígado. POR QUÉ BAJA: la sangre se SALTA el hígado. COMPLICACIONES: ENCEFALOPATÍA (25 %), INSUFICIENCIA CARDIACA y empeoramiento del hígado.",
   ["Encefalopatía: los tóxicos del intestino llegan al cerebro SIN FILTRAR", "Insuficiencia cardiaca: al corazón le llega de golpe más sangre", "El hígado empeora por «robo» de sangre"],
   img=["DG_T11_fig6_TIPS.png"], pista="Confuso con asterixis días después de un TIPS = encefalopatía.")
c2(D, T, "TIPS en la hemorragia por varices: los 3 MOMENTOS en que se indica. ¿Qué pacientes necesitan el «EARLY TIPS»? (MIR)",
   "1) RESCATE: sigue sangrando o fallan 2 ligaduras. 2) PRECOZ («early»): sangrado CONTROLADO, pero CHILD C (10-13) o CHILD B con sangrado ACTIVO en la endoscopia. 3) FRACASO: vuelve a sangrar con carvedilol + ligadura.",
   ["Eficacia relativa: varices gástricas y ascitis refractaria", "Con cautela si ya hubo encefalopatía"], img=["DG_T11_tabla4_indicaciones_TIPS.png"], pista="Sangrado controlado + CHILD C en el enunciado = TIPS precoz.")
c2(D, T, "VARICES GÁSTRICAS: dónde están, tratamiento endoscópico de elección, su complicación y qué haces si falla.",
   "DÓNDE: FUNDUS y cardias. ELECCIÓN: CIANOACRILATO inyectado (un pegamento). COMPLICACIÓN: EMBOLIA al pulmón o al cerebro. SI FALLA UNA SOLA endoscopia: TIPS.",
   ["Son más peligrosas que las esofágicas", "No sirven ni la ligadura ni la escleroterapia"], trampa="Esofágicas: 2 fracasos → TIPS. Gástricas: 1 fracaso → TIPS.")
case(D, T + " caso", "Caso (MIR 2025 #122, reescrita) · Mujer de 64 años con hepatitis C crónica que acude por vómitos de sangre roja. Ascitis, ictericia leve, TA 90/55 mmHg y 115 latidos/min (normal 60-100). ¿Cuál es la actitud más adecuada?",
   ["A) Paracentesis y, según el resultado, endoscopia con ligadura", "B) Esperar a la endoscopia para decidir el tratamiento", "C) Estabilizar, endoscopia y TIPS si la causa son varices", "D) Estabilizar, iniciar un fármaco vasoactivo y antibiótico, y endoscopia con ligadura si hay varices"],
   "D) ESTABILIZAR + VASOACTIVO + ANTIBIÓTICO → LIGADURA.",
   ["A) se descarta: con hipotensión, lo urgente es el sangrado", "B) se descarta: el vasoactivo se pone por SOSPECHA, antes de la endoscopia", "C) se descarta: el TIPS es para cuando falla la ligadura"])
case(D, T + " caso fallada", "Caso · Varón de 55 años con cirrosis compensada. La gastroscopia de control muestra varices esofágicas, y NUNCA ha sangrado. No es asmático ni tiene bloqueos cardiacos. ¿Qué le recomiendas?",
   ["A) Nada hasta que sangre por primera vez", "B) Carvedilol", "C) Carvedilol más ligadura con bandas", "D) TIPS preventivo"],
   "B) CARVEDILOL solo: profilaxis PRIMARIA.",
   ["Dato que decide: NUNCA ha sangrado = primaria = 1 sola cosa", "A) se descarta: cada sangrado mata al 20 %", "C) se descarta (tu duda): es la pauta SECUNDARIA, la de quien ya sangró", "D) se descarta: el TIPS no se usa si nunca ha sangrado", "«No asmático ni bloqueos» te dice que SÍ puede tomar betabloqueante"])
case(D, T + " caso fallada", "Caso · Varón de 58 años con cirrosis Child-Pugh C (11 puntos). Hemorragia por varices que se CONTROLA con somatostatina, ceftriaxona y una ligadura. ¿Qué medida reduce mejor su alto riesgo de resangrado precoz?",
   ["A) Alta con propranolol en monoterapia", "B) Balón de Sengstaken durante 72 horas", "C) TIPS precoz, aunque la hemorragia esté controlada", "D) Repetir la gastroscopia en 6 meses"],
   "C) TIPS PRECOZ («early TIPS»).",
   ["Paso a paso: ya sangró = secundaria → pero es CHILD C (10-13) → carvedilol + bandas se queda corto → TIPS aunque esté controlado", "A) se descarta (tu duda): le falta la ligadura y el de elección es el carvedilol", "B) se descarta: ya no sangra, y el balón es máximo 24 h", "D) se descarta (tu duda): el riesgo es de DÍAS; y mirar no es tratar"],
   pista="Controlado + Child C = TIPS precoz. Controlado + Child A = carvedilol + ligadura.")
case(D, T + " caso", "Caso · Diez días después de colocarle un TIPS por sangrado recurrente, un paciente está somnoliento, desorientado y con temblor aleteante. Afebril, hemoglobina estable. ¿Cuál es la explicación más probable?",
   ["A) La sangre de la porta llega a la circulación general sin pasar por el filtro del hígado", "B) Ha vuelto a sangrar por las varices", "C) Efecto adverso del carvedilol", "D) Embolia de cianoacrilato"],
   "A) ENCEFALOPATÍA por el TIPS.",
   ["B) se descarta: la hemoglobina está estable", "C) se descarta: daría bradicardia o hipotensión, no asterixis", "D) se descarta: solo si le hubieran tratado varices gástricas, y daría un déficit brusco"], recuerda="temblor aleteante = asterixis o flapping: al extender las manos, caen a sacudidas.")
save('/home/claude/mir-estudio/bloques/2026-12-17/cards_DG_T11_B2.json'); print(len(cards))
