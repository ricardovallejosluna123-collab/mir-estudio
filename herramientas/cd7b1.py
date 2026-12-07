# -*- coding: utf-8 -*-
# CD T7 B1 (6 dic): disfunción sinusal y BAV 1.er y 2.º grado. Fallos: 6 (dudosa), 7, 9, 11; incompletas 1, 2, 3.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
lib2.AUTO.update({"AV": "auriculoventricular", "NAV": "nodo auriculoventricular", "BAV": "bloqueo auriculoventricular",
                  "ECG": "electrocardiograma", "FC": "frecuencia cardiaca", "IAM": "infarto agudo de miocardio",
                  "DDD": "marcapasos bicameral (cable en aurícula y en ventrículo)", "BB": "betabloqueante(s)",
                  "FA": "fibrilación auricular", "PA": "presión arterial", "TSH": "hormona estimulante del tiroides",
                  "EPOC": "enfermedad pulmonar obstructiva crónica", "lpm": "latidos por minuto"})
D = "MIR::Cardiologia::(Top 12) T7 Bradicardias::B1 Disfuncion sinusal y BAV de 1.er y 2.o grado"
T = "CD_T7 B1"
VN = "Valores normales: FC 60-100 lpm · PR 0,12-0,20 s · QRS < 0,12 s · K 3,5-5 mEq/l · TSH 0,4-4 mUI/l."

c2(D, T, "Frecuencia de disparo del nodo sinusal, del nodo AV y de las fibras de Purkinje. ¿Qué es un RITMO DE ESCAPE?",
   "SINUSAL 60-100 lpm (manda por ser el más rápido) · NAV 40-60 lpm · PURKINJE 20-40 lpm. RITMO DE ESCAPE: si falla el de arriba, toma el mando el siguiente «piso», con su frecuencia propia.",
   ["Cuanto más BAJO nace el escape → más LENTO y con QRS más ANCHO.",
    "Escape nodal: 40-60 lpm, QRS estrecho. Escape ventricular: 20-40 lpm, QRS ancho.",
    "Tu respuesta: frecuencias perfectas; faltó definir el ritmo de escape."])
c2(D, T, "Disfunción del nodo sinusal: causa más frecuente y causas REVERSIBLES que hay que descartar.",
   "Más frecuente: IDIOPÁTICA (envejecimiento). Reversibles: ISQUEMIA, FÁRMACOS frenadores (BB, verapamilo/diltiazem, digoxina), HIPERPOTASEMIA, hipotiroidismo, hipertensión intracraneal, brucelosis, fiebre tifoidea.",
   ["Suele ser ASINTOMÁTICA."])
c2(D, T, "Disfunción sinusal: sus 3 formas de presentación.",
   "1) BRADICARDIA SINUSAL (< 60 lpm). 2) PAUSAS SINUSALES (paro sinusal o bloqueo sinoauricular). 3) Síndrome BRADICARDIA-TAQUICARDIA.",
   ["Bradicardia sinusal: normal en deportistas y jóvenes (vagal); en ancianos → astenia e INTOLERANCIA AL ESFUERZO por INCOMPETENCIA CRONOTROPA (no acelera con el ejercicio).",
    "Pausas: peligrosas si son DIURNAS y > 6 s → síncope.",
    "Bradi-taqui: al parar una taquicardia supraventricular (FA, flúter) el nodo sinusal tarda en arrancar → PAUSA → síncope («la abuela que entra en FA y, al pararse, se cae»)."],
   img=["CD_T7_fig1_pausa_sinusal.png"])
c2(D, T, "Disfunción sinusal: ¿aumenta la mortalidad? ¿Cómo se diagnostica?",
   "BENIGNA: NO aumenta la mortalidad (salvo por los síncopes: «puede matar al individuo si se cae por una escalera»). Diagnóstico: ECG + MONITORIZACIÓN (Holter 24-72 h o HOLTER SUBCUTÁNEO de 2-3 años); rara vez estudio electrofisiológico.",
   [], img=["CD_T7_recuerda_disfuncion_sinusal.png"])
c2(D, T, "Disfunción sinusal irreversible: ¿hay fármaco? Indicaciones de marcapasos, TIPO y POR QUÉ.",
   "NO hay fármaco eficaz → MARCAPASOS DEFINITIVO si: SINTOMÁTICO (astenia, síncope; MIR 14, 62) o ASINTOMÁTICO con PAUSAS DIURNAS > 6 s. Asintomático sin eso → nada. Tipo: BICAMERAL (DDD).",
   ["💡 Por qué DDD aunque el problema sea la aurícula: con la edad es muy probable que acabe también con un BAV → ya tiene cable en el ventrículo.",
    "Antes: descartar causas reversibles (isquemia, fármacos, hiperpotasemia).",
    "Tu respuesta: indicaciones bien; faltó el TIPO (DDD) y el porqué."])
c2(D, T, "BAV: causa MÁS FRECUENTE y el resto de causas (tabla de etiología).",
   "Más frecuente: IDIOPÁTICA (envejecimiento). Otras: HIPERVAGOTONÍA (deportistas), FÁRMACOS (digoxina, BB, verapamilo, diltiazem), IAM INFERIOR, degenerativas (LENEGRE), INFILTRATIVAS (amiloidosis, sarcoidosis), infecciosas (LYME, sífilis, difteria), CONGÉNITOS.",
   ["Tu respuesta: diste 3 además de la idiopática; faltaron Lenegre, infiltrativas, Lyme y congénitos."],
   img=["CD_T7_tabla1_etiologia_BAV.png"])
c2(D, T, "Detección rápida: JOVEN sin fármacos ni alteraciones iónicas con BAV COMPLETO → ¿qué hay que sospechar?",
   "ENFERMEDAD INFILTRATIVA o INFLAMATORIA SISTÉMICA (sarcoidosis, amiloidosis, Lyme, autoinmunes) (MIR 21, 131).",
   ["Las causas típicas (idiopática, Lenegre) son «de anciano»; en un joven sin nada, buscar algo que infiltre o inflame el tejido de conducción."],
   pista="Joven + BAV completo sin causa → piensa en sarcoidosis.")
c2(D, T, "BAV de 1.er grado: definición en el ECG y tratamiento.",
   "TODAS las P conducen pero con RETRASO: PR > 0,20 s (retraso en el nodo AV). Casi siempre asintomático → NO necesita marcapasos.",
   ["PR normal 0,12-0,20 s (3-5 cuadritos)."], img=["CD_T7_fig2_BAV1.png"])
c2(D, T, "BAV 2.º grado MOBITZ I (Wenckebach): ECG, localización, QRS, asociación y pronóstico.",
   "PR se ALARGA PROGRESIVAMENTE hasta que una P NO CONDUCE; el PR que sigue a la P bloqueada es el MÁS CORTO. SUPRAHISIANO (nodo AV) → QRS ESTRECHO. Asociado a IAM INFERIOR y FÁRMACOS → BENIGNO y REVERSIBLE.",
   ["Clase: el ECG «avisa»: «que me voy a bloquear… me bloqueé».",
    "Marcapasos: si da SÍNTOMAS o si es INFRAHISIANO aunque no dé síntomas; asintomático suprahisiano → individualizar.",
    "💡 La coronaria derecha riega el nodo AV → IAM inferior → Mobitz I."],
   img=["CD_T7_fig3_Mobitz1.png", "CD_T7_esquema_bloqueos_AV_PR.png"])
c2(D, T, "BAV 2.º grado MOBITZ II: ECG, localización, QRS, asociación, pronóstico y tratamiento.",
   "PR CONSTANTE y, SIN AVISO, una P NO CONDUCE. INFRAHISIANO (His-Purkinje) → QRS ANCHO. Asociado a IAM ANTERIOR; síncopes; PROGRESA a BAV completo → MARCAPASOS DEFINITIVO SIEMPRE, aunque esté asintomático (MIR 19, 64).",
   ["Clase: «Mobitz I benigno; Mobitz II te puede matar». «Infrahisiano = muerte = marcapasos»."],
   img=["CD_T7_fig4_Mobitz2.png", "CD_T7_tabla2_Mobitz_I_vs_II.png"],
   pista="Mobitz II en el ECG → marcapasos YA, sin Holter.")
c2(D, T, "Truco de clase: P no seguida de QRS. ¿Cómo distingues un Mobitz II de una EXTRASÍSTOLE AURICULAR BLOQUEADA?",
   "MIDE EL PP. Extrasístole bloqueada: la P llega ANTES de tiempo (prematura) y con OTRA FORMA → benigna, NO es un bloqueo AV. Mobitz II: la P llega CUANDO LE TOCA (PP constante) y con la MISMA forma.",
   ["💡 La extrasístole llega tan pronto que el nodo AV está en periodo refractario y no la deja pasar.",
    "BAV 2:1: P regulares, alternando «una sí, una no» de forma continua."],
   trampa="Una P aislada, prematura y distinta sin QRS no es Mobitz II ni 2:1.")
c2(D, T, "BAV 2:1 y BAV AVANZADO (alto grado): definición y actitud.",
   "2:1: de cada 2 P conduce 1 → nunca hay 2 P conducidas seguidas → NO se puede saber si el PR se alarga (no clasificable) → ante la duda, MARCAPASOS. AVANZADO: VARIAS P SEGUIDAS sin conducir → paso previo al BAV completo → MARCAPASOS.", [])
c2(D, T, "Recordatorio: BAV COMPLETO (3.er grado) en el ECG.",
   "NINGUNA P conduce: P regulares por un lado y QRS LENTOS y REGULARES por otro (DISOCIACIÓN AV), con ritmo de escape.",
   ["Se ve a fondo en el B2 (supra vs infrahisiano, marcapasos)."], img=["CD_T7_fig5_ECG_BAV3_sinpie.png"])

case(D, T + " caso", "MIR 2019 #64. Varón de 72 años, fumador, con EPOC y sin cardiopatía conocida, que pierde bruscamente el conocimiento viendo la televisión sentado y lo recupera en segundos. En urgencias está bien; el ECG muestra un BAV de 2.º grado MOBITZ II. ¿Cuál es el planteamiento más lógico?",
     ["A) Ingresarlo, Holter de 24 h y según el resultado Holter insertable o marcapasos",
      "B) No necesita más estudios: tiene indicación de marcapasos definitivo",
      "C) Resonancia cerebral antes de seguir el estudio cardiológico",
      "D) Primer síncope: seguimiento periódico en consulta"],
     "B) Indicación de MARCAPASOS DEFINITIVO, sin más estudios.",
     ["Mobitz II = infrahisiano → progresa a BAV completo → marcapasos SIEMPRE (aunque estuviera asintomático; este además tuvo síncope).",
      "A) El Holter sirve para CAZAR una arritmia que no se ve; aquí ya está en el ECG.",
      "C) Síncope brusco sin pródromos que se recupera en segundos = cardiaco, no neurológico.",
      "D) Seguimiento sirve para un vasovagal, no con un Mobitz II.",
      "Tu respuesta: dudaste entre B y D."],
     pista="Mobitz II en el ECG = marcapasos ya.")
case(D, T + " caso", "MIR 2021 #131. Mujer de 28 años sin antecedentes cardiológicos que ingresa por síncope. No toma fármacos ni tóxicos y los iones son normales. ECG: BAV COMPLETO con frecuencia ventricular de 30 lpm que requiere marcapasos definitivo. ¿Qué patología debe sospecharse?",
     ["A) Valvulopatía reumática con estenosis mitral", "B) Embolia de pulmón con infarto pulmonar",
      "C) Enfermedad infiltrativa o inflamatoria sistémica", "D) Trombosis de la vena cava inferior"],
     "C) Enfermedad INFILTRATIVA o INFLAMATORIA sistémica (sarcoidosis, amiloidosis, Lyme…).",
     ["Paso 1: las causas típicas (idiopática, Lenegre) son de anciano; fármacos e iones descartados.",
      "Paso 2: joven + BAV completo sin causa → algo que infiltra o inflama el tejido de conducción.",
      "A) La estenosis mitral reumática da FA, no bloqueos. B) y D) Son problemas venosos/pulmonares: no tocan la conducción.",
      "Tu respuesta: D (fallo)."])
case(D, T + " caso", "Mujer de 78 años con astenia e intolerancia al esfuerzo desde hace meses. No toma fármacos frenadores; TSH 2,3 mUI/l (normal 0,4-4) y K 4,4 mEq/l (normal 3,5-5). Holter: bradicardia sinusal de 40-45 lpm que NO sube al caminar y pausas sinusales DIURNAS de hasta 7 s. ¿Cuál es la actitud correcta?",
     ["A) Atropina oral crónica", "B) Observación: es benigna y no aumenta la mortalidad",
      "C) Marcapasos unicameral solo auricular", "D) Marcapasos definitivo bicameral (DDD)"],
     "D) MARCAPASOS DEFINITIVO BICAMERAL (DDD).",
     ["Disfunción sinusal SINTOMÁTICA (incompetencia cronotropa) + pausas diurnas > 6 s, con causas reversibles descartadas.",
      "A) No hay fármaco eficaz. B) Es benigna, pero sintomática → marcapasos. C) DDD porque con la edad suele aparecer también BAV.",
      "Tu respuesta: D (acierto)."])
case(D, T + " caso", "Varón de 70 años ingresado hace 48 h por un IAM INFERIOR. Asintomático, PA 125/75 mmHg, FC 55 lpm. Tira de ritmo en la imagen. ¿Cuál es el diagnóstico y la actitud más adecuada?",
     ["A) BAV Mobitz II; marcapasos definitivo", "B) BAV Mobitz I (suprahisiano); vigilancia, suele ser reversible",
      "C) BAV completo; marcapasos temporal urgente", "D) BAV de 1.er grado; no requiere nada"],
     "B) MOBITZ I (Wenckebach) suprahisiano → VIGILANCIA (reversible).",
     ["CÓMO LEER LA TIRA: PR cada vez MÁS LARGO → una P SIN QRS → el PR siguiente vuelve a ser el MÁS CORTO; QRS ESTRECHOS → suprahisiano.",
      "IAM INFERIOR (la coronaria derecha riega el nodo AV) → Mobitz I, benigno y reversible.",
      "A) En el Mobitz II los PR son IGUALES antes de la P bloqueada (y va con IAM anterior).",
      "C) BAV completo = P y QRS sin relación (disociación AV); aquí sí hay relación.",
      "D) En el 1.er grado TODAS las P conducen.",
      "Tu respuesta: A (fallo)."],
     img=["CD_T7_fig3_Mobitz1_anotada.png"], fimg=["CD_T7_fig3_Mobitz1.png"], pista="IAM inferior + PR que se alarga + QRS estrecho → Mobitz I → vigilar.")
case(D, T + " caso", "Varón de 24 años, ciclista de competición, asintomático. En un reconocimiento: FC 46 lpm y PR 0,24 s (normal 0,12-0,20), con todas las P seguidas de QRS. ¿Qué es lo más adecuado?",
     ["A) Implantar un marcapasos", "B) Estudio electrofisiológico",
      "C) Nada: bradicardia sinusal y BAV de 1.er grado por tono vagal alto", "D) Suspender el deporte y Holter mensual"],
     "C) NO requiere tratamiento: bradicardia sinusal + BAV 1.er grado por HIPERVAGOTONÍA del deportista.",
     ["Asintomático, todas las P conducen → fisiológico.", "Tu respuesta: C (acierto)."])
case(D, T + " caso", "Clase. ECG de un paciente de 66 años asintomático: una onda P no va seguida de QRS. El PR de los latidos anteriores es normal y no se alarga. Al medir el PP, esa P aparece ANTES de lo que le tocaba y tiene una forma DISTINTA (negativa). ¿Qué es lo más probable?",
     ["A) Extrasístole auricular bloqueada, que no es un bloqueo AV", "B) BAV de 2.º grado Mobitz II con indicación de marcapasos",
      "C) BAV de 2.º grado Mobitz I", "D) BAV 2:1"],
     "A) EXTRASÍSTOLE AURICULAR BLOQUEADA (benigna, no es un BAV).",
     ["Paso 1: mide el PP → la P llega antes de tiempo = PREMATURA.",
      "Paso 2: forma distinta → nace fuera del nodo sinusal.",
      "Paso 3: llega con el nodo AV refractario → no pasa.",
      "D) En el 2:1 las P son regulares e iguales, alternando una sí/una no de forma continua.",
      "B) En el Mobitz II la P bloqueada llega cuando le toca y con la misma forma. C) Aquí el PR no se alarga.",
      "Tu respuesta: D (fallo)."],
     pista="Antes de decir «bloqueo», mide el PP.")
save('cards_cd7b1.json')
print(len(cards))
