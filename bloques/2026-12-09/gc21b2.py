# -*- coding: utf-8 -*-
# GC T21 B2 (corregido 9 dic): OMS, ASG, DIU, urgencia, lactancia, consulta. Formato nuevo + descarte.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"OMS": "Organización Mundial de la Salud", "AHC": "anticoncepción hormonal combinada (estrógeno + gestágeno)",
    "ASG": "anticoncepción de solo gestágenos", "POP": "píldora de solo progestágeno (minipíldora)", "DIU": "dispositivo intrauterino",
    "DIU-LNG": "DIU de levonorgestrel", "LNG": "levonorgestrel", "UPA": "acetato de ulipristal", "EIP": "enfermedad inflamatoria pélvica",
    "ITS": "infecciones de transmisión sexual", "ETS": "enfermedades de transmisión sexual", "SMA": "sangrado menstrual abundante",
    "TEV": "tromboembolismo venoso", "IMC": "índice de masa corporal", "TA": "tensión arterial", "HTA": "hipertensión arterial"})
D = "MIR::Ginecologia::(Top 15) T21 Control de la fertilidad::B2 OMS, gestágenos, DIU y urgencia"
T = "GC_T21 B2"
c2(D, T, "Criterios de la OMS: qué significa cada categoría y las 4 condiciones de CATEGORÍA 4 para la AHC.",
   "1 sin restricción · 2 ventajas > riesgos · 3 riesgos > ventajas (uso condicionado) · 4 riesgo INACEPTABLE = CONTRAINDICADO.",
   ["Categoría 4 de la AHC: MIGRAÑA CON AURA (MIR 2025 #59) · TROMBOSIS venosa previa o activa · CÁNCER DE MAMA activo · LACTANCIA < 6 SEMANAS posparto (MIR 2022 #75; 2021 #66)",
    "Casi todas por el ESTRÓGENO (trombosis, ictus) → la salida es quitar el estrógeno"],
   img=["GC_T21_tabla3_OMS.png"], mnemo="«MAMA TROMBO LACTA AURA».", recuerda="La columna de solo gestágenos está casi vacía.")
c2(D, T, "Criterios de la OMS: condiciones de categoría 3-4 y 3 para la AHC (HTA, tabaco, obesidad, hígado, diabetes, fármacos).",
   "3-4: riesgo trombótico alto · HTA NO controlada · FUMADORA > 35 AÑOS (> 15 cig/día) · hepatopatía leve-moderada · diabetes con daño de órgano diana.",
   ["3: obesidad mórbida (IMC > 35)", "3 para AHC Y gestágenos: cáncer de mama previo (> 5 años sin enfermedad) y RIFAMPICINA o ANTIEPILÉPTICOS (inductores del CYP3A4 → bajan la hormona)"],
   img=["GC_T21_tabla3_OMS.png"], pista="Fumadora > 35 + HTA mal controlada → método SIN estrógeno.")
c2(D, T, "Anticoncepción de SOLO GESTÁGENOS: vías (con duración), usos y efectos secundarios.",
   "Efecto secundario MÁS FRECUENTE y causa de abandono: ALTERACIONES DEL SANGRADO (sangrado intermenstrual intermitente).",
   ["Vías: IMPLANTE de etonogestrel 3 AÑOS (el más eficaz) · POP diaria (desogestrel 75 µg, drospirenona 4 mg) · INYECTABLE de medroxiprogesterona cada 3 MESES · DIU-LNG",
    "Pérdida de DENSIDAD ÓSEA con el INYECTABLE, REVERSIBLE al dejarlo",
    "Usos: ↓ sangrado y dismenorrea, síndrome premenstrual, ENDOMETRIOSIS, ↓ cáncer de endometrio y ovario",
    "Sin estrógeno → no sube el riesgo de trombosis"])
c2(D, T, "DIU de COBRE vs DIU-LNG: mecanismo de cada uno y efecto sobre la regla. (Te faltó cómo actúa el DIU-LNG el 9 dic)",
   "COBRE: inflamación endometrial (cuerpo extraño) + efecto GAMETICIDA → MÁS sangrado y MÁS dismenorrea. DIU-LNG: endometrio ANTIPROLIFERATIVO + MOCO cervical espeso + altera la movilidad de los espermatozoides → sangrado irregular al inicio y AMENORREA después.",
   ["El DIU-LNG libera LNG LOCAL: NO inhibe el eje ni la ovulación (a diferencia de la píldora)",
    "DIU-LNG también: quistes funcionales de ovario, acné, tensión mamaria, cefalea"],
   img=["GC_T21_fig2_DIU.png"])
c2(D, T, "DIU-LNG: tipos en España (carga y duración) y sus usos clínicos además de anticonceptivo.",
   "MIRENA 52 mg, 8 AÑOS (1.ª línea del SMA) · KYLEENA 19,5 mg, 5 AÑOS (más pequeño, NULÍPARAS).",
   ["Tratamiento PRINCIPAL del SANGRADO MENSTRUAL ABUNDANTE (≈ 20 % amenorrea al año)",
    "Tratamiento de ELECCIÓN de la HIPERPLASIA ENDOMETRIAL SIN ATIPIA",
    "↓ cáncer de endometrio (confirmado) y de ovario · ↓ dismenorrea · dolor de endometriosis y adenomiosis",
    "Mujer > 40 años: se puede dejar el DIU hasta la menopausia"],
   img=["GC_T21_tabla4_DIU_LNG.png"], pista="Reglas abundantes + quiere anticoncepción → MIRENA.")
c2(D, T, "DIU: complicaciones, qué hacer si hay EIP, germen típico y relación con el embarazo ectópico.",
   "EIP con DIU: de entrada NO se retira; si se retira, con ANTIBIÓTICO y a CULTIVO. Germen típico: ACTINOMYCES ISRAELII.",
   ["Complicaciones tras la inserción: EXPULSIÓN (sangrado, dolor) y EIP (dolor, fiebre, leucorrea) → exudados en mujeres de riesgo",
    "Ectópico: aumenta la frecuencia RELATIVA (protege mejor del embarazo intrauterino que del ectópico)",
    "Embarazo intrauterino con DIU: retirada individualizada (riesgo de arrastre)",
    "Sin restricciones de higiene ni de relaciones tras ponerlo"],
   img=["GC_T21_recuerda_actinomyces.png"])
c2(D, T, "Anticoncepción de URGENCIA: opciones, dosis, hasta cuándo sirve cada una y cuál es la más eficaz.",
   "LNG 1,5 mg: hasta 72 h (de elección; náuseas) · ULIPRISTAL 30 mg: hasta 5 DÍAS · DIU DE COBRE: hasta 5 DÍAS, el MÁS EFICAZ.",
   ["Pasadas 72 h el LNG ya no sirve → ulipristal o DIU de cobre"], mnemo="«L-3, U-5, D-5».")
c2(D, T, "Anticoncepción en la LACTANCIA: qué está contraindicado, por qué y qué se elige. (Fallaste 2 casos el 9 dic)",
   "Estrógenos: OMS 4 < 6 SEMANAS (trombosis del puerperio) y además ↓ la LECHE → mientras dé el pecho, SOLO GESTÁGENOS (DIU-LNG, implante, POP), DIU de COBRE o BARRERA.",
   ["La lactancia sola es POCO FIABLE, sobre todo cuando vuelven las reglas (y aunque esté en amenorrea, no basta como método seguro)",
    "La cesárea reciente NO contraindica el DIU-LNG",
    "Pasados 6 meses ya no hay riesgo trombótico, pero si sigue dando el pecho NO se elige la AHC (↓ leche)"],
   det="Posparto + sigue dando el pecho = método SIN estrógeno.")
c2(D, T, "Consulta de anticoncepción: qué descartar, qué es lo único obligatorio y si hace falta ecografía.",
   "Descartar EMBARAZO, patología ginecológica ORGÁNICA e INFECCIÓN. Único obligatorio: TOMAR LA TA.",
   ["Anamnesis: riesgo de ETS, síntomas de SMA, criterios de la OMS", "Ecografía transvaginal: NO imprescindible"])
case(D, T + " caso", "Caso (MIR 2022 #75, reescrita) · Mujer de 30 años con cesárea urgente hace 7 meses, en lactancia materna exclusiva y en amenorrea. Pide un método anticonceptivo. ¿Qué afirmación es correcta?",
     ["A) Si está en amenorrea, la lactancia es suficiente como método", "B) El DIU-LNG está contraindicado por la cesárea de hace menos de un año",
      "C) Puede usar un método hormonal de SOLO GESTÁGENOS", "D) Pasados 6 meses, lo indicado es la AHC"],
     "C) Solo gestágenos (DIU-LNG, implante, minipíldora).",
     ["Paso a paso: sigue dando el pecho → los estrógenos ↓ la leche → método sin estrógeno.",
      "❌ A (la que marcaste): la lactancia es poco fiable como método, sobre todo pasados 6 meses y con el bebé comiendo menos; no basta.",
      "❌ B: una cesárea reciente NO contraindica el DIU-LNG. ❌ D: a los 6 meses ya no hay riesgo trombótico, pero sigue dando el pecho → no AHC."])
case(D, T + " caso", "Caso (MIR 2021 #66, reescrita) · Mujer de 37 años, sin antecedentes, con parto hace 4 meses, que ya ha recuperado sus reglas y sigue dando el pecho. ¿Método más aconsejable?",
     ["A) Ninguno: la oxitocina de la lactancia impide la gestación", "B) DIU de levonorgestrel", "C) Combinado con 20 µg de etinilestradiol", "D) Combinado con gestágeno de 3.ª generación"],
     "B) DIU de LEVONORGESTREL.",
     ["Dos datos llave: HA RECUPERADO LAS REGLAS (ya ovula: la lactancia no protege) y SIGUE DANDO EL PECHO (nada de estrógeno).",
      "❌ A (dudaste): además, el efecto anticonceptivo de la lactancia es por la PROLACTINA, no por la oxitocina, y con reglas ya no sirve.",
      "❌ D (dudaste) y ❌ C: llevan ESTRÓGENO → ↓ leche; da igual que sea de 20 µg o de 3.ª generación."])
case(D, T + " caso", "Caso (propia) · Mujer de 24 años que acude el jueves por un coito sin protección el domingo por la noche (hace unas 100 horas). Quiere la máxima eficacia. ¿Qué le ofreces?",
     ["A) Levonorgestrel 1,5 mg en dosis única", "B) DIU de cobre", "C) Nada: pasadas 72 horas ningún método sirve", "D) Empezar hoy un anticonceptivo oral combinado"],
     "B) DIU DE COBRE (hasta 5 días, el más eficaz).",
     ["100 horas = más de 72 h (3 días) y menos de 120 h (5 días).",
      "❌ A (dudaste): el LNG solo sirve hasta 72 h.",
      "❌ C: el ulipristal y el DIU de cobre sirven hasta 5 días. ❌ D: empezar la píldora no es anticoncepción de urgencia.",
      "Si no quisiera DIU, la alternativa sería el ulipristal 30 mg (también hasta 5 días), pero el MÁS EFICAZ es el DIU."])
case(D, T + " caso", "Caso (propia) · Mujer de 42 años con reglas muy abundantes, sin patología orgánica en la ecografía, que además quiere anticoncepción. ¿Mejor opción?",
     ["A) DIU de cobre", "B) DIU de levonorgestrel 52 mg (Mirena)", "C) Preservativo", "D) Ligadura de trompas"],
     "B) MIRENA (DIU-LNG 52 mg).",
     ["Es el TRATAMIENTO PRINCIPAL del sangrado menstrual abundante y además anticonceptivo (≈ 20 % amenorrea al año).",
      "❌ A (la que marcaste): el DIU de COBRE AUMENTA el sangrado y la dismenorrea → empeoraría sus reglas.",
      "❌ C y D: evitan el embarazo pero no tratan el sangrado."])
save('cards_GC_T21_B2.json')
print(len(cards))
