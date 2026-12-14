# -*- coding: utf-8 -*-
# OR T4 (Top 02) Faringe · CONDENSADO 14 dic: 47 sin ver (B1-B3) → tarjetas en formato actual.
# Fuentes: tarjetas viejas (con el Libro Gordo integrado), marcas MIR citadas en ellas y Libro Gordo (11 preguntas del T4).
from conds import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"SAOS": "síndrome de apnea obstructiva del sueño", "Rx": "radiografía", "ORL": "otorrinolaringología", "ECM": "músculo esternocleidomastoideo",
  "VHS-1": "virus del herpes simple tipo 1", "VEB": "virus de Epstein-Barr", "QT": "quimioterapia", "RT": "radioterapia", "VPH": "virus del papiloma humano",
  "ADN": "ácido desoxirribonucleico", "ECOG": "escala de estado general del paciente oncológico (0 = normal)", "PD-L1": "ligando de PD-1 (freno de los linfocitos que pone el tumor)",
  "EGFR": "receptor del factor de crecimiento epidérmico", "5FU": "5-fluorouracilo", "TPF": "docetaxel + cisplatino + 5-fluorouracilo", "OSM": "otitis serosa media",
  "UI": "unidades internacionales", "TBC": "tuberculosis"})
D = "MIR::Otorrinolaringologia::(Top 02) T4 Faringe::Condensado"
T = "OR_T4 condensado_14dic"
TC = T + " caso"

# ───────────── B1 · ANATOMÍA, HIPERTROFIAS, AMIGDALITIS Y ABSCESOS ─────────────
k(D, T, "Partes de la FARINGE (límites y contenido; fosita de Rosenmüller, seno piriforme), límites de la CAVIDAD ORAL y dónde se queda un CUERPO EXTRAÑO grande (MIR).",
  "NASOFARINGE (cavum): adenoides, trompa, FOSITA DE ROSENMÜLLER · OROFARINGE (del paladar blando al borde libre de la epiglotis): amígdalas palatinas, BASE DE LENGUA, paladar blando · HIPOFARINGE (de la epiglotis al borde inferior del CRICOIDES): SENO PIRIFORME, pared posterior, retrocricoidea · CAVIDAD ORAL: de los LABIOS a la unión paladar duro-blando, los PILARES ANTERIORES y la «V» lingual.",
  ["CUERPO EXTRAÑO grande: se queda en el SENO PIRIFORME; si es afilado puede lesionar el NERVIO LARÍNGEO INTERNO (MIR) (rama sensitiva del laríngeo superior); extracción con faringoscopio"],
  img=["OR_T4_fig1_anatomia_faringe.png", "OR_T4_fig8_cuerpo_extrano_seno_piriforme.png"])

k(D, T, "HIPERTROFIA de ADENOIDES y de AMÍGDALAS: clínica (MIR), pruebas y CONTRAINDICACIONES de la cirugía.",
  "ADENOIDES: obstrucción nasal con RINOLALIA CERRADA, RONQUIDO (MIR)/SAOS, OTITIS SEROSA, rinitis y sinusitis, FACIES ADENOIDEA (boca abierta, ojeras) → Rx lateral de cráneo + nasofibroscopia · AMÍGDALAS: disfagia, VOZ GANGOSA, ronquido → SAOS (MIR) · NO operar: DISCRASIAS sanguíneas, enfermedad sistémica grave, DURANTE la infección, FISURA VELOPALATINA.",
  ["Otitis serosa UNILATERAL en un ADULTO → descartar tumor de cavum (MIR 22, 67)"],
  img=["OR_T4_fig2_hipertrofia_amigdalar.jpg"],
  mnemo="No se opera si Sangra, está Grave, está Infectado o tiene Fisura.")

k(D, T, "Indicaciones de ADENOIDECTOMÍA (la más frecuente) y de AMIGDALECTOMÍA (absolutas y relativa 7-5-3).",
  "ADENOIDECTOMÍA: la indicación MÁS FRECUENTE = OTITIS MEDIA DE REPETICIÓN u OTITIS SEROSA persistente (también obstrucción nasal completa, sospecha de tumor, adenoiditis crónica, sinusitis maxilar crónica, maloclusión) · AMIGDALECTOMÍA ABSOLUTAS: OBSTRUCCIÓN (SAOS, cor pulmonale), SOSPECHA DE TUMOR, ABSCESO PERIAMIGDALINO o adenitis supurada, maloclusión · RELATIVA: infecciones 7-5-3 (7 en 1 año; 5/año 2 años; 3/año 3 años).", [],
  img=["OR_T4_tabla1_indicaciones_amigdalectomia.png"], mnemo="7-5-3 = 1, 2 y 3 años.")

k(D, T, "RINOFARINGITIS y AMIGDALITIS ERITEMATOSA (vírica, MIR 13, 139) vs ERITEMATOPULTÁCEA (estreptocócica, MIR): germen, edad, clínica.",
  "RINOFARINGITIS: virus o bacterias; niños ≤ 6 años, 1.er motivo de consulta del niño al ORL; guardería, pobreza, HUMO de TABACO (el aire frío NO, MIR); se cura en 5-6 días · ERITEMATOSA: la MÁS FRECUENTE, VÍRICA; dolor + CATARRO (tos, estornudos, conjuntivitis, disfonía) · PULTÁCEA: S. PYOGENES, niños > 3 años; brusca, FIEBRE ALTA, SIN tos, otalgia refleja, ganglios dolorosos (yugulodigástrico), PLACAS PULTÁCEAS + PETEQUIAS EN EL PALADAR.",
  ["La estreptocócica puede dar eritema nodoso o exantema escarlatiniforme"],
  img=["OR_T4_fig3_amigdalitis_pultacea.png"],
  det="Tos y catarro → vírica · fiebre alta sin tos + placas → estreptococo.")

k(D, T, "AMIGDALITIS ESTREPTOCÓCICA: gold standard, test rápido, criterios de CENTOR/McIsaac (qué hacer con cada puntuación), tratamiento (MIR 14, 116) y qué previene (MIR 23, 168).",
  "Gold standard: CULTIVO · TEST RÁPIDO: especificidad > 95 % → si es + ya es diagnóstico · CENTOR (1 punto cada uno): FIEBRE > 38 °C, AUSENCIA DE TOS, EXUDADO amigdalar, ADENOPATÍAS cervicales anteriores dolorosas · 0-1 → sintomático; 2-3 → TEST RÁPIDO y antibiótico SOLO si es + (MIR 26, 111); 4 → empírico o confirmar · McIsaac: 3-14 años +1, 15-44 años 0, ≥ 45 años −1 · PENICILINA G BENZATINA 1,2 millones UI DOSIS ÚNICA o AMOXICILINA 7 días · Previene la FIEBRE REUMÁTICA, NO la GLOMERULONEFRITIS.",
  ["Así lo preguntó el MIR 2023 #168: CIERTO = el antibiótico reduce la fiebre reumática pero no la glomerulonefritis postestreptocócica",
   "Alérgicos: macrólido (azitromicina)"],
  mnemo="Centor «FATA»: Fiebre, Ausencia de tos, Tumefacción/exudado, Adenopatías · antibiótico → corazón sí, riñón no.")

kc(D, TC, "Caso (MIR 2026 #111, reescrita) · David, 21 años, sin cita: TOS y odinofagia de 48 h, exudado amigdalar, eritema de pilares posteriores, 38,3 °C y adenopatía laterocervical dolorosa. No es alérgico. ¿Actitud correcta?",
   ["A) 4 criterios de Centor: test rápido y amoxicilina", "B) 3 criterios de Centor: test rápido y, si es +, antibiótico",
    "C) Faringoamigdalitis típica: amoxicilina sin test", "D) 2 criterios: test rápido y, si es +, azitromicina 3 días"],
   "B) 3 CRITERIOS → TEST RÁPIDO; antibiótico SOLO si es positivo.",
   ["Fiebre (1) + exudado (1) + adenopatía dolorosa (1); la TOS quita «ausencia de tos» (0) → 3; McIsaac a los 21 años suma 0",
    "❌ A) no son 4 (tiene tos) · ❌ C) con 2-3 criterios no se trata sin test · ❌ D) la azitromicina es para alérgicos y aquí hay 3 criterios"])

k(D, T, "Faringitis especiales: cuándo sospechar MONONUCLEOSIS; HERPES oral vs HERPANGINA (MIR); DIFTERIA; PLAUT-VINCENT vs SCHULTZE.",
  "MONONUCLEOSIS: amigdalitis que NO mejora con antibiótico, RASH tras AMPICILINA, linfocitosis atípica, transaminasas altas · HERPES (VHS-1): vesículas en TODA la boca, amígdalas y lengua incluidas · HERPANGINA (COXSACKIE A, MIR): vesículas que RESPETAN amígdalas y lengua · DIFTERIA: MEMBRANAS GRISÁCEAS ADHERIDAS que SANGRAN al despegarlas → ANTITOXINA + ERITROMICINA · PLAUT-VINCENT: úlcera necrótica unilateral por ANAEROBIOS + ESPIROQUETAS, MALA HIGIENE, CON ganglios → penicilina · SCHULTZE: úlcera por AGRANULOCITOSIS, SIN ganglios, ancianos/neutropénicos → penicilina, NO amigdalectomía.",
  ["Complicación de una amigdalitis: empeora + ASIMETRÍA o ABOMBAMIENTO de la orofaringe"],
  img=["OR_T4_fig5_herpes_oral.png", "OR_T4_fig6_herpangina.png", "OR_T4_tabla2_amigdalitis_especiales.png"],
  mnemo="HerpAngina = coxsackie A y las Amígdalas se salvan · Schultze = Sin neutrófilos, Sin ganglios, Sin cirugía.")

k(D, T, "ABSCESOS: PERIAMIGDALINO (MIR) vs PARAFARÍNGEO vs RETROFARÍNGEO (edad, origen, clínica, exploración y tratamiento).",
  "PERIAMIGDALINO: la complicación MÁS FRECUENTE; ADULTO JOVEN; entre la mucosa amigdalar y el CONSTRICTOR SUPERIOR (MIR); odinofagia, sialorrea, TRISMUS; PILAR ANTERIOR abombado, amígdala y ÚVULA desplazadas hacia el lado sano (MIR) → PUNCIÓN-ASPIRACIÓN o INCISIÓN-DRENAJE (MIR) + penicilina G; luego amigdalectomía · PARAFARÍNGEO: tras amigdalitis; TORTÍCOLIS + bulto en el ÁNGULO MANDIBULAR; abomba la pared LATERAL; TC; cirugía urgente cervical · RETROFARÍNGEO: LACTANTE/niño pequeño tras ADENOIDITIS (ganglios de Gillette); ESTRIDOR y disnea; abomba la pared POSTERIOR; espacio PREVERTEBRAL ancho en Rx/TC; cirugía urgente.",
  ["Caso: niño de 2 años tras adenoiditis con fiebre, tortícolis, estridor, pared posterior abombada y espacio prevertebral ensanchado → RETROFARÍNGEO"],
  img=["OR_T4_fig4_absceso_periamigdalino.png"],
  mnemo="Peri = pilar anterior (adulto, trismus) · Para = pared lateral (ángulo mandibular) · Retro = pared posterior (niño, estridor).",
  det="Adulto joven tras amigdalitis + trismus + úvula desviada = absceso periamigdalino.")

k(D, T, "SÍNDROME DE LEMIERRE («sepsis postangina»): paciente, germen, lesión, émbolos, exploración y tratamiento.",
  "Adolescentes y adultos jóvenes tras amigdalitis con absceso parafaríngeo · FUSOBACTERIUM NECROPHORUM (anaerobio gram −) · TROMBOFLEBITIS SÉPTICA de la YUGULAR INTERNA → émbolos sépticos (90 % PULMÓN, nódulos cavitados) · cordón indurado y doloroso bajo el ECM, tortícolis · PENICILINA G + cobertura ANAEROBIOS (clindamicina o metronidazol) + ANTICOAGULAR 3 meses; LIGADURA de la yugular si émbolos o sigue trombosada a los 3 meses.", [],
  det="Joven tras angina + cordón bajo el ECM + nódulos pulmonares cavitados = Lemierre.")

k(D, T, "ANGINA DE LUDWIG (MIR 17, 111; 22, 18): qué es, origen, clínica, gran peligro, qué haces PRIMERO y antibiótico.",
  "NO es amigdalitis: CELULITIS/ABSCESO del SUELO DE LA BOCA (espacios submandibulares) de origen DENTAL (anaerobios) · fiebre, dolor, TRISMUS, cuello hinchado · peligro: ASFIXIA (la lengua se va atrás y arriba) → 1.º ASEGURAR LA VÍA AÉREA · CLINDAMICINA, o penicilina + metronidazol; drenar el absceso (MIR 11, 140).",
  ["Así lo preguntó el MIR 2017 #111: grave por el posible COMPROMISO DE LA VÍA AÉREA (la extensión al seno cavernoso es de las infecciones de la cara, no del Ludwig)",
   "El absceso periamigdalino también da trismus, pero sale TRAS una amigdalitis, abomba el pilar y desvía la úvula"],
  img=["OR_T4_fig7_angina_Ludwig.png"],
  det="Boca séptica + fiebre + tumefacción submandibular y del suelo de la boca + trismus = Ludwig.")

kc(D, TC, "Caso (MIR 2022 #18, reescrita) · Varón de 43 años ALÉRGICO A LA PENICILINA, con BOCA SÉPTICA, fiebre, disfagia y edema, eritema y dolor SUBMAXILAR de una semana, sin mejoría con antiinflamatorios ni antibiótico. TC cervical con contraste (imagen). ¿Qué sugiere?",
   ["A) Angina de Ludwig", "B) Absceso lingual", "C) Faringitis abscesificada", "D) Quiste dermoide lingual abscesificado"],
   "A) ANGINA DE LUDWIG.",
   ["Cómo leer la TC: varias COLECCIONES (zonas oscuras con borde que capta contraste) en la celda SUBMAXILAR derecha que se extienden a la rama mandibular y al SUELO DE LA BOCA",
    "Boca séptica (origen dental) + submaxilar + suelo de boca = Ludwig; alérgico → CLINDAMICINA; antes de nada, vía aérea",
    "❌ B y D) serían lesiones dentro de la lengua · ❌ C) la faringitis no se extiende al suelo de la boca"],
   fimg=["OR_T4_MIR2022_img18_TC_Ludwig.png"])

# ───────────── B2 · TUMORES DE FARINGE ─────────────
k(D, T, "ANGIOFIBROMA NASOFARÍNGEO JUVENIL: paciente, clínica (MIR), arteria que lo nutre, diagnóstico, por qué NUNCA se biopsia y tratamiento.",
  "VARÓN ADOLESCENTE con EPISTAXIS DE REPETICIÓN (MIR) + obstrucción nasal y otitis serosa · tumor BENIGNO más frecuente del cavum, localmente destructivo · ARTERIA MAXILAR INTERNA → NO BIOPSIAR (sangra muchísimo) · endoscopia (masa rojo-violácea) + TC, RM y angio-RM; arteriografía solo para EMBOLIZAR · CIRUGÍA con EMBOLIZACIÓN PREVIA; recidiva 10-40 %.", [],
  det="Chico joven + epistaxis de repetición + cavum ocupado = angiofibroma (imagen, sin biopsia).")

k(D, T, "Cáncer de CAVUM (rinofaringe): epidemiología, causa (MIR), serología, tipo histológico, clínica en orden (MIR 19, 114) y tratamiento (MIR 11, 138).",
  "Igual en HOMBRES y MUJERES, también jóvenes; 2 picos (20-30 y > 50 años); CANTÓN (China); NO tabaco ni alcohol → VEB (MIR); anticuerpos ANTICÁPSIDE del VEB para cribado y recaídas · CARCINOMA INDIFERENCIADO (linfoepitelial) · Clínica: 1) ADENOPATÍA cervical 2) OTITIS SEROSA UNILATERAL 3) obstrucción nasal con EPISTAXIS 4) PARES (seno cavernoso; agujero yugular IX-XI) · RADIOTERAPIA (no cirugía); avanzado: QT + RT concomitantes; supervivencia 25-60 %.",
  ["Así lo preguntó el MIR 2019 #114 (muy repetida): varón de 45 años con ganglio cervical alto duro y adherido, obstrucción nasal derecha, rinorrea sanguinolenta y oído derecho taponado → CARCINOMA DE NASOFARINGE (no granulomatosis, Hodgkin ni TBC)",
   "Ganglios residuales tras controlar el tumor → vaciamiento de rescate"],
  pista="Cavum = el único de cabeza y cuello con VEB (no tabaco) y que se trata con RADIOTERAPIA.",
  det="Adulto con otitis serosa UNILATERAL + obstrucción nasal + ganglio = tumor de cavum hasta demostrar lo contrario.")

k(D, T, "Cáncer de OROFARINGE: localización, paciente, tipo, papel del VPH (MIR 15, 142; 14, 210) y p16, clínica (MIR 12, 164) y tratamiento (¿se opera el cuello en N0? MIR).",
  "AMÍGDALA PALATINA; varón > 60, fumador y bebedor; CARCINOMA EPIDERMOIDE · VPH 16: en NO fumadores ni bebedores, MEJOR pronóstico → se propone DESESCALAR; marcador p16 por inmunohistoquímica, confirmar con ADN del VPH · Clínica: PARESTESIAS faríngeas → ODINOFAGIA y DISFAGIA (MIR 12, 164) → OTALGIA REFLEJA y ADENOPATÍAS (60 %) · CIRUGÍA del tumor + del CUELLO SIEMPRE (también N0: el pronóstico lo marcan los GANGLIOS, MIR) + RT; seleccionados: QT + RT para conservar órgano.",
  ["Supervivencia a 5 años 45 % (mejor si VPH +)"],
  img=["OR_T4_fig9_carcinoma_amigdala.png"],
  det="Amígdala MÁS GRANDE en un lado, ulcerada o dura (MIR) = sospecha de cáncer.")

kc(D, TC, "Caso (MIR 2025 #3, reescrita) · Varón de 70 años, exfumador de 1 paquete/día y bebedor. Un mes de molestias faríngeas con exudado amigdalar; antibiótico sin mejoría y test de estreptococo NEGATIVO. Ahora odinofagia, otalgia refleja, leve cambio de voz y ganglio DURO e INDOLORO de 2 cm en el nivel II del mismo lado (ver imagen). ¿Actitud?",
   ["A) Infección por bacteria resistente: cultivo con antibiograma", "B) Absceso periamigdalino: urgencias de ORL para drenaje",
    "C) Sospecha de cáncer de amígdala palatina: derivación preferente-urgente a ORL", "D) Angina de Plaut-Vincent: biopsia ganglionar para descartar linfoma"],
   "C) SOSPECHA DE CÁNCER DE AMÍGDALA → preferente-urgente a ORL (biopsia y extensión).",
   ["Imagen: amígdala izquierda ULCERADA e irregular, distinta de la otra",
    "❌ A) test negativo y fracaso del antibiótico van contra la infección bacteriana · ❌ B) sin fiebre, trismus ni úvula desviada · ❌ D) no encaja con el perfil (anciano, fumador, ganglio duro)"],
   fimg=["OR_T4_MIR2025_img3_ca_amigdala.png"])

k(D, T, "Cáncer de HIPOFARINGE: zonas (la más frecuente en España, MIR 22, 12, y en Escandinavia), PLUMMER-VINSON, clínica, tratamiento y pronóstico.",
  "SENO PIRIFORME = el más frecuente en ESPAÑA · ÁREA RETROCRICOIDEA = en ESCANDINAVIA (por Plummer-Vinson) · pared posterior · PLUMMER-VINSON: MUJER con ANEMIA FERROPÉNICA + GLOSITIS atrófica + COILONIQUIA + MEMBRANAS en hipofaringe/esófago (disfagia) · Clínica: ADENOPATÍA cervical (60 %, la más frecuente) + disfagia, odinofagia, otalgia refleja (disfonía si invade la laringe) · CIRUGÍA (laringofaringuectomía + vaciamiento) con QT/RT · pronóstico MALO: 20-30 % (el peor de la faringe).", [],
  img=["OR_T4_fig10_carcinoma_seno_piriforme.png"],
  mnemo="Orofaringe → amígdala · Hipofaringe → seno piriforme (Escandinavia: retrocricoideo) · Cavum → Cantón.",
  det="Fumador y bebedor + ganglio cervical duro + orofaringe normal = mirar la HIPOFARINGE.")

kc(D, TC, "Caso (MIR 2022 #12, reescrita) · Varón de 62 años, fumador de 1 paquete/día desde hace 30 años, con masa laterocervical DERECHA que crece y ODINOFAGIA. Boca, orofaringe, nariz y oídos NORMALES. Adenopatía de 4 cm en nivel III, DURA y ADHERIDA. ¿Diagnóstico según la laringoscopia (imagen)?",
   ["A) Carcinoma transglótico derecho con adenopatía metastásica", "B) Carcinoma de seno piriforme derecho con adenopatía metastásica",
    "C) Carcinoma de supraglotis derecha con adenopatía metastásica", "D) Carcinoma de amígdala palatina derecha con adenopatía metastásica"],
   "B) Carcinoma de SENO PIRIFORME derecho (hipofaringe).",
   ["1) Fumador + ganglio duro y adherido = metástasis de carcinoma epidermoide; 2) OROFARINGE normal → fuera D; 3) en la imagen la masa ocupa el SENO PIRIFORME derecho (el «bolsillo» junto a la laringe) con supraglotis y cuerdas LIBRES → fuera A y C",
    "Sin disfonía, la laringe es menos probable"],
   fimg=["OR_T4_MIR2022_img12_seno_piriforme.png"],
   pista="Ganglio duro en fumador con orofaringe normal → hipofaringe.")

k(D, T, "Carcinoma epidermoide de CABEZA Y CUELLO: tratamiento del LOCALIZADO, del LOCALMENTE AVANZADO (qué si hay márgenes + o rotura capsular) y del METASTÁSICO (ECOG, PD-L1).",
  "LOCALIZADO (I-II): CIRUGÍA, RT o BRAQUITERAPIA (igual de eficaces) · AVANZADO (III-IVB): equipo multidisciplinar; tras CIRUGÍA con MÁRGENES + o INVASIÓN EXTRACAPSULAR → RT + CISPLATINO CONCOMITANTES (si no, RT sola); sin cirugía: RT + cisplatino (o cetuximab), RT sola o QT de inducción TPF y luego RT · METASTÁSICO: progresión < 6 meses → NIVOLUMAB; ECOG 0-1 con PD-L1 ALTO → PEMBROLIZUMAB (± QT); PD-L1 BAJO → EXTREME (platino + 5FU + cetuximab); ECOG 2 → ERBITAX.",
  ["Así lo preguntó el MIR 2019 #111: la INCORRECTA era «RT y QT son menos eficaces si se dan a la vez»: CONCOMITANTES son MÁS eficaces. Ciertas: la mayoría de tumores de parótida son benignos (~50 % de las salivales menores, malignos); VPH en orofaringe de no fumadores; < 10 % con metástasis a distancia al diagnóstico",
   "Cetuximab = anti-EGFR; anti-PD-1 quitan el freno que pone el tumor a los linfocitos"],
  img=["OR_T4_fig11_tto_localmente_avanzado.png"],
  pista="Márgenes positivos o rotura de la cápsula del ganglio → RT + cisplatino.")

# ───────────── B3 · CAVIDAD ORAL Y REPASO ─────────────
k(D, T, "Cáncer de CAVIDAD ORAL: localización (MIR), paciente, tipo (MIR 24, 56; 23, 59), factores de riesgo (MIR 11, 141), lesiones premalignas, sospecha y diagnóstico.",
  "BORDE LATERAL de la LENGUA (MIR) y suelo de la boca; varón 2:1, 6.ª década · CARCINOMA EPIDERMOIDE 90 % → metastatiza en GANGLIOS CERVICALES · TABACO + ALCOHOL SINÉRGICOS (MIR 11, 141); también mala higiene, carencias, NUEZ DE BETEL, VPH; LABIO: SOL y PIPA · Premalignas: LEUCOPLASIA (blanca) y ERITROPLASIA (roja, la más peligrosa) · Sospecha en fumador-bebedor con odinofagia, halitosis, sangrado, trismus o ganglio → exploración con PALPACIÓN BIMANUAL → BIOPSIA; extensión con TC y RM.",
  ["Así lo preguntó el MIR 2024 #56: CIERTO = epidermoide y la cirugía suele llevar DISECCIÓN GANGLIONAR (falso: basocelular, sol y VPH como factores principales, pocas metástasis linfáticas)",
   "Así lo preguntó el MIR 2023 #59: el más frecuente es el EPIDERMOIDE y metastatiza en los GANGLIOS CERVICALES"],
  img=["OR_T4_fig12_cancer_lengua.png"])

k(D, T, "Cáncer de CAVIDAD ORAL: tratamiento del tumor y del cuello (¿desde qué T se vacía un N0? ¿alternativa en el frágil?), papel de la RT, factor pronóstico y supervivencia.",
  "CIRUGÍA (resección + reconstrucción) · N+ → VACIAMIENTO · N0 → vaciamiento desde T2 (invasión ≥ 5 mm) por un 20 % de GANGLIOS OCULTOS · N0 con muchas comorbilidades → GANGLIO CENTINELA · RT: alternativa en tumores pequeños y complemento en grandes · Pronóstico: lo que más pesa son los GANGLIOS · 50 % a 5 años (T1N0: 90 %); seguimiento largo por recidivas y SEGUNDOS TUMORES (laringe, esófago, pulmón).",
  ["Caso: úlcera de 2,5 cm en el borde lingual con invasión de 7 mm y cuello N0 → RESECCIÓN + VACIAMIENTO (no RT sola, ni vigilar el cuello, ni QT de inducción)",
   "Así lo preguntó el MIR 2021 #58: úlcera vegetante en la encía de molares inferiores de 5 meses + HIPOESTESIA DEL MENTÓN → descartar CARCINOMA que infiltra el CANAL MANDIBULAR (nervio dentario inferior → mentoniano)"],
  trampa="La alternativa al vaciamiento en el frágil es el GANGLIO CENTINELA, no la RT; los ocultos son el 20 %.")

k(D, T, "CUADRO RESUMEN (Tabla 3): tumores de faringe y boca — causa clave, tratamiento principal y supervivencia de cavum, orofaringe, hipofaringe y cavidad oral (+ adenoide quístico, linfoma, rabdomiosarcoma).",
  "CAVUM: VEB, indiferenciado → RADIOTERAPIA (± QT); 25-60 % · OROFARINGE: amígdala, tabaco-alcohol y VPH 16 → cirugía + CUELLO SIEMPRE + RT; 45 % · HIPOFARINGE: seno piriforme, Plummer-Vinson → cirugía + cuello + QT/RT; 20-30 % (el peor) · CAVIDAD ORAL: lengua lateral → CIRUGÍA + cuello desde T2; 50 % (T1N0 90 %) · ADENOIDE QUÍSTICO: extensión PERINEURAL · LINFOMA: masa indolora + síntomas B · RABDOMIOSARCOMA: NIÑOS, crece rápido.",
  [], img=["OR_T4_tabla3_tumores_faringe.png"])

faltan = check('16 Otorrinolaringologia::(Top 02) T4 Faringe', 'cards_OR_T4.json')
