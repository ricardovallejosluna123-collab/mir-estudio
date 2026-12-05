# -*- coding: utf-8 -*-
# OR T1 B9 (2 dic): ototóxicos, trauma acústico, neurinoma y vértigo periférico. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
P = "MIR::Otorrinolaringologia::(Top 01) T1 Oído::"
D = P + "B9 Neurinoma y vértigo periférico"
V = P + "B2b Valores normales (por grupos)"
T = "OR_T1 B9"
VPPB = ("VPPB", "vértigo posicional paroxístico benigno")
RM = ("RM / TC", "resonancia magnética / tomografía computarizada")
PER = "Vértigo PERIFÉRICO: nistagmo horizontal-rotatorio, siempre en la misma dirección, se frena al fijar la mirada, aumenta al mirar hacia la fase rápida (ley de Alexander) y suele haber clínica de oído (B3-B4)."

c2(D, T, "Regla mnemotécnica de los fármacos OTOTÓXICOS: «QUIen OSA ERIrme A MI con PLATINO del VANCO SALmantino».",
   "QUInidina (quinina) · diuréticos del «OSA» = de ASA · ERItromicina · AMInoglucósidos · PLATINOs (cisplatino, carboplatino) · VANCOmicina · SALicilatos.",
   [], img=["OR_T1_mnemo_ototoxicos.png"],
   trampa="«OSA» = diuréticos de ASA (furosemida), NO el ácido acetilsalicílico: la aspirina va en «SALicilatos».")
c2(D, T, "Sordera laboral (trauma acústico): intensidad que daña, frecuencia afectada, audiometría y pronóstico. ¿En qué frecuencia cae la otosclerosis?",
   "> 85-90 dB CONTINUOS o > 130 dB de golpe. Caída NEUROSENSORIAL en 4000 Hz, progresiva, BILATERAL y SIMÉTRICA, con acúfenos. (Otosclerosis: escotoma en 2000 Hz).",
   ["Reclutamiento + y adaptación patológica.",
    "NO mejora aunque cese el ruido: solo se puede prevenir.",
    "Diferencia con la otosclerosis: el trauma es de PERCEPCIÓN y cae en 4000 Hz; la otosclerosis es de TRANSMISIÓN con muesca de Carhart en 2000 Hz en la vía ósea."],
   img=["OR_T1_mnemo_escotomas_2000_4000.png"], mnemo="«Oto2clerosis = 2000 Hz; Trauma 4cústico = 4000 Hz».")
c2(D, T, "Neurinoma del acústico: qué es, de dónde nace, cuándo es bilateral y clínica de la fase intracanalicular.",
   "TUMOR BENIGNO más frecuente del ÁNGULO PONTOCEREBELOSO; nace de las CÉLULAS DE SCHWANN de la porción VESTIBULAR del VIII. Bilateral → NF2.",
   ["Fase intracanalicular: HIPOACUSIA DE PERCEPCIÓN UNILATERAL (90 %, motivo de consulta más frecuente), acúfeno e inestabilidad (el vértigo es menos frecuente)."],
   pista="Hipoacusia de percepción UNILATERAL → descartar neurinoma (RM).",
   recuerda="Audiometría verbal mucho peor que la tonal + adaptación patológica = retrococlear (B3).",
   siglas=[("NF2", "neurofibromatosis tipo 2"), ("VIII", "nervio vestibulococlear")])
c2(D, T, "Neurinoma del acústico: fases neurológica y de hipertensión intracraneal (orden de pares) y qué es el signo de Hitselberger.",
   "Orden: TRIGÉMINO (hormigueo en la hemicara, REFLEJO CORNEAL disminuido) → FACIAL (SIGNO DE HITSELBERGER) → pares bajos. Después, hipertensión intracraneal: cefalea, ataxia, vómitos.",
   ["Hitselberger: hipo- o hiperestesia de la zona de Ramsay Hunt (pared POSTEROSUPERIOR del CAE)."],
   siglas=[("CAE", "conducto auditivo externo")])
c2(D, T, "Neurinoma del acústico: prueba de elección, cribado, imagen típica y las 3 opciones de tratamiento.",
   "RM CON GADOLINIO (MIR 24, 7); cribado con PEATC (retraso de las ondas I-V). Tratamiento: MICROCIRUGÍA (única que lo quita entero) · RADIOCIRUGÍA si < 2,5 cm · OBSERVACIÓN + RM si es pequeño y ASINTOMÁTICO, en mayores o si rechaza la cirugía.",
   ["Imagen: masa redonda que capta contraste en el ángulo pontocerebeloso y se mete en el CAI («cucurucho»). Ninguna técnica es la de elección."],
   img=["OR_T1_fig36_neurinoma_RM_TC.jpg", "OR_T1_MIR2024_img7_RM_neurinoma.png"],
   siglas=[RM, ("PEATC", "potenciales evocados auditivos del tronco cerebral"), ("CAI", "conducto auditivo interno")])
c2(D, T, "VPPB (vértigo posicional paroxístico benigno): frecuencia, causas, mecanismos, canal más afectado y clínica.",
   "Causa MÁS frecuente de vértigo periférico. CANALITIASIS (otolitos libres en el canal; la más frecuente) o CUPULOLITIASIS (pegados a la cúpula). Canal POSTERIOR. Crisis de SEGUNDOS (a minutos) al girar o extender la cabeza; audición NORMAL.",
   ["Casi siempre idiopático; también tras TCE, neuritis vestibular o laberintitis."],
   img=["OR_T1_fig37_sistema_vestibular.png"], siglas=[VPPB, ("TCE", "traumatismo craneoencefálico")])
c2(D, T, "VPPB (vértigo posicional paroxístico benigno): maniobra diagnóstica, características del nistagmo y tratamiento.",
   "DIX-HALLPIKE (patognomónica): nistagmo HORIZONTAL-ROTATORIO hacia el oído AFECTO, DISCONJUGADO (MIR 22, 66). Tratamiento: maniobras de EPLEY o SEMONT (MIR 18, 127).",
   ["Disconjugado: el ojo del lado afecto gira más (torsional) y el contrario bate más en vertical.",
    "Además: LATENCIA (empieza a los segundos), AGOTABLE, FATIGABLE al repetir y REVERSIBLE."],
   pista="Cupulolitiasis también se trata con maniobras de reposición (no sedantes).", siglas=[VPPB])
c2(D, T, "Neuronitis (neuritis) vestibular: frecuencia, causa, clínica, exploración y tratamiento.",
   "2.ª causa de vértigo periférico; probable VIRAL (VHS; 50 % catarro previo). UNA SOLA CRISIS de vértigo intenso con cortejo vegetativo de 2-5 DÍAS, SIN clínica otológica. Calórica: arreflexia/hiporreflexia UNILATERAL.",
   ["Tratamiento: sedantes SOLO 2-3 días + antieméticos + CORTICOIDES orales + REHABILITACIÓN vestibular.",
    "Sedantes o cama prolongados RETRASAN la recuperación. Puede quedar inestabilidad unos días."],
   det="Primer vértigo de horas-días + oye bien + nistagmo periférico = neuritis vestibular.", siglas=[("VHS", "virus herpes simple")])
c2(D, T, "Síndrome de Ménière: mecanismo, edad, tríada y características del vértigo.",
   "HIDROPS ENDOLINFÁTICO (exceso de endolinfa por mala reabsorción) (MIR); 25-50 años. TRÍADA: VÉRTIGO + ACÚFENO + HIPOACUSIA (MIR 23, 66) + sensación de PRESIÓN; unilateral en el 80 %.",
   ["Vértigo ≥ 20 MINUTOS (horas), brusco, en crisis con cortejo vegetativo; ASINTOMÁTICO entre crisis (MIR). A largo plazo, daño vestibular irreversible.",
    "Acúfenos: preceden o acompañan a la crisis; con los años, permanentes."],
   det="Crisis repetidas de ≥ 20 min + acúfeno + plenitud + hipoacusia = Ménière.")
c2(D, T, "Ménière: características de la hipoacusia (qué frecuencias pierde primero y en qué se diferencia), prueba del glicerol y diagnóstico.",
   "Neurosensorial FLUCTUANTE que empieza por los GRAVES (el resto de hipoacusias de percepción empiezan por los AGUDOS); luego todos los tonos y fija. Reclutamiento +, GLICEROL + (oye mejor tras darlo).",
   ["Diagnóstico CLÍNICO + RM para descartar imitadores: sífilis congénita, malformaciones, traumatismos y NEURINOMA."],
   trampa="Lo que lo distingue es empezar por GRAVES; el reclutamiento también aparece en otras hipoacusias cocleares (presbiacusia).",
   siglas=[RM])
c2(D, T, "Ménière: tratamiento en la crisis, entre crisis y quirúrgico (cuándo laberintectomía).",
   "CRISIS: sedantes vestibulares + antieméticos (± corticoides). INTERCRISIS: POCA SAL, control del estrés, BETAHISTINA, DIURÉTICOS (acetazolamida, hidroclorotiazida…). CIRUGÍA si no responde.",
   ["Conservadoras de la audición: drenaje del saco endolinfático, corticoides o GENTAMICINA intratimpánicos, sección del nervio vestibular.",
    "No conservadora: LABERINTECTOMÍA, solo si la audición ya está MUY afectada."])
c2(D, T, "Fístula perilinfática: causa, clínica y tratamiento.",
   "Comunicación del oído medio con el interno por rotura de las ventanas OVAL o REDONDA (traumatismos) o por colesteatoma. Vértigo (hasta años), hipoacusia y acúfenos; SIGNO DE LA FÍSTULA +. Reposo + CIERRE QUIRÚRGICO.",
   [])
c2(D, T, "Diagnóstico diferencial del vértigo periférico (tabla 7): VPPB vs Ménière vs neuritis vestibular (crisis, duración, oído, tratamiento).",
   "VPPB: crisis repetidas posicionales, SEGUNDOS, oye bien, Dix-Hallpike + → maniobras. MÉNIÈRE: crisis repetidas, HORAS, hipoacusia fluctuante de GRAVES + acúfeno + presión → crisis: sedantes/antieméticos/corticoides; intercrisis: sal, betahistina, diuréticos. NEURITIS: crisis ÚNICA, DÍAS, oye bien → sedantes/antieméticos/corticoides + rehabilitación.",
   [], img=["OR_T1_tabla7_vertigo_periferico.png"], mnemo="De menos a más: VPPB → Ménière → Neuritis = segundos → horas → días.",
   siglas=[VPPB])
c2(V, "OR_T1 B9 valores", "Números clave · GRUPO 13 · OÍDO INTERNO: ruido que daña, frecuencias de los escotomas, tamaño para radiocirugía del neurinoma, duración del vértigo en VPPB, Ménière y neuritis.",
   "Ruido > 85-90 dB continuo o > 130 dB puntual; escotoma 4000 Hz (trauma) y 2000 Hz (otosclerosis); radiocirugía < 2,5 cm; VPPB segundos, Ménière ≥ 20 min (horas), neuritis 2-5 días; Ménière 25-50 años, unilateral 80 %.",
   ["Audición normal: 0-20 dB."])

case(D, "OR_T1 B9 caso", "Caso (MIR 2025 #56, reescrita) · Varón de 40 años, primer episodio de vértigo con giro de objetos, náuseas, vómitos y sudoración de VARIAS HORAS. Oye bien, sin acúfeno ni taponamiento; otoscopia normal. Nistagmo horizontal-rotatorio a la derecha que aumenta al mirar a la derecha; Romberg a la izquierda; test de Skew negativo. ¿Diagnóstico?",
     ["A) Infarto cerebral", "B) Neuritis vestibular", "C) Enfermedad de Ménière", "D) VPPB"],
     "B) Neuritis vestibular (izquierda).",
     ["«Giro de objetos» = VÉRTIGO ROTATORIO verdadero (síntoma, no signo). Paso 1: horas + primera vez → no es VPPB (segundos, posicional, repetido). Paso 2: oye bien → no es Ménière. Paso 3: nistagmo horizontal-rotatorio que aumenta al mirar hacia la fase rápida y Skew negativo → periférico, no infarto.",
      "Romberg y la fase lenta van hacia el lado ENFERMO (izquierdo); el nistagmo bate hacia el SANO."],
     recuerda=PER, siglas=[VPPB])
case(D, "OR_T1 B9 caso", "Caso (MIR 2018 #127, reescrita) · VPPB (vértigo posicional paroxístico benigno) por CUPULOLITIASIS que persiste a las 2 semanas. ¿Tratamiento?",
     ["A) Sedantes vestibulares prolongados", "B) Corticoides", "C) Maniobra de reposición de partículas", "D) Neurectomía del nervio singular"],
     "C) Maniobra de reposición (Epley/Semont).",
     ["La cupulolitiasis es solo una VARIANTE del VPPB (otolitos pegados a la cúpula): crisis algo más largas, MISMO tratamiento.",
      "A retrasa la compensación. D es una cirugía antigua para casos rebeldes."], siglas=[VPPB])

save('cards_b9.json')
print(len(cards))
