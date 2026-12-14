# -*- coding: utf-8 -*-
# Tarjetas que te debo · GC T31 Patología mamaria (Top 01) · B1-B5 (estudiado 18-19 nov; deudas/GC_T31_mama.md).
# Lo ya cubierto por el repaso de esquemas de hoy (gc31x.py: IHQ, MUCho, TNM, estadios, algoritmo, Saint-Gallen, hormonoterapia, triple negativo, BRCA AD, Tabla 3) NO se repite aquí.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"MFQ":"mastopatía fibroquística","RE":"receptores de estrógenos","RP":"receptores de progesterona","RH":"receptores hormonales",
 "HER2":"receptor 2 del factor de crecimiento epidérmico humano","BAG":"biopsia con aguja gruesa","BAV":"biopsia asistida por vacío","PAAF":"punción-aspiración con aguja fina",
 "RM":"resonancia magnética","TAC":"tomografía axial computarizada","PET-TAC":"tomografía por emisión de positrones con TAC","BI-RADS":"Breast Imaging Reporting and Data System",
 "CDIS":"carcinoma ductal in situ","CLIS":"carcinoma lobulillar in situ","BSGC":"biopsia selectiva del ganglio centinela","TAD":"disección axilar dirigida",
 "QT":"quimioterapia","RT":"radioterapia","IA":"inhibidores de la aromatasa","IPA":"irradiación parcial acelerada de la mama","SERM":"modulador selectivo de los receptores de estrógenos",
 "OSNA":"amplificación de ácido nucleico en un paso (estudio del ganglio)","CK19":"citoqueratina 19","LH-RH":"hormona liberadora de LH","CDK4/6":"cinasas dependientes de ciclinas 4 y 6","PD-L1":"ligando 1 de muerte programada"})
G = "MIR::Ginecologia::(Top 01) T31 Patologia mamaria::"
M = "GC_T31_"
# ---------- B1 ----------
D = G+"B1 Patologia benigna e inflamatoria"; T = "GC_T31 B1"
c2(D, T, "Galactorrea y telorrea: definición, qué orientan el número de orificios y el aspecto de la secreción.",
   "GALACTORREA: secreción LECHOSA, BILATERAL y PLURIORIFICIAL fuera de gestación y puerperio → tratar la causa (prolactinoma, hipotiroidismo) o retirar el fármaco · TELORREA: UNIORIFICIAL/unilateral → ectasia ductal, PAPILOMA INTRADUCTAL, quiste, carcinoma ductal · SANGUINOLENTA → CÁNCER, PAPILOMATOSIS y PAPILOMA INTRADUCTAL (MIR 12, 148) · purulenta → infección · lechosa → mastopatía o funcional.",
   ["Bilateral: fármacos, funcional o fisiológica · pluriorificial: afectación extensa (mastopatía)",
    "Papiloma intraductal = causa BENIGNA más frecuente de telorrea sanguinolenta uniorificial",
    "18 nov: bien; recuerda que lo sanguinolento no es solo cáncer"],
   pista="Telorrea sanguinolenta de un solo orificio → papiloma intraductal.")
c2(D, T, "Ectasia ductal: qué es, color de la telorrea, cómo se estudia y tratamiento.",
   "DILATACIÓN de los conductos galactóforos principales · telorrea UNILATERAL VERDOSA, MARRÓN o NEGRA · estudio: MAMOGRAFÍA (descartar cáncer) + GALACTOGRAFÍA + CITOLOGÍA de la secreción · casi siempre SIN TRATAMIENTO; escisión local si mucha clínica, persiste o hay dudas.",
   ["18 nov: color y escisión bien; faltó que lo habitual es no tratar y que antes se hace mamografía"])
c2(D, T, "Ginecomastia: momentos fisiológicos, causa más frecuente de nódulo mamario en el varón joven y causas no fisiológicas.",
   "Fisiológica en 3 momentos: RECIÉN NACIDO, ADOLESCENTE y ANCIANO · ginecomastia PUBERAL = causa más frecuente de nódulo mamario en el varón joven (MIR 16, 168) · fuera de esos periodos: FÁRMACOS y alteraciones HORMONALES.",
   ["Se palpa como nódulo RETROAREOLAR DOLOROSO",
    "18 nov: bien"])
c2(D, T, "Mastitis aguda de la lactancia: gérmenes, clínica, tratamiento y cómo se distingue del carcinoma inflamatorio. ¿Y la mastitis periductal y la enfermedad de Mondor?",
   "Gérmenes: S. AUREUS, S. epidermidis, estreptococos · dolor en un cuadrante + FIEBRE + linfangitis · tratamiento sintomático + ANTIBIÓTICO; DRENAJE si absceso (y seguir vaciando la mama) · el CARCINOMA INFLAMATORIO NO da FIEBRE → biopsia si hay dudas · PERIDUCTAL crónica (no lactantes): ligada al TABACO → dejar de fumar · MONDOR: TROMBOFLEBITIS de venas subcutáneas de la pared torácica tras un TRAUMATISMO → sin tratamiento.",
   ["Mastitis crónica típica de la tuberculosis miliar; diferencial con la mastitis carcinomatosa",
    "18 nov: bien (caso del absceso acertado)"],
   pista="Mama roja + fiebre → mastitis · mama roja SIN fiebre → carcinoma inflamatorio.")
c2(D, T, "Mastopatía fibroquística (MFQ): frecuencia, síntoma principal y sus 3 tipos con porcentaje y riesgo de cáncer.",
   "Enfermedad MÁS FRECUENTE de la mama en PREMENOPÁUSICAS · síntoma: MASTODINIA premenstrual bilateral · NO PROLIFERATIVA 68 % (sin riesgo) · PROLIFERATIVA SIN ATIPIAS 26 % (riesgo leve) · PROLIFERATIVA CON ATIPIAS 4 % (↑ riesgo: hiperplasia ductal o lobulillar ATÍPICA).",
   ["Origen: unidad terminal ductolobulillar (como la mayoría de los carcinomas)",
    "Se «duerme» en el embarazo y la lactancia · tratamiento: casi nunca; progestágenos en la 2.ª fase del ciclo",
    "Así lo preguntó el MIR 2021 #70: lo que NO aumenta el riesgo = MFQ SIN atipias (menopausia tardía, obesidad y alcohol moderado sí) · 18 nov: acertaste dudando"],
   pista="Solo la MFQ CON atipias sube el riesgo de cáncer.")
c2(D, T, "Fibroadenoma: epidemiología, cómo es el nódulo, primera prueba y cuándo se extirpa.",
   "Tumor BENIGNO MÁS FRECUENTE y 1.ª causa de tumor mamario en < 25 AÑOS (15-35) · MÓVIL, bien delimitado, LISO, INDOLORO, cuadrante superoexterno; 20 % bilateral · estrógeno-dependiente: CRECE en GESTACIÓN y LACTANCIA · 1.ª prueba: ECOGRAFÍA (+ punción) · EXPECTANTE si < 30 años y estable · se EXTIRPA si > 30 años, > 2-3 cm o crece rápido (MIR).",
   ["Caso propio 18 nov (acertado): fibroadenoma en < 30 años estable → expectante"],
   pista="Mujer joven + nódulo móvil liso indoloro = fibroadenoma.")
c2(D, T, "Quiste mamario y técnicas de imagen en patología benigna: edad, hallazgos ecográficos, cuándo la ecografía es de elección y cómo son las calcificaciones benignas.",
   "QUISTE: 40-50 AÑOS · liso, redondeado, móvil, indoloro · eco: ANECOGÉNICO, bordes bien definidos, morfología regular y REFUERZO POSTERIOR · ECOGRAFÍA de elección en < 35 AÑOS y EMBARAZO (MIR 20, 65) · calcificaciones BENIGNAS: groseras, dispersas, homogéneas o en «cáscara de huevo» (MIR 11, 167).",
   ["Quístico = anecogénico · sólido = ecogénico; benignos con contornos regulares",
    "PAAF negativa NO excluye malignidad · BAG permite inmunohistoquímica",
    "Así lo preguntó el MIR 2020 #65: nódulo en mujer joven → ecografía · 18 nov: acertada"])
# ---------- B2 ----------
D = G+"B2 Epidemiologia y factores de riesgo"; T = "GC_T31 B2"
c2(D, T, "Cáncer de mama: epidemiología (frecuencia, edad de diagnóstico, tendencia de incidencia y mortalidad) y porcentaje hereditario.",
   "Tumor maligno MÁS FRECUENTE en la mujer · 1.ª causa de muerte por cáncer en la mujer en el MUNDO (en ESPAÑA la 2.ª, tras pulmón) · la mayoría se diagnostica entre 50 y 69 AÑOS (MIR 26, 50) · incidencia en AUMENTO, mortalidad en DESCENSO · hereditario 5-10 % (90-95 % esporádico).",
   ["Así lo preguntó el MIR 2026 #50: cierta = tumor maligno más frecuente y la mayoría entre 50-69 años; falsas: mayoría por BRCA, 1.ª causa de muerte en España, incidencia y mortalidad suben por igual",
    "18 nov: bien"])
c2(D, T, "Factores de riesgo del cáncer de mama: genéticos/familiares, hormonales-reproductivos y otros.",
   "GENÉTICOS: antecedente familiar (sobre todo premenopáusico o bilateral), BRCA1-2, p53, PALB2 (ALTO, como BRCA2), CHEK2 (MODERADO) · HORMONALES («más años de estrógeno»): MENARQUIA PRECOZ, MENOPAUSIA TARDÍA, NULIPARIDAD, 1.er embarazo > 30 AÑOS, TERAPIA HORMONAL sustitutiva · OTROS: IRRADIACIÓN, cáncer previo de ovario, endometrio o colon (LYNCH II), nivel socioeconómico alto, grasas, OBESIDAD, alcohol, KLINEFELTER.",
   ["NO es factor de riesgo: MFQ sin atipias (MIR 2021 #70)",
    "18 nov: bien"],
   mnemo="Hormonales = más años de estrógeno sin interrupción.")
c2(D, T, "Portadora de BRCA1 o BRCA2: riesgos de cáncer y medidas de reducción de riesgo (cirugías, a qué edad, cuánto reducen y alternativa).",
   "Riesgo de mama 60-85 % · ovario BRCA1 40-60 % vs BRCA2 10-20 % (MIR 19, 171) · SALPINGOOFORECTOMÍA BILATERAL al completar el deseo gestacional: 35-40 AÑOS (BRCA1) y 40-45 (BRCA2) → reduce el ovario un 80-90 % y la mortalidad · OFRECER MASTECTOMÍA BILATERAL PROFILÁCTICA o, como alternativa, VIGILANCIA intensiva con RM + mamografía.",
   ["BRCA1 es el más prevalente; ambos autosómicos DOMINANTES",
    "Así lo preguntó el MIR 2019 #171: BRCA2 posmenopáusica → más riesgo de MAMA y OVARIO (no endometrio)",
    "Caso propio 18 nov (acertado): BRCA1 de 38 años con deseo cumplido → salpingooforectomía + ofrecer mastectomía o RM + mamografía"],
   pista="BRCA → mama + ovario · BRCA1 «pega» más al ovario.")
# ---------- B3 ----------
D = G+"B3 Cribado y diagnostico"; T = "GC_T31 B3"
c2(D, T, "Cribado del cáncer de mama: ¿sirve la autoexploración?, prueba, intervalo y edades. ¿Qué es la piel de naranja?",
   "AUTOEXPLORACIÓN: NO reduce la mortalidad · cribado: MAMOGRAFÍA cada 1-2 AÑOS entre 50 y 69 AÑOS (40-49 y 70-74 con menos evidencia) · PIEL DE NARANJA: edema de la piel por BLOQUEO de los LINFÁTICOS SUBDÉRMICOS por las células tumorales.",
   ["Exploración sospechosa: nódulo irregular, bordes imprecisos, consistencia leñosa, poco móvil, signos inflamatorios; adenopatías fijas, duras y homolaterales",
    "18 nov: bien"])
c2(D, T, "Mamografía: 3 signos de malignidad y cuál es el más precoz (con sus características).",
   "1) NÓDULO DENSO, ESPICULADO, contorno irregular (± retracción o edema de piel) · 2) MICROCALCIFICACIONES AGRUPADAS, FINAS e IRREGULARES, > 6 y NO dispersas = SIGNO MÁS PRECOZ (MIR 13, 29) · 3) DESESTRUCTURACIÓN del tejido mamario.",
   ["Imagen: magnificación con múltiples microcalcificaciones finas agrupadas",
    "Proyecciones: craneocaudal y oblicua externa a 60°",
    "18 nov: bien"],
   img=[M+"fig2_microcalcificaciones.png"], mnemo="Espícula, calci, desestructuración.")
c2(D, T, "Ecografía y RM en patología mamaria: cuándo es de elección la eco, qué la hace sospechosa y 4 indicaciones de la RM.",
   "ECOGRAFÍA: de elección en < 35 AÑOS y EMBARAZO (mama densa); sospecha si forma IRREGULAR con PÉRDIDA del ECO POSTERIOR (sombra) · RM: 1) MULTIFOCALIDAD (indicación principal) 2) control de CICATRICES tras conservadora 3) mamas con PRÓTESIS (MIR 12, 146) 4) CRIBADO en MUY ALTO RIESGO (BRCA).",
   ["18 nov: bien"])
c2(D, T, "Diagnóstico histológico del cáncer de mama: técnica si la lesión es palpable y si NO lo es. ¿La PAAF negativa descarta cáncer? ¿Qué son las lesiones B3?",
   "PALPABLE → BAG directa sobre la lesión · NO PALPABLE (p. ej. microcalcificaciones) → BAG guiada por ESTEREOTAXIA (MIR 13, 30) (sens. 91 %, esp. 96 %) · PAAF NEGATIVA NO descarta · B3 = lesiones proliferativas de potencial maligno INCIERTO en la biopsia: B3a (bajo riesgo): PAPILOMA INTRADUCTAL, cicatriz radial, mucocele-like · B3b (alto riesgo): HIPERPLASIA DUCTAL ATÍPICA, neoplasia lobulillar, atipia epitelial plana → biopsia quirúrgica, BAV o seguimiento.",
   ["Arpón o biopsia escisional en quirófano: ya poco usados",
    "18 nov: te faltó la estereotaxia para la no palpable"],
   pista="Microcalcificaciones sin masa → BAG por estereotaxia.")
c2(D, T, "Clasificación BI-RADS: actitud en las categorías 0, 1-2, 3, 4-5 y 6.",
   "0 → no concluyente: OTRA PRUEBA de imagen · 1-2 → normal/benigno: seguir CRIBADO · 3 → probablemente benigno (< 2 %): CONTROL a los 6-12 MESES · 4-5 → sospechoso/muy sospechoso: BIOPSIA (BAG) · 6 → MALIGNIDAD CONFIRMADA por biopsia.",
   ["Así lo preguntó el MIR 2026 #52: BI-RADS 4A en mujer de 40 años → biopsia percutánea con aguja gruesa",
    "Así lo preguntó el MIR 2022 #76: BI-RADS 3 → probablemente benigno, seguimiento a los 6-12 meses",
    "18 nov: bien"],
   mnemo="0 pide más · 1-2 sigue · 3 espera · 4-5 biopsia · 6 ya está biopsiado.")
c2(D, T, "Estudio de extensión del cáncer de mama: pruebas e indicaciones.",
   "PRUEBAS: TAC ABDOMINOPÉLVICO + GAMMAGRAFÍA ÓSEA, o PET-TAC (MIR 24, 5) · SOLO si ALTO RIESGO de diseminación: G3, LOCALMENTE AVANZADO, AXILA POSITIVA, HER2 + y TRIPLE NEGATIVO.",
   ["Caso propio 18 nov (acertado): 34 años, G3 con ganglios positivos → TAC + gammagrafía o PET-TAC",
    "18 nov: faltaron HER2 + y triple negativo en las indicaciones"])
# ---------- B4 ----------
D = G+"B4 Anatomia patologica diseminacion y pronostico"; T = "GC_T31 B4"
c2(D, T, "Carcinoma in situ de mama: forma de presentación y tratamiento del CDIS y del CLIS.",
   "CDIS: ASINTOMÁTICO con MICROCALCIFICACIONES en la mamografía → CIRUGÍA CONSERVADORA + RT según riesgo de recidiva + HORMONOTERAPIA si RH + · CLIS: HALLAZGO CASUAL de biopsia, BILATERAL y MULTICÉNTRICO → BIOPSIA AMPLIA y SEGUIMIENTO (MIR).",
   ["Si tras extirpar un CDIS aparece un foco INFILTRANTE → completar con BSGC antes de decidir la adyuvancia (MIR 2017 #171)",
    "18 nov: faltó en el CDIS la RT según riesgo y la hormonoterapia si RH +"])
c2(D, T, "Carcinoma LOBULILLAR infiltrante: frecuencia, por qué es más agresivo que el ductal y dónde da metástasis inusuales.",
   "2.º tumor maligno (10 %; el ductal 70-80 %) · más AGRESIVO: más MULTIFOCAL, MULTICÉNTRICO y BILATERAL, con tendencia a la diseminación HEMÁTICA · metástasis inusuales: SEROSA PERITONEAL, RETROPERITONEO, tubo digestivo, GENITALES y LEPTOMENINGES (especialmente frecuente) (MIR).",
   ["Ductal en la mamografía: masa mal delimitada con microcalcificaciones agrupadas y desestructuración",
    "18 nov: NO lo respondiste"],
   mnemo="Lobulillar = el que se multiplica y viaja a lugares raros.")
c2(D, T, "Diseminación del cáncer de mama: vía más frecuente, ganglios según el cuadrante, metástasis hemática más frecuente y de qué es 1.ª causa.",
   "LINFÁTICA = la más frecuente (MIR 10, 225) · cuadrante SUPEROEXTERNO → AXILARES homolaterales · cuadrantes INTERNOS → MAMARIA INTERNA · después SUPRACLAVICULARES · hemática: metástasis más frecuentes PULMONARES · 1.ª causa de METÁSTASIS ÓSEAS (pelvis, columna, costillas) y la que más metástasis da en el OJO (visión borrosa).",
   ["Clínica: nódulo como 1.ª manifestación en el 80 %; retracción o eccema del complejo areola-pezón en el 20 %",
    "18 nov: te faltó la relación cuadrante → ganglios"])
c2(D, T, "Cáncer de mama: factor pronóstico más importante, otros factores de mal pronóstico y qué implica sobreexpresar HER2.",
   "Más importante: NÚMERO DE GANGLIOS AFECTOS (MIR) · otros: T > 2 cm, GRADO 3, situación retroareolar, RE NEGATIVOS, EDAD < 35, GESTACIÓN, infiltración cutánea, invasión linfovascular, fijo a costilla/pectoral, multicentricidad, Ki67 alto · HER2: sobreexpresado en el 20-25 % → RESISTENCIA a la HORMONOTERAPIA y BENEFICIO de ANTRACICLINAS (y diana del trastuzumab).",
   ["RE positivos predicen buena respuesta a los antiestrógenos",
    "18 nov: factores bien; faltó lo del HER2"])
case(D, T + " caso", "Caso (TNM, pedido por ti) · Mujer de 52 años con un tumor de 3 cm en la mama derecha y UN ganglio axilar homolateral MÓVIL, sin metástasis a distancia. ¿Estadio?",
     ["A) IIa","B) IIb","C) IIIa","D) IIIb"],
     "B) IIb: 3 cm = T2 · ganglio axilar móvil = N1 · M0 → T2N1 = IIb.",
     ["IIa sería T1N1 o T2N0 · IIIa sería T3N1 o N2 · IIIb sería T4 o N3",
      "18 nov: FALLADA (marcaste IIa)"],
     img=[M+"fig4_estadios.png"], pista="T2N1 = IIb.")
case(D, T + " caso", "Caso (TNM, pedido por ti) · Mujer de 61 años con un tumor de 4 cm y ganglios axilares homolaterales FIJOS entre sí, sin metástasis. ¿TNM y estadio? ¿Y si además tuviera una adenopatía SUPRACLAVICULAR?",
     ["A) T2N1 · IIb; con supraclavicular IIIa","B) T2N2 · IIIa; con supraclavicular (N3c) IIIb","C) T3N2 · IIIb; con supraclavicular IV","D) T2N2 · IIb; con supraclavicular IIIa"],
     "B) 4 cm = T2 · axilares FIJAS = N2 → T2N2 = IIIa · supraclavicular = N3c → IIIb (NO es metástasis a distancia).",
     ["N3: infraclavicular (N3a), mamaria interna + axila (N3b), SUPRACLAVICULAR (N3c)",
      "Regla: todo N3 o T4 = IIIb; N2 con T1-T3 = IIIa",
      "❌ C: 4 cm no es T3 (T3 > 5 cm) y la supraclavicular no es M1"],
     img=[M+"fig4_estadios.png", M+"tabla2_TNM.png"])
# ---------- B5 ----------
D = G+"B5 Tratamiento"; T = "GC_T31 B5"
c2(D, T, "BSGC: qué es, cómo se hace, cuándo se indica y qué se hace si sale positiva o negativa.",
   "Identifica y extirpa el/los GANGLIO(S) que reciben PRIMERO la linfa del tumor (1.ª estación) · se inyecta TECNECIO-99m (± azul de metileno) y se busca con sonda · estudio intraoperatorio (OSNA, CK19, o congelación) · indicada en carcinoma infiltrante con AXILA CLÍNICA Y ECOGRÁFICAMENTE NEGATIVA (también en VARONES) · POSITIVA → LINFADENECTOMÍA axilar (niveles I-II) · NEGATIVA → NO se toca más la axila (MIR 23, 143).",
   ["Adenopatía palpable o en la eco → PAAF; si es positiva, no BSGC",
    "cN1 con respuesta axilar completa tras neoadyuvancia → TAD (marcar el ganglio positivo + centinela)",
    "Así lo preguntó el MIR 2023 #143: si es negativa no se amplía la cirugía axilar (no se indica si hay diseminación o axila clínica +; sí en varones)",
    "19 nov: mezclaste BSGC y linfadenectomía (la BSGC YA es quitar el centinela)"])
c2(D, T, "Las 5 indicaciones de LINFADENECTOMÍA axilar.",
   "1) CARCINOMA INFLAMATORIO · 2) CIRUGÍA AXILAR PREVIA · 3) BSGC POSITIVA o FALLIDA · 4) axila clínicamente positiva en estadios avanzados (N2-3) · 5) PERSISTENCIA de afectación axilar tras NEOADYUVANCIA en N1.",
   ["Tendencia actual: «desescalada» de la axila (la linfadenectomía tiene mucha morbilidad, p. ej. linfedema)",
    "19 nov: te faltaron N2-3 y la persistencia tras neoadyuvancia"])
c2(D, T, "RT en el cáncer de mama: cuándo es obligada, cuándo tras mastectomía, cuándo sobre ganglios, contraindicaciones y qué pasa en el estadio I con mastectomía.",
   "OBLIGADA tras CIRUGÍA CONSERVADORA (2-3 semanas después; mama entera + boost) · tras MASTECTOMÍA solo con factores locorregionales (margen afecto, piel, pectoral o costilla, axila +) · GANGLIONAR si hay infiltración ganglionar · CONTRAINDICADA: RT previa en la zona, EMBARAZO 1.er-2.º trimestre, no podrá cumplirla → en esos casos NO se puede hacer conservadora (MIR 14, 187) · ESTADIO I con MASTECTOMÍA → NO RT (MIR 2020 #73).",
   ["Localmente avanzado (T3, T4, N2, N3) → RT incluyendo las regiones ganglionares (MIR 2023 #146); NO contraindicada tras neoadyuvancia",
    "Bordes afectos tras conservadora → ampliar o mastectomía radical modificada (Madden)"],
   pista="Estadio I + mastectomía = sin RT.")
c2(D, T, "Irradiación parcial acelerada (IPA): qué es y los criterios que deben cumplirse TODOS.",
   "Irradia SOLO el LECHO de la tumorectomía (braquiterapia, más corta, para pacientes frágiles) · criterios: > 60 AÑOS · TUMOR ≤ 2 cm · UNIFOCAL · NO LOBULILLAR · GANGLIOS NEGATIVOS · RH POSITIVOS · sin carcinoma in situ extenso · sin invasión vascular.",
   ["Así lo preguntó el MIR 2024 #150: NO se usa con más de un foco o multicéntrico (correcta); falsas: «no en posmenopáusicas», «solo para el in situ», «de elección con ganglios +»",
    "Contraindicada en el localmente avanzado (MIR 2023 #146)",
    "19 nov: FALLADA (marcaste «de elección con ganglios positivos»)"],
   mnemo="IPA = Irradio Poco porque hay Poco tumor.")
c2(D, T, "Terapias dirigidas del cáncer de mama: HER2 +, HER2 bajo metastásico, triple negativo PD-L1 + y luminal avanzado. ¿Cuándo QT neoadyuvante?",
   "HER2 + → TRASTUZUMAB 1 AÑO ± PERTUZUMAB · HER2 + y HER2-low metastásicos → TRASTUZUMAB-DERUXTECÁN (conjugado anticuerpo-fármaco) · TRIPLE NEGATIVO con PD-L1 → QT + INMUNOTERAPIA (pembrolizumab, atezolizumab) · LUMINAL avanzado RH+/HER2− → inhibidores de CDK4/6 («-ciclib»: palbociclib, ribociclib, abemaciclib) + hormonoterapia · NEOADYUVANCIA si triple negativo, HER2 +, o HER2 − > 2 cm y/o axila +.",
   ["Plataformas genómicas para decidir QT en RH+/HER2−: MammaPrint, Oncotype, Prosigna",
    "Otros hormonales: RALOXIFENO (SERM sin efecto endometrial), FULVESTRANT (antiestrógeno puro, metastásico), análogos de LH-RH",
    "19 nov: trastuzumab 1 año bien"])
c2(D, T, "Formas especiales: carcinoma INFLAMATORIO, enfermedad de PAGET, tumor FILOIDES y cáncer de mama en el VARÓN.",
   "INFLAMATORIO (T4d): invasión de los LINFÁTICOS CUTÁNEOS → mama roja sin fiebre, mal pronóstico → QT NEOADYUVANTE + MASTECTOMÍA RADICAL + LINFADENECTOMÍA + RT · PAGET: eccema PRURIGINOSO del PEZÓN, maligno, asociado en el 99 % a carcinoma (generalmente intraductal) · FILOIDES: casi siempre benigno, a veces SARCOMA; si es grande, resección AMPLIA (recidiva) · VARÓN: 100 veces menos frecuente y PEOR pronóstico → MASTECTOMÍA radical + RT si afectación linfática.",
   [],
   pista="Eccema unilateral del pezón que no cura → Paget (biopsia).")
case(D, T + " caso", "Caso (MIR 2019 #213, reescrita) · Mujer de 32 años con cirugía CONSERVADORA de un carcinoma ductal infiltrante de 2 cm con 8 de 12 ganglios afectos, RE y RP POSITIVOS, HER2 negativo. El tratamiento adyuvante incluye todo EXCEPTO:",
     ["A) QT sistémica","B) RT sobre el lecho mamario","C) Hormonoterapia con inhibidores de la aromatasa","D) RT sobre el hueco axilar"],
     "C) Con 32 años (PREMENOPÁUSICA) la hormonoterapia es TAMOXIFENO, no IA (los IA solo con supresión ovárica).",
     ["A sí: ganglios + y edad joven → QT (Saint-Gallen)",
      "B sí: conservadora → RT obligada",
      "D sí: afectación axilar → RT ganglionar",
      "Regla: pre → tamoxifeno · post → IA"])
case(D, T + " caso", "Caso (MIR 2017 #171, reescrita) · Mujer de 48 años con microcalcificaciones en el cribado; BAV: carcinoma intraductal (CDIS) G2. Se extirpa con arpón y la pieza muestra un carcinoma ductal INFILTRANTE de 6 mm (RE y RP 100 %, Ki67 10 %, HER2 −) con componente intraductal y bordes libres. ¿Qué propone?",
     ["A) Biopsia selectiva del ganglio centinela","B) RT + tamoxifeno","C) Mastectomía + linfadenectomía axilar","D) QT + RT + tamoxifeno"],
     "A) BSGC: al aparecer un componente INFILTRANTE hay que completar la cirugía estudiando la axila antes de decidir la adyuvancia.",
     ["El CDIS puro no necesita estudiar la axila; el infiltrante sí",
      "❌ B y D: la adyuvancia se decide DESPUÉS de conocer la axila",
      "❌ C: bordes libres y tumor pequeño → no hace falta mastectomía ni linfadenectomía de entrada"])
save('cards_GC_T31_deuda.json'); print(len(cards))
