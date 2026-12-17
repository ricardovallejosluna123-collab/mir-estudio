# -*- coding: utf-8 -*-
# DG T36 B2 (17 dic): cáusticos, eosinofílica y otras esofagitis
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"ERGE": "enfermedad por reflujo gastroesofágico", "IBP": "inhibidor de la bomba de protones (omeprazol y similares)", "CMV": "citomegalovirus",
 "TC": "tomografía computarizada", "ORL": "otorrinolaringología", "IgE": "inmunoglobulina E, la de la alergia", "Th1": "linfocitos T cooperadores tipo 1 (gérmenes de dentro de la célula)",
 "Th2": "linfocitos T cooperadores tipo 2 (alergia)", "IL": "interleucina (mensajero del sistema inmune)", "VHS": "virus del herpes simple"})
D = "MIR::Digestivo::(Top 05) T36 Enfermedades inflamatorias del esofago::B2 Causticos, eosinofilica y otras"
T = "DG_T36 B2"
c2(D, T, "Ingesta de CÁUSTICOS, fase aguda: pruebas y plazo de la gastroscopia, 2 cosas que NO debes hacer y cuándo se opera.",
   "PRUEBAS: analítica, radiografía de tórax y abdomen, revisión por ORL y GASTROSCOPIA en 24-48 H. NO HACER: provocar el VÓMITO ni dar CORTICOIDES. CIRUGÍA: esofagitis NECROTIZANTE.",
   ["BOCA SANA: NO descarta lesión más abajo", "ESTRIDOR o DISFONÍA: vía aérea comprometida", "DOLOR RETROESTERNAL intenso y persistente: PERFORACIÓN; con fiebre y enfisema subcutáneo, MEDIASTINITIS",
    "TC: si se sospecha una complicación", "Nutrición según la lesión; agua o leche, beneficio discutido", "Los más frecuentes son los básicos (lejía). El manual da los ácidos como los más graves, sobre todo en el antro por el espasmo del píloro"],
   img=["DG_T36_linea_causticos.png"], trampa="Vomitar hace pasar el cáustico por el esófago una segunda vez.")
c2(D, T, "CÁUSTICOS: complicación a las 2-3 SEMANAS y su tratamiento, tipo de CÁNCER que aparece y a los cuántos años, y cuándo empieza el cribado. (MIR 13, 227)",
   "A LAS 2-3 SEMANAS: ESTENOSIS → dilatación con stent (MIR). CÁNCER: carcinoma EPIDERMOIDE (escamoso), unos 40 AÑOS DESPUÉS de la ingesta. CRIBADO: desde los 20 AÑOS DESPUÉS de la ingesta.",
   ["OJO: son años desde que tragó el cáustico, NO la edad. Lejía a los 17 → cribado desde los 37", "Riesgo 1000-3000 veces mayor: es una lesión PREMALIGNA, a menudo sobre la estenosis", "Estudio con bario cada 2-3 semanas para ver pronto la estenosis, sobre todo si se dañó la submucosa"],
   img=["DG_T36_linea_causticos.png"], mnemo="2 - 20 - 40: 2-3 semanas estenosis, 20 años cribado, 40 años cáncer.", trampa="Cáustico → EPIDERMOIDE. Barrett → ADENOCARCINOMA.")
c2(D, T, "ESOFAGITIS EOSINOFÍLICA: mecanismo (¿Th1 o Th2?), paciente típico y síntoma estrella. ¿Aumenta el cáncer? (MIR 23, 40; 16, 71)",
   "MECANISMO: alergia a ALIMENTOS de perfil Th2. PACIENTE: VARÓN de 30-40 años con ATOPIA (asma, rinitis, eczema). SÍNTOMA: DISFAGIA intermitente para sólidos o IMPACTACIÓN de comida. CÁNCER: NO lo aumenta.",
   ["Es la 2.ª causa de inflamación crónica del esófago, tras el reflujo", "Puede haber dolor torácico sin relación con tragar, y eosinofilia e IgE altas en sangre", "NIÑOS: vómitos, dolor abdominal y rechazo de la comida", "SIN TRATAR: estenosis y riesgo de perforación"],
   img=["DG_T36_recuerda_EEo_Th2_y_perfil.png"], mnemo="Th2 = alergia (eosinófilos, IgE, asma). Th1 = gérmenes de dentro de la célula, como la tuberculosis.")
c2(D, T, "ESOFAGITIS EOSINOFÍLICA: las 3 condiciones para diagnosticarla, qué se ve en la gastroscopia y qué en la biopsia. (MIR 16, 233; 14, 85; 20, 2)",
   "3 CONDICIONES: SÍNTOMAS + BIOPSIA compatible + DESCARTAR otras causas de eosinofilia. GASTROSCOPIA: ANILLOS («traquealizado») y SURCOS longitudinales; puede ser NORMAL y no la descarta. BIOPSIA: > 15 EOSINÓFILOS por campo.",
   ["Biopsias MÚLTIPLES de todo el esófago, distal y proximal", "También: microabscesos de eosinófilos, hiperplasia basal con papilas largas, espacios intercelulares anchos y fibrosis de la lámina propia", "En la imagen: eosinófilos = células rosa-rojizas con núcleo de 2 lóbulos", "Los síntomas NO reflejan la inflamación de la biopsia"],
   img=["DG_T36_fig4_biopsia_EEo_anotada.png", "DG_T36_recuerda_puntos_clave_EEo.png"], trampa="> 15 eosinófilos es característico, NO exclusivo: el reflujo también los da.")
c2(D, T, "ESOFAGITIS EOSINOFÍLICA: los 3 tratamientos de PRIMERA LÍNEA y el fármaco para los casos REFRACTARIOS (qué bloquea).",
   "PRIMERA LÍNEA, cualquiera de los 3: IBP, CORTICOIDE TÓPICO DEGLUTIDO (budesonida, fluticasona) o DIETA de exclusión. REFRACTARIA: DUPILUMAB, anticuerpo que bloquea IL-4 e IL-13 (la vía Th2).",
   ["IBP: remisión en la mitad; suele ser lo primero por su seguridad", "CORTICOIDE DEGLUTIDO: actúa en la pared del esófago; efecto adverso, CANDIDIASIS", "IBP y corticoide sirven también de mantenimiento", "ESTENOSIS que persiste: dilatación. IMPACTACIÓN aguda: endoscopia urgente", "Mepolizumab (bloquea IL-5): prometedor, aún sin aprobar para esto"],
   pista="Si preguntan cuál NO es de primera línea → dupilumab (MIR 2020 #2).", recuerda="dupilumab es el mismo de la EPOC (enfermedad pulmonar obstructiva crónica) con bronquitis crónica y eosinófilos altos.")
c2(D, T, "Esofagitis eosinofílica, DIETA 2-4-6: qué alimentos se quitan en cada escalón y cómo se sube de uno a otro. (MIR 24, 9; MIR 2024 #42)",
   "2 ALIMENTOS: LECHE DE VACA + TRIGO. 4 ALIMENTOS: + HUEVO y LEGUMBRES. 6 ALIMENTOS: + FRUTOS SECOS y PESCADO/MARISCO. CÓMO SE SUBE: tras cada escalón se REPITE LA BIOPSIA; si no mejora, se quitan 2 más.",
   ["Cuando responde, se reintroducen uno a uno para descubrir al culpable (práctica habitual, no viene en el manual)", "Dieta elemental (aminoácidos): solo si falla todo lo demás", "Así lo preguntó el MIR 2024 #42: dieta de 2 alimentos → leche de vaca y trigo"],
   mnemo="LEche y TRIgo · HUEvo y LEGumbres · FRUtos secos y PEScado.", trampa="Las PRUEBAS DE ALERGIA no sirven para elegir la dieta: se correlacionan mal con la respuesta.")
P = "Cuadro de las esofagitis (%s): para cada una, ¿cómo es el PACIENTE, cuál es el DATO LLAVE y cómo se TRATA?"
c2(D, T + " cuadro", P % "1/4 · EOSINOFÍLICA y CANDIDIÁSICA, las dos del asmático",
   "EOSINOFÍLICA: joven ATÓPICO con IMPACTACIÓN; ANILLOS + > 15 eosinófilos; IBP, corticoide deglutido o dieta. CANDIDIÁSICA: CORTICOIDE INHALADO, diabetes, edad; PLACAS blanco-amarillentas e HIFAS; FLUCONAZOL.",
   ["Candida es la esofagitis infecciosa MÁS FRECUENTE en inmunocompetentes", "También la favorecen: acalasia, esclerodermia, estenosis por reflujo, alcohol e insuficiencia suprarrenal"],
   img=["DG_T36_par_eosinofilica_candida.png"], det="Asmático con ANILLOS → eosinofílica. Asmático con PLACAS → Candida.")
c2(D, T + " cuadro", P % "2/4 · HERPÉTICA y por CMV, las dos víricas",
   "HERPÉTICA: inmunodeprimido, PERO TAMBIÉN SANOS (MIR 19, 14); VESÍCULAS que dejan erosiones y CUERPOS DE COWDRY A dentro del núcleo; ACICLOVIR. POR CMV: INMUNODEPRIMIDO; úlceras SERPIGINOSAS que confluyen en ÚLCERAS GIGANTES, tercio INFERIOR; GANCICLOVIR.",
   ["Herpética: por VHS tipo 1 y tipo 2", "Serpiginosa = de borde ondulado, como una serpiente"],
   img=["DG_T36_par_herpes_CMV.png"], det="Trasplantado + úlcera GIGANTE distal → CMV. Persona sana + vesículas o úlceras → herpes.")
c2(D, T + " cuadro", P % "3/4 · por PASTILLAS y por RADIOTERAPIA, las dos por un tratamiento",
   "POR PASTILLAS: DOXICICLINA, tetraciclinas o BISFOSFONATOS; ÚLCERA GEOMÉTRICA en el tercio MEDIO; RETIRAR el fármaco. POR RADIOTERAPIA: cáncer de pulmón, mediastino, esófago o laringe; erosiones, necrosis y ESTENOSIS; analgesia, antiinflamatorios y DILATAR.",
   ["Los bisfosfonatos se toman en ayunas, con un vaso lleno de agua y sin acostarse después"],
   img=["DG_T36_par_pastillas_radioterapia.png"], det="Bisfosfonato + úlcera geométrica en el tercio medio → medicamentosa.")
c2(D, T + " cuadro", P % "4/4 · REFLUJO y BARRETT, las dos de la pirosis",
   "REFLUJO: pirosis y regurgitación; EROSIONES DISTALES (Los Ángeles A-D); IBP 8 SEMANAS. BARRETT: pirosis de AÑOS; lengüeta ASALMONADA + CÉLULAS CALICIFORMES; IBP SIEMPRE y, si hay displasia confirmada, ABLACIÓN.",
   [], img=["DG_T36_par_reflujo_Barrett.png"], det="Lesión DISTAL + pirosis → reflujo o Barrett. Lesión en el tercio MEDIO → piensa en pastilla o cáustico.")
case(D, T + " caso", "Caso (MIR 2018 #5, reescrita) · Varón de 29 años, asmático y alérgico a frutos secos. Tercera vez este año que acude por un trozo de carne atascado en el esófago. Se muestra su gastroscopia. ¿Qué afirmación es correcta?",
   ["A) El endoscopio ha entrado por error en la vía aérea", "B) Hay que confirmar la sospecha con biopsias de esófago distal y proximal", "C) La imagen es diagnóstica de acalasia", "D) La imagen es diagnóstica de espasmo esofágico difuso"],
   "B) BIOPSIAS de esófago distal y proximal: sospecha de ESOFAGITIS EOSINOFÍLICA.",
   ["Cómo leer la imagen: ANILLOS uno tras otro, como los cartílagos de la tráquea = esófago «traquealizado»", "Paso a paso: joven + atopia + impactaciones + anillos → eosinofílica → se confirma con biopsia", "A) se descarta: PARECE una tráquea, pero es el esófago",
    "C) se descarta (la que marcaste): la acalasia da un esófago DILATADO con restos de comida y el esfínter cerrado, sin anillos; se diagnostica con MANOMETRÍA", "D) se descarta: también es de manometría y no da anillos fijos"],
   fimg=["DG_T36_MIR2018_img5.png"], img=["DG_T36_MIR2018_img5_anotada.png"], pista="Atópico + impactación + anillos = biopsia.", recuerda="manometría = prueba que mide la presión del esófago al tragar.")
case(D, T + " caso", "Caso (MIR 2019 #14, reescrita) · Mujer de 66 años, sin inmunosupresión conocida, en tratamiento con simvastatina. Disfagia y odinofagia intensas desde hace una semana. Se muestra su gastroscopia. ¿Qué afirmación es correcta?",
   ["A) No puede descartarse un origen herpético, aunque no esté inmunodeprimida", "B) La causa más probable es la simvastatina", "C) El CMV es la causa más frecuente en personas sanas", "D) Encontrar inclusiones dentro del núcleo confirmaría una candidiasis"],
   "A) HERPES: también afecta a personas SANAS.",
   ["Cómo leer la imagen: ÚLCERA de fondo blanquecino sobre mucosa inflamada; ni placas por toda la pared (Candida) ni anillos", "B) se descarta: las pastillas típicas son doxiciclina y bisfosfonatos", "C) se descarta: el CMV es de inmunodeprimidos; en sanos la más frecuente es Candida", "D) se descarta: las inclusiones del núcleo (Cowdry A) son del herpes; Candida da hifas"],
   fimg=["DG_T36_MIR2019_img14.png"], img=["DG_T36_MIR2019_img14_anotada.png"], recuerda="odinofagia = dolor al tragar; disfagia = dificultad al tragar.")
case(D, T + " caso", "Caso (sobre MIR 2020 #2) · Varón de 21 años con rinitis alérgica y disfagia intermitente para sólidos. Gastroscopia normal. Se muestra la biopsia de esófago (40 eosinófilos por campo); estómago y duodeno, normales. ¿Cuál NO es un tratamiento de primera línea?",
   ["A) Omeprazol", "B) Budesonida deglutida", "C) Dieta sin leche de vaca ni trigo", "D) Dupilumab"],
   "D) DUPILUMAB: se reserva para la eosinofílica REFRACTARIA.",
   ["Cómo leer la imagen: muchas células ROSA-ROJIZAS con núcleo de 2 lóbulos = eosinófilos (característico: > 15 por campo)", "Gastroscopia normal NO descarta la enfermedad", "Estómago y duodeno normales: descarta gastroenteritis eosinofílica", "A, B y C) se descartan: son justo las 3 de primera línea"],
   fimg=["DG_T36_MIR2020_img2_biopsia.png"], img=["DG_T36_fig4_biopsia_EEo_anotada.png"])
case(D, T + " caso", "Caso (sobre MIR 2013 #227) · Varón de 58 años que bebió lejía a los 17. Nunca ha tenido pirosis. Desde hace 3 meses, disfagia primero para la carne y ahora también para purés; ha perdido 8 kg. Gastroscopia: masa ulcerada sobre una estenosis del tercio medio. ¿Qué mostrará la biopsia?",
   ["A) Adenocarcinoma sobre esófago de Barrett", "B) Fibrosis cicatricial sin atipia", "C) Más de 15 eosinófilos por campo", "D) Carcinoma epidermoide"],
   "D) CARCINOMA EPIDERMOIDE: cáustico hace 41 años + disfagia progresiva + pérdida de peso.",
   ["Paso a paso: disfagia de sólidos a purés + 8 kg menos = tumor → lejía hace 41 años (latencia ≈ 40) → epidermoide", "A) se descarta: nunca tuvo pirosis y el Barrett asienta en el tercio DISTAL", "B) se descarta: no explica una masa ulcerada ni la pérdida de peso", "C) se descarta (la que marcaste): sería un joven atópico con anillos; no da masas ni cáncer"],
   pista="Lejía hace décadas + disfagia progresiva = epidermoide.")
case(D, T + " caso", "Caso · Mujer de 69 años con osteoporosis que inició alendronato hace 3 semanas y lo toma al acostarse con un sorbo de agua. Odinofagia intensa desde hace 2 días. Gastroscopia: úlcera única de bordes geométricos en el tercio medio, resto normal. ¿Actitud?",
   ["A) Retirar el alendronato y tratar los síntomas", "B) Fluconazol oral", "C) Ganciclovir intravenoso", "D) IBP a doble dosis y funduplicatura"],
   "A) RETIRAR EL ALENDRONATO: esofagitis por PASTILLA.",
   ["Paso a paso: bisfosfonato + lo toma acostada y con un sorbo → la pastilla se atasca → úlcera GEOMÉTRICA en el tercio MEDIO, su huella", "B) se descarta: Candida daría placas por toda la pared", "C) se descarta: el CMV da úlceras gigantes DISTALES en inmunodeprimidos", "D) se descarta (la que marcaste): el reflujo lesiona el tercio DISTAL, con historia de pirosis"],
   pista="Pastilla + úlcera geométrica en el tercio medio = retirarla.")
case(D, T + " caso", "Caso · Varón de 47 años con asma tratada con fluticasona inhalada. Odinofagia desde hace 10 días. Gastroscopia: placas blanco-amarillentas adheridas en todo el esófago, sin anillos ni úlceras. ¿Qué mostrará la biopsia y cómo se trata?",
   ["A) Más de 15 eosinófilos por campo; budesonida deglutida", "B) Cuerpos de Cowdry tipo A; aciclovir", "C) Hifas; fluconazol", "D) Células caliciformes; radiofrecuencia"],
   "C) HIFAS; FLUCONAZOL: candidiasis esofágica.",
   ["Paso a paso: el asma importa aquí por su CORTICOIDE INHALADO, que baja las defensas locales → placas blancas → Candida", "A) se descarta (la que marcaste): no hay anillos ni impactación, y más corticoide empeoraría la candidiasis", "B) se descarta: el herpes da vesículas y úlceras", "D) se descarta: el Barrett es mucosa asalmonada distal"],
   pista="Los dos son asmáticos: ANILLOS → eosinofílica; PLACAS → Candida.")
save('/home/claude/mir-estudio/bloques/2026-12-16/cards_DG_T36_B2.json'); print(len(cards))
