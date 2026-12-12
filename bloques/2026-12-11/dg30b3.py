# -*- coding: utf-8 -*-
# DG T30 B3 CCR I (corregido sáb 12, 02:55): teórica 3 ✅; 1, 2, 4, 5, 6 incompletas; casos 5/7 (fallos 7 → D, 9 → «D o B»).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"CCR":"cáncer colorrectal","TSOH":"test de sangre oculta en heces (inmunológico)","AF":"antecedentes familiares","AP":"antecedentes personales",
 "TNM":"tumor, ganglios (node), metástasis","EII":"enfermedad inflamatoria intestinal","AAS":"ácido acetilsalicílico","AINE":"antiinflamatorios no esteroideos",
 "PAF":"poliposis adenomatosa familiar","TC":"tomografía computarizada","RM":"resonancia magnética","PET":"tomografía por emisión de positrones",
 "Hb":"hemoglobina","VCM":"volumen corpuscular medio","CEA":"antígeno carcinoembrionario"})
D = "MIR::Digestivo::(Top 01) T30 Tumores del intestino delgado y grueso::B3 CCR clinica diagnostico y cribado"
T = "DG_T30 B3"
c2(D, T, "CCR: lugar en incidencia y mortalidad en España (global) y etiopatogenia en porcentajes.",
   "1.º en INCIDENCIA global · 2.º en MORTALIDAD (tras pulmón) · 69 % esporádico · 25 % agregación familiar · 2 % Lynch · 1 % PAF · 1 % EII.",
   ["Más frecuente en varones", "Hombres: 2.º en incidencia (tras próstata) · Mujeres: 2.º (tras mama); en mortalidad, 3.º en mujeres (pulmón, mama, colorrectal)",
    "~30 % se diagnostica en fase avanzada"], img=["DG_T30_tabla3_incidencia_mortalidad.png"])
c2(D, T, "CCR: factores de riesgo (y el dato de familiares que DUPLICA el riesgo) y factores protectores.",
   "RIESGO: EDAD > 50 (el principal), varón, síndromes hereditarios, AF/AP de CCR o adenomas, EII, RT abdominal, tabaco, URETEROSIGMOIDOSTOMÍA, carne roja/procesada · DUPLICA: 1 familiar de 1.er grado < 60 años o 2 familiares de 1.er grado · PROTECTORES: ejercicio, fibra/calcio/omega 3, AAS/AINE.",
   ["AAS: reduce riesgo y mortalidad, pero la Asociación Española de Gastroenterología NO lo recomienda de forma sistemática (sangrados); posible en 50-59 años con enfermedad cardiovascular",
    "Incidencia en aumento entre 40-50 años (colon izquierdo y recto)"])
c2(D, T, "Bacteriemia o endocarditis por Streptococcus gallolyticus (S. bovis): ¿factor de riesgo de CCR? ¿Qué hay que hacer?",
   "NO es factor de riesgo: es CONSECUENCIA de una neoplasia ya establecida → COLONOSCOPIA obligada.",
   ["Mecanismo: el tumor rompe la mucosa y la bacteria del colon pasa a la sangre"],
   pista="Endocarditis por S. gallolyticus → colonoscopia.", det="Endocarditis + S. gallolyticus + anciano sin clínica digestiva = buscar CCR")
c2(D, T, "CCR: tipo histológico, localización por orden de frecuencia (4) y morfología del colon derecho vs izquierdo.",
   "ADENOCARCINOMA (~95 %; mucinoso hasta 15 %) · 1) RECTO-SIGMA (sobre todo sigma) 2) CIEGO Y COLON ASCENDENTE 3) transverso 4) descendente · Derecho VEGETANTE · Izquierdo ESTENOSANTE.",
   ["El 12 dic pusiste «ciego-transverso» en el 2.º puesto: es CIEGO y ASCENDENTE (colon derecho)",
    "El 12 dic faltó la morfología: vegetante a la derecha, estenosante a la izquierda"], img=["DG_T30_fig3_clinica_localizacion.png"])
c2(D, T, "CCR: vía de diseminación y órgano de metástasis más frecuente; excepción del tercio inferior del recto.",
   "HEMATÓGENA (porta) → HÍGADO · Tercio INFERIOR del RECTO drena directo a la CAVA → metástasis en PULMÓN o HUESO sin pasar por el hígado (MIR).")
c2(D, T, "Estadios I-IV del CCR según TNM.",
   "I: T1-T2 (hasta la MUSCULAR PROPIA incluida) N0 M0 · II: T3-T4 (SEROSA u órganos vecinos) N0 M0 · III: CUALQUIER T con N+ · IV: M+.",
   ["Regla: la N manda sobre la T (con ganglio → III aunque sea T1)", "Así lo preguntamos: T3 N0 M0 (llega a serosa, 0/16 ganglios) = estadio II"])
c2(D, T, "Clínica del CCR según localización: ciego/ascendente, sigma/colon izquierdo y recto (con su porqué).",
   "CIEGO/ASCENDENTE: ANEMIA FERROPÉNICA crónica · SIGMA/IZQUIERDO: RECTORRAGIA/HEMATOQUECIA + CAMBIO DEL RITMO (estreñimiento o falsa diarrea) → OBSTRUCCIÓN · RECTO: TENESMO, URGENCIA, rectorragia, moco y sangre, HECES ACINTADAS.",
   ["Porqué: derecha = luz ancha y heces líquidas → sangra oculto sin obstruir · izquierda = luz estrecha y heces sólidas → obstruye y la sangre se ve",
    "Esporádico: 60-80 años; hereditario < 50", "El 12 dic faltaron las heces acintadas del recto"],
   img=["DG_T30_fig3_clinica_localizacion.png"], mnemo="La derecha desangra, la izquierda impide el paso.")
c2(D, T, "Complicación más frecuente del CCR y lugar donde más se perfora el colon (y por qué ahí).",
   "OBSTRUCCIÓN (la más frecuente) · se perfora sobre todo en el CIEGO, esté donde esté el tumor · 2.º lugar: el propio tumor.",
   ["Porqué: la obstrucción dilata el colon por encima; el ciego es el segmento más ancho → mayor tensión en su pared (ley de Laplace: tensión = presión × radio)",
    "Otras: perforación, abscesos, fístulas", "El 12 dic faltó el porqué (dilatación proximal)"],
   pista="Obstrucción de sigma + ciego muy dilatado (> 12 cm) → riesgo de perforación en ciego.")
c2(D, T, "Recuerda (MIR 14, 82): varón o mujer posmenopáusica con anemia ferropénica sin clínica digestiva → ¿qué prueba primero y cuál después?",
   "COLONOSCOPIA primero (descartar CCR) → si es normal, GASTROSCOPIA (neoplasia gástrica).",
   ["Trampas: dar hierro y esperar, empezar por la gastroscopia o pedir TSOH (el TSOH es de cribado en ASINTOMÁTICOS; una anemia ferropénica ya es motivo de estudio directo)",
    "Mujer joven que menstrúa: causa ginecológica más probable",
    "Valores: Hb varón 13-17 / mujer 12-15 g/dL · VCM 80-100 fL · ferritina 30-300 ng/mL"],
   img=["DG_T30_recuerda_anemia_ferropenica.png"], det="Varón mayor + anemia microcítica + ferritina baja = colonoscopia (CCR derecho)")
c2(D, T, "Diagnóstico del CCR: prueba de elección (y por qué completa), extensión a distancia, estadificación local del recto y la imagen del enema opaco.",
   "COLONOSCOPIA CON BIOPSIA COMPLETA (buscar tumores SINCRÓNICOS) · Distancia: TC TORACOABDOMINOPÉLVICO con contraste · Local del recto (T y N): RM PÉLVICA = ELECCIÓN (ecoendoscopia, alternativa) · Enema opaco: «MANZANA MORDIDA» / «SERVILLETERO».",
   ["El 12 dic pusiste «ecoendoscopia o RM» como iguales: la RM pélvica es la de ELECCIÓN, con o sin contraste (MIR 26, 206)",
    "Cómo leer el enema: el contraste blanco se estrecha bruscamente en un segmento corto e irregular con bordes en escalón = tumor estenosante",
    "Ecoendoscopia: ganglio con la misma ecogenicidad que el tumor → probable N+",
    "CEA: no diagnostica; sirve para pronóstico y seguimiento (normal < 5 ng/mL)"],
   img=["DG_T30_fig4_enema_manzana.png","DG_T30_fig5_ecoendoscopia_recto.png"])
c2(D, T, "Cribado de CCR: niveles de riesgo, técnicas y el programa español (prueba, edades, periodicidad).",
   "BAJO (< 50 sin AF/AP): no cribado · MEDIO (≥ 50 sin AF/AP): población DIANA · ELEVADO (AF/AP): vigilancia específica · ESPAÑA: TSOH inmunológico BIENAL de 50 a 75 años · Colonoscopia cada 10 años = la de elección si los recursos fueran ilimitados.",
   ["TSOH: más falsos positivos con AAS + inhibidor de P2Y12 (clopidogrel, ticagrelor, prasugrel); TSOH positivo → colonoscopia",
    "76-85 años: individualizar · > 85: no", "El 12 dic faltó «BIENAL» (cada 2 años)",
    "MIR 2024 #191: edad de inicio en población general = 50 años (adelantar a 45 aún no es norma)"],
   img=["DG_T30_tabla4_screening.png"])
c2(D, T, "Tabla 4: cribado de CCR según familiares (2.º-3.er grado, 1 solo de 1.er grado, ≥ 2 de 1.er grado, Lynch, PAF).",
   "2.º-3.er grado o 1 SOLO de 1.er grado → como la población: TSOH a los 50 cada 2 años · ≥ 2 de 1.er grado → COLONOSCOPIA desde los 40 o 10 AÑOS ANTES del más joven, CADA 5 AÑOS · LYNCH → colonoscopia desde 20-25 (o 5 antes) cada 1-2 años · PAF → colonoscopia desde 10-15 años cada 1-2 años.",
   ["Se toma la edad MÁS TEMPRANA: padre 58 + hermano 46 → empezar a los 36", "El 12 dic faltaron «10 años antes del más joven» y «cada 5 años»"],
   img=["DG_T30_tabla4_screening.png"], mnemo="1 familiar = como todos; 2 familiares = colonoscopia a los 40 o 10 antes, cada 5.")
case(D, T + " caso", "Caso (MIR 2026 #206, reescrita) · Varón de 61 años con rectorragia y tenesmo; colonoscopia: adenocarcinoma a 8 cm del margen anal (recto medio). TC toracoabdominopélvico sin metástasis. ¿Qué prueba es la más adecuada para decidir el tratamiento local? (Fallaste el 12 dic)",
     ["A) Angio-TC de abdomen y pelvis","B) PET-TC de pelvis","C) RM pélvica de alta resolución del mesorrecto","D) Ecografía abdominal combinada con ecografía endorrectal"],
     "C) RM PÉLVICA: es la técnica de ELECCIÓN para la estadificación local (T y N) del cáncer de recto, con o sin contraste.",
     ["Paso a paso: 1) ya tiene la extensión a distancia (TC) → falta la LOCAL; 2) local del recto = RM pélvica o ecoendoscopia; 3) la RM es superior → elección.",
      "❌ D (la que marcaste): la ecografía ENDORRECTAL sí estadifica, pero la ABDOMINAL no aporta nada y la RM es superior; el «combinada con abdominal» es la pista de que es incorrecta.",
      "❌ A: la angio-TC estudia vasos, no la T ni la N.", "❌ B: el PET-TC no se usa para la estadificación local."],
     pista="Recto: local = RM pélvica · distancia = TC.")
case(D, T + " caso", "Caso (propia) · Varón de 68 años sin síntomas digestivos, astenia 3 meses. Hb 10,1 g/dL (normal 13-17), VCM 72 fL (normal 80-100), ferritina 8 ng/mL (normal 30-300). ¿Paso más adecuado? (Fallaste el 12 dic)",
     ["A) Hierro oral 3 meses y control; estudiar solo si no responde","B) Gastroscopia como primera prueba, porque no hay clínica de colon","C) Colonoscopia como primera prueba y, si es normal, gastroscopia","D) TSOH y colonoscopia solo si es positivo"],
     "C) COLONOSCOPIA primero: anemia ferropénica en varón = sangrado digestivo crónico hasta demostrar lo contrario; lo típico es el CCR de colon DERECHO (no da clínica digestiva).",
     ["Paso a paso: 1) Hb baja + VCM < 80 + ferritina < 30 = anemia FERROPÉNICA; 2) varón (no menstrúa) → pérdida digestiva; 3) el CCR derecho sangra oculto sin síntomas → colonoscopia; después gastroscopia (MIR 14, 82).",
      "❌ D (la que marcaste): el TSOH es para CRIBAR asintomáticos sin anemia; un TSOH negativo no descartaría el cáncer y retrasaría el diagnóstico.",
      "❌ B (tu otra duda): la gastroscopia va en SEGUNDO lugar; «no hay clínica de colon» es justamente lo típico del colon derecho.",
      "❌ A: tratar sin buscar la causa puede retrasar un cáncer."],
     pista="Anemia ferropénica en varón o posmenopáusica → colonoscopia (luego gastroscopia).")
case(D, T + " caso", "Caso (propia) · Mujer de 34 años sana; padre con CCR a los 58 y hermano a los 46, sin criterios de síndrome hereditario. ¿Qué cribado le corresponde?",
     ["A) TSOH cada 2 años desde los 50","B) Colonoscopia desde los 36 años, cada 5 años","C) Colonoscopia desde los 40 años, cada 10 años","D) Colonoscopia desde los 20-25 años, cada 1-2 años"],
     "B) ≥ 2 familiares de 1.er grado → colonoscopia a los 40 o 10 años antes del más joven (46 − 10 = 36), cada 5 años.",
     ["❌ A: eso es para 1 solo familiar de 1.er grado o población general.", "❌ C: la periodicidad es cada 5, no 10.", "❌ D: eso es Lynch."])
save('cards_DG_T30_B3.json'); print(len(cards))
