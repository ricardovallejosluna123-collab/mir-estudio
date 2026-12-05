# -*- coding: utf-8 -*-
# Neumo T1 Fisiología y fisiopatología (Top 01) — mazo completo (4 dic, prioridad máxima). Manual págs. 11-24 + Libro Gordo T1.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.NM)
R = "MIR::Neumologia::(Top 01) T1 Fisiologia y fisiopatologia::"
B1 = R + "B1 Mecanica ventilatoria y volumenes"
B2 = R + "B2 Espirometria y patrones"
B3 = R + "B3 Control de la ventilacion y perfusion"
B4 = R + "B4 Difusion y relacion V-Q"
B5 = R + "B5 Gasometria, transporte de O2 y hemoglobina"
B6 = R + "B6 Hipoxemia"
B7 = R + "B7 Intoxicacion por humo y metahemoglobinemia"
T = "NM_T1"

# ---------- B1
c2(B1, T, "Enfoque MIR del tema 1 de Neumología: ¿qué es lo que más preguntan?",
   "Es el TEMA MÁS PREGUNTADO de Neumología. Domina: 1) PATRONES ESPIROMÉTRICOS 2) alteraciones de la DIFUSIÓN (DLCO) 3) fisiología de la Hb (curva de disociación) 4) ALGORITMO de la HIPOXEMIA 5) INTOXICACIÓN POR HUMO (CO y cianuro).", [])
c2(B1, T, "Los 4 volúmenes pulmonares ESTÁTICOS: definición y valor aproximado.",
   "VT (corriente): aire de una respiración normal ≈ 500 ml. VRI: lo que entra de más tras una inspiración normal ≈ 3.000 ml. VRE: lo que sale de más tras una espiración normal ≈ 1.100 ml. VR (residual): lo que QUEDA tras una espiración MÁXIMA ≈ 1.200 ml.",
   [], img=["NM_T1_fig1_volumenes.png"])
c2(B1, T, "Las 4 CAPACIDADES pulmonares: qué suma cada una y su valor (y cuáles marca el manual con «MIR»).",
   "CPT (MIR) = todos ≈ 5.800 ml. CV = VT + VRE + VRI = CPT − VR ≈ 4.600 ml. CI = VRI + VT ≈ 3.500 ml. CFR (MIR) = VR + VRE ≈ 2.300 ml (posición de REPOSO tras una espiración normal).",
   [], img=["NM_T1_fig1_volumenes.png"], mnemo="«58 · 46 · 35 · 23»: CPT 5.800, CV 4.600, CI 3.500, CFR 2.300.")
c2(B1, T, "¿Qué volúmenes NO se pueden medir con la espirometría y con qué técnica se miden?",
   "El VR (y por tanto la CPT y la CFR, que lo incluyen) → PLETISMOGRAFÍA corporal o DILUCIÓN DE HELIO. El resto se mide con espirometría.",
   [], trampa="Para diagnosticar un patrón RESTRICTIVO hace falta la CPT → pletismografía (la espirometría sola no basta).")
c2(B1, T, "Volúmenes DINÁMICOS: FEV1, CVF, FEF 25-75 % e índice de Tiffeneau (definición y valores normales).",
   "FEV1: volumen espirado en el 1.er SEGUNDO de la espiración forzada. CVF: volumen TOTAL espirado de forma forzada. FEF 25-75 %: flujo en la mitad de la espiración, el más SENSIBLE para la obstrucción PRECOZ de la PEQUEÑA vía aérea (< 2 mm; 1.ª alteración en fumadores) (MIR). IT = FEV1/CVF: normal 0,8; OBSTRUCCIÓN si < 0,7 (MIR).",
   ["Normalidad: 80-120 % del teórico (según raza, edad, sexo y peso), salvo el FEF 25-75 %, normal desde el 60 %."],
   img=["NM_T1_fig3_espirometria_restrictivo.png"])
c2(B1, T, "Músculos de la respiración: ¿la inspiración y la espiración normales son activas o pasivas? ¿Cuál es el músculo más importante?",
   "INSPIRACIÓN = ACTIVA (gasta energía): intercostales externos, paraesternales, ECM, escalenos y, el más importante, el DIAFRAGMA. ESPIRACIÓN normal = PASIVA.",
   [], siglas=[("ECM", "esternocleidomastoideo")])
c2(B1, T, "Resistencia de la vía aérea: ¿dónde está la mayor y cuánto aporta la pequeña vía aérea?",
   "Depende de la SECCIÓN del conducto → la mayor resistencia está en la vía aérea SUPERIOR (nariz, boca, faringe, laringe, tráquea). La PEQUEÑA vía aérea solo aporta el 10-20 % de la resistencia total.", [])
c2(B1, T, "Espacio muerto ANATÓMICO vs ALVEOLAR vs FISIOLÓGICO.",
   "ANATÓMICO: zona de conducción sin intercambio (nariz → bronquiolos terminales) ≈ 150 ml. ALVEOLAR: alveolos VENTILADOS pero NO PERFUNDIDOS; aumenta en intersticiales, TEP, enfermedades vasculares. FISIOLÓGICO = anatómico + alveolar.",
   ["Espacio muerto fisiológico / volumen corriente ≈ 1/3 (150/500) (MIR 19, 48)."])
c2(B1, T, "Ventilación TOTAL vs ventilación ALVEOLAR (fórmulas) y cuál es el parámetro que regula la ventilación en una persona sana.",
   "TOTAL = VT × FR. ALVEOLAR = (VT − espacio muerto fisiológico) × FR → el aire que de verdad intercambia. El parámetro fundamental que determina la ventilación en el sano es la PaCO2.",
   ["FR normal: 12-16 respiraciones/min."], siglas=[("FR", "frecuencia respiratoria")])
c2(B1, T, "Presiones PLEURAL y ALVEOLAR durante la inspiración y la espiración (MIR 23, 29). ¿Qué mantiene la presión pleural negativa?",
   "INSPIRACIÓN: el diafragma baja → la presión PLEURAL se hace MÁS NEGATIVA → la alveolar queda POR DEBAJO de la atmosférica → entra aire. ESPIRACIÓN: la presión pleural se hace positiva → la ALVEOLAR SUPERA a la atmosférica → sale aire. El DRENAJE LINFÁTICO continuo mantiene una ligera presión negativa en la pleura (evita el derrame).",
   [], trampa="Es FALSO que en la espiración la presión alveolar baje respecto a la atmosférica (eso ocurre en la inspiración).")
c2(B1, T, "Capnografía: ¿por qué el aire espirado al final (pEtCO2) suele reflejar la PaCO2 y cuándo se separan? ¿En qué cuadro la diferencia es máxima?",
   "El 1.er aire espirado es espacio muerto (casi sin CO2); al final sale aire alveolar puro → pEtCO2 ≈ PaCO2. Se separan en la OBSTRUCCIÓN grave (alveolos que no se vacían) y sobre todo en el TEP (diferencia PaCO2 − pEtCO2 MÁXIMA: alveolos no perfundidos no reciben CO2).",
   ["Con espacio muerto aumentado, el CO2 espirado es MENOR que el alveolar, nunca mayor (MIR 19, 48)."],
   siglas=[("pEtCO2", "presión de CO2 al final de la espiración (capnografía)")])
c2(B1, T, "Volumen de CIERRE: qué es, cómo cambia con la edad y en qué enfermedad ocurre lo mismo.",
   "Por debajo de la CFR la presión pleural puede hacerse positiva en las BASES y CERRAR la vía aérea distal. AUMENTA con la EDAD (en ancianos puede superar la CFR → bases ventiladas solo a ratos). Igual en la EPOC (menor retracción elástica).", [])
c2(B1, T, "ELASTANCIA vs COMPLIANZA (distensibilidad): definición y en qué enfermedades aumentan o disminuyen.",
   "ELASTANCIA: tendencia a volver a la forma inicial (fibras elásticas + surfactante); DISMINUIDA en el ENFISEMA. COMPLIANZA = inversa: facilidad para inflar = cambio de VOLUMEN por cambio de PRESIÓN (MIR). DISMINUIDA en edema pulmonar, intersticiales y alteraciones de la caja torácica; AUMENTADA en el ENFISEMA.",
   ["No es lineal: baja con volúmenes bajos, alta con intermedios y baja otra vez con volúmenes muy altos (PEEP alta, VT grandes)."],
   mnemo="Enfisema = pulmón «de chicle gastado»: poca elastancia, mucha complianza.")

# ---------- B2
c2(B2, T, "Patrón RESTRICTIVO: definición, qué volúmenes caen y qué prueba es imprescindible.",
   "Dificultad para LLENAR el pulmón → caen todos los volúmenes, sobre todo CPT y CV (MIR 19, 23). Definición: CPT < 80 % con IT NORMAL (≥ 0,8). Imprescindible medir el VR/CPT con PLETISMOGRAFÍA o dilución de gases (MIR).",
   [], img=["NM_T1_tabla1_patron_restrictivo.png"])
c2(B2, T, "Restrictivo con VR DISMINUIDO vs con VR AUMENTADO: mecanismo y ejemplos de cada uno.",
   "VR ↓ (cuesta LLENAR): PARENQUIMATOSAS (sarcoidosis, neumoconiosis, FPI, intersticiales) y extraparenquimatosas INSPIRATORIAS (OBESIDAD —la restrictiva MÁS FRECUENTE—, cifoescoliosis, PARÁLISIS DIAFRAGMÁTICA). VR ↑ (cuesta llenar Y vaciar): extraparenquimatosas INSPIRATORIAS-ESPIRATORIAS: espondilitis anquilosante, miastenia, Guillain-Barré, distrofias musculares (MIR).",
   [], img=["NM_T1_tabla2_restrictivas.png", "NM_T1_mnemo_POCo.png"],
   mnemo="Restrictivas con VR ↓ extraparenquimatosas: las que dejan «POCo» aire: Parálisis diafragmática, Obesidad, Cifoescoliosis.",
   siglas=[("FPI", "fibrosis pulmonar idiopática")])
c2(B2, T, "Enfermedad neuromuscular: ¿cómo se evalúan los músculos respiratorios? ¿Qué pasa en la PARÁLISIS DIAFRAGMÁTICA (clínica en decúbito y presiones)?",
   "Espiratorios → PEM; inspiratorios → PIM y SNIP. PARÁLISIS DIAFRAGMÁTICA: EMPEORA en DECÚBITO (el abdomen empuja el tórax) (MIR 13, 55; MIR 12, 58); PIM y SNIP ↓ con PEM NORMAL (el diafragma solo es inspiratorio). Otras neuromusculares: PEM, PIM y SNIP todas ↓.", [])
c2(B2, T, "Patrón OBSTRUCTIVO: qué le pasa a CPT, VR, CVF, FEF 25-75 % e IT. ¿Para qué sirve el FEV1?",
   "Cuesta VACIAR: CPT normal o ↑ (MIR), VR ↑ (MIR 14, 140), CVF normal al inicio y luego ↓. 1.ª alteración: ↓ FEF 25-75 %. DIAGNÓSTICO: IT < 0,7. El FEV1 cae con la gravedad: sirve para GRAVEDAD y PRONÓSTICO, NO para diagnosticar (MIR 13, 54); en la obstrucción leve es normal.",
   ["Causas: EPOC, asma, bronquiectasias (y fibrosis quística), bronquiolitis; algunas intersticiales (histiocitosis X, linfangioleiomiomatosis, neumonía eosinófila crónica, neumonitis por hipersensibilidad, Churg-Strauss, ABPA)."],
   siglas=[("ABPA", "aspergilosis broncopulmonar alérgica")])
c2(B2, T, "Gravedad de la obstrucción según la SEPAR (FEV1 % del teórico). ¿Qué se usa en la EPOC?",
   "LEVE > 70 · MODERADA 60-69 · MODERADAMENTE GRAVE 50-59 · GRAVE 35-49 · MUY GRAVE < 35. La EPOC usa su propia clasificación (GOLD).",
   [], img=["NM_T1_tabla3_SEPAR.png"])
c2(B2, T, "Hiperinsuflación DINÁMICA en el ejercicio: qué es y qué le pasa a VR, CFR, CVF y FEV1.",
   "La TAQUIPNEA acorta la espiración → el alveolo no se vacía → ↑ VR y CFR y ↓ CVF, pero el FEV1 NO cae (salvo que la espiración dure < 1 s).", [])
c2(B2, T, "Cómo leer el INFORME de una espirometría: qué mirar en cada fila y la prueba broncodilatadora.",
   "1) FVC % del teórico (normal > 80 %) 2) FEV1 % (normal > 80 %) 3) FEV1/FVC en crudo (normal > 0,8; obstrucción < 0,7) 4) FEF 25-75 % (normal > 60 %) 5) Cambio del FEV1 tras broncodilatador: POSITIVA si > 12 %.",
   [], img=["NM_T1_fig4_informe_espirometria.png"],
   pista="En la fila del FEV1/FVC el valor que importa es el primero (el cociente real), no el % del teórico.")
c2(B2, T, "Tabla «Recuerda»: cómo están FEV1, IT, VR, CPT y CV en el patrón OBSTRUCTIVO y en el RESTRICTIVO.",
   "OBSTRUCTIVO: FEV1 ↓↓, IT ↓, VR ↑, CPT ↑, CV ↓. RESTRICTIVO: FEV1 ↓, IT normal o ↑, VR variable, CPT ↓, CV ↓.",
   [], img=["NM_T1_recuerda_patrones.png"])
c2(B2, T, "Las 4 reglas de oro de la espirometría (Recuerda del manual).",
   "1) El VR NO se mide con espirometría (pletismografía o helio). 2) Todo ↑ VR = OBSTRUCTIVA (salvo las restrictivas extraparenquimatosas inspiratorias-espiratorias). 3) Todo IT < 0,7 = OBSTRUCTIVA, SIN excepciones. 4) El FEV1 NO sirve para diagnosticar: solo PRONÓSTICO.",
   [], img=["NM_T1_recuerda_patrones.png"])
c2(B2, T, "Curvas FLUJO-VOLUMEN: cómo es la normal, la obstructiva y la restrictiva.",
   "NORMAL: pico espiratorio (PEF) muy PRECOZ y MAYOR que el inspiratorio (PIF). OBSTRUCTIVA: flujos espiratorios muy BAJOS (PEF < PIF), curva espiratoria CÓNCAVA hacia arriba («excavada») y más estrecha. RESTRICTIVA: ALTURA casi normal pero curva muy ESTRECHA (poco volumen entre CPT y VR).",
   [], img=["NM_T1_fig5_curvas_flujo_volumen.png"],
   pista="ALTURA = flujos; ANCHURA = volúmenes.")
c2(B2, T, "Curvas flujo-volumen de la vía aérea SUPERIOR: estenosis FIJA vs obstrucción variable EXTRATORÁCICA vs INTRATORÁCICA.",
   "FIJA (estenosis traqueal, bocio): meseta en inspiración Y espiración («RECTÁNGULO»), PEF = PIF (MIR 17, 24). Variable EXTRATORÁCICA (parálisis de cuerda vocal): meseta SOLO en la INSPIRACIÓN. Variable INTRATORÁCICA (traqueomalacia): aplanamiento SOLO en la ESPIRACIÓN (con anchura normal).",
   [], img=["NM_T1_fig5_curvas_flujo_volumen.png"],
   mnemo="EXTRA → se cierra al INspirar (la presión de fuera la aplasta); INTRA → se cierra al ESpirar.")
c2(B2, T, "Seguimiento y pronóstico: ¿qué parámetro se usa en obstructivas, restrictivas y restrictivas parenquimatosas?",
   "OBSTRUCTIVAS → FEV1. RESTRICTIVAS → CVF. RESTRICTIVAS PARENQUIMATOSAS (intersticiales) → DLCO.", [], img=["NM_T1_recuerda_resumen_tema.png"])

# ---------- B3
c2(B3, T, "Control de la ventilación: los 4 niveles y qué hace el centro NEUMOTÁXICO.",
   "1) VOLUNTARIO (corteza) 2) TRONCO: núcleos inspiratorio y espiratorio (bulbo) + centros NEUMOTÁXICO y APNÉUSTICO (protuberancia) 3) QUIMIORRECEPTORES arteriales (aórticos y carotídeos) 4) MECANORRECEPTORES pulmonares (reflejo de Hering-Breuer: estiramiento → ↑ FR; edema, TEP).",
   ["Neumotáxico: regula la DURACIÓN de la inspiración; su estímulo → taquipnea; su lesión → respiración APNÉUSTICA (inspiración prolongada)."])
c2(B3, T, "Principal estímulo de la ventilación en el SANO y por qué cambia en el EPOC retenedor de CO2. ¿Qué peligro tiene darle mucho O2?",
   "Sano: la ACIDEZ del LCR inducida por la HIPERCAPNIA → la PaCO2 es el principal estímulo (quimiorreceptores centrales). Retenedor crónico: el LCR se tampona con bicarbonato → pierde sensibilidad al CO2 (MIR 25, 31) y el estímulo pasa a ser la HIPOXEMIA (quimiorreceptores periféricos) → O2 a ALTO flujo quita el estímulo → ↑ hipercapnia, acidosis e incluso coma.",
   [], trampa="Es FALSO que el efecto estimulante del CO2 se mantenga sin atenuarse en los primeros días: los quimiorreceptores centrales se adaptan.")
c2(B3, T, "Doble vascularización pulmonar: circulación BRONQUIAL vs PULMONAR.",
   "BRONQUIAL: ≈ 1 % del gasto, sale de la AORTA (intercostales → bronquiales), nutre los bronquios y vuelve por las VENAS PULMONARES (parte del SHUNT FISIOLÓGICO); poca importancia funcional (el trasplante funciona sin ella). PULMONAR: en serie con la sistémica, sale del VD y hace el intercambio de gases; la principal.",
   [], pista="Por la doble vascularización, la ISQUEMIA pulmonar es rara.", siglas=[("VD", "ventrículo derecho")])
c2(B3, T, "Circulación pulmonar: presiones normales y cómo asume el aumento de gasto (ejercicio) sin subir la presión.",
   "Circuito de ALTO VOLUMEN y BAJA PRESIÓN: ≈ 25/8 mmHg, PAP media ≈ 14 mmHg (presión baja para evitar el edema). Ante ↑ gasto: DISTENSIÓN capilar + RECLUTAMIENTO de capilares cerrados → apenas sube la presión. El ejercicio ↑ el flujo en TODAS las zonas.",
   [], siglas=[("PAP", "presión arterial pulmonar")])
c2(B3, T, "VASOCONSTRICCIÓN PULMONAR HIPÓXICA: qué es, para qué sirve y qué produce si se cronifica.",
   "Ante hipoxia ALVEOLAR los vasos pulmonares se CONTRAEN (al revés que en la circulación sistémica) (MIR 24, 31; MIR 22, 31) → desvía la sangre a zonas bien ventiladas y conserva la V/Q. Si se CRONIFICA (neumopatías crónicas) → remodelado → HIPERTENSIÓN PULMONAR irreversible (MIR 26, 159).",
   [], trampa="Es FALSO que la hipoxia alveolar DILATE los vasos pulmonares (eso pasa en la circulación sistémica).",
   pista="El principal factor que genera hipertensión pulmonar es la HIPOXEMIA → cor pulmonale.")
c2(B3, T, "ZONAS de perfusión de West (1, 2 y 3): definición y cuáles hay en bipedestación y en decúbito.",
   "ZONA 3: perfusión CONTINUA (P diastólica > P alveolar). ZONA 2: INTERMITENTE (sistólica > alveolar > diastólica). ZONA 1 (patológica): flujo NULO (alveolar > sistólica). De pie: zona 2 en VÉRTICES y 3 en BASES; en DECÚBITO todo zona 3.",
   [], pista="Flujo de los vértices en reposo y de pie = intermitente (zona 2).")

# ---------- B4
c2(B4, T, "DIFUSIÓN: ¿por qué en la insuficiencia respiratoria cae antes la PaO2 que sube la PaCO2? ¿Por qué estas enfermedades dan hipoxemia de ESFUERZO?",
   "El CO2 difunde 20 VECES más que el O2 → primero baja la PaO2 y después sube la PaCO2. En reposo el intercambio ocurre en el 1.er TERCIO del capilar (2/3 de reserva); con la difusión alterada se gasta toda la reserva → NORMOXEMIA en reposo e HIPOXEMIA con el EJERCICIO.", [])
c2(B4, T, "DLCO: de qué depende y cuál es la causa más frecuente de que esté BAJA.",
   "Depende de 1) SUPERFICIE y GROSOR de la membrana 2) relación V/Q 3) Hb y VOLUMEN de sangre capilar (el CO tiene 220 veces más afinidad por la Hb que el O2). Causa más frecuente de ↓: pérdida de SUPERFICIE = ENFISEMA (MIR); después el engrosamiento (intersticiales).", [])
c2(B4, T, "DLCO DESCENDIDA vs DLCO AUMENTADA: causas (MIR 18, 145).",
   "↓: ENFISEMA, INTERSTICIALES, TEP, HIPERTENSIÓN PULMONAR, EDEMA pulmonar y ANEMIA (falso descenso). ↑: HEMORRAGIA ALVEOLAR (Wegener, PAN microscópica, LES, Goodpasture, hemosiderosis), POLIGLOBULIA (falso aumento), IC INICIAL, EMBARAZO y ASMA.",
   ["IC: al principio ↑ (más sangre en los capilares); más tarde ↓ (edema)."],
   img=["NM_T1_tabla4_DLCO.png"], mnemo="DLCO ↑ = «hay MÁS sangre que capte CO»: hemorragia, poliglobulia, IC inicial, embarazo… y el asma.",
   siglas=[("PAN / LES", "poliangeítis microscópica / lupus eritematoso sistémico")])
c2(B4, T, "Relación V/Q: unidad de ESPACIO MUERTO vs unidad de SHUNT vs unidad SILENTE.",
   "ESPACIO MUERTO: ventilada NO perfundida → V/Q → INFINITO; la poca sangre sale con PO2 y PCO2 como el AIRE inspirado (MIR). SHUNT: perfundida NO ventilada → V/Q → 0; la sangre sale como SANGRE VENOSA. SILENTE: ni ventilada ni perfundida.", [])
c2(B4, T, "V/Q en bipedestación: ¿dónde es mayor la ventilación, la perfusión y el cociente V/Q? ¿De dónde sale mejor oxigenada la sangre?",
   "Ventilación y perfusión son MAYORES en las BASES, pero la perfusión aumenta más → V/Q < 1 en BASES, ≈ 1 en la zona media y > 1 en VÉRTICES. La sangre de los VÉRTICES sale MEJOR oxigenada (MIR 21, 30).",
   [], trampa="Es FALSO que la ventilación sea mayor en los vértices: es mayor en las bases (lo mayor en los vértices es el COCIENTE V/Q).")

# ---------- B5
c2(B5, T, "Gradiente alveoloarterial D(A-a)O2: valor normal, fórmula simplificada y qué significa normal vs aumentado.",
   "Normal < 15 mmHg en jóvenes (ancianos hasta > 25; > 30 siempre patológico). Fórmula a nivel del mar: D(A-a)O2 = 150 − (PaCO2 × 1,25) − PaO2 (MIR). NORMAL = PULMÓN NORMAL; AUMENTADO = PULMÓN DAÑADO (ventilación, perfusión o difusión).",
   ["PAO2 = FiO2 × (Pb − PH2O) − PaCO2/R = 0,21 × (760 − 47) − PaCO2/0,8."],
   pista="Mejor indicador del INTERCAMBIO pulmonar de gases = D(A-a)O2.", siglas=[("PAO2", "presión ALVEOLAR de O2 (siempre mayor que la arterial)"), ("R", "cociente respiratorio (0,8)"), ("Pb", "presión barométrica (760 mmHg)")])
c2(B5, T, "Gasometría: definiciones de HIPOXEMIA, HIPERCAPNIA, insuficiencia respiratoria PARCIAL y GLOBAL (con FiO2 0,21).",
   "HIPOXEMIA: PaO2 < 80. HIPERCAPNIA: PaCO2 > 45. INSUFICIENCIA RESPIRATORIA PARCIAL (hipoxémica): PaO2 < 60. GLOBAL: PaO2 < 60 Y PaCO2 > 45 (MIR 22, 132).",
   ["ACIDOSIS respiratoria: pH < 7,35 con PCO2 > 45. ALCALOSIS respiratoria: pH > 7,45 con PCO2 < 35 (MIR 14, 137)."],
   img=["NM_T1_tabla6_gasometria_normal.png"])
c2(B5, T, "Valores NORMALES de la gasometría arterial y cómo sospechar que la muestra es VENOSA.",
   "pH 7,35-7,45 · HCO3 22-28 mEq/l · PCO2 35-45 mmHg · PO2 > 80 mmHg. Paciente ASINTOMÁTICO con PO2 ≤ 40 y/o PCO2 ≥ 46 → probablemente sangre VENOSA (MIR).",
   [], img=["NM_T1_tabla6_gasometria_normal.png"])
c2(B5, T, "PaFi (PaO2/FiO2): valor normal y uso en el SDRA.",
   "Normal 400-500; < 300 = intercambio alterado. SDRA (Berlín): < 300 leve, < 200 moderado, < 100 grave.", [])
c2(B5, T, "Contenido arterial de O2: fórmula, cuánto O2 va disuelto y cuál es el mejor parámetro de OXIGENACIÓN y de TRANSPORTE.",
   "Contenido = (0,0031 × PaO2) + (1,34 × Hb × SaO2). Solo el 1-2 % va DISUELTO; el resto unido a la Hb (1 g de Hb lleva 1,34 ml de O2). Mejor indicador de OXIGENACIÓN = CONTENIDO arterial de O2; de TRANSPORTE = SaO2; de VENTILACIÓN = PaCO2.",
   [], img=["NM_T1_recuerda_resumen_tema.png"])
c2(B5, T, "Transporte de CO2: en qué formas va en la sangre.",
   "≈ 70 % como BICARBONATO, 20-30 % como CARBAMINOHEMOGLOBINA y ≈ 7 % DISUELTO.", [])
c2(B5, T, "Curva de disociación de la Hb: qué la desplaza a la DERECHA (y qué significa) y qué a la IZQUIERDA. P50 normal.",
   "DERECHA = ↓ afinidad = MÁS O2 a los tejidos: ACIDOSIS (↑ H+), ↑ TEMPERATURA (MIR 20, 43), ↑ 2,3-DPG y ↑ PaCO2 (MIR). IZQUIERDA: ↑ pH, ↓ PaCO2, ↓ DPG y ↓ temperatura. P50 (PaO2 con Hb al 50 %) ≈ 27 mmHg.",
   [], img=["NM_T1_fig6_curva_Hb.png"], mnemo="Derecha = tejido que TRABAJA: caliente, ácido, con CO2 y DPG → suelta O2.")
c2(B5, T, "Efecto BOHR vs efecto HALDANE.",
   "BOHR: el CO2 y los H+ BAJAN la afinidad de la Hb por el O2 → en los TEJIDOS se libera más O2. HALDANE: al unirse el O2 a la Hb baja su afinidad por el CO2 → en los PULMONES se libera más CO2.",
   [], img=["NM_T1_recuerda_Bohr_Haldane.png"], mnemo="Bohr en el Bíceps (tejido suelta O2); Haldane en el Hálito (pulmón suelta CO2).")
c2(B5, T, "2,3-DPG: cuándo aumenta, por qué apenas cambia la saturación en el pulmón y qué pasa con la Hb FETAL (MIR 21, 27).",
   "Aumenta en HIPOXIA, ANEMIA y ALTURA → curva a la derecha → más O2 a los tejidos. En el pulmón la PO2 es tan alta que la curva está en la MESETA → casi no cambia la saturación. La Hb FETAL tiene MENOR afinidad por el DPG → capta O2 de la Hb materna.",
   [], trampa="Es FALSO que la Hb fetal tenga MAYOR afinidad por el 2,3-DPG que la HbA.")
c2(B5, T, "Objetivos de la OXIGENOTERAPIA y qué hacer si no se alcanzan.",
   "PaO2 > 60 mmHg y SaO2 ≥ 90 %. Si con flujos bajos no sube → aumentar O2 VIGILANDO la PaCO2 y el nivel de CONCIENCIA (MIR); si no responde → VENTILACIÓN MECÁNICA (pH normal y PaO2 > 60).", [])
c2(B5, T, "Saturación VENOSA de O2 (mixta y central): dónde se mide y qué significa que baje.",
   "SvO2 en la arteria PULMONAR; SvcO2 en la AURÍCULA derecha. Reflejan el balance APORTE/CONSUMO de O2: si BAJAN → menos aporte y/o más demanda tisular.", [])

# ---------- B6
c2(B6, T, "Los 4 tipos de HIPOXIA (no toda hipoxia es hipoxemia).",
   "HIPOXÉMICA: llega poco O2 a la sangre (↓ PaO2). ANÉMICA: poca Hb o Hb que no transporta (CO, metahemoglobina). CIRCULATORIA: poco flujo (isquemia). CITOTÓXICA: la célula no usa el O2 (CIANURO, enfermedades mitocondriales).", [])
c2(B6, T, "Los 5 mecanismos de HIPOXEMIA: PaCO2, gradiente, respuesta al O2 e hipoxemia en reposo (tabla 5).",
   "HIPOXIA AMBIENTAL: PaCO2 N, gradiente N, corrige con O2. HIPOVENTILACIÓN aislada: PaCO2 ↑, gradiente N, corrige. SHUNT: PaCO2 N/↓, gradiente ↑, NO corrige con O2. V/Q: PaCO2 N/↓, gradiente ↑, corrige. DIFUSIÓN: gradiente ↑, corrige, y NO hay hipoxemia en REPOSO (solo con esfuerzo).",
   [], img=["NM_T1_tabla5_mecanismos_hipoxemia.png"])
c2(B6, T, "Causa MÁS FRECUENTE de hipoxemia y ejemplos (MIR 24, 126).",
   "DISCORDANCIA V/Q: EPOC, asma, TEP, enfermedades alveolares, infecciones respiratorias, IC leve. Corrige con O2 y da hipoxemia de reposo.", [])
c2(B6, T, "HIPOVENTILACIÓN: ¿qué dato la delata? Hipoventilación EXTRAPULMONAR vs PULMONAR (gradiente).",
   "PaCO2 AUMENTADA (MIR 11, 57). Con gradiente NORMAL = EXTRAPULMONAR (depresores del SNC, NEUROMUSCULARES) (MIR 17, 150). Con gradiente AUMENTADO = pulmón dañado (neumonía con fatiga muscular, EPOC con hipoventilación) (MIR 15, 62). Excepción: la OBESIDAD puede subir el gradiente en las bases.",
   [], det="PaO2 baja + PaCO2 alta + gradiente < 15 = hipoventilación extrapulmonar → enfermedad neuromuscular o sedantes.",
   siglas=[("SNC", "sistema nervioso central")])
c2(B6, T, "EFECTO SHUNT: definición clínica, por qué no corrige con O2, causas y si se da O2 igualmente.",
   "Hipoxemia REFRACTARIA al O2 a alto flujo (MIR 16, 121): alveolos PERFUNDIDOS pero NO VENTILADOS (V/Q → 0) → la sangre pasa sin oxigenarse; gradiente ↑. Causas: ocupación alveolar (EAP, SDRA, NEUMONÍA extensa, CONTUSIÓN pulmonar —MIR 20, 128—), ATELECTASIA, cortocircuitos (CIRROSIS, RENDU-OSLER, cardiopatías cianógenas). Se da O2 igualmente mientras se resuelve la causa.",
   [], img=["NM_T1_mnemo_CREAN_shunt.png"],
   mnemo="Las que «CREAN Shunt»: Cirrosis, Cardiopatías congénitas, Rendu-Osler, Edema agudo de pulmón, Atelectasia, Neumonía extensa, SDRA.",
   siglas=[("EAP", "edema agudo de pulmón")])
c2(B6, T, "⭐ ALGORITMO diagnóstico de la HIPOXEMIA paso a paso.",
   "1) Mira la PaCO2. ↑ → HIPOVENTILACIÓN → gradiente: normal = EXTRAPULMONAR; ↑ = además patología PARENQUIMATOSA. 2) PaCO2 normal o ↓ → gradiente: normal (< 15) = HIPOXIA AMBIENTAL; ↑ → ¿responde al O2? NO = EFECTO SHUNT; SÍ = alteración V/Q (hipoxemia en reposo) o DIFUSIÓN (solo con esfuerzo) (MIR 16, 123).",
   [], img=["NM_T1_fig7_algoritmo_hipoxemia.png"],
   pista="Para distinguir SHUNT de V/Q: la RESPUESTA al oxígeno (MIR).")
c2(B6, T, "Mecanismos de compensación de la hipoxemia: INMEDIATOS y a MEDIO PLAZO.",
   "INMEDIATOS: TAQUIPNEA, TAQUICARDIA, VASODILATACIÓN periférica y VASOCONSTRICCIÓN pulmonar. MEDIO PLAZO: ↑ ERITROPOYESIS y ↑ eliminación renal de BICARBONATO (compensa la alcalosis por hiperventilación).", [])
c2(B6, T, "Síntomas de la hipoxemia AGUDA y CRÓNICA. ¿Cuándo aparece la cianosis? ¿Qué es la encefalopatía hipercápnica?",
   "AGUDA: nerviosismo → euforia → somnolencia, torpeza, náuseas; CIANOSIS central si Hb reducida > 5 g/dl (dato de GRAVEDAD). Con HIPERCAPNIA: bradipsiquia, bradilalia, somnolencia y FLAPPING → coma. CRÓNICA: lo mismo más larvado + debilidad, osteopenia, caquexia, anemia; y por compensación: HIPERVISCOSIDAD (poliglobulia), CEFALEA, HIPERTENSIÓN PULMONAR y COR PULMONALE, arritmias auriculares.", [])

# ---------- B7
c2(B7, T, "Intoxicación por HUMO: ¿qué 2 gases hay que sospechar siempre y de qué combustiones sale cada uno?",
   "MONÓXIDO DE CARBONO: combustión INCOMPLETA de compuestos con CARBONO (carbón, madera, gasolina…). CIANURO: combustión de compuestos NITROGENADOS naturales (madera, papel, lana, seda) o SINTÉTICOS (POLIURETANO, poliamida, resinas, PLÁSTICOS) (MIR 20, 173). Suelen COEXISTIR.",
   [], img=["NM_T1_recuerda_CO_CN.png"])
c2(B7, T, "Intoxicación por CO: fuentes más habituales en España y datos epidemiológicos (MIR 24, 186).",
   "Gas INCOLORO e INODORO. En España, la fuente más habitual son los GASES (propano, butano) por su uso en calefacción y cocina. Causa más frecuente: ACCIDENTAL (combustión parcial), luego incendios y escapes de coches. El SUICIDIO es raro, pero es la 2.ª causa y la de MÁS MORTALIDAD. Es ENFERMEDAD PROFESIONAL (calderas, motores…).",
   [], trampa="El olor a ALMENDRAS AMARGAS es del CIANURO, no del CO (el CO no huele).")
c2(B7, T, "Intoxicación por CO: cómo están la PaO2, la SaO2 por pulsioximetría y la SaO2 real. ¿Cómo se diagnostica?",
   "PaO2 NORMAL (el pulmón intercambia bien) (MIR 15, 211). La PULSIOXIMETRÍA da una SaO2 FALSAMENTE NORMAL (confunde carboxiHb con oxiHb) y el gasómetro simple también la calcula normal. La SaO2 REAL (CO-oximetría) está BAJA. Diagnóstico: gasometría arterial con CO-OXIMETRÍA: carboxiHb > 5 % = intoxicación.",
   ["Si es grave puede dar ACIDOSIS LÁCTICA (menos intensa que la del cianuro)."])
c2(B7, T, "Tratamiento de la intoxicación por CO.",
   "O2 a ALTO FLUJO, sea cual sea la pulsioximetría (acelera la eliminación del CO); en casos graves, intubación con FiO2 100 %. La cámara HIPERBÁRICA es controvertida (poca evidencia y rara vez disponible).", [])
c2(B7, T, "Intoxicación por CIANURO: mecanismo, dato analítico clave y tratamiento.",
   "Bloquea el CITOCROMO mitocondrial → hipoxia CITOTÓXICA → metabolismo anaerobio → ACIDOSIS LÁCTICA INTENSA. Ante humo + lactato alto: tratar ya. Tratamiento: HIDROXICOBALAMINA i.v. (se convierte en cianocobalamina, no tóxica) + O2 a alto flujo (MIR 23, 199; MIR 20, 173; MIR 19, 225).",
   [], img=["NM_T1_recuerda_CO_CN.png"], det="Víctima de incendio con PLÁSTICOS/POLIURETANO + lactato MUY alto + inestable = cianuro → hidroxicobalamina.",
   recuerda="Ambas dan lactacidosis, pero el lactato es mucho MÁS ALTO cuando predomina el cianuro.")
c2(B7, T, "METAHEMOGLOBINEMIA: qué es, causas y la discordancia típica en la saturación.",
   "Hierro de la Hb oxidado de FERROSO (Fe2+) a FÉRRICO (Fe3+) → no libera O2. Congénita (déficit de citocromo b5 reductasa, Hb M) o, más a menudo, ADQUIRIDA: NITRATOS/nitritos (poppers, caldos de verdura en lactantes), anestésicos locales (BENZOCAÍNA, PRILOCAÍNA), DAPSONA. Clínica: CIANOSIS central que NO corrige con O2, con pulsioximetría ~85 % y PaO2 NORMAL.", [])
c2(B7, T, "Metahemoglobinemia: gravedad según el %, diagnóstico y tratamiento.",
   "10-20 % síntomas leves; 20-50 % disnea, cefalea, confusión; > 50 % arritmias, convulsiones, muerte. Diagnóstico: CO-OXIMETRÍA (> 1-2 % patológico). Tratamiento: AZUL DE METILENO i.v. si hay síntomas o niveles altos; leves → retirar el agente + O2; refractarios: ácido ascórbico o exanguinotransfusión.", [])

# ---------- Casos del Libro Gordo (formato vertical)
CA = R + "B8 Casos MIR"
case(CA, T + " caso", "Caso (MIR 2026 #159, reescrita) · Bronquítico crónico fumador con HIPERTENSIÓN PULMONAR crónica secundaria. ¿Mecanismo principal?",
     ["A) Microtromboembolismo crónico múltiple", "B) Remodelado vascular por disfunción endotelial primaria", "C) VASOCONSTRICCIÓN HIPÓXICA crónica", "D) Disfunción ventricular izquierda retrógrada"],
     "C) VASOCONSTRICCIÓN HIPÓXICA crónica.",
     ["La hipoxia alveolar contrae los vasos pulmonares; mantenida, remodela la pared → hipertensión pulmonar irreversible y cor pulmonale."])
case(CA, T + " caso", "Caso (MIR 2025 #31, reescrita) · Control químico de la respiración: señala la INCORRECTA.",
     ["A) Los quimiorreceptores carotídeos y aórticos detectan sobre todo cambios de PO2", "B) Reciben un flujo arterial muy alto (siempre «ven» sangre arterial)", "C) Los centrales detectan sobre todo H+ (de CO2 + H2O)", "D) El efecto estimulante del CO2 se mantiene SIN atenuarse en los primeros días"],
     "D) Falsa: con CO2 alto mantenido, los quimiorreceptores centrales se ADAPTAN y la respuesta ventilatoria disminuye.",
     ["Por eso el EPOC retenedor depende del estímulo hipóxico y el O2 a alto flujo puede empeorar su hipercapnia."])
case(CA, T + " caso", "Caso (MIR 2024 #31, reescrita) · Joven sano de pie: flujo sanguíneo pulmonar. Señala la INCORRECTA.",
     ["A) En reposo el flujo de los vértices es intermitente", "B) El ejercicio aumenta el flujo en todas las regiones", "C) El aumento del gasto en el ejercicio no sube mucho la presión pulmonar", "D) Una caída del O2 alveolar DILATA los vasos adyacentes"],
     "D) Falsa: la hipoxia alveolar produce VASOCONSTRICCIÓN pulmonar.",
     ["A: vértices = zona 2 (flujo intermitente). B y C: reclutamiento y distensión capilar."])
case(CA, T + " caso", "Caso (MIR 2024 #126, reescrita) · ¿Causa más frecuente de hipoxemia?",
     ["A) Hipoventilación alveolar", "B) Trastorno de la difusión", "C) Cortocircuito intrapulmonar D→I", "D) Desequilibrio VENTILACIÓN-PERFUSIÓN"],
     "D) Desequilibrio V/Q (pregunta repetida textualmente).", ["Mecanismo de la hipoxemia del broncoespasmo, las infecciones, la IC leve y los TEP no masivos."])
case(CA, T + " caso", "Caso (MIR 2024 #186, reescrita) · Intoxicación por CO: ¿qué es CIERTO?",
     ["A) La causa suicida es excepcional", "B) No es enfermedad profesional", "C) El CO es incoloro pero huele a almendras amargas", "D) Una fuente habitual es la mala combustión de GASES licuados (propano, butano)"],
     "D) Los gases licuados son la fuente más habitual en España (calefacción y cocina).",
     ["A: el suicidio es la 2.ª causa y la más mortal. B: sí es enfermedad profesional. C: el CO es incoloro e INODORO (las almendras amargas son del cianuro)."])
case(CA, T + " caso", "Caso (MIR 2023 #29, reescrita) · Presiones en la respiración del sano: señala la INCORRECTA.",
     ["A) El drenaje linfático mantiene una ligera presión pleural negativa", "B) En la inspiración la presión pleural se hace más negativa", "C) En la ESPIRACIÓN la presión ALVEOLAR BAJA por debajo de la atmosférica", "D) La presión transpulmonar tiende a colapsar los pulmones en el ciclo completo"],
     "C) Falsa: en la espiración la presión alveolar SUPERA a la atmosférica (por eso sale el aire); bajar de la atmosférica ocurre en la INSPIRACIÓN.", [])
case(CA, T + " caso", "Caso (MIR 2023 #199, reescrita) · Mujer de 65 años rescatada del incendio de un almacén de ENVASES DE PLÁSTICO: cefalea, náuseas, vómitos y somnolencia. ¿Sospecha y tratamiento inicial?",
     ["A) Cloro: nebulización con bicarbonato", "B) Vapores nitrosos: soporte", "C) CO + CIANURO: soporte, O2 al 100 % e HIDROXICOBALAMINA 5 g i.v. en 10 min", "D) Absorción cutánea: limpieza y atropina"],
     "C) Intoxicación por CO y CIANURO → O2 al 100 % + HIDROXICOBALAMINA.",
     ["Plástico = nitrogenados → cianuro; cefalea, náuseas y somnolencia = daño neurotóxico del CO. Se tratan juntos."])
case(CA, T + " caso", "Caso (MIR 2022 #31, reescrita) · Sujeto sano de pie: volumen y flujo pulmonar. Señala la FALSA.",
     ["A) En la espiración forzada puede pasar sangre de la circulación pulmonar a la sistémica", "B) Si baja el O2 alveolar, los vasos adyacentes se DILATAN", "C) El ejercicio aumenta el flujo en todas las zonas", "D) El aumento del gasto se asume sin gran aumento de la presión pulmonar"],
     "B) Falsa: la hipoxia alveolar produce VASOCONSTRICCIÓN pulmonar.", ["Segunda vez que cae casi igual (2022 y 2024): vasoconstricción pulmonar hipóxica."])
case(CA, T + " caso", "Caso (MIR 2022 #132, reescrita) · EPOC de 75 años con disnea y bajo nivel de conciencia. Gasometría basal: pH 7,25; pO2 45; pCO2 70; HCO3 26. ¿Qué presenta?",
     ["A) Insuficiencia respiratoria GLOBAL con acidosis RESPIRATORIA", "B) Global con acidosis metabólica", "C) Parcial con acidosis metabólica", "D) Parcial con alcalosis respiratoria"],
     "A) Insuficiencia respiratoria GLOBAL con acidosis RESPIRATORIA.",
     ["Paso a paso: pO2 45 (< 60 = insuficiencia) + pCO2 70 (> 45) = GLOBAL. pH 7,25 = acidosis; con pCO2 alta y HCO3 normal = RESPIRATORIA (aguda, sin compensar).",
      "Valores normales: pH 7,35-7,45 · pO2 > 80 · pCO2 35-45 · HCO3 22-28."])
case(CA, T + " caso", "Caso (MIR 2021 #27, reescrita) · Sobre el 2,3-BPG (DPG), señala la FALSA.",
     ["A) Aumenta en hipoxia, anemia grave y altura", "B) Apenas influye en la oxigenación de la Hb en los capilares pulmonares", "C) Añadirlo a la sangre almacenada es ineficaz", "D) La Hb FETAL tiene MAYOR afinidad por el 2,3-BPG que la HbA"],
     "D) Falsa: la Hb fetal tiene MENOR afinidad por el DPG → por eso capta O2 de la Hb materna.", [])
case(CA, T + " caso", "Caso (MIR 2021 #30, reescrita) · Persona sana de pie, cociente V/Q: señala la INCORRECTA.",
     ["A) La VENTILACIÓN alveolar es MAYOR en las zonas SUPERIORES", "B) El flujo capilar es menor arriba", "C) En las bases la ventilación es algo menor que el flujo", "D) Arriba la ventilación es mayor que el flujo"],
     "A) Falsa: ventilación y perfusión son MAYORES en las BASES; lo que es mayor en los vértices es el COCIENTE V/Q.", ["V/Q < 1 en bases, ≈ 1 en la zona media, > 1 en vértices."])
case(CA, T + " caso", "Caso (MIR 2020 #43, reescrita) · ¿Qué factor AUMENTA el O2 que libera la Hb?",
     ["A) Disminución de los H+", "B) Disminución del CO2", "C) AUMENTO de la TEMPERATURA", "D) Disminución del 2,3-BPG"],
     "C) Aumento de la temperatura (desplaza la curva a la derecha).", ["Derecha: ↑ H+ (acidosis), ↑ CO2, ↑ DPG, ↑ temperatura. Las demás opciones la llevan a la izquierda."],
     fimg=["NM_T1_fig6_curva_Hb.png"])
case(CA, T + " caso", "Caso (MIR 2020 #128, reescrita) · Varón de 35 años con traumatismo torácico grave y fracturas costales; mejora al principio con O2 y analgesia, pero luego hace HIPOXEMIA GRAVE. ¿Causa más probable?",
     ["A) Inestabilidad de la pared", "B) Infección por aspiración", "C) Alteración del intercambio por CONTUSIÓN PULMONAR", "D) Hipovolemia postraumática"],
     "C) CONTUSIÓN PULMONAR (efecto shunt de inicio gradual).",
     ["Paso a paso: al principio respondía al O2 y después deja de responder → aparece EFECTO SHUNT → ocupación alveolar por la contusión. El tórax inestable y la hipovolemia no dan shunt; la aspiración no tiene datos que la apoyen."])
case(CA, T + " caso", "Caso (MIR 2020 #173, reescrita) · Incendio en nave cerrada con espumas de POLIURETANO: torpeza mental creciente, cefalea y disnea intensa; pulsioximetría 92 % y LACTATO 8 mEq/l. ¿Tratamiento específico?",
     ["A) O2 con Venturi al 50 %", "B) HIDROXICOBALAMINA i.v.", "C) Cámara hiperbárica", "D) Suero salino a 21 ml/h"],
     "B) HIDROXICOBALAMINA i.v. (cianuro).",
     ["Poliuretano (nitrogenado) + lactato muy alto (normal < 2) = cianuro. La pulsioximetría «normal» no descarta el CO (confunde carboxiHb con oxiHb): O2 a alto flujo también."])
case(CA, T + " caso", "Caso (MIR 2019 #48, reescrita) · Intercambio gaseoso: ¿cuál es FALSO?",
     ["A) Con espacio muerto aumentado, la PCO2 al final de la espiración es SIEMPRE MAYOR que la alveolar", "B) Espacio muerto fisiológico / volumen corriente ≈ 1/3", "C) La PAO2 debe ser siempre mayor que la PaO2", "D) Oxi-, meta- y carboxiHb nunca suman más del 100 %"],
     "A) Falso: el aire del espacio muerto casi no tiene CO2 y DILUYE el alveolar → la PCO2 espirada es MENOR (más cuanto más espacio muerto).", [])
case(CA, T + " caso", "Caso (MIR 2019 #225, reescrita) · Varón de 40 años rescatado de un incendio con mucho humo: hollín en la piel y fosas nasales, ESTUPOROSO e INESTABLE, acidosis metabólica con LACTATO MUY ALTO. ¿Qué haces?",
     ["A) O2 a alto flujo + bicarbonato i.v.", "B) O2 a alto flujo + HIDROXICOBALAMINA", "C) O2 a alto flujo + tiamina", "D) O2 a alto flujo + naloxona"],
     "B) O2 a alto flujo + HIDROXICOBALAMINA (cianuro).",
     ["La inestabilidad con lactato extremo apunta al cianuro. El bicarbonato no trata la causa (solo en pH < 7,20 o HCO3 < 6)."])
case(CA, T + " caso", "Caso (MIR 2018 #145, reescrita) · Mujer de 51 años con disnea de esfuerzo de meses; analítica normal. FEV1/FVC > 0,7, FVC 85 % y TLC 83 %, pero DLCO 40 %. ¿Qué piensas?",
     ["A) Trastorno de la caja torácica o neuromuscular", "B) Enfisema", "C) ENFERMEDAD VASCULAR PULMONAR", "D) Asma"],
     "C) Enfermedad VASCULAR pulmonar (p. ej., hipertensión pulmonar).",
     ["Paso a paso: IT > 0,7 = no obstructiva (fuera enfisema y asma); TLC 83 % = no restrictiva (fuera caja torácica); DLCO ↓ aislada con espirometría normal → vasculares pulmonares (o intersticial incipiente)."],
     siglas=[("TLC", "capacidad pulmonar total (= CPT)")])
case(CA, T + " caso", "Caso (MIR 2017 #24, reescrita) · Mujer de 35 años «asmática» que empeora pese a formoterol. FVC 103 %, FEV1 77 %, FEV1/FVC 65 %, broncodilatador NEGATIVO; la curva flujo-volumen muestra MESETA en inspiración Y espiración (PEF = PIF). ¿Primera prueba?",
     ["A) Pletismografía", "B) BRONCOFIBROSCOPIA", "C) Metacolina o histamina", "D) Provocación con ejercicio"],
     "B) BRONCOFIBROSCOPIA: la curva en «rectángulo» es una ESTENOSIS FIJA de la vía aérea superior (p. ej., traqueal postintubación).",
     ["A: CVF 103 % descarta restricción. C y D: buscan hiperreactividad (mismo objetivo las dos) y no tienen sentido con obstrucción fija demostrada."],
     fimg=["NM_T1_fig5_curvas_flujo_volumen.png"])
case(CA, T + " caso", "Caso (MIR 2017 #150, reescrita) · Paciente con disnea: PaO2 54, PaCO2 65 y gradiente A-a de 14. ¿Diagnóstico más probable?",
     ["A) EPOC", "B) Fibrosis pulmonar", "C) TEP", "D) ENFERMEDAD NEUROMUSCULAR"],
     "D) Enfermedad NEUROMUSCULAR (hipoventilación extrapulmonar).",
     ["Paso a paso: PaO2 < 60 y PaCO2 > 45 = insuficiencia GLOBAL por HIPOVENTILACIÓN; gradiente 14 (< 15, normal) = pulmón SANO → causa EXTRAPULMONAR. EPOC, fibrosis y TEP darían gradiente aumentado."],
     pista="Hipercapnia + gradiente normal = el problema NO está en el pulmón.")
c2(CA, T + " sorpresa", "🎁 Sorpresa (MIR 2019, anulada; reescrita) · Mujer con espirometría: FVC 50 % y FEV1 49 % con FEV1/FVC 0,80 (sin cambio tras broncodilatador). ¿Qué patrón es y qué causa sería la MENOS compatible?<br>A) Obesidad<br>B) Cifoescoliosis<br>C) Enfermedad neuromuscular<br>D) Bronquiectasias",
   "Patrón RESTRICTIVO (FEV1 y FVC bajan a la par con IT conservado) → lo MENOS compatible: D) BRONQUIECTASIAS (suelen ser obstructivas).",
   ["Se anuló porque, con su talla y peso (IMC 26), la paciente no era obesa mórbida."])

save('cards_nmt1.json')
print(len(cards))
