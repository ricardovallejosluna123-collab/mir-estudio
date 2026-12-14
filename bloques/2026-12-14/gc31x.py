# -*- coding: utf-8 -*-
# GC T31 express (repaso de esquemas) corregido lun 14, 18:15: teóricas 1, 3 ✅; 2 ⚠️ (faltó RE y qué define cada grupo), 4 ⚠️ (sin estadios; N1 = MÓVILES, no fijos), 5 ⚠️ (faltó Saint-Gallen), 6 ⚠️ (faltó EA del tamoxifeno y el porqué); casos 3/6 (8 «no sé», 9 → A, 11 → C).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"RE":"receptores de estrógenos","RP":"receptores de progesterona","RH":"receptores hormonales","HER2":"receptor 2 del factor de crecimiento epidérmico humano",
 "Ki67":"marcador de proliferación celular","IHQ":"inmunohistoquímica","TNM":"Tumor, Nódulos (ganglios), Metástasis","SEOM":"Sociedad Española de Oncología Médica",
 "BSGC":"biopsia selectiva del ganglio centinela","TAD":"disección axilar dirigida","QT":"quimioterapia","RT":"radioterapia","IA":"inhibidores de la aromatasa",
 "SERM":"modulador selectivo de los receptores de estrógenos","GnRH":"hormona liberadora de gonadotropinas","FSH":"hormona foliculoestimulante","LH":"hormona luteinizante",
 "BAG":"biopsia con aguja gruesa","PAAF":"punción-aspiración con aguja fina","TVP":"trombosis venosa profunda"})
D = "MIR::Ginecologia::(Top 01) T31 Patologia mamaria::Repaso de esquemas"
T = "GC_T31 express"
M = "GC_T31_"
c2(D, T, "Cáncer de mama y epidemiología: orden de frecuencia de los cánceres GINECOLÓGICOS (regla) y puesto de la mama en INCIDENCIA y MORTALIDAD en la mujer española (SEOM 2024).",
   "«ME OCupa la Vulva»: MAMA > ENDOMETRIO > OVARIO > CÉRVIX > VULVA · mujer española: mama 1.ª en INCIDENCIA y 2.ª en MORTALIDAD (1.º PULMÓN).",
   ["Incidencia mujeres: mama, colorrectal, pulmón, útero · mortalidad mujeres: pulmón, mama, colorrectal",
    "Global: incidencia colorrectal, mama, pulmón, próstata · mortalidad pulmón, colorrectal, páncreas",
    "Trampa: «la mama es la 1.ª causa de muerte por cáncer en la mujer» = FALSO",
    "El 14 dic: bien"],
   img=[M+"regla_ME_OCupa_la_Vulva.png", M+"tabla1_SEOM_incidencia_mortalidad.png"])
c2(D, T, "Clasificación INMUNOHISTOQUÍMICA del cáncer de mama: orden en que se miran los marcadores, qué define a cada grupo y orden de pronóstico.",
   "Orden: HER2 → RE → Ki67 · HER2 + → HER2 POSITIVO · HER2 − y RE − → TRIPLE NEGATIVO (basal-like) · HER2 − y RE + → Ki67 BAJO = LUMINAL A / Ki67 ALTO = LUMINAL B · pronóstico: LUMINAL A > LUMINAL B > HER2 + > TRIPLE NEGATIVO (MIR 25, 139).",
   ["Más frecuente: luminal A · más agresivo: triple negativo",
    "Qué abre cada grupo: RH + → hormonoterapia · HER2 + → trastuzumab · triple negativo → solo QT",
    "Corte práctico del Ki67 ≈ 20 %",
    "Así lo preguntó el MIR 2018 #101: basal-like = receptores hormonales NEGATIVOS y HER2 NEGATIVO",
    "El 14 dic: orden de pronóstico bien; te saltaste el RE y no sabías qué define a cada grupo"],
   img=[M+"fig3_inmunohistoquimica.png"], pista="Basal-like = triple negativo = RE −, RP −, HER2 −.")
c2(D, T, "Cáncer de mama: los 4 tipos histológicos de MEJOR pronóstico (regla) y los dos tipos más frecuentes.",
   "«Tiene MUCho MEjor Pronóstico»: TUBULAR · MUCINOSO · MEDULAR · PAPILAR · más frecuente: DUCTAL INFILTRANTE (70-80 %); 2.º LOBULILLAR (10 %).",
   ["Lobulillar: más multifocal y bilateral; metástasis raras (serosas, leptomeninges, ovario)",
    "El 14 dic: bien"],
   img=[M+"regla_MUCho_MEjor_Pronostico.png"])
c2(D, T, "TNM del cáncer de mama: tamaños de T1, T2 y T3, qué es un T4 (a-d) y diferencia entre N1, N2 y N3.",
   "T1 ≤ 2 cm · T2 2-5 cm · T3 > 5 cm · T4 = CUALQUIER tamaño con PARED COSTAL (a), PIEL (edema, piel de naranja, ulceración, nódulos satélite: b), ambas (c) o CARCINOMA INFLAMATORIO (d) · N1 = axilares MÓVILES · N2 = axilares FIJAS o MAMARIA INTERNA SIN axila · N3 = INFRACLAVICULARES, mamaria interna + axila o SUPRACLAVICULARES · M1 = estadio IV.",
   ["T1a ≤ 0,5 cm · T1b 0,5-1 cm · T1c 1-2 cm",
    "Lo que separa N1 de N2: si los ganglios se MUEVEN (N1) o están FIJOS (N2)",
    "El 14 dic: T4d bien; ERROR: pusiste N1 como «fijos» (N1 son MÓVILES)"],
   img=[M+"tabla2_TNM.png"], trampa="N1 = MÓVILES · N2 = FIJOS.")
c2(D, T, "Estadios del cáncer de mama (Figura 4): ¿qué estadio son T2N1, T1N1, T3N0, T3N1, T1N2 y T4bN0?",
   "T2N1 = IIb · T1N1 = IIa · T3N0 = IIb · T3N1 = IIIa · T1N2 = IIIa · T4bN0 = IIIb.",
   ["0 = Tis · I = T1N0 · IIa = T2N0 o T1N1 · IIb = T2N1 o T3N0 · IIIa = T3N1 o N2 con T1-T3 · IIIb = todo T4 y todo N3 · IV = M1",
    "Regla: cada paso de T o de N sube medio estadio (IIa → IIb → IIIa); T4 o N3 = IIIb directo",
    "El 14 dic no los diste (y el 18 nov fallaste T2N1): tarjeta clave"],
   img=[M+"fig4_estadios.png"], mnemo="Sube un escalón por cada paso · T4 o N3 = IIIb.")
c2(D, T, "Algoritmo del cáncer de mama: ¿cuándo NO cirugía conservadora, cuándo NO BSGC y cuándo RT?",
   "MASTECTOMÍA (no conservadora) si: mala relación tumor/mama · bordes libres no posibles · MULTICÉNTRICO · carcinoma INFLAMATORIO · no se puede dar RT (RT previa, embarazo 1.er-2.º trimestre, no la cumplirá) · LINFADENECTOMÍA (no BSGC) si: ganglio + ANTES de operar · cirugía o RT previa en la axila · carcinoma inflamatorio · RT: OBLIGADA tras la conservadora; tras mastectomía solo con extensión local o axila +; nunca si ya hubo RT en esa zona.",
   ["Si era N1 y responde por completo a la neoadyuvancia → posible TAD",
    "Reconstrucción mejor inmediata (no retrasa la adyuvancia)",
    "El 14 dic: conservadora y BSGC bien; faltó «sin RT no hay conservadora»"],
   img=[M+"fig7_algoritmo_tratamiento.png"])
c2(D, T, "Cáncer de mama: criterios de QT de SAINT-GALLEN, esquema de elección y OBJETIVO principal de la QT adyuvante.",
   "QT si: GANGLIOS + · IHQ de mal pronóstico (TRIPLE NEGATIVO, HER2 +, LUMINAL B) · EDAD < 35 · T > 2 cm · VARÓN · esquema: ANTRACICLINAS + TAXANOS (+ TRASTUZUMAB si HER2 +) · objetivo principal de la adyuvancia: ↑ SUPERVIVENCIA GLOBAL (secundario: supervivencia libre de enfermedad) (MIR 22, 144).",
   ["Adyuvante = la que se da DESPUÉS de operar",
    "«Convertir irresecables en resecables» es el objetivo de la NEOadyuvancia, no de la adyuvancia",
    "El 14 dic no diste los criterios: falta aquí la base de los casos 8 y 9"],
   pista="Luminal B, HER2 +, triple negativo, ganglio +, > 2 cm o < 35 años → QT.")
c2(D, T, "Hormonoterapia del cáncer de mama: fármaco en la pre y en la postmenopausia, cómo actúa, efecto adverso típico de cada uno y cómo dar un IA en la premenopausia.",
   "PRE → TAMOXIFENO (SERM: bloquea el RE en la mama pero ESTIMULA el ENDOMETRIO → CÁNCER DE ENDOMETRIO, TVP, sofocos) · POST → IA (anastrozol, letrozol, exemestano: impiden pasar andrógenos a estrógenos → OSTEOPOROSIS, artralgias) · IA en PRE: siempre con ANÁLOGOS DE GnRH u OOFORECTOMÍA.",
   ["Porqué: si das solo IA, baja el estrógeno → la hipófisis sube FSH/LH → el ovario fabrica MÁS estrógeno → el IA no sirve con el ovario funcionando",
    "Solo si RH +, durante 5-10 años · el tamoxifeno también vale en la post",
    "El 14 dic: IA y osteoporosis bien; faltó el efecto adverso del tamoxifeno y el porqué del GnRH"],
   img=[M+"recuerda_hormonoterapia.png"], mnemo="Pre → Tamo (útero) · Post → IA (huesos).")
case(D, T + " caso", "Caso (MIR 2020 #64, reescrita; no la supiste el 14 dic) · Mujer de 65 años operada con cirugía CONSERVADORA y BSGC: carcinoma ductal infiltrante grado III de 11 mm, ganglios centinela NEGATIVOS, RE 0 %, RP 0 %, Ki67 70 %, HER2 NEGATIVO. Extensión negativa. ¿Tratamiento adyuvante?",
     ["A) QT con antraciclinas y taxanos, RT y trastuzumab","B) QT con antraciclinas y taxanos, RT y tamoxifeno","C) QT con antraciclinas y taxanos, y RT","D) QT con antraciclinas y taxanos, RT e inhibidores de la aromatasa"],
     "C) QT (antraciclinas + taxanos) + RT: TRIPLE NEGATIVO operado con cirugía conservadora.",
     ["Paso 1, clasifica: RE 0, RP 0, HER2 − → TRIPLE NEGATIVO",
      "Paso 2, ¿QT? Sí: triple negativo es criterio de Saint-Gallen aunque mida 11 mm y los ganglios sean negativos",
      "Paso 3, ¿RT? Sí: es OBLIGADA tras la cirugía conservadora",
      "Paso 4, ¿dianas? NINGUNA: sin RH no hay hormonoterapia; sin HER2 no hay trastuzumab",
      "❌ A: trastuzumab solo si HER2 +",
      "❌ B y D: tamoxifeno e IA solo si RH + (aquí RE y RP 0 %); que sea postmenopáusica no cambia nada"],
     pista="Triple negativo → QT + (RT si conservadora) · nada más.")
case(D, T + " caso", "Caso (MIR 2018 #102, reescrita; FALLADA el 14 dic, marcaste A) · Mujer de 64 años operada con tumorectomía y BSGC: carcinoma ductal infiltrante grado 3, 2,2 cm (pT2), RE y RP POSITIVOS, Ki67 25 %, HER2 NEGATIVO, ganglio centinela con afectación macroscópica y resto negativos (pN1). ¿Tratamiento SISTÉMICO adyuvante?",
     ["A) Hormonoterapia con IA, sin QT","B) QT con antraciclinas y taxanos, seguida de hormonoterapia","C) QT con trastuzumab, seguida de hormonoterapia","D) QT con antraciclinas y taxanos, sin hormonoterapia"],
     "B) QT (antraciclinas + taxanos) y DESPUÉS HORMONOTERAPIA (IA, por ser postmenopáusica).",
     ["Paso 1, clasifica: RE +, HER2 −, Ki67 25 % (ALTO) → LUMINAL B",
      "Paso 2, ¿QT? Sí, cumple 3 criterios de Saint-Gallen: GANGLIO + (pN1), T > 2 cm (2,2 cm) y LUMINAL B",
      "Paso 3, ¿hormonoterapia? Sí: RH + siempre lleva hormonoterapia (64 años → IA)",
      "❌ A (la que marcaste): sin QT valdría para un luminal A pequeño y con ganglios negativos; aquí hay ganglio + y Ki67 alto",
      "❌ C: el trastuzumab es solo para HER2 + (aquí HER2 −)",
      "❌ D: quitar la hormonoterapia a un tumor RH + es un error"],
     pista="RH + → siempre hormonoterapia · ganglio + / luminal B / > 2 cm → además QT.")
case(D, T + " caso", "Caso (MIR 2017 #172, reescrita; FALLADA el 14 dic, marcaste C) · Sobre el cáncer de mama HEREDITARIO, señale la FALSA:",
     ["A) Hay que sospecharlo en familias con varios miembros afectados","B) Las mutaciones que lo causan suelen heredarse de forma autosómica recesiva","C) En portadoras de mutación puede estar indicada una mastectomía profiláctica","D) Las portadoras de BRCA1 tienen más riesgo de cáncer de ovario que las de BRCA2"],
     "B) FALSA: BRCA1-2 se heredan de forma autosómica DOMINANTE.",
     ["❌ C (la que marcaste) es VERDADERA: en portadoras se ofrecen vigilancia intensiva (eco, mamografía y RM), MASTECTOMÍA PROFILÁCTICA y salpingooforectomía al completar el deseo gestacional",
      "A es verdadera: agregación familiar = sospecha",
      "D es verdadera: ovario BRCA1 40-60 % vs BRCA2 10-20 % (MIR 19, 171)",
      "Riesgo de cáncer de mama en portadoras: 60-85 % · BRCA1 es el más prevalente"],
     pista="BRCA = autosómico DOMINANTE.")
c2(D, T, "Tabla 3 (cánceres ginecológicos): tipo histológico, diseminación y hasta qué estadio se operan mama, endometrio, cérvix, ovario y vulva.",
   "TIPO: mama DUCTAL · endometrio ENDOMETRIOIDE · cérvix ESCAMOSO · ovario SEROSO · vulva ESCAMOSO · DISEMINACIÓN: mama y endometrio LINFÁTICA · cérvix CONTIGÜIDAD · ovario IMPLANTES PERITONEALES · vulva contigüidad > linfática · CIRUGÍA: mama, endometrio y vulva todos salvo metástasis · CÉRVIX solo < IIB (el IIB invade PARAMETRIOS → QT-RT) · OVARIO si citorreducción óptima (R0).",
   ["Clínica: endometrio metrorragia postmenopáusica · cérvix coitorragia · ovario inespecífica · vulva prurito crónico",
    "Diagnóstico: mama BAG (+ PAAF axila) · endometrio histeroscopia · cérvix colposcopia · ovario laparoscopia",
    "El 14 dic: bien (caso 12 acertado)"],
   img=[M+"tabla3_resumen_canceres_gine.png"], pista="Cérvix ≥ IIB (parametrios) → QT-RT, no cirugía.")
save('cards_GC_T31_express.json'); print(len(cards))
