# -*- coding: utf-8 -*-
# DG T30 B2 CCR hereditario (corregido 11 dic madrugada): teóricas 2 y 6 ✅, 1, 3 y 5 incompletas, 4 mal; casos 5/7 (fallos 10 y 11; dudosas 7, 8, 12, 13 acertadas).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"CCR":"cáncer colorrectal","PAF":"poliposis adenomatosa familiar","PAFA":"PAF atenuada","HAD":"herencia autosómica dominante",
 "MMR":"genes reparadores del ADN","MSI":"inestabilidad de microsatélites","SNC":"sistema nervioso central",
 "HCEPR":"hipertrofia congénita del epitelio pigmentario de la retina","IHQ":"inmunohistoquímica","AINE":"antiinflamatorios no esteroideos"})
D = "MIR::Digestivo::(Top 01) T30 Tumores del intestino delgado y grueso::B2 CCR hereditario"
T = "DG_T30 B2"
c2(D, T, "PAF: gen y cromosoma, herencia, número de pólipos, dónde predominan y la regla mnemotécnica del manual.",
   "Gen APC (cromosoma 5) · HAD (30 % de novo) · > 100 adenomas (cientos o miles, < 1 cm) · sobre todo COLON IZQUIERDO y RECTO · «PÓLIPOS – PUBERTAD · CÁNCER – CUARENTA años».",
   ["< 1 % de los CCR", "Diagnóstico: clínico (> 100 adenomas) + mutación de APC (> 90 %)",
    "El 10 dic faltó la regla y mezclaste: lo de < 1 cm es el TAMAÑO DE LOS PÓLIPOS, no del cáncer"],
   img=["DG_T30_reglas_PAF_TURCOT.png"], mnemo="Pólipos – Pubertad · Cáncer – Cuarenta.")
c2(D, T, "PAF: 2.ª y 3.ª causa de muerte, cribado que obliga la 2.ª y manifestación ocular típica.",
   "2.ª: ADENOMAS/ADENOCARCINOMA DE DUODENO → ENDOSCOPIA ALTA desde los 25 años · 3.ª: TUMORES DESMOIDES · Ocular: HCEPR (MIR 16, 68; MIR 2025 #209).",
   ["1.ª causa: el CCR", "Otras: osteomas, quistes epidermoides, fibromas; cáncer de tiroides y páncreas, SNC, hepatoblastoma (40 % tienen manifestaciones extracolónicas)"])
c2(D, T, "Síndrome de GARDNER vs síndrome de TURCOT (y qué tumor del SNC da APC y cuál Lynch).",
   "GARDNER = PAF + OSTEOMAS + tumores de partes blandas (DESMOIDES, fibromas, quistes epidermoides) · TURCOT = PAF o Lynch + tumores del SNC: APC → MEDULOBLASTOMA · Lynch → GLIOBLASTOMA.",
   ["El 10 dic olvidaste los OSTEOMAS del Gardner (salen en el MIR 2025 #209: osteomas mandibulares)"],
   img=["DG_T30_reglas_PAF_TURCOT.png"], mnemo="TURCOT → SNC (CABEZA DE TURCO).")
c2(D, T, "Síndrome de LYNCH: herencia, los 4 genes, mecanismo, localización típica y tipo I vs tipo II.",
   "HAD · genes MMR: MLH1, MSH2, MSH6 y PMS2 · no se reparan los errores del ADN → se acumulan en los MICROSATÉLITES = MSI → secuencia adenoma-carcinoma MÁS RÁPIDA · colon DERECHO, tumores metacrónicos · TIPO I: solo CCR · TIPO II: CCR + extracolónicos, el más frecuente ENDOMETRIO (también ovario, estómago, vía urinaria, biliar, intestino delgado, cerebro).",
   ["El CCR hereditario más frecuente: 2 % de los CCR; riesgo de CCR 50-80 %, endometrio 25-60 %",
    "Pocos pólipos (< 10), pero de alto poder de malignización", "Muir-Torre = Lynch + neoplasias sebáceas de la piel",
    "El 10 dic mezclaste el tipo I/II con datos de la PAF (> 100 pólipos, pubertad, 40 años): eso es PAF, NO Lynch"],
   img=["DG_T30_tabla2_CCR_hereditario.png"], trampa="«Lynch: autosómico recesivo» o «progresión más lenta» → FALSO (MIR 2019 #52, MIR 2020 #131).")
c2(D, T, "Criterios de ÁMSTERDAM y cribado UNIVERSAL de Lynch: qué se hace a todo CCR y qué paso sigue si sale alterado.",
   "ÁMSTERDAM (todos): 3 familiares con tumor del espectro Lynch (uno de 1.er grado de los otros 2) · 2 generaciones seguidas · 1 diagnosticado antes de los 50 · CRIBADO UNIVERSAL: MSI o IHQ de las proteínas MMR en TODO CCR → si está alterado NO es diagnóstico → ESTUDIO DE MUTACIÓN GERMINAL.",
   ["El 15 % de los CCR esporádicos tienen MSI (mutación somática)", "Lynch tipo X: cumple Ámsterdam sin MSI ni mutación · Lynch-like: MSI sin mutación germinal",
    "El 10 dic faltó el paso siguiente: el estudio germinal"], mnemo="Ámsterdam 3-2-1.")
c2(D, T, "Cribado en portadores de LYNCH (colon, endometrio, estómago) (MIR 2026 #153).",
   "COLONOSCOPIA cada 1-2 AÑOS desde los 20-25 años (o antes si el familiar más joven tuvo el cáncer muy pronto) · ECOGRAFÍA TRANSVAGINAL desde los 30-35 · endoscopia alta en familias seleccionadas + erradicar H. pylori.",
   ["Familiares: buscar la mutación del caso índice en los de 1.er grado", "Así lo preguntó el MIR 2026 #153: los distractores eran «cada 10 años desde los 50» (población general) y «cada 5 años desde los 40» (poliposis serrada / familiar de CCR)"])
c2(D, T, "PAF: tratamiento de elección y edad; seguimiento; PAF atenuada.",
   "Cirugía SIEMPRE antes de los 25 años: PROCTOCOLECTOMÍA con RESERVORIO ILEAL y anastomosis ILEOANAL (alternativa: colectomía + anastomosis ileorrectal, vigilando el recto cada 6-12 meses) · PAFA: más tardía, menos pólipos, COLON DERECHO, cáncer a los 50-60, tratamiento sobre todo ENDOSCÓPICO.",
   ["AINE (sulindac, celecoxib) hacen regresar adenomas pero NO están en las guías como quimioprevención (MIR 11, 37)"])
c2(D, T, "Poliposis HAMARTOMATOSAS: Peutz-Jeghers, poliposis juvenil y Cowden (dato llave de cada una).",
   "PEUTZ-JEGHERS: hamartomas en INTESTINO DELGADO (> colon) → INVAGINACIÓN, PIGMENTACIÓN PERIORIFICIAL (labios, mucosa oral), cáncer de colon, MAMA, PÁNCREAS · JUVENIL: niños, rectosigma, malformaciones congénitas · COWDEN (PTEN): cáncer de mama, tiroides y endometrio.",
   ["Peutz-Jeghers: cribado con endoscopia alta y baja, cápsula, ecoendoscopia pancreática y examen ginecológico"],
   pista="Manchas en los labios + invaginación de intestino delgado = Peutz-Jeghers.")
c2(D, T, "Síndrome de POLIPOSIS SERRADA: criterios OMS y seguimiento.",
   "≥ 5 serrados proximales al sigma (2 > 10 mm) · o ≥ 20 serrados en todo el colon · o ≥ 1 proximal + familiar de 1.er grado afecto · Seguimiento: CROMOENDOSCOPIA ANUAL resecando todo; familiares: colonoscopia cada 5 años desde los 40.")
c2(D, T, "🎁 Sorpresa (MIR 2024 #129, reescrita) · ¿Qué gen puede estar mutado en familias con cáncer de colon en generaciones sucesivas: RAS, p53, BRCA1 o MLH1?",
   "MLH1 (síndrome de Lynch).",
   ["RAS y p53: mutaciones SOMÁTICAS frecuentes en el CCR (p53 germinal = Li-Fraumeni)", "BRCA1: mama y ovario hereditario"])
case(D, T + " caso", "Caso (MIR 2019 #52, reescrita) · Sobre la carcinogénesis del CCR, señale la INCORRECTA. (Fallaste el 10 dic)",
     ["A) La alteración de las proteínas MMR produce MSI; ocurre en ~15 % de los CCR esporádicos y en los de Lynch","B) El CCR hereditario no polipósico se asocia a mutaciones germinales en genes reparadores (MLH1, MSH2, MSH6, PMS2)","C) Las mutaciones germinales de APC se asocian a la poliposis adenomatosa familiar","D) El CCR hereditario no polipósico se hereda de forma autosómica recesiva"],
     "D) FALSA: el Lynch es autosómico DOMINANTE.",
     ["❌ B (la que marcaste) es VERDADERA: son exactamente los 4 genes MMR del Lynch.",
      "A y C también son verdaderas.", "Pregunta de «la incorrecta»: busca el error de herencia (recesivo) o de velocidad (más lenta)."])
case(D, T + " caso", "Caso (propia) · Varón de 71 años sin antecedentes familiares, operado de un adenocarcinoma de sigma; en el cribado universal la IHQ muestra pérdida de MLH1. ¿Qué es lo correcto? (Fallaste el 10 dic)",
     ["A) Diagnosticar síndrome de Lynch y empezar el cribado en sus hijos","B) Descartar Lynch, porque no cumple los criterios de Ámsterdam","C) Solicitar el estudio de mutaciones germinales antes de hablar de Lynch","D) No hacer nada más: la pérdida de MLH1 solo tiene valor pronóstico"],
     "C) ESTUDIO GERMINAL: la IHQ/MSI alterada NO es diagnóstica de Lynch.",
     ["El 15 % de los CCR esporádicos tienen MSI por mutación SOMÁTICA (en un anciano sin familia es lo más probable).",
      "❌ B (la que marcaste): los criterios de Ámsterdam ya no se usan para descartar; hoy se criba a TODO CCR y se confirma con el estudio germinal.",
      "❌ A: no se diagnostica Lynch sin mutación germinal.", "❌ D: la MSI/IHQ sirve para buscar Lynch (y predice respuesta a inmunoterapia)."],
     pista="IHQ/MSI alterada → estudio germinal, nunca diagnóstico directo.")
case(D, T + " caso", "Caso (MIR 2025 #1, reescrita) · Mujer de 42 años con cáncer de endometrio recién diagnosticado; árbol genealógico en la imagen. ¿Síndrome más probable? (Acertaste dudando el 10 dic)",
     ["A) Poliposis adenomatosa familiar","B) Síndrome de Lynch","C) Síndrome de cáncer de mama y ovario hereditario","D) Síndrome de Cowden"],
     "B) LYNCH: colon, ovario y endometrio en la rama paterna, 2 generaciones, todos < 50 años, transmisión padre → hija (HAD).",
     ["Cómo leer el árbol: cuadrado = varón, círculo = mujer, relleno = afectado, tachado = fallecido, flecha = la paciente (caso índice).",
      "Rama PATERNA: padre con cáncer de colon a los 47 · tía paterna con cáncer de ovario a los 49 · ella, endometrio a los 42 → 3 tumores del espectro Lynch, 2 generaciones, < 50 años: cumple Ámsterdam (el padre es de 1.er grado de las otras dos).",
      "Rama MATERNA: abuela con cáncer de mama a los 56 → es el DISTRACTOR hacia BRCA (opción C), pero está en la otra rama y el resto no es de mama/ovario.",
      "❌ A: la PAF no da endometrio ni ovario. ❌ D: Cowden da mama, tiroides y endometrio, no colon ni ovario."],
     fimg=["DG_T30_MIR2025_img1_arbol_genealogico.png"])
case(D, T + " caso", "Caso (propia) · Joven de 17 años con invaginación de yeyuno, manchas pardas en labios y mucosa oral desde la infancia, madre con cáncer de páncreas; enteroscopia con múltiples pólipos hamartomatosos en intestino delgado. ¿Diagnóstico? (Acertaste sin saberlo el 10 dic)",
     ["A) Poliposis juvenil","B) Síndrome de Peutz-Jeghers","C) Síndrome de Cronkhite-Canada","D) PAF atenuada"],
     "B) PEUTZ-JEGHERS: hamartomas de INTESTINO DELGADO + PIGMENTACIÓN PERIORIFICIAL + cáncer de páncreas en la familia.",
     ["Paso a paso: 1) pólipos HAMARTOMATOSOS → Peutz-Jeghers, juvenil o Cowden; 2) en INTESTINO DELGADO (causa la invaginación) → Peutz-Jeghers; 3) manchas en labios/boca = su sello.",
      "❌ A: la juvenil es de RECTOSIGMA, sin manchas.", "❌ C: Cronkhite-Canada no es hereditario y da alopecia y uñas distróficas (adultos).",
      "❌ D: la PAFA tiene ADENOMAS (no hamartomas) en el colon derecho."],
     pista="Labios manchados + invaginación de delgado = Peutz-Jeghers.")
save('cards_DG_T30_B2.json'); print(len(cards))
