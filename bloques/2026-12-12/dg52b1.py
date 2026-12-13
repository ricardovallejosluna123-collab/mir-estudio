# -*- coding: utf-8 -*-
# DG T52 B1 injertos y colgajos (corregido sáb 12, 23:00): teóricas 1, 2, 4, 5 ✅; 3 ⚠️ (contracción invertida); 6 ⚠️ (rodilla = ALT ✗; faltó pedículo ALT); casos 4/7 (fallos 7 → C, 9 → D, 10 → C).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"IPP":"injerto de piel parcial","IPT":"injerto de piel total","DIEP":"colgajo de perforantes de la epigástrica inferior profunda",
 "TRAM":"colgajo musculocutáneo de recto abdominal transverso","VRAM":"colgajo musculocutáneo de recto abdominal vertical",
 "ALT":"colgajo anterolateral de muslo","SCIP":"colgajo de perforante de la circunfleja ilíaca superficial"})
D = "MIR::Digestivo::(Top 02) T52 Cirugia plastica::B1 Injertos y colgajos"
T = "DG_T52 B1"
c2(D, T, "Cirugía reconstructiva: escalera reconstructiva vs ascensor reconstructivo.",
   "ESCALERA (clásico): la técnica MÁS SENCILLA que resuelva el defecto · ASCENSOR (moderno): la técnica con MEJOR RESULTADO estético y funcional, aunque sea más compleja.",
   ["Escalera: cierre directo → injerto → colgajo local → colgajo libre"], mnemo="La escalera se sube peldaño a peldaño; el ascensor te deja en el piso que quieres.")
c2(D, T, "Injerto vs colgajo: definición y de qué depende la supervivencia de cada uno.",
   "INJERTO: se mueve SIN su vascularización → vive del LECHO (neoangiogénesis; tejido de GRANULACIÓN = buen lecho) · COLGAJO: se mueve CON su PEDÍCULO (arteria + vena) → vive de SÍ MISMO.",
   ["Lecho sin vasos → el injerto no prende → colgajo", "Tipos de injerto: autoinjerto (más usado), isoinjerto, aloinjerto (piel de cadáver)"],
   img=["DG_T52_esquema_IPP_IPT.png"])
c2(D, T, "IPP vs IPT: capas, estética, prendimiento, zona donante y tipo de contracción que predomina en cada uno.",
   "IPP: epidermis + PARTE de la dermis · peor estética · PRENDE MEJOR (más fino, mejor) · donante cicatriza sola (grandes superficies, mallado 2:1, 3:1) · MÁS CONTRACCIÓN SECUNDARIA · IPT: epidermis + TODA la dermis · mejor estética · prende PEOR · donante: cierre primario o IPP · MÁS CONTRACCIÓN PRIMARIA.",
   ["Primaria = al SACARLO (fibras elásticas de la dermis: más dermis, más contracción primaria)", "Secundaria = YA PUESTO, al cicatrizar (poca dermis que la frene → IPP)",
    "El 12 dic las pusiste al revés (IPP primaria, IPT secundaria) y faltó que el IPP prende mejor"],
   img=["DG_T52_esquema_IPP_IPT.png"], mnemo="El total se encoge al principio; el parcial, después.")
c2(D, T, "Injertos de piel: indicaciones y las 4 contraindicaciones (con el ejemplo del MIR 2025).",
   "INDICACIONES: defectos ≥ 1 cm, piel tensa que no se moviliza, grandes pérdidas cutáneas, defectos que no se pueden cerrar · CONTRAINDICACIONES: INFECCIÓN (donante o receptor), SANGRADO excesivo, EDEMA del lecho, APORTE SANGUÍNEO INADECUADO (TENDÓN SIN PARATENDÓN) (MIR 25, 51).",
   ["Porqué el tendón: es AVASCULAR; lo nutre el paratendón (tejido conectivo vascularizado). Sin paratendón el injerto no recibe vasos → colgajo",
    "Gran superficie = INDICACIÓN del IPP; comorbilidades = más riesgo, no contraindicación"], img=["DG_T52_tabla1_injertos_indicaciones.png"])
c2(D, T, "Colgajos: clasificación por aporte sanguíneo (3) y por transferencia (3), con ejemplo del retardado.",
   "APORTE: ALEATORIO/random (plexo subdérmico) · AXIAL (pedículo conocido) · DE PERFORANTES (vasos pequeños de un vaso conocido: DIEP, ALT, SCIP) · TRANSFERENCIA: LOCALES/LOCORREGIONALES pediculados (pedículo NO se corta: avance, rotación, transposición → solo zonas PRÓXIMAS) · LIBRES (pedículo se corta + MICROCIRUGÍA → CUALQUIER parte) · CRUZADOS/RETARDADOS (se corta a las 3-4 semanas; p. ej. COLGAJO FRONTAL en reconstrucción NASAL).",
   ["Por tejido: adipocutáneo, muscular, musculocutáneo, fasciocutáneo, óseo, osteocutáneo", "El 12 dic faltó el ejemplo (colgajo frontal nasal)"])
c2(D, T, "Tabla 2 (1/3): DIEP y TRAM/VRAM — región, pedículo, usos y la debilidad que deja el TRAM.",
   "DIEP: abdomen inferior (piel + grasa), PERFORANTES de la EPIGÁSTRICA INFERIOR PROFUNDA → RECONSTRUCCIÓN MAMARIA · TRAM/VRAM (incluye músculo recto): MEDIASTINO o PERINÉ → debilidad de la pared POR DEBAJO de la LÍNEA ARCUATA (MIR 21, 60).",
   ["Porqué bajo la arcuata: ahí detrás del recto solo quedan fascia transversalis y peritoneo → sin músculo, hernias",
    "El recto se nutre de epigástricas superior e inferior profundas; nervios entre oblicuo interno y transverso"], img=["DG_T52_tabla2_colgajos.png"])
c2(D, T, "Tabla 2 (2/3): ALT, SCIP y dorsal ancho — región, pedículo y usos.",
   "ALT: cara ANTEROLATERAL del muslo · RAMA DESCENDENTE de la CIRCUNFLEJA FEMORAL LATERAL · cabeza y cuello, miembro inferior; supra o subfascial; de perforantes y fasciocutáneo (MIR 19, 209) · SCIP: INGLE · perforante de la circunfleja ilíaca superficial · defectos PEQUEÑOS y finos (dorso de mano), LINFEDEMA · DORSAL ANCHO: espalda · vasos TORACODORSALES · PEDICULADO en MAMA, LIBRE en grandes defectos.",
   ["El 12 dic no dijiste el pedículo del ALT", "Perforantes del ALT: por el septo entre vasto lateral y recto anterior, o a través del vasto lateral"],
   img=["DG_T52_tabla2_colgajos.png"], mnemo="ALT = «A Lateral»: anterolateral → circunfleja femoral LATERAL.")
c2(D, T, "Tabla 2 (3/3): gastrocnemio medial, peroné y gracilis — región, pedículo y usos.",
   "GASTROCNEMIO MEDIAL: cara interna del gemelo · ARTERIA SURAL MEDIAL · CARA INTERNA DE LA RODILLA y tercio proximal de la pierna (MIR 20, 55) · PERONÉ: arteria peronea · reconstrucción ÓSEA y de MANDÍBULA · GRACILIS: cara interna del muslo · circunfleja femoral MEDIAL · NEUROTIZADO para PARÁLISIS FACIAL (sonrisa) o radial; también mama.",
   ["El 12 dic pusiste ALT para la cara interna de la rodilla: es el GASTROCNEMIO MEDIAL (el ALT pediculado llega a la cara EXTERNA o la rótula, no a la interna)"],
   img=["DG_T52_tabla2_colgajos.png"], pista="Cara interna de rodilla → gastrocnemio medial · mandíbula → peroné · sonrisa → gracilis · mama → DIEP.")
c2(D, T, "Parálisis facial: reconstrucción dinámica vs estática, qué se hace primero y opciones dinámicas.",
   "Primero DINÁMICA (que se mueva): TRANSFERENCIAS NERVIOSAS (nervio motor sano → facial dañado, en los primeros meses) o MÚSCULO NEUROTIZADO (GRACILIS) · ESTÁTICA (solo iguala ambos lados) DESPUÉS, si la dinámica fracasa.",
   ["MIR 2020 #56: «estática antes que dinámica» = FALSO"])
case(D, T + " caso", "Caso (MIR 2023 #61, reescrita) · Sobre los injertos cutáneos, señale la INCORRECTA: (Fallaste el 12 dic)",
     ["A) El tejido de granulación, por su rica vascularización, es un buen lecho para injertar","B) Se clasifican en IPP (solo epidermis) e IPT (epidermis y dermis)","C) Sufren contracción al extraerlos y después de injertarlos","D) Diabetes, tabaco y vasculopatía periférica favorecen la pérdida del injerto"],
     "B) INCORRECTA: el IPP NO es solo epidermis; lleva epidermis + PARTE de la dermis (el IPT, toda la dermis).",
     ["❌ C (la que marcaste) es VERDADERA: todos los injertos se contraen al sacarlos (primaria) y ya puestos (secundaria).",
      "❌ A verdadera: la granulación está muy vascularizada → buen lecho («injertable»).", "❌ D verdadera: peor riego → más pérdidas.",
      "Truco: en las «señale la incorrecta», busca la definición mal dada: «solo epidermis» es la trampa."],
     pista="IPP = epidermis + PARTE de la dermis (nunca «solo epidermis»).")
case(D, T + " caso", "Caso (MIR 2024 #57, reescrita) · Varón de 58 años con un defecto extenso en la región cervical posterior tras resecar un tumor. ¿Qué colgajo NO podría usarse? (Fallaste el 12 dic)",
     ["A) ALT fasciocutáneo de muslo, PEDICULADO","B) Dorsal ancho LIBRE con isla cutánea","C) Trapecio PEDICULADO (musculocutáneo)","D) SCIP LIBRE"],
     "A) ALT PEDICULADO: un pediculado solo llega a zonas PRÓXIMAS; desde el muslo es imposible llegar al cuello.",
     ["Razonamiento: 1) ¿es libre? → puede ir a CUALQUIER sitio (B y D sí valen); 2) ¿es pediculado? → ¿está cerca? trapecio sí (C), muslo no (A).",
      "❌ D (la que marcaste): el SCIP es LIBRE (microcirugía) → llega al cuello; no hace falta saber si es habitual."],
     pista="Libre = a cualquier sitio · Pediculado = solo cerca.")
case(D, T + " caso", "Caso (MIR 2020 #55, reescrita) · Varón de 71 años con prótesis de rodilla infectada y material expuesto en la CARA INTERNA de la rodilla tras desbridar. ¿Colgajo locorregional indicado? (Fallaste el 12 dic)",
     ["A) TRAM basado en la epigástrica inferior profunda","B) Gastrocnemio medial basado en la arteria sural medial","C) ALT basado en la rama descendente de la circunfleja femoral lateral","D) Radial fasciocutáneo basado en perforantes radiales"],
     "B) GASTROCNEMIO MEDIAL: colgajo pediculado que se rota a la cara interna de la rodilla (prótesis infectadas, artritis séptica, fracturas de meseta tibial).",
     ["❌ C (la que marcaste): el ALT pediculado (a flujo reverso) llega a la cara EXTERNA o la rótula, no a la interna (por eso la pregunta se anuló, pero la respuesta a marcar era el gastrocnemio).",
      "❌ A y D: abdomen y antebrazo están lejos → como LOCORREGIONALES no llegan."],
     pista="Cara interna de la rodilla → gastrocnemio medial (sural medial).")
save('cards_DG_T52_B1.json'); print(len(cards))
