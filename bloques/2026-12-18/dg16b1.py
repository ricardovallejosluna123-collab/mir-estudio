# -*- coding: utf-8 -*-
# DG T16 B1 (18 dic): vía biliar
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"CPRE": "colangiopancreatografía retrógrada endoscópica (entra por la papila; mira y TRATA)", "CTPH": "colangiografía transparietohepática (punción de la vía biliar a través del hígado)", "TC": "tomografía computarizada", "FA": "fosfatasa alcalina", "GGT": "gamma-glutamil transferasa", "CEP": "colangitis esclerosante primaria", "VHB": "virus de la hepatitis B", "VHC": "virus de la hepatitis C", "TA": "tensión arterial", "RM": "resonancia magnética"})
D = "MIR::Digestivo::(Top 08) T16 Patologia de la via biliar::B1 Coledocolitiasis, colangitis y tumores"
T = "DG_T16 B1"
c2(D, T, "Detección rápida · VÍA BILIAR: ¿qué combinación de DOLOR, FIEBRE e ICTERICIA tiene el cólico biliar, la colecistitis, la coledocolitiasis, la colangitis y el colangiocarcinoma?",
   "CÓLICO: solo DOLOR. COLECISTITIS: DOLOR + FIEBRE. COLEDOCOLITIASIS: DOLOR + ICTERICIA. COLANGITIS: LOS TRES. COLANGIOCARCINOMA: solo ICTERICIA.", [],
   img=["DG_T16_tabla1_dolor_fiebre_ictericia.png", "DG_T16_tabla2_diagnostico_diferencial.png"], trampa="«Orina muy oscura» (coluria) en el enunciado = ICTERICIA, aunque no la nombren.", siglas=[("BR", "bilirrubina"), ("FAL", "fosfatasa alcalina"), ("HCD", "hipocondrio derecho"), ("CRMN", "colangio-RM")])
c2(D, T, "COLEDOCOLITIASIS: ¿de dónde viene la piedra, qué clínica y analítica da y con qué se complica? ¿Qué es una RECIDIVANTE?",
   "ORIGEN: baja de la VESÍCULA. CLÍNICA: DOLOR + ICTERICIA con COLURIA y ACOLIA. ANALÍTICA: suben BILIRRUBINA DIRECTA, FA y GGT. COMPLICACIONES: COLANGITIS, PANCREATITIS, abscesos hepáticos. RECIDIVANTE: aparece > 2 MESES después de QUITAR la vesícula.",
   ["La tiene el 15 % de quienes tienen colelitiasis", "Las que nacen en el colédoco son PIGMENTARIAS", "Colestasis disociada: FA alta con bilirrubina normal"], recuerda="coluria = orina oscura; acolia = heces claras.")
c2(D, T + " fallada", "Sospecha de COLEDOCOLITIASIS: ¿cuándo vas DIRECTO a la CPRE y cuándo pides antes una COLANGIO-RM? ¿Por qué? (MIR 23, 133)",
   "CPRE DIRECTA: vía dilatada + ICTERICIA, o COLANGITIS. COLANGIO-RM: vía dilatada o FA alta SIN ICTERICIA ni fiebre. POR QUÉ: la CPRE puede causar PANCREATITIS, sangrado o perforación; no se hace solo para mirar.", [],
   img=["DG_T16_flujo_via_biliar_dilatada.png"], mnemo="«Amarillo, actúa (CPRE); dudoso, mira (colangio-RM)».")
c2(D, T, "COLEDOCOLITIASIS: ordena las pruebas por SENSIBILIDAD, ¿cuál va primero? ¿Cuál es el TRATAMIENTO de elección y qué se hace después? (MIR 26, 5; 18, 6)",
   "PRIMERA: ECOGRAFÍA. SENSIBILIDAD: ecografía < COLANGIO-RM < ECOENDOSCOPIA (la más sensible, piedras de 2 mm). TRATAMIENTO: CPRE con ESFINTEROTOMÍA. DESPUÉS: COLECISTECTOMÍA.",
   ["Cómo leer una CPRE: las flechas señalan HUECOS CLAROS dentro del contraste = piedras (defectos de repleción)", "Cirugía de la vía biliar: solo si la CPRE no se puede; puede dejarse un tubo de Kehr"], img=["DG_T16_fig1_CPRE_coledocolitiasis.png", "DG_T16_fig2_CPRE_paso_a_paso.png"])
c2(D, T, "COLANGITIS AGUDA: causa más frecuente, tríada de CHARCOT, péntada de REYNOLDS y las 3 categorías de TOKIO 2018. (MIR 20, 132)",
   "CAUSA: COLEDOCOLITIASIS. CHARCOT: FIEBRE con escalofríos + ICTERICIA + DOLOR. REYNOLDS: Charcot + SHOCK + CONFUSIÓN. TOKIO: A INFLAMACIÓN, B COLESTASIS, C IMAGEN; una de cada = definitivo, dos categorías = sospecha.",
   ["Charcot completa en < 50 %", "Hemocultivos positivos hasta en el 70 %: E. COLI y anaerobios", "Otras causas: tumores, estenosis, manipular la vía biliar"])
c2(D, T, "COLANGITIS AGUDA: los 2 pilares del TRATAMIENTO, las 3 formas de DRENAR en orden y cuándo es urgente en < 24 H. Si hay también colecistitis, ¿qué va primero? (MIR 19, 76; 15, 47; 10, 39)",
   "PILARES: ANTIBIÓTICO + DRENAJE. ORDEN: 1) CPRE, 2) CTPH, 3) CIRUGÍA. < 24 HORAS: si falla algún ÓRGANO. CON COLECISTITIS: primero la CPRE; la vesícula espera.",
   ["Antibiótico: piperacilina-tazobactam, cefalosporina de 3.ª o carbapenem", "Sin drenar no se cura: el antibiótico no penetra en bilis a presión"])
c2(D, T, "COLANGIOCARCINOMA: perfil, las 5 C, otros factores de riesgo y cómo debuta. ¿Qué prueba pides? (MIR 25, 126; 24, 132)",
   "PERFIL: VARÓN mayor. 5 C: CLONORQUIASIS, CÁLCULO intrahepático, COLANGITIS esclerosante primaria, COLITIS ulcerosa, CONGÉNITAS. DEBUTA: ICTERICIA INDOLORA + prurito + pérdida de peso. PRUEBA: TC.",
   ["También: CIRROSIS, VHB, VHC, diabetes, tabaco", "Alfafetoproteína NORMAL (sube en el hepatocarcinoma)", "Estenosis aislada de la vía biliar = maligna hasta demostrar lo contrario"], img=["DG_T16_mnemo_5C_colangiocarcinoma.png"])
c2(D, T + " fallada", "¿Por qué un tumor del colédoco DISTAL da vesícula palpable (COURVOISIER) y el tumor de KLATSKIN no? ¿Dónde está el Klatskin?",
   "DISTAL: el tapón está DESPUÉS de la vesícula → la bilis se acumula → vesícula GRANDE. KLATSKIN: en la UNIÓN DE LOS DOS HEPÁTICOS, ANTES de la vesícula → no le llega bilis → VACÍA.",
   ["El cáncer de cabeza de páncreas también da Courvoisier", "Klatskin en la ecografía: conductos INTRAHEPÁTICOS dilatados y colédoco normal", "El Klatskin da síntomas antes que los de otras localizaciones"])
c2(D, T, "TUMORES DE LA VÍA BILIAR: tratamiento curativo, factores pronósticos, quimioterapia adyuvante y en metástasis. ¿Y si es irresecable con ictericia? CÁNCER DE VESÍCULA: ¿perfil?",
   "CURATIVO: solo la CIRUGÍA. PRONÓSTICO: MÁRGENES y GANGLIOS. ADYUVANTE: GEMCITABINA 6 meses. METÁSTASIS: CISPLATINO + GEMCITABINA. IRRESECABLE: PRÓTESIS biliar. CÁNCER DE VESÍCULA: MUJER mayor con CÁLCULOS; se diagnostica tarde.",
   ["Terapia dirigida según mutación: IDH1, FGFR2, BRAF, inestabilidad de microsatélites", "Radioterapia: cirugía subóptima o ganglios afectados", "Cáncer de vesícula, también: portador de Salmonella typhi, obesidad, multiparidad", "Porcelana y cáncer: relación en duda (MIR 16, 80), pero para el examen se opera (MIR 25, 116)"])
c2(D, T, "QUISTE DE COLÉDOCO y ENFERMEDAD DE CAROLI: ¿qué se dilata en cada uno, qué riesgo tiene y cómo se trata? (MIR 11, 160)",
   "QUISTE DE COLÉDOCO: el más frecuente es el TIPO I (TODO el colédoco); riesgo de CÁNCER; se EXTIRPA. CAROLI: conductos INTRAHEPÁTICOS; piedras y COLANGITIS desde la adolescencia; HEPATECTOMÍA de la zona o TRASPLANTE si es todo el hígado.",
   ["El quiste puede debutar como colangitis", "Cómo leer la imagen: colangio-RM, la bilis es BLANCA; la bolsa blanca alargada es el colédoco"], img=["DG_T16_fig3_quiste_coledoco.png"])
case(D, T + " caso", "Caso (MIR 2026 #5, reescrita) · Varón de 58 años con colelitiasis conocida. Desde anoche, dolor continuo en epigastrio e hipocondrio derecho hacia la espalda. Amarillo, orina oscura. 36,8 ºC, Murphy negativo. Bilirrubina 4 mg/dl (normal 0,3-1,2), directa 3,5 (normal < 0,3), lipasa y leucocitos normales. ¿Diagnóstico y tratamiento?",
   ["A) Cólico biliar por colelitiasis; colecistectomía", "B) Colangitis aguda; antibiótico y CPRE", "C) Coledocolitiasis; CPRE y después colecistectomía", "D) Colangiocarcinoma distal; cirugía oncológica"],
   "C) COLEDOCOLITIASIS: CPRE + colecistectomía.",
   ["Cómo leer la imagen: ecografía, cálculos blancos con SOMBRA y barro gris; colangio-RM, bola blanca = vesícula y tubo = COLÉDOCO ancho", "A) se descarta: el cólico no da ictericia", "B) se descarta: sin fiebre ni leucocitosis", "D) se descarta: es agudo y DUELE"],
   fimg=["DG_T16_MIR2026_img5_eco_colangioRM.png"], img=["DG_T16_MIR2026_img5_eco_colangioRM_anotada.png"])
case(D, T + " caso", "Caso (MIR 2025 #126 y 2024 #132, reescrita) · Varón de 75 años con prurito, ictericia y pérdida de 6 kg en un mes, sin dolor. Hace 10 días terminó amoxicilina-clavulánico. Ecografía: vía biliar dilatada dentro y fuera del hígado, y vesícula distendida de pared fina. ¿Primera sospecha y actitud?",
   ["A) Tumor maligno que obstruye el colédoco distal; TC abdominal", "B) Toxicidad hepática por amoxicilina-clavulánico; vigilar", "C) Coledocolitiasis distal; colangio-RM", "D) Colecistitis aguda; colecistectomía urgente"],
   "A) TUMOR DEL COLÉDOCO DISTAL; TC.",
   ["B) se descarta: el fármaco no DILATA la vía biliar", "C) se descarta: daría dolor, y no adelgaza", "D) se descarta: sin dolor ni fiebre, y la pared es fina"], pista="Ictericia INDOLORA + adelgazamiento = tumor. El antibiótico es el distractor.")
case(D, T + " caso fallada", "Caso (MIR 2023 #133, reescrita) · Mujer de 45 años con colecistitis hace 3 meses, en espera de colecistectomía. Sin dolor, fiebre ni ictericia. Bilirrubina normal, FA 290 U/l (normal 40-120). Cálculos pequeños en la vesícula y colédoco de 10 mm (normal hasta 6-7). ¿Qué prueba harías antes de operar?",
   ["A) CPRE con esfinterotomía", "B) CTPH", "C) Ninguna: operar directamente la vesícula", "D) Colangio-RM"],
   "D) COLANGIO-RM: vía dilatada SIN ictericia ni colangitis.",
   ["Paso a paso: colédoco ancho + FA alta = PUEDE haber piedra → no está amarilla ni con fiebre = no es seguro → se confirma sin riesgo", "A) se descarta (la que marcaste): directa solo con ICTERICIA o COLANGITIS; puede causar pancreatitis", "B) se descarta: más agresiva todavía", "C) se descarta: dejarías una piedra en el colédoco", "No es recidivante: aún conserva la vesícula"])
case(D, T + " caso fallada", "Caso (MIR 2020 #132, reescrita) · Mujer de 67 años, obesa, con dolor en hipocondrio derecho, 39,5 ºC con escalofríos y orinas muy oscuras desde ayer. ¿Primera sospecha?",
   ["A) Colecistitis aguda litiásica", "B) Colangitis aguda", "C) Coledocolitiasis no complicada", "D) Colecistitis aguda alitiásica"],
   "B) COLANGITIS AGUDA: tríada de CHARCOT.",
   ["Paso a paso: dolor + fiebre con escalofríos + ORINA OSCURA (= bilirrubina = ICTERICIA) → los tres", "C) se descarta (la que marcaste): la coledocolitiasis sola NO da fiebre", "A y D) se descartan: la colecistitis no oscurece la orina"], pista="Coluria = ictericia.")
case(D, T + " caso fallada", "Caso (MIR 2019 #76, reescrita) · Mujer de 50 años con dolor en hipocondrio derecho, fiebre e ictericia. Ecografía: colecistitis aguda litiásica y colédoco dilatado con un probable cálculo. Ya recibe suero y antibiótico. ¿Qué haces primero?",
   ["A) CPRE con esfinterotomía", "B) Colecistectomía laparoscópica urgente", "C) Colangio-RM", "D) TC abdominal"],
   "A) CPRE: es una COLANGITIS y hay que DRENAR.",
   ["Paso a paso: los tres = colangitis → la ecografía ya muestra la causa → drenar ya", "C) se descarta (la que marcaste): solo mira, y retrasa el drenaje", "B) se descarta: la colecistitis es menos grave y puede esperar con antibiótico", "D) se descarta: no aporta nada nuevo"])
case(D, T + " caso fallada", "Caso (MIR 2018 #6, reescrita) · Mujer de 84 años, operada de la vesícula hace 9 años, con dolor abdominal e ictericia. CPRE en la imagen. ¿Diagnóstico?",
   ["A) Síndrome de Mirizzi", "B) Estenosis del colédoco por la cirugía", "C) Coledocolitiasis", "D) Cáncer de cabeza de páncreas"],
   "C) COLEDOCOLITIASIS (recidivante): basta con UNA piedra.",
   ["Cómo leer la imagen: tubo negro curvo = colédoco con contraste; HUECO CLARO redondo dentro = la PIEDRA; tubo a rayas = endoscopio", "B) se descarta (la que marcaste): se vería un ESTRECHAMIENTO, no un hueco redondo", "A) se descarta: ya no tiene vesícula que comprima", "D) se descarta: estrecharía el final del colédoco"],
   fimg=["DG_T16_MIR2018_img6_CPRE.png"], img=["DG_T16_MIR2018_img6_CPRE_anotada.png"])
case(D, T + " caso fallada", "Caso (MIR 2020 #4, reescrita) · Mujer de 55 años operada de un tumor hepático. Se muestra la pieza (tumor y resto del hígado) y el tumor al microscopio. ¿Diagnóstico?",
   ["A) Hepatocarcinoma sobre hígado cirrótico", "B) Hepatocarcinoma sobre hígado normal", "C) Colangiocarcinoma sobre hígado normal", "D) Colangiocarcinoma sobre hígado cirrótico"],
   "D) COLANGIOCARCINOMA sobre hígado CIRRÓTICO.",
   ["Cómo leer la imagen: 1) el hígado está lleno de NODULITOS = cirrosis; 2) el tumor forma TUBITOS huecos = conductos biliares", "A) se descarta: el hepatocarcinoma forma LÁMINAS de hepatocitos", "B y C) se descartan (marcaste B): un hígado normal es liso"],
   fimg=["DG_T16_MIR2020_img4_higado.png"], img=["DG_T16_MIR2020_img4_higado_anotada.png"], pista="La cirrosis también es factor de riesgo de colangiocarcinoma.")
save('/home/claude/mir-estudio/bloques/2026-12-18/cards_DG_T16_B1.json'); print(len(cards))
