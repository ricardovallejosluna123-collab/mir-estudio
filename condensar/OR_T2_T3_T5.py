# -*- coding: utf-8 -*-
# OR T2 (Top 04) Nariz y senos, T3 (Top 05) Laringe y T5 (Top 06) Glándulas salivales y masas cervicales · CONDENSADO 14 dic (express).
from conds import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"IgE": "inmunoglobulina E (la de la alergia)", "CENS": "cirugía endoscópica nasosinusal", "ASA": "ácido acetilsalicílico (aspirina)",
  "VPH": "virus del papiloma humano", "RT": "radioterapia", "PAAF": "punción-aspiración con aguja fina", "ORL": "otorrinolaringología", "ECM": "músculo esternocleidomastoideo"})

def nuevo():
    cards.clear()

# ───────────── T2 · NARIZ Y SENOS PARANASALES ─────────────
nuevo()
D = "MIR::Otorrinolaringologia::(Top 04) T2 Nariz y senos paranasales::Condensado"; T = "OR_T2 condensado_14dic"
k(D, T, "EPISTAXIS (de dónde sale y pasos del tratamiento; ¿cuál necesita ingreso?), CUERPO EXTRAÑO nasal y HEMATOMA SEPTAL.",
  "> 90 % del ÁREA DE KIESSELBACH (tabique anterior) · tras vasoconstrictor y aspirar: 1) COMPRESIÓN digital 2) se ve el punto → NITRATO DE PLATA/electrocoagulación 3) no se ve → TAPONAMIENTO ANTERIOR + antibiótico 4) TAPONAMIENTO POSTERIOR + antibiótico + INGRESO 5) embolización o LIGADURA (maxilar interna si sangra abajo, etmoidal si arriba) · CUERPO EXTRAÑO: NIÑO con obstrucción UNILATERAL y moco MALOLIENTE → ganchito, no pinzas · HEMATOMA SEPTAL: DRENAR siempre (si no → NARIZ EN SILLA DE MONTAR).", [],
  trampa="El que necesita INGRESO es el taponamiento POSTERIOR.")

k(D, T, "Rinitis ALÉRGICA vs EOSINOFÍLICA NO ALÉRGICA vs VASOMOTORA (qué prueba las separa), CORIZA y OCENA (MIR 16).",
  "ALÉRGICA: eosinófilos nasales + IgE alta + PRUEBAS ALÉRGICAS + (conjuntivitis, mucosa pálida) · EOSINOFÍLICA NO ALÉRGICA: eosinófilos sí, IgE normal y pruebas NEGATIVAS · VASOMOTORA: TODO negativo (exceso parasimpático; peor por la mañana y con cambios de temperatura) · CORIZA: RINOVIRUS · OCENA: rinitis ATRÓFICA con COSTRAS MALOLIENTES; MUJER ADOLESCENTE; Klebsiella ozaenae (MIR 16).", [],
  img=["OR_T2_tabla1_rinitis.png"],
  mnemo="La prueba alérgica separa la alérgica de las otras dos; los eosinófilos del moco separan la eosinofílica de la vasomotora.")

k(D, T, "Rinitis ALÉRGICA: tratamiento según gravedad (MIR 20, 48; 26, 201) y único tratamiento ETIOLÓGICO con su duración (MIR 22, 40).",
  "Evitar el alérgeno · LEVE-moderada intermitente: ANTIHISTAMÍNICO oral de 2.ª generación (BILASTINA) + CORTICOIDE NASAL (MOMETASONA) (MIR 20, 48) · MODERADA-GRAVE persistente o congestión: CORTICOIDE INTRANASAL de alta potencia = 1.ª línea, mejora también los OJOS (MIR 26, 201) · ETIOLÓGICO: INMUNOTERAPIA ESPECÍFICA sublingual o subcutánea 3-5 AÑOS (MIR 22, 40).",
  ["Así lo preguntó el MIR 2026 #201: lo más eficaz para congestión y ojos = corticoides intranasales (no antihistamínicos de 1.ª generación, descongestionantes prolongados ni cromoglicato solo)",
   "Así lo preguntó el MIR 2022 #40: chica de 16 años con rinoconjuntivitis por gramíneas mal controlada → INMUNOTERAPIA mínimo 3 años (el OMALIZUMAB, anti-IgE, no es etiológico)",
   "Así lo preguntó el MIR 2020 #48: mujer de 40 años con rinitis leve-moderada intermitente → bilastina oral + mometasona nasal",
   "Descongestionantes mucho tiempo → RINITIS MEDICAMENTOSA (rebote)"])

k(D, T, "POLIPOSIS NASAL: aspecto, qué descartar en el NIÑO, tríada ASA, pólipo único, pólipo de KILLIAN y tratamiento.",
  "Tumores nasales MÁS FRECUENTES; «GRANOS DE UVA» BILATERALES · NIÑO → descartar FIBROSIS QUÍSTICA · TRÍADA ASA (Widal): PÓLIPOS + ASMA + INTOLERANCIA A LA ASPIRINA · pólipo ÚNICO → BIOPSIA · KILLIAN (antrocoanal): único, joven, del seno maxilar a la nasofaringe → CIRUGÍA directa · CORTICOIDES; si fallan, CENS; recidivan mucho.", [],
  img=["OR_T2_fig4_poliposis.png"])

k(D, T, "SINUSITIS: duración, gérmenes, seno más afectado (adulto y niño), tratamiento y cuándo TC (MIR 20, 75) o RM con gadolinio (MIR 22, 68).",
  "AGUDA < 4 semanas, subaguda 4-12, CRÓNICA > 12 · neumococo, H. influenzae, estreptococo, estafilococo · ADULTO: MAXILAR; NIÑO: ETMOIDAL (el primero que se desarrolla) · AMOXICILINA-CLAVULÁNICO (10-15 días aguda; 4 semanas crónica) + corticoide nasal; CENS si la crónica no responde o se complica · Diagnóstico CLÍNICO; TC coronal: CRÓNICA, COMPLEJO OSTEOMEATAL y antes de operar; RM CON GADOLINIO: complicación INTRACRANEAL (más sensible).",
  ["Así lo preguntó el MIR 2022 #68: mujer de 52 años con sinusitis maxilar, etmoidal y frontal que mejoró y 2 semanas después tiene fiebre, cefalea intensa y náuseas → RM CON GADOLINIO (no TC facial, endoscopia ni punción lumbar: peligrosa si hay absceso)",
   "Así lo preguntó el MIR 2020 #75: el método más sensible para la anatomía del complejo osteomeatal y la extensión local → TC"],
  img=["OR_T2_fig6_TC_sinusitis.png"], mnemo="Hueso y anatomía = TC; cerebro = RM.")

k(D, T, "Complicaciones GRAVES de las infecciones nasosinusales (4) y su dato llave.",
  "1) CELULITIS ORBITARIA por sinusitis ETMOIDAL: causa más frecuente de EXOFTALMOS en el NIÑO 2) MENINGITIS: la intracraneal más frecuente 3) TROMBOSIS DEL SENO CAVERNOSO por forúnculo nasal (S. aureus) del «triángulo de la muerte»: oftalmoplejía, quemosis, fiebre 4) MUCORMICOSIS: DIABÉTICO (cetoacidosis) con NECROSIS NEGRA en nariz o paladar.", [],
  det="Diabético en cetoacidosis + escara negra en el paladar o la nariz = mucormicosis.")

k(D, T, "Tumores NASOSINUSALES: el benigno que se maligniza (MIR 26, 102), osteoma vs mucocele y los MALIGNOS (adulto, serrín, niño, síntoma de alarma).",
  "PAPILOMA INVERTIDO: hasta 10 % → CARCINOMA EPIDERMOIDE; VPH; varón 50-60 con obstrucción y sangrado de UN lado; CIRUGÍA amplia, recidiva mucho · OSTEOMA: 2.º benigno, SENO FRONTAL, densidad de HUESO · MUCOCELE: partes blandas, tras CIRUGÍA previa · MALIGNOS: adulto → CARCINOMA EPIDERMOIDE del SENO MAXILAR; SERRÍN (carpinteros) → ADENOCARCINOMA de ETMOIDES; niño → RABDOMIOSARCOMA y linfoma · Alarma: RINORREA CON SANGRE DE UN LADO + hueso destruido.",
  ["Así lo preguntó el MIR 2026 #102: el benigno de senos que se maligniza es el PAPILOMA INVERTIDO (no mucocele, schwannoma ni osteoma)"],
  img=["OR_T2_fig10_adenoCa_etmoides.png"], mnemo="Carpintero que sangra por un lado = adenocarcinoma de etmoides.")
faltan2 = check('16 Otorrinolaringologia::(Top 04) T2 Nariz y senos paranasales', 'cards_OR_T2.json')

# ───────────── T3 · LARINGE ─────────────
nuevo()
D = "MIR::Otorrinolaringologia::(Top 05) T3 Laringe::Condensado"; T = "OR_T3 condensado_14dic"; TC = T + " caso"
k(D, T, "Nervios de la LARINGE (laríngeo superior interno/externo y recurrente) y PARÁLISIS de cuerdas vocales: causa más frecuente y clínica/tratamiento según la posición.",
  "LARÍNGEO SUPERIOR INTERNO (sensitivo) → si falla, laringe ANESTESIADA → ASPIRACIONES · EXTERNO (motor del CRICOTIROIDEO, tensa la cuerda) → VOZ DÉBIL sin AGUDOS · RECURRENTE: el resto de músculos; el IZQUIERDO se lesiona más (rodea el cayado aórtico) · Causa más frecuente de parálisis: PERIFÉRICA (90 %), sobre todo CIRUGÍA DE TIROIDES · PARAMEDIANA UNILATERAL: voz BITONAL → foniatría o inyección · PARAMEDIANA BILATERAL: DISNEA (urgencia) → TRAQUEOTOMÍA o cordectomía · INTERMEDIA: voz AÉREA + aspiraciones → medializar.", [],
  img=["OR_T3_fig4_vago.png", "OR_T3_tabla1_paralisis.png"],
  mnemo="Paramediana = cuerdas casi juntas: se habla regular, pero si son las dos no pasa el aire.")

k(D, T, "Disfonía ESPASMÓDICA (MIR 21, 63) vs disfonía por TENSIÓN MUSCULAR (MIR 24, 63): clínica, exploración, tratamiento y por qué funciona la toxina.",
  "ESPASMÓDICA: DISTONÍA FOCAL; voz ENTRECORTADA, «ESTRANGULADA», temblorosa → TOXINA BOTULÍNICA en el músculo vocal (bloquea la acetilcolina en la placa → debilita el músculo y no hace el espasmo; dura 3-4 meses, inyecciones periódicas + logopedia) · TENSIÓN MUSCULAR: profesional de la voz con estrés; voz FORZADA y ÁSPERA, fatiga; fibroscopia SIN lesiones, la laringe se ACORTA de delante atrás al hablar → higiene vocal y foniatría.",
  ["Así lo preguntó el MIR 2024 #63: profesor de 48 años con voz áspera y forzada, sin lesiones y vestíbulo que se acorta al hablar → TENSIÓN MUSCULAR (la espasmódica es entrecortada; la parálisis da voz aérea)",
   "Así lo preguntó el MIR 2021 #63: mujer de 56 años con habla entrecortada, estrangulada y temblorosa → TOXINA BOTULÍNICA en el músculo de la cuerda"],
  trampa="Cortar el recurrente o quitar el músculo NO sirve; los relajantes orales solo son paliativos.")

k(D, T, "Lesiones BENIGNAS de la laringe: NÓDULOS vs PÓLIPO vs EDEMA DE REINKE (Tabla 2) y úlcera de contacto, granuloma, papilomas y laringocele.",
  "NÓDULOS: MUJERES que hablan mucho y NIÑOS; BILATERALES en la unión tercio anterior-medio; mejoran con reposo → REPOSO VOCAL y FONIATRÍA · PÓLIPO: HOMBRE, tabaco y esfuerzo; UNILATERAL → MICROCIRUGÍA + anatomía patológica · REINKE: FUMADOR y hablador; edema de LAS DOS cuerdas → dejar de fumar + decorticación · ÚLCERA DE CONTACTO y GRANULOMA POSTINTUBACIÓN: tercio POSTERIOR · PAPILOMAS: VPH 6 y 11, NIÑOS (parto), COLIFLOR, recidivan · LARINGOCELE: bulto BLANDO que CRECE CON VALSALVA (músicos, sopladores de vidrio) → cirugía (10 % con carcinoma).", [],
  img=["OR_T3_tabla2_lesiones_gloticas.png"], mnemo="Nódulos = niñas y profes, los dos lados · pólipo = Pepe fumador, un lado.")

kc(D, TC, "Caso (MIR 2021 #2, reescrita) · Profesora de educación infantil con disfonía y voz cansada de 6 meses ligada al esfuerzo vocal: empeora durante la semana y mejora el fin de semana. Con esta laringoscopia (imagen), ¿diagnóstico?",
   ["A) Pólipos vocales", "B) Carcinoma de cuerdas vocales", "C) Nódulos vocales", "D) Quistes vocales"],
   "C) NÓDULOS VOCALES.",
   ["Imagen: pequeñas elevaciones SIMÉTRICAS en las DOS cuerdas, en la unión del tercio anterior y medio",
    "❌ A) el pólipo es UNILATERAL (hombre fumador) · ❌ D) el quiste suele ser unilateral · ❌ B) no mejoraría con el reposo"],
   fimg=["OR_T3_MIR2021_img2_nodulos.png"])

k(D, T, "CÁNCER DE LARINGE (MIR 17, 115): frecuencia, tipo, factor de riesgo, cuándo laringoscopia, SUPRAGLÓTICO vs GLÓTICO vs SUBGLÓTICO y tratamiento (¿cuándo vaciamiento?).",
  "El cáncer MÁS FRECUENTE de cabeza y cuello; CARCINOMA EPIDERMOIDE; TABACO (alcohol, sobre todo en el supraglótico) · DISFONÍA > 15 DÍAS → LARINGOSCOPIA · SUPRAGLÓTICO (el más frecuente en España): síntomas VAGOS (picor, otalgia refleja), MÁS GANGLIOS, mal pronóstico · GLÓTICO: DISFONÍA PRECOZ + cuerda SIN LINFÁTICOS → MEJOR pronóstico · SUBGLÓTICO: el más raro, disnea y estridor tardíos, muy malo · T1-T2: cirugía PARCIAL o RT · T3-T4: LARINGUECTOMÍA TOTAL (o QT + RT para conservar, con rescate) · VACIAMIENTO en todos los N0 SALVO T1-T2 GLÓTICOS.",
  ["Así lo preguntó el MIR 2017 #115: fumador de 55 años con disfonía de 3 meses, masa cervical pétrea y disnea de esfuerzo → CARCINOMA EPIDERMOIDE DE LARINGE",
   "Factor pronóstico más importante en cabeza y cuello: los GANGLIOS; 80 % de recidivas en los 2 primeros años"])

kc(D, TC, "Caso (MIR 2024 #24, reescrita) · Bultos cervicales bilaterales, molestias faríngeas de meses, algo de disfagia y VOZ ENGOLADA, SIN disfonía ni disnea; pérdida de 3 kg; gran bebedor, no fuma; boca y orofaringe normales. Con esta videofibroscopia (imagen), ¿qué es correcto?",
   ["A) Lesión que respeta las cuerdas vocales, sugestiva de carcinoma de supraglotis", "B) Lesión transglótica, carcinoma de laringe T2",
    "C) Lesión en seno piriforme, carcinoma de hipofaringe", "D) Lesión en amígdala derecha, carcinoma de orofaringe T2"],
   "A) Carcinoma de SUPRAGLOTIS.",
   ["Cómo leer la imagen: las CUERDAS (bandas blancas centrales) están LISAS; los SENOS PIRIFORMES (bolsillos laterales) LIBRES; la lesión irregular está en la cara laríngea de la EPIGLOTIS = supraglotis",
    "Sin disfonía → no glótico; ganglios bilaterales + síntomas vagos + alcohol → supraglótico (el que más ganglios da)",
    "❌ B) un glótico daría disfonía y casi no da ganglios · ❌ D) la orofaringe era normal"],
   fimg=["OR_T3_MIR2024_img24_supraglotis.png"])

k(D, T, "Obstrucción de la vía aérea ALTA (MIR 19, 113): qué signos la localizan, tratamiento, dónde se hace la traqueotomía y cuándo cricotirotomía.",
  "ESTRIDOR INSPIRATORIO + TIRAJE → TRAQUEOTOMÍA en el 2.º-3.er ANILLO (NUNCA en el 1.º: estenosis laringotraqueal) · CRICOTIROTOMÍA solo en extrema urgencia fuera del hospital.",
  ["Así lo preguntó el MIR 2019 #113: paciente que se asfixia; eliges el bisturí y no la teofilina porque tiene ESTRIDOR INSPIRATORIO y TIRAJE (la cianosis es inespecífica; el estridor espiratorio con edema de pulmón es abajo)"],
  trampa="La cianosis NO localiza: lo que sitúa la obstrucción en la laringe es el estridor inspiratorio + tiraje.")
faltan3 = check('16 Otorrinolaringologia::(Top 05) T3 Laringe', 'cards_OR_T3.json')

# ───────────── T5 · GLÁNDULAS SALIVALES Y MASAS CERVICALES ─────────────
nuevo()
D = "MIR::Otorrinolaringologia::(Top 06) T5 Glandulas salivales y masas cervicales::Condensado"; T = "OR_T5 condensado_14dic"; TC = T + " caso"
k(D, T, "PARÓTIDA vs SUBMAXILAR (saliva, conducto, inervación) y SIALOLITIASIS (glándula, por qué, clínica, diagnóstico, tratamiento); RÁNULA.",
  "PARÓTIDA: saliva SEROSA; conducto de STENON frente al 2.º MOLAR superior; secreción por el IX · SUBMAXILAR: saliva ESPESA; conducto de WHARTON junto al frenillo; secreción por el VII (cuerda del tímpano) · SIALOLITIASIS: 90 % SUBMAXILAR (conducto LARGO que SUBE + saliva espesa y alcalina); CÓLICO al EMPEZAR A COMER que cede en minutos-horas; diagnóstico CLÍNICO (sialografía CONTRAINDICADA en fase aguda); hidratación, sialogogos, antibiótico si se infecta; si se repite, quitar cálculo o glándula · RÁNULA: quiste de la SUBLINGUAL en el suelo de la boca.", [],
  det="Dolor + hinchazón DEBAJO de la mandíbula al comer = cálculo en la submaxilar.")

k(D, T, "Síndrome de FREY (MIR 18, 126) y síndromes OCULOSALIVALES (Sjögren, Mikulicz, Heerfordt).",
  "FREY: tras una PAROTIDECTOMÍA, al COMER la piel preauricular SUDA, se ENROJECE y duele (las fibras parasimpáticas salivales se regeneran hacia las glándulas del sudor) → TOXINA BOTULÍNICA intradérmica · SJÖGREN: boca y ojos SECOS + glándulas hinchadas bilaterales · MIKULICZ: hinchazón bilateral de salivales y LAGRIMALES («facies de hurón»), idiopático o con LINFOMA B · HEERFORDT (sarcoidosis): FIEBRE + UVEÍTIS + PAROTIDITIS + PARÁLISIS FACIAL.",
  ["Así lo preguntó el MIR 2018 #126: operado de adenoma pleomorfo hace 6 meses con dolor, sudor y rubor preauricular al masticar → TOXINA BOTULÍNICA (no reoperar, ni pregabalina, ni antibiótico)"],
  trampa="No es recidiva ni infección.")

k(D, T, "Tumores SALIVALES: regla del tamaño, signo de malignidad y por qué; BENIGNOS (adenoma pleomorfo, MIR 20, 54, y Warthin).",
  "Cuanto MÁS PEQUEÑA la glándula, MÁS probable que sea MALIGNO · signo clave: PARÁLISIS FACIAL (el facial ATRAVIESA la parótida: el benigno lo EMPUJA, el maligno lo INVADE); también piel o ganglios · ADENOMA PLEOMORFO (tumor mixto): el tumor MÁS FRECUENTE (80 %), MUJER, PARÓTIDA, indoloro y lento → PAROTIDECTOMÍA SUPERFICIAL; se maligniza un 3 % · WARTHIN: ANCIANO fumador, parótida, BILATERAL 15 %, NO se maligniza.",
  ["Así lo preguntó el MIR 2020 #54: el tumor salival más frecuente es el ADENOMA PLEOMORFO y asienta en la PARÓTIDA (el adenoide quístico es maligno)"],
  img=["OR_T5_recuerda_glandula_pequena.png", "OR_T5_fig1_adenoma_pleomorfo.png"])

k(D, T, "Tumores salivales MALIGNOS: el más frecuente de la parótida, el de submaxilar y glándulas menores (MIR 24, 55; 26, 81), diagnóstico y tratamiento (cuándo RT, MIR 22, 157).",
  "MUCOEPIDERMOIDE: el maligno MÁS FRECUENTE (parótida y total) · ADENOIDE QUÍSTICO (cilindroma): el maligno más frecuente de SUBMAXILAR y glándulas MENORES (PALADAR); crece por los NERVIOS (NEUROTROPISMO) → PARÁLISIS FACIAL; metástasis en PULMÓN · EPIDERMOIDE: raro y agresivo · Diagnóstico: PAAF + ecografía o TC · Benigno de parótida: parotidectomía superficial · Maligno: quitar TODA la glándula (± vaciamiento) + RT después si ALTO GRADO, GANGLIOS o BORDES afectados.",
  ["Así lo preguntó el MIR 2024 #55 (y 2026 #81): el adenoide quístico puede dar PARÁLISIS FACIAL por su neurotropismo (no es el maligno más frecuente; sí afecta al paladar; se trata con cirugía ± RT)",
   "Así lo preguntó el MIR 2022 #157: adenoide quístico de paladar duro T4N0M0 → CIRUGÍA + RT adyuvante sobre el lecho"],
  mnemo="Adenoide quístico: se Arrastra por los nervios y vive en las glándulas pequeñas.",
  trampa="«Tumor más frecuente» = adenoma pleomorfo; «MALIGNO más frecuente» = mucoepidermoide.")

k(D, T, "MASAS CERVICALES congénitas y vasculares: QUISTE TIROGLOSO (signo, prueba previa, cirugía), QUISTE BRANQUIAL y PARAGANGLIOMA CAROTÍDEO.",
  "TIROGLOSO: lesión congénita MÁS FRECUENTE del cuello; LÍNEA MEDIA entre hioides y tiroides; SUBE AL TRAGAR y al SACAR LA LENGUA (unido a lengua e hioides) · antes de operar GAMMAGRAFÍA (puede ser el único tiroides) · se quita con el CENTRO DEL HIOIDES (Sistrunk; si no, recidiva) · BRANQUIAL: LATERAL, casi siempre del 2.º ARCO, delante del ECM → cirugía · PARAGANGLIOMA CAROTÍDEO: masa PULSÁTIL que se mueve a los LADOS pero NO arriba y abajo.", [],
  img=["OR_T5_fig2_quiste_tirogloso.png", "OR_T5_fig3_quiste_branquial_RM.png"],
  conc=["ECM: músculo esternocleidomastoideo"])

k(D, T, "Adulto con GANGLIO cervical DURO, fijo e indoloro sin tumor visible: qué pensar, qué prueba (y cuál NUNCA), cómo buscar el origen y tratamiento.",
  "Pensar en METÁSTASIS → PAAF (NUNCA biopsia abierta del ganglio: disemina) · si es maligno sin origen visible: PANENDOSCOPIA con biopsias de CAVUM, AMÍGDALA, BASE DE LENGUA y SENO PIRIFORME (95 % viene de cabeza y cuello) · vaciamiento + radioterapia.", [])
faltan5 = check('16 Otorrinolaringologia::(Top 06) T5 Glandulas salivales y masas cervicales', 'cards_OR_T5.json')
