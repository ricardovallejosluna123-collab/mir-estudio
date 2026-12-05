# -*- coding: utf-8 -*-
# OR T1 B8 (2 dic): parálisis facial + hipoacusia de percepción. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
P = "MIR::Otorrinolaringologia::(Top 01) T1 Oído::"
D = P + "B8 Parálisis facial e hipoacusia de percepción"
V = P + "B2b Valores normales (por grupos)"
T = "OR_T1 B8"
VHS = ("VHS-1", "virus herpes simple tipo 1")
ESC = "Ramas del facial, de arriba abajo: «LLORA (petroso superficial mayor → lágrima), OYE (estapedial → reflejo estapedial), SABOREA (cuerda del tímpano → gusto 2/3 anteriores)» (B7)."

c2(D, T, "Parálisis facial CENTRAL (supranuclear) vs NUCLEAR vs PERIFÉRICA: qué parte de la cara se paraliza en cada una y por qué se salva la frente en la central.",
   "SUPRANUCLEAR: solo la MITAD INFERIOR de la cara (frente y párpados se mueven) (MIR 14, 212; MIR 25, 80). NUCLEAR: toda la hemicara, sin alterar gusto, lágrima ni saliva. PERIFÉRICA: toda la hemicara.",
   ["Por qué se salva la frente: la parte del núcleo que mueve la frente recibe órdenes de LAS DOS cortezas; si falla una, la otra sigue mandando."],
   img=["OR_T1_fig33_inervacion_central_periferica.png"], det="Paraliza boca pero arruga la frente y cierra el ojo = CENTRAL (ictus).")
c2(D, T, "Parálisis facial PERIFÉRICA: signos en la cara y qué es el signo de Bell.",
   "Toda la hemicara: arrugas BORRADAS, comisura desviada al lado SANO, NO CIERRA EL OJO (lagoftalmos) (MIR), SIGNO DE BELL y lagrimeo.",
   ["Signo de Bell: al intentar cerrar el ojo, el globo se va hacia ARRIBA (se ve porque el párpado no cierra).",
    "Fig. 35: parálisis DERECHA → la boca se va a la izquierda (lado sano)."],
   img=["OR_T1_fig35_paralisis_Bell.jpg"], trampa="El facial NO da sensibilidad a la cara: eso es el TRIGÉMINO (V).")
c2(D, T, "Escalera topográfica del facial: qué síntomas tiene la lesión distal al estilomastoideo, proximal a la cuerda del tímpano, proximal al estapedial y proximal al ganglio geniculado.",
   "Distal al estilomastoideo: solo PARÁLISIS. Proximal a la cuerda: + AGEUSIA. Proximal al estapedial: + ALGIACUSIA. Proximal al geniculado: + MENOS LÁGRIMA.",
   ["Cuanto más ARRIBA está la lesión, MÁS ramas se pierden (se van sumando).",
    "La «lágrima» es literal: el petroso superficial mayor lleva las fibras que hacen llorar a la glándula lagrimal; si se corta, ese ojo produce menos lágrima."],
   recuerda=ESC, det="Parálisis + sin gusto + le duelen los ruidos + menos lágrima = lesión PROXIMAL AL GENICULADO.")
c2(D, T, "Tests de diagnóstico topográfico del facial: para qué sirven, cuál es el más usado, cómo se hace y qué diferencia es patológica.",
   "Sirven para saber HASTA DÓNDE DESCOMPRIMIR. El más usado: TEST DE SCHIRMER (mide la lágrima); diferencia > 30 % entre los dos ojos = patológica.",
   ["Schirmer: una tira de papel secante en el párpado inferior; se mide cuántos mm se moja en unos minutos y se comparan los dos ojos.",
    "Otros: impedanciometría (reflejo estapedial), gustometría (gusto) y sialometría (saliva)."])
c2(D, T, "Ramas del facial en la cara (fig. 34).",
   "TEMPORAL, CIGOMÁTICA, BUCAL, MANDIBULAR y CERVICAL.",
   [], img=["OR_T1_fig34_ramas_facial.png"], mnemo="«Te Zampo Bocadillos Muy Calientes».")
c2(D, T, "Parálisis de Bell (idiopática, «a frigore»): frecuencia, tipo de lesión, porción afectada, causa más aceptada, factores predisponentes y forma de instauración.",
   "La MÁS FRECUENTE (60-70 %); NEUROAPRAXIA; porción INTRATEMPORAL (1.ª porción); causa más aceptada: REACTIVACIÓN DEL VHS-1.",
   ["Mecanismo: el virus inflama el nervio dentro de un canal de hueso que no se estira → compresión isquémica.",
    "Predisponen: EMBARAZO, HTA, DIABETES. Se instaura en 24-48 h y puede empeorar 2 semanas; a veces otalgia leve."],
   trampa="«Idiopática» es el NOMBRE; si preguntan la CAUSA más aceptada → VHS-1.", siglas=[VHS, ("HTA", "hipertensión arterial")])
c2(D, T, "Parálisis de Bell: tratamiento, % de recuperación espontánea, tratamiento de las secuelas y pruebas para valorar el nervio.",
   "PROTECCIÓN OCULAR (oclusión nocturna + lágrimas artificiales) + CORTICOIDES + ANTIVIRALES (aciclovir o valaciclovir). El 70-80 % se recupera SOLO.",
   ["Secuelas: rehabilitación (cirugía, toxina botulínica, reaprendizaje neuromuscular). La descompresión quirúrgica es MUY DISCUTIDA.",
    "Electroneurografía = diagnóstico PRECOZ; electromiografía = TARDÍO."])
c2(D, T, "Otras causas de parálisis facial periférica: la 2.ª más frecuente, la tumoral, la infecciosa y Ramsay Hunt.",
   "2.ª causa: TRAUMÁTICA (fracturas del temporal, heridas faciales (MIR), cirugía de oído medio, parótida o ángulo pontocerebeloso). TUMORAL: instauración PROGRESIVA.",
   ["Infecciosa (MIR): OMA, colesteatoma, otitis externa maligna, Lyme.",
    "Ramsay Hunt (zóster ótico, MIR): vesículas en pabellón y CAE + otalgia + parálisis facial de mal pronóstico (B4)."],
   siglas=[("OMA", "otitis media aguda"), ("CAE", "conducto auditivo externo")])
c2(D, T, "Síndromes con parálisis facial: Moebius, Heerfordt y Melkersson-Rosenthal.",
   "MOEBIUS: congénito, BILATERAL y CENTRAL (no se desarrollan los núcleos). HEERFORDT (fiebre uveoparotídea): SARCOIDOSIS extrapulmonar; la parálisis facial es su signo neurológico más frecuente, puede ser BILATERAL. MELKERSSON-ROSENTHAL: parálisis DE REPETICIÓN + EDEMA HEMIFACIAL + LENGUA GEOGRÁFICA.",
   ["Melkersson: otros textos describen la lengua como fisurada o escrotal."],
   mnemo="Heerfordt = «uveítis + parótida + facial» en la sarcoidosis.")
c2(D, T, "Hipoacusia de PERCEPCIÓN: coclear vs retrococlear, acumetría y audiometrías tonal y verbal.",
   "Acumetría: Rinne + y Weber al oído SANO. Tonal: VA y VO caídas JUNTAS. Verbal: coclear → inteligibilidad disminuida; retrococlear → verbal MUCHO PEOR que la tonal.",
   ["Coclear = fallan los receptores (células ciliadas); retrococlear = falla la vía nerviosa (p. ej., neurinoma)."],
   siglas=[("VA / VO", "vía aérea / vía ósea")])
c2(D, T, "Hipoacusia en el niño: cribado neonatal, cómo se confirma y tratamiento (edad límite, prótesis vs implante).",
   "Cribado a TODO recién nacido con OEA o PEATC automáticos; si sale alterado → ORL lo confirma con PEATC, PEAee y audiometrías conductuales. Estimular ANTES DE LOS 6 MESES.",
   ["PRÓTESIS si queda reserva coclear (sordera no severa) (MIR 15, 143).",
    "IMPLANTE COCLEAR si la sordera es SEVERA Y BILATERAL (las dos condiciones)."],
   siglas=[("OEA", "otoemisiones acústicas"), ("PEATC", "potenciales evocados auditivos del tronco cerebral"), ("PEAee", "potenciales evocados de estado estable"), ("ORL", "otorrinolaringología")])
c2(D, T, "Hipoacusias GENÉTICAS: frecuencia, % sindrómicas y qué acompaña a la sordera en Usher, Refsum, Alport y Pendred. Gen de las no sindrómicas.",
   "USHER: + RETINITIS PIGMENTARIA (AR). REFSUM: + ceguera, ataxia, polineuritis (AR). ALPORT: + GLOMERULONEFRITIS + ojo; pubertad, peor en varones, LIGADA AL X. PENDRED: + BOCIO EUTIROIDEO (AR).",
   ["1/1000 RN con sordera profunda; > 60 % genética; 30 % sindrómicas y 70 % no sindrómicas (CONEXINA 26 = GJB2; también 30 y 31)."],
   mnemo="«Usher ve mal · Alport: oído, ojo y riñón · Pendred: le PENDE algo del cuello (bocio)».",
   siglas=[("AR", "autosómica recesiva"), ("RN", "recién nacidos")])
c2(D, T, "Factores de riesgo de hipoacusia del RECIÉN NACIDO (hasta 1 mes), con sus cifras.",
   "Sordera familiar, hiperbilirrubinemia con EXANGUINOTRANSFUSIÓN, TORCH, malformaciones de cabeza y cuello, PESO < 1500 g, MENINGITIS bacteriana, APGAR 0-4 al 1.er min o 0-6 a los 5 min, ototóxicos en la gestación, VENTILACIÓN MECÁNICA ≥ 5 días o UCI ≥ 48 h, estigmas sindrómicos.",
   ["Hasta el 50 % de las hipoacusias de percepción NO tienen factor de riesgo (por eso el cribado es universal).",
    "Valores normales: Apgar 7-10; peso al nacer 2500-4000 g."],
   img=["OR_T1_tabla6_riesgo_hipoacusia.png"], siglas=[("TORCH", "toxoplasma, rubéola, citomegalovirus, herpes"), ("UCI", "unidad de cuidados intensivos")])
c2(D, T, "Factores de riesgo de hipoacusia en el NIÑO de 1 mes a 2 años.",
   "Preocupación de los padres por la audición o el lenguaje, síndromes con sordera progresiva (NF, Usher…), enfermedades neurodegenerativas (Hunter, Friedreich), TCE, OTITIS MEDIA ≥ 3 MESES, ototóxicos, paperas, sarampión o meningitis, y los factores neonatales.",
   [], img=["OR_T1_tabla6_riesgo_hipoacusia.png"], siglas=[("TCE", "traumatismo craneoencefálico"), ("NF", "neurofibromatosis")])
c2(D, T, "Presbiacusia: tipo de hipoacusia, causa, audiometrías, por qué «oye pero no entiende», tipos y tratamiento.",
   "Hipoacusia de PERCEPCIÓN BILATERAL y SIMÉTRICA (MIR); degeneración de las CÉLULAS CILIADAS del órgano de Corti; VA y VO caen sobre todo en AGUDOS.",
   ["«Oye pero no entiende»: la cóclea dañada DISTORSIONA el sonido (reclutamiento) → nota el volumen pero no distingue las palabras: la verbal sale PEOR que la tonal.",
    "Fisiológica (50-60 años) o patológica (precoz: ruido, drogas, enfermedad vascular). Tratamiento: PRÓTESIS + rehabilitación (labiolectura, entrenamiento auditivo)."],
   det="Anciano + bilateral simétrica + agudos + «oye pero no entiende» = presbiacusia.", siglas=[("VA / VO", "vía aérea / vía ósea")])
c2(D, T, "Sordera súbita (MIR 25, 57): definición, clínica, tratamiento y pronóstico.",
   "Neurosensorial ≥ 30 dB en 3 FRECUENCIAS SEGUIDAS en < 3 DÍAS. Tratamiento PRECOZ con ingreso + CORTICOIDES (+ vasodilatadores y antivirales).",
   ["Causa desconocida (¿vírica?, ¿microcirculación?); acúfenos, taponamiento ± vértigo.",
    "Pronóstico: 30 % recuperación total, 40 % parcial, 30 % cofosis."])
c2(D, T, "Aminoglucósidos ototóxicos: características, cuáles son VESTIBULOTÓXICOS y cuáles COCLEOTÓXICOS.",
   "VESTIBULOTÓXICOS: ESTREPTOMICINA y GENTAMICINA (MIR). COCLEOTÓXICOS: dihidroestreptomicina, neomicina, amikacina, kanamicina.",
   ["También NEFROTÓXICOS; la insuficiencia renal potencia el daño. Puede ser irreversible y seguir avanzando tras suspenderlos."],
   mnemo="«Gentamicina y Estreptomicina te tumban» (equilibrio).")
c2(D, T, "Otros ototóxicos: diuréticos de asa, quinina, salicilatos y platinos (cómo es la sordera de cada uno).",
   "DIURÉTICOS DE ASA: bilateral, simétrica, a menudo REVERSIBLE. QUININA: reversible + acúfenos + retina. SALICILATOS: dosis-dependiente, REVIERTE A LAS 72 H. CISPLATINO/CARBOPLATINO: IRREVERSIBLE, dosis-dependiente, empieza en AGUDOS.",
   ["Platinos: ototoxicidad muy alta en niños; 25-75 % en adultos; a veces acúfenos y vértigo."])
c2(V, "OR_T1 B8 valores", "Números clave · GRUPO 12 · FACIAL e HIPOACUSIA: % de Bell y su recuperación, Schirmer patológico, definición de sordera súbita y su pronóstico, edad para estimular al niño sordo.",
   "Bell 60-70 % de las parálisis, se recupera sola el 70-80 %; Schirmer: diferencia > 30 %; súbita ≥ 30 dB en 3 frecuencias en < 3 días (30 % total / 40 % parcial / 30 % cofosis); estimular antes de los 6 meses.",
   ["Riesgo neonatal: < 1500 g, Apgar 0-4 (1 min) o 0-6 (5 min), ventilación ≥ 5 días, UCI ≥ 48 h, otitis ≥ 3 meses."])

case(D, "OR_T1 B8 caso", "Caso (MIR 2022 #104, reescrita) · Parálisis facial periférica (de Bell) IZQUIERDA. ¿Qué signo NO esperarías?",
     ["A) Hiperacusia izquierda", "B) Hipoestesia de la hemicara izquierda", "C) Hipogeusia", "D) Falta de lágrima en el ojo izquierdo"],
     "B) Hipoestesia de la hemicara: la sensibilidad de la cara es del TRIGÉMINO, no del facial.",
     ["A (algiacusia/hiperacusia, rama estapedial), C (gusto, cuerda del tímpano) y D (lágrima, petroso superficial mayor) SÍ pueden aparecer: Bell suele lesionar la 1.ª porción, por encima de todas esas ramas."],
     recuerda=ESC)
case(D, "OR_T1 B8 caso", "Caso (MIR 2025 #80, reescrita) · Ante una parálisis facial, ¿qué orienta a origen CENTRAL?",
     ["A) Ageusia", "B) Dolor o hipoestesia del pabellón del mismo lado", "C) Debilidad solo de la mitad inferior, con frente y párpados normales", "D) Menos lágrima en ese ojo"],
     "C) Solo la mitad inferior: la frente tiene doble inervación cortical.",
     ["A y D indican lesión periférica proximal; B se asocia a Ramsay Hunt (y es frecuente en Bell al inicio)."],
     img=["OR_T1_fig33_inervacion_central_periferica.png"])
case(D, "OR_T1 B8 caso", "Caso (propia) · Parálisis facial periférica derecha + sin gusto en la parte anterior derecha de la lengua + le molestan los ruidos fuertes del OD + Schirmer: el ojo derecho produce un 50 % menos de lágrima. ¿Dónde está la lesión?",
     ["A) Distal al agujero estilomastoideo", "B) Entre la cuerda del tímpano y el estapedial", "C) Proximal al ganglio geniculado", "D) Supranuclear"],
     "C) Proximal al ganglio geniculado.",
     ["Paso a paso: sin gusto → por encima de la cuerda; ruidos que duelen (algiacusia) → por encima del estapedial; Schirmer con 50 % (> 30 % = patológico) → por encima del geniculado (petroso mayor). Tiene las TRES → la más alta.",
      "B solo daría parálisis + ageusia. A, solo parálisis. D respetaría la frente y no daría gusto ni lágrima."],
     recuerda=ESC, siglas=[("OD", "oído derecho")])

save('cards_b8.json')
print(len(cards))
