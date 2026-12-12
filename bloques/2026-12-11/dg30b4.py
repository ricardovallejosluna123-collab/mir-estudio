# -*- coding: utf-8 -*-
# DG T30 B4 CCR II tratamiento (corregido sáb 12, 03:37): teórica 4 ✅; 1, 2, 3, 5, 6 incompletas; casos 2/8 + 12 dudosa (fallos 9, 10, 11, 13, 14).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"CCR":"cáncer colorrectal","QT":"quimioterapia","RT":"radioterapia","TC":"tomografía computarizada","CEA":"antígeno carcinoembrionario",
 "MSI":"inestabilidad de microsatélites","MMR":"proteínas reparadoras del ADN (mismatch repair)","5-FU":"5-fluorouracilo",
 "FOLFOX":"5-FU + leucovorina + oxaliplatino","CAPOX":"capecitabina + oxaliplatino","FOLFIRI":"5-FU + leucovorina + irinotecán",
 "DPD":"dihidropirimidina deshidrogenasa","VEGF":"factor de crecimiento del endotelio vascular","EGFR":"receptor del factor de crecimiento epidérmico",
 "PD-1":"receptor de muerte programada 1","HTA":"hipertensión arterial","TNM":"tumor, ganglios, metástasis"})
D = "MIR::Digestivo::(Top 01) T30 Tumores del intestino delgado y grueso::B4 CCR tratamiento"
T = "DG_T30 B4"
c2(D, T, "Cirugía del CCR de colon: ¿de qué depende el tipo de resección? ¿Qué se hace en ciego/ascendente, transverso proximal, ángulo esplénico/descendente y unión rectosigmoidea? Principios oncológicos.",
   "Depende de la LOCALIZACIÓN, NO del estadio · CIEGO/ASCENDENTE: HEMICOLECTOMÍA DERECHA · TRANSVERSO PROXIMAL: hemicolectomía derecha AMPLIADA · ÁNGULO ESPLÉNICO/DESCENDENTE: HEMICOLECTOMÍA IZQUIERDA · RECTOSIGMA: SIGMOIDECTOMÍA · Principios: márgenes amplios + LINFADENECTOMÍA reglada (≥ 12 ganglios) + resección EN BLOQUE si invade órganos.",
   ["La cirugía es el ÚNICO tratamiento curativo", "La linfadenectomía da la N → decide la QT: nunca se omite (MIR 2026 #99: «no hace falta linfadenectomía» = FALSO)",
    "Laparoscopia: misma supervivencia, menos dolor → gold standard si es factible",
    "El 12 dic dijiste solo «depende de la localización»: faltaron las cirugías de cada tramo"],
   img=["DG_T30_fig3_clinica_localizacion.png"])
c2(D, T, "Cirugía del cáncer de RECTO según tercio (superior, medio, inferior) y objetivo de la escisión total del mesorrecto.",
   "SUPERIOR (> 10 cm): RESECCIÓN ANTERIOR · MEDIO (5-10 cm): RESECCIÓN ANTERIOR BAJA + ILEOSTOMÍA DE PROTECCIÓN · INFERIOR (< 5 cm): AMPUTACIÓN ABDOMINOPERINEAL DE MILES → COLOSTOMÍA PERMANENTE · Mesorrecto (recto medio-inferior): DISMINUIR LAS RECURRENCIAS LOCALES.",
   ["Escisión total del mesorrecto: grasa y ganglios perirrectales con márgenes laterales y circunferenciales (MIR 2021 #157)",
    "Microcirugía endoscópica transanal: T1-T2 SIEMPRE N0, a 2-20 cm del margen anal, o no aptos; no quita ganglios → más recidiva local"],
   img=["DG_T30_fig7_algoritmo_recto.png"], mnemo="Arriba anastomoso, en medio protejo, abajo amputo.")
c2(D, T, "Cirugía URGENTE del CCR: obstrucción y perforación (y la opción no quirúrgica en la obstrucción de colon izquierdo).",
   "OBSTRUCCIÓN: resección con anastomosis si se puede; si no, en 2 tiempos (HARTMANN) · PERFORACIÓN: resección + OPERACIÓN DE HARTMANN · Obstrucción de colon IZQUIERDO: PRÓTESIS (STENT) como puente a cirugía programada o paliativa.",
   ["Hartmann: se quita el tramo, colostomía + muñón rectal cerrado; se reconecta meses después",
    "Porqué: no se anastomosa en un abdomen sucio o un colon dilatado (la sutura se suelta)", "El 12 dic faltó el Hartmann en la perforación"])
c2(D, T, "Radioterapia en el CCR: en qué tumores, en qué momento, en qué estadios y con qué objetivo.",
   "SOLO en el RECTO · PREOPERATORIA (neoadyuvante), con QT · recto localmente avanzado: T3-T4 y/o N+ · objetivo: BAJAR LA RECURRENCIA LOCORREGIONAL.",
   ["En el COLON nunca hay RT (MIR 2018 #186: «RT por tener ganglios» en un sigma = FALSO)"],
   img=["DG_T30_fig7_algoritmo_recto.png"], trampa="«T3-T4 y/o N+» es la indicación de RT en RECTO, no la de QT adyuvante: el 12 dic las mezclaste.")
c2(D, T, "QT ADYUVANTE del CCR: estadio I, II, III; los 6 factores de mal pronóstico del estadio II; estadio II con MSI; esquema y tiempos.",
   "I: NO · II: solo con factores de mal pronóstico · III (N+): SIEMPRE · Factores: INVASIÓN micro/linfovascular o PERINEURAL, T4, CEA ELEVADO prequirúrgico, debut con PERFORACIÓN u OBSTRUCCIÓN, POBREMENTE DIFERENCIADO, < 12 GANGLIOS · II con MSI: NO (riesgo de recaída muy bajo) · FOLFOX o CAPOX, empezar < 8 SEMANAS, 3-6 MESES.",
   ["Sin biológicos en adyuvancia (anti-EGFR y bevacizumab son del estadio IV)",
    "El 12 dic pusiste «T3-T4 y/o N+» (eso es la RT del recto) y faltó el esquema FOLFOX/CAPOX; los 4 factores que diste estaban bien"],
   img=["DG_T30_fig6_manejo_CCR.png"])
c2(D, T, "Ficha de grupo: fluoropirimidinas (5-FU, capecitabina), oxaliplatino e irinotecán; qué enzima hay que estudiar antes y por qué.",
   "FLUOROPIRIMIDINAS: base falsa del ADN → la célula no copia su ADN (5-FU iv, capecitabina oral) · OXALIPLATINO: platino, une las hebras del ADN · IRINOTECÁN: inhibe la TOPOISOMERASA I · Estudiar DPD antes: su déficit (3-5 %) → toxicidad grave por fluoropirimidinas (MIR 24, 153).",
   ["Combinaciones: FOLFOX, CAPOX, FOLFIRI, FOLFOXIRI"])
c2(D, T, "Ficha de grupo: bevacizumab vs cetuximab/panitumumab (diana, mecanismo, efecto adverso típico y requisito).",
   "BEVACIZUMAB = ANTI-VEGF: antiangiogénico (el tumor se queda sin vasos) · EA: HEMORRAGIAS, HTA, accidentes vasculares · CETUXIMAB/PANITUMUMAB = ANTI-EGFR: tapan el receptor de «crece» · EA: ERUPCIÓN ACNEIFORME (cara y tronco) · requisito: RAS (KRAS y NRAS) NATIVO (y BRAF nativo).",
   ["Porqué el requisito: RAS y BRAF están por DEBAJO del EGFR; si están mutados la señal sigue encendida aunque tapes el receptor",
    "Analogía: EGFR = interruptor, RAS = cable en cortocircuito → apagar el interruptor no apaga la luz",
    "El 12 dic faltó la HTA del bevacizumab y no sabías cómo se elige entre ellos (ver tarjeta de detección rápida)"])
c2(D, T, "🔎 Flujograma: ¿qué tratamiento sistémico lleva un CCR según estadio y biomarcadores? (estadio I, II, III, IV con MSI, IV con RAS/BRAF mutado, IV nativo izquierdo, IV nativo derecho)",
   "I → nada · II sin factores (o con MSI) → nada · II con factores / III → FOLFOX o CAPOX (sin biológicos) · IV + MSI → ANTI-PD-1 (pembrolizumab/nivolumab) en monoterapia · IV + RAS o BRAF MUTADO → QT + BEVACIZUMAB · IV nativo + colon IZQUIERDO → QT + ANTI-EGFR · IV nativo + colon DERECHO → QT + BEVACIZUMAB.",
   ["Orden de preguntas en el estadio IV: 1) ¿MSI? → inmunoterapia · 2) ¿RAS/BRAF mutado? → bevacizumab · 3) nativo → ¿lado? izquierdo anti-EGFR, derecho bevacizumab",
    "Metástasis resecables (o que se vuelven resecables con QT) → además, cirugía"],
   det="MSI → anti-PD-1 · Mutado o derecho → bevacizumab · Nativo e izquierdo → anti-EGFR · Adyuvancia → FOLFOX/CAPOX sin biológico",
   mnemo="Mutado o derecho → bevacizumab; nativo e izquierdo → anti-EGFR.")
c2(D, T, "🔎 Detección rápida: las 3 llaves para poder dar un anti-EGFR (cetuximab/panitumumab) en el CCR.",
   "1) ESTADIO IV (nunca adyuvancia ni neoadyuvancia) · 2) RAS (KRAS y NRAS) y BRAF NATIVOS · 3) colon IZQUIERDO (sin MSI, que iría a inmunoterapia).",
   ["Si falla una llave → bevacizumab (o FOLFOX solo en adyuvancia)", "El recto se trata igual que el colon a efectos de QT"],
   pista="Anti-EGFR = IV + nativo + izquierdo.")
c2(D, T, "CCR metastásico: metástasis resecables, terapia conversiva, metástasis irresecables y ¿trasplante hepático?",
   "RESECABLES → resecarlas (supervivencia 30-40 % a 5 años) · TERAPIA CONVERSIVA: QT para volver resecables metástasis que no lo eran y luego operarlas · IRRESECABLES → QT PALIATIVA · Trasplante hepático: NO.",
   ["Requisito: tumor primario sin síntomas (obstrucción, sangrado, perforación)",
    "Si ambas cirugías son poco agresivas (hemicolectomía derecha + resección segmentaria hepática) → en el mismo acto",
    "Otras: termoablación, RT estereotáxica, quimio/radioembolización", "El 12 dic faltó la terapia conversiva"])
c2(D, T, "Pronóstico del CCR: supervivencia global y por estadio a 5 años; otros factores de mal pronóstico.",
   "Global 61 % · I: 95-100 % · II: 70-85 % · III: 50-70 % · IV: 5-15 % · Mal pronóstico: colon DERECHO, BRAF MUTADO, edad, perforación/obstrucción, comorbilidad, poca diferenciación, invasión vascular, CEA basal alto, aneuploidía, p53.",
   ["El factor principal es el ESTADIO (TNM)", "MSI en estadio II = buen pronóstico"])
case(D, T + " caso", "Caso (MIR 2018 #78, reescrita) · Varón de 54 años con hematoquecia, tenesmo y heces más finas; adenocarcinoma de sigma sin metástasis, operado. ¿Qué dato es de mal pronóstico y obliga a valorar QT? (Fallaste el 12 dic)",
     ["A) Anemia ferropénica al diagnóstico","B) Padre con CCR","C) El gran tamaño de la lesión primaria","D) Tumor adherido a la vejiga y perforado"],
     "D) PERFORACIÓN / ADHESIÓN a órganos vecinos (= T4 + perforación): son factores de mal pronóstico → QT adyuvante.",
     ["❌ C (la que marcaste): el TAMAÑO no es factor pronóstico en el CCR; lo que cuenta es la PROFUNDIDAD (T) y los ganglios (N).",
      "❌ A: la anemia es un SÍNTOMA de alarma, no un factor pronóstico.", "❌ B: los antecedentes familiares son factor de RIESGO de tener CCR, no de pronóstico."],
     pista="CCR: pronóstico = profundidad, ganglios, perforación; el tamaño no cuenta.")
case(D, T + " caso", "Caso (MIR 2018 #186, reescrita) · Mujer de 63 años operada de adenocarcinoma de sigma T4 N1 (3/28 ganglios) M0. ¿Siguiente paso? (Fallaste el 12 dic)",
     ["A) Estudiar KRAS y NRAS para añadir un anti-EGFR si son nativos","B) QT con bevacizumab si KRAS está mutado","C) QT con fluorouracilo y oxaliplatino","D) RT por la afectación ganglionar"],
     "C) Estadio III (N+) → QT ADYUVANTE con FOLFOX/CAPOX, SIN biológicos.",
     ["❌ A (la que marcaste): los anti-EGFR solo se usan en el ESTADIO IV; en adyuvancia no se estudia RAS para esto.",
      "❌ B: bevacizumab también es solo del estadio IV.", "❌ D: en el COLON no hay RT (solo recto, y preoperatoria)."],
     pista="Estadio III = FOLFOX/CAPOX; biológicos solo en el IV.")
case(D, T + " caso", "Caso (MIR 2024 #203, reescrita) · Varón de 59 años con cáncer de colon y metástasis hepáticas y pulmonares. ¿Qué determinaciones moleculares se piden antes del tratamiento sistémico? (Fallaste el 12 dic)",
     ["A) EGFR, KRAS, NRAS, proteínas reparadoras y HER2","B) KRAS, NRAS, BRAF y proteínas reparadoras","C) EGFR, KRAS, NRAS, BRAF y proteínas reparadoras","D) KRAS, NRAS, BRAF, proteínas reparadoras y PI3K"],
     "B) KRAS, NRAS, BRAF y proteínas reparadoras (MMR/MSI).",
     ["Para qué: RAS → ¿sirve el anti-EGFR? · BRAF V600E → si mutado no responde a anti-EGFR y es de mal pronóstico · MMR/MSI → inmunoterapia.",
      "❌ C y A (tus dudas): el EGFR NO se determina: es la diana del fármaco y lo que decide si funciona es lo que hay DEBAJO (RAS/BRAF). Además HER2 (A) no es obligatorio.",
      "❌ D: PI3K no se pide de rutina.", "Truco: si una opción incluye «EGFR», descártala."])
case(D, T + " caso", "Caso (MIR 2025 #143, reescrita) · Mujer de 52 años con CCR metastásico irresecable, RAS nativo, con pérdida de expresión de proteínas reparadoras (MSI alta). ¿Tratamiento de elección en 1.ª línea? (Dudaste entre B y D el 12 dic)",
     ["A) QT + anti-EGFR","B) Inmunoterapia anti-PD-1 en monoterapia","C) QT sola","D) QT + anti-VEGF"],
     "B) ANTI-PD-1 (pembrolizumab o nivolumab) en monoterapia: el CCR metastásico con MSI va a INMUNOTERAPIA en 1.ª línea, sea Lynch o esporádico.",
     ["Porqué: la MSI produce proteínas muy anómalas → el sistema inmune las reconoce; quitando el freno PD-1 los linfocitos T atacan el tumor.",
      "❌ D (tu otra duda): QT + bevacizumab sería si NO hubiera MSI y RAS/BRAF estuvieran mutados (o colon derecho).",
      "❌ A: el «RAS nativo» es el distractor hacia anti-EGFR; la MSI manda antes.", "❌ C: la QT queda para si no responde a inmunoterapia.",
      "No hace falta medir PD-1."],
     pista="CCR metastásico + MSI → pembrolizumab.")
case(D, T + " caso", "Caso (MIR 2019 #215, reescrita) · ¿En cuál de estas situaciones está indicado un anti-EGFR (cetuximab/panitumumab)? (Fallaste el 12 dic)",
     ["A) Adyuvancia de un cáncer de colon estadio III con sobreexpresión de EGFR","B) Neoadyuvancia con RT de un cáncer de recto estadio III con KRAS mutado","C) Adyuvancia con QT de un cáncer de recto estadio II-III con sobreexpresión de EGFR","D) CCR estadio IV de colon izquierdo sin mutaciones en KRAS ni NRAS"],
     "D) Anti-EGFR = ESTADIO IV + RAS (KRAS y NRAS) NATIVO (+ colon izquierdo).",
     ["❌ B (la que marcaste): falla dos llaves: no es estadio IV y KRAS está MUTADO (con KRAS mutado el anti-EGFR nunca sirve).",
      "❌ A y C: adyuvancia (estadios II-III) → nunca biológicos; la «sobreexpresión de EGFR» es un distractor (no se mide).",
      "El recto se trata igual que el colon a efectos de QT."],
     pista="Anti-EGFR = IV + nativo + izquierdo.")
case(D, T + " caso", "Caso (MIR 2017 #214, reescrita) · Varón de 67 años, buen estado general, operado hace 3 años de adenocarcinoma de colon; ahora metástasis hepáticas múltiples en todos los segmentos; KRAS mutado. ¿Tratamiento inicial? (Fallaste el 12 dic)",
     ["A) Trasplante hepático","B) QT con cetuximab","C) QT con esquema FOLFOX","D) Solo tratamiento paliativo de síntomas, sin QT"],
     "C) FOLFOX (QT paliativa; lo ideal, asociada a bevacizumab por ser KRAS mutado).",
     ["Paso a paso: 1) metástasis en TODOS los segmentos → IRRESECABLES (no cirugía); 2) KRAS mutado → NO anti-EGFR; 3) buen estado general → sí QT.",
      "❌ D (tu duda): con buen estado general no se renuncia a la QT, que alarga la supervivencia.",
      "❌ B (tu otra duda): cetuximab con KRAS mutado no funciona.", "❌ A: el trasplante hepático no se indica en metástasis de CCR."],
     pista="Metástasis irresecables + KRAS mutado + buen estado → FOLFOX (± bevacizumab).")
save('cards_DG_T30_B4.json'); print(len(cards))
