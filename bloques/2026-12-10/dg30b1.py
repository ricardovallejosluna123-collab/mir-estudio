# -*- coding: utf-8 -*-
# DG T30 B1 pólipos (corregido 10 dic): teóricas 1 y 4 ✅, 2, 3 y 5 incompletas; casos 5/6 (fallo 7; dudosa 6 acertada).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"CCR":"cáncer colorrectal","PH":"pólipo hiperplásico","SSL":"pólipo serrado sésil","AST":"adenoma serrado tradicional",
 "TNM":"tumor-ganglios-metástasis","Tis":"carcinoma in situ","EII":"enfermedad inflamatoria intestinal","MSI":"inestabilidad de microsatélites",
 "PAF":"poliposis adenomatosa familiar","TC":"tomografía computarizada","DAG":"displasia de alto grado"})
D = "MIR::Digestivo::(Top 01) T30 Tumores del intestino delgado y grueso::B1 Polipos colorrectales"
T = "DG_T30 B1"
c2(D, T, "Pólipos colorrectales: los 3 grandes grupos histológicos (con su frecuencia) y cuáles NO tienen potencial maligno.",
   "ADENOMAS (60-70 %, SÍ malignizan) · SERRADOS (10-30 %, según subtipo) · OTROS (10-20 %): hamartomatosos, (pseudo)pólipos INFLAMATORIOS y FIBRINOIDES → los inflamatorios y los fibrinoides NO tienen potencial maligno.",
   ["Pólipo = tumor circunscrito que protruye hacia la luz; la mayoría < 1 cm", "Forma: pediculado, sésil o plano",
    "Pseudopólipos inflamatorios: por regeneración tras inflamación, típicos de la EII",
    "Hamartomatosos: en poliposis juvenil, Peutz-Jeghers y síndromes PTEN (Cowden)"], img=["DG_T30_fig1_polipos_endoscopia.png"])
c2(D, T, "Adenomas colorrectales: subtipos por componente velloso con su frecuencia, vía de carcinogénesis, % de CCR que explica y duración de la secuencia.",
   "TUBULARES (< 20 % velloso): 85 % · TÚBULO-VELLOSOS: 10 % · VELLOSOS (> 80 % velloso): 5 %, los de más riesgo · Vía TRADICIONAL (APC/KRAS) → hasta el 75 % de los CCR · Secuencia adenoma-adenocarcinoma: 10-15 años.",
   ["Displasia de alto grado = carcinoma in situ = intramucoso = Tis", "Más de 10 años de margen: por eso funciona el cribado",
    "El 10 dic faltaron las frecuencias de túbulo-vellosos (10 %) y vellosos (5 %) y el 75 % de CCR"])
c2(D, T, "Pólipo HIPERPLÁSICO vs pólipo SERRADO SÉSIL: localización, aspecto, potencial maligno y vía de carcinogénesis.",
   "HIPERPLÁSICO: el más frecuente de los serrados (85 %), ~5 mm, pálido, RECTO-SIGMA, riesgo despreciable (si < 5 mm en colon izquierdo se acepta no extirparlo) · SERRADO SÉSIL: PRENEOPLÁSICO (10-13 % con DAG), > 10 mm, plano/sésil, pálido, bordes «en nube», MOCO AMARILLENTO, COLON DERECHO (> 80 %), vía SERRADA (BRAF, MSI).",
   ["Adenoma serrado tradicional: muy raro, colon distal, potencial ++",
    "El 10 dic faltó decir la vía del serrado sésil (BRAF, MSI) y su potencial maligno"],
   img=["DG_T30_tabla1_lesiones_serradas.png"], pista="Hiperplásico = recto-sigma e inocente · Serrado sésil = colon derecho y peligroso.")
c2(D, T, "¿Qué pólipo se relaciona con el CCR DE INTERVALO y por qué?",
   "El pólipo SERRADO SÉSIL: plano, pálido como la mucosa, bordes mal definidos y cubierto de moco → se ESCAPA en la colonoscopia o se reseca de forma INCOMPLETA.",
   ["CCR de intervalo = el que aparece entre 2 colonoscopias", "Localización típica: colon derecho", "Vía serrada (BRAF, MSI)",
    "El 10 dic no respondiste esta parte"])
c2(D, T, "Factores de riesgo de MALIGNIZACIÓN de un pólipo (Recuerda del manual).",
   "1) ADENOMA SERRADO TRADICIONAL · 2) pólipo SERRADO CON DISPLASIA · 3) TAMAÑO > 1 cm · 4) DISPLASIA DE ALTO GRADO · 5) ≥ 5 PÓLIPOS (adenomas o serrados).",
   ["Además, entre los adenomas, el componente VELLOSO es el de más riesgo"], img=["DG_T30_recuerda_malignizacion.png"])
c2(D, T, "Pólipo extirpado con cáncer: qué CAPA separa el carcinoma in situ del invasivo y qué CONDUCTA corresponde a cada uno.",
   "La MUSCULARIS MUCOSAE · IN SITU / DAG / intramucoso (no la pasa) → la RESECCIÓN ENDOSCÓPICA BASTA + colonoscopia de control (MIR 16, 226) · INVASIVO (llega a la SUBMUCOSA) → COLECTOMÍA SEGMENTARIA (MIR 24, 139).",
   ["Por qué: los LINFÁTICOS empiezan en la SUBMUCOSA; si no llega, no ha podido ir a los ganglios",
    "Siempre análisis histológico del pólipo extirpado", "Seguimiento tras polipectomía: colonoscopia a 1, 3, 5 o 10 años",
    "El 10 dic dijiste la capa pero no la conducta"],
   img=["DG_T30_fig2_capas_colon.png"], trampa="Displasia de alto grado (carcinoma intramucoso) con bordes libres NO es indicación de cirugía.")
c2(D, T, "Adenoma VELLOSO de recto: qué alteración hidroelectrolítica produce y por qué.",
   "HIPOPOTASEMIA + ALCALOSIS METABÓLICA, por la secreción de mucho MOCO RICO EN POTASIO.",
   ["Clínica: diarrea acuosa con moco, debilidad", "Pólipos en general: casi siempre asintomáticos; si dan clínica, anemia crónica y rectorragia",
    "Adenomas rectales: tenesmo y sangre con moco"])
c2(D, T, "Síndrome de CRONKHITE-CANADA: qué es y cómo se reconoce (MIR 14, 81).",
   "Poliposis NO HEREDITARIA (probablemente autoinmune): pólipos en TODO el tubo digestivo SALVO EL ESÓFAGO + ALOPECIA + ONICODISTROFIA + HIPERPIGMENTACIÓN cutánea + MALABSORCIÓN; riesgo de CCR aumentado.",
   ["Clave frente a Peutz-Jeghers, PAF y Cowden: sin antecedentes familiares + pelo y uñas"], img=["DG_T30_recuerda_Cronkhite_Canada.png"])
c2(D, T, "Polipectomía endoscópica: complicaciones, su frecuencia y en qué pólipos son más probables.",
   "HEMORRAGIA (< 5 %) y PERFORACIÓN (1/1.000), sobre todo en pólipos GRANDES, PLANOS o del COLON DERECHO.",
   ["Colon derecho: pared más fina"])
case(D, T + " caso", "Caso (MIR 2024 #139, reescrita) · Varón de 45 años: pólipo sésil de 18 mm en sigma, de aspecto benigno, extirpado por colonoscopia; la anatomía patológica muestra un adenocarcinoma. ¿Qué hallazgo obliga a colectomía segmentaria? (Dudaste entre C y A el 10 dic)",
     ["A) Margen de resección libre a 2,5 mm","B) Adenocarcinoma bien diferenciado","C) T1 con invasión profunda de la submucosa (sm3)","D) Ausencia de invasión linfovascular"],
     "C) T1 sm3: invasión profunda de la SUBMUCOSA = carcinoma invasivo con riesgo ganglionar → colectomía segmentaria.",
     ["❌ A: un margen libre de 2,5 mm es dato de BUEN pronóstico (margen afectado sería < 1 mm).",
      "❌ B: bien diferenciado = buen pronóstico.", "❌ D: sin invasión linfovascular = buen pronóstico.",
      "Truco: en estas preguntas, 3 opciones son de buen pronóstico y solo 1 de malo."],
     pista="Llega a la submucosa (sobre todo profunda, sm3) → colectomía.")
case(D, T + " caso", "Caso (propia, sobre MIR 16, 226) · Mujer de 63 años: pólipo pediculado de 22 mm en colon descendente extirpado en bloque. AP: adenoma túbulo-velloso con displasia de alto grado (carcinoma intramucoso) que NO sobrepasa la muscularis mucosae; tallo y bordes libres. ¿Actitud? (Fallaste el 10 dic)",
     ["A) Hemicolectomía izquierda con linfadenectomía","B) Quimioterapia adyuvante con 5-fluorouracilo","C) Colonoscopia de control, sin más tratamiento","D) TC toraco-abdominal de estadificación y decidir en comité"],
     "C) COLONOSCOPIA DE CONTROL: el carcinoma intramucoso no tiene riesgo ganglionar; la polipectomía completa es curativa.",
     ["Paso a paso: 1) displasia de alto grado = carcinoma in situ (Tis); 2) no pasa la muscularis mucosae → no llega a los linfáticos; 3) bordes libres → resección completa → solo seguimiento.",
      "❌ A (una de las que marcaste): la colectomía es para el carcinoma INVASIVO (submucosa).",
      "❌ D (la otra): un Tis resecado no necesita estadificación con TC: no puede haber metástasis.",
      "❌ B: no hay indicación de quimioterapia en un Tis."],
     pista="No pasa la muscularis mucosae + bordes libres = la endoscopia basta.")
save('cards_DG_T30_B1.json'); print(len(cards))
