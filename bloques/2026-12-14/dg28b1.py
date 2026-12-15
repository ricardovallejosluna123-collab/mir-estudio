# -*- coding: utf-8 -*-
# DG T28 B1 EII: concepto, AP y clínica (corregido lun 14, 19:20): casos 6/6 (12 dudosa); teóricas 2, 4 ✅; 1 ⚠️ (cromosoma 16 y p-ANCA), 3 ⚠️ (proctitis 25 %, ileítis por reflujo), 5 ⚠️ (clínica ileal), 6 ⚠️ (estenosis no es de la CU; faltó el porqué de la recurrencia).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"EII":"enfermedad inflamatoria intestinal","CU":"colitis ulcerosa","EC":"enfermedad de Crohn","ASCA":"anticuerpos anti-Saccharomyces cerevisiae",
 "p-ANCA":"anticuerpos anticitoplasma de neutrófilo de patrón perinuclear","NOD2":"gen de un receptor de la inmunidad innata","IgA":"inmunoglobulina A",
 "CCR":"cáncer colorrectal","PCR":"proteína C reactiva","FID":"fosa ilíaca derecha","SII":"síndrome de intestino irritable"})
D = "MIR::Digestivo::(Top 04) T28 Enfermedad inflamatoria intestinal::B1 Concepto AP y clinica"
T = "DG_T28 B1"
M = "DG_T28_"
c2(D, T, "EII: qué enfermedades incluye, edad de presentación y cuál es la más frecuente.",
   "Enfermedades CRÓNICAS, SISTÉMICAS e INMUNOMEDIADAS en BROTES: ENFERMEDAD DE CROHN, COLITIS ULCEROSA y colitis INCLASIFICABLE (se trata como CU) · pico 15-35 AÑOS, ambos sexos; el CROHN tiene un 2.º PICO en la VEJEZ · la CU sigue siendo la MÁS FRECUENTE (el Crohn aumenta).",
   ["Idea clave: respuesta inmune aberrante frente a la MICROBIOTA en un huésped susceptible (autoinflamatoria)"],
   img=[M+"fig1_etiopatogenia.png"])
c2(D, T, "EII: genética, anticuerpos y efecto del TABACO en el Crohn y en la colitis ulcerosa.",
   "25 % con familiar de 1.er grado; más en blancos y judíos · CROHN → CROMOSOMA 16, gen NOD2 · CROHN → ASCA · CU → p-ANCA · los anticuerpos NO miden actividad ni pronóstico · TABACO: EMPEORA el CROHN y PROTEGE de la CU (MIR).",
   ["Asociación con agammaglobulinemia y déficit de IgA",
    "Trampa: EXFUMADOR que debuta con diarrea sanguinolenta → CU",
    "El 14 dic: tabaco y ASCA bien; dijiste cromosoma 15 (es el 16) y faltó el p-ANCA de la CU"],
   img=[M+"regla_TABACROHN.png"], mnemo="TABACROHN (el tabaco empeora el Crohn) · p-ANCA → Pan-colitis ulcerosa.")
c2(D, T, "Anatomía patológica CU vs Crohn: tipo de inflamación, abscesos crípticos, granulomas y fibrosis.",
   "CU: inflamación de la MUCOSA (salvo megacolon tóxico) · ABSCESOS CRÍPTICOS MUY frecuentes · SIN granulomas · fibrosis + · CROHN: TRANSMURAL · abscesos crípticos raros · GRANULOMAS NO CASEIFICANTES en el 40 % de las piezas (MUY SUGESTIVOS, NO patognomónicos) (MIR 26, 150) · fibrosis ++.",
   ["Porqué el Crohn hace fístulas, abscesos, estenosis y afecta la serosa: es TRANSMURAL",
    "Granulomas CASEIFICANTES (necrosis) → tuberculosis intestinal, no Crohn",
    "La biopsia NO siempre distingue CU de Crohn (MIR 11, 36), sobre todo en el colon",
    "El 14 dic: bien"],
   img=[M+"tabla1_AP_CU_vs_EC.png"])
c2(D, T, "Endoscopia CU vs Crohn (1/2): distribución, recto e íleon terminal.",
   "CU: CONTINUA desde el RECTO, solo COLON y recto (proctitis 25 %, colitis izquierda 45 %, extensa 15 %) · RECTO afectado en el 100 % · ÍLEON no afectado SALVO «ILEÍTIS POR REFLUJO» en la pancolitis · CROHN: DISCONTINUA, de la BOCA al ANO (ileocólica 40 %, ileal 30 %, colon 30 %, tramo alto 5 %) · RECTO respetado con frecuencia (50 %) · ÍLEON afectado en el 75 %.",
   ["Así lo preguntó el MIR 2026 #150: correcta = granulomas no caseificantes muy sugestivos de Crohn; falsas: «parcheado + recto respetado OBLIGA a Crohn» (hay CU atípicas), «continua recto-ciego es del Crohn» (es la CU), «el íleon NUNCA se afecta en la CU» (ileítis por reflujo, hasta 20 %)",
    "El 14 dic: bien; la proctitis es el 25 % (pusiste 35 %) y olvidaste la ileítis por reflujo"],
   img=[M+"tabla2_endoscopia_CU_vs_EC.png"])
c2(D, T, "Endoscopia CU vs Crohn (2/2): mucosa, serosa, estenosis, fístulas, pseudopólipos y lesiones anales.",
   "MUCOSA: CU granular, eritematosa, FRIABLE, moco y hemorragias espontáneas · CROHN úlceras pequeñas LINEALES o SERPIGINOSAS sobre mucosa NORMAL, EMPEDRADO y FISURAS (MIR) · SEROSA: CU normal / Crohn afectada · ESTENOSIS fibrosas: CU muy raras / Crohn frecuentes · FÍSTULAS: CU casi nunca / Crohn 10 % · PSEUDOPÓLIPOS: CU FRECUENTES (MIR 23, 14) / Crohn raros · LESIONES ANALES: CU 10 % / CROHN 75 %.",
   ["Pseudopólipos = tejido de granulación tras un brote grave; NO malignizan",
    "El 14 dic: bien"],
   img=[M+"tabla2_endoscopia_CU_vs_EC.png"])
case(D, T + " caso", "Caso (MIR 2023 #14, reescrita) · ver imagen · Pieza de colectomía con mucosa DESFLECADA y múltiples formaciones POLIPOIDES (macro) y su histología (micro). ¿Diagnóstico más probable? (Acertaste dudando el 14 dic: no sabías qué mirar)",
     ["A) EII tipo colitis ulcerosa","B) Colitis infecciosa parasitaria","C) Poliposis adenomatosa intestinal","D) Linfoma intestinal"],
     "A) COLITIS ULCEROSA: colitis grave con PSEUDOPÓLIPOS inflamatorios.",
     ["Cómo leer la imagen · MACRO: colon abierto con mucosa roja, ulcerada y deshilachada, salpicada de MUCHOS «pólipos» pequeños de forma continua = PSEUDOPÓLIPOS (restos de mucosa entre úlceras)",
      "Cómo leer la imagen · MICRO: inflamación de la MUCOSA con criptas desordenadas: es tejido inflamatorio y de granulación, no un adenoma ni un linfoma",
      "Truco del Libro Gordo: se saca por las palabras «desflecada + formaciones polipoides» → pseudopólipos → CU (más frecuentes en la CU que en el Crohn)",
      "❌ B y D: las parasitosis y el linfoma no dan pseudopólipos",
      "❌ C: la poliposis adenomatosa tiene pólipos neoplásicos sin inflamación"],
     fimg=[M+"MIR2023_img14_pseudopolipos.png"], pista="Mucosa desflecada + pseudopólipos = CU.")
c2(D, T, "Clínica de la COLITIS ULCEROSA: dato más importante, tipo de diarrea, síndrome rectal y extensión.",
   "Dato MÁS importante: SANGRE en heces (diarrea sanguinolenta o rectorragia) · diarrea con sangre, moco y pus, DIURNA y NOCTURNA, de POCO volumen; a veces «ESPUTO RECTAL» (gas con moco y sangre) (MIR) · SÍNDROME RECTAL: TENESMO + URGENCIA + INCONTINENCIA · extensión: PROCTITIS (solo recto, hasta 15 cm) · COLITIS IZQUIERDA (hasta el ÁNGULO ESPLÉNICO) · EXTENSA (pasa el ángulo esplénico; incluye pancolitis).",
   ["Dolor: retortijones que alivian al defecar",
    "Curso grave en un 15 %: fiebre, taquicardia, hipotensión, dolor intenso",
    "El 14 dic: bien"],
   pista="Diarrea con sangre + tenesmo + urgencia = CU.")
c2(D, T, "Clínica del CROHN ILEAL y sus 3 PATRONES de presentación.",
   "Diarrea > 6 SEMANAS + DOLOR abdominal + PÉRDIDA DE PESO · ileal: diarrea de MÁS volumen, SIN sangre (50 %) ni síndrome rectal, DOLOR en FID y síntomas SISTÉMICOS (fiebre, anorexia); puede dar MALABSORCIÓN · patrones (MIR 11, 36): INFLAMATORIO (diarrea y dolor) · ESTENOSANTE (ILEOCECAL → crisis SUBOCLUSIVAS; MIR 16, 11) · FISTULIZANTE (ENTERO-ENTÉRICAS las más frecuentes; entero-urinarias, genitales y cutáneas; ± abscesos en la FID).",
   ["Las fístulas ANALES no cuentan en el patrón fistulizante (son la enfermedad perianal)",
    "Imagen: tránsito baritado con estrechamiento del íleon terminal (flechas) = estenosis («signo de la cuerda»)",
    "El 14 dic: patrones bien; faltó la clínica propia del ileal (sin sangre, FID, sistémica)"],
   img=[M+"fig4_estenosis_ileal_Crohn.png"])
c2(D, T, "Tabla 3: complicaciones más típicas del Crohn y de la CU. ¿Por qué el Crohn recurre tras la cirugía y la CU no?",
   "CROHN: más DOLOR, FIEBRE, pérdida de peso, ESTENOSIS, FÍSTULAS, ABSCESOS, LESIONES PERIANALES y RECURRENCIA tras cirugía · CU: más RECTORRAGIA, MEGACOLON TÓXICO y MALIGNIZACIÓN · la CU solo vive en COLON y RECTO → quitándolos se CURA; el Crohn va de la BOCA al ANO → reaparece en otro tramo.",
   ["Error del 14 dic: la ESTENOSIS es más del Crohn (++), no de la CU",
    "Te faltó el porqué de la recurrencia"],
   img=[M+"tabla3_clinica_EII.png"])
c2(D, T, "DETECCIÓN RÁPIDA · CU vs Crohn en un caso clínico.",
   "Joven + diarrea SANGUINOLENTA + tenesmo + urgencia + recto SIEMPRE afectado + inflamación CONTINUA y FRIABLE = COLITIS ULCEROSA · joven + diarrea > 6 semanas + dolor en FID + adelgazamiento + úlceras serpiginosas con ZONAS SANAS + EMPEDRADO ± fístulas = CROHN.",
   ["Caso propio 14 dic (acertado): exfumador con diarrea sanguinolenta nocturna y urgencia → CU",
    "Caso propio 14 dic (acertado): mujer de 23 años, FID, ciego e íleon con empedrado → la biopsia que lo apoya = granulomas no caseificantes con inflamación transmural",
    "Hemoglobina normal mujer 12-16 g/dL · PCR normal < 5 mg/L"])
c2(D, T, "Diagnóstico diferencial de la EII: colitis isquémica, síndrome de intestino irritable y tuberculosis intestinal.",
   "COLITIS ISQUÉMICA: ANCIANO vascular, DOLOR BRUSCO + rectorragia, segmentaria en el ÁNGULO ESPLÉNICO · SII: sin sangre, sin síntomas NOCTURNOS, sin adelgazamiento, COLONOSCOPIA NORMAL · TUBERCULOSIS INTESTINAL: ILEOCECAL como el Crohn, pero con GRANULOMAS CASEIFICANTES y bacilos ácido-alcohol resistentes.",
   ["Síntomas nocturnos, sangre o pérdida de peso = orgánico (no SII)"])
save('cards_DG_T28_B1.json'); print(len(cards))
